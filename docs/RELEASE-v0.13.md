# FSIM 0.13 — Independent Practice & Specialist Careers

This is a development milestone toward 1.0, not a final release. It extends v0.12 without changing the 2020 undergraduate graduation anchor, the 20-point background system, the original campaign lengths, or the executive-education requirements.

## 玩家指南 / Player guide

1. **专家生涯 / Specialist career:** open Career and examine the specialist appointment conditions in an eligible research, technical or risk/control role. Seniority, relevant experience, practical technique, recent approved work and employer trust matter. A specialist title does not automatically give line-management powers or new investment permissions. Rejoining the standard track requires a further appointment decision.
2. **独立创业 / Independent practice:** in the Independent Practice page, review the eligibility for advisory or asset management. The launch decision ends employment and transfers the required startup capital from personal savings. Maintain a personal living reserve. Prior employer positions, investments and projects are not transferred.
3. **顾问业务 / Advisory:** review two opportunities each quarter, bid with a discount, standard fee or premium, and deliver engagements before the deadline. Inadequate quality or missed deadlines may reduce client relationships and future opportunities. Staffing can improve delivery capacity but adds recurring costs.
4. **独立资管 / Asset management:** win client mandates; fund style and mandate terms constrain positioning. Choose tactical allocation, review control requirements and service clients. Market results, trading costs, fees and client exits are reflected in the actual simulated ledger. Client assets are not business income or owner cash. Larger institutional prospects require an operating history.
5. **资金 / Finance:** examine the operating ledger and reconcile corporate cash. Distributions and injections have reserve rules. Client assets are returned separately at closure. Business insolvency can end the venture, but the player can seek employment again.
6. **长局和存档 / Longer careers and saves:** continue beyond ten years to fifteen or twenty years. Choose a career slot before starting or importing; slots are independent. Existing browser saves remain in slot 1. Export JSON before changing version, browser or origin.

## Design decisions and limitations

- The founder asset-management model is a stylized independent manager with pooled economic exposure and separate client mandates. It does not implement full legal/regulatory formation, fund-vintage capital calls, LP/GP waterfalls or carried interest. The advisory model is deliberately narrower than a full investment bank or consultancy.
- Corporate and distribution taxes are simplified game assumptions, not jurisdiction-specific tax rules. Personnel staffing is an abstract capacity/cost decision, not a full recruiting and HR simulation. Firm insolvency follows simplified limited-liability assumptions.
- All markets, counterparties and returns are synthetic. Institutional eligibility and titles are simulated; no real certification, registration or authorization is implied.
- Three slots store locally on the current origin. The native browser persistence and deployed Pages site must still be tested. Browser tests in this environment use injected storage.
- The existing education system is retained; DBA is not expanded. No new sectors are added in this release. BSIM save interoperability, a true city economy, and the full PE/VC fund model are still outstanding.

## Verification

See TEST-RESULTS.txt and REGRESSION-v0.13.txt. Tests include earned specialist/venture eligibility, advisory and fund operating paths, segregated capital and actual turnover, wind-down and employment re-entry, long horizon and save integrity. Browser tests exercise these workflows and separate slot import, switching and resumption. No live deployment is claimed.
