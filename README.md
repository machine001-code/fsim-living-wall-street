# FSIM · Living Wall Street

## Opening eligibility

Opening profiles permit no more than three full-time years, including pre-doctoral research assistantships. MBA (including a prior MBA before a PhD) requires exactly three years. EMBA and DBA are not opening degrees; they remain employer-sponsored in-career options. Existing accepted career saves retain their original background. Old unaccepted applications that violate the new limits must be recreated.

**Financial Career Simulator — Version 1.0**  
Build expertise, make financial decisions, and navigate a living professional ecosystem.

[简体中文](README.zh-CN.md) · [Player guide](docs/HOW-TO-PLAY.md) · [Deployment](docs/DEPLOYMENT.md) · [Release QA](docs/QA-1.0-academy.md) · [Quests & achievements](docs/QUESTS.md) · [Changelog](CHANGELOG.md)

![Version](https://img.shields.io/badge/version-1.0-285c50) ![Platform](https://img.shields.io/badge/platform-browser-lightgrey) ![Languages](https://img.shields.io/badge/languages-English%20%7C%20中文-blue)

## Play

Open `index.html` in a modern browser. No installation, account, external API, or build step is needed. For consistent browser storage, serve the files on a stable origin, e.g. `python -m http.server 8000`. Switch between English and Chinese using the header. Export JSON backups regularly; local-file saves do not automatically move to a website origin. Import only your own or trusted save files.

This is the consolidated 1.0 public-release package, including the development iterations 1.01–1.02 and later role reviews. The displayed version is **1.0**; package version is **1.0.0**. Previous historical builds are not overwritten. A live GitHub Pages site and native browser persistence still require acceptance on the deployment origin.

## Play modes, learning and achievements

- **Full career**: create an editable CV, compete for an offer and develop a 3-, 5- or 10-year career, extendable to 20 years.
- **Quest mode**: 20 focused challenges in four categories, three difficulty levels, a preset valid employee, a fixed deadline and normal engine actions. Choose a task or draw a random one. Three dedicated quest saves, independent JSON exports/imports, real objective progress and a separate quest history protect your regular career slots. Quests start directly in the selected department; ordinary careers still require recruiting.
- **Interactive Academy**: three independently saved, bilingual, seven-stage guided role practices using the actual hiring, case, AP, planning and settlement engines. Includes feedback, formula hints, a knowledge check and independent JSON backup. No regular career or Quest rewards. [Academy guide](docs/ACADEMY.md).
- **Learning centre**: ten bilingual chapters, visible reading progress, language switching without losing your place, contextual page shortcuts and a beginner quest shortcut. Accessible from the header even during an interview.
- **Achievements**: 104 career achievements in seven categories, with requirements and progress, secret reveals, tier/category/status filters and paginated cards, unlocks recorded before chapter completion, historical achievement migration, and five separate quest medals. Achievement and quest collections use browser-local storage; career/quest JSON backups can recover eligible records, but they do not automatically synchronize the entire collection across devices.

See [Quests and achievements](docs/QUESTS.md) for the full quest catalog and rules.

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

## Previous public-release improvements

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

Browser acceptance scripts are described in [deployment instructions](docs/DEPLOYMENT.md). Read the [current QA report](docs/QA-1.0-internet.md) for actual evidence and remaining deployment gates. The 27 role playthroughs are automated interface tests, not 27 independent human playthroughs. An additional MFE run uses decisions from the visible interview and development-sample information.

## Scope and limitations

All market paths, financial statements, institutions, salaries, hiring outcomes and rules are fictional simplified simulations. This is a game, not investment, career, accounting, admissions or legal advice. Not every role has a separate full-scale production workflow: some role-specific exercises model limited professional judgements; order-level trading, dynamic derivatives hedging, full accounting/audit evidence chains and fund legal structures are simplified or not included. Original historical notes are retained in [development history](docs/DEVELOPMENT-HISTORY.md). Native cross-refresh and browser-restart persistence on an actual origin and GitHub Pages deployment must be tested independently before declaring the hosted website accepted. No general redistribution license is asserted by this package; choose licensing before public source publication if desired.


### Meme achievements / 华尔街梗成就
104 career achievements (64 retained + 40 new internet-culture achievements), five separate quest medals, four designed rarity tiers and seven secret achievements. / 保留64项成就，新增40项互联网梗成就，四档稀有度、七项隐藏成就和五项独立任务奖章。

## Career ratings and local Hall of Fame

Completed career chapters receive a 0–100 rating, S+ through D, a playful ending title, six component scores and improvement feedback. Preview in Career Record after one settled quarter. The rating is a game metric: professional results (30), progression (20), growth (20), wellbeing (15), personal finances (10), personal objective (5). No score from achievement counts or employer AUM. Same-length local leaderboard retains separate completed chapter results, including earlier stages on extension. A completed legacy save can be rated when resumed; missing prior chapter scores are not fabricated. Quest results remain separate. See `docs/CAREER-RATINGS.md`.
