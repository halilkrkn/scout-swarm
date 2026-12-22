#!/usr/bin/env python3
"""Read-only project preflight for scout-swarm.

Prints a short Markdown report. Uses only the standard library, makes no
network calls and writes nothing to disk. Usage: preflight.py [project_dir]
"""
import os
import re
import subprocess
import sys
from collections import Counter
from itertools import combinations

SKIP_DIRS = {
    ".git", ".swarm", "node_modules", "vendor", "build", "dist", "target", "bin",
    "obj", "out", "coverage", ".venv", "venv", "env", "__pycache__", ".next",
    ".nuxt", ".gradle", ".idea", ".vs", ".vscode", ".pytest_cache", ".mypy_cache",
}
LOG_DEPTH = 60
BULK_COMMIT = 40  # commits touching this many files are formatting/bulk noise
PAIR_RATIO = 0.40
PAIR_MIN_SHARED = 3
WALK_LIMIT = 20000


def git(root, *args):
    """Run a read-only git command; return stdout, or None if it fails."""
    env = dict(os.environ, GIT_OPTIONAL_LOCKS="0", GIT_PAGER="cat")
    command = ["git", "-c", "core.fsmonitor=false", "-c", "core.quotepath=off", "-C", root]
    try:
        done = subprocess.run(
            command + list(args), env=env, capture_output=True, timeout=30,
            encoding="utf-8", errors="replace",
        )
    except (OSError, subprocess.SubprocessError):
        return None
    return done.stdout if done.returncode == 0 else None


def read_head(path, limit=65536):
    try:
        with open(path, encoding="utf-8", errors="replace") as handle:
            return handle.read(limit)
    except OSError:
        return ""


def shorten(items, limit):
    shown = ", ".join(items[:limit])
    return shown + (" +%d more" % (len(items) - limit) if len(items) > limit else "")


def git_state(root):
    status = git(root, "status", "--porcelain", "-z", "--untracked-files=normal")
    if status is None:
        return ["- Git: status unavailable"]
    fields = [f for f in status.split("\0") if f]
    dirty, index = [], 0
    while index < len(fields):
        code, path = fields[index][:2], fields[index][3:]
        index += 2 if "R" in code or "C" in code else 1  # renames carry the old path
        if not path.startswith(".swarm/"):
            dirty.append(path)

    branch = (git(root, "symbolic-ref", "--short", "-q", "HEAD") or "").strip() or "(detached)"
    head = (git(root, "rev-parse", "--short", "HEAD") or "").strip()
    if not head:
        unpushed = "n/a (no commits yet)"
    else:
        count = git(root, "rev-list", "--count", "@{upstream}..HEAD")
        if count is None and (git(root, "remote") or "").strip():
            count = git(root, "rev-list", "--count", "HEAD", "--not", "--remotes")
        unpushed = count.strip() if count is not None else "n/a (no remote)"

    lines = [
        "- Branch: %s | HEAD: %s" % (branch, head or "none"),
        "- dirty_files: %d%s" % (len(dirty), " (%s)" % shorten(dirty, 3) if dirty else ""),
        "- unpushed_commits: %s" % unpushed,
    ]
    return lines


def unfinished_jobs(root):
    base = os.path.join(root, ".swarm")
    if not os.path.isdir(base):
        return []
    jobs = []
    for name in sorted(os.listdir(base)):
        folder = os.path.join(base, name)
        texts = [read_head(os.path.join(folder, f), 200000) for f in ("board.md", "plan.md")]
        if not any(texts):
            continue
        closed = any(re.search(r"(?m)^\[(done|cancelled|rolled-back)\]", t) for t in texts)
        if not closed:
            jobs.append(name)
    return jobs


def list_files(root, in_git):
    if in_git:
        out = git(root, "ls-files", "-z", "--cached", "--others", "--exclude-standard")
        if out is not None:
            paths = [p for p in out.split("\0") if p]
            return [p for p in paths if not SKIP_DIRS.intersection(p.split("/")[:-1])], False
    paths = []
    for current, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        rel = os.path.relpath(current, root)
        for name in files:
            paths.append(name if rel == "." else "%s/%s" % (rel.replace(os.sep, "/"), name))
        if len(paths) >= WALK_LIMIT:
            return paths, True
    return paths, False


def ecosystems(files):
    """Name the detected stacks and where their manifests sit."""
    names = {
        "package.json": "Node/TS", "pyproject.toml": "Python",
        "requirements.txt": "Python", "setup.py": "Python", "pytest.ini": "Python",
        "Cargo.toml": "Rust", "go.mod": "Go", "pom.xml": "Java/JVM",
        "build.gradle": "Java/JVM", "build.gradle.kts": "Java/JVM",
    }
    found = {}  # label -> folders
    for path in sorted(files, key=lambda p: (p.count("/"), p)):
        parts = path.split("/")
        if len(parts) > 3:
            continue
        name, folder = parts[-1], "/".join(parts[:-1])
        label = ".NET/C#" if name.endswith((".sln", ".slnx", ".csproj")) else names.get(name)
        if label:
            folders = found.setdefault(label, [])
            shown = folder + "/" if folder else "./"
            if shown not in folders:
                folders.append(shown)
    if "Python" not in found and any(f.endswith(".py") and f.rsplit("/", 1)[-1].startswith("test_")
                                     for f in files):
        found["Python"] = ["./"]
    return ["- %s (%s)" % (label, shorten(folders, 3)) for label, folders in found.items()]


def top_level(files, truncated):
    dirs, loose = Counter(), []
    for path in files:
        head, sep, _ = path.partition("/")
        if sep:
            dirs[head] += 1
        else:
            loose.append(head)
    lines = []
    if dirs:
        ranked = ["%s/ (%d)" % item for item in dirs.most_common()]
        lines.append("- Folders: " + shorten(ranked, 10))
    if loose:
        lines.append("- Root files: " + shorten(sorted(loose), 8))
    if truncated:
        lines.append("- File walk stopped at %d files" % WALK_LIMIT)
    return lines or ["- (empty)"]


def module_of(path):
    """Folder (at most two levels) that owns a file; root files stand alone."""
    parts = path.split("/")
    return "/".join(parts[:-1][:2]) + "/" if len(parts) > 1 else path


def history(root, files):
    out = git(root, "log", "-n", str(LOG_DEPTH), "--no-merges", "--no-show-signature",
              "--name-only", "--pretty=format:%x01")
    if out is None:
        return ["- (no history)"], ["- (no history)"]
    present = set(files)
    live = {module_of(path) for path in present}
    touched, modules, pairs, used = Counter(), Counter(), Counter(), 0
    for block in out.split("\x01"):
        names = [n for n in block.splitlines() if n]
        if not names or len(names) >= BULK_COMMIT:
            continue
        files_now = [n for n in names if n in present]
        # A module still counts after a file in it was renamed or deleted.
        groups = sorted({module_of(n) for n in names} & live)
        if not files_now and not groups:
            continue
        used += 1
        touched.update(files_now)
        modules.update(groups)
        pairs.update(combinations(groups, 2))

    hot = ["- %s: %d of %d commits" % (path, count, used)
           for path, count in touched.most_common(5) if count >= 2]
    ranked = []
    for (a, b), shared in pairs.items():
        ratio = shared / ((modules[a] + modules[b]) / 2.0)
        if shared >= PAIR_MIN_SHARED and ratio >= PAIR_RATIO:
            ranked.append((ratio, shared, a, b))
    ranked.sort(key=lambda r: (-r[0], -r[1], r[2], r[3]))
    linked = ["- %s <-> %s: %d%% (%d shared)" % (a, b, round(ratio * 100), shared)
              for ratio, shared, a, b in ranked[:5]]
    return hot or ["- none"], linked or ["- none"]


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except AttributeError:
        pass
    start = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.getcwd())
    if not os.path.isdir(start):
        print("preflight: not a folder: %s" % start)
        return 1
    top = git(start, "rev-parse", "--show-toplevel")
    in_git = top is not None and bool(top.strip())
    root = os.path.normpath(top.strip()) if in_git else start

    out = ["# scout-swarm preflight", "- Root: %s" % root]
    if in_git:
        out += git_state(root)
    else:
        out.append("- Git: not a repository (or git unavailable): no worktrees, "
                   "no history; keep file ownership strict")
    has_notes = os.path.isfile(os.path.join(root, "SWARM_NOTES.md"))
    out.append("- SWARM_NOTES.md: " + ("yes" if has_notes else "no"))
    out.append("- Unfinished jobs: " + (shorten(unfinished_jobs(root), 4) or "none"))

    files, truncated = list_files(root, in_git)
    out.append("## Ecosystems detected")
    out += ecosystems(files) or ["- none"]
    out.append("## Layout")
    out += top_level(files, truncated)
    if in_git:
        hot, linked = history(root, files)
        out.append("## Conflict hotspots (last %d non-merge commits)" % LOG_DEPTH)
        out += hot
        out.append("## Co-change modules (>= %d%%)" % int(PAIR_RATIO * 100))
        out += linked
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
