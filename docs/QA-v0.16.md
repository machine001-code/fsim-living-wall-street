# FSIM 0.16.0 — P0/P1 release QA

## Implemented scope

| Workstream | Verified implementation | Limitations |
|---|---|---|
| Hiring | Employer vacancies, deterministic synthetic candidate ranks, changing competition by attempt, five specialist interview questions including numerical case, external mobility competition | Candidates are simulated scores, not individual NPCs. Entry retries remain free; limited case bank. |
| Workload | Persistent fatigue, recovery, health and AP effects; school commitments retained | Parameters are game assumptions, not medical or real labor estimates. |
| Fund terms | 6-year investment period, 10-year maturity, one-year extension, additional commitment request, capital call, closing/successor, employer GP share, indicative annual IRR, carry | Simplified whole-fund final-only 20% carry above compounded 8% hurdle; no catch-up, clawback, full LPA, or personal GP entitlement. GP participation is within the total paid-in ledger, not a new personal contribution. |
| Clients | Eligible roles can pitch and service employer accounts; delivery affects relationship, fee income and four-quarter renewal; handover on departure | Three accounts per eligible department/employer; competitors are synthetic. No universal cross-firm account ownership simulation. |
| Enterprise | Eight initial private company profiles (including two originals); four later entrants; financing, acquisition, IPO, failure; VC cash settlement | Finite catalog; terminal events use simplified scenarios, not a full listed-company lifecycle. |
| Navigation and collection | Five grouped sections, nine achievements, local archive of completed/extended careers | Browser-local collection; not a cloud account. |

## Final verification

- `npm test`: **17/17** engine test files passed. See `REGRESSION-v0.16.txt`. Previous recruiting and migration assertions were updated to reflect competition, five questions and additive company migration. Historical company records are preserved, rather than requiring the catalog to stay fixed.
- Long matrix: **81 careers, 4,320 settled quarters, zero settlement or save-validation issues**. Covers all 27 specialist departments; 54 ten-year and 27 twenty-year careers. Final average health 87.15 (v0.15 comparable matrix 98.67); min 79.87, max 100. No final reputation of 100. These are synthetic scenarios with selected strategies, not a population estimate.
- Recruitment: 252 perfect-answer interview attempts, 183 offers and 69 declines. This is a selected fixture, not the general acceptance probability. The competitive case is separately tested with wrong answers.
- Three-year matched-background workload comparison (both employer and plan vary): high-pressure Meridian / delivery fatigue 40.92, health 82.81; Cedar / sustainable fatigue 17.72, health 92.56.
- Client lifecycle fixture: one win, seven renewals, $1.24M earned department fees across 32 quarters, plus handover validation.
- Fund lifecycle fixture: two additional commitments across two vintages, one close and one successor; first close Q40, IRR 3.77%, TVPI 1.383x, carry zero. Natural fund runs did not generate positive carry above hurdle in these samples; controlled accounting verified a positive case. At $100M contributed initially and $250M cash at year ten, compounded preferred amount $215.8925M, carry $6.8215M, remaining distribution $243.1785M. This controlled example is not a playthrough result.
- Actual browser controls: two three-year careers, VC and consulting, 24 quarters. Both created their character, submitted five interview answers, accepted an offer, made fund/client choices and completed career. Both restored identical saved state at quarter 6, displayed final career collection, and had no page errors. Checked a 390px mobile viewport for document overflow. VC end: health 94.80, fatigue 12.37, 19 fund events. Consulting end: health 88.05, fatigue 28.46, 14 client events. These are all synthetic game outcomes.

## Reproduce

```
npm run build
npm test
FSIM_QA_OUT=qa-output node tests/qa-long-v015.js
FSIM_QA_OUT=qa-output python tests/readiness-browser.py vc
FSIM_QA_OUT=qa-output python tests/readiness-browser.py strategy
```

Browser tests use Chromium with real DOM controls, injected HTML and simulated localStorage because local-file and HTTPS navigation were blocked by the test environment. Native browser persistence, actual Pages deployment, and all historical browser scripts on the new grouped navigation have not been validated. This remains a development preview, not a final 1.0 release. No GitHub remote was changed.
