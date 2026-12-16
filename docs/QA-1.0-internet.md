# FSIM 1.0 — Internet Culture QA

## Scope
Based on 1.0 Localized. Only achievement predicates/metadata, presentation, tests, and documentation changed. `src/engine.js` and `src/locale.js` remain byte-identical to the localized baseline. Opening experience cap (three years), opening MBA requirement (exactly three years), and in-career EMBA/DBA are unchanged. Prior 64 award IDs remain stable and five Quest medals remain separate. New 40 achievements are bilingual; seven of them are secret. Rarity tiers are design difficulty labels, not empirical player unlock rates. Total 104 career achievements + five Quest medals = 109 collectible awards.

## Results
- Final source: 28/28 distinct Node test files passed, across split executions. The first 13 passed before the combined run timed out; remaining 7 + 1 + 7 passed in independent batches. No test failures were recorded. An earlier full run (before final name/metadata changes and dedicated test inclusion) completed 27/27.
- 40 isolated positive evidence fixtures and 40 fresh-game negative controls; additional boundary probes for streak gaps, repeated strategy families, reference returns, unexecuted investments, lost pitches versus client attrition, and recovery sequence. Synthetic evidence fixtures validate predicates; they do not represent 40 actual playthroughs.
- Real engine and Chromium interface: a settled wrong judgement unlocks Task Failed Successfully (not Skill Issue); three consecutive correctly reviewed cases unlock GG EZ. The browser verifies legacy archive preservation, 24-card pagination, combined filters, secret masking/reveal (reveal from a seeded archive fixture), both languages, 390px mobile layout, and Quest achievement isolation.
- The 27-department achievement evaluator tests and 60 Quest/difficulty combinations also passed as part of the existing regression suite.
- Standalone build check passed. Native browser storage and hosted deployment remain unverified; browser test uses injected HTML and simulated localStorage. No remote GitHub repository changed. No attempt was made to obtain all 40 new awards through full individual career playthroughs. The full financial game was not rebalanced.

## Replay
`npm run build && npm run check:build && npm test`

`python tests/internet-achievements-browser.py` (Playwright/Chromium installed; optional `CHROMIUM_PATH` and `FSIM_QA_OUT`).
