# CryptoTradingSystem 系统总览

更新时间：2026-10-15 +08:00

## 最新研究状态：实时1h price-only启动无法过滤假启动

`CRYPTOTRADIN-135`已在不读取未来4h确认的前提下，复用B watch和最近已完成4h资格，扫描每个4h区间前3根已完成1h K线的全部RT1 reclaim候选。早/近窗产生`1090/770`笔，成交取消、删失和因果违规均为0，候选1h/4h聚合全部通过。

主口径taker净收益为`-0.2984%/-0.3854%`、PF`0.844/0.783`，stress降至`-0.6704%/-0.7477%`，同币不重叠后仍为`-0.3817%/-0.4760%`。只有`60.33%/62.71%`候选事后保持到4h确认：保持组净收益`+0.5825%/+0.3309%`，未保持组则为`-1.6472%/-1.5880%`。裁决`reject_current_realtime_reclaim`：阶段A的理想改善主要来自未来确认过滤；当前实时price-only信号无法区分真启动与假启动，不追加参数、不改生产。完整报告：[实时1h动能启动验证](reports/2026-10-15/realtime_momentum_start_v1/report.md)。

## 前一研究状态：4h确认延迟真实，但有利1h上界仍未通过压力成本

`CRYPTOTRADIN-129`阶段A保持4h为研究锚点，只对最终已确认B事件检查确认K线内部的1h price-only reclaim。原策略在4h收盘边界立即成交，实际可研究的延迟最多1–3小时。早/近窗约`80.54%/80.57%`事件可提前，提前成交价优势中位`0.3749%/0.3540%`。

在已经知道未来4h会确认的偏有利上界中，taker平均净收益由`-0.1864%/-0.1645%`改善至`+0.3973%/+0.3210%`，配对区间明确为正；但stress成本下仍为`-0.0024%/-0.0599%`。由于这个上界没有计入独立1h扫描的假突破，仍不能通过压力成本，裁决`stop_lower_timeframe_timing_route`：延迟是重要机制，但单纯提前同一个B信号不是稳健充分解法，不授权阶段B或15分钟。完整报告：[动能时间颗粒度阶段A](reports/2026-10-15/momentum_resolution_stage_a_v1/report.md)。

## 前一研究状态：拆开ATR止盈/止损后，当前两个组件均未形成正期望

`CRYPTOTRADIN-134`已在同一B all-events入场上完成`fixed+fixed / ATR_TP+fixed_SL / fixed_TP+ATR_SL / ATR+ATR`四政策2×2归因，覆盖早/近两窗、`taker/stress/legacy_fee`与两种同根顺序。12个分支全部通过会计恒等、共同事件集、删失一致和旧fixed逐笔复现；同根顺序不翻转结论。

主口径中，ATR TP单组件早/近窗平均净收益为`-0.1718%/-0.0034%`，ATR SL单组件为`-0.1059%/-0.1170%`，均较fixed改善但仍为负；stress下也全部为负。两者相对fixed的14日配对common-R区间在两个窗口均跨零。早窗TP/SL边际改善并有正交互，近窗改善主要来自TP，SL边际很弱且交互为负，说明full ATR接近盈亏平衡不是一个跨窗稳定的单组件优势。裁决`reject_current_atr_components`：不继续扫描当前ATR参数，不改生产；结果只否定当前组件定义，不证明入场本身没有毛优势。完整报告：[ATR出口组件归因](reports/2026-10-15/atr_exit_component_attribution_v1/report.md)。

## 前一研究状态：ATR自适应出口修正尺度错配，但未形成正优势

`CRYPTOTRADIN-133`已比较固定`+5%/-3%/48h`与唯一预注册的`TP=5/3×ATR20 / SL=1×ATR20 / 48h`。两边使用完全相同的B all-events、next-open和成本，并按计划止损归一为1R公平比较。12个固定出口分支逐笔复现旧cashfix，主样本858/628笔全部配对。

ATR版本使早窗平均净收益`-0.1864%→-0.0134%`、近窗`-0.1645%→-0.0164%`，TIME由`15.62%→10.96%`、`30.10%→3.34%`；说明按波动调整距离确实处理了部分固定百分比尺度错配。但等风险平均净R仍为`-0.0317/约0`，R-PF为`0.943/约1.000`，14日配对改善区间均跨零；早窗MDD扩大，近窗stress成本下改善翻负。裁决`reject_preregistered_atr_exit`：这个具体1ATR/5:3ATR公式不能采用，不外推否定所有ATR出口。完整报告：[ATR自适应出口验证](reports/2026-10-14/atr_adaptive_short_exit_v1/report.md)。

分层显示RISK_ON相对改善、NEUTRAL相对恶化在两个窗口方向一致，但近窗RISK_ON的ATR版本自身仍略亏；这只为`CRYPTOTRADIN-131`市场状态问题提供观察，不授权自动启动。生产配置、paper和shadow保持不变。

## 前一研究状态：NATR20 未形成固定5%/3%出口的稳定适配过滤器

`CRYPTOTRADIN-132` 已在 B all-events、next-open、taker成本、stop-first和固定 `+5%/-3%/48h` 下完成。早窗冻结三分位切点为 `2.622% / 3.926%`，五个预注册连续选择器均未通过“胜率至少提高5个百分点且净期望、PF、尾部风险不恶化”的资格门。

最接近的低波动组早窗胜率提高 `+4.90pp`，平均净收益由 `-0.1864%` 变为 `+0.0405%`；但同一切点在近窗胜率只提高 `+0.76pp`，平均净收益由 `-0.1645%` 降为 `-0.1745%`。裁决 `reject_no_early_qualifier`：NATR能描述固定百分比出口在不同波动下的风险尺度，却没有形成跨窗口稳定的交易过滤优势；不添加过滤器、不运行 ATR 自适应出口、不改生产。完整报告：[固定出口波动适配诊断](reports/2026-10-14/fixed_exit_volatility_fit_v1/report.md)。

## 前一研究状态：Baseline 退出后恢复率未支持统一的退出过早解释

已完成`CRYPTOTRADIN-128`只读诊断：对冻结 repaired `confirmation_close` baseline 的87笔非容量`STOPPED`交易，从`exit_bar+1`开始观察原入场方向`+1R`恢复，主口径K40、敏感性K20/K80；窗口结束和同币再次入场按删失处理，未读取各窗口边界之后的数据。

K40恢复率早窗为`20/52=38.46%`，落在预声明灰区；近窗为`6/29=20.69%`，落在低恢复区。近窗17笔`other_or_inconclusive`亏损在K20/K40完整样本中均为0恢复，K80仅`1/16=6.25%`。市场顺风子组恢复率更高，早窗/近窗没有同向进入“退出可能过早”门槛。裁决`insufficient_or_window_inconsistent`：不把全体亏损归为单一机制，但近窗unknown不支持优先放宽退出；不建立退出参数实验、不改生产。完整报告：[Baseline退出后恢复率](reports/2026-10-14/baseline_post_exit_recovery_v1/report.md)。

## 前一研究状态：D6更早局部突破未获得开发资格

已按预注册协议完成`D6 vs C20`：D6为首次收盘突破此前6根4h high，C20为同构20根版本；共同资格、下一根4h开盘、taker成本、stop-first和`+5%/-3%/48h`完全相同。D6信号数早窗650→965、近窗457→671，但主口径平均净收益为早窗`-0.3802%`、近窗`-0.5064%`，两个窗口自身都为负。

相对C20，D6早窗恶化`-0.0820`百分点、近窗改善`+0.1932`百分点；14日区块95%区间分别为`[-0.289,+0.131]`和`[-0.096,+0.436]`，均跨零。早窗favorable-first和MFE都下降；近窗favorable-first略升但MFE略降。裁决`retest / insufficient / no_automatic_next_experiment`：更早并非稳定解决方案，不加squeeze、不改退出、不改生产。完整报告：[D6 vs C20诊断](reports/2026-10-13/breakout_d6_v1/report.md)。

## 2026-10-13 突破入场时机诊断

在同短出口入场比较失败后，用户提出20根4h新高可能使成交过晚。本轮只读复用C臂1,107笔，冻结主指标为“突破前20根低点至突破收盘已涨至少5%，但实际成交后48h再无5%空间”。早窗该比例45.69%（95%区间37.879%–58.778%），近窗57.99%（49.998%–66.668%）；双窗方向和严格门槛未同时成立，裁决`insufficient_or_window_inconsistent`。

事实层面，突破前已有5%路径涨幅确实普遍（96.46% / 82.06%）；但早窗51.23%事件成交后仍有5%空间，且18.62%属于先SL、后来仍达目标，近窗成交后仍有5%空间仅26.48%。因此近窗有入场偏晚迹象，早窗还混有路径/止损顺序问题。此诊断不授权将20改成10/5，且事后区间低点不是可执行信号。报告：[突破入场时机诊断](reports/2026-10-13/breakout_lateness_diagnostic_v1/report.md)。生产配置不变。

## 2026-10-13 同短出口入场比较

用户指定的新方向首轮诊断已完成：在共同数据/流动性/regime、next-open和成本下，比较reference原评分/回踩reclaim入场与20根4h新突破，实际成交价+5%/-3%、满48h全平。两窗全事件C净期望均负且低于B，近窗区间支持C自身为负；早窗精度不足。结论`retest / 不升级冻结候选`，负结果封存，不继续参数搜索。

此结果只属于同一研究平台下的两个入场模块，不是原生产策略绩效。两窗current-survivor数据均已反复使用，不能作为独立样本外；账户近似模型也尚未重建历史最小订单/数量步长。生产配置、原paper与ATR参照定位均不因本实验改变。协议与最终报告：[短周期入场比较](reports/2026-10-13/short_horizon_entry_v1_cashfix/report.md)。

以下10-09及更早章节保留历史背景，旧“待修复/下一优先级”需结合TODO和最新执行契约理解。

## 当前解释边界（2026-10-09 总体复盘）

整体架构保留，当前主线为执行正确性、独立 shadow 生命周期与连续采集。完整复盘与两周计划见 [2026-10-09 项目复盘](reports/2026-10-09/project_retrospective_and_two_week_plan_2026-10-09_v1.md)。

10-09已修复replay stop成交与收盘EMA下一根生效，任务15获用户验收；regime `UNKNOWN / allows_alt_buy=False` 放行BUY问题仍待修复。新增confirmation_close研究诊断模式并完成8分支固定历史复核：两个窗口中ATR0.35的净收益优势均随成交时序改变而反转，近窗回撤扩大，结论retest。该模式为理想零延迟收盘成交，不代表实际可成交；默认仍为legacy_same_bar。下一优先级是可执行的信号/成交/止损契约与连续采集，生产策略参数冻结。完整依据见 `reports/2026-10-09/atr_fixed_history/report.md`。

paper 目前是定时 ticker 计划观察，未实现与 backtest 相同的现金/容量/费用组合约束；candidate counterfactual 未传 EMA trailing，并非完整同口径对照。共享 `trade_state.py` 只统一了部分状态转换。三线记录也不代表三个独立组合：原 paper 入场后 plan-level 观察会停止，而 incumbent 与 ATR shadow 当前定义相同。

ATR 0.35 自 7 月末冻结为 `provisional_research_incumbent`，不是部署或已获证实的优势。最新审计273配对时点，原规则12次实际入场均被同时点拒绝，但另一线后续独立路径未被等价记录；本批合格配对终态为0。数据分级修复keep、ATR收益证据不足、执行修复优先三项结论分别成立。

## 1. 系统当前在解决什么问题

CryptoTradingSystem 当前不是自动实盘机器人，而是一个本地加密货币交易研究与模拟盘验证系统。它要解决的核心问题是：

> 在不使用未来数据、不自动实盘下单的前提下，每天从 Binance USDT 现货市场中筛出可复核的候选交易计划，并通过回测、A/B、模拟盘和审计流程判断这些规则是否有稳定、可解释的交易优势。

当前策略的主要假设是：

> 某些流动性足够、数据质量可交叉验证、且处在较好市场环境中的加密货币，在趋势恢复、重新站上关键入场区间或趋势支撑后，未来继续上涨的概率和盈亏比可能足以覆盖止损、手续费、滑点和资金占用成本。

这仍然是候选策略假设，不是已经证明的长期优势。

## 2. 策略靠什么可能赚钱

策略不是靠单一指标赚钱，而是靠多个防线叠加后试图提高“买入计划质量”：

| 组件 | 可能提供的优势 | 当前证据等级 |
|---|---|---|
| Universe / 选币 | 过滤低流动性、稳定币、杠杆币和历史不足的币，优先让策略面对更可交易的标的 | 事实：代码已实现；观察：`liquidity_50m` 多次改善但仍是 `retest` |
| Market Regime | BTC/ETH 弱势时降低或暂停新开仓，减少弱市共振亏损 | 观察：`risk_off_no_core_entry_reclaim_ema_stop` 曾进入 `candidate_keep_review`；默认配置已采用更严格 regime 阈值 |
| Entry / 入场 | 不在第一次触碰入场区间时立刻成交，而等待 4h 收盘重新站回 `entry_high` | 决策：`entry_reclaim_close_enabled=true` 已在默认配置中启用 |
| Stop / 止损 | 用近期低点和 ATR 设定认错价，限制单笔亏损 | 事实：状态机和回测均使用 stop；风险：止损率仍偏高 |
| TP1 / 趋势确认 | TP1 不是立即平仓收益，而是确认趋势推进到第一目标 | 事实：当前回测中 TP1 touched 只作为状态推进 |
| EMA trailing / 移动止损 | TP1 后用 EMA20 抬高止损，减少盈利后完全回吐 | 决策：`tp1_ema_trailing_stop_enabled=true` 已在默认配置中启用 |
| Max holding / 最大持仓时间 | 处理入场后长期未触发 TP1 的停滞交易，降低资金占用和拖延亏损 | 候选：42 根 4h 固定退出表现较平衡，但尚未写入默认配置 |
| Position sizing | 按账户资金和单笔风险控制仓位 | 回测：单笔风险1%、组合上限5%；paper仅逐计划sizing，不能声称已实施同一组合上限 |

当前最重要的风险是：策略由多层过滤和退出规则组成，部分规则已有候选证据，但还没有形成一份足够稳定的“优势来源归因”。因此后续研究应优先解释优势来自哪里，而不是继续叠加规则。

## 3. 模块职责地图

| 模块 | 要解决的问题 | 输入 | 输出 | 当前依据 |
|---|---|---|---|---|
| `market_data.py` | 获取 Binance 公开行情 | exchange info、24h ticker、1h/4h/1d K 线 | 原始行情数据 | Binance 公开现货 API |
| `data_quality.py` | 初筛可交易标的 | exchange info、ticker、配置过滤条件 | 可扫描交易对 | 排除稳定币、杠杆币、低成交额、低交易数 |
| `scanner.py` | 生成候选交易计划 | 行情、EMA、RSI、MACD、ATR、成交量、regime、数据质量 | `TradeCandidate`、`BUY_CANDIDATE` / `WAIT_PULLBACK` / `WATCH_ONLY` / `REJECT` | 趋势、支撑距离、动量、波动、数据质量打分 |
| `market_regime.py` | 判断是否适合开仓 | BTC/ETH 日线 EMA、7d 涨跌 | `RISK_ON` / `NEUTRAL` / `RISK_OFF` | 弱市中山寨币风险更高 |
| `data_validation.py` | 验证行情一致性 | Binance候选、CoinGecko、CoinMarketCap | legacy DATA状态 + `CLEAN / DEGRADED / BLOCKED`结构化issues | paper允许非致命DEGRADED，阻断BLOCKED；身份未确认仍显式保留 |
| `trade_state.py` | 统一部分交易状态推进 | 计划、K线或点价、入场/止损/TP配置 | 生命周期事件 | 历史 replay 包装层已隔离收盘 EMA 的下一根生效；paper/forward 仍为点价采样语义 |
| `paper_trader.py` | 模拟盘跟踪 | 扫描计划、当前行情、账户配置 | paper plans、events、snapshots、报告 | 验证真实运行链路和信号频率 |
| `backtest/replay.py` | 历史回放 | 历史 K 线、扫描规则、状态机 | 回测交易明细 | 10-09 修复 stop 触发/成交与费用现金一致性；本根收盘 EMA 下一根生效；reclaim 同根入场假设仍待处理，旧收益须重算 |
| `backtest/runner.py` | 回测运行与报告 | 回测结果、指标、benchmark | Markdown 报告、SQLite 记录 | 固化假设、成本、指标和配置快照 |
| `abtest.py` | 单变量 A/B | 默认配置、实验 override、同一 universe/区间 | baseline vs variant 报告 | 限制 override 白名单，降低不可归因修改 |
| `abtest_summary.py` | 多窗口汇总 | 已生成 A/B 报告 | 跨窗口结论 | 检查样本不足、窗口重叠、universe 偏差 |
| `research_tools.py` | 实验索引和观察 dashboard | reports、SQLite paper 数据 | experiment index、observation dashboard | 让结论可追踪 |
| `paper_audit.py` / `paper_shadow_*` | 模拟盘离线归因 | paper opportunities、成熟样本、固定 opportunity set | shadow replay / shadow experiment 报告 | 在不改 live/paper 配置下评估候选规则 |
| `storage.py` / `paper_db.py` / `database.py` | 本地持久化和健康检查 | scans、paper、backtest、runs | SQLite 表、健康状态 | 支持审计、复盘、稳定性门槛 |

## 4. 当前默认配置快照

来源：`config/settings.toml`

| 领域 | 当前默认 |
|---|---|
| 交易市场 | Binance USDT 现货 |
| 最低 24h 成交额 | `30,000,000` USDT |
| 最低 24h 交易数 | `30,000` |
| 每次输出候选 | `top_n=5` |
| 最小历史长度 | `min_history_days=180` 日线 |
| 市场环境过滤 | `market_regime_filter_enabled=true` |
| 数据质量过滤 | `strict_data_quality_for_buy=true` |
| RISK_OFF 核心币开仓 | `risk_off_core_buy_enabled=false` |
| 入场确认 | `entry_reclaim_close_enabled=true` |
| TP1 后保本止损 | `tp1_move_stop_to_breakeven_enabled=false` |
| TP1 后 EMA20 trailing | `tp1_ema_trailing_stop_enabled=true` |
| Regime 阈值 | BTC 7d <= `-3%`、ETH 7d <= `-5%`，且要求两者趋势 |
| 相对强度门槛 | 默认关闭：`relative_strength_soft_gate_enabled=false` |
| ATR reclaim 门槛 | 默认关闭；0.35冻结为 `provisional_research_incumbent`，当前 `insufficient_paired_forward_evidence`，未部署 |
| 最大持仓时间 | 默认未启用：`max_holding_bars_without_tp1=0` |
| 回测成本 | maker 4 bps、taker 10 bps、entry slippage 5 bps、stop slippage 10 bps |
| Intrabar 假设 | `stop_first` |
| 单笔风险 | 配置为 `1%`；paper以固定账户权益逐计划计算 |
| 最大活跃仓位 | backtest执行 `5`；paper/shadow当前不能视为等价组合 |
| 组合活跃风险上限 | backtest执行 `5%`；不是paper账户层已验收能力 |

## 5. 数据流

```mermaid
flowchart TD
    A["Binance exchangeInfo / ticker / K lines"] --> B["data_quality tradable symbol filter"]
    B --> C["scanner indicator scoring"]
    C --> D["market_regime BTC/ETH filter"]
    C --> E["data_validation cross-check"]
    D --> F["TradeCandidate ranked list"]
    E --> F
    F --> G["Markdown scan report"]
    F --> H["SQLite scan tables"]
    F --> I["paper add-from-scan BUY_CANDIDATE only"]
    I --> J["paper_trader / trade_state"]
    J --> K["paper events, snapshots, reports, dashboard"]
    F --> L["backtest dynamic universe replay"]
    L --> M["metrics and backtest reports"]
    M --> N["abtest / summary / experiment index"]
    K --> O["paper audit / shadow replay / shadow experiment"]
```

## 6. 关键约束和已知风险

| 风险 | 当前处理 | 仍未解决 |
|---|---|---|
| 未来数据泄漏 | 回测使用已收盘 K 线，动态 universe 每日重建；测试覆盖部分无未来读取场景 | 历史退市币 master 仍不完整，存在幸存者偏差 |
| intrabar 路径不确定 | 默认 `stop_first`，偏保守 | 未用 5m/15m 还原真实路径 |
| 样本不足 | `closed_trades < 20` 自动标记 `sample_sufficient=false` | 多数早期窗口仍容易样本不足 |
| 过拟合 | A/B 限制单变量、跨窗口 summary、窗口重叠检查 | 候选规则越来越多，需要实验卡片和账本约束 |
| 模拟盘与回测不一致 | `trade_state.py` 共享状态机，paper 已补齐 reclaim 与 EMA trailing | 仍需持续检查 4h 实际运行、漏信号、数据延迟 |
| 成本假设偏差 | 已建手续费和滑点模型 | 未覆盖历史费率变化、盘口冲击、资金费率、实盘部分成交 |

## 7. 当前策略说明

用非技术语言说，当前系统在做的是：

> 先找市场里流动性和数据质量合格、近期表现不差、趋势形态还可以的币。只有当大盘环境允许、并且价格在回调后重新站回入场区间时，才把它当作模拟买入。买入后如果跌破预设止损就认错；如果先到 TP1，说明趋势有一定延续，再用 EMA20 逐步抬高止损保护利润；如果到 TP2 则平仓。所有规则必须先在回测和模拟盘里留下证据，不能只因为某次收益变好就改默认配置。

系统目前最强但仍需继续验证的主线是：

1. 用 `risk_off_core_buy_enabled=false` 限制弱市开仓。
2. 用 `entry_reclaim_close_enabled=true` 避免首次触碰入场区间就接入。
3. 用 `tp1_ema_trailing_stop_enabled=true` 替代简单 TP1 后保本。
4. 暂缓新研究/部署：固定42、relative strength、TP1 50%、ranking/replacement。0.35保留为冻结研究参照；先完成执行与独立对照验收，再解释优势。容量replacement已收口：R42 mean `0.309`、median `-0.223`、positive ratio `42.9%`、trimmed mean约0，且事件集中在少数旧仓簇；不提高 `max_active_positions`。


## 2026-12-03 23:33 +08:00 - 封存状态

旧研究历史封存，尚无经新数据证明的稳定净优势；不升级任何候选。独立研究分支不并入生产。11月25日固定48H突破的既有回测为 `REJECT_FIXED_EVENT_SPEC`，账户层未评估。新方向尚未定义；入口 `reports/2026-12-03/RESEARCH_ARCHIVE.md`。


## 2026-12-04 00:14 +08:00 - V2第一阶段M1–M4完成，停止等待审阅

正式主线为用户V2及十项实施要求，覆盖旧50币/信号/排名计划。四币90天1m数据、DC基础事件、R01/R02/R03/R05/R06、敏感性与综合报告已完成。R04及R07–R10没有开展；没有交易信号、止盈止损、收益回测、评分、组合或生产变更。

结论：H1为本定义/样本内支持；H2实际确认后净利润因果解释未测；H3仅支持具体频率/速度差异，不证明交易优势。当前唯一下一步为用户审阅，不自动续研。入口：reports/2026-12-04/market_motion_v2/REPORT.md。
