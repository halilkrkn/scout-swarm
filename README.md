![Scout Swarm icon](./assets/icon-96.png)

# Scout Swarm

![Claude Code Plugin](https://img.shields.io/badge/Claude%20Code-Plugin-d97757) ![Version v3.1.2](https://img.shields.io/badge/version-v3.1.2-blue) ![License MIT](https://img.shields.io/badge/license-MIT-green) ![Zero Dependencies](https://img.shields.io/badge/dependencies-zero-brightgreen)

[English](#english) · [Türkçe](#türkçe)

## English

A swarm is not always better. Scout Swarm checks your project first, scores how well the work splits, shows a plan with its relative cost, and waits for **your** choice before changing anything.

### What you see before anything changes

Illustrative preview, not output from a real project:

```text
> /scout-swarm add CSV export to the api, ui and report modules

Preflight   branch main · dirty_files 0 · unpushed_commits 1
            hotspot src/routes.ts · co-change api/ <-> report/ (55%)

Supervised Plan
  Parallel Fit Score  74/100   disjoint 28/40 · verifiable 26/30 · scope 20/30
  Level 2             api + report -> one writer (co-change) · ui -> one writer
  Wave 0              freeze the ExportRow type and the export signature
  Relative cost       about 4 to 5x one Sonnet worker (rough estimate)

Decision Gate
  1) Recommended split   Sonnet writers, Opus verifier      <- recommended
  2) Economy             all Sonnet
  3) Quality             Opus on critical parts
  4) Single worker       no swarm
  5) Revise or cancel    cancel = zero changes
```

### Try it safely in 60 seconds

These three start without changing your project:

1. `/scout-swarm plan <task>`: see the score, plan and cost. Nothing is written.
2. `/scout-swarm review`: three read-only reviewers look at your current change.
3. `/scout-swarm init`: get a `SWARM_NOTES.md` draft. It is saved only if you approve.

### Commands

| Command | What it does | Changes files? |
|---|---|---|
| `/scout-swarm <task>` | preflight, score, plan, decision gate | only after you choose |
| `/scout-swarm plan <task>` | dry run | no |
| `/scout-swarm review` | 3 parallel reviews: correctness, security and data, tests and performance | no |
| `/scout-swarm hunt <bug>` | tests competing hypotheses in parallel | no |
| `/scout-swarm init` | drafts project notes | only after approval |
| `/scout-swarm resume` | continues an unfinished job, skipping finished workers | only after approval |
| `/scout-swarm clean` | removes job copies and merged branches | only after approval |
| `/scout-swarm rollback <job>` | reverts a job's merge with a new commit | only after approval |

### How it works

1. **Preflight** with the coordinator's built-in read-only tools: git state, uncommitted files, `SWARM_NOTES.md`, unfinished jobs under `.swarm/`, project manifests, and conflict hotspots and co-change pairs from the last 60 commits.
2. **Parallel Fit Score** (0 to 100): disjointness, verifiability and scope value. Small or tightly coupled work stays with one agent.
3. **Decision gate.** Nothing is written before you choose.
4. **Wave 0 contract freeze**, then one isolated copy per writer.
5. **Two-stage verification:** cheap mechanical checks first, then an independent verifier that reads diffs and checks test integrity.

### Context and usage design

- The preflight works from file names, manifests and history and ends in a short report, not a long exploration.
- `SKILL.md` stays small; detailed references are loaded only when a step needs them.
- Agents have fixed models, effort and tool limits: low-effort Sonnet scouts, Sonnet writers, Opus for review and verification.
- Briefs and reports have length limits, and check output is cut to its last lines.
- Failures stop early: at most 2 fix rounds and 1 Opus escalation per part.

### Honest note on cost

In a small end-to-end test with an earlier version, a swarm used far more usage than a single agent. Its value is parallelism and independent verification, not savings on small tasks. Plans use a rough planning scale, not prices or a measurement: Opus ≈ 2 to 3x a Sonnet worker, thinking included.

### Install

In Claude Code, open the plugin manager, add the marketplace `halilkrkn/scout-swarm`, then enable the `scout-swarm` plugin. Run it with `/scout-swarm` or ask for a swarm or a parallel team.

You need Git for isolated copies and change history. The plugin is plain Markdown, JSON and images, with nothing else to install.

Optional: copy `examples/SWARM_NOTES.md` to your project root as `SWARM_NOTES.md`, or run `/scout-swarm init`.

### Repository layout

```text
scout-swarm/
├── .claude-plugin/marketplace.json
├── assets/                      README image
├── plugins/scout-swarm/
│   ├── .claude-plugin/          plugin manifest and icon
│   ├── agents/                  architect, scout, writer, verifier
│   └── skills/scout-swarm/
│       ├── SKILL.md
│       └── references/          modes, execution, coding gates, project notes
├── evals/scenarios.md
├── examples/SWARM_NOTES.md
├── CHANGELOG.md
└── LICENSE
```

## Local Side Effects, Security & Data Policy

**Network and dependencies**

- The plugin ships no scripts, hooks, servers or external packages, only Markdown, JSON and images. It makes no network calls of its own.
- Your prompts and code are processed by Claude Code as usual. The plugin sends nothing anywhere else.
- Claude Code itself may refresh the remote default branch when it creates an isolated copy. Your project's own build and tests, run after approval, may use the network or have other effects.

**The preflight step**

- The coordinator uses its read-only tools: it lists files, reads project manifests and job notes, and queries version-control status and history. It writes nothing to disk.
- File and folder names, the branch name and commit statistics appear in your session.

**What can change, and only after you choose**

- A `.swarm/` folder in your project with the plan, board and reports.
- Isolated project copies and local `swarm/*` branches with commits.
- A merge commit into your current branch when the verified job is finished.
- `SWARM_NOTES.md`, only after a separate approval.

**What never happens on its own**

- No publishing to a remote without your request.
- No history rewrite. Rollback adds a revert commit.
- No swarm on ordinary coding requests.

These are instructions to an AI model, not a sandbox. Keep your normal permission prompts on and review changes before you share them.

## Türkçe

Swarm her zaman daha iyi değildir. Scout Swarm önce projenizi kontrol eder, işin ne kadar bölünebildiğini puanlar, göreceli maliyetiyle bir plan gösterir ve bir şeyi değiştirmeden önce **sizin** seçiminizi bekler.

### Değişiklikten önce ne görürsünüz

Temsili önizlemedir, gerçek bir projenin çıktısı değildir:

```text
> /scout-swarm api, ui ve report modüllerine CSV dışa aktarma ekle

Ön keşif    dal main · dirty_files 0 · unpushed_commits 1
            hotspot src/routes.ts · birlikte değişim api/ <-> report/ (%55)

Denetlenmiş Plan
  Paralellik Skoru  74/100   ayrıklık 28/40 · doğrulanabilirlik 26/30 · kapsam 20/30
  Seviye 2          api + report -> tek yazar (birlikte değişiyor) · ui -> tek yazar
  Wave 0            ExportRow tipi ve dışa aktarma imzası kilitlenir
  Göreceli maliyet  bir Sonnet işçinin yaklaşık 4 ila 5 katı (kaba tahmin)

Karar Kapısı
  1) Önerilen dağılım    Sonnet yazarlar, Opus doğrulayıcı   <- önerilen
  2) Ekonomik            hepsi Sonnet
  3) Kalite              kritik parçalarda Opus
  4) Tek işçi            swarm yok
  5) Düzelt veya iptal   iptal = sıfır değişiklik
```

### 60 saniyede güvenle deneyin

Bu üçü projenizi değiştirmeden başlar:

1. `/scout-swarm plan <görev>`: puanı, planı ve maliyeti görün. Hiçbir şey yazılmaz.
2. `/scout-swarm review`: üç salt okunur inceleyici mevcut değişikliğinize bakar.
3. `/scout-swarm init`: `SWARM_NOTES.md` taslağı alın. Yalnızca onaylarsanız kaydedilir.

### Komutlar

| Komut | Ne yapar | Dosya değiştirir mi? |
|---|---|---|
| `/scout-swarm <görev>` | ön keşif, puan, plan, karar kapısı | yalnızca seçiminizden sonra |
| `/scout-swarm plan <görev>` | deneme çalıştırması | hayır |
| `/scout-swarm review` | 3 paralel inceleme: doğruluk, güvenlik ve veri, test ve performans | hayır |
| `/scout-swarm hunt <hata>` | rakip hipotezleri paralel sınar | hayır |
| `/scout-swarm init` | proje notu taslağı çıkarır | yalnızca onayla |
| `/scout-swarm resume` | yarım işi, biten işçileri atlayarak sürdürür | yalnızca onayla |
| `/scout-swarm clean` | iş kopyalarını ve birleşmiş dalları temizler | yalnızca onayla |
| `/scout-swarm rollback <iş>` | işin birleştirmesini yeni bir commit ile geri alır | yalnızca onayla |

### Nasıl çalışır

1. Koordinatörün yerleşik salt okunur araçlarıyla **ön keşif:** git durumu, kirli dosyalar, `SWARM_NOTES.md`, `.swarm/` altındaki yarım işler, proje manifestleri ve son 60 commit'ten çakışma noktaları ile birlikte değişen modül çiftleri.
2. **Paralellik Skoru** (0–100): ayrıklık, doğrulanabilirlik ve kapsam değeri. Küçük veya sıkı bağlı iş tek ajanda kalır.
3. **Karar kapısı.** Siz seçmeden hiçbir şey yazılmaz.
4. **Wave 0 sözleşme dondurma**, sonra her yazara ayrı proje kopyası.
5. **İki aşamalı doğrulama:** önce ucuz mekanik kontroller, sonra diff okuyan ve test bütünlüğünü denetleyen bağımsız doğrulayıcı.

### Bağlam ve kullanım tasarımı

- Ön keşif dosya adları, manifestler ve geçmişle çalışır; uzun bir araştırma yerine kısa bir raporla biter.
- `SKILL.md` kısadır; ayrıntılar yalnızca gerektiğinde yüklenir.
- Ajanların modeli, eforu ve araçları sabittir.
- Brif ve raporların uzunluğu sınırlıdır; kontrol çıktıları son satırlara kırpılır.
- Parça başına en fazla 2 düzeltme turu ve 1 Opus yükseltmesi yapılır.

### Maliyet hakkında dürüst not

Önceki bir sürümle yapılan küçük uçtan uca testte swarm tek ajandan çok daha fazla kullanım harcadı. Değeri paralellik ve bağımsız doğrulamadır. Planlar kaba bir planlama ölçeği kullanır; fiyat veya ölçüm değildir: Opus ≈ Sonnet işçinin 2 ila 3 katı (thinking dahil).

### Kurulum

Claude Code'da eklenti yöneticisini açın, `halilkrkn/scout-swarm` marketini ekleyin ve `scout-swarm` eklentisini etkinleştirin. `/scout-swarm` ile ya da swarm veya paralel ekip isteyerek çalıştırın.

Yalıtılmış kopyalar ve değişiklik geçmişi için Git gerekir. Eklenti yalnızca Markdown, JSON ve görsellerden oluşur; ayrıca kurulacak bir şey yoktur. İsterseniz `examples/SWARM_NOTES.md` dosyasını proje köküne `SWARM_NOTES.md` adıyla kopyalayın ya da `/scout-swarm init` çalıştırın. Depo yapısı [yukarıda](#repository-layout) gösterilmiştir.

### Yerel yan etkiler, güvenlik ve veri politikası

- Eklentide betik, hook, sunucu veya harici paket yoktur; kendi başına ağ çağrısı yapmaz.
- İstemleriniz ve kodunuz her zamanki gibi Claude Code tarafından işlenir; eklenti başka bir yere veri göndermez. Claude Code yalıtılmış kopya açarken uzak ana dalı tazeleyebilir; onaydan sonra çalışan kendi build ve testleriniz ağ kullanabilir.
- Ön keşif salt okunurdur: dosyaları listeler, proje manifestlerini ve iş notlarını okur, git durumunu ve geçmişini sorgular, diske yazmaz.
- Yalnızca seçiminizden sonra: `.swarm/` klasörü (plan, pano, raporlar), yalıtılmış kopyalar, yerel `swarm/*` dalları ve commit'leri, iş bitince mevcut dalınıza bir birleştirme commit'i oluşur. `SWARM_NOTES.md` ayrı onayla yazılır.
- İstemediğiniz sürece uzak depoya yayınlama yapılmaz; geçmiş yeniden yazılmaz.
- Bunlar bir yapay zekâ modeline verilen yönergelerdir, korumalı alan değildir. İzin sorularını açık tutun ve değişiklikleri paylaşmadan önce gözden geçirin.

## License

MIT, see [LICENSE](LICENSE).
