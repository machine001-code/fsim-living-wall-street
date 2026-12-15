# FSIM · Living Wall Street 0.11.0

金融职业模拟器 / Financial career simulation. Open `index.html` in a modern browser. Offline, bilingual, no API key or backend. Export your existing JSON save before upgrading; old saves migrate without rewriting past outcomes.

## 0.11 — Professional Research & Business Modelling

The 2020 undergraduate graduation date, existing 27 specialties, 22 firms, 16 schools, background points, skills, executive education and professional CV remain. DBA/MBA/EMBA retain the 0.10 application, coursework, workload and degree rules; no new dissertation system.

- **Quant research:** 36 synthetic stocks, 6 sectors, point-in-time value/momentum/reversal signals, 48-month rolling sample (36 development / 12 holdout), monthly or quarterly rebalance, tail selection, turnover-based costs, annualized performance, Sharpe, drawdown and double-cost test. Preview does not mutate RNG or reveal the holdout. Freeze one report per specialty desk and quarter for 1 AP. New core alpha research projects (value/momentum/reversal) require a validated report AND normal project approval for deployment; untested/rejected validation can still produce internal research, not a live strategy. Approved validated strategies contribute bounded simulated forward returns to the existing alpha engine; each forward quarter starts a fresh research portfolio. Rates projects and older strategies retain their previous engine.
- **Fixed income:** virtual government and corporate bonds; 2/5/10-year maturities, quarterly coupons, yield/spread, exact discrete discounted cash flows, modified duration, convexity, DV01 and joint rate/spread stress. Frozen studies are reviewed four quarters later with coupon income and shortened maturity. These are mark-to-market research reports, not bond trading authority.
- **Transaction lab:** M&A purchase value/premium/synergies, listed equity issuance/dilution, DCM/refinancing and coverage, buyout LBO five-year base/downside, growth equity minority subscription, infrastructure project finance and VC financing/runway. Eligible project-linked studies affect independent approval; approved IB transactions compute modeled fees, and approved PE commitments draw the proposed ticket from fund capital and use issuer-linked valuations. Standalone studies do not authorize fees or investments. VC is a research workflow, not a full venture fund ledger. A listed equity case is modelled as follow-on issuance, not a fictional IPO.
- **Professional evidence:** frozen assumptions and outcomes persist, improve technique, appear in project context and CV. Automatic plans never choose these discretionary assumptions. Preview free, freeze 1 AP; no repeat submissions within the quarter. 
- **Career risk:** sustained weak results open a performance improvement review. Annual promotion/intermediate appointment paused and annual bonus factor 0.85 while active; trust recovery and actual performance close the review. This does not implement layoff/unemployment. Annual fast-forward stops on a newly opened review.

## How to play

Open the game, choose an eligible role, finish recruitment, and enter the Professional research lab from the sidebar, the overview or an active project. Change assumptions freely; freeze your choice to record evidence. Then use the normal project desk, quarterly strategy and career systems. The career clock starts at actual employment after a 2020 undergraduate graduation.

## Build & verification

`node build.js` regenerates standalone HTML from `src/engine.js`, `src/ui.js`, and `src/style.css`.

`node tests/labs.test.js` exercises the research mechanics. `python tests/labs-browser.test.py` exercises the UI with Playwright/Chromium. The earlier JS tests are retained. See TEST-RESULTS.txt. Older browser scripts may use historical selectors. Native local-file navigation is blocked by the test environment; browser UI tests use injected local storage, so native storage and online deployment are not verified.

## Model limitations

All entities and returns are fictional synthetic simulations, not historical 2020+ data or actual trading/advice. Rolling holdout windows overlap; tests can be reused across quarters, not statistically independent studies. No borrow fee, margin, default/call/accrual model or full live trading execution, no separate bond book. Financing/valuation scenarios simplify cash flow, accounting and legal structure. Portfolio and fees are educational mechanics; not investment or employment forecasts. No standalone VC capital deployment, unemployment, or real-world regulatory credentials. Existing generic workflows for other project types remain.
