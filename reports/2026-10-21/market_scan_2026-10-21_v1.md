---
created: 2026-10-21 20:06:23 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: db162d839237
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-10-21 20:06:23 CST
- Run ID：`20261021_120502_0ef85c34`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：db162d839237
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-10-21T12:05:11.253000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：NEUTRAL; BTC/ETH 大盘未完全确认强势，山寨币买入候选降级为观察。 BTC 7d=-0.16935396602100194; ETH 7d=-1.9516003122560521.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- PEPEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 4 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- WLDUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ENAUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- UNIUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=uniswap&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- IOSTUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=iostoken&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=solana&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SUIUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=sui&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `NEAR` | `BUY_CANDIDATE` | 回踩支撑/4h EMA 附近 | 5.0122 - 5.1290 | 4.5517 | 6.1084 | 6.6274 或跌破 4h 关键支撑 | 2.00-3.00 | 可考虑 |
| 2 | `ENA` | `BUY_CANDIDATE` | 回踩支撑/4h EMA 附近 | 0.20843 - 0.21023 | 0.17178 | 0.28442 | 0.32197 或跌破 4h 关键支撑 | 2.00-3.00 | 可考虑 |
| 3 | `BTC` | `BUY_CANDIDATE` | 回踩支撑/4h EMA 附近 | 82,779.73 - 83,146.93 | 79,474.09 | 89,941.81 | 93,539.48 或跌破 4h 关键支撑 | 2.00-3.03 | 可考虑 |
| 4 | `ZEC` | `WAIT_PULLBACK` | 趋势中，等回调入场 | 1,240.22 - 1,275.34 | 1,033.27 | 1,706.80 | 1,931.30 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 5 | `PEPE` | `WATCH_ONLY` | 趋势中，等回调入场 | 4.45275e-06 - 4.5573214e-06 | 3.71345e-06 | 6.0882071e-06 | 6.8797929e-06 或跌破 4h 关键支撑 | 2.00-3.00 | 只等回调 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `NEAR` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.04% | 0.06 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `ENA` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.13% | 0.23 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `BTC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | n/a | n/a | EXTERNAL_PROVIDER_RATE_LIMITED, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `ZEC` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 0.03% | 0.09 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `PEPE` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.65% | 0.03 pts | EXTERNAL_IDENTITY_AMBIGUOUS, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 4 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. NEAR `NEARUSDT`

![NEARUSDT evidence chart](charts/db162d839237_NEARUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +10.31%，7d +3.96%，4h RSI 57.00，24h 成交额 $193.7M。
- 交易失效条件：跌破 4.551685 或 4h 收盘重新失守关键支撑。
- 主要风险：主要风险是大盘同步回撤；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/NEAR_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ANEARUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=NEAR)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=NEAR)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | NEARUSDT | 5.1720 | +10.31% | $193.7M | 0.00% | 0.00 pts | 2026-10-21T12:05:47+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | near | 5.1700 | +10.37% | $1.42B | 0.04% | 0.06 pts | 2026-10-21T12:04:54.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-21T12:05:47+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 5.1720 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +10.31% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +3.96% | 判断短线趋势是否延续 |
| 4h EMA20 | 4.9674 | 判断短期趋势支撑 |
| 4h EMA50 | 5.0022 | 判断中期趋势支撑 |
| 1d EMA20 | 4.9043 | 判断日线趋势 |
| 1d EMA50 | 4.1776 | 判断日线趋势 |
| 4h RSI14 | 57.00 | 判断是否过热/过弱 |
| 4h ATR14 | 0.18121 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 4.6210 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 5.4400 | TP/压力参考 |
| 支撑位 | 5.0022 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `5.0022`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `5.0122 - 5.1290`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `4.5517`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `6.1084`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `6.6274`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-19T20:00+00:00 | 4.9210 | 4.9880 | 4.8780 | 4.9040 | $15.3M | 59057 |
| 2026-10-20T00:00+00:00 | 4.9030 | 4.9170 | 4.7860 | 4.8660 | $17.5M | 75587 |
| 2026-10-20T04:00+00:00 | 4.8660 | 4.8770 | 4.7510 | 4.7810 | $16.5M | 53069 |
| 2026-10-20T08:00+00:00 | 4.7810 | 4.7860 | 4.6340 | 4.6730 | $22.1M | 61432 |
| 2026-10-20T12:00+00:00 | 4.6730 | 5.0970 | 4.6560 | 4.8510 | $71.1M | 247787 |
| 2026-10-20T16:00+00:00 | 4.8500 | 4.9810 | 4.8070 | 4.8640 | $26.9M | 105662 |
| 2026-10-20T20:00+00:00 | 4.8650 | 4.9990 | 4.8370 | 4.9330 | $19.2M | 100089 |
| 2026-10-21T00:00+00:00 | 4.9320 | 5.0980 | 4.9080 | 5.0330 | $25.9M | 100850 |
| 2026-10-21T04:00+00:00 | 5.0330 | 5.2540 | 4.9630 | 5.2060 | $27.1M | 125712 |
| 2026-10-21T08:00+00:00 | 5.2060 | 5.2800 | 5.1170 | 5.1720 | $23.5M | 99926 |

### 2. ENA `ENAUSDT`

![ENAUSDT evidence chart](charts/db162d839237_ENAUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +12.27%，7d +4.49%，4h RSI 74.58，24h 成交额 $44.7M。
- 交易失效条件：跌破 0.171784 或 4h 收盘重新失守关键支撑。
- 主要风险：主要风险是大盘同步回撤；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/ENA_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AENAUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=ENA)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=ENA)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | ENAUSDT | 0.20960 | +12.27% | $44.7M | 0.00% | 0.00 pts | 2026-10-21T12:05:47+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ethena | 0.20988 | +12.50% | $485.9M | 0.13% | 0.23 pts | 2026-10-21T12:04:54.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-21T12:05:47+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.20960 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +12.27% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +4.49% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.19436 | 判断短期趋势支撑 |
| 4h EMA50 | 0.19891 | 判断中期趋势支撑 |
| 1d EMA20 | 0.20801 | 判断日线趋势 |
| 1d EMA50 | 0.19523 | 判断日线趋势 |
| 4h RSI14 | 74.58 | 判断是否过热/过弱 |
| 4h ATR14 | 0.0072142857 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.17440 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 0.21060 | TP/压力参考 |
| 支撑位 | 0.20801 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.20801`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.20843 - 0.21023`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.17178`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `0.28442`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `0.32197`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-19T20:00+00:00 | 0.18580 | 0.19360 | 0.18510 | 0.18930 | $4.1M | 17631 |
| 2026-10-20T00:00+00:00 | 0.18940 | 0.19210 | 0.18480 | 0.19100 | $2.7M | 20184 |
| 2026-10-20T04:00+00:00 | 0.19110 | 0.19150 | 0.18580 | 0.18710 | $2.0M | 14556 |
| 2026-10-20T08:00+00:00 | 0.18700 | 0.18730 | 0.18460 | 0.18650 | $2.9M | 17134 |
| 2026-10-20T12:00+00:00 | 0.18640 | 0.20300 | 0.18520 | 0.19000 | $18.2M | 85395 |
| 2026-10-20T16:00+00:00 | 0.19000 | 0.19640 | 0.18930 | 0.19260 | $5.2M | 32058 |
| 2026-10-20T20:00+00:00 | 0.19270 | 0.19880 | 0.19160 | 0.19610 | $3.3M | 19611 |
| 2026-10-21T00:00+00:00 | 0.19600 | 0.20140 | 0.19520 | 0.19870 | $2.0M | 18440 |
| 2026-10-21T04:00+00:00 | 0.19880 | 0.20640 | 0.19850 | 0.20430 | $6.8M | 26814 |
| 2026-10-21T08:00+00:00 | 0.20430 | 0.21060 | 0.20170 | 0.20960 | $9.0M | 37275 |

### 3. BTC `BTCUSDT`

![BTCUSDT evidence chart](charts/db162d839237_BTCUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +2.47%，7d +0.91%，4h RSI 60.72，24h 成交额 $1.11B。
- 交易失效条件：跌破 79474.095 或 4h 收盘重新失守关键支撑。
- 主要风险：主要风险是大盘同步回撤；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/BTC_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=BTC)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=BTC)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | BTCUSDT | 83,500.01 | +2.47% | $1.11B | 0.00% | 0.00 pts | 2026-10-21T12:05:47+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-21T12:05:47+00:00 | EXTERNAL_PROVIDER_RATE_LIMITED | Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429 |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-21T12:05:47+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 83,500.01 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +2.47% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +0.91% | 判断短线趋势是否延续 |
| 4h EMA20 | 82,388.71 | 判断短期趋势支撑 |
| 4h EMA50 | 82,414.47 | 判断中期趋势支撑 |
| 1d EMA20 | 82,614.50 | 判断日线趋势 |
| 1d EMA50 | 80,698.61 | 判断日线趋势 |
| 4h RSI14 | 60.72 | 判断是否过热/过弱 |
| 4h ATR14 | 760.61 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 80,684.36 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 83,713.91 | TP/压力参考 |
| 支撑位 | 82,614.50 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `82,614.50`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `82,779.73 - 83,146.93`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `79,474.09`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `89,941.81`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `93,539.48`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-19T20:00+00:00 | 81,879.50 | 82,270.43 | 81,850.00 | 81,938.40 | $86.1M | 207593 |
| 2026-10-20T00:00+00:00 | 81,938.39 | 82,138.43 | 81,200.00 | 82,138.42 | $171.7M | 570095 |
| 2026-10-20T04:00+00:00 | 82,138.43 | 82,272.06 | 81,468.49 | 81,567.39 | $176.6M | 414241 |
| 2026-10-20T08:00+00:00 | 81,567.38 | 81,664.01 | 81,331.97 | 81,504.32 | $159.8M | 366995 |
| 2026-10-20T12:00+00:00 | 81,504.32 | 83,439.00 | 81,322.22 | 82,617.68 | $392.4M | 1100026 |
| 2026-10-20T16:00+00:00 | 82,617.68 | 82,929.00 | 82,337.54 | 82,606.01 | $109.8M | 384547 |
| 2026-10-20T20:00+00:00 | 82,606.01 | 83,189.45 | 82,526.00 | 83,028.15 | $137.0M | 281919 |
| 2026-10-21T00:00+00:00 | 83,028.14 | 83,225.00 | 82,728.80 | 82,733.82 | $125.4M | 374877 |
| 2026-10-21T04:00+00:00 | 82,733.82 | 83,255.37 | 82,635.32 | 83,153.78 | $137.0M | 253565 |
| 2026-10-21T08:00+00:00 | 83,153.78 | 83,713.91 | 83,100.15 | 83,500.01 | $212.7M | 430192 |

### 4. ZEC `ZECUSDT`

![ZECUSDT evidence chart](charts/db162d839237_ZECUSDT.svg)

- 入选原因：趋势中，等回调入场；24h +12.71%，7d +5.58%，4h RSI 72.30，24h 成交额 $228.8M。
- 交易失效条件：跌破 1033.2749 或 4h 收盘重新失守关键支撑。
- 主要风险：主要风险是大盘同步回撤；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/ZEC_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=ZEC)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=ZEC)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | ZECUSDT | 1,286.32 | +12.71% | $228.8M | 0.00% | 0.00 pts | 2026-10-21T12:05:47+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_OK | CONFIRMED | no | zcash | 1,286.75 | +12.81% | $1.07B | 0.03% | 0.09 pts | 2026-10-21T12:04:54.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-21T12:05:47+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1,286.32 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +12.71% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +5.58% | 判断短线趋势是否延续 |
| 4h EMA20 | 1,192.14 | 判断短期趋势支撑 |
| 4h EMA50 | 1,189.10 | 判断中期趋势支撑 |
| 1d EMA20 | 1,234.60 | 判断日线趋势 |
| 1d EMA50 | 1,185.19 | 判断日线趋势 |
| 4h RSI14 | 72.30 | 判断是否过热/过弱 |
| 4h ATR14 | 43.9043 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 1,049.01 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1,296.45 | TP/压力参考 |
| 支撑位 | 1,234.60 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `1,234.60`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `1,240.22 - 1,275.34`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1,033.27`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1,706.80`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1,931.30`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-19T20:00+00:00 | 1,123.61 | 1,171.81 | 1,116.13 | 1,152.25 | $16.1M | 65022 |
| 2026-10-20T00:00+00:00 | 1,152.25 | 1,155.20 | 1,118.76 | 1,149.10 | $17.9M | 89403 |
| 2026-10-20T04:00+00:00 | 1,148.98 | 1,157.24 | 1,129.19 | 1,133.86 | $16.6M | 61651 |
| 2026-10-20T08:00+00:00 | 1,133.77 | 1,151.92 | 1,123.00 | 1,137.87 | $17.8M | 60878 |
| 2026-10-20T12:00+00:00 | 1,137.99 | 1,234.52 | 1,137.08 | 1,191.73 | $74.4M | 204356 |
| 2026-10-20T16:00+00:00 | 1,191.61 | 1,223.69 | 1,184.41 | 1,209.51 | $30.6M | 88735 |
| 2026-10-20T20:00+00:00 | 1,209.60 | 1,280.00 | 1,203.76 | 1,257.18 | $38.9M | 103318 |
| 2026-10-21T00:00+00:00 | 1,257.17 | 1,296.45 | 1,251.18 | 1,260.60 | $38.1M | 115657 |
| 2026-10-21T04:00+00:00 | 1,260.61 | 1,277.49 | 1,250.66 | 1,271.10 | $22.6M | 83146 |
| 2026-10-21T08:00+00:00 | 1,271.15 | 1,294.79 | 1,255.42 | 1,286.32 | $24.0M | 72319 |

### 5. PEPE `PEPEUSDT`

![PEPEUSDT evidence chart](charts/db162d839237_PEPEUSDT.svg)

- 入选原因：趋势中，等回调入场；24h +8.53%，7d +12.22%，4h RSI 77.89，24h 成交额 $60.2M。
- 交易失效条件：跌破 3.71345e-06 或 4h 收盘重新失守关键支撑。
- 主要风险：4h RSI 偏热；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 4 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/PEPE_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=PEPE)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=PEPE)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | PEPEUSDT | 4.59e-06 | +8.53% | $60.2M | 0.00% | 0.00 pts | 2026-10-21T12:05:47+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | pepe | 4.56e-06 | +8.50% | $501.5M | 0.65% | 0.03 pts | 2026-10-21T12:04:54.000Z | EXTERNAL_IDENTITY_AMBIGUOUS | [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 4 exact matches; selected highest market-cap rank |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-21T12:05:47+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 4.59e-06 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +8.53% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +12.22% | 判断短线趋势是否延续 |
| 4h EMA20 | 4.2928842e-06 | 判断短期趋势支撑 |
| 4h EMA50 | 4.1729757e-06 | 判断中期趋势支撑 |
| 1d EMA20 | 4.1356466e-06 | 判断日线趋势 |
| 1d EMA50 | 3.9633952e-06 | 判断日线趋势 |
| 4h RSI14 | 77.89 | 判断是否过热/过弱 |
| 4h ATR14 | 1.3071429e-07 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 3.77e-06 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 4.67e-06 | TP/压力参考 |
| 支撑位 | 4.2928842e-06 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `4.2928842e-06`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `4.45275e-06 - 4.5573214e-06`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `3.71345e-06`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `6.0882071e-06`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `6.8797929e-06`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-19T20:00+00:00 | 4.1e-06 | 4.18e-06 | 4.09e-06 | 4.16e-06 | $2.2M | 8938 |
| 2026-10-20T00:00+00:00 | 4.16e-06 | 4.22e-06 | 4.1e-06 | 4.22e-06 | $4.4M | 17277 |
| 2026-10-20T04:00+00:00 | 4.21e-06 | 4.23e-06 | 4.15e-06 | 4.17e-06 | $4.5M | 14449 |
| 2026-10-20T08:00+00:00 | 4.18e-06 | 4.23e-06 | 4.15e-06 | 4.2e-06 | $4.6M | 14681 |
| 2026-10-20T12:00+00:00 | 4.2e-06 | 4.59e-06 | 4.18e-06 | 4.53e-06 | $26.9M | 80063 |
| 2026-10-20T16:00+00:00 | 4.53e-06 | 4.67e-06 | 4.48e-06 | 4.62e-06 | $15.5M | 43953 |
| 2026-10-20T20:00+00:00 | 4.62e-06 | 4.63e-06 | 4.49e-06 | 4.56e-06 | $5.8M | 16311 |
| 2026-10-21T00:00+00:00 | 4.56e-06 | 4.59e-06 | 4.46e-06 | 4.5e-06 | $3.1M | 11827 |
| 2026-10-21T04:00+00:00 | 4.51e-06 | 4.57e-06 | 4.46e-06 | 4.57e-06 | $4.7M | 12387 |
| 2026-10-21T08:00+00:00 | 4.57e-06 | 4.6e-06 | 4.52e-06 | 4.59e-06 | $4.3M | 10979 |

## 组合风控

- 不要 5 个候选全部满仓买入。
- 同时持仓总风险建议控制在账户权益的 3% - 5% 以内。
- 如果 BTC/ETH 同时破位，暂停山寨币多头计划或降低仓位。
- 第一版报告用于模拟盘和人工复核，不自动下单。

## 原始数据

```json
[
  {
    "rank": 1,
    "symbol": "NEARUSDT",
    "base_asset": "NEAR",
    "price": 5.172,
    "score": 59.77885518321792,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "可考虑",
    "entry_low": 5.0121789937386145,
    "entry_high": 5.129024644449715,
    "stop_loss": 4.551685,
    "take_profit_1": 6.108435457282495,
    "take_profit_2": 6.6273522763766595,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 10.307,
    "pct_3d": 4.930006086427263,
    "pct_7d": 3.9597989949748724,
    "quote_volume_24h": 193653508.7383,
    "trades_24h": 779871,
    "high_low_range_24h": 13.402061855670123,
    "rsi_1h": 67.95096322241682,
    "rsi_4h": 57.00389105058366,
    "ema20_4h": 4.967368815905474,
    "ema50_4h": 5.002174644449715,
    "ema20_1d": 4.904318277371704,
    "ema50_1d": 4.177565455858982,
    "atr_4h": 0.18121428571428563,
    "macd_hist_4h": 0.041778681511188534,
    "volume_ratio_24h": 1.3524252422530811,
    "support_level": 5.002174644449715,
    "recent_low_4h_18": 4.621,
    "recent_high_4h_36": 5.44,
    "distance_to_support_pct": 3.3950305141528414,
    "binance_trade_url": "https://www.binance.com/en/trade/NEAR_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ANEARUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=NEAR",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=NEAR",
    "invalidation": "跌破 4.551685 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-15T12:00+00:00",
        "open": 4.593,
        "high": 5.125,
        "low": 4.527,
        "close": 5.117,
        "quote_volume": 61749088.5091,
        "trades": 242425
      },
      {
        "open_time_utc": "2026-10-15T16:00+00:00",
        "open": 5.117,
        "high": 5.44,
        "low": 5.083,
        "close": 5.413,
        "quote_volume": 48779321.5228,
        "trades": 182184
      },
      {
        "open_time_utc": "2026-10-15T20:00+00:00",
        "open": 5.414,
        "high": 5.418,
        "low": 5.231,
        "close": 5.263,
        "quote_volume": 30403134.1207,
        "trades": 109284
      },
      {
        "open_time_utc": "2026-10-16T00:00+00:00",
        "open": 5.263,
        "high": 5.394,
        "low": 5.12,
        "close": 5.228,
        "quote_volume": 28971981.9528,
        "trades": 101136
      },
      {
        "open_time_utc": "2026-10-16T04:00+00:00",
        "open": 5.229,
        "high": 5.278,
        "low": 5.169,
        "close": 5.207,
        "quote_volume": 19038991.8156,
        "trades": 77186
      },
      {
        "open_time_utc": "2026-10-16T08:00+00:00",
        "open": 5.208,
        "high": 5.361,
        "low": 5.202,
        "close": 5.316,
        "quote_volume": 28553852.853,
        "trades": 85338
      },
      {
        "open_time_utc": "2026-10-16T12:00+00:00",
        "open": 5.315,
        "high": 5.323,
        "low": 5.045,
        "close": 5.049,
        "quote_volume": 35817791.4781,
        "trades": 144993
      },
      {
        "open_time_utc": "2026-10-16T16:00+00:00",
        "open": 5.049,
        "high": 5.151,
        "low": 4.921,
        "close": 5.031,
        "quote_volume": 40387620.0774,
        "trades": 162901
      },
      {
        "open_time_utc": "2026-10-16T20:00+00:00",
        "open": 5.031,
        "high": 5.131,
        "low": 4.952,
        "close": 5.068,
        "quote_volume": 16553834.0291,
        "trades": 62590
      },
      {
        "open_time_utc": "2026-10-17T00:00+00:00",
        "open": 5.069,
        "high": 5.145,
        "low": 4.995,
        "close": 5.075,
        "quote_volume": 10762184.591,
        "trades": 50957
      },
      {
        "open_time_utc": "2026-10-17T04:00+00:00",
        "open": 5.074,
        "high": 5.126,
        "low": 5.039,
        "close": 5.107,
        "quote_volume": 9438649.5013,
        "trades": 39991
      },
      {
        "open_time_utc": "2026-10-17T08:00+00:00",
        "open": 5.107,
        "high": 5.198,
        "low": 5.086,
        "close": 5.12,
        "quote_volume": 12028680.6454,
        "trades": 46944
      },
      {
        "open_time_utc": "2026-10-17T12:00+00:00",
        "open": 5.12,
        "high": 5.122,
        "low": 4.878,
        "close": 4.891,
        "quote_volume": 19713299.1761,
        "trades": 75190
      },
      {
        "open_time_utc": "2026-10-17T16:00+00:00",
        "open": 4.891,
        "high": 5.001,
        "low": 4.829,
        "close": 4.981,
        "quote_volume": 14766188.1683,
        "trades": 58967
      },
      {
        "open_time_utc": "2026-10-17T20:00+00:00",
        "open": 4.982,
        "high": 5.014,
        "low": 4.764,
        "close": 4.863,
        "quote_volume": 18732404.7425,
        "trades": 84152
      },
      {
        "open_time_utc": "2026-10-18T00:00+00:00",
        "open": 4.863,
        "high": 5.063,
        "low": 4.826,
        "close": 5.042,
        "quote_volume": 19875334.5434,
        "trades": 75372
      },
      {
        "open_time_utc": "2026-10-18T04:00+00:00",
        "open": 5.043,
        "high": 5.054,
        "low": 4.919,
        "close": 4.966,
        "quote_volume": 8519975.8409,
        "trades": 41857
      },
      {
        "open_time_utc": "2026-10-18T08:00+00:00",
        "open": 4.965,
        "high": 5.023,
        "low": 4.896,
        "close": 4.929,
        "quote_volume": 9690293.9421,
        "trades": 52358
      },
      {
        "open_time_utc": "2026-10-18T12:00+00:00",
        "open": 4.93,
        "high": 4.948,
        "low": 4.678,
        "close": 4.739,
        "quote_volume": 25759493.4025,
        "trades": 91804
      },
      {
        "open_time_utc": "2026-10-18T16:00+00:00",
        "open": 4.739,
        "high": 4.834,
        "low": 4.633,
        "close": 4.647,
        "quote_volume": 18430531.0098,
        "trades": 71185
      },
      {
        "open_time_utc": "2026-10-18T20:00+00:00",
        "open": 4.647,
        "high": 5.032,
        "low": 4.621,
        "close": 5.016,
        "quote_volume": 22682694.6225,
        "trades": 88448
      },
      {
        "open_time_utc": "2026-10-19T00:00+00:00",
        "open": 5.017,
        "high": 5.095,
        "low": 4.974,
        "close": 5.028,
        "quote_volume": 20473008.2827,
        "trades": 81371
      },
      {
        "open_time_utc": "2026-10-19T04:00+00:00",
        "open": 5.029,
        "high": 5.141,
        "low": 5.013,
        "close": 5.069,
        "quote_volume": 15930897.875,
        "trades": 52680
      },
      {
        "open_time_utc": "2026-10-19T08:00+00:00",
        "open": 5.069,
        "high": 5.103,
        "low": 4.919,
        "close": 4.953,
        "quote_volume": 19734897.4277,
        "trades": 77268
      },
      {
        "open_time_utc": "2026-10-19T12:00+00:00",
        "open": 4.952,
        "high": 5.043,
        "low": 4.865,
        "close": 4.908,
        "quote_volume": 29206075.4269,
        "trades": 118928
      },
      {
        "open_time_utc": "2026-10-19T16:00+00:00",
        "open": 4.907,
        "high": 4.997,
        "low": 4.89,
        "close": 4.92,
        "quote_volume": 12527808.9577,
        "trades": 64348
      },
      {
        "open_time_utc": "2026-10-19T20:00+00:00",
        "open": 4.921,
        "high": 4.988,
        "low": 4.878,
        "close": 4.904,
        "quote_volume": 15280462.063,
        "trades": 59057
      },
      {
        "open_time_utc": "2026-10-20T00:00+00:00",
        "open": 4.903,
        "high": 4.917,
        "low": 4.786,
        "close": 4.866,
        "quote_volume": 17467228.7652,
        "trades": 75587
      },
      {
        "open_time_utc": "2026-10-20T04:00+00:00",
        "open": 4.866,
        "high": 4.877,
        "low": 4.751,
        "close": 4.781,
        "quote_volume": 16494483.4469,
        "trades": 53069
      },
      {
        "open_time_utc": "2026-10-20T08:00+00:00",
        "open": 4.781,
        "high": 4.786,
        "low": 4.634,
        "close": 4.673,
        "quote_volume": 22106587.1692,
        "trades": 61432
      },
      {
        "open_time_utc": "2026-10-20T12:00+00:00",
        "open": 4.673,
        "high": 5.097,
        "low": 4.656,
        "close": 4.851,
        "quote_volume": 71123729.7761,
        "trades": 247787
      },
      {
        "open_time_utc": "2026-10-20T16:00+00:00",
        "open": 4.85,
        "high": 4.981,
        "low": 4.807,
        "close": 4.864,
        "quote_volume": 26914771.8548,
        "trades": 105662
      },
      {
        "open_time_utc": "2026-10-20T20:00+00:00",
        "open": 4.865,
        "high": 4.999,
        "low": 4.837,
        "close": 4.933,
        "quote_volume": 19166582.0248,
        "trades": 100089
      },
      {
        "open_time_utc": "2026-10-21T00:00+00:00",
        "open": 4.932,
        "high": 5.098,
        "low": 4.908,
        "close": 5.033,
        "quote_volume": 25915958.3838,
        "trades": 100850
      },
      {
        "open_time_utc": "2026-10-21T04:00+00:00",
        "open": 5.033,
        "high": 5.254,
        "low": 4.963,
        "close": 5.206,
        "quote_volume": 27126430.8159,
        "trades": 125712
      },
      {
        "open_time_utc": "2026-10-21T08:00+00:00",
        "open": 5.206,
        "high": 5.28,
        "low": 5.117,
        "close": 5.172,
        "quote_volume": 23474141.9135,
        "trades": 99926
      }
    ],
    "risks": [
      "主要风险是大盘同步回撤",
      "External validation is degraded; this candidate is not a clean data sample.",
      "Paper mode allows degraded validation; candidate is excluded from clean-data samples."
    ],
    "data_quality_status": "DATA_WARNING",
    "data_quality_message": "DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_OK",
        "provider_asset_id": "NEARUSDT",
        "provider_symbol": "NEARUSDT",
        "price_usd": 5.172,
        "pct_24h": 10.307,
        "volume_24h": 193653508.7383,
        "last_updated": null,
        "fetched_at_utc": "2026-10-21T12:05:47+00:00",
        "price_diff_pct": 0.0,
        "pct_24h_diff": 0.0,
        "volume_note": "Binance USDT spot 24h quoteVolume.",
        "message": "Primary market data source passed health checks.",
        "blocking": false,
        "identity_status": "CONFIRMED",
        "issues": []
      },
      {
        "provider": "CoinGecko",
        "status": "DATA_OK",
        "provider_asset_id": "near",
        "provider_symbol": "NEAR",
        "price_usd": 5.17,
        "pct_24h": 10.36585,
        "volume_24h": 1418728643.0,
        "last_updated": "2026-10-21T12:04:54.000Z",
        "fetched_at_utc": "2026-10-21T12:05:47+00:00",
        "price_diff_pct": 0.038669760247482206,
        "pct_24h_diff": 0.058849999999999625,
        "volume_note": "CoinGecko total market volume; not the same venue scope as Binance quoteVolume.",
        "message": "External source agrees with Binance within thresholds.",
        "blocking": false,
        "identity_status": "CONFIRMED",
        "issues": []
      },
      {
        "provider": "CoinMarketCap",
        "status": "DATA_SKIPPED",
        "provider_asset_id": null,
        "provider_symbol": "NEAR",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-10-21T12:05:47+00:00",
        "price_diff_pct": null,
        "pct_24h_diff": null,
        "volume_note": "CoinMarketCap requires an API key.",
        "message": "Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
        "blocking": false,
        "identity_status": "NOT_CHECKED",
        "issues": [
          {
            "provider": "CoinMarketCap",
            "code": "EXTERNAL_PROVIDER_SKIPPED",
            "severity": "WARNING",
            "blocking": false,
            "message": "Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
            "context": {}
          }
        ]
      }
    ],
    "action": "BUY_CANDIDATE",
    "data_quality_state": "DEGRADED",
    "data_quality_issues": [
      {
        "provider": "CoinMarketCap",
        "code": "EXTERNAL_PROVIDER_SKIPPED",
        "severity": "WARNING",
        "blocking": false,
        "message": "Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
        "context": {}
      }
    ],
    "external_identity_status": "UNCONFIRMED"
  },
  {
    "rank": 2,
    "symbol": "ENAUSDT",
    "base_asset": "ENA",
    "price": 0.2096,
    "score": 56.49828940714307,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "可考虑",
    "entry_low": 0.20843017114965393,
    "entry_high": 0.2102288,
    "stop_loss": 0.171784,
    "take_profit_1": 0.28442045672448085,
    "take_profit_2": 0.3219659422993078,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 12.272,
    "pct_3d": 10.899470899470899,
    "pct_7d": 4.486540378863424,
    "quote_volume_24h": 44657139.885633,
    "trades_24h": 219835,
    "high_low_range_24h": 13.714902807775387,
    "rsi_1h": 81.09452736318401,
    "rsi_4h": 74.57627118644068,
    "ema20_4h": 0.19435685222620175,
    "ema50_4h": 0.19890947072624135,
    "ema20_1d": 0.20801414286392608,
    "ema50_1d": 0.19523483762446467,
    "atr_4h": 0.0072142857142857165,
    "macd_hist_4h": 0.0028999635898474124,
    "volume_ratio_24h": 1.32966183350005,
    "support_level": 0.20801414286392608,
    "recent_low_4h_18": 0.1744,
    "recent_high_4h_36": 0.2106,
    "distance_to_support_pct": 0.7623794777797066,
    "binance_trade_url": "https://www.binance.com/en/trade/ENA_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AENAUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ENA",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ENA",
    "invalidation": "跌破 0.171784 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-15T12:00+00:00",
        "open": 0.1868,
        "high": 0.2015,
        "low": 0.1846,
        "close": 0.2003,
        "quote_volume": 14306859.72642,
        "trades": 84335
      },
      {
        "open_time_utc": "2026-10-15T16:00+00:00",
        "open": 0.2003,
        "high": 0.2048,
        "low": 0.198,
        "close": 0.2044,
        "quote_volume": 9465699.565315,
        "trades": 55391
      },
      {
        "open_time_utc": "2026-10-15T20:00+00:00",
        "open": 0.2044,
        "high": 0.207,
        "low": 0.2023,
        "close": 0.205,
        "quote_volume": 4938877.998589,
        "trades": 32043
      },
      {
        "open_time_utc": "2026-10-16T00:00+00:00",
        "open": 0.205,
        "high": 0.208,
        "low": 0.1997,
        "close": 0.2035,
        "quote_volume": 4702424.621227,
        "trades": 31483
      },
      {
        "open_time_utc": "2026-10-16T04:00+00:00",
        "open": 0.2034,
        "high": 0.2075,
        "low": 0.2016,
        "close": 0.205,
        "quote_volume": 3099016.342902,
        "trades": 25992
      },
      {
        "open_time_utc": "2026-10-16T08:00+00:00",
        "open": 0.2051,
        "high": 0.2085,
        "low": 0.2026,
        "close": 0.2061,
        "quote_volume": 4505743.470324,
        "trades": 27045
      },
      {
        "open_time_utc": "2026-10-16T12:00+00:00",
        "open": 0.2062,
        "high": 0.2078,
        "low": 0.1991,
        "close": 0.2002,
        "quote_volume": 6558915.609919,
        "trades": 40353
      },
      {
        "open_time_utc": "2026-10-16T16:00+00:00",
        "open": 0.2002,
        "high": 0.2018,
        "low": 0.1947,
        "close": 0.1983,
        "quote_volume": 7949416.449937,
        "trades": 42794
      },
      {
        "open_time_utc": "2026-10-16T20:00+00:00",
        "open": 0.1983,
        "high": 0.1996,
        "low": 0.1968,
        "close": 0.1989,
        "quote_volume": 1347949.572995,
        "trades": 12004
      },
      {
        "open_time_utc": "2026-10-17T00:00+00:00",
        "open": 0.1989,
        "high": 0.2011,
        "low": 0.1965,
        "close": 0.1991,
        "quote_volume": 2207270.13109,
        "trades": 14085
      },
      {
        "open_time_utc": "2026-10-17T04:00+00:00",
        "open": 0.1992,
        "high": 0.2001,
        "low": 0.1975,
        "close": 0.1979,
        "quote_volume": 1621981.711746,
        "trades": 9649
      },
      {
        "open_time_utc": "2026-10-17T08:00+00:00",
        "open": 0.198,
        "high": 0.1981,
        "low": 0.1966,
        "close": 0.1966,
        "quote_volume": 1274668.016395,
        "trades": 8029
      },
      {
        "open_time_utc": "2026-10-17T12:00+00:00",
        "open": 0.1966,
        "high": 0.1967,
        "low": 0.1885,
        "close": 0.1893,
        "quote_volume": 4306568.060174,
        "trades": 23555
      },
      {
        "open_time_utc": "2026-10-17T16:00+00:00",
        "open": 0.1893,
        "high": 0.1923,
        "low": 0.186,
        "close": 0.1919,
        "quote_volume": 4188778.164126,
        "trades": 22048
      },
      {
        "open_time_utc": "2026-10-17T20:00+00:00",
        "open": 0.192,
        "high": 0.1934,
        "low": 0.1839,
        "close": 0.1883,
        "quote_volume": 3946093.134256,
        "trades": 22883
      },
      {
        "open_time_utc": "2026-10-18T00:00+00:00",
        "open": 0.1883,
        "high": 0.1926,
        "low": 0.1875,
        "close": 0.1916,
        "quote_volume": 3016118.371902,
        "trades": 17506
      },
      {
        "open_time_utc": "2026-10-18T04:00+00:00",
        "open": 0.1916,
        "high": 0.1917,
        "low": 0.1862,
        "close": 0.1875,
        "quote_volume": 2437520.699856,
        "trades": 14534
      },
      {
        "open_time_utc": "2026-10-18T08:00+00:00",
        "open": 0.1875,
        "high": 0.1916,
        "low": 0.1865,
        "close": 0.1894,
        "quote_volume": 2438397.386828,
        "trades": 16936
      },
      {
        "open_time_utc": "2026-10-18T12:00+00:00",
        "open": 0.1894,
        "high": 0.1904,
        "low": 0.18,
        "close": 0.182,
        "quote_volume": 6530922.086223,
        "trades": 37557
      },
      {
        "open_time_utc": "2026-10-18T16:00+00:00",
        "open": 0.1819,
        "high": 0.1837,
        "low": 0.1753,
        "close": 0.1759,
        "quote_volume": 6091845.580019,
        "trades": 36522
      },
      {
        "open_time_utc": "2026-10-18T20:00+00:00",
        "open": 0.176,
        "high": 0.1895,
        "low": 0.1744,
        "close": 0.1884,
        "quote_volume": 6737387.911928,
        "trades": 37998
      },
      {
        "open_time_utc": "2026-10-19T00:00+00:00",
        "open": 0.1884,
        "high": 0.1955,
        "low": 0.187,
        "close": 0.1893,
        "quote_volume": 7415041.309546,
        "trades": 27569
      },
      {
        "open_time_utc": "2026-10-19T04:00+00:00",
        "open": 0.1894,
        "high": 0.192,
        "low": 0.1887,
        "close": 0.1907,
        "quote_volume": 3653074.049234,
        "trades": 15578
      },
      {
        "open_time_utc": "2026-10-19T08:00+00:00",
        "open": 0.1907,
        "high": 0.192,
        "low": 0.1858,
        "close": 0.187,
        "quote_volume": 4798661.743448,
        "trades": 20436
      },
      {
        "open_time_utc": "2026-10-19T12:00+00:00",
        "open": 0.1869,
        "high": 0.1906,
        "low": 0.1839,
        "close": 0.188,
        "quote_volume": 7348606.74558,
        "trades": 33995
      },
      {
        "open_time_utc": "2026-10-19T16:00+00:00",
        "open": 0.188,
        "high": 0.1905,
        "low": 0.185,
        "close": 0.1857,
        "quote_volume": 2779034.26421,
        "trades": 17784
      },
      {
        "open_time_utc": "2026-10-19T20:00+00:00",
        "open": 0.1858,
        "high": 0.1936,
        "low": 0.1851,
        "close": 0.1893,
        "quote_volume": 4114416.423928,
        "trades": 17631
      },
      {
        "open_time_utc": "2026-10-20T00:00+00:00",
        "open": 0.1894,
        "high": 0.1921,
        "low": 0.1848,
        "close": 0.191,
        "quote_volume": 2692059.549525,
        "trades": 20184
      },
      {
        "open_time_utc": "2026-10-20T04:00+00:00",
        "open": 0.1911,
        "high": 0.1915,
        "low": 0.1858,
        "close": 0.1871,
        "quote_volume": 2026728.594913,
        "trades": 14556
      },
      {
        "open_time_utc": "2026-10-20T08:00+00:00",
        "open": 0.187,
        "high": 0.1873,
        "low": 0.1846,
        "close": 0.1865,
        "quote_volume": 2903720.523016,
        "trades": 17134
      },
      {
        "open_time_utc": "2026-10-20T12:00+00:00",
        "open": 0.1864,
        "high": 0.203,
        "low": 0.1852,
        "close": 0.19,
        "quote_volume": 18211676.947625,
        "trades": 85395
      },
      {
        "open_time_utc": "2026-10-20T16:00+00:00",
        "open": 0.19,
        "high": 0.1964,
        "low": 0.1893,
        "close": 0.1926,
        "quote_volume": 5201894.679957,
        "trades": 32058
      },
      {
        "open_time_utc": "2026-10-20T20:00+00:00",
        "open": 0.1927,
        "high": 0.1988,
        "low": 0.1916,
        "close": 0.1961,
        "quote_volume": 3327853.278097,
        "trades": 19611
      },
      {
        "open_time_utc": "2026-10-21T00:00+00:00",
        "open": 0.196,
        "high": 0.2014,
        "low": 0.1952,
        "close": 0.1987,
        "quote_volume": 1962244.220923,
        "trades": 18440
      },
      {
        "open_time_utc": "2026-10-21T04:00+00:00",
        "open": 0.1988,
        "high": 0.2064,
        "low": 0.1985,
        "close": 0.2043,
        "quote_volume": 6820957.206999,
        "trades": 26814
      },
      {
        "open_time_utc": "2026-10-21T08:00+00:00",
        "open": 0.2043,
        "high": 0.2106,
        "low": 0.2017,
        "close": 0.2096,
        "quote_volume": 8982521.208579,
        "trades": 37275
      }
    ],
    "risks": [
      "主要风险是大盘同步回撤",
      "External validation is degraded; this candidate is not a clean data sample.",
      "Paper mode allows degraded validation; candidate is excluded from clean-data samples."
    ],
    "data_quality_status": "DATA_WARNING",
    "data_quality_message": "DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_OK",
        "provider_asset_id": "ENAUSDT",
        "provider_symbol": "ENAUSDT",
        "price_usd": 0.2096,
        "pct_24h": 12.272,
        "volume_24h": 44657139.885633,
        "last_updated": null,
        "fetched_at_utc": "2026-10-21T12:05:47+00:00",
        "price_diff_pct": 0.0,
        "pct_24h_diff": 0.0,
        "volume_note": "Binance USDT spot 24h quoteVolume.",
        "message": "Primary market data source passed health checks.",
        "blocking": false,
        "identity_status": "CONFIRMED",
        "issues": []
      },
      {
        "provider": "CoinGecko",
        "status": "DATA_OK",
        "provider_asset_id": "ethena",
        "provider_symbol": "ENA",
        "price_usd": 0.209876,
        "pct_24h": 12.5014,
        "volume_24h": 485890719.0,
        "last_updated": "2026-10-21T12:04:54.000Z",
        "fetched_at_utc": "2026-10-21T12:05:47+00:00",
        "price_diff_pct": 0.13167938931297637,
        "pct_24h_diff": 0.22940000000000005,
        "volume_note": "CoinGecko total market volume; not the same venue scope as Binance quoteVolume.",
        "message": "External source agrees with Binance within thresholds.",
        "blocking": false,
        "identity_status": "CONFIRMED",
        "issues": []
      },
      {
        "provider": "CoinMarketCap",
        "status": "DATA_SKIPPED",
        "provider_asset_id": null,
        "provider_symbol": "ENA",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-10-21T12:05:47+00:00",
        "price_diff_pct": null,
        "pct_24h_diff": null,
        "volume_note": "CoinMarketCap requires an API key.",
        "message": "Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
        "blocking": false,
        "identity_status": "NOT_CHECKED",
        "issues": [
          {
            "provider": "CoinMarketCap",
            "code": "EXTERNAL_PROVIDER_SKIPPED",
            "severity": "WARNING",
            "blocking": false,
            "message": "Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
            "context": {}
          }
        ]
      }
    ],
    "action": "BUY_CANDIDATE",
    "data_quality_state": "DEGRADED",
    "data_quality_issues": [
      {
        "provider": "CoinMarketCap",
        "code": "EXTERNAL_PROVIDER_SKIPPED",
        "severity": "WARNING",
        "blocking": false,
        "message": "Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
        "context": {}
      }
    ],
    "external_identity_status": "UNCONFIRMED"
  },
  {
    "rank": 3,
    "symbol": "BTCUSDT",
    "base_asset": "BTC",
    "price": 83500.01,
    "score": 53.196269957950186,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "可考虑",
    "entry_low": 82779.73110325047,
    "entry_high": 83146.93259905236,
    "stop_loss": 79474.0946,
    "take_profit_1": 89941.80635345427,
    "take_profit_2": 93539.47860759245,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0310769933890183,
    "pct_24h": 2.469,
    "pct_3d": 1.8508803269376095,
    "pct_7d": 0.913978397159898,
    "quote_volume_24h": 1114881787.704842,
    "trades_24h": 2833204,
    "high_low_range_24h": 2.9410043159175947,
    "rsi_1h": 66.38249538169646,
    "rsi_4h": 60.71849612152775,
    "ema20_4h": 82388.71165214766,
    "ema50_4h": 82414.46807971329,
    "ema20_1d": 82614.50209905236,
    "ema50_1d": 80698.60502161276,
    "atr_4h": 760.6149999999969,
    "macd_hist_4h": 173.68315510816004,
    "volume_ratio_24h": 0.9576978444103107,
    "support_level": 82614.50209905236,
    "recent_low_4h_18": 80684.36,
    "recent_high_4h_36": 83713.91,
    "distance_to_support_pct": 1.0718552777645884,
    "binance_trade_url": "https://www.binance.com/en/trade/BTC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BTC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BTC",
    "invalidation": "跌破 79474.095 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-15T12:00+00:00",
        "open": 80980.01,
        "high": 82631.0,
        "low": 79800.0,
        "close": 82418.0,
        "quote_volume": 523842558.7959639,
        "trades": 1265883
      },
      {
        "open_time_utc": "2026-10-15T16:00+00:00",
        "open": 82418.0,
        "high": 82634.3,
        "low": 81943.84,
        "close": 82384.73,
        "quote_volume": 216719440.2026329,
        "trades": 449996
      },
      {
        "open_time_utc": "2026-10-15T20:00+00:00",
        "open": 82384.74,
        "high": 82588.01,
        "low": 81942.24,
        "close": 82245.93,
        "quote_volume": 169347451.2470014,
        "trades": 268427
      },
      {
        "open_time_utc": "2026-10-16T00:00+00:00",
        "open": 82245.93,
        "high": 82545.64,
        "low": 81688.0,
        "close": 82126.01,
        "quote_volume": 206681717.4232375,
        "trades": 396852
      },
      {
        "open_time_utc": "2026-10-16T04:00+00:00",
        "open": 82126.0,
        "high": 82430.01,
        "low": 81942.36,
        "close": 82290.0,
        "quote_volume": 105890702.1752353,
        "trades": 337900
      },
      {
        "open_time_utc": "2026-10-16T08:00+00:00",
        "open": 82289.99,
        "high": 82940.81,
        "low": 81842.2,
        "close": 82640.73,
        "quote_volume": 203839653.7894989,
        "trades": 528623
      },
      {
        "open_time_utc": "2026-10-16T12:00+00:00",
        "open": 82640.74,
        "high": 82658.97,
        "low": 81319.84,
        "close": 81353.14,
        "quote_volume": 259182626.8118434,
        "trades": 875079
      },
      {
        "open_time_utc": "2026-10-16T16:00+00:00",
        "open": 81353.15,
        "high": 81815.55,
        "low": 80809.25,
        "close": 81589.86,
        "quote_volume": 318338337.6906489,
        "trades": 814158
      },
      {
        "open_time_utc": "2026-10-16T20:00+00:00",
        "open": 81589.85,
        "high": 81820.93,
        "low": 81524.0,
        "close": 81615.64,
        "quote_volume": 114456535.0290766,
        "trades": 202879
      },
      {
        "open_time_utc": "2026-10-17T00:00+00:00",
        "open": 81615.91,
        "high": 81677.88,
        "low": 81416.0,
        "close": 81573.58,
        "quote_volume": 97493996.5439251,
        "trades": 202345
      },
      {
        "open_time_utc": "2026-10-17T04:00+00:00",
        "open": 81573.58,
        "high": 81770.01,
        "low": 81519.37,
        "close": 81738.87,
        "quote_volume": 80080125.7168346,
        "trades": 207854
      },
      {
        "open_time_utc": "2026-10-17T08:00+00:00",
        "open": 81738.87,
        "high": 81760.01,
        "low": 81558.0,
        "close": 81576.33,
        "quote_volume": 74954768.3180168,
        "trades": 127377
      },
      {
        "open_time_utc": "2026-10-17T12:00+00:00",
        "open": 81576.33,
        "high": 81616.01,
        "low": 81302.2,
        "close": 81355.2,
        "quote_volume": 76953802.7642583,
        "trades": 157701
      },
      {
        "open_time_utc": "2026-10-17T16:00+00:00",
        "open": 81355.2,
        "high": 81659.06,
        "low": 81190.71,
        "close": 81600.0,
        "quote_volume": 116546031.195907,
        "trades": 232613
      },
      {
        "open_time_utc": "2026-10-17T20:00+00:00",
        "open": 81600.0,
        "high": 81700.0,
        "low": 80819.66,
        "close": 81491.04,
        "quote_volume": 127702752.7680534,
        "trades": 240579
      },
      {
        "open_time_utc": "2026-10-18T00:00+00:00",
        "open": 81491.04,
        "high": 82078.0,
        "low": 81403.25,
        "close": 81960.0,
        "quote_volume": 131503190.3772245,
        "trades": 256115
      },
      {
        "open_time_utc": "2026-10-18T04:00+00:00",
        "open": 81960.01,
        "high": 81960.01,
        "low": 81626.0,
        "close": 81681.14,
        "quote_volume": 72784791.0796185,
        "trades": 115504
      },
      {
        "open_time_utc": "2026-10-18T08:00+00:00",
        "open": 81681.15,
        "high": 82295.47,
        "low": 81650.06,
        "close": 82069.72,
        "quote_volume": 112291940.6720074,
        "trades": 225558
      },
      {
        "open_time_utc": "2026-10-18T12:00+00:00",
        "open": 82069.73,
        "high": 82127.68,
        "low": 81003.88,
        "close": 81178.18,
        "quote_volume": 165913431.5422627,
        "trades": 408956
      },
      {
        "open_time_utc": "2026-10-18T16:00+00:00",
        "open": 81178.19,
        "high": 81282.93,
        "low": 80785.78,
        "close": 80880.02,
        "quote_volume": 125597376.8055575,
        "trades": 294401
      },
      {
        "open_time_utc": "2026-10-18T20:00+00:00",
        "open": 80880.01,
        "high": 82227.28,
        "low": 80684.36,
        "close": 82116.0,
        "quote_volume": 215326736.4746831,
        "trades": 597271
      },
      {
        "open_time_utc": "2026-10-19T00:00+00:00",
        "open": 82116.0,
        "high": 82817.1,
        "low": 82010.58,
        "close": 82530.82,
        "quote_volume": 231175248.3292391,
        "trades": 522248
      },
      {
        "open_time_utc": "2026-10-19T04:00+00:00",
        "open": 82530.81,
        "high": 83158.0,
        "low": 82484.27,
        "close": 82716.68,
        "quote_volume": 198926973.6195477,
        "trades": 350559
      },
      {
        "open_time_utc": "2026-10-19T08:00+00:00",
        "open": 82716.68,
        "high": 83096.01,
        "low": 82116.0,
        "close": 82356.86,
        "quote_volume": 168138558.0966005,
        "trades": 417855
      },
      {
        "open_time_utc": "2026-10-19T12:00+00:00",
        "open": 82356.85,
        "high": 82757.33,
        "low": 81762.12,
        "close": 81942.44,
        "quote_volume": 226247883.7557368,
        "trades": 761723
      },
      {
        "open_time_utc": "2026-10-19T16:00+00:00",
        "open": 81942.45,
        "high": 82152.34,
        "low": 81748.85,
        "close": 81880.82,
        "quote_volume": 143465441.7338559,
        "trades": 368465
      },
      {
        "open_time_utc": "2026-10-19T20:00+00:00",
        "open": 81879.5,
        "high": 82270.43,
        "low": 81850.0,
        "close": 81938.4,
        "quote_volume": 86146596.8634955,
        "trades": 207593
      },
      {
        "open_time_utc": "2026-10-20T00:00+00:00",
        "open": 81938.39,
        "high": 82138.43,
        "low": 81200.0,
        "close": 82138.42,
        "quote_volume": 171655566.6571213,
        "trades": 570095
      },
      {
        "open_time_utc": "2026-10-20T04:00+00:00",
        "open": 82138.43,
        "high": 82272.06,
        "low": 81468.49,
        "close": 81567.39,
        "quote_volume": 176564484.6207687,
        "trades": 414241
      },
      {
        "open_time_utc": "2026-10-20T08:00+00:00",
        "open": 81567.38,
        "high": 81664.01,
        "low": 81331.97,
        "close": 81504.32,
        "quote_volume": 159754074.4727919,
        "trades": 366995
      },
      {
        "open_time_utc": "2026-10-20T12:00+00:00",
        "open": 81504.32,
        "high": 83439.0,
        "low": 81322.22,
        "close": 82617.68,
        "quote_volume": 392427636.5977465,
        "trades": 1100026
      },
      {
        "open_time_utc": "2026-10-20T16:00+00:00",
        "open": 82617.68,
        "high": 82929.0,
        "low": 82337.54,
        "close": 82606.01,
        "quote_volume": 109773001.4690374,
        "trades": 384547
      },
      {
        "open_time_utc": "2026-10-20T20:00+00:00",
        "open": 82606.01,
        "high": 83189.45,
        "low": 82526.0,
        "close": 83028.15,
        "quote_volume": 136992981.6400956,
        "trades": 281919
      },
      {
        "open_time_utc": "2026-10-21T00:00+00:00",
        "open": 83028.14,
        "high": 83225.0,
        "low": 82728.8,
        "close": 82733.82,
        "quote_volume": 125407774.0016693,
        "trades": 374877
      },
      {
        "open_time_utc": "2026-10-21T04:00+00:00",
        "open": 82733.82,
        "high": 83255.37,
        "low": 82635.32,
        "close": 83153.78,
        "quote_volume": 136978550.6113486,
        "trades": 253565
      },
      {
        "open_time_utc": "2026-10-21T08:00+00:00",
        "open": 83153.78,
        "high": 83713.91,
        "low": 83100.15,
        "close": 83500.01,
        "quote_volume": 212652232.1187938,
        "trades": 430192
      }
    ],
    "risks": [
      "主要风险是大盘同步回撤",
      "External validation is degraded; this candidate is not a clean data sample.",
      "Paper mode allows degraded validation; candidate is excluded from clean-data samples."
    ],
    "data_quality_status": "DATA_WARNING",
    "data_quality_message": "DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_OK",
        "provider_asset_id": "BTCUSDT",
        "provider_symbol": "BTCUSDT",
        "price_usd": 83500.01,
        "pct_24h": 2.469,
        "volume_24h": 1114881787.704842,
        "last_updated": null,
        "fetched_at_utc": "2026-10-21T12:05:47+00:00",
        "price_diff_pct": 0.0,
        "pct_24h_diff": 0.0,
        "volume_note": "Binance USDT spot 24h quoteVolume.",
        "message": "Primary market data source passed health checks.",
        "blocking": false,
        "identity_status": "CONFIRMED",
        "issues": []
      },
      {
        "provider": "CoinGecko",
        "status": "DATA_WARNING",
        "provider_asset_id": null,
        "provider_symbol": "BTC",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-10-21T12:05:47+00:00",
        "price_diff_pct": null,
        "pct_24h_diff": null,
        "volume_note": "External provider data unavailable.",
        "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
        "blocking": false,
        "identity_status": "UNCONFIRMED",
        "issues": [
          {
            "provider": "CoinGecko",
            "code": "EXTERNAL_PROVIDER_RATE_LIMITED",
            "severity": "WARNING",
            "blocking": false,
            "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
            "context": {}
          }
        ]
      },
      {
        "provider": "CoinMarketCap",
        "status": "DATA_SKIPPED",
        "provider_asset_id": null,
        "provider_symbol": "BTC",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-10-21T12:05:47+00:00",
        "price_diff_pct": null,
        "pct_24h_diff": null,
        "volume_note": "CoinMarketCap requires an API key.",
        "message": "Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
        "blocking": false,
        "identity_status": "NOT_CHECKED",
        "issues": [
          {
            "provider": "CoinMarketCap",
            "code": "EXTERNAL_PROVIDER_SKIPPED",
            "severity": "WARNING",
            "blocking": false,
            "message": "Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
            "context": {}
          }
        ]
      }
    ],
    "action": "BUY_CANDIDATE",
    "data_quality_state": "DEGRADED",
    "data_quality_issues": [
      {
        "provider": "CoinGecko",
        "code": "EXTERNAL_PROVIDER_RATE_LIMITED",
        "severity": "WARNING",
        "blocking": false,
        "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
        "context": {}
      },
      {
        "provider": "CoinMarketCap",
        "code": "EXTERNAL_PROVIDER_SKIPPED",
        "severity": "WARNING",
        "blocking": false,
        "message": "Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
        "context": {}
      }
    ],
    "external_identity_status": "UNCONFIRMED"
  },
  {
    "rank": 4,
    "symbol": "ZECUSDT",
    "base_asset": "ZEC",
    "price": 1286.32,
    "score": 65.89856929676016,
    "setup": "趋势中，等回调入场",
    "verdict": "只观察",
    "entry_low": 1240.2205,
    "entry_high": 1275.3439285714285,
    "stop_loss": 1033.27485,
    "take_profit_1": 1706.7969428571425,
    "take_profit_2": 1931.3043071428567,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 12.714,
    "pct_3d": 14.144748518084672,
    "pct_7d": 5.582323054066696,
    "quote_volume_24h": 228835716.97022,
    "trades_24h": 668543,
    "high_low_range_24h": 14.015724487283233,
    "rsi_1h": 59.905204101373656,
    "rsi_4h": 72.29570429570427,
    "ema20_4h": 1192.1413956120155,
    "ema50_4h": 1189.1035775555438,
    "ema20_1d": 1234.6039898801246,
    "ema50_1d": 1185.1945319335919,
    "atr_4h": 43.90428571428567,
    "macd_hist_4h": 18.636298779023992,
    "volume_ratio_24h": 1.2109787674896342,
    "support_level": 1234.6039898801246,
    "recent_low_4h_18": 1049.01,
    "recent_high_4h_36": 1296.45,
    "distance_to_support_pct": 4.1888743713599075,
    "binance_trade_url": "https://www.binance.com/en/trade/ZEC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ZEC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ZEC",
    "invalidation": "跌破 1033.2749 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-15T12:00+00:00",
        "open": 1091.64,
        "high": 1186.02,
        "low": 1075.33,
        "close": 1180.47,
        "quote_volume": 58928885.91386,
        "trades": 194149
      },
      {
        "open_time_utc": "2026-10-15T16:00+00:00",
        "open": 1180.43,
        "high": 1248.4,
        "low": 1172.7,
        "close": 1232.65,
        "quote_volume": 65715707.81344,
        "trades": 168259
      },
      {
        "open_time_utc": "2026-10-15T20:00+00:00",
        "open": 1232.73,
        "high": 1254.05,
        "low": 1214.52,
        "close": 1221.4,
        "quote_volume": 28123454.29554,
        "trades": 94809
      },
      {
        "open_time_utc": "2026-10-16T00:00+00:00",
        "open": 1221.48,
        "high": 1240.0,
        "low": 1187.89,
        "close": 1210.29,
        "quote_volume": 24749261.03208,
        "trades": 105454
      },
      {
        "open_time_utc": "2026-10-16T04:00+00:00",
        "open": 1210.3,
        "high": 1245.67,
        "low": 1203.05,
        "close": 1229.5,
        "quote_volume": 24641488.52325,
        "trades": 83301
      },
      {
        "open_time_utc": "2026-10-16T08:00+00:00",
        "open": 1229.5,
        "high": 1249.34,
        "low": 1220.64,
        "close": 1235.49,
        "quote_volume": 25475922.70202,
        "trades": 89986
      },
      {
        "open_time_utc": "2026-10-16T12:00+00:00",
        "open": 1235.4,
        "high": 1237.86,
        "low": 1181.19,
        "close": 1188.49,
        "quote_volume": 39815454.95977,
        "trades": 136842
      },
      {
        "open_time_utc": "2026-10-16T16:00+00:00",
        "open": 1188.42,
        "high": 1190.29,
        "low": 1133.0,
        "close": 1146.67,
        "quote_volume": 44269044.17213,
        "trades": 140972
      },
      {
        "open_time_utc": "2026-10-16T20:00+00:00",
        "open": 1146.73,
        "high": 1153.92,
        "low": 1135.17,
        "close": 1148.83,
        "quote_volume": 14386007.16136,
        "trades": 45232
      },
      {
        "open_time_utc": "2026-10-17T00:00+00:00",
        "open": 1148.75,
        "high": 1161.44,
        "low": 1141.01,
        "close": 1156.58,
        "quote_volume": 14671874.23042,
        "trades": 59329
      },
      {
        "open_time_utc": "2026-10-17T04:00+00:00",
        "open": 1156.52,
        "high": 1174.39,
        "low": 1151.33,
        "close": 1169.27,
        "quote_volume": 9953040.17884,
        "trades": 48669
      },
      {
        "open_time_utc": "2026-10-17T08:00+00:00",
        "open": 1169.07,
        "high": 1184.95,
        "low": 1165.92,
        "close": 1173.26,
        "quote_volume": 9959884.5523,
        "trades": 31237
      },
      {
        "open_time_utc": "2026-10-17T12:00+00:00",
        "open": 1173.22,
        "high": 1178.22,
        "low": 1140.0,
        "close": 1141.99,
        "quote_volume": 27338369.54832,
        "trades": 63857
      },
      {
        "open_time_utc": "2026-10-17T16:00+00:00",
        "open": 1141.98,
        "high": 1156.23,
        "low": 1108.02,
        "close": 1154.71,
        "quote_volume": 52770012.05491,
        "trades": 131254
      },
      {
        "open_time_utc": "2026-10-17T20:00+00:00",
        "open": 1154.71,
        "high": 1163.0,
        "low": 1099.05,
        "close": 1127.34,
        "quote_volume": 29445969.05136,
        "trades": 81358
      },
      {
        "open_time_utc": "2026-10-18T00:00+00:00",
        "open": 1127.34,
        "high": 1156.78,
        "low": 1120.81,
        "close": 1152.38,
        "quote_volume": 18443115.31593,
        "trades": 57882
      },
      {
        "open_time_utc": "2026-10-18T04:00+00:00",
        "open": 1152.39,
        "high": 1153.59,
        "low": 1122.32,
        "close": 1128.04,
        "quote_volume": 23383140.47285,
        "trades": 99343
      },
      {
        "open_time_utc": "2026-10-18T08:00+00:00",
        "open": 1128.06,
        "high": 1143.56,
        "low": 1119.54,
        "close": 1130.0,
        "quote_volume": 18319841.04671,
        "trades": 63138
      },
      {
        "open_time_utc": "2026-10-18T12:00+00:00",
        "open": 1130.0,
        "high": 1135.34,
        "low": 1076.02,
        "close": 1085.66,
        "quote_volume": 34495718.57363,
        "trades": 107800
      },
      {
        "open_time_utc": "2026-10-18T16:00+00:00",
        "open": 1085.78,
        "high": 1099.51,
        "low": 1049.01,
        "close": 1056.13,
        "quote_volume": 34611615.00869,
        "trades": 95605
      },
      {
        "open_time_utc": "2026-10-18T20:00+00:00",
        "open": 1056.13,
        "high": 1136.08,
        "low": 1055.07,
        "close": 1130.78,
        "quote_volume": 29369318.17037,
        "trades": 91115
      },
      {
        "open_time_utc": "2026-10-19T00:00+00:00",
        "open": 1130.85,
        "high": 1191.76,
        "low": 1125.47,
        "close": 1174.73,
        "quote_volume": 90910569.3855,
        "trades": 286366
      },
      {
        "open_time_utc": "2026-10-19T04:00+00:00",
        "open": 1174.73,
        "high": 1176.36,
        "low": 1157.13,
        "close": 1160.08,
        "quote_volume": 18684190.09614,
        "trades": 84796
      },
      {
        "open_time_utc": "2026-10-19T08:00+00:00",
        "open": 1159.99,
        "high": 1173.99,
        "low": 1127.39,
        "close": 1138.24,
        "quote_volume": 20076333.2005,
        "trades": 64456
      },
      {
        "open_time_utc": "2026-10-19T12:00+00:00",
        "open": 1138.21,
        "high": 1152.92,
        "low": 1110.79,
        "close": 1125.82,
        "quote_volume": 33072713.35717,
        "trades": 114494
      },
      {
        "open_time_utc": "2026-10-19T16:00+00:00",
        "open": 1125.82,
        "high": 1147.59,
        "low": 1114.41,
        "close": 1123.79,
        "quote_volume": 19604434.93011,
        "trades": 73972
      },
      {
        "open_time_utc": "2026-10-19T20:00+00:00",
        "open": 1123.61,
        "high": 1171.81,
        "low": 1116.13,
        "close": 1152.25,
        "quote_volume": 16118352.46132,
        "trades": 65022
      },
      {
        "open_time_utc": "2026-10-20T00:00+00:00",
        "open": 1152.25,
        "high": 1155.2,
        "low": 1118.76,
        "close": 1149.1,
        "quote_volume": 17903341.05876,
        "trades": 89403
      },
      {
        "open_time_utc": "2026-10-20T04:00+00:00",
        "open": 1148.98,
        "high": 1157.24,
        "low": 1129.19,
        "close": 1133.86,
        "quote_volume": 16602704.01913,
        "trades": 61651
      },
      {
        "open_time_utc": "2026-10-20T08:00+00:00",
        "open": 1133.77,
        "high": 1151.92,
        "low": 1123.0,
        "close": 1137.87,
        "quote_volume": 17809569.00278,
        "trades": 60878
      },
      {
        "open_time_utc": "2026-10-20T12:00+00:00",
        "open": 1137.99,
        "high": 1234.52,
        "low": 1137.08,
        "close": 1191.73,
        "quote_volume": 74390516.60678,
        "trades": 204356
      },
      {
        "open_time_utc": "2026-10-20T16:00+00:00",
        "open": 1191.61,
        "high": 1223.69,
        "low": 1184.41,
        "close": 1209.51,
        "quote_volume": 30577590.50929,
        "trades": 88735
      },
      {
        "open_time_utc": "2026-10-20T20:00+00:00",
        "open": 1209.6,
        "high": 1280.0,
        "low": 1203.76,
        "close": 1257.18,
        "quote_volume": 38852783.48201,
        "trades": 103318
      },
      {
        "open_time_utc": "2026-10-21T00:00+00:00",
        "open": 1257.17,
        "high": 1296.45,
        "low": 1251.18,
        "close": 1260.6,
        "quote_volume": 38077929.40863,
        "trades": 115657
      },
      {
        "open_time_utc": "2026-10-21T04:00+00:00",
        "open": 1260.61,
        "high": 1277.49,
        "low": 1250.66,
        "close": 1271.1,
        "quote_volume": 22587468.80716,
        "trades": 83146
      },
      {
        "open_time_utc": "2026-10-21T08:00+00:00",
        "open": 1271.15,
        "high": 1294.79,
        "low": 1255.42,
        "close": 1286.32,
        "quote_volume": 23955573.45873,
        "trades": 72319
      }
    ],
    "risks": [
      "主要风险是大盘同步回撤",
      "Blocking data-quality issue detected; paper plan creation is not allowed."
    ],
    "data_quality_status": "DATA_ERROR",
    "data_quality_message": "BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_ERROR",
        "provider_asset_id": "ZECUSDT",
        "provider_symbol": "ZECUSDT",
        "price_usd": 1286.32,
        "pct_24h": 12.714,
        "volume_24h": 228835716.97022,
        "last_updated": null,
        "fetched_at_utc": "2026-10-21T12:05:47+00:00",
        "price_diff_pct": 0.0,
        "pct_24h_diff": 0.0,
        "volume_note": "Binance USDT spot 24h quoteVolume.",
        "message": "[BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.",
        "blocking": true,
        "identity_status": "CONFIRMED",
        "issues": [
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "ZECUSDT",
              "interval": "1d",
              "row_index": 41,
              "open_time": 1780531200000,
              "range_pct": 42.369663962396345
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "ZECUSDT",
              "interval": "1d",
              "row_index": 42,
              "open_time": 1780617600000,
              "range_pct": 83.68383176075484
            }
          }
        ]
      },
      {
        "provider": "CoinGecko",
        "status": "DATA_OK",
        "provider_asset_id": "zcash",
        "provider_symbol": "ZEC",
        "price_usd": 1286.75,
        "pct_24h": 12.8052,
        "volume_24h": 1065343724.0,
        "last_updated": "2026-10-21T12:04:54.000Z",
        "fetched_at_utc": "2026-10-21T12:05:47+00:00",
        "price_diff_pct": 0.033428695814421275,
        "pct_24h_diff": 0.09119999999999884,
        "volume_note": "CoinGecko total market volume; not the same venue scope as Binance quoteVolume.",
        "message": "External source agrees with Binance within thresholds.",
        "blocking": false,
        "identity_status": "CONFIRMED",
        "issues": []
      },
      {
        "provider": "CoinMarketCap",
        "status": "DATA_SKIPPED",
        "provider_asset_id": null,
        "provider_symbol": "ZEC",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-10-21T12:05:47+00:00",
        "price_diff_pct": null,
        "pct_24h_diff": null,
        "volume_note": "CoinMarketCap requires an API key.",
        "message": "Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
        "blocking": false,
        "identity_status": "NOT_CHECKED",
        "issues": [
          {
            "provider": "CoinMarketCap",
            "code": "EXTERNAL_PROVIDER_SKIPPED",
            "severity": "WARNING",
            "blocking": false,
            "message": "Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
            "context": {}
          }
        ]
      }
    ],
    "action": "WAIT_PULLBACK",
    "data_quality_state": "BLOCKED",
    "data_quality_issues": [
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "ZECUSDT",
          "interval": "1d",
          "row_index": 41,
          "open_time": 1780531200000,
          "range_pct": 42.369663962396345
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "ZECUSDT",
          "interval": "1d",
          "row_index": 42,
          "open_time": 1780617600000,
          "range_pct": 83.68383176075484
        }
      },
      {
        "provider": "CoinMarketCap",
        "code": "EXTERNAL_PROVIDER_SKIPPED",
        "severity": "WARNING",
        "blocking": false,
        "message": "Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
        "context": {}
      }
    ],
    "external_identity_status": "UNCONFIRMED"
  },
  {
    "rank": 5,
    "symbol": "PEPEUSDT",
    "base_asset": "PEPE",
    "price": 4.59e-06,
    "score": 68.84694076148679,
    "setup": "趋势中，等回调入场",
    "verdict": "只等回调",
    "entry_low": 4.45275e-06,
    "entry_high": 4.5573214285714285e-06,
    "stop_loss": 3.71345e-06,
    "take_profit_1": 6.0882071428571426e-06,
    "take_profit_2": 6.879792857142857e-06,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 8.531,
    "pct_3d": 17.391304347826097,
    "pct_7d": 12.224938875305625,
    "quote_volume_24h": 60184395.52387447,
    "trades_24h": 175506,
    "high_low_range_24h": 11.722488038277511,
    "rsi_1h": 62.962962962963005,
    "rsi_4h": 77.89473684210523,
    "ema20_4h": 4.292884241758857e-06,
    "ema50_4h": 4.172975693201586e-06,
    "ema20_1d": 4.1356466127721094e-06,
    "ema50_1d": 3.9633952341505155e-06,
    "atr_4h": 1.3071428571428585e-07,
    "macd_hist_4h": 5.039271072804127e-08,
    "volume_ratio_24h": 2.4559866591775474,
    "support_level": 4.292884241758857e-06,
    "recent_low_4h_18": 3.77e-06,
    "recent_high_4h_36": 4.67e-06,
    "distance_to_support_pct": 6.9211220594061595,
    "binance_trade_url": "https://www.binance.com/en/trade/PEPE_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=PEPE",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=PEPE",
    "invalidation": "跌破 3.71345e-06 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-15T12:00+00:00",
        "open": 3.93e-06,
        "high": 4.21e-06,
        "low": 3.85e-06,
        "close": 4.17e-06,
        "quote_volume": 13315216.93792055,
        "trades": 41758
      },
      {
        "open_time_utc": "2026-10-15T16:00+00:00",
        "open": 4.17e-06,
        "high": 4.21e-06,
        "low": 4.12e-06,
        "close": 4.16e-06,
        "quote_volume": 4041691.4604017,
        "trades": 17116
      },
      {
        "open_time_utc": "2026-10-15T20:00+00:00",
        "open": 4.17e-06,
        "high": 4.17e-06,
        "low": 4.06e-06,
        "close": 4.09e-06,
        "quote_volume": 2675136.44090914,
        "trades": 9103
      },
      {
        "open_time_utc": "2026-10-16T00:00+00:00",
        "open": 4.08e-06,
        "high": 4.12e-06,
        "low": 4.05e-06,
        "close": 4.09e-06,
        "quote_volume": 2406295.73935234,
        "trades": 8311
      },
      {
        "open_time_utc": "2026-10-16T04:00+00:00",
        "open": 4.09e-06,
        "high": 4.16e-06,
        "low": 4.07e-06,
        "close": 4.11e-06,
        "quote_volume": 2248350.94716227,
        "trades": 10052
      },
      {
        "open_time_utc": "2026-10-16T08:00+00:00",
        "open": 4.11e-06,
        "high": 4.15e-06,
        "low": 4.03e-06,
        "close": 4.1e-06,
        "quote_volume": 2734141.07431379,
        "trades": 10685
      },
      {
        "open_time_utc": "2026-10-16T12:00+00:00",
        "open": 4.11e-06,
        "high": 4.12e-06,
        "low": 3.96e-06,
        "close": 3.99e-06,
        "quote_volume": 4262110.5699849,
        "trades": 17930
      },
      {
        "open_time_utc": "2026-10-16T16:00+00:00",
        "open": 3.98e-06,
        "high": 4.02e-06,
        "low": 3.92e-06,
        "close": 4.01e-06,
        "quote_volume": 2784244.48357588,
        "trades": 13415
      },
      {
        "open_time_utc": "2026-10-16T20:00+00:00",
        "open": 4e-06,
        "high": 4.06e-06,
        "low": 3.99e-06,
        "close": 4.03e-06,
        "quote_volume": 1307414.94922459,
        "trades": 5057
      },
      {
        "open_time_utc": "2026-10-17T00:00+00:00",
        "open": 4.03e-06,
        "high": 4.04e-06,
        "low": 3.99e-06,
        "close": 4.04e-06,
        "quote_volume": 869766.04417024,
        "trades": 3672
      },
      {
        "open_time_utc": "2026-10-17T04:00+00:00",
        "open": 4.04e-06,
        "high": 4.06e-06,
        "low": 3.99e-06,
        "close": 4.01e-06,
        "quote_volume": 1868001.2389423,
        "trades": 3994
      },
      {
        "open_time_utc": "2026-10-17T08:00+00:00",
        "open": 4e-06,
        "high": 4.01e-06,
        "low": 3.97e-06,
        "close": 3.97e-06,
        "quote_volume": 645664.27609562,
        "trades": 2468
      },
      {
        "open_time_utc": "2026-10-17T12:00+00:00",
        "open": 3.98e-06,
        "high": 3.98e-06,
        "low": 3.88e-06,
        "close": 3.89e-06,
        "quote_volume": 2382467.31876775,
        "trades": 8087
      },
      {
        "open_time_utc": "2026-10-17T16:00+00:00",
        "open": 3.89e-06,
        "high": 3.93e-06,
        "low": 3.85e-06,
        "close": 3.93e-06,
        "quote_volume": 2044998.44502655,
        "trades": 8090
      },
      {
        "open_time_utc": "2026-10-17T20:00+00:00",
        "open": 3.92e-06,
        "high": 3.94e-06,
        "low": 3.78e-06,
        "close": 3.88e-06,
        "quote_volume": 4255377.85909731,
        "trades": 21520
      },
      {
        "open_time_utc": "2026-10-18T00:00+00:00",
        "open": 3.88e-06,
        "high": 3.93e-06,
        "low": 3.85e-06,
        "close": 3.92e-06,
        "quote_volume": 1771348.78105228,
        "trades": 5700
      },
      {
        "open_time_utc": "2026-10-18T04:00+00:00",
        "open": 3.92e-06,
        "high": 3.92e-06,
        "low": 3.85e-06,
        "close": 3.87e-06,
        "quote_volume": 1028955.85398854,
        "trades": 4288
      },
      {
        "open_time_utc": "2026-10-18T08:00+00:00",
        "open": 3.87e-06,
        "high": 3.92e-06,
        "low": 3.85e-06,
        "close": 3.9e-06,
        "quote_volume": 2270445.69012082,
        "trades": 4959
      },
      {
        "open_time_utc": "2026-10-18T12:00+00:00",
        "open": 3.89e-06,
        "high": 3.93e-06,
        "low": 3.81e-06,
        "close": 3.85e-06,
        "quote_volume": 4474921.19311703,
        "trades": 15334
      },
      {
        "open_time_utc": "2026-10-18T16:00+00:00",
        "open": 3.84e-06,
        "high": 3.9e-06,
        "low": 3.78e-06,
        "close": 3.79e-06,
        "quote_volume": 2968753.53090555,
        "trades": 13575
      },
      {
        "open_time_utc": "2026-10-18T20:00+00:00",
        "open": 3.79e-06,
        "high": 4.05e-06,
        "low": 3.77e-06,
        "close": 4.01e-06,
        "quote_volume": 6121301.09347022,
        "trades": 18231
      },
      {
        "open_time_utc": "2026-10-19T00:00+00:00",
        "open": 4.02e-06,
        "high": 4.09e-06,
        "low": 3.98e-06,
        "close": 4.06e-06,
        "quote_volume": 4793923.11589789,
        "trades": 15686
      },
      {
        "open_time_utc": "2026-10-19T04:00+00:00",
        "open": 4.06e-06,
        "high": 4.12e-06,
        "low": 4.01e-06,
        "close": 4.11e-06,
        "quote_volume": 4223552.37024293,
        "trades": 14363
      },
      {
        "open_time_utc": "2026-10-19T08:00+00:00",
        "open": 4.11e-06,
        "high": 4.13e-06,
        "low": 4.05e-06,
        "close": 4.09e-06,
        "quote_volume": 3672436.69453695,
        "trades": 12688
      },
      {
        "open_time_utc": "2026-10-19T12:00+00:00",
        "open": 4.09e-06,
        "high": 4.18e-06,
        "low": 4.05e-06,
        "close": 4.12e-06,
        "quote_volume": 8406782.86381727,
        "trades": 26346
      },
      {
        "open_time_utc": "2026-10-19T16:00+00:00",
        "open": 4.12e-06,
        "high": 4.15e-06,
        "low": 4.07e-06,
        "close": 4.1e-06,
        "quote_volume": 2602335.59223827,
        "trades": 11185
      },
      {
        "open_time_utc": "2026-10-19T20:00+00:00",
        "open": 4.1e-06,
        "high": 4.18e-06,
        "low": 4.09e-06,
        "close": 4.16e-06,
        "quote_volume": 2205158.1510491,
        "trades": 8938
      },
      {
        "open_time_utc": "2026-10-20T00:00+00:00",
        "open": 4.16e-06,
        "high": 4.22e-06,
        "low": 4.1e-06,
        "close": 4.22e-06,
        "quote_volume": 4370897.19228926,
        "trades": 17277
      },
      {
        "open_time_utc": "2026-10-20T04:00+00:00",
        "open": 4.21e-06,
        "high": 4.23e-06,
        "low": 4.15e-06,
        "close": 4.17e-06,
        "quote_volume": 4539295.33230868,
        "trades": 14449
      },
      {
        "open_time_utc": "2026-10-20T08:00+00:00",
        "open": 4.18e-06,
        "high": 4.23e-06,
        "low": 4.15e-06,
        "close": 4.2e-06,
        "quote_volume": 4640766.93142298,
        "trades": 14681
      },
      {
        "open_time_utc": "2026-10-20T12:00+00:00",
        "open": 4.2e-06,
        "high": 4.59e-06,
        "low": 4.18e-06,
        "close": 4.53e-06,
        "quote_volume": 26894943.35255564,
        "trades": 80063
      },
      {
        "open_time_utc": "2026-10-20T16:00+00:00",
        "open": 4.53e-06,
        "high": 4.67e-06,
        "low": 4.48e-06,
        "close": 4.62e-06,
        "quote_volume": 15450954.5991209,
        "trades": 43953
      },
      {
        "open_time_utc": "2026-10-20T20:00+00:00",
        "open": 4.62e-06,
        "high": 4.63e-06,
        "low": 4.49e-06,
        "close": 4.56e-06,
        "quote_volume": 5832197.76050749,
        "trades": 16311
      },
      {
        "open_time_utc": "2026-10-21T00:00+00:00",
        "open": 4.56e-06,
        "high": 4.59e-06,
        "low": 4.46e-06,
        "close": 4.5e-06,
        "quote_volume": 3105465.12732309,
        "trades": 11827
      },
      {
        "open_time_utc": "2026-10-21T04:00+00:00",
        "open": 4.51e-06,
        "high": 4.57e-06,
        "low": 4.46e-06,
        "close": 4.57e-06,
        "quote_volume": 4728868.70868196,
        "trades": 12387
      },
      {
        "open_time_utc": "2026-10-21T08:00+00:00",
        "open": 4.57e-06,
        "high": 4.6e-06,
        "low": 4.52e-06,
        "close": 4.59e-06,
        "quote_volume": 4284486.43651211,
        "trades": 10979
      }
    ],
    "risks": [
      "4h RSI 偏热",
      "External validation is degraded; this candidate is not a clean data sample.",
      "Paper mode allows degraded validation; candidate is excluded from clean-data samples."
    ],
    "data_quality_status": "DATA_WARNING",
    "data_quality_message": "DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 4 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_OK",
        "provider_asset_id": "PEPEUSDT",
        "provider_symbol": "PEPEUSDT",
        "price_usd": 4.59e-06,
        "pct_24h": 8.531,
        "volume_24h": 60184395.52387447,
        "last_updated": null,
        "fetched_at_utc": "2026-10-21T12:05:47+00:00",
        "price_diff_pct": 0.0,
        "pct_24h_diff": 0.0,
        "volume_note": "Binance USDT spot 24h quoteVolume.",
        "message": "Primary market data source passed health checks.",
        "blocking": false,
        "identity_status": "CONFIRMED",
        "issues": []
      },
      {
        "provider": "CoinGecko",
        "status": "DATA_WARNING",
        "provider_asset_id": "pepe",
        "provider_symbol": "PEPE",
        "price_usd": 4.56e-06,
        "pct_24h": 8.50015,
        "volume_24h": 501529738.0,
        "last_updated": "2026-10-21T12:04:54.000Z",
        "fetched_at_utc": "2026-10-21T12:05:47+00:00",
        "price_diff_pct": 0.6535947712418237,
        "pct_24h_diff": 0.030850000000000932,
        "volume_note": "CoinGecko total market volume; not the same venue scope as Binance quoteVolume.",
        "message": "[EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 4 exact matches; selected highest market-cap rank",
        "blocking": false,
        "identity_status": "UNCONFIRMED",
        "issues": [
          {
            "provider": "CoinGecko",
            "code": "EXTERNAL_IDENTITY_AMBIGUOUS",
            "severity": "WARNING",
            "blocking": false,
            "message": "CoinGecko symbol mapping has 4 exact matches; selected highest market-cap rank",
            "context": {}
          }
        ]
      },
      {
        "provider": "CoinMarketCap",
        "status": "DATA_SKIPPED",
        "provider_asset_id": null,
        "provider_symbol": "PEPE",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-10-21T12:05:47+00:00",
        "price_diff_pct": null,
        "pct_24h_diff": null,
        "volume_note": "CoinMarketCap requires an API key.",
        "message": "Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
        "blocking": false,
        "identity_status": "NOT_CHECKED",
        "issues": [
          {
            "provider": "CoinMarketCap",
            "code": "EXTERNAL_PROVIDER_SKIPPED",
            "severity": "WARNING",
            "blocking": false,
            "message": "Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
            "context": {}
          }
        ]
      }
    ],
    "action": "WATCH_ONLY",
    "data_quality_state": "DEGRADED",
    "data_quality_issues": [
      {
        "provider": "CoinGecko",
        "code": "EXTERNAL_IDENTITY_AMBIGUOUS",
        "severity": "WARNING",
        "blocking": false,
        "message": "CoinGecko symbol mapping has 4 exact matches; selected highest market-cap rank",
        "context": {}
      },
      {
        "provider": "CoinMarketCap",
        "code": "EXTERNAL_PROVIDER_SKIPPED",
        "severity": "WARNING",
        "blocking": false,
        "message": "Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
        "context": {}
      }
    ],
    "external_identity_status": "UNCONFIRMED"
  }
]
```
