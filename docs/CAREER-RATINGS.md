# Career Ratings / 生涯评分 (1.0, formula version 1)

Career Record displays a provisional score after one settled quarter. The final result appears automatically on the overview after the last quarter. The six component scores (rounded to tenths) sum to a maximum of 100. The rating does not modify money, skill, RNG, recruitment or investment decisions. / 每次阶段结算自动展示总分和分项；生涯档案可预览。评分不反向影响工资、技能、随机数、招聘或业务。

| Component / 维度 | Max | Calculation / 计算逻辑 |
|---|---:|---|
| Professional results / 专业成果 | 30 | 20 × capped quarterly evidence / (90% of elapsed quarters), plus 10 × review quality. Each quarter contributes at most one unit of coverage. Correctly completed work, frozen models, published views, business and client events are recognized; failed reviews lower review quality. Unvalidated research is not equal to a deployed investment. / 覆盖按季度封顶，审核失败降低质量；研究过程与投资成果区分。 |
| Career progression / 职业进展 | 20 | 8 for grade advancement against the engine's time-adjusted promotion target (or completed expert appointment / sustained profitable founder), 7 for reputation gain vs. min(65,10+2.5×quarters), 5 for employed or business-operating quarters. / 按时间可实现的职级进展、声望增量及有效任职经营季度计分。 |
| Professional growth / 能力成长 | 20 | 12 for top-three mean technique gains vs. min(55,8+1.65×quarters), 5 for breadth of techniques with ≥10 points growth vs. min(10,3+quarters/4), 3 for credentials and executive degrees (a degree counts twice) vs. min(4,1+quarters/12). / 以入职技术基线衡量前三项增量、成长广度及在职资格学历。 |
| Sustainable career / 健康与生活 | 15 | 9 for 70% average health +30% final health, scaled from 45 to 95; 6 for average fatigue, full credit at ≤10, zero at ≥60. / 结合全局平均与期末健康，及平均疲劳。 |
| Personal finances / 个人财务 | 10 | 8 for net personal savings gain against estimated entry-job after-tax base pay less living expenses over elapsed time (minimum $5k/quarter), 2 for a $48k cash reserve. Employer capital is excluded; missing initial cash in old saves is estimated. / 入职收入能力校准的存款增量与现金储备，排除雇主资金。 |
| Personal objective / 个人目标 | 5 | 5 × engine's goal progress at elapsed duration. / 开局个人目标进度。 |

All ratio components clipped to [0,1]. / 比率均在0–1内截断。

Grades / 评级： S+ ≥97; S ≥90; A ≥80; B ≥70; C ≥55; D <55.

A result includes a playful ending title based on the grade, health, career changes and actual expert/founder outcomes. Titles do not affect score. A perfect score is difficult but not impossible. / 趣味结局称号不影响分数。

Scores are saved in completed checkpoint records and the local career archive. The leaderboard groups by completed length (3/5/10/15/20 years, or available legacy horizons), ranks up to ten entries, and retains up to 60 career identities. Each career has one record per completed chapter length; a later replay from a backup of the same career replaces that stage result. Earlier valid snapshots are retained when a career extends. Old completed saves without scores can receive a current rating on resume; prior stages without snapshots are not reconstructed. Local-only, not tamper-resistant or online multiplayer. / 本地排行榜按生涯长度分组，每个生涯每种长度一条，最多收藏60个生涯；同一阶段从备份重玩后更新。旧档仅评估当前结束阶段。

Quest mode retains separate objective progress and medals; it never writes career rating records. The 104 career achievements and 5 quest medals are unchanged. / 独立任务不进入职业评分收藏，原有104项职业成就和5项任务奖章不变。

This is a game-design formula, not an empirical cross-industry assessment. Role-specific workloads and luck may affect scores; ranking compares equal lengths but is not perfectly standardized across roles. / 评分是游戏设计，不是现实职业评价；岗位工作量及随机市场仍会影响分数。
