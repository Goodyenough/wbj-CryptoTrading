---
created: 2026-11-01 20:05:50 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: 2b7533e04949
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-11-01 20:05:50 CST
- Run ID：`20261101_120503_79c496e9`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：2b7533e04949
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-11-01T12:05:05.840000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-4.087297819606728; ETH 7d=-4.373373127241598.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- UNIUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- PEPEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=zcash&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=solana&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=near&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- TRXUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=tron&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `UNI` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 7.0815 - 7.2110 | 6.1602 | 9.1184 | 10.1044 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 2 | `PEPE` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 4.8024086e-06 - 4.92473e-06 | 4.24535e-06 | 6.100008e-06 | 6.7182273e-06 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 3 | `BTC` | `REJECT` | 回踩支撑/4h EMA 附近 | 76,478.63 - 76,767.95 | 75,181.09 | 81,561.15 | 84,823.59 或跌破 4h 关键支撑 | 3.42-5.69 | 只观察 |
| 4 | `ETH` | `REJECT` | 趋势中，等回调入场 | 2,249.03 - 2,265.25 | 2,141.47 | 2,488.48 | 2,604.16 或跌破 4h 关键支撑 | 2.00-3.00 | 只等回调 |
| 5 | `BNB` | `REJECT` | 趋势中，等回调入场 | 705.57 - 711.66 | 669.80 | 786.23 | 825.05 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `UNI` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.24% | 0.05 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `PEPE` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.20% | 0.14 pts | EXTERNAL_IDENTITY_AMBIGUOUS, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `BTC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.09% | 0.07 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `ETH` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.09% | 0.08 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `BNB` | DEGRADED (DATA_WARNING) | UNCONFIRMED | n/a | n/a | EXTERNAL_PROVIDER_RATE_LIMITED, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. UNI `UNIUSDT`

![UNIUSDT evidence chart](charts/2b7533e04949_UNIUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +3.71%，7d +7.43%，4h RSI 71.47，24h 成交额 $35.7M。
- 交易失效条件：跌破 6.16019 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/UNI_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AUNIUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=UNI)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=UNI)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | UNIUSDT | 7.2170 | +3.71% | $35.7M | 0.00% | 0.00 pts | 2026-11-01T12:05:15+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | uniswap | 7.2000 | +3.76% | $394.8M | 0.24% | 0.05 pts | 2026-11-01T12:04:53.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-01T12:05:15+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 7.2170 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +3.71% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +7.43% | 判断短线趋势是否延续 |
| 4h EMA20 | 7.0674 | 判断短期趋势支撑 |
| 4h EMA50 | 7.0634 | 判断中期趋势支撑 |
| 1d EMA20 | 7.2402 | 判断日线趋势 |
| 1d EMA50 | 7.2177 | 判断日线趋势 |
| 4h RSI14 | 71.47 | 判断是否过热/过弱 |
| 4h ATR14 | 0.20507 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 6.2540 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 7.5210 | TP/压力参考 |
| 支撑位 | 7.0674 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `7.0674`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `7.0815 - 7.2110`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `6.1602`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `9.1184`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `10.1044`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-30T20:00+00:00 | 6.9680 | 7.2080 | 6.9000 | 7.1610 | $6.1M | 28695 |
| 2026-10-31T00:00+00:00 | 7.1620 | 7.2470 | 6.9760 | 6.9840 | $8.7M | 42143 |
| 2026-10-31T04:00+00:00 | 6.9850 | 7.0610 | 6.8930 | 6.9840 | $6.2M | 27930 |
| 2026-10-31T08:00+00:00 | 6.9830 | 7.0210 | 6.9240 | 6.9580 | $4.1M | 19515 |
| 2026-10-31T12:00+00:00 | 6.9600 | 7.0740 | 6.9480 | 7.0360 | $4.6M | 19591 |
| 2026-10-31T16:00+00:00 | 7.0390 | 7.1670 | 7.0010 | 7.1190 | $4.2M | 15799 |
| 2026-10-31T20:00+00:00 | 7.1190 | 7.1850 | 7.0780 | 7.1030 | $3.4M | 12034 |
| 2026-11-01T00:00+00:00 | 7.1020 | 7.1770 | 7.0750 | 7.1080 | $3.0M | 12102 |
| 2026-11-01T04:00+00:00 | 7.1090 | 7.3300 | 7.0210 | 7.2870 | $10.2M | 34747 |
| 2026-11-01T08:00+00:00 | 7.2880 | 7.3170 | 7.2150 | 7.2170 | $10.0M | 55101 |

### 2. PEPE `PEPEUSDT`

![PEPEUSDT evidence chart](charts/2b7533e04949_PEPEUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -2.76%，7d +10.34%，4h RSI 49.60，24h 成交额 $43.4M。
- 交易失效条件：跌破 4.24535e-06 或 4h 收盘重新失守关键支撑。
- 主要风险：BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/PEPE_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=PEPE)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=PEPE)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | PEPEUSDT | 4.91e-06 | -2.76% | $43.4M | 0.00% | 0.00 pts | 2026-11-01T12:05:15+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | pepe | 4.92e-06 | -2.62% | $434.1M | 0.20% | 0.14 pts | 2026-11-01T12:04:53.000Z | EXTERNAL_IDENTITY_AMBIGUOUS | [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-01T12:05:15+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 4.91e-06 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -2.76% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +10.34% | 判断短线趋势是否延续 |
| 4h EMA20 | 4.9665802e-06 | 判断短期趋势支撑 |
| 4h EMA50 | 4.792823e-06 | 判断中期趋势支撑 |
| 1d EMA20 | 4.4950668e-06 | 判断日线趋势 |
| 1d EMA50 | 4.2052059e-06 | 判断日线趋势 |
| 4h RSI14 | 49.60 | 判断是否过热/过弱 |
| 4h ATR14 | 2.35e-07 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 4.31e-06 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 5.68e-06 | TP/压力参考 |
| 支撑位 | 4.792823e-06 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `4.792823e-06`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `4.8024086e-06 - 4.92473e-06`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `4.24535e-06`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `6.100008e-06`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `6.7182273e-06`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-30T20:00+00:00 | 5.09e-06 | 5.11e-06 | 4.91e-06 | 4.94e-06 | $7.7M | 31071 |
| 2026-10-31T00:00+00:00 | 4.94e-06 | 5.05e-06 | 4.9e-06 | 4.93e-06 | $6.5M | 23646 |
| 2026-10-31T04:00+00:00 | 4.92e-06 | 5.14e-06 | 4.81e-06 | 5.07e-06 | $11.0M | 37163 |
| 2026-10-31T08:00+00:00 | 5.07e-06 | 5.15e-06 | 4.98e-06 | 5.08e-06 | $9.3M | 30704 |
| 2026-10-31T12:00+00:00 | 5.07e-06 | 5.09e-06 | 4.97e-06 | 4.99e-06 | $6.4M | 25893 |
| 2026-10-31T16:00+00:00 | 4.99e-06 | 5.11e-06 | 4.95e-06 | 5.01e-06 | $8.0M | 27714 |
| 2026-10-31T20:00+00:00 | 5.01e-06 | 5.07e-06 | 4.97e-06 | 5e-06 | $4.4M | 19078 |
| 2026-11-01T00:00+00:00 | 5e-06 | 5.1e-06 | 4.98e-06 | 5.05e-06 | $7.2M | 33108 |
| 2026-11-01T04:00+00:00 | 5.05e-06 | 5.05e-06 | 4.91e-06 | 5.01e-06 | $8.4M | 37433 |
| 2026-11-01T08:00+00:00 | 5e-06 | 5.05e-06 | 4.89e-06 | 4.91e-06 | $8.8M | 49288 |

### 3. BTC `BTCUSDT`

![BTCUSDT evidence chart](charts/2b7533e04949_BTCUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +0.53%，7d -3.10%，4h RSI 45.90，24h 成交额 $507.2M。
- 交易失效条件：跌破 75181.09 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/BTC_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=BTC)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=BTC)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | BTCUSDT | 77,962.62 | +0.53% | $507.2M | 0.00% | 0.00 pts | 2026-11-01T12:05:15+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | bitcoin | 77,889.00 | +0.45% | $50.17B | 0.09% | 0.07 pts | 2026-11-01T12:03:54.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-01T12:05:15+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 77,962.62 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +0.53% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -3.10% | 判断短线趋势是否延续 |
| 4h EMA20 | 78,284.69 | 判断短期趋势支撑 |
| 4h EMA50 | 79,416.08 | 判断中期趋势支撑 |
| 1d EMA20 | 80,716.43 | 判断日线趋势 |
| 1d EMA50 | 80,480.36 | 判断日线趋势 |
| 4h RSI14 | 45.90 | 判断是否过热/过弱 |
| 4h ATR14 | 631.39 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 76,325.98 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 81,971.00 | TP/压力参考 |
| 支撑位 | 76,325.98 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `76,325.98`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `76,478.63 - 76,767.95`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `75,181.09`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `81,561.15`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `84,823.59`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-30T20:00+00:00 | 76,942.57 | 77,384.01 | 76,626.00 | 77,368.77 | $103.7M | 406968 |
| 2026-10-31T00:00+00:00 | 77,368.76 | 77,654.44 | 77,136.20 | 77,170.74 | $102.0M | 298589 |
| 2026-10-31T04:00+00:00 | 77,170.74 | 77,518.01 | 77,114.01 | 77,356.00 | $87.4M | 220607 |
| 2026-10-31T08:00+00:00 | 77,356.00 | 77,699.99 | 77,262.72 | 77,618.97 | $58.4M | 184780 |
| 2026-10-31T12:00+00:00 | 77,618.97 | 77,745.33 | 77,392.01 | 77,622.01 | $100.4M | 227023 |
| 2026-10-31T16:00+00:00 | 77,622.01 | 77,796.01 | 77,562.94 | 77,588.83 | $99.4M | 149645 |
| 2026-10-31T20:00+00:00 | 77,588.83 | 77,764.01 | 77,450.00 | 77,582.02 | $39.7M | 119842 |
| 2026-11-01T00:00+00:00 | 77,582.02 | 77,897.03 | 77,517.20 | 77,802.00 | $60.4M | 146370 |
| 2026-11-01T04:00+00:00 | 77,802.01 | 78,068.00 | 77,721.14 | 77,991.28 | $99.5M | 156844 |
| 2026-11-01T08:00+00:00 | 77,991.28 | 78,285.00 | 77,913.66 | 77,962.62 | $107.3M | 212037 |

### 4. ETH `ETHUSDT`

![ETHUSDT evidence chart](charts/2b7533e04949_ETHUSDT.svg)

- 入选原因：趋势中，等回调入场；24h +0.96%，7d -2.77%，4h RSI 75.26，24h 成交额 $165.9M。
- 交易失效条件：跌破 2141.4688 或 4h 收盘重新失守关键支撑。
- 主要风险：4h RSI 偏热；日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/ETH_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=ETH)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=ETH)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | ETHUSDT | 2,270.32 | +0.96% | $165.9M | 0.00% | 0.00 pts | 2026-11-01T12:05:15+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ethereum | 2,268.37 | +1.03% | $4.51B | 0.09% | 0.08 pts | 2026-11-01T12:04:53.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-01T12:05:15+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 2,270.32 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +0.96% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -2.77% | 判断短线趋势是否延续 |
| 4h EMA20 | 2,271.57 | 判断短期趋势支撑 |
| 4h EMA50 | 2,309.48 | 判断中期趋势支撑 |
| 1d EMA20 | 2,380.27 | 判断日线趋势 |
| 1d EMA50 | 2,428.80 | 判断日线趋势 |
| 4h RSI14 | 75.26 | 判断是否过热/过弱 |
| 4h ATR14 | 20.2757 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 2,174.08 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 2,391.55 | TP/压力参考 |
| 支撑位 | 2,174.08 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `2,174.08`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `2,249.03 - 2,265.25`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `2,141.47`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `2,488.48`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `2,604.16`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-30T20:00+00:00 | 2,240.31 | 2,248.22 | 2,234.21 | 2,245.54 | $50.0M | 147162 |
| 2026-10-31T00:00+00:00 | 2,245.54 | 2,252.62 | 2,239.38 | 2,240.00 | $27.0M | 136775 |
| 2026-10-31T04:00+00:00 | 2,240.00 | 2,249.00 | 2,237.00 | 2,244.04 | $18.1M | 67796 |
| 2026-10-31T08:00+00:00 | 2,244.04 | 2,252.00 | 2,238.57 | 2,248.64 | $16.4M | 125335 |
| 2026-10-31T12:00+00:00 | 2,248.64 | 2,255.58 | 2,244.73 | 2,250.88 | $22.1M | 106488 |
| 2026-10-31T16:00+00:00 | 2,250.89 | 2,259.15 | 2,246.53 | 2,254.68 | $18.5M | 63815 |
| 2026-10-31T20:00+00:00 | 2,254.69 | 2,268.76 | 2,251.36 | 2,255.66 | $31.8M | 112286 |
| 2026-11-01T00:00+00:00 | 2,255.65 | 2,276.31 | 2,254.60 | 2,268.43 | $29.8M | 116912 |
| 2026-11-01T04:00+00:00 | 2,268.43 | 2,274.35 | 2,264.90 | 2,270.30 | $23.0M | 79544 |
| 2026-11-01T08:00+00:00 | 2,270.30 | 2,278.00 | 2,266.88 | 2,270.32 | $40.5M | 177942 |

### 5. BNB `BNBUSDT`

![BNBUSDT evidence chart](charts/2b7533e04949_BNBUSDT.svg)

- 入选原因：趋势中，等回调入场；24h +1.43%，7d -3.49%，4h RSI 43.27，24h 成交额 $63.2M。
- 交易失效条件：跌破 669.8 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/BNB_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ABNBUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=BNB)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=BNB)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | BNBUSDT | 713.56 | +1.43% | $63.2M | 0.00% | 0.00 pts | 2026-11-01T12:05:15+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-01T12:05:15+00:00 | EXTERNAL_PROVIDER_RATE_LIMITED | Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429 |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-01T12:05:15+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 713.56 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +1.43% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -3.49% | 判断短线趋势是否延续 |
| 4h EMA20 | 713.89 | 判断短期趋势支撑 |
| 4h EMA50 | 725.06 | 判断中期趋势支撑 |
| 1d EMA20 | 732.87 | 判断日线趋势 |
| 1d EMA50 | 732.06 | 判断日线趋势 |
| 4h RSI14 | 43.27 | 判断是否过热/过弱 |
| 4h ATR14 | 7.6129 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 680.00 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 762.20 | TP/压力参考 |
| 支撑位 | 680.00 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `680.00`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `705.57 - 711.66`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `669.80`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `786.23`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `825.05`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-30T20:00+00:00 | 700.71 | 705.00 | 696.33 | 704.42 | $9.7M | 58575 |
| 2026-10-31T00:00+00:00 | 704.41 | 710.83 | 703.42 | 704.45 | $13.7M | 118747 |
| 2026-10-31T04:00+00:00 | 704.46 | 705.31 | 699.89 | 700.16 | $8.5M | 67804 |
| 2026-10-31T08:00+00:00 | 700.17 | 706.32 | 698.79 | 705.34 | $8.2M | 55873 |
| 2026-10-31T12:00+00:00 | 705.34 | 709.05 | 703.15 | 705.42 | $11.0M | 97013 |
| 2026-10-31T16:00+00:00 | 705.42 | 708.51 | 704.79 | 706.12 | $7.0M | 53760 |
| 2026-10-31T20:00+00:00 | 706.12 | 706.93 | 702.03 | 703.95 | $4.5M | 33873 |
| 2026-11-01T00:00+00:00 | 703.95 | 705.87 | 702.28 | 703.47 | $7.2M | 98874 |
| 2026-11-01T04:00+00:00 | 703.48 | 708.07 | 703.14 | 706.78 | $11.2M | 63537 |
| 2026-11-01T08:00+00:00 | 706.78 | 716.00 | 706.35 | 713.56 | $22.3M | 123554 |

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
    "symbol": "UNIUSDT",
    "base_asset": "UNI",
    "price": 7.217,
    "score": 40.385210018875526,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 7.081536644450958,
    "entry_high": 7.21095184076942,
    "stop_loss": 6.160189999999999,
    "take_profit_1": 9.118352727830569,
    "take_profit_2": 10.10440697044076,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.000000000000001,
    "pct_24h": 3.712,
    "pct_3d": 0.013858093126373205,
    "pct_7d": 7.427805894611494,
    "quote_volume_24h": 35742402.36848,
    "trades_24h": 149919,
    "high_low_range_24h": 5.497985031663788,
    "rsi_1h": 59.82142857142859,
    "rsi_4h": 71.46666666666667,
    "ema20_4h": 7.06740184076942,
    "ema50_4h": 7.063350597088506,
    "ema20_1d": 7.240204544296138,
    "ema50_1d": 7.21769714766507,
    "atr_4h": 0.2050714285714284,
    "macd_hist_4h": 0.032483461195521195,
    "volume_ratio_24h": 0.7793317144361598,
    "support_level": 7.06740184076942,
    "recent_low_4h_18": 6.254,
    "recent_high_4h_36": 7.521,
    "distance_to_support_pct": 2.1167348709054457,
    "binance_trade_url": "https://www.binance.com/en/trade/UNI_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AUNIUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=UNI",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=UNI",
    "invalidation": "跌破 6.16019 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-26T12:00+00:00",
        "open": 7.036,
        "high": 7.198,
        "low": 6.932,
        "close": 7.114,
        "quote_volume": 8129713.32313,
        "trades": 45815
      },
      {
        "open_time_utc": "2026-10-26T16:00+00:00",
        "open": 7.116,
        "high": 7.159,
        "low": 7.015,
        "close": 7.066,
        "quote_volume": 3057955.46356,
        "trades": 20481
      },
      {
        "open_time_utc": "2026-10-26T20:00+00:00",
        "open": 7.067,
        "high": 7.173,
        "low": 7.032,
        "close": 7.156,
        "quote_volume": 2593887.11395,
        "trades": 13916
      },
      {
        "open_time_utc": "2026-10-27T00:00+00:00",
        "open": 7.156,
        "high": 7.211,
        "low": 6.995,
        "close": 7.033,
        "quote_volume": 5759101.91371,
        "trades": 26233
      },
      {
        "open_time_utc": "2026-10-27T04:00+00:00",
        "open": 7.034,
        "high": 7.108,
        "low": 7.01,
        "close": 7.063,
        "quote_volume": 3128977.133,
        "trades": 14989
      },
      {
        "open_time_utc": "2026-10-27T08:00+00:00",
        "open": 7.062,
        "high": 7.089,
        "low": 6.944,
        "close": 7.022,
        "quote_volume": 3989628.10716,
        "trades": 16461
      },
      {
        "open_time_utc": "2026-10-27T12:00+00:00",
        "open": 7.021,
        "high": 7.173,
        "low": 7.007,
        "close": 7.161,
        "quote_volume": 3585845.61548,
        "trades": 23035
      },
      {
        "open_time_utc": "2026-10-27T16:00+00:00",
        "open": 7.162,
        "high": 7.197,
        "low": 7.062,
        "close": 7.083,
        "quote_volume": 2169066.94137,
        "trades": 11527
      },
      {
        "open_time_utc": "2026-10-27T20:00+00:00",
        "open": 7.082,
        "high": 7.149,
        "low": 7.037,
        "close": 7.085,
        "quote_volume": 1406783.00516,
        "trades": 11450
      },
      {
        "open_time_utc": "2026-10-28T00:00+00:00",
        "open": 7.084,
        "high": 7.172,
        "low": 7.049,
        "close": 7.134,
        "quote_volume": 3425526.22908,
        "trades": 15420
      },
      {
        "open_time_utc": "2026-10-28T04:00+00:00",
        "open": 7.134,
        "high": 7.233,
        "low": 7.106,
        "close": 7.185,
        "quote_volume": 4491168.72032,
        "trades": 16650
      },
      {
        "open_time_utc": "2026-10-28T08:00+00:00",
        "open": 7.184,
        "high": 7.274,
        "low": 7.14,
        "close": 7.145,
        "quote_volume": 4630196.77832,
        "trades": 18529
      },
      {
        "open_time_utc": "2026-10-28T12:00+00:00",
        "open": 7.145,
        "high": 7.145,
        "low": 6.973,
        "close": 7.091,
        "quote_volume": 5520648.9423,
        "trades": 27165
      },
      {
        "open_time_utc": "2026-10-28T16:00+00:00",
        "open": 7.09,
        "high": 7.244,
        "low": 7.032,
        "close": 7.243,
        "quote_volume": 3072323.45543,
        "trades": 25854
      },
      {
        "open_time_utc": "2026-10-28T20:00+00:00",
        "open": 7.242,
        "high": 7.35,
        "low": 7.154,
        "close": 7.251,
        "quote_volume": 4339397.32191,
        "trades": 23944
      },
      {
        "open_time_utc": "2026-10-29T00:00+00:00",
        "open": 7.252,
        "high": 7.303,
        "low": 6.914,
        "close": 6.987,
        "quote_volume": 7128051.98996,
        "trades": 35516
      },
      {
        "open_time_utc": "2026-10-29T04:00+00:00",
        "open": 6.986,
        "high": 7.143,
        "low": 6.952,
        "close": 6.997,
        "quote_volume": 2970093.09343,
        "trades": 14551
      },
      {
        "open_time_utc": "2026-10-29T08:00+00:00",
        "open": 6.997,
        "high": 7.243,
        "low": 6.981,
        "close": 7.184,
        "quote_volume": 3932815.58952,
        "trades": 22755
      },
      {
        "open_time_utc": "2026-10-29T12:00+00:00",
        "open": 7.184,
        "high": 7.425,
        "low": 7.129,
        "close": 7.398,
        "quote_volume": 12316432.29041,
        "trades": 48571
      },
      {
        "open_time_utc": "2026-10-29T16:00+00:00",
        "open": 7.399,
        "high": 7.521,
        "low": 7.153,
        "close": 7.175,
        "quote_volume": 8063707.46705,
        "trades": 35624
      },
      {
        "open_time_utc": "2026-10-29T20:00+00:00",
        "open": 7.176,
        "high": 7.18,
        "low": 6.254,
        "close": 6.471,
        "quote_volume": 51076763.25796,
        "trades": 265467
      },
      {
        "open_time_utc": "2026-10-30T00:00+00:00",
        "open": 6.469,
        "high": 6.77,
        "low": 6.261,
        "close": 6.734,
        "quote_volume": 28082280.22016,
        "trades": 105558
      },
      {
        "open_time_utc": "2026-10-30T04:00+00:00",
        "open": 6.734,
        "high": 6.892,
        "low": 6.672,
        "close": 6.702,
        "quote_volume": 11713942.77468,
        "trades": 46750
      },
      {
        "open_time_utc": "2026-10-30T08:00+00:00",
        "open": 6.701,
        "high": 6.979,
        "low": 6.668,
        "close": 6.885,
        "quote_volume": 14559332.65545,
        "trades": 62838
      },
      {
        "open_time_utc": "2026-10-30T12:00+00:00",
        "open": 6.883,
        "high": 7.167,
        "low": 6.79,
        "close": 6.958,
        "quote_volume": 18939015.54415,
        "trades": 71438
      },
      {
        "open_time_utc": "2026-10-30T16:00+00:00",
        "open": 6.957,
        "high": 7.058,
        "low": 6.851,
        "close": 6.968,
        "quote_volume": 6783847.35418,
        "trades": 39334
      },
      {
        "open_time_utc": "2026-10-30T20:00+00:00",
        "open": 6.968,
        "high": 7.208,
        "low": 6.9,
        "close": 7.161,
        "quote_volume": 6082463.80863,
        "trades": 28695
      },
      {
        "open_time_utc": "2026-10-31T00:00+00:00",
        "open": 7.162,
        "high": 7.247,
        "low": 6.976,
        "close": 6.984,
        "quote_volume": 8738017.4007,
        "trades": 42143
      },
      {
        "open_time_utc": "2026-10-31T04:00+00:00",
        "open": 6.985,
        "high": 7.061,
        "low": 6.893,
        "close": 6.984,
        "quote_volume": 6243588.58167,
        "trades": 27930
      },
      {
        "open_time_utc": "2026-10-31T08:00+00:00",
        "open": 6.983,
        "high": 7.021,
        "low": 6.924,
        "close": 6.958,
        "quote_volume": 4144359.32396,
        "trades": 19515
      },
      {
        "open_time_utc": "2026-10-31T12:00+00:00",
        "open": 6.96,
        "high": 7.074,
        "low": 6.948,
        "close": 7.036,
        "quote_volume": 4621189.13312,
        "trades": 19591
      },
      {
        "open_time_utc": "2026-10-31T16:00+00:00",
        "open": 7.039,
        "high": 7.167,
        "low": 7.001,
        "close": 7.119,
        "quote_volume": 4209694.13413,
        "trades": 15799
      },
      {
        "open_time_utc": "2026-10-31T20:00+00:00",
        "open": 7.119,
        "high": 7.185,
        "low": 7.078,
        "close": 7.103,
        "quote_volume": 3427093.11544,
        "trades": 12034
      },
      {
        "open_time_utc": "2026-11-01T00:00+00:00",
        "open": 7.102,
        "high": 7.177,
        "low": 7.075,
        "close": 7.108,
        "quote_volume": 3045542.96604,
        "trades": 12102
      },
      {
        "open_time_utc": "2026-11-01T04:00+00:00",
        "open": 7.109,
        "high": 7.33,
        "low": 7.021,
        "close": 7.287,
        "quote_volume": 10218481.69697,
        "trades": 34747
      },
      {
        "open_time_utc": "2026-11-01T08:00+00:00",
        "open": 7.288,
        "high": 7.317,
        "low": 7.215,
        "close": 7.217,
        "quote_volume": 9989804.3612,
        "trades": 55101
      }
    ],
    "risks": [
      "日线趋势未完全确认",
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "External validation is degraded; this candidate is not a clean data sample.",
      "Paper mode allows degraded validation; candidate is excluded from clean-data samples."
    ],
    "data_quality_status": "DATA_WARNING",
    "data_quality_message": "DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_OK",
        "provider_asset_id": "UNIUSDT",
        "provider_symbol": "UNIUSDT",
        "price_usd": 7.217,
        "pct_24h": 3.712,
        "volume_24h": 35742402.36848,
        "last_updated": null,
        "fetched_at_utc": "2026-11-01T12:05:15+00:00",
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
        "provider_asset_id": "uniswap",
        "provider_symbol": "UNI",
        "price_usd": 7.2,
        "pct_24h": 3.75704,
        "volume_24h": 394773830.0,
        "last_updated": "2026-11-01T12:04:53.000Z",
        "fetched_at_utc": "2026-11-01T12:05:15+00:00",
        "price_diff_pct": 0.2355549397256403,
        "pct_24h_diff": 0.04503999999999975,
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
        "provider_symbol": "UNI",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-11-01T12:05:15+00:00",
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
    "symbol": "PEPEUSDT",
    "base_asset": "PEPE",
    "price": 4.91e-06,
    "score": 31.04494739381768,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 4.8024086382768554e-06,
    "entry_high": 4.924729999999999e-06,
    "stop_loss": 4.24535e-06,
    "take_profit_1": 6.100007957415281e-06,
    "take_profit_2": 6.718227276553708e-06,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": -2.761,
    "pct_3d": 0.20408163265306367,
    "pct_7d": 10.337078651685383,
    "quote_volume_24h": 43370243.27613534,
    "trades_24h": 193316,
    "high_low_range_24h": 4.498977505112478,
    "rsi_1h": 33.33333333333333,
    "rsi_4h": 49.599999999999966,
    "ema20_4h": 4.96658024453754e-06,
    "ema50_4h": 4.792822992292271e-06,
    "ema20_1d": 4.495066768452876e-06,
    "ema50_1d": 4.205205932514411e-06,
    "atr_4h": 2.350000000000001e-07,
    "macd_hist_4h": -2.908703223337118e-08,
    "volume_ratio_24h": 0.41795051954534845,
    "support_level": 4.792822992292271e-06,
    "recent_low_4h_18": 4.31e-06,
    "recent_high_4h_36": 5.68e-06,
    "distance_to_support_pct": 2.4448432144514864,
    "binance_trade_url": "https://www.binance.com/en/trade/PEPE_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=PEPE",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=PEPE",
    "invalidation": "跌破 4.24535e-06 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-26T12:00+00:00",
        "open": 4.37e-06,
        "high": 4.41e-06,
        "low": 4.32e-06,
        "close": 4.37e-06,
        "quote_volume": 4173505.71333849,
        "trades": 16453
      },
      {
        "open_time_utc": "2026-10-26T16:00+00:00",
        "open": 4.37e-06,
        "high": 4.43e-06,
        "low": 4.28e-06,
        "close": 4.32e-06,
        "quote_volume": 4533641.7817416,
        "trades": 16494
      },
      {
        "open_time_utc": "2026-10-26T20:00+00:00",
        "open": 4.32e-06,
        "high": 4.33e-06,
        "low": 4.25e-06,
        "close": 4.32e-06,
        "quote_volume": 2203092.93774117,
        "trades": 9419
      },
      {
        "open_time_utc": "2026-10-27T00:00+00:00",
        "open": 4.32e-06,
        "high": 4.36e-06,
        "low": 4.28e-06,
        "close": 4.32e-06,
        "quote_volume": 2228769.00638479,
        "trades": 11525
      },
      {
        "open_time_utc": "2026-10-27T04:00+00:00",
        "open": 4.31e-06,
        "high": 4.36e-06,
        "low": 4.28e-06,
        "close": 4.3e-06,
        "quote_volume": 2826480.66585017,
        "trades": 9090
      },
      {
        "open_time_utc": "2026-10-27T08:00+00:00",
        "open": 4.3e-06,
        "high": 4.32e-06,
        "low": 4.26e-06,
        "close": 4.28e-06,
        "quote_volume": 2560293.3748724,
        "trades": 8912
      },
      {
        "open_time_utc": "2026-10-27T12:00+00:00",
        "open": 4.28e-06,
        "high": 4.43e-06,
        "low": 4.26e-06,
        "close": 4.4e-06,
        "quote_volume": 7773729.73196409,
        "trades": 21231
      },
      {
        "open_time_utc": "2026-10-27T16:00+00:00",
        "open": 4.41e-06,
        "high": 4.59e-06,
        "low": 4.38e-06,
        "close": 4.53e-06,
        "quote_volume": 8004438.54042742,
        "trades": 24948
      },
      {
        "open_time_utc": "2026-10-27T20:00+00:00",
        "open": 4.52e-06,
        "high": 4.62e-06,
        "low": 4.47e-06,
        "close": 4.6e-06,
        "quote_volume": 5448109.05498665,
        "trades": 15426
      },
      {
        "open_time_utc": "2026-10-28T00:00+00:00",
        "open": 4.6e-06,
        "high": 5.02e-06,
        "low": 4.56e-06,
        "close": 4.93e-06,
        "quote_volume": 27095681.59455922,
        "trades": 71293
      },
      {
        "open_time_utc": "2026-10-28T04:00+00:00",
        "open": 4.92e-06,
        "high": 4.93e-06,
        "low": 4.71e-06,
        "close": 4.86e-06,
        "quote_volume": 11986729.57757683,
        "trades": 36175
      },
      {
        "open_time_utc": "2026-10-28T08:00+00:00",
        "open": 4.86e-06,
        "high": 5.05e-06,
        "low": 4.85e-06,
        "close": 4.99e-06,
        "quote_volume": 19213964.43655842,
        "trades": 41770
      },
      {
        "open_time_utc": "2026-10-28T12:00+00:00",
        "open": 4.99e-06,
        "high": 5e-06,
        "low": 4.8e-06,
        "close": 4.85e-06,
        "quote_volume": 15644318.79756891,
        "trades": 37967
      },
      {
        "open_time_utc": "2026-10-28T16:00+00:00",
        "open": 4.84e-06,
        "high": 4.98e-06,
        "low": 4.79e-06,
        "close": 4.97e-06,
        "quote_volume": 14065951.26580793,
        "trades": 40052
      },
      {
        "open_time_utc": "2026-10-28T20:00+00:00",
        "open": 4.98e-06,
        "high": 5.23e-06,
        "low": 4.94e-06,
        "close": 5.03e-06,
        "quote_volume": 24223821.22043128,
        "trades": 64743
      },
      {
        "open_time_utc": "2026-10-29T00:00+00:00",
        "open": 5.02e-06,
        "high": 5.15e-06,
        "low": 4.86e-06,
        "close": 4.96e-06,
        "quote_volume": 20167241.17246963,
        "trades": 49564
      },
      {
        "open_time_utc": "2026-10-29T04:00+00:00",
        "open": 4.96e-06,
        "high": 5.18e-06,
        "low": 4.9e-06,
        "close": 4.91e-06,
        "quote_volume": 18301482.21996021,
        "trades": 44170
      },
      {
        "open_time_utc": "2026-10-29T08:00+00:00",
        "open": 4.91e-06,
        "high": 5.07e-06,
        "low": 4.78e-06,
        "close": 4.92e-06,
        "quote_volume": 14250938.07924188,
        "trades": 41712
      },
      {
        "open_time_utc": "2026-10-29T12:00+00:00",
        "open": 4.91e-06,
        "high": 5.52e-06,
        "low": 4.83e-06,
        "close": 5.5e-06,
        "quote_volume": 48995557.37821481,
        "trades": 101542
      },
      {
        "open_time_utc": "2026-10-29T16:00+00:00",
        "open": 5.5e-06,
        "high": 5.68e-06,
        "low": 5.22e-06,
        "close": 5.25e-06,
        "quote_volume": 53139319.41644094,
        "trades": 130329
      },
      {
        "open_time_utc": "2026-10-29T20:00+00:00",
        "open": 5.25e-06,
        "high": 5.26e-06,
        "low": 4.4e-06,
        "close": 4.56e-06,
        "quote_volume": 72943731.04718402,
        "trades": 301746
      },
      {
        "open_time_utc": "2026-10-30T00:00+00:00",
        "open": 4.55e-06,
        "high": 4.94e-06,
        "low": 4.31e-06,
        "close": 4.92e-06,
        "quote_volume": 36382869.51250887,
        "trades": 167062
      },
      {
        "open_time_utc": "2026-10-30T04:00+00:00",
        "open": 4.93e-06,
        "high": 5.08e-06,
        "low": 4.83e-06,
        "close": 4.9e-06,
        "quote_volume": 25295297.38322185,
        "trades": 66700
      },
      {
        "open_time_utc": "2026-10-30T08:00+00:00",
        "open": 4.9e-06,
        "high": 5.5e-06,
        "low": 4.84e-06,
        "close": 5.29e-06,
        "quote_volume": 49920899.56911683,
        "trades": 119230
      },
      {
        "open_time_utc": "2026-10-30T12:00+00:00",
        "open": 5.28e-06,
        "high": 5.41e-06,
        "low": 4.96e-06,
        "close": 5.08e-06,
        "quote_volume": 49857286.52582341,
        "trades": 174005
      },
      {
        "open_time_utc": "2026-10-30T16:00+00:00",
        "open": 5.08e-06,
        "high": 5.29e-06,
        "low": 5.01e-06,
        "close": 5.09e-06,
        "quote_volume": 19764245.77799025,
        "trades": 87030
      },
      {
        "open_time_utc": "2026-10-30T20:00+00:00",
        "open": 5.09e-06,
        "high": 5.11e-06,
        "low": 4.91e-06,
        "close": 4.94e-06,
        "quote_volume": 7713818.11974741,
        "trades": 31071
      },
      {
        "open_time_utc": "2026-10-31T00:00+00:00",
        "open": 4.94e-06,
        "high": 5.05e-06,
        "low": 4.9e-06,
        "close": 4.93e-06,
        "quote_volume": 6453620.03716849,
        "trades": 23646
      },
      {
        "open_time_utc": "2026-10-31T04:00+00:00",
        "open": 4.92e-06,
        "high": 5.14e-06,
        "low": 4.81e-06,
        "close": 5.07e-06,
        "quote_volume": 11028874.26968936,
        "trades": 37163
      },
      {
        "open_time_utc": "2026-10-31T08:00+00:00",
        "open": 5.07e-06,
        "high": 5.15e-06,
        "low": 4.98e-06,
        "close": 5.08e-06,
        "quote_volume": 9252979.25744992,
        "trades": 30704
      },
      {
        "open_time_utc": "2026-10-31T12:00+00:00",
        "open": 5.07e-06,
        "high": 5.09e-06,
        "low": 4.97e-06,
        "close": 4.99e-06,
        "quote_volume": 6442849.97509824,
        "trades": 25893
      },
      {
        "open_time_utc": "2026-10-31T16:00+00:00",
        "open": 4.99e-06,
        "high": 5.11e-06,
        "low": 4.95e-06,
        "close": 5.01e-06,
        "quote_volume": 8047956.39786844,
        "trades": 27714
      },
      {
        "open_time_utc": "2026-10-31T20:00+00:00",
        "open": 5.01e-06,
        "high": 5.07e-06,
        "low": 4.97e-06,
        "close": 5e-06,
        "quote_volume": 4351937.23353211,
        "trades": 19078
      },
      {
        "open_time_utc": "2026-11-01T00:00+00:00",
        "open": 5e-06,
        "high": 5.1e-06,
        "low": 4.98e-06,
        "close": 5.05e-06,
        "quote_volume": 7230912.59712151,
        "trades": 33108
      },
      {
        "open_time_utc": "2026-11-01T04:00+00:00",
        "open": 5.05e-06,
        "high": 5.05e-06,
        "low": 4.91e-06,
        "close": 5.01e-06,
        "quote_volume": 8356300.49446293,
        "trades": 37433
      },
      {
        "open_time_utc": "2026-11-01T08:00+00:00",
        "open": 5e-06,
        "high": 5.05e-06,
        "low": 4.89e-06,
        "close": 4.91e-06,
        "quote_volume": 8818041.29593679,
        "trades": 49288
      }
    ],
    "risks": [
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "24h 动量未确认",
      "External validation is degraded; this candidate is not a clean data sample.",
      "Paper mode allows degraded validation; candidate is excluded from clean-data samples."
    ],
    "data_quality_status": "DATA_WARNING",
    "data_quality_message": "DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_OK",
        "provider_asset_id": "PEPEUSDT",
        "provider_symbol": "PEPEUSDT",
        "price_usd": 4.91e-06,
        "pct_24h": -2.761,
        "volume_24h": 43370243.27613534,
        "last_updated": null,
        "fetched_at_utc": "2026-11-01T12:05:15+00:00",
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
        "price_usd": 4.92e-06,
        "pct_24h": -2.62201,
        "volume_24h": 434064627.0,
        "last_updated": "2026-11-01T12:04:53.000Z",
        "fetched_at_utc": "2026-11-01T12:05:15+00:00",
        "price_diff_pct": 0.20366598778005607,
        "pct_24h_diff": 0.13899000000000017,
        "volume_note": "CoinGecko total market volume; not the same venue scope as Binance quoteVolume.",
        "message": "[EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank",
        "blocking": false,
        "identity_status": "UNCONFIRMED",
        "issues": [
          {
            "provider": "CoinGecko",
            "code": "EXTERNAL_IDENTITY_AMBIGUOUS",
            "severity": "WARNING",
            "blocking": false,
            "message": "CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank",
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
        "fetched_at_utc": "2026-11-01T12:05:15+00:00",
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
        "message": "CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank",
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
    "rank": 3,
    "symbol": "BTCUSDT",
    "base_asset": "BTC",
    "price": 77962.62,
    "score": 13.616493288011998,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 76478.63196,
    "entry_high": 76767.9525,
    "stop_loss": 75181.0903,
    "take_profit_1": 81561.145,
    "take_profit_2": 84823.5908,
    "risk_reward_1": 3.4238289848911982,
    "risk_reward_2": 5.6859572847749815,
    "pct_24h": 0.526,
    "pct_3d": -2.6173396016213712,
    "pct_7d": -3.0966515027220587,
    "quote_volume_24h": 507202514.5782873,
    "trades_24h": 1013306,
    "high_low_range_24h": 1.1538529623406957,
    "rsi_1h": 60.9444838802779,
    "rsi_4h": 45.90299972639559,
    "ema20_4h": 78284.68882562142,
    "ema50_4h": 79416.08202480039,
    "ema20_1d": 80716.43168648031,
    "ema50_1d": 80480.35786115669,
    "atr_4h": 631.3892857142855,
    "macd_hist_4h": 100.28449048832329,
    "volume_ratio_24h": 0.3957162690741471,
    "support_level": 76325.98,
    "recent_low_4h_18": 76325.98,
    "recent_high_4h_36": 81971.0,
    "distance_to_support_pct": 2.144276431170611,
    "binance_trade_url": "https://www.binance.com/en/trade/BTC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BTC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BTC",
    "invalidation": "跌破 75181.09 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-26T12:00+00:00",
        "open": 80416.0,
        "high": 80844.7,
        "low": 79451.35,
        "close": 80427.69,
        "quote_volume": 416580615.3299538,
        "trades": 908413
      },
      {
        "open_time_utc": "2026-10-26T16:00+00:00",
        "open": 80427.69,
        "high": 80553.6,
        "low": 79795.21,
        "close": 80020.01,
        "quote_volume": 189255909.8841025,
        "trades": 486397
      },
      {
        "open_time_utc": "2026-10-26T20:00+00:00",
        "open": 80020.01,
        "high": 80211.47,
        "low": 79728.57,
        "close": 80150.56,
        "quote_volume": 121246891.1318005,
        "trades": 235544
      },
      {
        "open_time_utc": "2026-10-27T00:00+00:00",
        "open": 80150.56,
        "high": 80388.37,
        "low": 79648.0,
        "close": 79819.56,
        "quote_volume": 189672325.6194487,
        "trades": 328631
      },
      {
        "open_time_utc": "2026-10-27T04:00+00:00",
        "open": 79819.56,
        "high": 80048.01,
        "low": 79558.49,
        "close": 79806.72,
        "quote_volume": 149480288.0184956,
        "trades": 246696
      },
      {
        "open_time_utc": "2026-10-27T08:00+00:00",
        "open": 79806.71,
        "high": 80162.44,
        "low": 79506.0,
        "close": 79910.01,
        "quote_volume": 117137433.9188796,
        "trades": 422001
      },
      {
        "open_time_utc": "2026-10-27T12:00+00:00",
        "open": 79910.0,
        "high": 80704.86,
        "low": 79843.11,
        "close": 80562.27,
        "quote_volume": 250266594.5275774,
        "trades": 656098
      },
      {
        "open_time_utc": "2026-10-27T16:00+00:00",
        "open": 80562.27,
        "high": 80836.01,
        "low": 80443.85,
        "close": 80817.76,
        "quote_volume": 200780676.0703286,
        "trades": 456945
      },
      {
        "open_time_utc": "2026-10-27T20:00+00:00",
        "open": 80817.75,
        "high": 81300.0,
        "low": 80638.0,
        "close": 80909.77,
        "quote_volume": 154919281.974151,
        "trades": 340574
      },
      {
        "open_time_utc": "2026-10-28T00:00+00:00",
        "open": 80909.77,
        "high": 81226.01,
        "low": 80621.22,
        "close": 81145.11,
        "quote_volume": 149503312.262131,
        "trades": 293915
      },
      {
        "open_time_utc": "2026-10-28T04:00+00:00",
        "open": 81145.11,
        "high": 81145.11,
        "low": 80858.08,
        "close": 81082.0,
        "quote_volume": 78259571.9057563,
        "trades": 152270
      },
      {
        "open_time_utc": "2026-10-28T08:00+00:00",
        "open": 81082.0,
        "high": 81823.0,
        "low": 81082.0,
        "close": 81341.96,
        "quote_volume": 170515403.4963305,
        "trades": 399270
      },
      {
        "open_time_utc": "2026-10-28T12:00+00:00",
        "open": 81341.95,
        "high": 81341.96,
        "low": 80397.14,
        "close": 80553.13,
        "quote_volume": 201453989.3095331,
        "trades": 585816
      },
      {
        "open_time_utc": "2026-10-28T16:00+00:00",
        "open": 80553.13,
        "high": 81621.17,
        "low": 80400.0,
        "close": 81585.39,
        "quote_volume": 290051800.9707129,
        "trades": 715634
      },
      {
        "open_time_utc": "2026-10-28T20:00+00:00",
        "open": 81585.39,
        "high": 81788.56,
        "low": 80986.29,
        "close": 81343.5,
        "quote_volume": 172669381.8101315,
        "trades": 397808
      },
      {
        "open_time_utc": "2026-10-29T00:00+00:00",
        "open": 81343.51,
        "high": 81380.01,
        "low": 79710.0,
        "close": 79858.01,
        "quote_volume": 188957922.6000976,
        "trades": 571368
      },
      {
        "open_time_utc": "2026-10-29T04:00+00:00",
        "open": 79858.01,
        "high": 80527.02,
        "low": 79782.0,
        "close": 79861.89,
        "quote_volume": 138082619.370991,
        "trades": 319002
      },
      {
        "open_time_utc": "2026-10-29T08:00+00:00",
        "open": 79861.89,
        "high": 80374.42,
        "low": 79852.35,
        "close": 80170.02,
        "quote_volume": 153700099.0288776,
        "trades": 381840
      },
      {
        "open_time_utc": "2026-10-29T12:00+00:00",
        "open": 80170.03,
        "high": 81900.0,
        "low": 79916.0,
        "close": 81777.74,
        "quote_volume": 327598384.9057038,
        "trades": 857209
      },
      {
        "open_time_utc": "2026-10-29T16:00+00:00",
        "open": 81778.01,
        "high": 81971.0,
        "low": 80592.0,
        "close": 80848.64,
        "quote_volume": 267025588.2618236,
        "trades": 563330
      },
      {
        "open_time_utc": "2026-10-29T20:00+00:00",
        "open": 80848.64,
        "high": 80849.95,
        "low": 77910.0,
        "close": 77991.89,
        "quote_volume": 830330137.1211771,
        "trades": 1507752
      },
      {
        "open_time_utc": "2026-10-30T00:00+00:00",
        "open": 77991.89,
        "high": 78274.09,
        "low": 76500.11,
        "close": 78235.15,
        "quote_volume": 700861225.389539,
        "trades": 1461805
      },
      {
        "open_time_utc": "2026-10-30T04:00+00:00",
        "open": 78235.15,
        "high": 78804.01,
        "low": 77927.0,
        "close": 78185.38,
        "quote_volume": 276113586.5437197,
        "trades": 552505
      },
      {
        "open_time_utc": "2026-10-30T08:00+00:00",
        "open": 78186.0,
        "high": 78241.3,
        "low": 77239.14,
        "close": 77382.01,
        "quote_volume": 308099288.9110254,
        "trades": 655196
      },
      {
        "open_time_utc": "2026-10-30T12:00+00:00",
        "open": 77382.01,
        "high": 78110.0,
        "low": 76632.0,
        "close": 77622.0,
        "quote_volume": 302581501.498108,
        "trades": 981850
      },
      {
        "open_time_utc": "2026-10-30T16:00+00:00",
        "open": 77622.01,
        "high": 77692.31,
        "low": 76325.98,
        "close": 76942.57,
        "quote_volume": 191702718.6245874,
        "trades": 835719
      },
      {
        "open_time_utc": "2026-10-30T20:00+00:00",
        "open": 76942.57,
        "high": 77384.01,
        "low": 76626.0,
        "close": 77368.77,
        "quote_volume": 103652385.7110843,
        "trades": 406968
      },
      {
        "open_time_utc": "2026-10-31T00:00+00:00",
        "open": 77368.76,
        "high": 77654.44,
        "low": 77136.2,
        "close": 77170.74,
        "quote_volume": 101955421.1812732,
        "trades": 298589
      },
      {
        "open_time_utc": "2026-10-31T04:00+00:00",
        "open": 77170.74,
        "high": 77518.01,
        "low": 77114.01,
        "close": 77356.0,
        "quote_volume": 87405405.2855656,
        "trades": 220607
      },
      {
        "open_time_utc": "2026-10-31T08:00+00:00",
        "open": 77356.0,
        "high": 77699.99,
        "low": 77262.72,
        "close": 77618.97,
        "quote_volume": 58358103.7988532,
        "trades": 184780
      },
      {
        "open_time_utc": "2026-10-31T12:00+00:00",
        "open": 77618.97,
        "high": 77745.33,
        "low": 77392.01,
        "close": 77622.01,
        "quote_volume": 100385373.6308905,
        "trades": 227023
      },
      {
        "open_time_utc": "2026-10-31T16:00+00:00",
        "open": 77622.01,
        "high": 77796.01,
        "low": 77562.94,
        "close": 77588.83,
        "quote_volume": 99429536.3181855,
        "trades": 149645
      },
      {
        "open_time_utc": "2026-10-31T20:00+00:00",
        "open": 77588.83,
        "high": 77764.01,
        "low": 77450.0,
        "close": 77582.02,
        "quote_volume": 39694411.3234159,
        "trades": 119842
      },
      {
        "open_time_utc": "2026-11-01T00:00+00:00",
        "open": 77582.02,
        "high": 77897.03,
        "low": 77517.2,
        "close": 77802.0,
        "quote_volume": 60357468.1972842,
        "trades": 146370
      },
      {
        "open_time_utc": "2026-11-01T04:00+00:00",
        "open": 77802.01,
        "high": 78068.0,
        "low": 77721.14,
        "close": 77991.28,
        "quote_volume": 99478783.0556879,
        "trades": 156844
      },
      {
        "open_time_utc": "2026-11-01T08:00+00:00",
        "open": 77991.28,
        "high": 78285.0,
        "low": 77913.66,
        "close": 77962.62,
        "quote_volume": 107311088.066799,
        "trades": 212037
      }
    ],
    "risks": [
      "日线趋势未完全确认",
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "7d 趋势未确认",
      "External validation is degraded; this candidate is not a clean data sample.",
      "Paper mode allows degraded validation; candidate is excluded from clean-data samples."
    ],
    "data_quality_status": "DATA_WARNING",
    "data_quality_message": "DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_OK",
        "provider_asset_id": "BTCUSDT",
        "provider_symbol": "BTCUSDT",
        "price_usd": 77962.62,
        "pct_24h": 0.526,
        "volume_24h": 507202514.5782873,
        "last_updated": null,
        "fetched_at_utc": "2026-11-01T12:05:15+00:00",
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
        "provider_asset_id": "bitcoin",
        "provider_symbol": "BTC",
        "price_usd": 77889.0,
        "pct_24h": 0.45157,
        "volume_24h": 50165938863.0,
        "last_updated": "2026-11-01T12:03:54.000Z",
        "fetched_at_utc": "2026-11-01T12:05:15+00:00",
        "price_diff_pct": 0.09442986908340863,
        "pct_24h_diff": 0.07443,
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
        "provider_symbol": "BTC",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-11-01T12:05:15+00:00",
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
    "action": "REJECT",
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
    "rank": 4,
    "symbol": "ETHUSDT",
    "base_asset": "ETH",
    "price": 2270.32,
    "score": 9.968508963999525,
    "setup": "趋势中，等回调入场",
    "verdict": "只等回调",
    "entry_low": 2249.0305000000003,
    "entry_high": 2265.251071428572,
    "stop_loss": 2141.4688,
    "take_profit_1": 2488.4847571428572,
    "take_profit_2": 2604.156742857143,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 0.956,
    "pct_3d": -2.2723848633943278,
    "pct_7d": -2.7654407702289885,
    "quote_volume_24h": 165930697.454532,
    "trades_24h": 655794,
    "high_low_range_24h": 1.4821381636098696,
    "rsi_1h": 66.85133887350007,
    "rsi_4h": 75.25645010879697,
    "ema20_4h": 2271.567684698843,
    "ema50_4h": 2309.4836843892676,
    "ema20_1d": 2380.2743210269637,
    "ema50_1d": 2428.8028589525197,
    "atr_4h": 20.275714285714166,
    "macd_hist_4h": 5.427716346254776,
    "volume_ratio_24h": 0.28081571158493884,
    "support_level": 2174.08,
    "recent_low_4h_18": 2174.08,
    "recent_high_4h_36": 2391.55,
    "distance_to_support_pct": 4.426700029437747,
    "binance_trade_url": "https://www.binance.com/en/trade/ETH_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ETH",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ETH",
    "invalidation": "跌破 2141.4688 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-26T12:00+00:00",
        "open": 2334.04,
        "high": 2344.72,
        "low": 2295.88,
        "close": 2328.26,
        "quote_volume": 129449266.157663,
        "trades": 527130
      },
      {
        "open_time_utc": "2026-10-26T16:00+00:00",
        "open": 2328.27,
        "high": 2336.66,
        "low": 2308.41,
        "close": 2318.2,
        "quote_volume": 68267227.471158,
        "trades": 318569
      },
      {
        "open_time_utc": "2026-10-26T20:00+00:00",
        "open": 2318.2,
        "high": 2325.1,
        "low": 2302.22,
        "close": 2324.55,
        "quote_volume": 41817954.261849,
        "trades": 173051
      },
      {
        "open_time_utc": "2026-10-27T00:00+00:00",
        "open": 2324.55,
        "high": 2333.97,
        "low": 2309.48,
        "close": 2314.88,
        "quote_volume": 38855167.522364,
        "trades": 244221
      },
      {
        "open_time_utc": "2026-10-27T04:00+00:00",
        "open": 2314.88,
        "high": 2323.8,
        "low": 2300.84,
        "close": 2314.9,
        "quote_volume": 46375961.029136,
        "trades": 153366
      },
      {
        "open_time_utc": "2026-10-27T08:00+00:00",
        "open": 2314.9,
        "high": 2325.62,
        "low": 2297.44,
        "close": 2316.04,
        "quote_volume": 65807263.97301,
        "trades": 255029
      },
      {
        "open_time_utc": "2026-10-27T12:00+00:00",
        "open": 2316.04,
        "high": 2355.48,
        "low": 2312.93,
        "close": 2347.18,
        "quote_volume": 115865220.848199,
        "trades": 463198
      },
      {
        "open_time_utc": "2026-10-27T16:00+00:00",
        "open": 2347.19,
        "high": 2358.38,
        "low": 2340.24,
        "close": 2347.98,
        "quote_volume": 172839375.425603,
        "trades": 245161
      },
      {
        "open_time_utc": "2026-10-27T20:00+00:00",
        "open": 2347.98,
        "high": 2364.35,
        "low": 2340.14,
        "close": 2350.36,
        "quote_volume": 42201816.573515,
        "trades": 155452
      },
      {
        "open_time_utc": "2026-10-28T00:00+00:00",
        "open": 2350.35,
        "high": 2369.26,
        "low": 2340.78,
        "close": 2360.63,
        "quote_volume": 50133573.68197,
        "trades": 239834
      },
      {
        "open_time_utc": "2026-10-28T04:00+00:00",
        "open": 2360.63,
        "high": 2361.37,
        "low": 2350.99,
        "close": 2361.36,
        "quote_volume": 30436999.497121,
        "trades": 107945
      },
      {
        "open_time_utc": "2026-10-28T08:00+00:00",
        "open": 2361.36,
        "high": 2387.5,
        "low": 2359.91,
        "close": 2361.64,
        "quote_volume": 66709181.597888,
        "trades": 254010
      },
      {
        "open_time_utc": "2026-10-28T12:00+00:00",
        "open": 2361.65,
        "high": 2362.33,
        "low": 2323.2,
        "close": 2334.87,
        "quote_volume": 76190137.373451,
        "trades": 374000
      },
      {
        "open_time_utc": "2026-10-28T16:00+00:00",
        "open": 2334.86,
        "high": 2371.93,
        "low": 2326.79,
        "close": 2371.51,
        "quote_volume": 108579075.467586,
        "trades": 495208
      },
      {
        "open_time_utc": "2026-10-28T20:00+00:00",
        "open": 2371.52,
        "high": 2391.55,
        "low": 2348.25,
        "close": 2359.68,
        "quote_volume": 88120580.918693,
        "trades": 308899
      },
      {
        "open_time_utc": "2026-10-29T00:00+00:00",
        "open": 2359.69,
        "high": 2361.48,
        "low": 2293.44,
        "close": 2309.03,
        "quote_volume": 104912579.070157,
        "trades": 485527
      },
      {
        "open_time_utc": "2026-10-29T04:00+00:00",
        "open": 2309.03,
        "high": 2335.46,
        "low": 2305.0,
        "close": 2310.36,
        "quote_volume": 59817029.790382,
        "trades": 296926
      },
      {
        "open_time_utc": "2026-10-29T08:00+00:00",
        "open": 2310.36,
        "high": 2330.93,
        "low": 2310.0,
        "close": 2325.28,
        "quote_volume": 50924334.214144,
        "trades": 284200
      },
      {
        "open_time_utc": "2026-10-29T12:00+00:00",
        "open": 2325.28,
        "high": 2373.0,
        "low": 2313.65,
        "close": 2369.06,
        "quote_volume": 119281237.133782,
        "trades": 546824
      },
      {
        "open_time_utc": "2026-10-29T16:00+00:00",
        "open": 2369.07,
        "high": 2379.55,
        "low": 2324.38,
        "close": 2336.89,
        "quote_volume": 137231098.522613,
        "trades": 472949
      },
      {
        "open_time_utc": "2026-10-29T20:00+00:00",
        "open": 2336.9,
        "high": 2337.1,
        "low": 2233.0,
        "close": 2253.13,
        "quote_volume": 476519033.764358,
        "trades": 1164281
      },
      {
        "open_time_utc": "2026-10-30T00:00+00:00",
        "open": 2253.13,
        "high": 2257.8,
        "low": 2174.08,
        "close": 2237.82,
        "quote_volume": 337397914.873321,
        "trades": 1386429
      },
      {
        "open_time_utc": "2026-10-30T04:00+00:00",
        "open": 2237.82,
        "high": 2259.02,
        "low": 2226.8,
        "close": 2237.07,
        "quote_volume": 144099749.60516,
        "trades": 501806
      },
      {
        "open_time_utc": "2026-10-30T08:00+00:00",
        "open": 2237.07,
        "high": 2252.7,
        "low": 2221.27,
        "close": 2236.62,
        "quote_volume": 114864195.099717,
        "trades": 462426
      },
      {
        "open_time_utc": "2026-10-30T12:00+00:00",
        "open": 2236.63,
        "high": 2262.49,
        "low": 2208.4,
        "close": 2227.44,
        "quote_volume": 224943833.946656,
        "trades": 755071
      },
      {
        "open_time_utc": "2026-10-30T16:00+00:00",
        "open": 2227.42,
        "high": 2247.75,
        "low": 2217.46,
        "close": 2240.32,
        "quote_volume": 161451275.420634,
        "trades": 493538
      },
      {
        "open_time_utc": "2026-10-30T20:00+00:00",
        "open": 2240.31,
        "high": 2248.22,
        "low": 2234.21,
        "close": 2245.54,
        "quote_volume": 49997830.748751,
        "trades": 147162
      },
      {
        "open_time_utc": "2026-10-31T00:00+00:00",
        "open": 2245.54,
        "high": 2252.62,
        "low": 2239.38,
        "close": 2240.0,
        "quote_volume": 27024844.396017,
        "trades": 136775
      },
      {
        "open_time_utc": "2026-10-31T04:00+00:00",
        "open": 2240.0,
        "high": 2249.0,
        "low": 2237.0,
        "close": 2244.04,
        "quote_volume": 18054849.720969,
        "trades": 67796
      },
      {
        "open_time_utc": "2026-10-31T08:00+00:00",
        "open": 2244.04,
        "high": 2252.0,
        "low": 2238.57,
        "close": 2248.64,
        "quote_volume": 16392349.869846,
        "trades": 125335
      },
      {
        "open_time_utc": "2026-10-31T12:00+00:00",
        "open": 2248.64,
        "high": 2255.58,
        "low": 2244.73,
        "close": 2250.88,
        "quote_volume": 22105248.541817,
        "trades": 106488
      },
      {
        "open_time_utc": "2026-10-31T16:00+00:00",
        "open": 2250.89,
        "high": 2259.15,
        "low": 2246.53,
        "close": 2254.68,
        "quote_volume": 18501060.24587,
        "trades": 63815
      },
      {
        "open_time_utc": "2026-10-31T20:00+00:00",
        "open": 2254.69,
        "high": 2268.76,
        "low": 2251.36,
        "close": 2255.66,
        "quote_volume": 31830339.173727,
        "trades": 112286
      },
      {
        "open_time_utc": "2026-11-01T00:00+00:00",
        "open": 2255.65,
        "high": 2276.31,
        "low": 2254.6,
        "close": 2268.43,
        "quote_volume": 29822824.086142,
        "trades": 116912
      },
      {
        "open_time_utc": "2026-11-01T04:00+00:00",
        "open": 2268.43,
        "high": 2274.35,
        "low": 2264.9,
        "close": 2270.3,
        "quote_volume": 23008432.986487,
        "trades": 79544
      },
      {
        "open_time_utc": "2026-11-01T08:00+00:00",
        "open": 2270.3,
        "high": 2278.0,
        "low": 2266.88,
        "close": 2270.32,
        "quote_volume": 40512368.007148,
        "trades": 177942
      }
    ],
    "risks": [
      "4h RSI 偏热",
      "日线趋势未完全确认",
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "7d 趋势未确认",
      "External validation is degraded; this candidate is not a clean data sample.",
      "Paper mode allows degraded validation; candidate is excluded from clean-data samples."
    ],
    "data_quality_status": "DATA_WARNING",
    "data_quality_message": "DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_OK",
        "provider_asset_id": "ETHUSDT",
        "provider_symbol": "ETHUSDT",
        "price_usd": 2270.32,
        "pct_24h": 0.956,
        "volume_24h": 165930697.454532,
        "last_updated": null,
        "fetched_at_utc": "2026-11-01T12:05:15+00:00",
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
        "provider_asset_id": "ethereum",
        "provider_symbol": "ETH",
        "price_usd": 2268.37,
        "pct_24h": 1.03404,
        "volume_24h": 4514290115.0,
        "last_updated": "2026-11-01T12:04:53.000Z",
        "fetched_at_utc": "2026-11-01T12:05:15+00:00",
        "price_diff_pct": 0.0858909757214962,
        "pct_24h_diff": 0.07804000000000011,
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
        "provider_symbol": "ETH",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-11-01T12:05:15+00:00",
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
    "action": "REJECT",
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
    "rank": 5,
    "symbol": "BNBUSDT",
    "base_asset": "BNB",
    "price": 713.56,
    "score": 5.383462605875348,
    "setup": "趋势中，等回调入场",
    "verdict": "只观察",
    "entry_low": 705.5664999999999,
    "entry_high": 711.6567857142857,
    "stop_loss": 669.8,
    "take_profit_1": 786.2349285714284,
    "take_profit_2": 825.0465714285713,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 1.426,
    "pct_3d": -3.744671666756605,
    "pct_7d": -3.4934202518292157,
    "quote_volume_24h": 63173959.51654,
    "trades_24h": 470849,
    "high_low_range_24h": 1.9899434497101298,
    "rsi_1h": 74.16091954022987,
    "rsi_4h": 43.272495755517795,
    "ema20_4h": 713.8941990517919,
    "ema50_4h": 725.057011503843,
    "ema20_1d": 732.8650997811319,
    "ema50_1d": 732.0602740021583,
    "atr_4h": 7.612857142857162,
    "macd_hist_4h": 1.1075125736068099,
    "volume_ratio_24h": 0.39296182042492356,
    "support_level": 680.0,
    "recent_low_4h_18": 680.0,
    "recent_high_4h_36": 762.2,
    "distance_to_support_pct": 4.93529411764706,
    "binance_trade_url": "https://www.binance.com/en/trade/BNB_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABNBUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BNB",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BNB",
    "invalidation": "跌破 669.8 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-26T12:00+00:00",
        "open": 743.44,
        "high": 747.47,
        "low": 736.62,
        "close": 744.68,
        "quote_volume": 19070330.76164,
        "trades": 143880
      },
      {
        "open_time_utc": "2026-10-26T16:00+00:00",
        "open": 744.69,
        "high": 746.43,
        "low": 739.44,
        "close": 743.05,
        "quote_volume": 12329225.63196,
        "trades": 77343
      },
      {
        "open_time_utc": "2026-10-26T20:00+00:00",
        "open": 743.05,
        "high": 743.56,
        "low": 739.49,
        "close": 742.88,
        "quote_volume": 8347686.50553,
        "trades": 36948
      },
      {
        "open_time_utc": "2026-10-27T00:00+00:00",
        "open": 742.87,
        "high": 746.5,
        "low": 737.6,
        "close": 739.21,
        "quote_volume": 12118670.20701,
        "trades": 105734
      },
      {
        "open_time_utc": "2026-10-27T04:00+00:00",
        "open": 739.21,
        "high": 739.38,
        "low": 734.78,
        "close": 736.42,
        "quote_volume": 14658899.10363,
        "trades": 101110
      },
      {
        "open_time_utc": "2026-10-27T08:00+00:00",
        "open": 736.43,
        "high": 741.49,
        "low": 734.09,
        "close": 740.36,
        "quote_volume": 8965869.02075,
        "trades": 65461
      },
      {
        "open_time_utc": "2026-10-27T12:00+00:00",
        "open": 740.36,
        "high": 754.29,
        "low": 739.4,
        "close": 750.1,
        "quote_volume": 24421729.56775,
        "trades": 132365
      },
      {
        "open_time_utc": "2026-10-27T16:00+00:00",
        "open": 750.1,
        "high": 752.9,
        "low": 747.94,
        "close": 749.11,
        "quote_volume": 12377349.41972,
        "trades": 85755
      },
      {
        "open_time_utc": "2026-10-27T20:00+00:00",
        "open": 749.1,
        "high": 750.03,
        "low": 743.41,
        "close": 744.94,
        "quote_volume": 8784739.13956,
        "trades": 58467
      },
      {
        "open_time_utc": "2026-10-28T00:00+00:00",
        "open": 744.94,
        "high": 748.86,
        "low": 742.0,
        "close": 747.27,
        "quote_volume": 11654022.54055,
        "trades": 94168
      },
      {
        "open_time_utc": "2026-10-28T04:00+00:00",
        "open": 747.27,
        "high": 747.79,
        "low": 744.3,
        "close": 745.94,
        "quote_volume": 10077930.36478,
        "trades": 57370
      },
      {
        "open_time_utc": "2026-10-28T08:00+00:00",
        "open": 745.95,
        "high": 762.2,
        "low": 745.95,
        "close": 760.86,
        "quote_volume": 28436248.22156,
        "trades": 152722
      },
      {
        "open_time_utc": "2026-10-28T12:00+00:00",
        "open": 760.86,
        "high": 761.42,
        "low": 747.0,
        "close": 749.76,
        "quote_volume": 18662244.90007,
        "trades": 150051
      },
      {
        "open_time_utc": "2026-10-28T16:00+00:00",
        "open": 749.77,
        "high": 755.19,
        "low": 746.67,
        "close": 755.18,
        "quote_volume": 12676474.81692,
        "trades": 102426
      },
      {
        "open_time_utc": "2026-10-28T20:00+00:00",
        "open": 755.18,
        "high": 760.0,
        "low": 751.88,
        "close": 759.85,
        "quote_volume": 12988655.72701,
        "trades": 94912
      },
      {
        "open_time_utc": "2026-10-29T00:00+00:00",
        "open": 759.85,
        "high": 761.0,
        "low": 744.35,
        "close": 746.94,
        "quote_volume": 27639760.1776,
        "trades": 176473
      },
      {
        "open_time_utc": "2026-10-29T04:00+00:00",
        "open": 746.94,
        "high": 759.38,
        "low": 745.45,
        "close": 748.47,
        "quote_volume": 36160031.57051,
        "trades": 145467
      },
      {
        "open_time_utc": "2026-10-29T08:00+00:00",
        "open": 748.47,
        "high": 753.95,
        "low": 738.3,
        "close": 739.84,
        "quote_volume": 93716438.8912,
        "trades": 289840
      },
      {
        "open_time_utc": "2026-10-29T12:00+00:00",
        "open": 739.85,
        "high": 753.0,
        "low": 739.04,
        "close": 750.12,
        "quote_volume": 40646314.39787,
        "trades": 190491
      },
      {
        "open_time_utc": "2026-10-29T16:00+00:00",
        "open": 750.12,
        "high": 754.29,
        "low": 742.62,
        "close": 744.89,
        "quote_volume": 13653467.36651,
        "trades": 90936
      },
      {
        "open_time_utc": "2026-10-29T20:00+00:00",
        "open": 744.9,
        "high": 745.04,
        "low": 680.0,
        "close": 698.46,
        "quote_volume": 202209553.64128,
        "trades": 594946
      },
      {
        "open_time_utc": "2026-10-30T00:00+00:00",
        "open": 698.47,
        "high": 720.0,
        "low": 682.16,
        "close": 719.9,
        "quote_volume": 105095236.42307,
        "trades": 427804
      },
      {
        "open_time_utc": "2026-10-30T04:00+00:00",
        "open": 719.9,
        "high": 722.08,
        "low": 706.0,
        "close": 708.09,
        "quote_volume": 43468747.93818,
        "trades": 168432
      },
      {
        "open_time_utc": "2026-10-30T08:00+00:00",
        "open": 708.06,
        "high": 708.79,
        "low": 699.31,
        "close": 700.11,
        "quote_volume": 35359184.16239,
        "trades": 144404
      },
      {
        "open_time_utc": "2026-10-30T12:00+00:00",
        "open": 700.11,
        "high": 705.98,
        "low": 694.0,
        "close": 700.23,
        "quote_volume": 38916296.07286,
        "trades": 193774
      },
      {
        "open_time_utc": "2026-10-30T16:00+00:00",
        "open": 700.23,
        "high": 703.32,
        "low": 696.0,
        "close": 700.71,
        "quote_volume": 15454037.63122,
        "trades": 112488
      },
      {
        "open_time_utc": "2026-10-30T20:00+00:00",
        "open": 700.71,
        "high": 705.0,
        "low": 696.33,
        "close": 704.42,
        "quote_volume": 9721093.38498,
        "trades": 58575
      },
      {
        "open_time_utc": "2026-10-31T00:00+00:00",
        "open": 704.41,
        "high": 710.83,
        "low": 703.42,
        "close": 704.45,
        "quote_volume": 13693723.63451,
        "trades": 118747
      },
      {
        "open_time_utc": "2026-10-31T04:00+00:00",
        "open": 704.46,
        "high": 705.31,
        "low": 699.89,
        "close": 700.16,
        "quote_volume": 8454740.68632,
        "trades": 67804
      },
      {
        "open_time_utc": "2026-10-31T08:00+00:00",
        "open": 700.17,
        "high": 706.32,
        "low": 698.79,
        "close": 705.34,
        "quote_volume": 8222078.0209,
        "trades": 55873
      },
      {
        "open_time_utc": "2026-10-31T12:00+00:00",
        "open": 705.34,
        "high": 709.05,
        "low": 703.15,
        "close": 705.42,
        "quote_volume": 10991333.97467,
        "trades": 97013
      },
      {
        "open_time_utc": "2026-10-31T16:00+00:00",
        "open": 705.42,
        "high": 708.51,
        "low": 704.79,
        "close": 706.12,
        "quote_volume": 7021551.53717,
        "trades": 53760
      },
      {
        "open_time_utc": "2026-10-31T20:00+00:00",
        "open": 706.12,
        "high": 706.93,
        "low": 702.03,
        "close": 703.95,
        "quote_volume": 4474590.36069,
        "trades": 33873
      },
      {
        "open_time_utc": "2026-11-01T00:00+00:00",
        "open": 703.95,
        "high": 705.87,
        "low": 702.28,
        "close": 703.47,
        "quote_volume": 7206849.91109,
        "trades": 98874
      },
      {
        "open_time_utc": "2026-11-01T04:00+00:00",
        "open": 703.48,
        "high": 708.07,
        "low": 703.14,
        "close": 706.78,
        "quote_volume": 11193290.18778,
        "trades": 63537
      },
      {
        "open_time_utc": "2026-11-01T08:00+00:00",
        "open": 706.78,
        "high": 716.0,
        "low": 706.35,
        "close": 713.56,
        "quote_volume": 22275399.98066,
        "trades": 123554
      }
    ],
    "risks": [
      "日线趋势未完全确认",
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "7d 趋势未确认",
      "External validation is degraded; this candidate is not a clean data sample.",
      "Paper mode allows degraded validation; candidate is excluded from clean-data samples."
    ],
    "data_quality_status": "DATA_WARNING",
    "data_quality_message": "DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_OK",
        "provider_asset_id": "BNBUSDT",
        "provider_symbol": "BNBUSDT",
        "price_usd": 713.56,
        "pct_24h": 1.426,
        "volume_24h": 63173959.51654,
        "last_updated": null,
        "fetched_at_utc": "2026-11-01T12:05:15+00:00",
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
        "provider_symbol": "BNB",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-11-01T12:05:15+00:00",
        "price_diff_pct": null,
        "pct_24h_diff": null,
        "volume_note": "External provider data unavailable.",
        "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
        "blocking": false,
        "identity_status": "UNCONFIRMED",
        "issues": [
          {
            "provider": "CoinGecko",
            "code": "EXTERNAL_PROVIDER_RATE_LIMITED",
            "severity": "WARNING",
            "blocking": false,
            "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
            "context": {}
          }
        ]
      },
      {
        "provider": "CoinMarketCap",
        "status": "DATA_SKIPPED",
        "provider_asset_id": null,
        "provider_symbol": "BNB",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-11-01T12:05:15+00:00",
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
    "action": "REJECT",
    "data_quality_state": "DEGRADED",
    "data_quality_issues": [
      {
        "provider": "CoinGecko",
        "code": "EXTERNAL_PROVIDER_RATE_LIMITED",
        "severity": "WARNING",
        "blocking": false,
        "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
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
