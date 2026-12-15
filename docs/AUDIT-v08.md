# FSIM 0.7 → 0.8 audit / 项目审视与改进

## Findings and priorities

| Finding | Correction in 0.8 | Remaining work |
|---|---|---|
| Promotion too fast for real senior titles | Separate grade tenure and cumulative same-role experience; in-career hiring rank caps; entry-dependent goals | Role-specific senior ladders and lateral hiring calibration |
| Education fixed at entry | Separate MBA/EMBA/DBA with prerequisites; employer-funded in-career study, tuition, AP and CV | Individual admissions cases, school-specific curriculum, self-funded study |
| Specialist tasks too similar | Real issuer/startup contexts; additional risk and evidence checks; separate VC/consulting/assurance workflows | Financial models by transaction, investment committee and individual security ownership |
| Support roles still carried virtual invested capital | No support-role portfolio return, hidden AUM or fund capital; preserved historical records | More detailed service-center budgets and authorization matrix |
| Narrow industry choices | 6 additional employers, 3 dedicated roles | Independent engines and fuller sector ladders, including commercial banking and insurance |

## Matched promotion simulation

Ran 24 original departments × 3 deterministic seeds (3, 42, 717), three years each, balanced automatic plan. Each role starts with two same-department work years and suitable MSc/PhD preparation. Both builds receive matching opening options. This is a game-balance comparison, not a real promotion forecast.

| Ending grade | v0.7 | v0.8 |
|---|---:|---:|
| 1 | 0 | 0 |
| 2 | 10 | 14 |
| 3 | 9 | 58 |
| 4 | 53 | 0 |

The original audit's preliminary count differed with the sample; these figures are from the final matched test. All decisions and admissions rules are stylized game parameters. No real-world institutional endorsement or empirical calibration is implied.

## Verification summary

Seven existing Node regression suites passed after updating expected roster size, testing new degree constraints separately, and excluding new specialist-only firms from the generic legacy recruitment suite. New education suite passed 3 full degree lifecycles and 49 education-related quarters, six new recruiting pipelines and old-save migration. Existing 144 auto-plan careers (3,456 quarters) passed. The browser tests for current specialist and education workflows passed under injected Chromium with emulated storage. Real storage behavior on a normal browser origin and deployment remain unverified. No repo changes made.
