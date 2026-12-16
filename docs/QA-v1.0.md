# FSIM 1.0.0 — Standalone release verification / 本地正式版验收

## Scope and baseline

The release is built from the complete 0.16 source, not a rewrite. The 0.16 VC and consulting browser careers were replayed before changes (24 settled quarters, same baseline outcomes). The main release work is onboarding, meaningful decision discovery, recruiting continuity, and save recovery. Existing professional systems, admissions and 2020 graduation anchor are retained. The release is designated 1.0.0 for the **standalone browser distribution**, not a certification of a deployed service.

## Changes after review

- Seven editable starter CVs, actual 20-point budget and prerequisite validation, a top-level quick entry button, role-specific first-year guidance, and a five-minute guide. Custom creation remains fully available; recruitment is never bypassed.
- Recruit checkpoints are independent of career slots. Rebuild competition results by replaying actual submitted applications and answers. Partial answers and attempt numbers survive returning to the menu. Invalid checkpoints are rejected. The initial partial-answer recovery changed the JSON shape (added nulls); the issue was reproduced and fixed before the final browser runs.
- Dashboard puts discretionary private fund, client, research, education and fatigue decisions before routine execution. Default project context selection favors less recently used targets within the available catalog. Existing project and approval records are not rewritten.
- Storage failures preserve the latest successful action in current-tab memory, show an explicit warning, and permit export and another durable write attempt. Unreadable slots can be exported as raw JSON/text; invalid imported files cannot overwrite them. Warn before unloading if unsaved memory remains. A new career's separate identity avoids merging two independent runs with identical seed/name when collecting achievements. Legacy careers retain the old identity rule.

## Final browser careers (seven roles)

Every row is a complete 12-quarter game using the actual UI. All use new editable starter CVs, the quick-entry button, normal recruitment, voluntary decisions, and a balanced/sustainable work plan. Each has one pause/resume mid-interview and one menu/resume after quarter 6. All selected answers and calculations are entered via actual DOM controls; the recruitment answer key is read as a test fixture, not an unassisted human exam. Audit and consulting numerical case recommendations are calculated from the displayed facts; one intentionally incorrect recommendation in each career is rejected. No game-state cash/skills/grade edits occur during these careers. No page errors were captured. Different backgrounds and seeds mean the rows are not comparative compensation estimates.

| Role | Offer round | Final grade (1–4) | Frozen models | Project approvals | Case approvals | Personal cash ($k) | Health | Fatigue |
| --- | ---: | ---: | ---: | --- | --- | ---: | ---: | ---: |
| Multi-asset investing | 1 | 2 | 4 | 6/8 | — | 191.13 | 100.00 | 0.00 |
| Quantitative research | 2 | 1 | 5 | 2/6 | — | 209.15 | 96.79 | 7.65 |
| M&A | 4 | 2 | 6 | 4/6 | — | 296.10 | 88.47 | 27.46 |
| PE buyout | 2 | 3 | 6 | 2/5 | — | 449.36 | 94.80 | 12.37 |
| Venture capital | 1 | 3 | 9 | — | — | 319.51 | 94.80 | 12.37 |
| Strategy consulting | 1 | 2 | — | — | 11/12 | 197.65 | 88.27 | 27.94 |
| Accounting/audit | 1 | 2 | — | — | 11/12 | 105.06 | 95.22 | 11.37 |

VC recorded 19 fund events; PE recorded 3. Strategy consulting recorded 11 client events. All seven showed chapter-end records, CVs and one completed-career collection entry, and passed a 390px mobile document overflow check in both languages. All career saves passed `inspectSave` at each quarter. The quant example did not meet its promotion objective: high-level academic preparation did not guarantee successful research. This is a valid career outcome. The 7 careers account for 84 settled quarters in the final build; the baseline and intermediate runs are not included in that total.

## Engine, stress and recovery checks

- Final `npm test`: **18/18 test files pass**, including the additional recruiting checkpoint replay and tampering tests. Legacy regression files test background, professional models, promotion, executive education, mobility, entrepreneurship, specialist tracks, clients, fatigue, private capital and fund lifecycle.
- All 27 specialist departments, 81 careers, 4,320 settled quarters: 54 ten-year and 27 twenty-year scenarios. Zero failed settlements or invalid saves. Average final health 87.15; none ended at reputation 100; 49/81 reached the highest base grade and met their promotion target. Long matrix ran after the final gameplay changes; subsequent changes were checkpoint validation and UI only. Results are not representative player statistics.
- UI storage test: imported a genuine old PE save at Q20; extended and settled with simulated `QuotaExceededError`; the durable copy stayed at the preceding quarter, while menu/resume and a JSON download recovered the latest state. A successful retry persisted the recovered state. Slot 2 was deliberately corrupted and its original bytes exported; invalid import did not overwrite it, and slot 1 remained unchanged.
- Rebuild uses only Node standard libraries; standalone HTML and packaged index are byte-identical.

## Remaining issues and scope decisions

**Not verified:** native browser localStorage across full reload/browser restart, GitHub Pages hosting, print dialog/PDF output. Browser sandbox rejects `file://` and intercepted HTTPS navigation (`ERR_BLOCKED_BY_ADMINISTRATOR`). Chromium DOM was exercised with injected HTML and simulated storage. Same-tab memory protection cannot recover data after a closed/reloaded tab if durable writes fail. Export JSON. No remote repository was created or updated in this release.

**Model limits:** synthetic markets despite the 2020 graduation anchor; finite issuers and client accounts, synthetic recruiting competitors, free entry retries; simplified PE/VC final-only carry (not full legal waterfalls), no separately tradable corporate-bond book, no real audit license or real historical market data. No additional DBA dissertation subsystem, no global city/personal-life expansion, and no BSIM save interchange in 1.0. Future depth and balance work remain possible. Seven careers are not exhaustive UI coverage of every role, 20-year path, or browser; engine coverage includes long careers but not all combinations.

## Reproduce

From the source directory:

```sh
node build.js
npm test
FSIM_QA_OUT=qa-output node tests/qa-long-v015.js
FSIM_QA_OUT=qa-output python tests/release-v1-browser.py alpha
# repeat for multi, ma, buyout, vc, strategy, audit
FSIM_QA_OUT=qa-output python tests/release-storage-browser.py
```

Browser scripts require Python Playwright and `/usr/bin/chromium` (adapt the path if needed). `qa-output/` is ignored by Git. Separate evidence archive includes final screenshots, fictional save records, traces, 81-career result matrix, and command logs. No real player financial data are needed.
