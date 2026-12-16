# FSIM 1.0 — Academy release QA / 互动教程验收

## Scope

Baseline: 1.0 Scoring. `src/engine.js`, `src/extras.js` and `src/locale.js` are byte-identical to the baseline. New `src/academy.js` plus UI/build/CSS changes and documentation. The game version remains 1.0. No remote repository was modified.

## Node regression: 30/30 files

The initial combined run timed out after reporting 15 successful files, zero failures. Remaining files were rerun in two batches (8/8, 7/7). All 30 distinct test files reported pass. The new `academy.test.js` covers all three role tracks: valid entry, real application and five-question interview, wrong-answer retry, wrong professional conclusion, actual quarter review, deterministic redo, optional AP-consuming technique practice, real automatic plans, rating preview, final knowledge check, invalid action order and corrupted event log. No formal chapter is completed by Academy.

## Browser practice: 3/3

Actual Chromium DOM, using injected HTML and mock browser storage. `tests/academy-browser.py` selects interview answers using displayed question/option text, independently computes three case results using displayed facts, and completes the workflow. Cases and settlement are executed by the production engine. The final run covered:

- Asset management, MFE quant, and audit tracks complete; 15 interview answers and 9 final quiz answers; deliberately incorrect interview/quiz responses and a failed case, then successful replay.
- New page initialized with stored mock data resumes a partly answered interview. Completion records remain after restarting a practice track.
- Normal career and active Quest records are byte-for-byte unchanged on return; no normal game/achievement/Quest save is created by initial Academy-only play.
- Simulated quota failure retains current-tab state; after storage works again, progress persists. Independent JSON export/import works; malformed replay is rejected without modifying progress or existing records.
- Chinese and English, 390px viewport: no horizontal document overflow in tested screens. Mobile puts current lesson before progress checklist.
- No page errors. Screenshots, saved action log and backup are in the evidence package.

`tests/extras-browser.py` was also rerun after initial Academy integration/mobile layout work: ten chapter read progress and bilingual switch, ordinary achievement before chapter end, five existing Quest types, expiry, backup/restore, storage failure, isolation, invalid import, and mobile views passed. Final Academy backup UI was then retested in `academy-browser.py`; no core engine changed.

## Limits

Fixed instructional scenarios are chosen to teach mechanics, not to sample actual hiring difficulty; training does not implement interactive lessons for all 27 roles or advanced labs/PE/VC/company management. Reference chapters still cover those subjects. No real credential, career achievements, Quest medals, game cash or leaderboard results arise from Academy. Training rating is provisional. Native file/HTTP-origin localStorage was not independently tested in this round; browser interaction uses mock storage, and hosted deployment still requires acceptance. Future changes to engine replay may require migration. The full game remains offline-capable and all previous source and archive files are kept separate.
