# FSIM 1.0 — Learning, achievements and quests: release QA

## Scope

This build extends the verified 1.0 Public package without modifying `src/engine.js` or the regular career save schema. The engine file was compared byte-for-byte against the baseline. `src/extras.js` contains pure tutorial content, achievement metrics, quest templates and save validation; `src/ui.js` contains the separate storage and interface. The displayed game version is 1.0. Package version is 1.0.0. Previous releases remain independent.

## Results

| Test | Result |
| --- | --- |
| Final combined engine regression | 26/26 passed (24 original + 2 new test files) |
| `tests/quests.test.js` | All 20 templates × 3 difficulties (60 combinations) completed using legitimate engine actions, deterministic seed 42 |
| `tests/extras.test.js` | Passed: bilingual content, unique IDs, achievement evaluators in all 27 roles over four quarters each, real case approval/expiry, malformed challenge backups, random draw avoiding repeat, technique growth and minimum settlement |
| `tests/extras-browser.py` | Passed twice, including final UI build |
| Standalone build vs source | Identical (`node build.js --check`) |
| Native local HTTP navigation | Blocked by browser environment (`net::ERR_BLOCKED_BY_ADMINISTRATOR`); not passed |
| Actual GitHub Pages deployment | Not performed |

The final combined `npm test` run passed 26/26 test files. The 60 combinations are deterministic **engine** tests, not 60 human playthroughs; the solvers submit correct calculation/decision test fixtures or valid engine research and professional operations. A first probe found a technique prerequisite issue in the test strategy and a VC test strategy that attempted duplicate new investments; tutorial hints were improved and the solvers adjusted to accessible Python practice and distinct eligible startups. The normal financial engine was not changed to make challenges easier. A correct strategy in one seed does not guarantee success for every seed: VC investment committees, client acquisition and market events retain their simulated uncertainty. The original baseline evidence for 27 complete three-year role interface tests and 81 long-run stress simulations is retained in `docs/QA-1.0-public.md`; those exact full browser/stress campaigns were not repeated in this extension iteration.

## Actual browser interaction

Chromium with injected HTML and a simulated localStorage implementation exercised:

- All ten tutorial chapters and their stored read progress; switching Chinese/English without changing the active lesson; desktop and 390px mobile layouts.
- An ordinary imported valid new career, submitted a numerical case and settled one quarter: first career achievement unlocked before chapter end. The career archive remained empty at that point.
- A freshly started allocation quest (relaxed): submit two approved cases, pause/resume after one, export JSON and import to a separate quest slot, complete the challenge.
- Separate quest result archive and no double credit for a reimported completed run; deleting the quest slot preserves the completion record. Career and career-achievement bytes remained unchanged.
- An advanced audit quest with no submitted specialist cases: exact four-quarter timeout, no success, and no extension or yearly fast-forward.
- A quant research quest: two distinct frozen signals; a technique quest: four Python practices; a credit quest: actual four-quarter maturity review; a VC quest: actual new committee-approved investment. These four paths used legitimate deterministic preset quest imports, then UI actions (not forced state changes).
- Simulated storage quota failure: current quest exported from memory at the latest quarter, recovered in the same slot when writes became available; invalid difficulty backup rejected without overwriting the target slot.
- Both tutorial and quest lobby languages plus achievement layout on mobile, no document-level horizontal overflow; no page JavaScript errors in the tested path.

## Reproduce

```sh
npm run build
npm run check:build
npm test
python tests/extras-browser.py
```

Browser test requires Python Playwright and Chromium (`CHROMIUM_PATH` if different). `FSIM_QA_OUT` selects evidence directory. Prior QA files and regression fixtures are retained. The current evidence includes screenshots, JSON test fixtures and browser logs. Test the deployed origin with `tests/native-storage-browser.py` before claiming durable browser persistence; the injected storage tests do not establish native-origin persistence. Collections, tutorial reading progress and quest slots use browser-local storage. No live GitHub repository or website was modified in this task.

## Simulation limits

All institutions, salaries, securities, financial data, hiring and investment outcomes are simulated. Quests focus on specific professional actions and have preset CVs; no separate production-scale employer systems or human-reviewed case scoring were added. Difficulty changes objective counts and deadlines, not core financial mechanics or AP. Career and quest collections are stored locally; they are not synchronized across devices. Individual career/quest backups recover their supported records but do not contain the whole browser collection. The recent quest log retains 120 outcomes plus the latest older successful representative for any missing quest/difficulty pair. Native browser persistence, CV printing and actual website deployment remain independent acceptance gates.
