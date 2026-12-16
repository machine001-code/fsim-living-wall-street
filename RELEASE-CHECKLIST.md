# FSIM 1.0 — release checklist

- [x] Preserve baseline career engine and source/build consistency.
- [x] 30/30 Node regression files passed in batches for Academy build; see docs/QA-1.0-academy.md.
- [x] Three actual guided browser routes, incorrect responses, failed case redo, independent learning JSON, malformed backup rejection, quota recovery, bilingual mobile view and career/Quest isolation.
- [x] All 60 quest/difficulty combinations completed with fixed seed and test strategy.
- [x] Bilingual ten-chapter tutorial, 104 career achievements, five quest medals, 20 challenges and three dedicated quest slots.
- [x] Browser interaction: completion/expiry, import/export, duplicate suppression, quota failure, career isolation, mobile bilingual views.
- [x] Bilingual README, full player guide and quest/achievement catalog.
- [ ] Choose repository visibility and licensing as owner.
- [ ] Push the package to the target repository and enable GitHub Pages.
- [ ] Run native-origin acceptance against the actual published site (`tests/native-storage-browser.py`), including quest and tutorial reload checks.
- [ ] Verify URL, both languages, CV printing, and backups in a normal user browser.

Native local HTTP access was attempted and blocked by the test environment. Do not treat injected localStorage as actual hosted persistence.

- [x] Internet Culture collection: 40 new achievement predicates, seven secret cards, bilingual tier filters and actual interface unlock/isolation tests. 28/28 Node test files passed in batches; see docs/QA-1.0-internet.md.

- [x] Career ratings: all 27 departments, two five-year browser careers, old completed save, leaderboard and chapter retention, quest isolation, bilingual and mobile checks.
