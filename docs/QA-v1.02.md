# FSIM 1.02 — Research Continuity & Live Risk / 研究连续性与实盘风控

## Scope and compatibility

基于 1.01 原项目，游戏显示版本 1.02，npm SemVer 1.0.2。新增功能重点适用于量化策略研究 alpha 岗位，保留七大行业、原始学历/学校、2020年本科毕业、在职深造及其他生涯功能。未修改远程仓库。测试中导入真实 1.01 MFE 存档，升级后初始状态逐字段一致；过去的结算、报告、个人资产及策略历史不改写。

## 机制

- 跨季度持仓：保留每个有效模型的标准化组合仓位，下一期计算相对上一期持仓的换手与成本；迁移后第一期从空仓开始，未分配资金/暂停时不新增实盘记录。期权月度到期合约不再重复计平仓换手。权重变化按标准化策略仓位近似，未单列退休/下线平仓成本，并非完整订单执行账本。
- 样本治理：统计同族已揭晓的历史留出和已完成向前测试与当前12个月窗口的重叠月份。同族重叠且历史验证通过，冻结后等待6个新模拟月。新数据收益及双倍成本收益均为正、Sharpe≥0.35、回撤≤12%，方通过向前验证；同时须通过委员会项目审批才能获得资金。未通过可重开实验；原历史报告不被覆盖。不同策略族仍可共享市场数据；不声称完全消除选择偏差。
- 风控：新版跟踪中策略当前回撤≥8%，或连续三个实际交易季度亏损且最近三个季度累计亏损≥3%，当期结算结束后暂停，未来有效资金权重为零。保留授权额度和历史，可通过审批下线或替换。年度快进会在相关新风险/验证事件处中断。监控显示实际资金比例、运行策略族、暂停模型、累计收益、最大回撤、向前验证队列；总览显示待处理事项。

## Regression

20/20 test files passed; all original 19 plus quant-102.test.js. Final engine tests ran on shipped engine. Final UI-only layout change was rechecked with the prospective browser test. TEST-RESULTS.txt contains actual output. Source fixture tests verify migration, delayed authorization, reset-vs-continuity comparison, both prospective outcomes, risk suspension, retirement and malformed save rejection. In a controlled comparison on the same market path, two models' continuous costs were 0.10%, 0.35%, versus 0.09%, 0.22% with positions reset. Correct costs can be higher if actual turnover is larger; there is no guarantee of cost savings. Risk loss scenario uses an explicitly constructed test fixture; natural UI risk event separately observed below.

## Actual browser playthrough

MFE template with mathematical undergraduate background, Northbridge MFE, Axis internship, no full-time experience; seed 2020. Five interview questions answered from visible UI, 3/3 offers, accepted Signal Foundry (121,800 USD initial base salary). Actual UI completed 12 quarters, extended for another 8, 20 quarters total (2022 July to 2027 June). Resumed through menu during recruitment and career, identical state; every quarter save validated; no page JS errors. Main run performed before final UI-only rearrangement. Last UI change tested via separate short prospective run.

| Metric | At 3 years | At 5 years |
| --- | ---: | ---: |
| Personal cash (USD) | 243,050 | 475,480 |
| Career reputation | 44.14 | 54.37 |
| Rank (zero-based) | 1 | 1 |
| Health | 98 | 97 |
| Frozen quant reports | 6 | 7 |
| Historical validation passes | 3 | 3 |
| Active model families | 2 | 1 |
| Backtest technique | 77.8 | 95.8 |

Natural playthrough: Value V1 traded continuously, losing 0.93%, 1.15%, 2.06% in Q17–19 (compounded -4.09%); Q19 risk hold triggered. Q20 effective capital was zero, no new forward observation. Player requested retirement in Q19, completed in Q20; Momentum continued. Repeated Value research at Q12 revealed 9 overlapping months but failed historical validation, so did not enter prospective trial. Five-year playthrough did not artificially boost promotion or results; no further promotion after rank 1.

## Separate prospective UI experiment

Imported genuine entry save from same MFE career, froze standalone Value at Q0 and Q1, settled without spending remaining AP. Second historical validation passed but overlapped 9 months. Q2 remained pending; save/resume identical. Q3 fresh six-month trial: net 0.31%, Sharpe 0.20, double-cost 0.15%, drawdown 1.70%; failed minimum Sharpe threshold. This is a standalone research report, not a deployed strategy. Seed 2023 engine test passed with 3.71% return, Sharpe 1.65, double-cost 3.40%. No future data revealed in UI prior to scheduled review. 20+3 settled UI quarters total. Original test script required opening a collapsed manual panel before clicking settle; final script corrected and passed. Evidence includes screenshots, trace, replay scripts, saves and test output.

## Limitations

All market data synthetic; normalized sleeve return is not complete real trading P&L, no exact capital-resizing or liquidation cost model. Drawdown uses quarterly snapshots, not intraperiod stops. Six-month prospective gate is game design, not proof of genuine alpha; cross-family data can overlap. Original recruiting and other professions are unchanged, no new generalized hiring balance claim. Both file:// and local HTTP were blocked by browser administrator policy; UI testing used HTML injection and simulated localStorage. Native cross-refresh storage and deployed GitHub Pages still unverified. Back up old saves before upgrading.
