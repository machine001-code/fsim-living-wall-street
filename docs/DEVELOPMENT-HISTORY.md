# FSIM · Living Wall Street

**Financial Career Simulator** — Build your professional expertise, make financial decisions, and navigate a changing career and financial ecosystem.

[简体中文](../README.zh-CN.md) · [Player and deployment guide](DEPLOYMENT.md) · [Release notes](../CHANGELOG.md) · [BSIM · Living Academia](https://github.com/machine001-code/bsim-living-academia)

![Version](https://img.shields.io/badge/version-1.0-285c50) ![Platform](https://img.shields.io/badge/platform-browser-lightgrey) ![Languages](https://img.shields.io/badge/languages-English%20%7C%20中文-blue)

**Release 1.0 — Living Wall Street (consolidated edition).** The 1.01 and 1.02 development iterations are included; displayed version is 1.0 and package metadata is 1.0.0. The earlier 1.0 build is preserved as historical. Save format and storage keys are unchanged.

## Continuing 1.0 revision — independent review of all 27 roles

All 27 roles now have role-specific calculation-and-judgment cases (25 new case types with two fixed scenarios each; the existing five consulting and five audit cases are preserved). Cases use existing assignment slots and AP, with independent review and no automatic trading authority. Remove unused capital fields in 10 roles; tighten expert, pending-transfer, audit-client and private-fund permissions. 27 independent three-year engine paths and 27 three-year Chromium UI paths completed. Existing 22 regression files and one additional role-scope suite passed. See [role-by-role QA and limitations](QA-1.0-27-roles.md). This is a continuing 1.0 review build, not a final release declaration.

## Continuing 1.0 playtest revision — research desks

This is a reviewed continuation of the consolidated 1.0 build, not an assertion that every career is final. An actual three-year MFE fixed-income research playthrough revealed an inappropriate mixed-asset mandate and automatic alpha from research approvals. Fixed-income and equity research now use read-only reference sleeves; no direct capital allocation or automatic live strategy is created. Corporate-credit reports can freeze a relative-value thesis versus a matching-maturity government bond and receive a one-year review. Historical settlements remain unchanged upon import. See [playtest evidence and limitations](QA-1.0-research-review.md).

## Prior consolidated release improvements

- Reconcile the first rebalance's notional turnover when sleeve capital changes; account for one-time liquidation costs after retirement, replacement or risk suspension. Employer-level corrections affect future simulated fund returns only. Historical reports and settled periods are untouched. Normalized strategy returns and model costs remain separate from fund-level adjustments; replacement does not net orders across models.
- Make upcoming promotion requirements explicit. Correct strategy lifecycle counts to reflect prospective validation and capital approval, not research closure alone.
- Reject malformed saves without propagating validation exceptions. Retain the existing three save slots, JSON backup and in-memory write-failure protection.
- See [final verification](QA-1.0-final.md) for the previous consolidated build. The continuing review above is the latest test report. Native origin persistence and GitHub Pages remain unverified.


## Included development update 1.02

- Preserve normalized model positions across quarterly settlements; estimate actual position changes rather than repeated empty-book entries.
- Same-family overlapping revealed holdouts require six months of prospective validation before funding.
- Automatic risk suspension after current drawdown of 8% or three consecutive losing quarters with cumulative loss of at least 3%. Review future allocation, replacement or retirement.
- New surveillance dashboard and action reminders. Historical reports remain unchanged.
- [1.02 QA report](QA-v1.02.md): 20/20 regression files, a five-year MFE UI playthrough and a separate three-quarter prospective experiment.

## Previous 1.01 features

- One active model per strategy family in the quantitative strategy research department. A validated newer version is a candidate, not incremental alpha. Historical reports remain immutable.
- Weight and capacity constraints: 100% aggregate, 50% per sleeve, 10% estimated annual volatility, 60% combined for pairs with observed holdout correlation ≥ 0.8. Unknown correlation uses a 0.5 proxy in the risk estimate. Junior changes require 1 AP and next-quarter committee approval. No adjustment rewrites a settled quarter.
- Ten quantitative model specifications: value, momentum, reversal, quality, low volatility, sector pairs, curve carry/roll-down, collateralized option volatility, risk-weighted value, and rolling ridge regression. Development/holdout and cost stress remain separate. Data are synthetic; option models do not implement dynamic delta hedging or margin.
- Research closure, unsupported hypothesis, committee rejection, validated candidate and deployment are distinct outcomes. Failed projects can be revised in a new experiment without overwriting the old report.
- Rotating technical interview and numerical case questions, compatible recruitment checkpoints, corrected instructions.
- [1.01 QA report](QA-v1.01.md). Prior version test reports below are historical, not new test results.

## Play

Download or clone this repository and open `index.html` in a modern browser. No installation, account, external API, server or build step is required to play. Select English / Chinese in the game. For consistent storage behavior, serve the repository locally using `python3 -m http.server 8000` and visit `http://localhost:8000/`.

The intended GitHub Pages address, once enabled, is `https://machine001-code.github.io/fsim-living-wall-street/`. See [deployment](DEPLOYMENT.md). Publishing this repository alone does not establish a live site.

## The game

Begin with a 2020 undergraduate graduation. Spend 20 background points on educational preparation, previous employment, internships and talents. Apply to financial institutions, complete interviews, compare offers and start a three-, five- or ten-year career from the actual employment date; completed careers can extend up to twenty years. The 16 fictional universities are shared with BSIM.

| System | Gameplay |
| --- | --- |
| Career and recruitment | 22 fictional employers, 27 specialist roles across asset management, quantitative finance, investment banking, private equity, venture capital, consulting and accounting/audit. |
| Education | 36 undergraduate majors, graduate specialization, MBA/EMBA/DBA applications, employer sponsorship, coursework, tuition and time costs. |
| Professional development | Six broad domains, a 30-node financial knowledge atlas, 24 practical techniques, qualifications and role-specific tasks. |
| Financial work | Company research, DCF, equity positioning, quantitative development/holdout backtesting, bond valuation and transaction models. |
| Living ecosystem | 110 simulated professionals, mentorship, cooperation, promotions, hiring and internal mobility, team staffing and departmental costs. |
| Independent practice | Found an advisory business or asset manager, win clients, manage costs and staff, keep corporate and client assets separate, or close the business and return to employment. |
| Specialist track | Earn a senior/principal specialist appointment without taking on line management. |
| Decision-first play | Discretionary business choices, optional quarterly plans and annual fast-forward, with career-risk interruptions. |
| Records | Professional career profile, education and project history, printable CV, three independent local career slots and JSON save import/export. |

The current model uses synthetic markets, not historical data, despite the 2020 graduation anchor. Role permissions and funding constrain investment and management actions. Failed validation is not equivalent to a deployable strategy.

## Development

```sh
node build.js     # Rebuild standalone index.html
npm test          # Run all engine regression tests (Node.js 20+)
npm run test:labs  # Targeted professional research tests
```

There are no npm runtime dependencies. Browser checks are optional and require Python, Playwright and Chromium. See [test documentation](DEPLOYMENT.md#verification) and [TEST-RESULTS.txt](TEST-RESULTS.txt). Some historical UI tests use older selectors.

```text
index.html          Standalone playable build (committed)
src/engine.js       Simulation state, domain models and rules
src/ui.js           Bilingual browser UI
src/style.css       Styles
build.js            Dependency-free build script
package.json        Local development commands
tests/              Engine tests, browser checks, synthetic fixtures
docs/               Release history, audit and deployment guide
.nojekyll           Static GitHub Pages configuration
```

When changing source, rebuild `index.html` and commit it with the source and tests. No GitHub Actions workflow is necessary for branch-based Pages deployment.

## Privacy and limitations

Save data resides in browser-local storage. Export a JSON backup before clearing browser data, switching browser/origin, or updating. Saves are not automatically synchronized; this project does not need or upload real financial data, personal CVs or API keys. Test fixtures represent fictional game records. Do not commit personal save files.

FSIM is an independent educational/entertainment simulation. All firms, securities, fees, compensation, markets and outcomes are fictional. It is not financial, career, academic, or legal advice. The initial version is not a complete trading or enterprise-management simulator; see the [model limitations](RELEASE-v0.11.md#model-limitations).

No redistribution license has been chosen for this initial repository. Public visibility does not itself grant a general open-source license. The project owner can choose one separately.

## New in 0.16

- Employer-specific vacancies, synthetic candidate rankings, and five-question specialist interviews with a numerical case; the initial application and external mobility markets share competitive screening. Correct answers do not guarantee an offer.
- Cumulative fatigue reflects workload, work plans, study and recovery, affecting health and next-quarter action capacity.
- PE/VC fund terms: six-year investment period, ten-year maturity, limited extension, LP commitment raises, capital calls, final distribution and 20% carry over an 8% compounded hurdle; simplified employer GP participation, indicative fund IRR, successor vintage. No personal entitlement to employer funds.
- Client pitches, ongoing service, annual renewal, attrition and earned department revenue. Eight initially available private-company profiles plus four later entrants; acquisition, IPO and failure events affect VC holdings.
- Five grouped navigation sections and nine career achievements with a separate local career collection. Existing degree and background rules retained.
- [Release QA](QA-v0.16.md): 17 engine test files, 81 long-career simulations, two complete three-year UI playthroughs. Native-origin persistence and live hosting remain unverified.

## New in 0.12

- Cross-department hiring, four-question interviews, written offers and one-step salary negotiation.
- Voluntary career breaks and conditional involuntary separation, with unpaid quarters, severance, and re-employment.
- Four-quarter management mandates measured against actual department deliveries and P&L.
- A decision-first overview, true experience accounting and gap-aware CV dates.

See [v0.12 design and limitations](RELEASE-v0.12.md).

## New in 0.13

- Senior specialist appointments with practical experience requirements and distinct permissions.
- Independent advisory and asset-management businesses with client selection, delivery, costs, corporate cash and liquidation. Asset mandates have distinct client balances and actual simulated turnover costs.
- Optional extensions to 15 and 20 years; three local save slots with legacy slot-one compatibility.
- Fourteen engine regression suites and targeted browser tests.

See [release details](RELEASE-v0.13.md) and [1.0 acceptance criteria](ROAD-TO-1.0.md).

## New in 0.15

- Employer PE and VC fund books: called and uncalled commitments, paid-in capital, NAV, distributions, realized gains/losses, DPI, RVPI and TVPI.
- PE funding checks and portfolio-aware quarterly plans; junior staff may submit capital-call and exit proposals, subject to independent committee approval. Unfunded closings are distinguished from rejected projects.
- VC: freeze a financing model, propose investment, receive committee approval, inject capital, track ownership, follow-on rounds, external dilution, write-offs and exits. Fund proceeds are separate from personal savings.
- More gradual departmental reputation growth; all existing career horizons and legacy save history preserved.
- See [release details and limitations](RELEASE-v0.15.md) and [QA report](QA-v0.15.md).

## New in 0.14

- Five audit and five consulting engagement templates with changing fictional client facts. Calculate the result and recommend an action; a frozen memo replaces one ordinary deep-review assignment (2 AP). Quarter-end review checks the calculation and recommendation separately. No signing-auditor authority is granted.
- Diminishing reputation gains for routine service work and reviewed cases; case-based professional achievements and department contribution accounting.
- A newly opened equity-factor project is left at the final review stage for a validation decision before automated completion in the following quarter. Annual fast-forward pauses when a new validation opportunity arises. Manual research-only submission remains possible.
- A strategy lifecycle panel and CV/history labels distinguish approved research from validated, deployed equity strategies. Seven industry shortcuts simplify role entry.
- Fifteen engine test files passed; five complete comparative browser careers (60 settled quarters) documented in [playtest report](PLAYTEST-v0.14.md). Native-origin storage and GitHub Pages remain unverified.

See [release details](RELEASE-v0.14.md).
