# FSIM · Living Wall Street

**Financial Career Simulator** — Build your professional expertise, make financial decisions, and navigate a changing career and financial ecosystem.

[简体中文](README.zh-CN.md) · [Player and deployment guide](docs/DEPLOYMENT.md) · [Release notes](CHANGELOG.md) · [BSIM · Living Academia](https://github.com/machine001-code/bsim-living-academia)

![Version](https://img.shields.io/badge/version-0.11.0-285c50) ![Platform](https://img.shields.io/badge/platform-browser-lightgrey) ![Languages](https://img.shields.io/badge/languages-English%20%7C%20中文-blue)

**Initial repository release: 0.11.0 (development preview).**

## Play

Download or clone this repository and open `index.html` in a modern browser. No installation, account, external API, server or build step is required to play. Select English / Chinese in the game. For consistent storage behavior, serve the repository locally using `python3 -m http.server 8000` and visit `http://localhost:8000/`.

The intended GitHub Pages address, once enabled, is `https://machine001-code.github.io/fsim-living-wall-street/`. See [deployment](docs/DEPLOYMENT.md). Publishing this repository alone does not establish a live site.

## The game

Begin with a 2020 undergraduate graduation. Spend 20 background points on educational preparation, previous employment, internships and talents. Apply to financial institutions, complete interviews, compare offers and start a three-, five- or ten-year career from the actual employment date. The 16 fictional universities are shared with BSIM.

| System | Gameplay |
| --- | --- |
| Career and recruitment | 22 fictional employers, 27 specialist roles across asset management, quantitative finance, investment banking, private equity, venture capital, consulting and accounting/audit. |
| Education | 36 undergraduate majors, graduate specialization, MBA/EMBA/DBA applications, employer sponsorship, coursework, tuition and time costs. |
| Professional development | Six broad domains, a 30-node financial knowledge atlas, 24 practical techniques, qualifications and role-specific tasks. |
| Financial work | Company research, DCF, equity positioning, quantitative development/holdout backtesting, bond valuation and transaction models. |
| Living ecosystem | 110 simulated professionals, mentorship, cooperation, promotions, hiring and internal mobility, team staffing and departmental costs. |
| Decision-first play | Discretionary business choices, optional quarterly plans and annual fast-forward, with career-risk interruptions. |
| Records | Professional career profile, education and project history, printable CV, local storage and JSON save import/export. |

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
