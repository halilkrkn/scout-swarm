# scout-swarm

A cost-aware **parallel subagent coordinator skill for Claude Code**, built for coding projects but usable for any project.

[English](#english) · [Türkçe](#türkçe)

---

## English

**Idea:** a swarm is not always better. `scout-swarm` first *scouts* your project, tells you whether parallel agents are worth it, and lets **you** decide. If you go ahead, it sizes the team to the job and picks the cheapest sufficient model for each worker.

### What it does

- **Pre-assessment:** cheap diagnosis (file tree, config, tests), optional read-only scout worker, then a short report: fit (Good / Partial / Poor), plan, rough cost vs. a single agent, risks.
- **You decide:** for bigger jobs it asks "Continue with swarm / Single agent / Change the plan". Small jobs just proceed with a one-line notice.
- **Right-sized levels 0 to 3:** no team for small or tightly coupled work; writers plus a verifier for independent parts.
- **Model policy:** Haiku for mechanical work, the main model (Sonnet) by default, Opus only for critical verification, hard design, or after two failures. Escalate, do not start high.
- **Coding-aware:** git worktree isolation (manual fallback if denied), complete shared interfaces, one owner for conflict files, build/lint/test gates, real (mock-free) integration test, verifier writes only under `/tmp`.
- **File-based board:** `.swarm/<job>/board.md` plus per-worker reports, so nothing depends on special tools.
- **Feedback:** reports who runs which model and where Opus was used; check quota with `/usage`.

### Honest note on cost

In our end-to-end test (a tiny Python CLI), a swarm used far more tokens than a single agent. Its value is **parallelism and independent verification**, not savings on small tasks. That is exactly why the skill reports fit first and never starts on its own.

### Install

```bash
git clone https://github.com/halilkrkn/scout-swarm.git
mkdir -p ~/.claude/skills
cp -r scout-swarm/scout-swarm ~/.claude/skills/
```

Or per project: copy the `scout-swarm` folder to `<project>/.claude/skills/`.

Then in Claude Code, say `/scout-swarm` or ask for a team, swarm or parallel agents.

### Per-project settings (optional)

Copy `examples/swarm.md` to `<project>/.claude/swarm.md` to define roles, models, rules and verification commands. These override the generic rules.

### Optional user settings

- `/model opusplan`: Opus plans, Sonnet executes.
- `/advisor opus`: experimental; most useful for large jobs.

### Requirements

Claude Code with the Agent tool and git (for worktree isolation). No extra dependencies.

---

## Türkçe

**Fikir:** swarm her zaman daha iyi değildir. `scout-swarm` önce projenizi **keşfeder**, paralel ajanların işe yarayıp yaramayacağını söyler ve kararı **size** bırakır. Devam ederseniz ekibi işe göre boyutlandırır ve her işçi için yeterli en ucuz modeli seçer.

### Ne yapar

- **Ön değerlendirme:** ucuz tanı (dosya ağacı, yapılandırma, testler), gerekirse salt okunur keşif işçisi, sonra kısa rapor: uygunluk (Uygun / Kısmen / Uygun değil), plan, tek ajana göre kaba maliyet, riskler.
- **Karar sizin:** büyük işlerde "Swarm ile devam / Tek ajanla yap / Planı değiştir" diye sorar. Küçük işlerde tek satır bilgi verip devam eder.
- **0 ile 3 arası seviyeler:** küçük veya sıkı bağlı işte ekip kurmaz; bağımsız parçalarda yazarlar ve bir doğrulayıcı kullanır.
- **Model politikası:** mekanik işte Haiku, varsayılan olarak ana model (Sonnet), Opus yalnızca kritik doğrulama, zor tasarım veya iki başarısızlıktan sonra. Yükseltir, baştan yüksek başlamaz.
- **Kod projelerine uygun:** git worktree izolasyonu (reddedilirse elle yedek yol), eksiksiz ortak arayüz, çakışma dosyalarında tek sahip, derleme/lint/test kapıları, gerçek (mock'suz) entegrasyon testi, doğrulayıcı yalnızca `/tmp` altına yazar.
- **Dosya tabanlı pano:** `.swarm/<iş>/board.md` ve işçi raporları; özel araca bağlı değildir.
- **Geri bildirim:** hangi işçinin hangi modelle çalıştığını ve Opus'un nerede kullanıldığını bildirir; kotayı `/usage` ile izleyebilirsiniz.

### Maliyet hakkında dürüst not

Uçtan uca testimizde (küçük bir Python CLI) swarm tek ajandan çok daha fazla token harcadı. Değeri küçük işlerde tasarruf değil, **paralellik ve bağımsız doğrulamadır**. Bu yüzden skill önce uygunluğu raporlar ve kendiliğinden başlamaz.

### Kurulum

```bash
git clone https://github.com/halilkrkn/scout-swarm.git
mkdir -p ~/.claude/skills
cp -r scout-swarm/scout-swarm ~/.claude/skills/
```

Ya da proje bazında: `scout-swarm` klasörünü `<proje>/.claude/skills/` içine kopyalayın.

Sonra Claude Code'da `/scout-swarm` yazın ya da ekip, swarm veya paralel ajan isteyin.

### Projeye özel ayar (isteğe bağlı)

`examples/swarm.md` dosyasını `<proje>/.claude/swarm.md` olarak kopyalayıp roller, modeller, kurallar ve doğrulama komutlarını yazın. Bunlar genel kuralların önüne geçer.

### İsteğe bağlı kullanıcı ayarları

- `/model opusplan`: Opus planlar, Sonnet uygular.
- `/advisor opus`: deneysel; büyük işlerde en çok işe yarar.

### Gereksinimler

Agent aracı olan Claude Code ve git (worktree izolasyonu için). Ek bağımlılık yok.

## License

MIT
