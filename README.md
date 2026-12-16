# FSIM · Living Wall Street

**Financial Career Simulator — Version 1.0**  
Build expertise, make financial decisions, and navigate a living professional ecosystem.

https://machine001-code.github.io/fsim-living-wall-street/

[简体中文](README.zh-CN.md) · [Player guide](docs/HOW-TO-PLAY.md) · [Deployment](docs/DEPLOYMENT.md) · [Release QA](docs/QA-1.0-public.md) · [Changelog](CHANGELOG.md)

![Version](https://img.shields.io/badge/version-1.0-285c50) ![Platform](https://img.shields.io/badge/platform-browser-lightgrey) ![Languages](https://img.shields.io/badge/languages-English%20%7C%20中文-blue)

## Play

Open `index.html` in a modern browser. No installation, account, external API, or build step is needed. For consistent browser storage, serve the files on a stable origin, e.g. `python -m http.server 8000`. Switch between English and Chinese using the header. Export JSON backups regularly; local-file saves do not automatically move to a website origin. Import only your own or trusted save files.

This is the consolidated 1.0 public-release package, including the development iterations 1.01–1.02 and later role reviews. The displayed version is **1.0**; package version is **1.0.0**. Previous historical builds are not overwritten. A live GitHub Pages site and native browser persistence still require acceptance on the deployment origin.

## Explore a career

Choose among 27 roles, 7 industries, 22 fictional financial institutions, and 16 universities shared with [BSIM · Living Academia](https://github.com/machine001-code/bsim-living-academia). Build a CV with a 20-point background budget; undergraduate graduation is June 2020. Education and prior employment set your actual entry date. Apply to employers and compare offers, then play a 3-, 5-, or 10-year career, extendable to 20 years.

| Career system | Highlights |
| --- | --- |
| Research | Ten quantitative model designs; development and holdout tests; prospective validation; strategy versions, risk limits, capacity, turnover, and execution costs; corporate DCF and bond relative-value research. |
| Investments | Authorized multi-asset and equity allocation; PE/VC investment committees, capital calls, holdings, exits, fund terms, IRR and simplified carry. |
| Advisory and controls | Transaction modelling, client cases, department-specific numerical and judgement exercises, professional reviews, and client relationships. |
| Professional growth | Domain knowledge, technique proficiency, mentors, colleagues, interviews, promotions, career mobility, independent specialist tracks, and entrepreneurial paths. |
| Education | MBA, EMBA, DBA and other academic backgrounds; employer-sponsored study, school and concentration selection, coursework and AP/health costs. |
| Career record | LinkedIn-inspired CV, qualifications, dates, professional outcomes, three independent saves, recruitment checkpoints and JSON backup. |

**Decisions first, execution second.** Make substantive professional decisions yourself; a quarterly work plan handles routine actions. Roles have different permissions, and a reviewed research report is not a trading mandate.

## What's new in this public package

- All 27 roles have specialist cases. For the 25 recently added case types, two economic archetypes rotate through six scenario scales, giving twelve distinct numerical contexts in a twelve-quarter career. The five original consulting and five audit types remain. Frozen legacy cases retain their original facts.
- New equity views use mutually exclusive benchmark-relative price-return bands: outperform above +5 percentage points, neutral within ±5, underperform below −5. Previously frozen views retain their original review rules.
- Pending internal transfers block new discretionary approvals and equity views, while existing applicable equity positions continue to settle.
- Export and import unfinished recruiting as a separate JSON checkpoint, even after a storage write failure. Importing recruiting never overwrites the saved career. Invalid imports are rejected. Save and recruiting backup support includes three slots.

## Build and verify

The game source is plain HTML/CSS/JavaScript, with a deterministic Node.js build.

```sh
npm run build
npm run check:build
npm test
```

Browser acceptance scripts are described in [deployment instructions](docs/DEPLOYMENT.md). Read the [current QA report](docs/QA-1.0-public.md) for actual evidence and remaining deployment gates. The 27 role playthroughs are automated interface tests, not 27 independent human playthroughs. An additional MFE run uses decisions from the visible interview and development-sample information.

## Scope and limitations

All market paths, financial statements, institutions, salaries, hiring outcomes and rules are fictional simplified simulations. This is a game, not investment, career, accounting, admissions or legal advice. Not every role has a separate full-scale production workflow: some role-specific exercises model limited professional judgements; order-level trading, dynamic derivatives hedging, full accounting/audit evidence chains and fund legal structures are simplified or not included. Original historical notes are retained in [development history](docs/DEVELOPMENT-HISTORY.md). Native cross-refresh and browser-restart persistence on an actual origin and GitHub Pages deployment must be tested independently before declaring the hosted website accepted. No general redistribution license is asserted by this package; choose licensing before public source publication if desired.
