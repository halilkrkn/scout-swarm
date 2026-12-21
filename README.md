# scout-swarm

A cost-aware coordinator for parallel work in Claude Code, built for coding projects but usable for any project.

[English](#english) · [Türkçe](#türkçe)

## English

**Idea:** a swarm is not always better. scout-swarm first scouts your project, writes a plan, tells you whether parallel work is worth it, and waits for **your** choice before changing anything.

### What it does

- **Scouts first:** a read-only worker maps modules, coupling and how the project is built and tested.
- **Plan and decision gate:** fit (Good, Partial, Poor), file ownership, locked interfaces, model per worker, rough cost against a single worker. You choose: recommended plan, economy, quality, single worker, or revise and cancel.
- **Right-sized levels 0 to 3:** no team for small or tightly coupled jobs; writers plus an independent verifier for disjoint parts.
- **Model policy:** Sonnet for scouting and standard work; Opus for design review, critical modules and independent verification. It escalates on evidence and stops after two failed fix rounds.
- **Coding aware:** isolated project copy per writer, complete shared interfaces, one owner for conflict files, fail-fast checks, a real end-to-end test, and a verifier that never edits source.
- **Plain-file board:** working notes live in a job folder, so nothing depends on special tools.

### Honest note on cost

In a small end-to-end test, a swarm used far more usage than a single agent. Its value is parallelism and independent verification, not savings on small tasks. That is why the plan states fit and cost first, and why it never starts on its own.

### Getting started

In Claude Code, open the plugin manager, add the marketplace `halilkrkn/scout-swarm`, then enable the `scout-swarm` plugin. Run it with `/scout-swarm` or ask for a swarm or a parallel team.

Optional: copy `examples/SWARM_NOTES.md` to your project root as `SWARM_NOTES.md` to define roles, models, rules and checks. The plugin only reads this file.

## Türkçe

**Fikir:** swarm her zaman daha iyi değildir. scout-swarm önce projenizi keşfeder, plan yazar, paralel çalışmanın işe yarayıp yaramayacağını söyler ve bir şeyi değiştirmeden önce **sizin** seçiminizi bekler.

### Ne yapar

- **Önce keşif:** salt okunur bir işçi modülleri, bağımlılıkları ve projenin nasıl derlenip test edildiğini çıkarır.
- **Plan ve karar kapısı:** uygunluk (Uygun, Kısmen, Uygun değil), dosya sahipliği, sabitlenmiş arayüzler, işçi başına model, tek işçiye göre kaba maliyet. Siz seçersiniz: önerilen plan, ekonomik, kalite, tek işçi ya da düzelt veya iptal et.
- **0 ile 3 arası seviyeler:** küçük veya sıkı bağlı işte ekip kurmaz; ayrık parçalarda yazarlar ve bağımsız doğrulayıcı kullanır.
- **Model politikası:** keşif ve standart işte Sonnet; tasarım incelemesi, kritik modül ve bağımsız doğrulamada Opus. Kanıtla yükseltir, iki başarısız düzeltme turundan sonra durur.
- **Kod projelerine uygun:** yazar başına ayrı proje kopyası, eksiksiz ortak arayüz, çakışma dosyalarında tek sahip, hızlı başarısız olan kontroller, gerçek uçtan uca test ve kaynağı hiç değiştirmeyen doğrulayıcı.
- **Düz dosya panosu:** çalışma notları bir iş klasöründe durur, özel araca bağlı değildir.

### Maliyet hakkında dürüst not

Küçük bir uçtan uca testte swarm tek ajandan çok daha fazla kullanım harcadı. Değeri paralellik ve bağımsız doğrulamadır, küçük işlerde tasarruf değildir. Bu yüzden plan önce uygunluğu ve maliyeti söyler ve skill kendiliğinden başlamaz.

### Başlangıç

Claude Code'da eklenti yöneticisini açın, `halilkrkn/scout-swarm` marketini ekleyin ve `scout-swarm` eklentisini etkinleştirin. `/scout-swarm` ile ya da swarm veya paralel ekip isteyerek çalıştırın.

İsteğe bağlı: `examples/SWARM_NOTES.md` dosyasını proje köküne `SWARM_NOTES.md` adıyla kopyalayıp roller, modeller, kurallar ve kontrolleri yazın. Eklenti bu dosyayı yalnızca okur.

## License

MIT
