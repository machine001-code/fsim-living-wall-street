# FSIM 0.14.0 — 客户专业案例与研究决策 / Professional Engagements & Research Decisions

## Design

The previous build was played from character creation to career completion via browser controls, in two 12-quarter careers (quant research and audit). The updated build was played in three new 12-quarter careers (quant research, audit, consulting). The playtest uses fixed seeds and actual page actions, not direct mutations of character attributes. The browser's navigation policy blocks native file/HTTP origin access, so a document is injected with an in-memory localStorage implementation.

### Service engagements

Audit: revenue cutoff, receivables evidence, controls exception rate, inventory valuation, bank reconciliation. Consulting: incremental contribution, pricing-volume response, capacity payback, serviceable market demand, customer acquisition economics. The five case types rotate; issuer and scenario parameters vary, and the correct recommendation can differ for the same template. All source facts are synthetic scenarios, not real financial statements or audit standards. The 2 AP case replaces one existing specialist assignment, is limited to one per quarter, and freezes facts, numeric answer and chosen action. Quarter-end independent review checks both numerical accuracy and decision. Incorrect submissions are preserved with feedback. Correct escalation can pass, and no audit-signing authority is granted. A case contributes to simulated department production when approved, not contingent audit fees. Routine plans retain their original fallback tasks. Successful case work builds relevant technique and diminishing reputation and is grouped by case type in the CV.

### Quant research

An automated plan stops work on a newly opened equity-factor project at the final stage if no frozen validation exists, so the player can examine it at the next quarterly decision point. This does not prevent later research-only approval or manual submission. Fast-forward stops at new validation opportunities. The lab defaults to the first eligible project unless the player chooses standalone research. The new lifecycle panel counts historical deployment, current validated active strategies, and internal approvals without successful validation separately. The project table and CV reflect the same distinction; rates strategies are separate.

### Other changes

Seven industry shortcuts map onto the existing internal career route and department system. No new mandatory save fields: optional frozen case information is stored on existing pending/completed specialist records; old records remain unchanged. The 2020 graduation anchor, 16 BSIM universities, degree selection, education sponsorship, expert/manager tracks, founders, and three save slots remain available.

## Release boundaries

This is not 1.0. Case models are intentionally small numerical exercises with fixed recommendation menus rather than complete audit evidence systems or consulting engagement simulation. Five templates per role still become familiar in long careers. Interview differentiation and hiring difficulty, multi-year institutional-client relationships and the PE/VC fund lifecycle remain priorities. No live market data, native browser storage verification, mobile-device matrix or live Pages deployment was completed. See the comparative [playtest](PLAYTEST-v0.14.md) and [engine regression](REGRESSION-v0.14.txt).
