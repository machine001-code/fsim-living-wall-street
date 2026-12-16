# FSIM · Living Wall Street

**Financial Career Simulator** — Build your professional expertise, make financial decisions, and navigate a changing career and financial ecosystem.

[简体中文](README.zh-CN.md) · [Player guide](docs/HOW-TO-PLAY.md) · [Deployment](docs/DEPLOYMENT.md) · [Release notes](CHANGELOG.md) · [BSIM · Living Academia](https://github.com/machine001-code/bsim-living-academia)

![Version](https://img.shields.io/badge/version-1.0.0-285c50) ![Platform](https://img.shields.io/badge/platform-browser-lightgrey) ![Languages](https://img.shields.io/badge/languages-English%20%7C%20中文-blue)

**Version 1.0.0 — standalone release. Native-origin and live Pages acceptance are still pending.**

## Play

Download or clone this repository and open `index.html` in a modern browser. No installation, account, external API, server or build step is required to play. Select English / Chinese in the game. For consistent storage behavior, serve the repository locally using `python3 -m http.server 8000` and visit `http://localhost:8000/`.

The intended GitHub Pages address, once enabled, is `https://machine001-code.github.io/fsim-living-wall-street/`. See [deployment](docs/DEPLOYMENT.md). Publishing this repository alone does not establish a live site.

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

There are no npm runtime dependencies. Browser checks are optional and require Python, Playwright and Chromium. See [test documentation](docs/DEPLOYMENT.md#verification) and [TEST-RESULTS.txt](TEST-RESULTS.txt). Some historical UI tests use older selectors.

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

FSIM is an independent educational/entertainment simulation. All firms, securities, fees, compensation, markets and outcomes are fictional. It is not financial, career, academic, or legal advice. The initial version is not a complete trading or enterprise-management simulator; see the [model limitations](docs/RELEASE-v0.11.md#model-limitations).

No redistribution license has been chosen for this initial repository. Public visibility does not itself grant a general open-source license. The project owner can choose one separately.

## New in 1.0

- Seven editable starter CVs, optional quick-entry and bilingual first-year guidance; existing custom backgrounds and genuine recruitment remain available.
- Per-slot recruiting checkpoints, validated replay, and explicit storage failure / same-tab recovery; unreadable raw save export and overwrite confirmation.
- Quarterly priorities include private-fund, client and fatigue decisions. Routine execution stays separate; default project contexts favor less recently used issuers.
- Stable identity for newly accepted careers, to distinguish independent runs with identical names and seeds.
- See [1.0 verification](docs/QA-v1.0.md) and the [player guide](docs/HOW-TO-PLAY.md).

## New in 0.16

- Employer-specific vacancies, synthetic candidate rankings, and five-question specialist interviews with a numerical case; the initial application and external mobility markets share competitive screening. Correct answers do not guarantee an offer.
- Cumulative fatigue reflects workload, work plans, study and recovery, affecting health and next-quarter action capacity.
- PE/VC fund terms: six-year investment period, ten-year maturity, limited extension, LP commitment raises, capital calls, final distribution and 20% carry over an 8% compounded hurdle; simplified employer GP participation, indicative fund IRR, successor vintage. No personal entitlement to employer funds.
- Client pitches, ongoing service, annual renewal, attrition and earned department revenue. Eight initially available private-company profiles plus four later entrants; acquisition, IPO and failure events affect VC holdings.
- Five grouped navigation sections and nine career achievements with a separate local career collection. Existing degree and background rules retained.
- [Release QA](docs/QA-v0.16.md): 17 engine test files, 81 long-career simulations, two complete three-year UI playthroughs. Native-origin persistence and live hosting remain unverified.

## New in 0.12

- Cross-department hiring, four-question interviews, written offers and one-step salary negotiation.
- Voluntary career breaks and conditional involuntary separation, with unpaid quarters, severance, and re-employment.
- Four-quarter management mandates measured against actual department deliveries and P&L.
- A decision-first overview, true experience accounting and gap-aware CV dates.

See [v0.12 design and limitations](docs/RELEASE-v0.12.md).

## New in 0.13

- Senior specialist appointments with practical experience requirements and distinct permissions.
- Independent advisory and asset-management businesses with client selection, delivery, costs, corporate cash and liquidation. Asset mandates have distinct client balances and actual simulated turnover costs.
- Optional extensions to 15 and 20 years; three local save slots with legacy slot-one compatibility.
- Fourteen engine regression suites and targeted browser tests.

See [release details](docs/RELEASE-v0.13.md) and [1.0 acceptance criteria](docs/ROAD-TO-1.0.md).

## New in 0.15

- Employer PE and VC fund books: called and uncalled commitments, paid-in capital, NAV, distributions, realized gains/losses, DPI, RVPI and TVPI.
- PE funding checks and portfolio-aware quarterly plans; junior staff may submit capital-call and exit proposals, subject to independent committee approval. Unfunded closings are distinguished from rejected projects.
- VC: freeze a financing model, propose investment, receive committee approval, inject capital, track ownership, follow-on rounds, external dilution, write-offs and exits. Fund proceeds are separate from personal savings.
- More gradual departmental reputation growth; all existing career horizons and legacy save history preserved.
- See [release details and limitations](docs/RELEASE-v0.15.md) and [QA report](docs/QA-v0.15.md).

## New in 0.14

- Five audit and five consulting engagement templates with changing fictional client facts. Calculate the result and recommend an action; a frozen memo replaces one ordinary deep-review assignment (2 AP). Quarter-end review checks the calculation and recommendation separately. No signing-auditor authority is granted.
- Diminishing reputation gains for routine service work and reviewed cases; case-based professional achievements and department contribution accounting.
- A newly opened equity-factor project is left at the final review stage for a validation decision before automated completion in the following quarter. Annual fast-forward pauses when a new validation opportunity arises. Manual research-only submission remains possible.
- A strategy lifecycle panel and CV/history labels distinguish approved research from validated, deployed equity strategies. Seven industry shortcuts simplify role entry.
- Fifteen engine test files passed; five complete comparative browser careers (60 settled quarters) documented in [playtest report](docs/PLAYTEST-v0.14.md). Native-origin storage and GitHub Pages remain unverified.

See [release details](docs/RELEASE-v0.14.md).
