# FSIM 1.0 — Opening eligibility and localization QA

- Previous job cap: 0–3 years, applies to pre-doctoral assistantships and all other employers. New MBA and a prior MBA before a PhD require exactly 3 years. EMBA and DBA remain available only during a career.
- Engine validation and UI disabled options; if a selected MBA loses eligibility it is cleared. Historical accepted saves preserve their original backgrounds. Incompatible old pending applications cannot be continued.
- Display-only localization of fictional firms, schools, issuers/startups and common UI words; technical abbreviations, player names and stored identifiers remain intact. Not an exhaustive audit of every screen.

## Verified in this revision

- `opening-localization.test.js`: 84 job/years/degree combinations, PhD prior-MBA, no-profile bypass, four genuine old accepted save fixtures (including two-year MBA, EMBA and DBA), rejection of obsolete unfinished recruitment, institution localization.
- `education.test.js`: three full sponsored study paths, 57 education-related quarters; EMBA eligibility now obtained through actual in-career work.
- `engine.test.js`: school/degree checks, four deterministic 40-quarter careers.
- `profile.test.js`: 320 profiles and 480 full-career quarters.
- `recruiting.test.js`, `growth.test.js`, `extras.test.js`: pass.
- `quests.test.js`: all 60 fixed-seed quest/difficulty combinations pass.
- `opening-localization-browser.py`: both languages, disabled/enabled MBA and prior MBA, change in years, no EMBA/DBA option, 1–3 years for pre-doc, MFE recruitment. Uses injected DOM and simulated storage, not native-origin validation.
- `npm run check:build`: source/index consistency passes.

Full combined regression not rerun to completion; a grouped run including the long planning test timed out before it finished. Earlier release reports remain historical. No remote deployment.
