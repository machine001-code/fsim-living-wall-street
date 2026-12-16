# FSIM 1.0 — Career rating QA / 生涯评分验收

Base: Internet Culture Edition; `src/engine.js` byte-identical. The displayed release remains 1.0. Rating formula version 1 is a new pure evaluator in extras.js. Changes are in extras.js, UI, CSS, tests, documentation and generated index. No finance or achievement rules changed.

## Results / 结果

- Complete Node regression: **29/29** files passed (51–53 seconds). Rating-specific test covers all 27 departments × 12 settled quarters (324 quarters), deterministic bounded calculation, score sum, read-only evaluator, actual good/wrong/idle paths, grade boundaries, legacy records, and two chapter snapshots. Prior 28 regression files passed, including quests and opening rules. After final tutorial text change, extras.test.js passed again. Final UI verified separately.
- Matched multi-asset engine cases: correct case work 94.9/S, wrong case work 59.5/C, idle quarters 33/D. These are scripted controlled gameplay paths, not a survey of actual human player scores. The 27 systematic correct-case paths ranged from 82.2 to 96.2 (4 A, 23 S); no S+.
- Full Chromium browser careers from recruitment (test answer keys for interview; business case calculations based on visible inputs), 20 quarters each: multi-asset 84/A (3y), 80.8/A (5y); audit 95.3/S (3y), 94.1/S (5y). Two deliberate erroneous case judgments were detected, two resume checkpoints verified. Both careers retained their 3-year score after extension. A quest action did not alter the normal-career archive.
- Existing completed MFE save rated without replay: 85.3/A, work 20.4/30, career 17.9/20, growth 17/20, health 15/15, finance 10/10, goal 5/5. Ending: Touch Grass: Success Edition / 工作生活两不误. Final browser verifies completed legacy import, one full score panel, language switch, mobile overflow, local sorting of 3 entries for three years and 2 for five years, restoring an earlier stage preserves the later one, and in-progress scores are provisional and not archived.
- Final standalone build equals source, no new dependencies. Existing 104 career achievements, 5 quest medals, 20 quests and opening restrictions remain.

## Limitations / 限制

Scoring thresholds and weights are game design choices, not empirical labor-market metrics. Scores are partially normalized for duration, entry grade and earning capacity; roles, opportunities and random events are still not perfectly comparable. Older saves with missing starting records use a starting-cash estimate. Prior completed chapters without a saved snapshot cannot be reconstructed. The local leaderboard is not tamper resistant or online. Browser tests use page injection with mocked localStorage; native-origin persistence and online deployment are not verified. No remote repository changed. The existing financial engine remains unmodified. The final tutorial copy was retested with the extras test; the 29/29 suite ran before that text-only change.

## Reproduce / 复现

`npm run build && npm run check:build && npm test`.
`FSIM_QA_OUT=<qa-dir>/browser python tests/career-rating-browser.py multi audit` performs both full UI careers. `FSIM_QA_OUT=<qa-dir> python tests/career-rating-archive-browser.py` uses `legacy-MFE-save.json` and the two browser-produced save pairs in the supplied evidence archive. Browser requires Playwright/Chromium. Test fixtures and screenshots in evidence zip are not included in the game or deployed site.
