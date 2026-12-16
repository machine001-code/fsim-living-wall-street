# FSIM 0.14 对照试玩 / Comparative playtest

## Method

Five complete three-year careers (60 quarters): two on the released 0.13 baseline and three on the final 0.14 build. An additional three intermediate development careers were run before the final content/balance revision. Chromium + Playwright operated the actual rendered controls, including education/background setup, application, four interview answers, accepting an offer, manual research/case work, quarterly plans, end-of-career CV and JSON export. No direct edits to the game state, money, skills or performance were made. LocalStorage was mocked and HTML injected because file and HTTP/HTTPS origin navigation are blocked by the test browser policy. All five completed with no page JavaScript errors. Buttons counted exclude dropdown selection and typing, so counts are only approximate interaction measures. Seeds were 42 (quant) and 123 (audit/consulting). As choices and algorithms differ, fixed seeds do not establish identical realized market paths or a causal balance estimate.

## Results

| Build / route | Settled quarters | Final grade | Cash ($k) | Reputation | Health | Project approvals | Frozen quant reports / passed | Specialist work approved / submitted | Cases approved / submitted | Button clicks |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0.13 quant, Robin Chen | 12 | 2 | 286.89 | 60 | 95 | 6/7 | 2/0 | 0/0 | — | 63 |
| 0.14 quant, Robin Chen | 12 | 2 | 292.49 | 66 | 95 | 6/6 | 5/1 | 1/1 | — | 66 |
| 0.13 audit, Casey Lin | 12 | 2 | 93.84 | 91 | 95 | — | — | 21/24 | — | 72 |
| 0.14 audit, Casey Lin | 12 | 2 | 99.37 | 76 | 95 | — | — | 21/24 | 11/12 | 73 |
| 0.14 consulting, Morgan Wu | 12 | 2 | 189.22 | 77 | 98 | — | — | 22/24 | 11/12 | 73 |

Quant: in 0.13 there were no validated equity strategies deployed; the remaining strategy was a rates strategy. In 0.14 one validated momentum strategy deployed and remained active at the end. The final equity research-only approvals were separately labeled. Audit and consulting encountered all five types of engagement in their respective careers. Each deliberately submitted one wrong recommendation with a correct calculation in quarter 3; independent review correctly rejected it. No incorrect case was represented as approved in the CV. Financial figures are simulated, not real compensation predictions.

## Findings and decisions

- 0.13 supported real backtesting, but automated plans could finish new research before a player had an opportunity to validate it. Preserve a decision window and distinguish approval from deployment.
- The audit workbench was a succession of generic standard/deep review buttons, with 91 reputation after three years. Introduce frozen concrete calculations and judgement, and diminishing reputation gains. Keep routine work available.
- Accounting and consulting were nested under the internal investment-banking route in the entry UI. Add seven clear industry shortcuts without rewriting the save schema.
- The intermediate 0.14 test had only three templates per profession, high reputation (96/99), and repeated scenario assumptions. Increase to five templates each, decouple scenario parameters from template index, and revise reputation. Final cases covered both possible recommendations across the 96-quarter regression matrix.
- Remaining: the three-year hiring tests still generated all requested offers (3 quant, 2 audit, 2 consulting); the panel still has substantial navigation and long careers need more diverse clients. A small controlled playtest cannot establish overall balance. Native storage and deployment remain unverified.

## Reproduction

`npm test` runs all 15 engine test files including the new 96-quarter engagement test. For browser replay, install Python Playwright and Chromium; run `python tests/playthrough-browser.py final quant index.html`, or replace `quant` with `audit` or `consulting`. `FSIM_PLAYTEST_OUT` sets the output directory. The script performs UI actions and solves case math using the displayed data, and intentionally makes one incorrect conclusion. Use the actual 0.13 HTML with `old quant` or `old audit` to reproduce the baseline. Screenshots, traces and fictional final saves are generated locally and should not be committed by default.
