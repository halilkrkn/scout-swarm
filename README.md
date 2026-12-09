# scout-swarm (v3.0.2 Plugin & Marketplace)

An **Opus-supervised, cost-aware parallel subagent orchestrator plugin for Claude Code** with mandatory plan generation, user decision gating, two-stage integration verification, and a custom 512x512 directory icon.

[English](#english) · [Türkçe](#türkçe)

---

## English

### Key Capabilities in v3.0.2

- **Dual-Mode Opus Supervision:**
  - **Mode A (Opus Main Session):** Opus plans directly, locks interfaces, routes each worker to `sonnet` or `opus`, and delegates heavy implementation to parallel Sonnet worktrees.
  - **Mode B (Sonnet Main Session):** Keeps your main session's prompt cache warm on Sonnet and deterministically runs `scout-swarm:swarm-architect` (`opus`, read-only) on Level 2–3 (and critical Level 1) to audit coupling and route worker models (with optional early `/advisor opus` on Level 0–1).
- **Mandatory Plan + Single Decision Gate:** Every invocation drafts `.swarm/<job>/plan.md` and pauses at a single `AskUserQuestion` gate so you approve the exact model split before any project files are modified or parallel writers launch.
- **4 Purpose-Built Subagents:**
  - `swarm-architect` (`opus`) — read-only architectural auditor & dynamic model router
  - `swarm-scout` (`sonnet`) — read-only module/coupling mapper
  - `swarm-writer` (`sonnet`, worktree-isolated) — isolated coder (overridden to `opus` for critical parts/escalations)
  - `swarm-verifier` (`opus`) — fail-fast build/lint/test/E2E verifier on `swarm/<job>/integration`
- **Directory-Compliant Declarative Bundle:** Pure skill + agent + reference architecture with zero shell hooks or restricted scripts, ready for the official Claude Code Plugin Directory (`claude.ai/directory/manage`).

### Repository & Plugin Structure

```text
.claude-plugin/
└── marketplace.json                        # GitHub Marketplace catalog (v3.0.2)
plugins/scout-swarm/
├── .claude-plugin/
│   ├── plugin.json                         # Plugin manifest with icon field (v3.0.2)
│   └── icon.png                            # 512x512 square PNG plugin icon
├── agents/
│   ├── swarm-architect.md                  # Opus — plan & model router
│   ├── swarm-scout.md                      # Sonnet — read-only scout
│   ├── swarm-writer.md                     # Sonnet — worktree writer
│   └── swarm-verifier.md                   # Opus — integration verifier
└── skills/scout-swarm/
    ├── SKILL.md                            # Core coordinator
    └── references/
        ├── execution.md                    # Board, spawning, integration, cleanup
        ├── coding-gates.md                 # .worktreeinclude, port/DB isolation, gates
        └── project-config.md               # Mode A/B, /advisor, cache hygiene
examples/
├── swarm.md                                # -> .claude/swarm.md
├── .worktreeinclude                        # -> repo root
├── .claudeignore                           # -> repo root
└── settings.team.json                      # -> .claude/settings.json (team auto-install)
```

### Quick Start & Installation

#### 1. Instant Local Testing (no copy needed)

```bash
claude plugin validate ./plugins/scout-swarm
claude --plugin-dir ./plugins/scout-swarm
```

#### 2. Permanent Install via GitHub Marketplace

After pushing this repository to GitHub (`halilkrkn/scout-swarm`), install with two commands inside Claude Code:

```text
/plugin marketplace add halilkrkn/scout-swarm
/plugin install scout-swarm@scout-swarm
```

#### 3. Run

```text
/scout-swarm <your task description>
/scout-swarm <small check> light
```

---

## Türkçe

### v3.0.2 Özellikleri

- **Çift Kipli Opus Denetimi:**
  - **Kip A (Ana Oturum Opus):** Opus doğrudan planlar, ortak arayüzleri kilitler, paralel işçilerin modellerini (`sonnet` / `opus`) belirler ve ağır kodlamayı paralel Sonnet worktree işçilerine dağıtır.
  - **Kip B (Ana Oturum Sonnet):** Ana oturumun önbelleğini (prompt cache) Sonnet'te sabit korur; Level 2–3 (ve kritik Level 1) işlerde **`scout-swarm:swarm-architect`** (`opus`, salt okunur) alt ajanını deterministik olarak çalıştırıp planı ve model atamalarını doğrulatır.
- **Kesin Plan + Tek Karar Kapısı:** Her çağrıda önce `.swarm/<iş>/plan.md` taslağı çıkarılır ve tek `AskUserQuestion` ekranında onayınız alınmadan hiçbir proje dosyasına dokunulmaz.
- **4 Özel Alt Ajan:** `swarm-architect` (`opus`), `swarm-scout` (`sonnet`), `swarm-writer` (`sonnet`, worktree izole) ve `swarm-verifier` (`opus`).
- **Resmi Dizin Tam Uyumlu Paket:** Komut kancası (hook), kısıtlı betik veya satır içi kabuk komutu içermeyen saf bildirimsel (declarative) mimari ile `claude.ai/directory/manage` doğrulamasından doğrudan geçer.

### Kurulum

```text
/plugin marketplace add halilkrkn/scout-swarm
/plugin install scout-swarm@scout-swarm
```

## License

MIT
