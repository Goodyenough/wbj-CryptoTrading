# CryptoTradingSystem 待办清单

## 2026-12-04 01:05 +08:00 - 当前有效队列：V2第二阶段计划交付

- [x] 制作《V2第二阶段开发计划.md》，限定A/R07/R08及N4后停止；本次未启动研究。
- [ ] N1：核对四币输入/事件hash，复核既定三q切段效应与固定窗差异。
- [ ] N2（依赖N1）：R07同一波段的周期映射、路径压缩与收盘等待。
- [ ] N3（依赖N2）：R08全部/仍存续分母及事后剩余空间，不模拟信号或收益。
- [ ] N4：综合报告和限制，提交用户审阅后停止，不自动跨入真实识别/交易研究。

下方M4停止记录为第一阶段历史；新计划已交付，尚未执行。


## 2026-12-04 00:14 +08:00 - 当前有效队列：V2 M4待用户审阅

本节覆盖下方旧队列。旧50币筛选、固定5m信号/ATR、评分、组合及P0–P6任务已取消，不承接为当前工作。

- [x] M1：BTC/ETH/ZEC/SOL各129600分钟质量检查、归档复用与周期聚合。
- [x] M2：三阈值统一DC事件及20段目视抽样、全量独立事件审计。
- [x] M3：R01/R02/R03/R05/R06、幅度累计/互斥组、8小时权重、固定窗效率、极端日及三30日块。
- [x] M4：四币报告、综合报告、限制与H1/H2/H3结论；30项合成验证及导出对账通过。
- [ ] 用户审阅reports/2026-12-04/market_motion_v2/REPORT.md；审阅前停止开发，不开展R04/R07–R10或策略。


## 2026-10-18 重装系统后调度恢复

- [x] **睡眠/唤醒调度已加固**：daily 与 4h 均新增提前3分钟的 `_PreWake` 任务；主任务执行期间阻止自动睡眠，成功后延迟3分钟且仅在用户空闲时进入睡眠，失败不安排成功后睡眠。四个任务均为 `Ready`、`WakeToRun=True`；未手动执行真实交易任务，等待 2026-10-20 16:07/16:10 首次自然端到端验证。
- [x] **daily / 4h 调度与运行环境已恢复**：安装 Python 3.12.10 并创建项目 `.venv`；移除旧用户绝对 Python 路径；重新注册 daily 20:05 和 4h 五个固定触发点，任务均为 `Ready`，项目 Python、动作、触发器和唤醒设置检查通过。未手动触发真实任务，等待自然调度验证首次 `LastTaskResult=0`。
- [x] **企业微信 webhook 已恢复并实测通过**：已通过 `scripts/configure_wecom_webhook.ps1` 保存到 User 级 `CRYPTO_TRADING_WECOM_WEBHOOK_URL`；独立复测返回 `errcode=0 / errmsg=ok`，`scripts/test_paper_task_setup.ps1` 全绿。密钥未写入仓库、TODO 或日志；2026-10-20 00:10 的 4h 自然任务将首次验证计划任务进程内的自动推送。
- [x] **GitHub 推送已恢复**：安装 Git for Windows `2.55.0.windows.5`，普通 PowerShell 已从 `C:\Program Files\Git\cmd\git.exe` 识别 `git`；完成 GitHub 浏览器授权后，将 `e1892d6`、`becd778`、`0cd5f31` 成功推送到 `origin/main`。凭据由 Git Credential Manager 保存，未写入仓库或日志。

## 2026-10-16 Claude全局审查报告讨论

- [x] **用户授权 / 三轮讨论完成**：核对历史漏项、B优先排序和对照设计；撤回B必经、随机基准全类可行性闸门，确认评分隔离草案仍未完整定义。记录：`claude-discussions/2026-10-16-1121-independent-review-research-direction.md`；下一实证建议`defer`，未启动任何研究任务或修改外部Taskboard。
- [ ] **待用户裁决 / 文档修订**：纠正独立审查报告及既有裁决表中的ATR 0.35修复后证据漏项、历史范围与口径、B/C20/D6关系及路线排序力度，形成有限决策摘要；本次保留原稿，未执行改写。不自动运行B/随机基准实验，不续调出口或周期。

## 2026-10-15 研究路线裁决表

- [x] **用户授权 / 现有证据整理完成**：汇总旧baseline、B/C20/D6、退出恢复、NATR/ATR、确认延迟与RT1，区分不采用、证据不足及B完整机制增量尚未识别。入口：`reports/2026-10-15/decision_audit_existing_evidence_v1.md`。
- 当前执行边界：不自动续调已测定义，不启动RT1 Phase 0/1或127/130/131；下一实验尚未立项，先明确问题及公平对照。历史`retest`不是自动续跑指令，现有`in_review`不改成用户已验收；未修改外部Taskboard。
- 表述校正：下方ATR“波动尺度错配机制成立”仅保留为历史记录；现有证据支持局部线索，不足以确定失败根因。以裁决表的结论边界为准。

## 2026-10-15 实时1h动能启动全样本验证

- [x] **CRYPTOTRADIN-135 / in_review / 实验完成待用户验收**：不使用未来4h确认，复用既有B watch与最近已完成4h资格，在每个4h区间前3根已完成1h中实时产生全部RT1 reclaim候选。早/近窗共`1090/770`笔，只有`60.33%/62.71%`事后保持到4h确认；全样本taker净收益`-0.2984%/-0.3854%`，stress为`-0.6704%/-0.7477%`，symbol-only仍为负。未保持确认组净收益`-1.6472%/-1.5880%`，而保持组为`+0.5825%/+0.3309%`。裁决`reject_current_realtime_reclaim`：当前可实时price-only定义无法区分真启动和假启动，不加入参数、不改生产；不外推否定所有1h信号。报告：`reports/2026-10-15/realtime_momentum_start_v1/report.md`。

## 2026-10-15 ATR出口失败机制归因

- [x] **CRYPTOTRADIN-134 / in_review / 实验完成待用户验收**：四政策48配置已按冻结协议完成，12个窗口×成本×顺序分支全部通过会计恒等、共同事件集和删失一致闸门，同根顺序未翻号。两个单组件均改善common-R点估计，但早/近窗主口径平均净收益仍分别为：`ATR_TP+fixed_SL -0.1718%/-0.0034%`、`fixed_TP+ATR_SL -0.1059%/-0.1170%`；stress下也全部为负，且双窗14日配对CI下界均小于0。裁决 `reject_current_atr_components`：停止当前`ATR20 + 1ATR SL + 5/3ATR TP`组件路线，不扫描新ATR参数、不改生产；该结论不证明入场无优势。报告：`reports/2026-10-15/atr_exit_component_attribution_v1/report.md`。

## 2026-10-14 下一代入场研究问题

- [x] **CRYPTOTRADIN-133 / in_review / 实验完成待用户验收**：固定 B 入场、next-open、成本和48小时，比较 `+5%/-3%` 与唯一预注册的 `TP=5/3×ATR20 / SL=1×ATR20`。ATR版本使平均净收益早窗 `-0.1864%→-0.0134%`、近窗 `-0.1645%→-0.0164%`，TIME也下降，但两窗等风险净R仍未为正、R-PF未超过1，14日配对差值区间均跨零；早窗风险曲线MDD扩大，近窗stress成本下相对差值转负。裁决 `reject_preregistered_atr_exit`：波动尺度错配机制成立，但这个具体ATR公式不可采用，不外推否定所有ATR出口。报告：`reports/2026-10-14/atr_adaptive_short_exit_v1/report.md`。
- [x] **CRYPTOTRADIN-129 / in_review / 阶段A完成待用户验收**：已改为“4h时间颗粒度闸门→条件通过后才另冻单一1h候选”的两阶段任务；15分钟排除。阶段A在最终会形成4h确认的B事件中测得，早/近窗`80.54%/80.57%`可按已完成1h K线提前1–3小时，提前成交价优势中位`0.3749%/0.3540%`。偏有利的oracle-confirmed上界在taker下由`-0.1864%/-0.1645%`改善至`+0.3973%/+0.3210%`，配对CI与leave-one-out均为正；但stress下仍为`-0.0024%/-0.0599%`，未通过冻结资格。裁决`stop_lower_timeframe_timing_route`：4h确认延迟真实且重要，但单纯提前同一B信号不足以授权独立1h策略；不运行阶段B、不改生产/采集。报告：`reports/2026-10-15/momentum_resolution_stage_a_v1/report.md`。
- [ ] **CRYPTOTRADIN-130 / todo / 未授权启动**：在完全相同的短周期退出与成本口径下，比较 B、C20、D6 及后续获准信号的 raw edge 与完整成本余量，判断是否存在跨窗口稳定覆盖手续费、滑点和执行摩擦的入场类型；不调整退出或成本假设，不修改生产配置。
- [ ] **CRYPTOTRADIN-131 / todo / 未授权启动**：使用入场时点可得的 BTC/ETH 趋势、广度与波动状态，诊断市场状态能否跨窗口稳定区分信号延续与衰竭；只有主效应可信后才检验 regime 交互，不运行分层实验或创建生产过滤规则。
- [x] **CRYPTOTRADIN-132 / in_review / 诊断完成待用户验收**：固定 B 入场与 `+5%/-3%/48h`，早窗五个预注册 NATR20 连续选择器均未同时通过门槛，裁决 `reject_no_early_qualifier`。最接近的低波动组早窗胜率 `38.81%→43.71%`（`+4.90pp`）、净期望 `-0.1864%→+0.0405%`，但未达到 `+5pp`；同一固定切点在近窗仅 `+0.76pp`，净期望反而 `-0.1645%→-0.1745%`，不支持将 NATR 过滤器加入固定出口策略。未运行 ATR 自适应出口，未修改生产配置。报告：`reports/2026-10-14/fixed_exit_volatility_fit_v1/report.md`。

## 2026-10-14 Baseline 退出后恢复率诊断

- [x] **CRYPTOTRADIN-128 / in_review / 诊断完成待用户验收**：老 baseline 非容量 `STOPPED` 的 K40 恢复率早窗为 `20/52=38.46%`、近窗为 `6/29=20.69%`；两窗落入不同裁决区，正式结论 `insufficient_or_window_inconsistent`。但近窗 17 笔 unknown 的完整样本 K20/K40 均 `0%`，K80 仅 `1/16=6.25%`，不支持把近窗主要亏损解释为止损过早。保持退出与生产配置冻结，不自动启动 `CRYPTOTRADIN-127`。协议：`reports/2026-10-14/baseline_post_exit_recovery_protocol_v1.md`；结果：`reports/2026-10-14/baseline_post_exit_recovery_v1/report.md`。

## 2026-10-14 B入场 reclaim-strength 连续关系诊断

- [ ] **CRYPTOTRADIN-127 / todo / 未授权启动**：仅诊断实时 `reclaim_strength = (confirmation_close - entry_high) / ATR20` 与 B 入场后续 raw/net 收益、路径质量的连续关系，判断较强 reclaim 是否可能筛出覆盖成本的子群。只复用两个已烧窗口和冻结 B all-events 输入，不选阈值、不创建策略变体、不运行回测、不使用 2026-06 之后未用数据、不修改交易规则或生产配置；支持、否定与证据不足标准已写入 Taskboard，须等用户另行授权后才可开启。

## 2026-10-13 Claude独立评审：更早动能启动候选

- [x] **CRYPTOTRADIN-126 / in_review / 实验完成待用户验收**：唯一一次`D6 vs C20`开发诊断已按冻结协议完成；主口径D6净期望早/近为`-0.3802% / -0.5064%`，相对C20为`-0.0820 / +0.1932`百分点，两窗差值95%区间均跨零，裁决`retest / insufficient`。报告：`reports/2026-10-13/breakout_d6_v1/report.md`。
  - [ ] D6完全没改善：未触发；早窗变差，但近窗点估计改善。
  - [ ] 路径改善但仍亏：未触发；两窗路径指标没有同时改善。
  - [ ] 只在特定regime有效：未触发；NEUTRAL与RISK_ON下D6两窗仍均为负。
  - [ ] 收益和路径都稳定改善：未触发；D6双窗净亏且区间跨零。
  - [x] 实际分支：窗口不一致且D6双窗自身均为负，归入`insufficient / no_automatic_next_experiment`；不加squeeze、不改退出、不改生产，等待用户裁决。


## 2026-10-13 20根4h突破入场时机诊断

- [x] **用户授权 / 机制诊断完成**：复用冻结C臂1,107个事件，验证突破前是否已完成5%且成交后再无5%空间。早窗`late_exhausted=45.69%`、近窗`57.99%`，区块区间与双窗方向未同时通过预设门槛，结论`insufficient_or_window_inconsistent`。报告：`reports/2026-10-13/breakout_lateness_diagnostic_v1/report.md`。
- [x] **研究边界**：不把20改成10/5，不将20根区间低点当可成交信号，不修改生产配置。未来若研究更早动能启动，需另立可执行触发和未使用验证数据；当前不创建参数搜索任务。

## 2026-10-13 同一短周期退出下的入场比较

- [x] **用户授权 / 研究完成**：冻结20根新突破与reference评分/reclaim入场，统一next-open、+5%/-3%、48h、成本、资格和资金约束；完成两个窗口、6种成本/顺序组合、3层比较。全事件C净期望早/近为−0.2982%/−0.6995%，未显示正优势；`retest / 不升级候选`。最终报告：`reports/2026-10-13/short_horizon_entry_v1_cashfix/report.md`。
- [x] **研究正确性**：保留首次产物，修正低单价币因浮点残余现金生成虚小仓位；51项测试、100次scanner适配一致性、全部导出记录独立对账通过；24份信号层逐笔结果不变。
- [ ] **待立项 / 研究组合执行完整性**：在任何后续账户可执行认证前，补齐历史 `LOT_SIZE / MIN_NOTIONAL` 与订单舍入。此次主账户存在4笔非零金额<10 USDT，保留近似诊断标签；本条不授权启动数据基础设施工程或重跑参数搜索。

## 2026-10-11 短周期策略资料调研

- [x] **用户授权 / 资料调研完成**：核验学术原始来源、GitHub 策略代码及 YouTube 可获得说明，比较突破、回调延续、均值回归和补仓型策略；报告：`reports/2026-10-11/short_horizon_strategy_sources_2026-10-11_v1.md`。未运行新策略实验。
- [x] **2026-10-13 已承接交接并完成**：同短周期退出的B/C比较已执行并归档，见本文件最新章节；生产配置冻结，没有从17笔事后亏损中选规则，也没有开启参数网格。

## 2026-10-10 任务队列调整

按用户要求，Taskboard 全部 93 条“待认领（todo）”已移至“待立项（backlog）”，待认领现为 0 条。下方未完成条目保留为待立项需求，历史日期与优先级不代表当前执行授权；后续需重新选择立项。已完成任务及现有自动采集调度保持原状态。清单见 `reports/2026-10-10/taskboard_todo_to_backlog.md`。

## Baseline 盈亏归因三道闸门：2026-10-10

综合入口：`reports/2026-10-10/baseline_attribution_gates_1_2_3c_synthesis_2026-10-10_v1.md`。该文档统一解释闸门 1、2、3-C 各自证明了什么、没有证明什么，以及正式闸门 3 为何仍由 point-in-time 历史币池阻塞。

- [x] **CRYPTOTRADIN-122 / done / 闸门 1**：冻结口径并验证 baseline 可复现性。A/B 双跑 8/8 canonical checksum 一致；旧存档到 repaired legacy 的 130 笔共同平仓、7 条 old/new-only 和期末盯市差异全部归入 `stop_or_ema_accounting / scanner_or_signal_set`，`unresolved=0`。报告：`reports/2026-10-10/baseline_attribution_gate_1_2026-10-10_v1.md`；逐笔收口：`reports/2026-10-10/baseline_gate_1_trade_diff_2026-10-10_v1.md`。
- [x] **CRYPTOTRADIN-123 / done / 闸门 2 / C**：完成 repaired `confirmation_close` baseline census：134 笔入场、131 笔完整闭合、0 笔交易期缺口；但 134/134 继承 current-master 幸存者偏差，31 笔还有容量竞逐，且容量组翻转早窗净收益方向。裁决 `C_insufficient_clean_evidence`，不放行闸门 3。报告：`reports/2026-10-10/baseline_attribution_gate_2_2026-10-10_v1.md`。
- [x] **CRYPTOTRADIN-125 / done / 闸门 3-C / B**：经用户明确批准，将问题缩窄为“当前存续币条件诊断”。非容量竞逐组早窗 raw/net 为 `+33.42/-134.63` USDT，近窗为 `-125.90/-248.92` USDT；成本只在早窗翻转方向，regime/持仓分层不跨窗稳定，裁决 `B_conditional_no_robust_gross_edge`。不形成参数实验卡片，不修改生产配置。报告：`reports/2026-10-10/baseline_attribution_gate_3c_2026-10-10_v1.md`。
- [x] **CRYPTOTRADIN-126 / done / 二级路径归因**：从冻结 `confirmation_close` replay 和 Binance 4h `kline_cache` 重建 131 笔完整闭合交易的 bar-extrema MAE/MFE；101 笔非容量、30 笔容量竞逐单列，并按 regime、退出类型、持仓时长分层。入场样标签早窗 13/37 个亏损、近窗 2/23；退出样标签早窗 6/37、近窗 4/23；裁决 `C_evidence_insufficient_no_stable_dominant_mechanism`，不形成单变量实验卡片。报告：`reports/2026-10-10/baseline_trade_path_attribution_2026-10-10_v1.md`。
- [ ] **CRYPTOTRADIN-89 / backlog / 待立项 / 数据基础设施**：建设 Binance Spot USDT point-in-time 历史币池，补齐 `listing_time / delisting_time / tradable_from / tradable_to / rename/migration / source / confidence`、历史退市币 OHLCV、时点查询与确定性/覆盖测试；验收后按冻结协议正式重跑闸门 1、2、3。本卡当前只完成立项定义，不代表批准开工，不修改生产配置。
- [ ] **CRYPTOTRADIN-124 / todo / hold_by_gate2_C_and_CRYPTOTRADIN-89 / 正式闸门 3**：保留任务但不启动。Taskboard 已增加 `blocked_by CRYPTOTRADIN-89`；闸门 3-C 的条件性 B 结论不解除该阻塞。只有 point-in-time 历史币池验收、正式重跑闸门 1 通过且正式闸门 2 放行后，才允许启动正式历史归因。

## 用户指定重新加入 todo：2026-10-10

- [ ] **CRYPTOTRADIN-11 / todo**：审计 `TRX/ZRO/AAVE/SOL` 四笔存量计划，核对跨断档期间的状态迁移、止损/止盈事件和可采信程度。
- [ ] **CRYPTOTRADIN-14 / todo**：修复并回归验证 `UNKNOWN` 大盘状态在 `allows_alt_buy=False` 时仍错误放行 `BUY_CANDIDATE` 的问题。
- [ ] **CRYPTOTRADIN-12 / todo**：完成 daily / 4h 自动任务的连续运行核验，覆盖成功运行、stale `running`、`ticker_error`、`kline_error`、skip 和逐计划覆盖。
- [ ] **CRYPTOTRADIN-13 / todo**：明确并验证 `signal`、`decision`、`fill`、`stop` 的生效顺序，以及断档后的 paper/shadow 状态处理和收益证据隔离。

## 待设计需求：2026-10-09

- [ ] **CRYPTOTRADIN-121 / backlog / 待设计，暂不启动**：设计并开发数据预算机制，评估最新数据留出、约 30 天滚动历史回放及前向数据封存复用。用户尚未想清楚方案；开发前必须回看 Taskboard 关联对话及 [讨论记录](reports/2026-10-09/data_budget_mechanism_deferred_note.md)，先明确窗口/读取规则、已用验证数据登记、回放与自然运行验收的边界，再确定实现；不视为已批准 30 天方案，不改变当前执行优先级。

## 加速验证任务：2026-10-09

- [x] **任务 1 / CRYPTOTRADIN-15 / 用户已确认，done**：修复历史 replay 移动止损计价与 EMA 生效时序；本根使用已生效 stop，收盘 EMA 从下一根生效；统一成交/费用/现金，并补齐入场当根 TP2 退出结算。37项针对性回归通过。报告：`reports/2026-10-09/replay_stop_execution_fix_2026-10-09_v1.md`。
- [x] **任务 2 / CRYPTOTRADIN-120 / 复核完成，待验收**：固定8个分支已全部完成并对账；确认收盘口径两个窗口净收益均下降，ATR保持retest。报告：`reports/2026-10-09/atr_fixed_history/report.md`。生产配置冻结。
- [ ] **后续 / CRYPTOTRADIN-51 / backlog，用户要求留待以后**：复核ATR减少部分亏损、同时错失盈利的取舍；按单变量卡片研究，不承诺降低整体回撤。目前不启动优化。

## 当前执行队列：2026-10-09 至 2026-10-22

本节保留原优先级，未完成事项当前统一待立项。下方按日期保留的旧任务与 Priority 1–4 是历史/候选积压，不是并行启动授权；旧的 `terminal=0`、阈值敏感性和等待 08-22 条目不再作为当前行动。完整验收见 `reports/2026-10-09/project_retrospective_and_two_week_plan_2026-10-09_v1.md`。

- [x] 完成整体技术路线、实验历史和重大疏漏复盘；纯内存复现移动止损旧价记账及 UNKNOWN regime 放行问题，未修改实现。
- [ ] **P0 / 10-09–10-10**：冻结代码/配置/数据/执行语义基线，收口 08-16–08-22 旧 epoch；完成 TRX/ZRO/AAVE/SOL 四笔固定 cohort 缺口审计。
- [x] **P0 / 10-09–10-10 / CRYPTOTRADIN-12 / 2026-10-10 用户已验收，done**：daily/4h 调度已恢复且近期 run success；但仍有 2 条 stale `running`，近期 4h 有 `ticker_error`/`kline_error` 逐计划 skip，连续覆盖尚未通过。报告：`reports/2026-10-09/auto_run_coverage_2026-10-09_v1.md`。
- [x] **P0 / 10-09–10-11 / CRYPTOTRADIN-13 / 2026-10-10 用户已验收，done**：执行契约 v1 已落地，明确 closed-bar、signal/decision/fill、止损顺序、缺口隔离和 shadow 口径；代码与报告已通过用户验收。报告：`reports/2026-10-09/execution_contract_v1.md`。
- [x] **P0 / 10-09 提前完成 / CRYPTOTRADIN-15**：修复 replay 旧 `stop_fill` 计价及收盘 EMA 反判本根 low 的时序，调用层回归通过；旧历史结果待任务2重算。
- [x] **P0 / 10-11–10-13 / CRYPTOTRADIN-14 / 2026-10-10 用户已验收，done**：已修复 `UNKNOWN / allows_alt_buy=False` 仍放行 `BUY_CANDIDATE` 的回退冲突；core/large-cap 也不例外，NEUTRAL/关闭过滤器行为保持不变。针对性测试通过；历史库未发现旧 UNKNOWN scan，未回写历史。
- [x] **P1 / 10-09**：完成独立 shadow 生命周期最小切片及配对一致性验收：baseline 入场/退出后 ATR 线仍可等待、独立入场/退出；统一成交/EMA/费用/缺口口径。实现与契约见 `src/crypto_trading_system/paper_shadow_forward.py`、`reports/2026-10-09/independent_shadow_contract_2026-10-09_v1.md`。
- [ ] **P1 / 10-10 起**：跟进审计遗留的 2 条 stale `running` 及 API skip，等待自然 daily/4h 运行产生新 independent shadow tick；只把连续、无 `GAP_AFFECTED` 的 epoch 纳入后续配对收益裁决。
- [ ] **P1**：明确 paper/shadow 的账户现金、仓位和容量约束范围；完整组合账本未完成时，只认证单计划诊断，capacity contribution 保持 n/a。
- [ ] **P1 / 10-16–10-20**：冻结修复后的执行版本，收集新 epoch；目标至少 7 个完整自然日的 7 daily + 35 scheduled 4h，以及逐计划有效评价/skip 对账；执行版本改变则重新起算。
- [ ] **P1 / 10-16–10-20**：按预声明协议审计固定历史案例的实现修复影响；建立实验 registry，记录 hash、master、窗口、成本和试验家族，旧窗口统一标 diagnostic。
- [ ] **P1 / 10-21–10-22**：完成 G0 正确性 / G1 运行连续性 / G2 研究可回答性裁决；前向样本不足则继续观察，不放宽门槛。
- [ ] **暂缓**：新 ATR 阈值、ranking/replacement、提高容量、TP1 50%、固定42上线及历史 master 大工程；ATR 0.35 保持研究参照，生产参数不变。

当前计数基准为 10-09 12:11：16 terminal = 7 ARCHIVED + 9 入场后退出；不等于16笔干净交易。ATR 固定审计批次的 12 个入场机会中，合格完整同口径配对终态为0；不等于全系统永远零交易。

## 2026-10-09 ATR 0.35 可信证据复核

- [x] 完成 273 个三线配对时点、12 次实际入场的规则重算与独立 K 线验证；报告 `reports/2026-10-09/atr_0_35_trusted_evidence_review_2026-10-09_v1.md`。
- [x] 区分 plan-level 入场后停止观察与 candidate-level 不同口径虚拟路径；本批无合格配对终态收益样本，不给 0.35 胜负结论。
- [x] 编写并实施独立 shadow 生命周期与执行口径一致性：入场后独立追踪、同成交/EMA trailing/容量口径、缺口标识；只新增观察记录，不改变生产参数。
- [ ] 配对路径与采集可信后再做净收益和容量贡献归因；当前 `retest / insufficient_paired_forward_evidence`，ATR 保持冻结。

## 2026-10-08 数据收集状态复核

- [x] 单独验收 08-15 候选过度阻断修复：39 个 DATA_WARNING/DEGRADED BUY 全部建 plan，17 个 BLOCKED 无 plan；结论 keep 现有分级。非连续收益验证仍未通过，两者分开记录。

- [x] 只读核对 08-16 后的采集覆盖、数据质量分级和 shadow 成熟度；报告：`reports/2026-10-08/data_collection_status_review_2026-10-08_v1.md`。
- [x] 确认 10-09 00:10 的 4h 自动任务自然触发成功：scheduler=0、DB run success、updated=14、新报告生成；这是单次恢复证据。
- [ ] 确认 daily 下一次自动运行正常（最近仍为 10-08 的非零返回），并继续观察 4h 的连续运行健康。
- [x] 完成 8 个跨空档已退出计划的只读审计：3 笔漏掉原定 4h 止损、1 笔 TP2 延迟；报告 `reports/2026-10-09/closed_trade_gap_audit_2026-10-09_v1.md`，原始记录未改写。
- [ ] 审计 09-24 截止时的另 4 个持仓计划（TRX/ZRO/AAVE/SOL）；10-09 00:10 ZRO 已由自动任务转为 STOPPED，仍属于待审计 cohort，其他 3 个仍 ENTERED。
- [ ] 明确断档后的 paper 状态处理与连续止损/定时采样的执行语义，再立工程修复任务；受影响交易不得直接充当干净前向收益证据。
- [ ] 收口原 08-16–08-22 observation epoch 验收：该周任务记录齐全，但有 2 个 API skip；核查 35 candidates / 8 plans / 12 BLOCKED 的完整证据。
- [ ] gate 已达数量门槛（10-08 为15，10-09 12:11 为16 terminal，其中7 ARCHIVED）；按顶部 G0–G2 先验执行与证据质量，再推进收益归因。保持 ATR 冻结及 TP1 实验未批准。

## 2026-08-15 数据质量分级变更

- [ ] **2026-08-16 至 2026-08-22：执行新 validation policy 的 7 天 observation epoch**。本阶段不修改 `config/settings.toml`，不启动新的 ATR、ranking、capacity replacement 或 TP1 策略实验。
  - [ ] 每日记录观察表：daily/4h 运行健康、`CLEAN / DEGRADED / BLOCKED`、`BUY_CANDIDATE`、`PLAN_CREATED`、`skipped_data_quality`、RISK 状态和 mature terminal。
  - [ ] 每日运行 `python main.py db status`、`python main.py paper db-summary --limit 20`、`python main.py paper shadow-maturity --no-obsidian` 和 `python main.py paper shadow-reconciliation --no-obsidian`；在 2026-08-19 和 2026-08-22 运行 `python main.py paper shadow-funnel-audit --account demo --days 7 --no-obsidian`。
  - [x] 只读审计 `ONDOUSDT` 计划 `9734a33dea2e`：统计 `RECLAIM_PENDING` 与 `API_DELAY_SKIPPED`，核对价格/`entry_high`/stop、`watch_expiry_bars` 适用性、重复事件和状态迁移；当前未证明存在 lifecycle bug，不得手动关闭计划或制造 terminal outcome。
  - [x] 已准备 TP1 部分止盈 50% 实验卡片：见 `reports/2026-08-16/tp1_partial_take_profit_50_experiment_card_2026-08-16_v1.md`；已写明唯一研究问题、baseline/variant、固定 symbols/日期窗口/4h 执行口径/手续费/滑点/容量、支持/否定/证据不足标准，以及实现前所需状态机和测试；未经批准不得写入生产配置或代码。
- [ ] **2026-08-22 后完成 observation epoch 决策**：若数据健康且 mature terminal 仍为 0，再提交 TP1 实验卡片审批；若发现数据/状态机问题，先修复并重启 observation epoch；若 mature terminal 开始快速增加，优先完成 `reference_baseline`、`atr_reclaim_0_35_shadow`、`research_incumbent` 三线归因。不得仅因 BUY 数量少就判定修复失败。

- [x] 补齐 scanner/verify 的 Binance 主数据健康检查：缺失、过期、重复、缺口、非法 OHLCV、零成交量和极端波动硬阻断。
- [x] 引入结构化 `DataQualityIssue`、`CLEAN / DEGRADED / BLOCKED` 状态和 provider identity 状态。
- [x] 将 CMC/CoinGecko 多匹配、429/暂时不可用降为 paper 可观察的 `DEGRADED`，价格/24h 差异继续阻断。
- [x] 增加 Paper import 的 blocked 数据质量二次保护、SQLite issue 记录、报告和 funnel 分级统计。
- [x] 补充数据质量单元测试和 Paper 导入防护测试。
- [x] daily 主流程成功后自动运行 `python main.py db status` 和 `python main.py paper db-summary --limit 20`，将完整结果写入 daily 日志并通过企业微信推送摘要；4h 流程不执行这两个检查。
- [ ] 以新 validation policy 开启 observation epoch，连续收集至少 7 个自然日数据。
- [ ] 复核 degraded 候选的身份不确定比例、plan 创建率和后续 terminal 结果；不得把 BUY 数量增加直接作为策略成功结论。
- [ ] **2026-08-22 后核查数据质量分级是否正常**：统计新 observation epoch 中 `CLEAN / DEGRADED / BLOCKED` 候选、`BUY_CANDIDATE`、`PLAN_CREATED` 和 `skipped_data_quality`；确认 CMC 多匹配、429/暂时不可用等非致命 warning 进入 `DEGRADED` 后没有被错误阻断，同时确认价格差异、Binance 主数据异常等真正阻断项仍被拦截。验收依据写入 `dailylog.md` 和对应报告，不能只看 BUY 数量。

## 2026-07-31 atr_reclaim prospective shadow 执行计划

## 2026-08-13 candidate -> plan-level 漏斗诊断

- [x] 新增 `paper_shadow_funnel_events` 诊断表、索引和幂等事件写入。
- [x] 覆盖 candidate observation、import evaluation、plan creation/conflict、replacement archive、4h evaluation/skip、reclaim pending、state transition 和 terminal reached。
- [x] 新增 `python main.py paper shadow-funnel-audit --account demo --days 30 --no-obsidian`，输出 Markdown/JSON 报告。
- [x] 使用临时 SQLite fixture 验证成功导入、重复导入和 coverage verdict；确认不改变 paper 状态机。
- [x] 真实 30 日首轮审计：覆盖满足；verdict=`mixed_causes`，存在执行跳过信号和 terminal plan 与 terminal shadow outcome 的关联缺口。
- [ ] 在连续新增至少 7 个自然日数据后复跑 funnel audit，确认 `ticker_error` / `kline_error` 是否仍为主要断点。
- [ ] 单独审计 terminal plan 与 shadow observation 的关联缺口；不得放宽 maturity gate 或将 candidate outcome 伪装成 plan-level outcome。
- [ ] 若漏斗审计连续确认存在真实关联缺陷，再另立修复任务；在此之前不启动新 ATR 阈值、capacity replacement 或入场因子实验。

- [x] 写入完整计划更新：`reports/2026-07-31/atr_reclaim_execution_plan_update_2026-07-31_v1.md`。
- [x] 确认 `atr_reclaim_0_35` 定位为 `provisional_research_incumbent`，不是 paper deployment，也不是 real-money deployment。
- [x] 确认保留独立 `atr_reclaim_0_35_shadow` 对照线，用于长期比较 `atr_reclaim_0_35_shadow vs reference_baseline`。
- [x] 确认当前样本状态为 `candidate_context_only_wait_for_plan_linked_samples`：已有 15 条 candidate-level rows，但没有 plan-linked decision rows 或 mature terminal outcomes。
- [x] 等待正常 4h/daily 自动任务后复查 shadow 状态：截至 `2026-08-02 23:26 +08:00`，已有 105 条 decisions、21 个 opportunities、45 条 plan-linked decision rows；三线齐全，`controls_paper rows=0`，但 `mature terminal opportunities=0`。
- [x] 复核 `2026-08-03 00:10 +08:00` 正常 4h 自动任务：任务成功且生成 8/3 报告；`complete opportunities=21`、`independent symbols=13`、`controls_paper rows=0`、`incomplete opportunities=0` 仍达标，但 `mature terminal opportunities=0`，且 `ONDOUSDT` 因 `API_DELAY_SKIPPED` 保持 `WATCHING`。
- [x] 补强 prospective shadow 观察基础设施：新增 `paper_shadow_candidate_observations` 与 `paper_shadow_counterfactual_outcomes`，后续 daily/import 会记录候选级 observation，并为 `reference_baseline`、`atr_reclaim_0_35_shadow`、`research_incumbent` 初始化 counterfactual outcomes；4h update 只读推进这些 outcomes，不控制 paper。
- [x] 复核 `2026-08-05 22:21 +08:00` daily/import：`daily_full` 成功，新增 5 条 `paper_shadow_candidate_observations` 与 15 条 `paper_shadow_counterfactual_outcomes`；shadow decisions 增至 123 条、opportunities 增至 26 个，但 terminal 样本仍为 0。
- [x] 运维复核 `CryptoTrading_4H_PaperUpdate` 最近一次 `LastTaskResult=2147946720`（`0x800710E0`，operator/admin refused request）；截至 `2026-08-12 23:40 +08:00`，4h 与 daily 任务最近结果均为 `0`，4h 最新 DB run 为 `20260812_001003_3a64017b`，任务已恢复正常。
- [ ] 等待 `paper_plan:9734a33dea2e`（`ONDOUSDT`）或后续 plan-linked opportunities 达到 terminal paper status；当前 pre-attribution gate 仍未通过，因为 mature terminal opportunities `0 < 5`。
- [ ] 只有在 pre-attribution gate 达标后，才开始只读 direct filtering 与 capacity/path attribution；未达标前不解释 `0.35` 有效性。
- [ ] 下一轮正式 challenger 研究暂不启动，等 shadow logging/reconciliation 稳定后，再优先选择 candidate ranking / full-capacity opportunity cost 方向。

## 2026-07-27 当前执行状态

- [x] 完成 `replacement_closure_audit`：复用 Stage 1 JSON 与 Stage 4 Raw Summary 做去重、stale-trade 集中度、first-event-per-stale-trade、exclude 2025-07、exclude same-bar ambiguous 与 cluster bootstrap；结论 `paused_no_stable_executable_edge`，capacity replacement 分支冻结，不进入 Stage 5 shadow replacement。
- [x] 生成 `stage_a_to_e_execution_review`：整合 Stage A-E gate，确认 Stage B/C/D 证据已由既有 `atr_reclaim_0_35` A/B、交易级归因和阈值敏感性报告覆盖；Stage E 因 gate failed 不启动，下一优先级回到 capacity-neutral entry-quality retest。
- [ ] **CRYPTOTRADIN-51**：后续如继续 entry-quality 研究，只允许提出单变量 retest 卡片；纳入ATR避免亏损与错失盈利、成交时序敏感性。本次仅登记，留待以后；不得与replacement、relative strength或其它过滤器叠加后直接实验。

## 策略优化路线图

背景：当前系统已经可以扫盘、生成交易计划、跑模拟盘和回测，但策略交易质量仍然偏弱。

当前需要重点改善的问题：
- 胜率：25.42%
- 止损率：74.58%
- Profit factor：0.85
- 最大回撤：19.64%

这些数据说明：系统仍然容易生成低质量交易计划，或者当前入场和止损规则太容易被市场噪音触发。

## Priority 1：优化选币策略

- [x] 增加数据质量过滤：优先保留 `DATA_OK`，对 `DATA_WARNING` 和 `DATA_ERROR` 的买入候选降级或拒绝。
- [x] 扩大验证池后再排序：先交叉验证 `min(top_n * 2, 10)` 个候选，再按数据质量降级后的结果补足最终 `top_n`。
- [x] 增加历史长度过滤：默认要求至少 180 根日线 K 线，才允许成为买入候选。
- [x] 修复回测 warmup：历史回放至少提前加载 `min_history_days + 60` 根日线，避免早期人为无信号盲区。
- [x] 增加 BTC/ETH 大盘环境过滤：大盘弱或不明确时，将山寨币买入候选降级为观察。
- [x] 将追高扣分和高波动扣分参数化，同时保持默认行为与旧硬编码规则等效。
- [x] 对齐模拟盘和回测口径：`paper add-from-scan` 默认只导入 `BUY_CANDIDATE`。
- [x] 回测报告增加 `sample_sufficient`：闭合交易少于 20 笔时显式标记样本不足。
- [x] A/B 测试更严格的历史长度过滤：当前 180 根日线 vs 250 根 vs 365 根；当前结论为 `history_365` 跨段不稳定，暂不 keep。
- [ ] 将历史长度逻辑拆成三段式：`min_indicator_history_days`、极短历史硬拒绝、短历史扣分。
- [ ] A/B 测试更严格的追高规则：对 24h 强涨后远离支撑的币进行排除或降级。
- [x] 提高流动性门槛，并测试对交易次数、胜率和回撤的影响；`liquidity_50m` 方向较好但样本仍需继续 retest。
- [x] A/B 测试更强的日线趋势过滤：只允许 `price > EMA20_1d >= EMA50_1d * 0.98` 的币成为买入候选；早期段（2024-07→2025-06）PF 0.91→0.97、净收益略改善，但近端段（2025-06→2026-06）止损率 77%→89%、净收益 -10.62%→-22.71%、MDD 扩大，结论 `reject_candidate`；弱市中趋势恢复后才允许入场反而导致在更高位置接入，质量更差。
- [ ] A/B 测试趋势相关高波动惩罚：只有在趋势未确认时才对高波动加重扣分。
- [x] 每次 A/B 实验后补一条简短结论：`keep`、`revert` 或 `retest`；当前 dynamic-universe A/B 均通过报告、开发计划和实验日志保留结论。

## Priority 2：优化入场规则

- [x] 不在第一次触碰入场区间时立刻入场，要求 4h 收盘重新站回支撑；当前 `entry_reclaim_close_enabled=true` 已是默认模拟盘口径。
- [x] 正式单变量 A/B 测试 `reclaim_quality_matrix / atr_reclaim_0_25`：两段净收益、PF、Sharpe、胜率均改善，但早期窗口 MDD 16.59% -> 19.21%，结论 `retest`，不部署。
- [x] 做 `atr_reclaim_0_25` 同维度阈值敏感性：`0.10`、`0.15` 近端退化，`0.35` 两段净收益/PF/MDD 均改善并进入 `candidate_keep_review`。
- [x] 复核 `atr_reclaim_0_35` 的交易级归因：改善主要来自 variant-only 新增赢家而非 common trades 普遍变好；早期窗口不算单一赢家驱动，近端窗口路径依赖较强，结论为 `candidate_keep_review_but_path_dependent`，暂不部署。
- [x] 人工复盘 `atr_reclaim_0_35` 近端关键赢家/错过赢家路径：variant-only 赢家 reclaim margin 均超过 0.35 ATR，但 baseline 错过的 TP2 赢家也质量不差，且结果强受 `max_active_positions=5` 容量路径影响；状态降为 `retest_path_dependent`。
- [x] 做 `capacity_and_opportunity_order_review` 非参数复核：容量约束真实存在，部分赢家确实被长持仓/低质量仓位占用路径影响，但证据混合，不能据此修改 `max_active_positions` 或 score 排序。
- [x] 做 `signal_fill_timing_audit`：审计 entry reclaim 的 `signal_time` / `decision_time` / `fill_time`、同根 K 线 exit/entry 顺序和 fill price 口径；结论 `timing_audit_warn_same_bar_ambiguity`，Stage 1 必须显式记录 same-bar ambiguity。
- [x] 完成 `blocked_entry_event_export`：导出唯一 blocked event、`block_reason=max_active_positions`、candidate rank、active slots snapshot、`fill_time_assumption`、`active_snapshot_after_exits`、`same_bar_entry_exit_possible` 和 `same_bar_entry_tp1_possible`；canonical run `110c51eef593` 复跑导出 512 个事件，`replay_entered_trades=58` 与 source 一致。
- [x] 做 `replay_consistency_audit`：确认 blocked event export 与 canonical baseline 的 entered trades、entry time、active count path、候选排序和 blocked event 重复运行一致；结论 `replay_consistency_pass_with_ordering_limit`，source/replay entered trades、active path、final equity、blocked event repeat mismatch 均为 0，但候选排序只通过源码 marker + 重复事件签名间接验证。
- [x] 做 `stale_slot_continuation_review`：独立评估 pre-TP1 仓位达到 42 bars 后继续持有的边际价值，统一 `42 bars = 168h` 口径；结论 `stale_slot_continuation_weak_retest`，26 个合格 stale slots，`forward_R_42_mean=-0.132`，`eventual_continuation_R_mean=-0.129`，支持继续诊断 replacement 但不部署。
- [x] 做 `blocked_candidate_vs_stale_slot_review`：只比较排序第一的 capacity-blocked candidate 与事前规则选出的 pre-TP1 stale slot，post-TP1 仅作对照，oracle 仅作上限；结论 `replacement_edge_not_supported`，42 个合格比较事件中 `net_delta_R_42_mean=0.309` 但 median `-0.223`、positive ratio `42.9%`、20% trimmed mean 约 `0.001`，不进入 shadow replacement。
- [ ] 测试更靠近 `entry_low` 的入场方式，而不是默认按 `entry_high` 附近成交。
- [ ] 要求 RSI 出现恢复，例如从 45-55 区间重新向上。
- [ ] 拒绝主要由放量下跌驱动的形态。
- [ ] 避免在 4h 趋势仍明显向下时接飞刀。

## Priority 3：优化卖出规则

- [ ] 测试 TP1 部分止盈，例如 TP1 卖出 50%。
- [ ] TP1 触达后将止损移动到保本价。
- [ ] 测试 TP1 后使用 4h EMA20 跟踪止损。
- [ ] 测试 TP1 后使用 ATR 跟踪止损。
- [ ] 对比固定 TP2 和趋势跟踪退出规则。
- [ ] 测试 ATR 动态止损，替代单纯结构固定止损。

## Priority 4：回测与 A/B 纪律

- [x] 增加 `backtest-universe` snapshot 模式：用当前 Binance 市场快照选币，再回放历史 K 线，并在报告中记录快照元数据和幸存者偏差警告。
- [x] 完成 Dynamic Universe Backtest MVP：每日用已收盘历史 K 线重建 universe，再生成候选交易计划。来源：2026-06-06 universe snapshot smoke test。
- [x] 增加 K 线无数据负缓存：新上市币在指定历史区间无数据时，不要在后续 dynamic-universe smoke 中反复请求。
- [ ] 在 K 线缓存足够热之后，不使用 `--source-limit` 跑更大的 dynamic-universe A/B 实验。
- [ ] **CRYPTOTRADIN-89 / backlog**：建设 point-in-time 历史币池，降低 dynamic universe 回测中的退市幸存者偏差；完整范围与正式闸门重跑依赖见本文件顶部“Baseline 盈亏归因三道闸门”。
- [ ] 每次实验只改变一个策略维度。
- [ ] 每次实验使用同一个 symbol universe 和同一个日期区间。
- [ ] 对比净收益、最大回撤、胜率、Profit factor、平均 R、止损率和交易次数。
- [ ] 每份实验报告使用清晰的规则名和版本号保存。
- [ ] 每次实验保留简短决策说明：应该保留、回滚还是继续复测。
- [x] 增加 A/B 多时段汇总报告：`python main.py abtest-summary --experiment ... --mode dynamic_universe --reports-date ...`。
- [x] 用更长近端窗口继续验证 `liquidity_50m`；`2025-06-01 -> 2026-06-01` 样本充足且方向继续改善。
- [x] 增加 A/B walk-forward 编排命令：`python main.py abtest-walk-forward --experiment ... --periods ...`。
- [x] A/B 汇总增加时段重叠分析：输出 `unique_coverage_days` 和 `overlap_periods`，重叠窗口保持 `retest`。
- [x] A/B 汇总增加 dynamic universe 偏差提示：输出当前 `exchangeInfo` master 依赖和 `source_limit` 截断风险。
- [x] 用非重叠 walk-forward 窗口验证 `liquidity_50m`：`2025-01-01 -> 2025-06-01` 样本不足，`2025-06-01 -> 2026-06-01` 样本充足且改善，整体仍为 `retest`。
- [x] 用更大 dynamic universe 复测 `liquidity_50m`：`source-limit 150 / max-symbols 40` 样本充足且方向继续改善，但仍为 `retest`。
- [x] 支持保存/加载 dynamic universe `SymbolMaster` JSON，让 A/B 和 walk-forward 可以复用同一份固定 master。
- [x] 增加 `dynamic-symbol-master` 导出命令，并生成 `reports/2026-06-09/dynamic_master_source150.json`。
- [x] 用固定 `SymbolMaster` 文件复跑 `liquidity_50m` 的非重叠 walk-forward；近端段样本充足且方向继续改善，整体仍为 `retest`。
- [x] 导出不截断的 full dynamic `SymbolMaster`：`reports/2026-06-09/dynamic_master_full.json`，当前 master_count=418。
- [x] 用 `dynamic_master_full.json` 复跑 `liquidity_50m` 近端窗口：样本充足且方向继续改善，但策略仍为负收益，结论 `retest`。
- [x] 用 `dynamic_master_full.json` 跑 `liquidity_50m` 非重叠 walk-forward；早期窗口仍样本不足，近端窗口样本充足且改善，整体 `retest`。
- [x] 延长 full master 早期窗口到 `2025-01-01 -> 2025-09-01`；样本充足且改善延续，但仍为负收益，结论 `retest`。
- [x] 对 full master `liquidity_50m` 结果做市场环境分层：亏损主要来自 `RISK_ON` 和 `RISK_OFF`，variant 在两者中均减亏但仍为负。
- [x] 设计 `RISK_OFF` 下一轮规则 A/B：新增 `risk_off_no_core_buy`，测试弱市是否连 BTC/ETH 也暂停新开仓。
- [x] 跑完 `risk_off_no_core_buy` full master A/B：`RISK_OFF` 闭合交易降到 0，整体减亏但 `RISK_ON` 略恶化，结论 `retest`。
- [x] 设计 `RISK_ON` 下一轮规则 A/B：新增 `top_n_3`，测试降低每次扫描候选容量是否能减少同日相关拥挤开仓。
- [x] 跑完 `top_n_3` full master A/B：`RISK_ON` 净 PnL 从 -1123.23 改善到 -212.97，但 `RISK_OFF` 不变，结论 `retest`。
- [x] 设计 `risk_off_no_core_top_n_3` 组合实验：同时关闭 RISK_OFF 核心币买入并将 `top_n` 降到 3。
- [x] 运行 `risk_off_no_core_top_n_3` full master A/B：单窗口转正，PF 约 1.00，净收益 +1.04%，但仍需非重叠 walk-forward。
- [x] 跑完 `risk_off_no_core_top_n_3` full master 非重叠 walk-forward 第一段 `2025-01-01 -> 2025-06-01`：方向改善但样本不足，结论 `retest`。
- [x] 跑完 `risk_off_no_core_top_n_3` full master 非重叠 walk-forward 第二段 `2025-06-01 -> 2026-06-01`：样本充足且继续改善，但仍为负收益，结论 `retest`。
- [x] 汇总 `risk_off_no_core_top_n_3` 两段 full master 非重叠 walk-forward：2 段无重叠、仅 1 段样本充足，结论 `retest`。
- [x] 设计下一轮 `RISK_ON` 入场 A/B：新增 `entry_reclaim_close`，要求 4h 收盘重新站上 `entry_high` 后才允许入场。
- [x] 运行 `entry_reclaim_close` full master A/B：`RISK_ON` 大幅减亏但整体仍为负收益，结论 `retest`。
- [x] 对 `entry_reclaim_close` 做 full master 非重叠 walk-forward 近端段 `2025-06-01 -> 2026-06-01`：variant 转正，`RISK_ON` 明显转正。
- [x] 对 `entry_reclaim_close` 做 full master 非重叠 walk-forward 早期段 `2025-01-01 -> 2025-06-01`：样本不足，PF 略降但净收益和回撤小幅改善，整体仍为 `retest`。
- [x] 汇总 `entry_reclaim_close` full master 非重叠 walk-forward：近端转正但早期样本不足，整体仍为 `retest`。
- [x] 设计 `entry_reclaim_close + risk_off_no_core_buy` 组合 A/B：新增 `risk_off_no_core_entry_reclaim`，验证近端 `RISK_ON` 转正能否与弱市停开核心币互补。
- [x] 运行 `risk_off_no_core_entry_reclaim` full master A/B：PF 略高于 1、净收益接近打平，`RISK_OFF` 清零但 `RISK_ON` 仍为负，结论 `retest`。
- [x] 对 `risk_off_no_core_entry_reclaim` 做 full master 非重叠 walk-forward 早期段 `2025-01-01 -> 2025-06-01`：方向减亏但样本不足，`RISK_ON` 仍全止损。
- [x] 对 `risk_off_no_core_entry_reclaim` 做 full master 非重叠 walk-forward 近端段 `2025-06-01 -> 2026-06-01`：样本充足且转正，`RISK_ON` 与 `NEUTRAL` 改善明显。
- [x] 汇总 `risk_off_no_core_entry_reclaim` full master 非重叠 walk-forward：2 段无重叠、仅近端样本充足，整体仍为 `retest`。
- [x] 为 `risk_off_no_core_entry_reclaim` 扩大早期样本：将早期段扩展到 `2024-07-01 -> 2025-06-01`，两段 full master 非重叠 walk-forward 均样本充足且转正，verdict=`candidate_keep_review`。
- [x] 设计下一轮 `RISK_ON` 退出 A/B：新增 `tp1_breakeven_stop`，测试 TP1 命中后将止损移动到入场价。
- [x] 运行 `tp1_breakeven_stop` full master A/B：PF、净收益、止损率均恶化，结论 `reject_candidate`，不进入 walk-forward。
- [x] 设计下一轮退出 A/B：新增 `tp1_ema20_trailing_stop`，测试 TP1 命中后改用 4h EMA20 跟踪止损替代立刻保本。
- [x] 运行 `tp1_ema20_trailing_stop` full master A/B：PF 0.58→0.75，avg_R -0.32→-0.14，净收益 -13.17%→-10.31%，方向改善但绝对值仍为负，结论 `retest`；需跨时段 walk-forward 或与 `risk_off_no_core_entry_reclaim` 组合验证。
- [x] 对 `tp1_ema20_trailing_stop` 做非重叠 walk-forward 两段：早期段（2024-07→2025-01）PF 1.30→1.41、净收益 +7.14%→+11.82%；近端段（2025-01→2025-09）PF 0.58→0.75、净收益 -13.17%→-10.31%；两段方向均改善但近端绝对值仍负，结论 `retest`（MDD 近端小幅上升，TP2 rate 下降为副作用）。
- [x] 运行 `risk_off_no_core_entry_reclaim + tp1_ema20_trailing_stop` 组合实验：早期段（2024-07→2025-06）PF 0.91→1.53、净收益 -5.59%→+16.74%、MDD 18.72%→14.99%；近端段（2025-06→2026-06）PF 0.73→1.05、净收益 -10.62%→+1.21%、MDD 24.24%→18.68%；两段均样本充足、净收益/PF/MDD 全面改善，verdict=`candidate_keep_review`。
- [x] 对 `risk_off_no_core_entry_reclaim_ema_stop` 做 keep review：发现模拟盘口径缺失两项——`entry_reclaim_close` 检查（WATCHING 状态下 4h 收盘未站回 entry_high 时阻止入场）和 `tp1_ema_trailing_stop`（TP1 后 EMA20 跟踪止损）；已在 `paper_trader.py` 补全并对齐，`risk_off_core_buy_enabled` 口径原本一致，三项规则现已全部在模拟盘中生效，commit `417681d`。
- [ ] 正式 keep `risk_off_no_core_entry_reclaim_ema_stop`：将三项 override（`risk_off_core_buy_enabled=false`、`entry_reclaim_close_enabled=true`、`tp1_ema_trailing_stop_enabled=true`）写入默认 `settings.toml`；当前模拟盘有存量 WATCHING 持仓，写入后会立即对其生效，决定等模拟盘跑一段时间、观察到足够真实案例后再执行。

- [x] 修复 `tp1_ema_trailing_stop` 两个技术债：EMA 不足 20 根时不激活 trailing stop；`tp1_trailing_ema_stop_active` 持久化到 `paper_trades`，避免模拟盘重启/重载后丢失 TP1 EMA trailing 状态。
- [x] 做市值分层回测：将 `dynamic_master_full.json` 拆成 large-cap（BTC/ETH/BNB/SOL）和 altcoin，两组分别跑当前 sensitive 组合；近端窗口 large-cap 净收益 +3.46%、MDD 11.36%，altcoin 净收益 -10.26%、MDD 23.44%，结论为弱市中 altcoin 风险暴露更像主要拖累，large-cap 值得单独观察。
- [x] 跨区间复测市值分层：两段非重叠 walk-forward 完成。牛市（2024-07→2025-06）large-cap +14.14%/MDD 7.77%，altcoin +11.71%/MDD 15.92%；熊市（2025-06→2026-06）large-cap +3.46%/MDD 11.36%，altcoin -10.26%/MDD 23.44%。large-cap 熊市优势显著，两段均有样本，结论 `candidate_keep_review`，可推进 `large_cap_only_risk_off` 实验。
- [x] 做持仓时间过滤实验：新增 `max_holding_30x4h_no_tp1`，入场后 30 根 4h 未触 TP1 则 `TIME_EXIT`；近端 full master A/B 显示净收益 3.32% -> 27.28%、MDD 20.85% -> 11.84%、PF 1.11 -> 1.56，结论 `retest / candidate_keep_review`。
- [x] 跨区间复测 `max_holding_30x4h_no_tp1`，并尝试 18/42 根 4h 两个相邻阈值：三阈值两段全部正向改善，方向稳健，不是过拟合。42根 MDD 最低（近端 9.27%），两段净收益分别 +31.66%/+26.93%，是最平衡候选；18根净收益最高但持仓时间过短；30根近端绝对净收益最高（+27.28%）但 MDD 略高于 42根。结论 `candidate_keep_review`，建议优先考虑 42根。
- [x] 将 `max_holding_42x4h_no_tp1` 与当前 sensitive 组合叠加并完成两段非重叠 walk-forward：两段 PF、Sharpe、净收益均改善，近端 MDD 20.74% -> 11.05%，但较早窗口 MDD 18.03% -> 20.66%，结论 `retest`；95 笔 TIME_EXIT 后续路径更偏向止血，但存在延迟启动赢家，不写入默认配置。
- [x] 完成条件式 42 根相对“无时间退出”的初筛：两段非重叠 walk-forward 均明显改善，但该实验不能回答条件式是否优于固定 42 根。
- [x] 完成固定 42 根 vs 条件式 42 根严格单变量 A/B：早期窗口条件版净收益 31.86% -> 27.57%、PF 1.48 -> 1.38、MDD 20.66% -> 21.04%；近端窗口净收益 15.95% -> 30.75%、PF 1.31 -> 1.64、MDD 11.05% -> 12.40%。结论 `retest`，条件版存在阶段依赖，暂不部署。
- [x] 用 `max_holding_42_fixed_vs_conditional_sensitive` 补更早非重叠窗口 `2023-07-01 -> 2024-07-01`：条件版 Net 38.96% -> 22.26%、PF 1.32 -> 1.20、Sharpe 1.40 -> 0.89、MDD 19.81% -> 20.69%，结论 `reject_candidate`；三窗口中条件版 2 段变差、3 段 MDD 均更高，不部署 `max_holding_bars_conditional=true`。
- [ ] 3 周 paper 观察期结束后，优先评估固定 `max_holding_bars_without_tp1=42` 是否写入默认 `settings.toml`；须先确认 db stability 5 天稳定窗口空闲，并结合模拟盘持仓时长与 TIME_EXIT 案例人工复盘。
- [ ] 如继续研究延迟赢家保留，另开单变量实验：42 根后只有在 price > entry、price > EMA20 且 EMA20 斜率为正时才允许继续持有。
- [x] 设计 large-cap 单独入场规则实验：若市值分层复测确认 large-cap 在弱市仍正收益，新增 `large_cap_only_risk_off` dimension，RISK_OFF 时只允许 BTC/ETH/BNB/SOL 入场，altcoin 全部暂停；需在 `abtest.py` 注册 dimension、`experiments.toml` 加实验定义。实验已完成两段 walk-forward：早期段（2024-07→2025-06）variant net +2.37%→+13.54%（+11.17%），近端段（2025-06→2026-06）variant net +3.12%→-3.12%（-6.24%）。两段方向相反，结论 `retest`；在已有 altcoin 组合上叠加 BNB/SOL RISK_OFF 入场反而在熊市拖累整体，与单独 large-cap 回测结论不一致，暂不 keep。
- [ ] 2026-07-02 模拟盘复盘决策：根据 3 周观察结果（entry_reclaim 拦截次数、RISK_OFF 频率、现有持仓 WLDUSDT/ONDOUSDT 结果）决定 sensitive 组合是 keep、调参还是继续观察。
- [x] 建实验结论索引页：新增 `python main.py experiment-index`，生成 `reports/2026-06-11/experiment_index_2026-06-11_v2.md`。
- [x] 增强实验结论索引页：汇总 `reports/` 中的关键实验，按 `experiment_id` 聚合，输出实验名、时间段、核心变更、结论、`keep/retest/reject`、下一步；`*_review_*.md` frontmatter 覆盖自动 summary，生成 `reports/2026-06-18/experiment_index_2026-06-18_v1.md`。
- [x] 准备 3 周观察仪表：新增 `python main.py observation-dashboard`，并接入 `python main.py daily`，每天输出 `RECLAIM_PENDING` 后续、TP1 EMA trailing、开放持仓时长和 RISK_OFF 今日候选摘要。
- [x] 增强 3 周观察仪表：daily/4h 自动汇总 `RECLAIM_PENDING` 次数与后续、TP1 EMA stop 激活/抬止损/出场统计、开放持仓时长、RISK_OFF 下是否仍产生新计划，并新增 `Run Health`、`Stale Running Run 检测`、`42-bar Holding Review`，确保 2026-07-02 复盘可直接基于证据判断。

## 2026-07-02 后两周观察路线

- [ ] 冻结当前 `settings.toml`，继续 daily + 4h 至少观察 2 周；除非出现明确红线，不修改策略参数或 paper 状态机。
- [x] 新增 opportunity audit 报告：按独立 `plan_id` / `symbol` 统计 `avoided_losers`、`missed_winners`、`false_entries`，尤其不要只按 `RECLAIM_PENDING` 事件次数判断。
- [x] 补 BTC/ETH 正式窗口基准：每个验收窗口输出 BTC/ETH 收益、最大回撤和趋势状态，用于判断策略空仓或亏损是否由市场环境解释。
- [x] 逐笔复盘 8 笔 entered trades：记录入场原因、入场时 `market_regime`、最大浮盈 R、是否接近 TP1、失败原因，并归因为选币、入场、止损、退出或市场问题。
- [x] 2026-07-16 阶段检查已于 2026-07-25 补跑完成：`paper checkpoint` 返回 `formal_audit_ready`，并生成 formal audit、`entry_reclaim_confirm_1bar` shadow replay、`relative_strength_gate` shadow replay；核心证据为 `data_link_verdict=partial_pass`、`config_hash_stable=true`、`daily_success=11/14`、`paper_4h_success=56/70`、`mature=36`、`right_censored_ratio=40.0%`。
- [x] 补强 `paper audit` 规范：已完成样本成熟规则、`right_censored/open_unknown` 标记、`RECLAIM_PENDING` reconciliation、R 倍数反事实 PnL、opportunity funnel 和数据链路一致性检查；旧窗口增强报告已生成至 `reports/2026-07-08/paper_opportunity_audit_2026-06-19_2026-07-02_demo_v5.md`。
- [x] 完成 `entry_reclaim_confirm_1bar` shadow replay MVP：新增 `python main.py paper shadow-replay --variant entry_reclaim_confirm_1bar`，旧窗口报告生成至 `reports/2026-07-08/paper_shadow_replay_entry_reclaim_confirm_1bar_2026-06-19_2026-07-02_demo_v2.md`；仅离线诊断，不修改 live paper 配置。
- [x] 完成 `relative_strength_gate` shadow replay MVP：新增 `python main.py paper shadow-replay --variant relative_strength_gate`，旧窗口报告生成至 `reports/2026-07-08/paper_shadow_replay_relative_strength_gate_2026-06-19_2026-07-02_demo_v1.md`；仅离线诊断，不修改 live paper 配置。
- [x] 准备 2026-07-16 阶段检查 runbook：新增 `2026-07-16-paper-checkpoint-runbook.md`，明确 checkpoint、formal audit、shadow replay、interim report 分流和禁止启动 A/B 的红线。
- [x] 准备 2026-07-16 一键执行脚本：新增 `scripts/run_paper_checkpoint_review.ps1`，先检查 `settings.toml` 无 diff，再运行 checkpoint 严格模式；只有 `formal_audit_ready` 才继续生成 audit 和两个 shadow replay。
- [x] 用增强版 audit 先复核 2026-06-19 -> 2026-07-02 旧窗口，确认新字段能解释旧报告中的 `avoided_loser=25`、`missed_winner=12`、`false_entry=7` 和 `neutral_or_unknown=34`；生成 `reports/2026-07-08/paper_opportunity_audit_2026-06-19_2026-07-02_demo_v2.md`。
- [x] 2026-07-16 阶段检查后决策：暂不启动 `2026-07-06-abtest-plan.md` 中的正式 A/B，也不修改 `settings.toml`；formal audit 显示 `defense_net_R=-24.35`、`missed_winner=11`、`avoided_loser=7`、`false_entry=7`，说明需要先补强离线归因和 opportunity set，而不是直接部署新过滤器。
- [x] 两周后按证据决定下一步实验方向：已补跑 `2026-07-03 -> 2026-07-25` 扩展窗口，`right_censored_ratio` 从 40.0% 降至 21.6%，formal audit 结论为 `review_entry_quality`，下一步优先研究入场/动量/相对强度，不改退出规则。
- [x] GPT 进场方案评审后补强 shadow replay 统计口径：`paper shadow-replay` 已新增 R 汇总、TP1/near-TP1 rate、stop-first rate、source 分层、baseline first-hit 分层和 decision/source 分层；扩展窗口报告已生成至 `reports/2026-07-25/`。
- [x] GPT 进场方案评审后补充 ATR 标准化字段：`OpportunityRow` 已补 `distance_to_support_atr`、`reclaim_margin_atr`、`stop_distance_atr`、`pullback_from_recent_high_atr`，先用于离线报告，不直接改 live/paper。
- [x] GPT 进场方案评审后固定 shadow experiment 的 opportunity set：新增 `paper shadow-experiment`，每次写出固定 JSON 样本和 `opportunity_set_hash`；首轮三个实验均使用 `9468fbe1bab35767`。
- [x] 设计并实现 `reclaim_quality_matrix` 离线实验：首轮扩展窗口报告 `paper_shadow_experiment_reclaim_quality_matrix_2026-07-03_2026-07-25_demo_v2.md`，结论 `retest`；`confirm_1bar` 错过 4 个 winner，`atr_reclaim_0_25` 和 `quality_close` 暂更稳但仍不能部署。
- [x] 设计并实现 `momentum_pullback_definition_ab` 离线实验：首轮扩展窗口报告 `paper_shadow_experiment_momentum_pullback_definition_ab_2026-07-03_2026-07-25_demo_v2.md`，结论 `retest`；`trend_support_atr_pullback` 的 missed winner 最少且 Total Decision R 为正，优先后续复测。
- [x] 设计并实现 `relative_strength_soft_gate` 离线实验：首轮扩展窗口报告 `paper_shadow_experiment_relative_strength_soft_gate_2026-07-03_2026-07-25_demo_v3.md`，结论 `retest`；`btc_eth_soft_minus_0_5` 错过赢家最少，`btc_eth_hard_0` 过滤亏损最多，需继续跨窗口复测。
- [x] 跨窗口复核三项 fixed opportunity shadow experiment：已补跑 `2026-06-19 -> 2026-07-02` 与 `2026-07-17 -> 2026-07-25`，并汇总到 `reports/2026-07-25/paper_shadow_experiment_cross_window_review_2026-07-25_v1.md`；结论仍为 `retest`，优先级暂定 `btc_eth_soft_minus_0_5`、`atr_reclaim_0_25`、`trend_support_atr_pullback`。
- [x] 下一轮正式 A/B 只选择一个维度先做：已注册并运行 `relative_strength_soft_gate_btc_eth_minus_0_5` dynamic-universe A/B；两段非重叠窗口净收益、PF、Sharpe 和止损率均改善，但早期窗口 MDD 16.59% -> 18.96% 恶化，结论 `retest`，不部署。
- [x] 复核 `relative_strength_soft_gate_btc_eth_minus_0_5` 的早期窗口 MDD 恶化来源：variant-only trades 净贡献 +565.32，但 11 月 winner cluster 抬高权益峰值后，12 月、1 月和 5 月新增止损簇扩大 peak-to-trough；结论仍为 `retest`。
- [x] 设计并运行 `relative_strength_soft_gate` 阈值敏感性 A/B：`-1.0` 近端窗口退化，`0.0` 近端最强但早期 MDD 最差，`-0.5` 仍最平衡但不能 keep；结论 `retest`，不部署。
- [x] 下一轮正式单变量 A/B 转向 `reclaim_quality_matrix / atr_reclaim_0_25`：已注册 dynamic-universe A/B 维度并完成两段 walk-forward；不叠加相对强度门槛，结论 `retest`。
- [ ] 暂不把 MACD 升级为 `macd_hist_4h > 0` 硬门槛；如研究 MACD，仅做 histogram 斜率、连续恶化、reclaim 时改善等离线变体。

## 运维待办

- [x] Windows 任务计划 `CryptoTrading_DailyPaperUpdate` 已固定为每天 20:05；2026-06-13 08:38 检查时任务为 `Ready`，最近一次 2026-06-12 20:05:02 成功且 `LastTaskResult=0`，下一次为 2026-06-13 20:05。
- [x] 完成 SQLite 三周观察基础设施与主数据层切换：`runs`、`market_scans`、`paper_plans`、`paper_events`、`paper_snapshots`、WAL、30 秒 timeout、UTC 时间、daily_full run_id、snapshot、db-summary/events/export；`db-summary` 已直接汇总三周核心指标与 daily/4h 北京时间覆盖日期；失败 run 会记录 `run_id`、当前 `step` 和原异常；paper update/report/dashboard 已读取结构化主表，legacy 表仅保留兼容镜像；故障注入测试证明单 plan 的状态、事件和快照原子回滚，且不阻断后续 plan。
- [x] 完成连续 5 天新版 `daily_full` 稳定性观察并运行 `python main.py db stability --days 5`：2026-07-25 -> 2026-07-29 连续 5 个 daily run 全部 `ready=true`，`ready_for_4h_task=true`，`observed_config_hashes=["be7ec39ec21f6a83"]`，无 duplicate plan/event、foreign key、UTC timestamp、config hash 或 database health errors。
- [x] 2026-08-06 将 Windows daily/4h 计划任务安装脚本改为直接调用统一入口 `scripts/run_logged_paper_task.ps1 -Mode daily|paper_4h`：4h 仍固定 00:10、04:10、08:10、12:10、16:10，禁止 scan/add-from-scan；设置唤醒运行、错过后立即运行、失败后每 5 分钟重试 3 次、`IgnoreNew` 防同任务重入和 30 分钟 4h 上限；用户已确认 daily 20:05 后下一次 4h 为 00:10，暂不增加跨任务互斥锁。
- [x] 2026-06-18 用户确认 6/17 缺失样本为已知外部用量中断后，提前以 `-RequiredStableDays 1` 在管理员 PowerShell 安装 `CryptoTrading_4H_PaperUpdate`；任务已注册 00:10、04:10、08:10、12:10、16:10 五个触发器，当前 `LastTaskResult=267011` 表示尚未首次运行，下一步观察 2026-06-19 00:10 首轮 4h run 是否成功。

## TODO 维护规则

- 默认使用中文记录 TODO。
- 保留必要英文术语、命令名、配置键和状态值，例如 `BUY_CANDIDATE`、`sample_sufficient`、`python main.py ...`。
- 每条 TODO 必须是可执行动作，不写泛泛想法。

## 2026-07-29 Stage N0 / N1 当前状态

- [x] 完成 `atr-reclaim-n0-readiness-audit`：固定 `atr_reclaim_0_35`、`2023-07-01 -> 2024-07-01`、`reports/2026-06-09/dynamic_master_full.json`，输出 `reports/2026-07-29/atr_reclaim_n0_readiness_audit_2026-07-29_v1.md`。
- [x] 生成 N1 diagnostic retest card：`reports/2026-07-29/atr_reclaim_0_35_n1_diagnostic_retest_card_2026-07-29_v1.md`，明确主检验只能是 baseline vs fixed `atr_reclaim_0_35`，相邻阈值只允许探索性记录。
- [ ] 优先补齐 listing-date enriched `SymbolMaster` 或历史 membership 证据，然后重跑 N0；当前 `listing_dates_present=false`，第三窗口只能作为 diagnostic，不能作为 clean confirmatory validation。
- [ ] 若用户明确批准在 caveat 下继续，才运行 N1 diagnostic A/B；运行后必须同时报告组合层指标、direct filtered vs retained 机制层证据、symbol/month/symbol-month cluster concentration。

## 2026-07-30 Stage N1 diagnostic retest 当前状态

- [x] 完成 `atr_reclaim_0_35` 第三窗口 diagnostic A/B：`2023-07-01 -> 2024-07-01`，baseline run `86861b2dd032`，variant run `0d78a8dc60e3`。
- [x] 完成 N1 机制层复核：新增 `reports/2026-07-30/atr_reclaim_0_35_n1_diagnostic_retest_review_2026-07-30_v1.md`，结论 `retest_path_dependent`。
- [ ] 构建 listing-date enriched `SymbolMaster` 或历史 membership 证据，然后重跑 N0。
- [ ] 改进 opportunity alignment：为 baseline/variant 输出 strict opportunity id、capacity state at decision 和 direct filtered/retained event export，避免把 path/capacity timing 误判为 filter quality。

## 2026-07-30 Stage N2 universe gate ????
- [x] ?? `atr_reclaim_stage_n2_universe_audit`?? 418 ? current master symbols ?? listing date??? Binance public-data monthly 1d files ?? `2023-07-01 -> 2024-07-01` historical membership??? `diagnostic_only_historical_membership_gap`?
- [x] ?? listing-enriched master ?? `atr-reclaim-n0-readiness-audit`?N0 ?? `n0_conditional_pass_with_alignment_warning`????????? N2-B ? `147` ? historical symbols ?????
- [x] ?? gate decision???????? clean confirmatory validation ????????? N1??????????`atr_reclaim_0_35` ????????? diagnostic?
- [ ] ?? historical symbol membership dataset??? `listing_time / delisting_time / first_kline_time / last_kline_time / tradable_from / tradable_to / source / confidence`?????????????????

## 2026-07-30 Stage N3 historical membership dataset ????
- [x] ?? `atr_reclaim_stage_n3_historical_membership_dataset`?? N2 ? `147` ? missing historical symbols ????????? standard-like historical gap?
- [x] ?? N3 gate decision?`excludable_missing_count=20`?`standard_gap_count=127`?`standard_gap_ratio_pct=32.32%`????? `third_window_not_recoverable_without_historical_master`?
- [ ] ? 127 ? standard-like missing symbols ?? source-backed mapping??? true delisted?rename/migration?base replacement??????????????????
- [ ] ? historical master ??? `listing_time / delisting_time / first_kline_time / last_kline_time / tradable_from / tradable_to / source / confidence`?

## 2026-07-30 Stage N4 historical master MVP ????
- [x] ?? `atr_reclaim_stage_n4_historical_master_mvp`??? 413 ? historical master MVP ? 127 ? blocking review queue?
- [x] ?? gate?verdict=`historical_master_mvp_built_validation_blocked`?MVP ??? A/B?????????????
- [ ] ???? blocking review queue????? `months_in_window_count=12` ? last_kline_month ????? symbols?????????????????????? current exchangeInfo ?????
- [ ] ?? official-source mapping ???????? blocking symbol ?? `source_url / source_type / mapped_to / delisting_time / confidence / notes`?

## 2026-07-30 atr_reclaim ???????????
- [x] ???? `abandon_2023_2024_window_for_atr_reclaim_validation`?2023-07-01 -> 2024-07-01 ???? `atr_reclaim_0_35` ?????
- [x] ?? `atr_reclaim_0_35_status=experimental_candidate_unvalidated`??? keep??? rejected?????
- [x] ?? N0-N4 ??? diagnostic evidence???????????????????? `0.35` ??????
- [x] ?? candidate recent-window eligibility audit?????????????? `atr_reclaim_0_35` A/B ??? verdict=`no_clean_recent_window_available_for_strong_historical_validation`
- [x] ?? `accept_atr_reclaim_0_35_as_provisional_research_incumbent` ????? incumbent/challenger ???????? reference baseline?`atr_reclaim_0_35_shadow`?new challenger ??????
- [x] ?? prospective shadow observation schema??? reference baseline / `atr_reclaim_0_35_shadow` / research incumbent / challenger ???????capacity state?direct filtering ? path contribution?
- [ ] ???????????????? A/B?? prospective shadow observation ????????
- [x] ?? prospective shadow observation MVP?????? `atr_reclaim_0_35` ? baseline/variant ?????????????????????????????? mature outcome review?
- [x] ?? live decision-state shadow logging??? paper 4h update ??????????? `active_positions`?capacity state?reference baseline decision?`atr_reclaim_0_35_shadow` decision ? opportunity id?
- [x] 完成 live decision-state shadow logging 的 daily/import 候选级记录：scan candidate 已写入 `reference_baseline` / `atr_reclaim_0_35_shadow` / `research_incumbent` 三条参照线。

## 2026-07-30 atr_reclaim prospective shadow observation 后续

- [x] 完成 daily/import candidate-level shadow context logging：`paper add-from-scan` 现在为每个 scan candidate 写入 `reference_baseline`、`atr_reclaim_0_35_shadow`、`research_incumbent` 三条候选级参照记录；该记录不控制 paper 下单。
- [x] 补充 shadow decision maturity review：新增 `python main.py paper shadow-maturity`，汇总 `paper_shadow_decisions` 中 candidate-level 与 4h decision-level 样本，按 `line_name`、`stage`、`capacity_state`、`scanner_action`、terminal status 输出成熟度、右截尾和结果分层；当前真实库报告为 `no_shadow_samples_yet`。
- [x] 修复 4h/paper update 的 ticker API 瞬断阻塞：`ticker_24hr` 失败时现在为 open plan 写入 `API_DELAY_SKIPPED` 和 snapshot，run 可成功结束并保留诊断，不再因一次 SSL/网络错误阻断后续报告链路。
- [ ] 等待足够前向样本后，比较 `atr_reclaim_0_35_shadow vs reference_baseline` 的直接过滤贡献和容量路径贡献；未达到样本门槛前不得把 `0.35` 升级为 paper deployment。
- [x] 验证下一次 4h 任务成功后会自动生成 `paper_shadow_maturity_review`：手动运行 `python main.py paper cycle --no-obsidian` 成功，生成 `paper_shadow_maturity_review_2026-07-30_demo_v7.md`；当前仍为 `no_shadow_samples_yet`。
- [x] 增强 `paper_shadow_maturity_review` 的等待诊断：无 shadow rows 时报告 open plans、latest scan、latest daily/4h run 和 next trigger；最新 v8 显示 1 个 `WATCHING` plan `ONDOUSDT`，等待 daily/import 或 entry-zone 4h decision。
- [ ] 等待下一次 daily scan/import 或 open plan 触发 entry-zone 4h decision 后，再检查 `paper_shadow_maturity_review` 是否出现 candidate-level 或 plan-linked shadow rows。


# 2026-07-30 当前执行状态

- [x] 完成 fixed `max_holding_bars_without_tp1=42` 的 paper 前向复盘：3 个超过 `42 x 4h / 168h` 的 terminal 样本最终均 `STOPPED`，但只有 2 个独立 symbol，结论为 `defer_keep_review_insufficient_forward_evidence`，不修改 `config/settings.toml`。
- [ ] 继续 daily + 4h paper observation；等至少 5 个独立 symbol 或 8-10 个 over-42h terminal cases 后，再重开 fixed `max_holding_bars_without_tp1=42` keep review。
- [x] 完成 Priority 4 execution/state consistency precheck：paper DB、5-day daily stability、event/snapshot linkage 和 duplicate checks 通过；`paper_shadow_decisions` 仍为空，结论 `execution_precheck_pass_shadow_reconciliation_waiting_for_samples`。
- [ ] 下一次正常 daily scan/import 或 entry-zone 4h update 后，重新运行 `python main.py paper shadow-maturity --no-obsidian`，确认 `paper_shadow_decisions` 是否开始积累 candidate-level 或 plan-linked rows。
- [x] 新增 `python main.py paper shadow-reconciliation --no-obsidian`：三线 reconciliation 报告会检查 `reference_baseline`、`atr_reclaim_0_35_shadow`、`research_incumbent` 是否同机会齐全、是否误设 `controls_paper=1`、是否已有 terminal opportunity；当前真实库 verdict=`no_shadow_samples_yet`。
- [ ] 等 shadow rows 出现后，先运行 `paper shadow-reconciliation`，只有 complete opportunities 且 mature terminal opportunities 达到样本门槛后，才进入 direct filtering / path-capacity attribution。
- [x] 将 `paper shadow-reconciliation` 接入 `daily` 与 `paper cycle` 自动报告链路，并修正 maturity/reconciliation 自动报告生成时当前 run 误显示 `running` 的问题；验证 run `20260730_111428_76a80af1` 成功生成 maturity v9 与 reconciliation v2。
- [ ] 下次正常 daily/cycle 后同时检查 `paper_shadow_maturity_review` 与 `paper_shadow_reconciliation`，若仍为 `no_shadow_samples_yet`，继续等待正常 scan/import 或 entry-zone 触发，不手动制造样本。
- [x] 将 `paper shadow-reconciliation` 的 pre-attribution sample gate 代码化：默认至少 10 个 complete opportunities、5 个 mature terminal opportunities、3 个 independent symbols，且 `controls_paper rows=0`、`incomplete opportunities=0`，才会进入 `reconciliation_ready_for_attribution`。
- [ ] 即使 reconciliation 达到 pre-attribution gate，也只允许开始 direct filtering / path-capacity attribution；不得直接把 `0.35` 升级为 paper deployment。

## 2026-07-30 取消/冻结登记

- [x] 取消 2023-07-01 -> 2024-07-01 第三窗口的 historical membership 修复主线：不再补 listing date、delisting date、source-backed mapping 或 corrected N0/N1 来验证 `atr_reclaim_0_35`。
- [x] 冻结 N2/N3/N4 historical master 产物：保留报告、MVP、blocking review queue 和 diagnostic 结论，但不得再用于 keep/reject/deploy `atr_reclaim_0_35`。
- [x] 取消 127 个 standard-like missing symbols 的 source-backed mapping：除非未来独立项目明确要求重建 point-in-time historical master，否则不继续投入。
- [x] 当前主线锁定为 prospective shadow observation：等待正常 daily/import 或 entry-zone 4h update 产生 `paper_shadow_decisions`，不手动制造样本，不运行新的近端历史 `0.35` A/B。
- [x] 新增 `2026-07-30-atr-reclaim-prospective-shadow-runbook.md`：固化 shadow rows 出现前后如何检查 maturity/reconciliation、何时继续等待、何时允许进入 attribution、以及哪些动作仍禁止。
- [ ] 下一次正常 daily/cycle 后，按 `2026-07-30-atr-reclaim-prospective-shadow-runbook.md` 执行检查并记录结果。
## 2026-07-30 全局执行计划

- [x] 新增 `reports/2026-07-30/atr_reclaim_global_execution_plan_2026-07-30_v1.md`，统一记录当前背景、困难、正式决策、三线/四线对照框架和下一步 stage。
- [x] 明确 `atr_reclaim_0_35_shadow` 必须作为独立 challenger-like shadow line 长期保留，用于 `atr_reclaim_0_35_shadow vs reference_baseline`，避免后续失去判断 `0.35` 自身贡献的参照。
- [x] 2026-07-30 19:36 按 runbook 检查 `paper shadow-decisions`、`paper shadow-maturity` 和 `paper shadow-reconciliation`：`paper_shadow_decisions=[]`，maturity v10 与 reconciliation v4 均为 `no_shadow_samples_yet`。
- [x] 2026-07-30 19:41 复核 4h 自动任务：计划任务 16:10 `LastTaskResult=1` 且日志只有 start；手动运行同一 `scripts/paper_4h_update.bat` 成功，生成 run `20260730_114150_57deaf93`、maturity v11 与 reconciliation v5，仍为 `no_shadow_samples_yet`。
- [x] 增强 `scripts/run_logged_paper_task.ps1`：增加 PowerShell 级异常 `trap` 和 Python 路径检查，避免后续计划任务失败时只留下 start 而没有失败原因。
- [x] 2026-07-31 复核 overnight daily/4h：20:05 daily 与 00:10/04:10/08:10 4h 自动任务均已成功，`paper_shadow_decisions` 出现 15 行候选级记录，覆盖 5 个 scan candidates 与三条线；maturity v3=`candidate_context_only`，reconciliation v3=`reconciliation_waiting_for_terminal_outcomes`。
- [ ] 下一次正常 daily/cycle 后，继续检查 `paper shadow-decisions`、`paper shadow-maturity` 和 `paper shadow-reconciliation`；若仍为 `no_shadow_samples_yet`，继续等待正常样本，不手动制造样本。
- [ ] 等待 `ONDOUSDT` WATCHING plan 或后续新计划触发 entry-zone 4h decision，产生 plan-linked shadow rows；candidate-only rows 不得用于 direct filtering / capacity-path attribution。
- [ ] 当 reconciliation 达到 pre-attribution sample gate 后，只允许启动只读 direct filtering / capacity-path attribution，不得直接升级为 paper deployment。


## 2026-12-03 23:33 +08:00 - 旧方向封存

- [x] 收尾遗留脚本、讨论和已生成报告；数据库/研究输入独立备份并通过完整性检查；统一入口 `reports/2026-12-03/RESEARCH_ARCHIVE.md`。
- [x] 补记11月25日既有回测负结果；该固定规格封存，不接入正式系统。
- [x] 新方向已定义为日内顺势交易对象研究，核心问题与P0–P6路线见《日内顺势选币开发计划.md》；旧待办保留为历史，不自动续跑。


## 2026-12-03 23:38 +08:00 - 新方向：日内顺势交易对象

- [x] 建立六步研究设计草案，明确旧年份开发、2026继续封存、非重叠波段、净3R先后顺序与排名验证边界。
- [ ] 冻结候选资格、唯一5m确认、止损/期限、成本、波段去重、权重及验收标准；完成前不启动行情实验。
- [ ] 设计通过后审计旧年份1m及历史盘口可用性，决定可实现的研究层级；不能把报价unknown当作低价差通过。
- 入口：`reports/2026-12-03/INTRADAY_UNIVERSE_DESIGN.md`。


## 2026-12-03 23:42 +08:00 - 新方向开发队列（依赖顺序）

- [x] 交付《日内顺势选币开发计划.md》，定义阶段、产物、验收与停止条件。
- [ ] P0：冻结候选期、波段、唯一5m信号、止损/期限、成本、评分与验收精度。
- [ ] P1（依赖P0）：审计旧年份候选及1m/盘口资料，实现隔离读取和聚合。
- [ ] P2–P3（依赖P1）：实现画像、确认后路径与合成审计，按协议运行开发研究。
- [ ] P4–P5（依赖P3）：冻结开发排名并完成内部时间复核/组合诊断。
- [ ] P6（依赖验证数据边界明确）：独立确认；2026仍封存，当前不启动。

## 2026-12-03 23:46 +08:00 - 日内研究P0冻结

P0已完成协议/参数冻结；P1开始实现受限归档读取、资格清单和质量审计。入口scripts/intraday_universe/PROTOCOL.md。
