# FSIM · Living Wall Street 0.10.0

金融职业模拟器 / Financial career simulation. Open `index.html` in a modern browser. No server, account, build dependencies or API key required. Chinese and English interfaces; JSON save import/export. Export a backup before upgrading.

## 0.10 — Professional Growth & Career Timeline

- 本科毕业固定为 2020 年 6 月，假定四年本科；后续学历、既往工作决定正式入职年月。MBA 默认脱产，EMBA/DBA 可与既往工作重叠；游戏内学制不代表现实院校要求。3/5/10 年生涯从实际入职开始。市场为虚构模拟，并非真实历史行情。
- Retain six broad domain skills (0–10) and add 24 practical techniques (0–100). Techniques grow through practice, projects and coursework, with separate prerequisites and diminishing gains. Strong academic foundations do not automatically confer mastery of every technique.
- Projects have case contexts, quality ceilings, distinct risk/reward trade-offs, limited polishing, stage records and independent review. These are stylized cases, not full real-world research/backtesting engines.
- Specialist recruitment uses four questions and employer-specific fit; candidates for the same specialty share an interview. This is not a complete multi-round recruiting process.
- Sponsored MBA/EMBA/DBA students choose courses and may spend additional AP preparing; coursework grades and final capstone determine degree completion. Existing funding, tuition and workload restrictions still apply.
- LinkedIn-style CV uses calendar dates and merges continuous work at the same employer; records actual completed work and clearly distinguishes study from earned degrees. Prior internship dates are not invented. Old saves derive calendar dates from their recorded background and initialize technique growth at the migration quarter without inventing past practice.
- Existing 16 schools, 22 firms, 27 specialties, NPC ecology, portfolio, management, career plans and background budgets remain available.

## Build and test

`node build.js` regenerates the standalone HTML from `src/engine.js`, `src/ui.js`, `src/style.css`.

Run individual Node tests with `node tests/growth.test.js` or all `tests/*.test.js`. See `TEST-RESULTS.txt` for verification details. Older Python browser scripts are retained as historical regression references and may require updated selectors/fixtures; the new growth browser test targets 0.10. Native browser storage, full printed CV output and online deployment have not been fully verified. Browser smoke tests use injected local storage because of environment constraints.

All institutions, company policies, salaries, prices, probabilities and dates are game assumptions. The game is educational entertainment, not investment, employment or admissions advice.
