# scout-swarm (v3 Plugin & Marketplace)

An **Opus-supervised, cost-aware parallel subagent orchestrator plugin for Claude Code** with mandatory plan generation, a cross-platform `PreToolUse` approval lock, dynamic repo snapshot injection, and two-stage integration verification.

[English](#english) · [Türkçe](#türkçe)

---

## English

### Key Capabilities in v3

- **Dual-Mode Opus Supervision:**
  - **Mode A (Opus Main Session):** Opus plans directly, locks interfaces, routes each worker to `sonnet` or `opus`, and delegates heavy implementation to parallel Sonnet worktrees.
  - **Mode B (Sonnet Main Session):** Keeps your main session's prompt cache warm on Sonnet and deterministically runs `scout-swarm:swarm-architect` (`opus`, `effort: high`, read-only) on Level 2–3 (and critical Level 1) to audit coupling and route worker models (with optional early `/advisor opus` on Level 0–1).
- **Mandatory Plan + Hard `PreToolUse` Approval Lock:** Invoking `/scout-swarm` engages `.swarm/.plan-lock` immediately via dynamic context injection. Until you explicitly approve the plan in the single `AskUserQuestion` gate, `scripts/plan-gate.mjs` physically blocks (exit code 2) all project file edits and writer/verifier subagent spawns. Zero interference in normal non-swarm sessions.
- **4 Purpose-Built Subagents (`omitClaudeMd: true`):**
  - `swarm-architect` (`opus`, `high`) — read-only architectural auditor & dynamic model router
  - `swarm-scout` (`sonnet`, `low`) — read-only module/coupling mapper
  - `swarm-writer` (`sonnet`, `medium`, `isolation: worktree`) — isolated coder (overridden to `opus` for critical parts/escalations)
  - `swarm-verifier` (`opus`, `high`) — fail-fast build/lint/test/E2E verifier on `swarm/<job>/integration`
- **Progressive Disclosure & Reliability:** Compact `SKILL.md` core, on-demand `references/` playbooks, single-writer `board.md`, circuit breaker (max 2 fix rounds, max 1 Opus escalation), and automatic worktree/branch cleanup.

### Repository & Plugin Structure

```text
.claude-plugin/
└── marketplace.json                        # GitHub Marketplace catalog
plugins/scout-swarm/
├── .claude-plugin/
│   └── plugin.json                         # Plugin manifest
├── hooks/
│   └── hooks.json                          # PreToolUse plan-approval hard gate
├── scripts/
│   └── plan-gate.mjs                       # Cross-platform Node.js lock enforcer
├── agents/
│   ├── swarm-architect.md                  # Opus (high) — plan & model router
│   ├── swarm-scout.md                      # Sonnet (low) — read-only scout
│   ├── swarm-writer.md                     # Sonnet (medium) — worktree writer
│   └── swarm-verifier.md                   # Opus (high) — integration verifier
└── skills/scout-swarm/
    ├── SKILL.md                            # Core coordinator + dynamic snapshot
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

#### 2. Permanent Install via GitHub Marketplace (for you & other users)

After pushing this repository to GitHub (`halilkrkn/scout-swarm`), anyone can install with two commands inside Claude Code:

```text
/plugin marketplace add halilkrkn/scout-swarm
/plugin install scout-swarm@scout-swarm
```

*(CLI alternative with scope: `claude plugin install scout-swarm@scout-swarm --scope user` or `--scope project`.)*

#### 3. Optional Per-Project Config

Copy `examples/swarm.md` to `.claude/swarm.md`, `examples/.worktreeinclude` to `.worktreeinclude`, and `examples/.claudeignore` to `.claudeignore`. Add `.swarm/` and `.claude/worktrees/` to `.gitignore`.

#### 4. Run

```text
/scout-swarm <your task description>
/scout-swarm <small check> light
```

---

## Türkçe

### v3 Özellikleri

- **Çift Kipli Opus Denetimi:**
  - **Kip A (Ana Oturum Opus):** Opus doğrudan planlar, ortak arayüzleri kilitler, paralel işçilerin modellerini (`sonnet` / `opus`) belirler ve ağır kodlamayı paralel Sonnet worktree işçilerine dağıtır.
  - **Kip B (Ana Oturum Sonnet):** Ana oturumun önbelleğini (prompt cache) Sonnet'te sabit korur; Level 2–3 (ve kritik Level 1) işlerde **`scout-swarm:swarm-architect`** (`opus`, `effort: high`, salt okunur) alt ajanını deterministik olarak çalıştırıp planı ve model atamalarını doğrulatır (Level 0–1'de açıksa erken tur `/advisor opus` kullanır).
- **Kesin Plan + Kırılamaz `PreToolUse` Onay Kilidi:** `/scout-swarm` çağrıldığı anda dinamik bağlam enjeksiyonu `.swarm/.plan-lock` kilidini açar. Siz tek `AskUserQuestion` ekranında açıkça onay verene kadar `scripts/plan-gate.mjs` tüm proje dosya düzenlemelerini ve yazar/doğrulayıcı ajan çağrılarını fiziksel olarak (exit code 2) engeller. Normal (swarm dışı) oturumlarda sıfır müdahale yapar.
- **4 Özel Alt Ajan (`omitClaudeMd: true`):**
  - `swarm-architect` (`opus`, `high`) — salt okunur mimari denetçi ve dinamik model yönlendirici
  - `swarm-scout` (`sonnet`, `low`) — salt okunur modül ve coupling keşifçisi
  - `swarm-writer` (`sonnet`, `medium`, `isolation: worktree`) — izole yazar (kritik modülde/yükseltmede `opus` override)
  - `swarm-verifier` (`opus`, `high`) — `swarm/<job>/integration` dalında fail-fast test ve E2E denetçisi
- **Çapraz Platform & Token Hijyeni:** Windows, macOS ve Linux uyumlu Node.js hook betiği (`exec` formu), tek-yazıcılı `board.md`, kota kesici (*circuit breaker*), `.worktreeinclude` ve `.claudeignore` şablonları.

### Kurulum

#### 1. Yerel Anında Test (kopyalama yapmadan)

```bash
claude plugin validate ./plugins/scout-swarm
claude --plugin-dir ./plugins/scout-swarm
```

#### 2. GitHub Marketplace ile Kalıcı Kurulum (kendiniz ve başkaları için)

Dosyaları GitHub reponuza (`halilkrkn/scout-swarm`) push ettikten sonra Claude Code içinde:

```text
/plugin marketplace add halilkrkn/scout-swarm
/plugin install scout-swarm@scout-swarm
```

*(Güncelleme için ileride sadece `/plugin marketplace update` ve `/plugin update scout-swarm` yeterlidir.)*

#### 3. Proje Bazlı İsteğe Bağlı Ayarlar

`examples/swarm.md` dosyasını `.claude/swarm.md`, `examples/.worktreeinclude` ve `examples/.claudeignore` dosyalarını proje köküne kopyalayın; `.gitignore` içine `.swarm/` ve `.claude/worktrees/` ekleyin.

### Gereksinimler

Güncel Claude Code (Agent ve plugin desteği), Git (worktree izolasyonu için) ve Node.js (`PreToolUse` plan onay kilidi betiği için).

## License

MIT
