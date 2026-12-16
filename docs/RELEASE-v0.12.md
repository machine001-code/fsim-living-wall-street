# FSIM 0.12.0 — Career Crossroads & Operating Mandates

## Rationale / 设计审视

The v0.11 game had specialist workstations but a static employment relationship. External offers were largely a same-department score check, unemployment was not modelled, and senior management mainly meant a higher salary and small staffing choices. V0.12 prioritizes a reversible career and accountable management over additional catalogs. The previous degree/technique/financial-workstation systems are retained; there is no additional DBA expansion.

0.11 的外部跳槽多为同部门评分，缺少失业、职业转换和薪酬合同；高级岗位缺少可考核经营承诺。0.12 以职业流动和部门经营责任为重点，不再增加 DBA 流程或盲目堆岗位。

## Career market

- Choose a department and compare only firms that actually offer it. Qualifications use existing technical gates plus domain preparation, practical technique, experience and firm-specific hiring conditions. Previous experience is credited in the target department; a career change can require a lower grade.
- Up to three simultaneous applications, each costing 1 AP. Screening at quarter close; a shortlisted player completes four role-specific questions for 1 AP. Interviews and offers expire after two quarters. A failed interview cannot be repeated on that invitation.
- Offers have a quoted base salary, target grade and variable bonus, with one optional 1 AP negotiation. Successful negotiation adds 7% to base; failed negotiation retains the original offer. The accepted salary factor actually enters payroll. Annual variable pay is prorated for quarters worked in that year's current role.
- Employer work, ongoing mandates and positions belong to the firm, not the employee. Resolve pending reviews and education commitments before a voluntary resignation or external move. A career break is not full-time employment. Wages and promotions stop; $12k quarterly living costs continue. Study, technique practice, networking and rest remain available. Financial market, issuers, NPCs and hiring continue. Re-employment closes the gap; CV dates and experience exclude the break.
- Sustained weak results with low trust or very weak results during hiring contraction can cause a formal risk notice. If the following quarter fails the reassessment, employment ends with one quarter of simulated net base salary as severance; current employer-sponsored education is interrupted without a clawback. This is a fictional rule, not real labor law. Recovery is possible; ordinary underperformance is not immediate termination. Fast-forward stops at notices and actionable offers/interviews.

## Management

Investment/revenue-producing department managers (grade 3+, trust ≥55, at least four quarters left, before work begins in the current quarter) can accept a four-quarter operating mandate. Choose quality, revenue growth or efficiency. The corresponding existing desk budget is locked through the commitment. Progress uses actual reviewed deliverables, project quality and desk accounting, not separate virtual profits. At the due date the mandate is assessed, the budget resets and reputation/trust respond. Moving or leaving interrupts the commitment rather than fabricating a successful completion. Staff costs and regular compensation remain part of P&L.

## Interface and continuity

The overview brings outstanding research designs, validation, business cases, course choices, recruitment and management decisions before the optional work plan. The CV uses normal calendar dates and separates gaps from actual service. The 2020 undergraduate graduation anchor, BSIM campuses, 20-point background, 27 roles, 22 employers and MBA/EMBA/DBA remain unchanged. Existing v0.11 and representative earlier saves migrate by adding empty mobility records; past results are retained. Export JSON before switching files/browser origins.

## Limitations

The market and employer models are fictional; restructuring is based on a simplified risk rule. The simulation does not yet have independently managed start-up firms, bank regulatory capital, full labor-law rules, personal debt restructuring, or a geographic salary/tax system. Employer-financed studies are interrupted at layoff; there is not yet a self-funded continuation workflow. Senior operating mandates use existing desk accounts rather than whole-firm consolidated accounts. Interview questions remain four per department. Browser checks use actual UI events with an injected storage implementation because the execution environment blocks origin navigation. Native persistence, hosting and actual GitHub deployment have not been verified.
