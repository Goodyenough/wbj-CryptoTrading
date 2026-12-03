---
created: 2026-11-03 20:06:14 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: 0c9a2f801244
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-11-03 20:06:14 CST
- Run ID：`20261103_120503_214012df`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：0c9a2f801244
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-11-03T12:05:07.942000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-4.160370183314999; ETH 7d=-3.0655395667978813.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- UNIUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- PEPEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- TRXUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=tron&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=solana&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=zcash&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=near&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `UNI` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 7.1239 - 7.2106 | 6.7069 | 8.0880 | 8.5484 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 2 | `PEPE` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 4.7962424e-06 - 4.80437e-06 | 4.52115e-06 | 5.6516e-06 | 5.877664e-06 或跌破 4h 关键支撑 | 3.05-3.86 | 只观察 |
| 3 | `XRP` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 1.2580 - 1.2619 | 1.2170 | 1.3459 | 1.3998 或跌破 4h 关键支撑 | 2.00-3.25 | 只观察 |
| 4 | `ETH` | `REJECT` | 回踩支撑/4h EMA 附近 | 2,241.85 - 2,255.14 | 2,203.82 | 2,379.59 | 2,474.78 或跌破 4h 关键支撑 | 2.93-5.06 | 只观察 |
| 5 | `BTC` | `REJECT` | 回踩支撑/4h EMA 附近 | 76,541.66 - 76,861.69 | 75,243.05 | 81,561.15 | 84,823.59 或跌破 4h 关键支撑 | 3.33-5.57 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `UNI` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.13% | 0.16 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `PEPE` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.42% | 0.22 pts | EXTERNAL_IDENTITY_AMBIGUOUS, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `XRP` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.15% | 0.12 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `ETH` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.21% | 0.09 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `BTC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.22% | 0.08 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. UNI `UNIUSDT`

![UNIUSDT evidence chart](charts/0c9a2f801244_UNIUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +0.22%，7d +1.23%，4h RSI 52.95，24h 成交额 $41.4M。
- 交易失效条件：跌破 6.706865 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | UNIUSDT | 7.1890 | +0.22% | $41.4M | 0.00% | 0.00 pts | 2026-11-03T12:05:41+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | uniswap | 7.1800 | +0.06% | $455.1M | 0.13% | 0.16 pts | 2026-11-03T12:04:55.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-03T12:05:41+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 7.1890 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +0.22% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +1.23% | 判断短线趋势是否延续 |
| 4h EMA20 | 7.1097 | 判断短期趋势支撑 |
| 4h EMA50 | 7.0905 | 判断中期趋势支撑 |
| 1d EMA20 | 7.2247 | 判断日线趋势 |
| 1d EMA50 | 7.2130 | 判断日线趋势 |
| 4h RSI14 | 52.95 | 判断是否过热/过弱 |
| 4h ATR14 | 0.21436 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 6.8090 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 7.5210 | TP/压力参考 |
| 支撑位 | 7.1097 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `7.1097`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `7.1239 - 7.2106`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `6.7069`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `8.0880`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `8.5484`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-01T20:00+00:00 | 7.1210 | 7.2650 | 7.1000 | 7.2170 | $2.8M | 15314 |
| 2026-11-02T00:00+00:00 | 7.2170 | 7.3480 | 7.1600 | 7.3010 | $5.1M | 29067 |
| 2026-11-02T04:00+00:00 | 7.3000 | 7.3130 | 7.1330 | 7.1940 | $7.2M | 43077 |
| 2026-11-02T08:00+00:00 | 7.1930 | 7.3220 | 7.1320 | 7.1770 | $9.3M | 34946 |
| 2026-11-02T12:00+00:00 | 7.1780 | 7.3510 | 7.1640 | 7.2020 | $8.3M | 50185 |
| 2026-11-02T16:00+00:00 | 7.2030 | 7.2550 | 6.9660 | 7.0470 | $7.4M | 37279 |
| 2026-11-02T20:00+00:00 | 7.0450 | 7.1500 | 6.9910 | 7.0980 | $5.3M | 30957 |
| 2026-11-03T00:00+00:00 | 7.0980 | 7.1540 | 6.8090 | 6.9360 | $9.4M | 45243 |
| 2026-11-03T04:00+00:00 | 6.9360 | 7.1100 | 6.9040 | 7.0340 | $5.7M | 31781 |
| 2026-11-03T08:00+00:00 | 7.0340 | 7.2460 | 6.9960 | 7.1890 | $5.3M | 28862 |

### 2. PEPE `PEPEUSDT`

![PEPEUSDT evidence chart](charts/0c9a2f801244_PEPEUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -1.65%，7d +10.11%，4h RSI 36.46，24h 成交额 $45.1M。
- 交易失效条件：跌破 4.52115e-06 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | PEPEUSDT | 4.79e-06 | -1.65% | $45.1M | 0.00% | 0.00 pts | 2026-11-03T12:05:41+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | pepe | 4.77e-06 | -1.43% | $365.3M | 0.42% | 0.22 pts | 2026-11-03T12:04:55.000Z | EXTERNAL_IDENTITY_AMBIGUOUS | [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-03T12:05:41+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 4.79e-06 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -1.65% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +10.11% | 判断短线趋势是否延续 |
| 4h EMA20 | 4.8350075e-06 | 判断短期趋势支撑 |
| 4h EMA50 | 4.7866691e-06 | 判断中期趋势支撑 |
| 1d EMA20 | 4.5553721e-06 | 判断日线趋势 |
| 1d EMA50 | 4.2531997e-06 | 判断日线趋势 |
| 4h RSI14 | 36.46 | 判断是否过热/过弱 |
| 4h ATR14 | 1.4857143e-07 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 4.59e-06 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 5.68e-06 | TP/压力参考 |
| 支撑位 | 4.7866691e-06 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `4.7866691e-06`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `4.7962424e-06 - 4.80437e-06`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `4.52115e-06`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `5.6516e-06`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `5.877664e-06`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-01T20:00+00:00 | 4.9e-06 | 4.94e-06 | 4.82e-06 | 4.88e-06 | $2.7M | 15480 |
| 2026-11-02T00:00+00:00 | 4.89e-06 | 5e-06 | 4.86e-06 | 4.92e-06 | $6.0M | 25602 |
| 2026-11-02T04:00+00:00 | 4.92e-06 | 4.95e-06 | 4.77e-06 | 4.82e-06 | $7.1M | 24512 |
| 2026-11-02T08:00+00:00 | 4.81e-06 | 4.91e-06 | 4.81e-06 | 4.85e-06 | $5.6M | 20644 |
| 2026-11-02T12:00+00:00 | 4.85e-06 | 4.89e-06 | 4.65e-06 | 4.68e-06 | $11.2M | 39696 |
| 2026-11-02T16:00+00:00 | 4.68e-06 | 4.74e-06 | 4.59e-06 | 4.73e-06 | $11.4M | 33289 |
| 2026-11-02T20:00+00:00 | 4.73e-06 | 4.81e-06 | 4.69e-06 | 4.78e-06 | $6.1M | 17857 |
| 2026-11-03T00:00+00:00 | 4.78e-06 | 4.86e-06 | 4.66e-06 | 4.7e-06 | $6.7M | 23326 |
| 2026-11-03T04:00+00:00 | 4.69e-06 | 4.76e-06 | 4.67e-06 | 4.69e-06 | $4.7M | 19712 |
| 2026-11-03T08:00+00:00 | 4.69e-06 | 4.84e-06 | 4.66e-06 | 4.79e-06 | $5.1M | 17036 |

### 3. XRP `XRPUSDT`

![XRPUSDT evidence chart](charts/0c9a2f801244_XRPUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +0.62%，7d -4.28%，4h RSI 57.96，24h 成交额 $91.1M。
- 交易失效条件：跌破 1.2169675 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/XRP_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AXRPUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=XRP)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=XRP)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | XRPUSDT | 1.2581 | +0.62% | $91.1M | 0.00% | 0.00 pts | 2026-11-03T12:05:41+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ripple | 1.2600 | +0.50% | $1.37B | 0.15% | 0.12 pts | 2026-11-03T12:04:55.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-03T12:05:41+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1.2581 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +0.62% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -4.28% | 判断短线趋势是否延续 |
| 4h EMA20 | 1.2555 | 判断短期趋势支撑 |
| 4h EMA50 | 1.2700 | 判断中期趋势支撑 |
| 1d EMA20 | 1.3056 | 判断日线趋势 |
| 1d EMA50 | 1.3402 | 判断日线趋势 |
| 4h RSI14 | 57.96 | 判断是否过热/过弱 |
| 4h ATR14 | 0.01290 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 1.2355 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1.3442 | TP/压力参考 |
| 支撑位 | 1.2555 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `1.2555`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `1.2580 - 1.2619`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1.2170`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1.3459`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1.3998`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-01T20:00+00:00 | 1.2466 | 1.2536 | 1.2429 | 1.2507 | $9.3M | 29507 |
| 2026-11-02T00:00+00:00 | 1.2508 | 1.2646 | 1.2423 | 1.2616 | $14.9M | 54454 |
| 2026-11-02T04:00+00:00 | 1.2617 | 1.2627 | 1.2474 | 1.2505 | $14.1M | 51194 |
| 2026-11-02T08:00+00:00 | 1.2506 | 1.2567 | 1.2473 | 1.2508 | $9.1M | 35562 |
| 2026-11-02T12:00+00:00 | 1.2508 | 1.2640 | 1.2449 | 1.2492 | $16.1M | 85587 |
| 2026-11-02T16:00+00:00 | 1.2491 | 1.2535 | 1.2355 | 1.2507 | $25.5M | 78216 |
| 2026-11-02T20:00+00:00 | 1.2508 | 1.2555 | 1.2449 | 1.2502 | $14.6M | 52796 |
| 2026-11-03T00:00+00:00 | 1.2502 | 1.2559 | 1.2453 | 1.2518 | $12.0M | 38438 |
| 2026-11-03T04:00+00:00 | 1.2518 | 1.2585 | 1.2475 | 1.2537 | $12.5M | 38287 |
| 2026-11-03T08:00+00:00 | 1.2538 | 1.2627 | 1.2500 | 1.2581 | $10.6M | 37398 |

### 4. ETH `ETHUSDT`

![ETHUSDT evidence chart](charts/0c9a2f801244_ETHUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -0.87%，7d -2.92%，4h RSI 49.53，24h 成交额 $383.2M。
- 交易失效条件：跌破 2203.8193 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/ETH_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=ETH)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=ETH)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | ETHUSDT | 2,267.14 | -0.87% | $383.2M | 0.00% | 0.00 pts | 2026-11-03T12:05:41+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ethereum | 2,262.41 | -0.96% | $9.11B | 0.21% | 0.09 pts | 2026-11-03T12:04:55.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-03T12:05:41+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 2,267.14 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -0.87% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -2.92% | 判断短线趋势是否延续 |
| 4h EMA20 | 2,268.91 | 判断短期趋势支撑 |
| 4h EMA50 | 2,293.13 | 判断中期趋势支撑 |
| 1d EMA20 | 2,359.14 | 判断日线趋势 |
| 1d EMA50 | 2,416.13 | 判断日线趋势 |
| 4h RSI14 | 49.53 | 判断是否过热/过弱 |
| 4h ATR14 | 25.3757 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 2,237.38 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 2,391.55 | TP/压力参考 |
| 支撑位 | 2,237.38 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `2,237.38`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `2,241.85 - 2,255.14`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `2,203.82`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `2,379.59`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `2,474.78`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-01T20:00+00:00 | 2,259.31 | 2,277.81 | 2,247.84 | 2,275.31 | $41.3M | 157018 |
| 2026-11-02T00:00+00:00 | 2,275.30 | 2,317.84 | 2,268.47 | 2,309.25 | $142.9M | 441288 |
| 2026-11-02T04:00+00:00 | 2,309.26 | 2,311.00 | 2,278.50 | 2,284.62 | $92.8M | 187648 |
| 2026-11-02T08:00+00:00 | 2,284.61 | 2,304.43 | 2,282.63 | 2,286.62 | $110.7M | 249466 |
| 2026-11-02T12:00+00:00 | 2,286.62 | 2,304.72 | 2,264.40 | 2,273.41 | $112.8M | 446294 |
| 2026-11-02T16:00+00:00 | 2,273.40 | 2,278.08 | 2,237.38 | 2,254.18 | $78.6M | 418374 |
| 2026-11-02T20:00+00:00 | 2,254.17 | 2,261.67 | 2,245.24 | 2,253.29 | $38.5M | 208068 |
| 2026-11-03T00:00+00:00 | 2,253.30 | 2,264.66 | 2,244.70 | 2,253.49 | $35.2M | 194008 |
| 2026-11-03T04:00+00:00 | 2,253.49 | 2,265.44 | 2,241.15 | 2,258.64 | $73.6M | 222347 |
| 2026-11-03T08:00+00:00 | 2,258.65 | 2,275.00 | 2,250.68 | 2,267.14 | $43.8M | 202424 |

### 5. BTC `BTCUSDT`

![BTCUSDT evidence chart](charts/0c9a2f801244_BTCUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -1.03%，7d -4.05%，4h RSI 40.35，24h 成交额 $1.12B。
- 交易失效条件：跌破 75243.047 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/BTC_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=BTC)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=BTC)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | BTCUSDT | 77,108.37 | -1.03% | $1.12B | 0.00% | 0.00 pts | 2026-11-03T12:05:41+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | bitcoin | 76,939.00 | -1.11% | $27.27B | 0.22% | 0.08 pts | 2026-11-03T12:04:55.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-03T12:05:41+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 77,108.37 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -1.03% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -4.05% | 判断短线趋势是否延续 |
| 4h EMA20 | 77,681.32 | 判断短期趋势支撑 |
| 4h EMA50 | 78,674.08 | 判断中期趋势支撑 |
| 1d EMA20 | 80,141.40 | 判断日线趋势 |
| 1d EMA50 | 80,256.67 | 判断日线趋势 |
| 4h RSI14 | 40.35 | 判断是否过热/过弱 |
| 4h ATR14 | 675.45 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 76,388.88 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 81,971.00 | TP/压力参考 |
| 支撑位 | 76,388.88 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `76,388.88`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `76,541.66 - 76,861.69`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `75,243.05`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `81,561.15`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `84,823.59`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-01T20:00+00:00 | 77,799.29 | 78,422.23 | 77,620.00 | 78,354.00 | $81.6M | 232257 |
| 2026-11-02T00:00+00:00 | 78,354.01 | 78,878.01 | 78,044.11 | 78,634.01 | $142.9M | 398878 |
| 2026-11-02T04:00+00:00 | 78,634.01 | 78,723.76 | 77,926.70 | 78,113.85 | $103.7M | 268258 |
| 2026-11-02T08:00+00:00 | 78,113.85 | 78,405.66 | 77,788.07 | 77,894.16 | $150.7M | 285376 |
| 2026-11-02T12:00+00:00 | 77,894.17 | 78,254.17 | 77,298.28 | 77,519.24 | $272.4M | 947059 |
| 2026-11-02T16:00+00:00 | 77,519.25 | 77,685.74 | 76,705.00 | 77,096.29 | $195.4M | 743665 |
| 2026-11-02T20:00+00:00 | 77,096.28 | 77,220.00 | 76,714.76 | 76,816.00 | $118.1M | 426195 |
| 2026-11-03T00:00+00:00 | 76,816.01 | 77,314.01 | 76,541.60 | 76,937.05 | $242.0M | 517956 |
| 2026-11-03T04:00+00:00 | 76,937.06 | 77,156.01 | 76,388.88 | 76,829.55 | $159.9M | 350761 |
| 2026-11-03T08:00+00:00 | 76,829.56 | 77,279.07 | 76,512.00 | 77,108.37 | $129.5M | 335434 |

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
    "price": 7.189,
    "score": 38.32112179344739,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 7.123941274802674,
    "entry_high": 7.210566999999999,
    "stop_loss": 6.706865,
    "take_profit_1": 8.08803241220401,
    "take_profit_2": 8.548421549605347,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0000000000000018,
    "pct_24h": 0.223,
    "pct_3d": 2.6706655241359734,
    "pct_7d": 1.2250070402703317,
    "quote_volume_24h": 41411932.54357,
    "trades_24h": 224597,
    "high_low_range_24h": 7.960052871199874,
    "rsi_1h": 54.364471669219014,
    "rsi_4h": 52.945454545454545,
    "ema20_4h": 7.109721831140393,
    "ema50_4h": 7.090487633904257,
    "ema20_1d": 7.2246617745326125,
    "ema50_1d": 7.212967959451651,
    "atr_4h": 0.214357142857143,
    "macd_hist_4h": -0.013325720830100814,
    "volume_ratio_24h": 0.8292022596391853,
    "support_level": 7.109721831140393,
    "recent_low_4h_18": 6.809,
    "recent_high_4h_36": 7.521,
    "distance_to_support_pct": 1.1150670974547916,
    "binance_trade_url": "https://www.binance.com/en/trade/UNI_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AUNIUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=UNI",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=UNI",
    "invalidation": "跌破 6.706865 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-01T12:00+00:00",
        "open": 7.217,
        "high": 7.4,
        "low": 7.17,
        "close": 7.255,
        "quote_volume": 10727608.27525,
        "trades": 47518
      },
      {
        "open_time_utc": "2026-11-01T16:00+00:00",
        "open": 7.256,
        "high": 7.261,
        "low": 7.06,
        "close": 7.119,
        "quote_volume": 5317374.73955,
        "trades": 26787
      },
      {
        "open_time_utc": "2026-11-01T20:00+00:00",
        "open": 7.121,
        "high": 7.265,
        "low": 7.1,
        "close": 7.217,
        "quote_volume": 2759946.42099,
        "trades": 15314
      },
      {
        "open_time_utc": "2026-11-02T00:00+00:00",
        "open": 7.217,
        "high": 7.348,
        "low": 7.16,
        "close": 7.301,
        "quote_volume": 5143719.31113,
        "trades": 29067
      },
      {
        "open_time_utc": "2026-11-02T04:00+00:00",
        "open": 7.3,
        "high": 7.313,
        "low": 7.133,
        "close": 7.194,
        "quote_volume": 7158903.09889,
        "trades": 43077
      },
      {
        "open_time_utc": "2026-11-02T08:00+00:00",
        "open": 7.193,
        "high": 7.322,
        "low": 7.132,
        "close": 7.177,
        "quote_volume": 9305389.07975,
        "trades": 34946
      },
      {
        "open_time_utc": "2026-11-02T12:00+00:00",
        "open": 7.178,
        "high": 7.351,
        "low": 7.164,
        "close": 7.202,
        "quote_volume": 8260849.95196,
        "trades": 50185
      },
      {
        "open_time_utc": "2026-11-02T16:00+00:00",
        "open": 7.203,
        "high": 7.255,
        "low": 6.966,
        "close": 7.047,
        "quote_volume": 7438829.0864,
        "trades": 37279
      },
      {
        "open_time_utc": "2026-11-02T20:00+00:00",
        "open": 7.045,
        "high": 7.15,
        "low": 6.991,
        "close": 7.098,
        "quote_volume": 5274368.09759,
        "trades": 30957
      },
      {
        "open_time_utc": "2026-11-03T00:00+00:00",
        "open": 7.098,
        "high": 7.154,
        "low": 6.809,
        "close": 6.936,
        "quote_volume": 9367789.41517,
        "trades": 45243
      },
      {
        "open_time_utc": "2026-11-03T04:00+00:00",
        "open": 6.936,
        "high": 7.11,
        "low": 6.904,
        "close": 7.034,
        "quote_volume": 5723576.42979,
        "trades": 31781
      },
      {
        "open_time_utc": "2026-11-03T08:00+00:00",
        "open": 7.034,
        "high": 7.246,
        "low": 6.996,
        "close": 7.189,
        "quote_volume": 5303545.06332,
        "trades": 28862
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
        "price_usd": 7.189,
        "pct_24h": 0.223,
        "volume_24h": 41411932.54357,
        "last_updated": null,
        "fetched_at_utc": "2026-11-03T12:05:41+00:00",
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
        "price_usd": 7.18,
        "pct_24h": 0.05958,
        "volume_24h": 455082681.0,
        "last_updated": "2026-11-03T12:04:55.000Z",
        "fetched_at_utc": "2026-11-03T12:05:41+00:00",
        "price_diff_pct": 0.1251912644317755,
        "pct_24h_diff": 0.16342,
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
        "fetched_at_utc": "2026-11-03T12:05:41+00:00",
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
    "price": 4.79e-06,
    "score": 22.08323670097616,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 4.7962424036390225e-06,
    "entry_high": 4.80437e-06,
    "stop_loss": 4.52115e-06,
    "take_profit_1": 5.651599999999999e-06,
    "take_profit_2": 5.8776639999999995e-06,
    "risk_reward_1": 3.049524934899679,
    "risk_reward_2": 3.859336784059891,
    "pct_24h": -1.649,
    "pct_3d": -5.148514851485153,
    "pct_7d": 10.114942528735638,
    "quote_volume_24h": 45140784.90037969,
    "trades_24h": 151245,
    "high_low_range_24h": 6.5359477124183,
    "rsi_1h": 52.17391304347824,
    "rsi_4h": 36.45833333333335,
    "ema20_4h": 4.8350074757164785e-06,
    "ema50_4h": 4.7866690655080065e-06,
    "ema20_1d": 4.55537211820154e-06,
    "ema50_1d": 4.253199688868904e-06,
    "atr_4h": 1.4857142857142865e-07,
    "macd_hist_4h": -2.6661215732039525e-08,
    "volume_ratio_24h": 0.41310693591070796,
    "support_level": 4.7866690655080065e-06,
    "recent_low_4h_18": 4.59e-06,
    "recent_high_4h_36": 5.68e-06,
    "distance_to_support_pct": 0.0695877330646466,
    "binance_trade_url": "https://www.binance.com/en/trade/PEPE_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=PEPE",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=PEPE",
    "invalidation": "跌破 4.52115e-06 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-01T12:00+00:00",
        "open": 4.92e-06,
        "high": 4.95e-06,
        "low": 4.8e-06,
        "close": 4.82e-06,
        "quote_volume": 9568936.31375322,
        "trades": 41446
      },
      {
        "open_time_utc": "2026-11-01T16:00+00:00",
        "open": 4.81e-06,
        "high": 4.92e-06,
        "low": 4.81e-06,
        "close": 4.9e-06,
        "quote_volume": 3037646.66152763,
        "trades": 16271
      },
      {
        "open_time_utc": "2026-11-01T20:00+00:00",
        "open": 4.9e-06,
        "high": 4.94e-06,
        "low": 4.82e-06,
        "close": 4.88e-06,
        "quote_volume": 2706908.59224081,
        "trades": 15480
      },
      {
        "open_time_utc": "2026-11-02T00:00+00:00",
        "open": 4.89e-06,
        "high": 5e-06,
        "low": 4.86e-06,
        "close": 4.92e-06,
        "quote_volume": 6007929.58499202,
        "trades": 25602
      },
      {
        "open_time_utc": "2026-11-02T04:00+00:00",
        "open": 4.92e-06,
        "high": 4.95e-06,
        "low": 4.77e-06,
        "close": 4.82e-06,
        "quote_volume": 7123569.14970179,
        "trades": 24512
      },
      {
        "open_time_utc": "2026-11-02T08:00+00:00",
        "open": 4.81e-06,
        "high": 4.91e-06,
        "low": 4.81e-06,
        "close": 4.85e-06,
        "quote_volume": 5649922.30173465,
        "trades": 20644
      },
      {
        "open_time_utc": "2026-11-02T12:00+00:00",
        "open": 4.85e-06,
        "high": 4.89e-06,
        "low": 4.65e-06,
        "close": 4.68e-06,
        "quote_volume": 11155641.87142435,
        "trades": 39696
      },
      {
        "open_time_utc": "2026-11-02T16:00+00:00",
        "open": 4.68e-06,
        "high": 4.74e-06,
        "low": 4.59e-06,
        "close": 4.73e-06,
        "quote_volume": 11381273.80002227,
        "trades": 33289
      },
      {
        "open_time_utc": "2026-11-02T20:00+00:00",
        "open": 4.73e-06,
        "high": 4.81e-06,
        "low": 4.69e-06,
        "close": 4.78e-06,
        "quote_volume": 6056135.39376708,
        "trades": 17857
      },
      {
        "open_time_utc": "2026-11-03T00:00+00:00",
        "open": 4.78e-06,
        "high": 4.86e-06,
        "low": 4.66e-06,
        "close": 4.7e-06,
        "quote_volume": 6673947.13223787,
        "trades": 23326
      },
      {
        "open_time_utc": "2026-11-03T04:00+00:00",
        "open": 4.69e-06,
        "high": 4.76e-06,
        "low": 4.67e-06,
        "close": 4.69e-06,
        "quote_volume": 4685724.474886,
        "trades": 19712
      },
      {
        "open_time_utc": "2026-11-03T08:00+00:00",
        "open": 4.69e-06,
        "high": 4.84e-06,
        "low": 4.66e-06,
        "close": 4.79e-06,
        "quote_volume": 5094372.68563309,
        "trades": 17036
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
        "price_usd": 4.79e-06,
        "pct_24h": -1.649,
        "volume_24h": 45140784.90037969,
        "last_updated": null,
        "fetched_at_utc": "2026-11-03T12:05:41+00:00",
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
        "price_usd": 4.77e-06,
        "pct_24h": -1.4255,
        "volume_24h": 365316834.0,
        "last_updated": "2026-11-03T12:04:55.000Z",
        "fetched_at_utc": "2026-11-03T12:05:41+00:00",
        "price_diff_pct": 0.41753653444676014,
        "pct_24h_diff": 0.22350000000000003,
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
        "fetched_at_utc": "2026-11-03T12:05:41+00:00",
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
    "symbol": "XRPUSDT",
    "base_asset": "XRP",
    "price": 1.2581,
    "score": 21.936993912498465,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 1.2580256023799865,
    "entry_high": 1.2618743,
    "stop_loss": 1.2169675,
    "take_profit_1": 1.3459148535699796,
    "take_profit_2": 1.3997514477127788,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.2525249875775564,
    "pct_24h": 0.616,
    "pct_3d": 0.6480000000000041,
    "pct_7d": -4.283323189287891,
    "quote_volume_24h": 91112212.90072,
    "trades_24h": 330955,
    "high_low_range_24h": 2.306758397409947,
    "rsi_1h": 60.474308300395556,
    "rsi_4h": 57.95677799607076,
    "ema20_4h": 1.2555145732335196,
    "ema50_4h": 1.270036667853999,
    "ema20_1d": 1.3055959664812173,
    "ema50_1d": 1.3401875539954144,
    "atr_4h": 0.012900000000000007,
    "macd_hist_4h": 0.002364142721163043,
    "volume_ratio_24h": 0.8995400898602811,
    "support_level": 1.2555145732335196,
    "recent_low_4h_18": 1.2355,
    "recent_high_4h_36": 1.3442,
    "distance_to_support_pct": 0.20592566757882125,
    "binance_trade_url": "https://www.binance.com/en/trade/XRP_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AXRPUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=XRP",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=XRP",
    "invalidation": "跌破 1.2169675 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-28T12:00+00:00",
        "open": 1.3249,
        "high": 1.3251,
        "low": 1.3096,
        "close": 1.3118,
        "quote_volume": 17278914.67702,
        "trades": 89293
      },
      {
        "open_time_utc": "2026-10-28T16:00+00:00",
        "open": 1.3118,
        "high": 1.3361,
        "low": 1.3078,
        "close": 1.3356,
        "quote_volume": 24981863.7299,
        "trades": 122036
      },
      {
        "open_time_utc": "2026-10-28T20:00+00:00",
        "open": 1.3356,
        "high": 1.3442,
        "low": 1.3246,
        "close": 1.326,
        "quote_volume": 13562558.59411,
        "trades": 71345
      },
      {
        "open_time_utc": "2026-10-29T00:00+00:00",
        "open": 1.326,
        "high": 1.3269,
        "low": 1.2886,
        "close": 1.2901,
        "quote_volume": 23334542.33834,
        "trades": 102234
      },
      {
        "open_time_utc": "2026-10-29T04:00+00:00",
        "open": 1.2901,
        "high": 1.3047,
        "low": 1.2867,
        "close": 1.2888,
        "quote_volume": 15255986.32886,
        "trades": 56926
      },
      {
        "open_time_utc": "2026-10-29T08:00+00:00",
        "open": 1.2887,
        "high": 1.297,
        "low": 1.2875,
        "close": 1.2915,
        "quote_volume": 17550973.11696,
        "trades": 66295
      },
      {
        "open_time_utc": "2026-10-29T12:00+00:00",
        "open": 1.2915,
        "high": 1.3127,
        "low": 1.2857,
        "close": 1.3102,
        "quote_volume": 21946493.35953,
        "trades": 116276
      },
      {
        "open_time_utc": "2026-10-29T16:00+00:00",
        "open": 1.3103,
        "high": 1.3182,
        "low": 1.279,
        "close": 1.2823,
        "quote_volume": 25275754.38352,
        "trades": 94808
      },
      {
        "open_time_utc": "2026-10-29T20:00+00:00",
        "open": 1.2824,
        "high": 1.283,
        "low": 1.2233,
        "close": 1.2377,
        "quote_volume": 103713508.77806,
        "trades": 357993
      },
      {
        "open_time_utc": "2026-10-30T00:00+00:00",
        "open": 1.2376,
        "high": 1.2493,
        "low": 1.2002,
        "close": 1.2473,
        "quote_volume": 62212953.75073,
        "trades": 240787
      },
      {
        "open_time_utc": "2026-10-30T04:00+00:00",
        "open": 1.2473,
        "high": 1.2739,
        "low": 1.2425,
        "close": 1.2514,
        "quote_volume": 23528166.35097,
        "trades": 95480
      },
      {
        "open_time_utc": "2026-10-30T08:00+00:00",
        "open": 1.2514,
        "high": 1.2634,
        "low": 1.2444,
        "close": 1.2467,
        "quote_volume": 20509892.7181,
        "trades": 86349
      },
      {
        "open_time_utc": "2026-10-30T12:00+00:00",
        "open": 1.2468,
        "high": 1.2628,
        "low": 1.2291,
        "close": 1.255,
        "quote_volume": 19848474.62592,
        "trades": 129546
      },
      {
        "open_time_utc": "2026-10-30T16:00+00:00",
        "open": 1.2551,
        "high": 1.2552,
        "low": 1.2339,
        "close": 1.2509,
        "quote_volume": 11741708.1835,
        "trades": 124790
      },
      {
        "open_time_utc": "2026-10-30T20:00+00:00",
        "open": 1.2508,
        "high": 1.2572,
        "low": 1.2476,
        "close": 1.2567,
        "quote_volume": 7977841.94462,
        "trades": 51493
      },
      {
        "open_time_utc": "2026-10-31T00:00+00:00",
        "open": 1.2566,
        "high": 1.2623,
        "low": 1.2503,
        "close": 1.2505,
        "quote_volume": 4643182.04333,
        "trades": 32082
      },
      {
        "open_time_utc": "2026-10-31T04:00+00:00",
        "open": 1.2505,
        "high": 1.2517,
        "low": 1.2424,
        "close": 1.2467,
        "quote_volume": 7795544.28486,
        "trades": 30760
      },
      {
        "open_time_utc": "2026-10-31T08:00+00:00",
        "open": 1.2466,
        "high": 1.2513,
        "low": 1.244,
        "close": 1.2498,
        "quote_volume": 4572459.99576,
        "trades": 26459
      },
      {
        "open_time_utc": "2026-10-31T12:00+00:00",
        "open": 1.2498,
        "high": 1.2542,
        "low": 1.2464,
        "close": 1.253,
        "quote_volume": 3840137.74121,
        "trades": 21558
      },
      {
        "open_time_utc": "2026-10-31T16:00+00:00",
        "open": 1.253,
        "high": 1.2571,
        "low": 1.2518,
        "close": 1.2522,
        "quote_volume": 3760117.06378,
        "trades": 22691
      },
      {
        "open_time_utc": "2026-10-31T20:00+00:00",
        "open": 1.2523,
        "high": 1.2564,
        "low": 1.248,
        "close": 1.2519,
        "quote_volume": 3152030.9934,
        "trades": 18351
      },
      {
        "open_time_utc": "2026-11-01T00:00+00:00",
        "open": 1.2519,
        "high": 1.2577,
        "low": 1.2478,
        "close": 1.25,
        "quote_volume": 4625140.35171,
        "trades": 24712
      },
      {
        "open_time_utc": "2026-11-01T04:00+00:00",
        "open": 1.25,
        "high": 1.2569,
        "low": 1.2482,
        "close": 1.2543,
        "quote_volume": 4343971.6149,
        "trades": 23059
      },
      {
        "open_time_utc": "2026-11-01T08:00+00:00",
        "open": 1.2543,
        "high": 1.26,
        "low": 1.2483,
        "close": 1.2549,
        "quote_volume": 8720229.59503,
        "trades": 32574
      },
      {
        "open_time_utc": "2026-11-01T12:00+00:00",
        "open": 1.2549,
        "high": 1.2557,
        "low": 1.246,
        "close": 1.2499,
        "quote_volume": 6087966.0921,
        "trades": 36511
      },
      {
        "open_time_utc": "2026-11-01T16:00+00:00",
        "open": 1.25,
        "high": 1.2537,
        "low": 1.2429,
        "close": 1.2467,
        "quote_volume": 4514018.43062,
        "trades": 24337
      },
      {
        "open_time_utc": "2026-11-01T20:00+00:00",
        "open": 1.2466,
        "high": 1.2536,
        "low": 1.2429,
        "close": 1.2507,
        "quote_volume": 9306839.53963,
        "trades": 29507
      },
      {
        "open_time_utc": "2026-11-02T00:00+00:00",
        "open": 1.2508,
        "high": 1.2646,
        "low": 1.2423,
        "close": 1.2616,
        "quote_volume": 14935083.88715,
        "trades": 54454
      },
      {
        "open_time_utc": "2026-11-02T04:00+00:00",
        "open": 1.2617,
        "high": 1.2627,
        "low": 1.2474,
        "close": 1.2505,
        "quote_volume": 14075292.08529,
        "trades": 51194
      },
      {
        "open_time_utc": "2026-11-02T08:00+00:00",
        "open": 1.2506,
        "high": 1.2567,
        "low": 1.2473,
        "close": 1.2508,
        "quote_volume": 9059708.14555,
        "trades": 35562
      },
      {
        "open_time_utc": "2026-11-02T12:00+00:00",
        "open": 1.2508,
        "high": 1.264,
        "low": 1.2449,
        "close": 1.2492,
        "quote_volume": 16111963.77214,
        "trades": 85587
      },
      {
        "open_time_utc": "2026-11-02T16:00+00:00",
        "open": 1.2491,
        "high": 1.2535,
        "low": 1.2355,
        "close": 1.2507,
        "quote_volume": 25494082.92867,
        "trades": 78216
      },
      {
        "open_time_utc": "2026-11-02T20:00+00:00",
        "open": 1.2508,
        "high": 1.2555,
        "low": 1.2449,
        "close": 1.2502,
        "quote_volume": 14622641.49999,
        "trades": 52796
      },
      {
        "open_time_utc": "2026-11-03T00:00+00:00",
        "open": 1.2502,
        "high": 1.2559,
        "low": 1.2453,
        "close": 1.2518,
        "quote_volume": 11985538.52756,
        "trades": 38438
      },
      {
        "open_time_utc": "2026-11-03T04:00+00:00",
        "open": 1.2518,
        "high": 1.2585,
        "low": 1.2475,
        "close": 1.2537,
        "quote_volume": 12460925.62923,
        "trades": 38287
      },
      {
        "open_time_utc": "2026-11-03T08:00+00:00",
        "open": 1.2538,
        "high": 1.2627,
        "low": 1.25,
        "close": 1.2581,
        "quote_volume": 10569646.69991,
        "trades": 37398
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
        "provider_asset_id": "XRPUSDT",
        "provider_symbol": "XRPUSDT",
        "price_usd": 1.2581,
        "pct_24h": 0.616,
        "volume_24h": 91112212.90072,
        "last_updated": null,
        "fetched_at_utc": "2026-11-03T12:05:41+00:00",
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
        "provider_asset_id": "ripple",
        "provider_symbol": "XRP",
        "price_usd": 1.26,
        "pct_24h": 0.50072,
        "volume_24h": 1371804253.0,
        "last_updated": "2026-11-03T12:04:55.000Z",
        "fetched_at_utc": "2026-11-03T12:05:41+00:00",
        "price_diff_pct": 0.15102138144821659,
        "pct_24h_diff": 0.11527999999999994,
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
        "provider_symbol": "XRP",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-11-03T12:05:41+00:00",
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
    "rank": 4,
    "symbol": "ETHUSDT",
    "base_asset": "ETH",
    "price": 2267.14,
    "score": 17.478530785132023,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 2241.85476,
    "entry_high": 2255.143,
    "stop_loss": 2203.8193,
    "take_profit_1": 2379.59225,
    "take_profit_2": 2474.7759400000004,
    "risk_reward_1": 2.934077938960037,
    "risk_reward_2": 5.064440176026731,
    "pct_24h": -0.869,
    "pct_3d": 0.6276076342654147,
    "pct_7d": -2.9153570113308325,
    "quote_volume_24h": 383193329.511496,
    "trades_24h": 1690733,
    "high_low_range_24h": 3.0097703563989775,
    "rsi_1h": 56.55884995507618,
    "rsi_4h": 49.52806029121242,
    "ema20_4h": 2268.9138592650825,
    "ema50_4h": 2293.133419904501,
    "ema20_1d": 2359.1360312443358,
    "ema50_1d": 2416.1268986803134,
    "atr_4h": 25.375714285714235,
    "macd_hist_4h": 1.3085761489238195,
    "volume_ratio_24h": 0.6715788691537886,
    "support_level": 2237.38,
    "recent_low_4h_18": 2237.38,
    "recent_high_4h_36": 2391.55,
    "distance_to_support_pct": 1.3301272023527488,
    "binance_trade_url": "https://www.binance.com/en/trade/ETH_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ETH",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ETH",
    "invalidation": "跌破 2203.8193 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-01T12:00+00:00",
        "open": 2270.32,
        "high": 2273.22,
        "low": 2255.31,
        "close": 2266.97,
        "quote_volume": 40633725.394654,
        "trades": 170917
      },
      {
        "open_time_utc": "2026-11-01T16:00+00:00",
        "open": 2266.97,
        "high": 2271.77,
        "low": 2254.65,
        "close": 2259.3,
        "quote_volume": 29145463.569102,
        "trades": 98013
      },
      {
        "open_time_utc": "2026-11-01T20:00+00:00",
        "open": 2259.31,
        "high": 2277.81,
        "low": 2247.84,
        "close": 2275.31,
        "quote_volume": 41289446.675676,
        "trades": 157018
      },
      {
        "open_time_utc": "2026-11-02T00:00+00:00",
        "open": 2275.3,
        "high": 2317.84,
        "low": 2268.47,
        "close": 2309.25,
        "quote_volume": 142911978.706252,
        "trades": 441288
      },
      {
        "open_time_utc": "2026-11-02T04:00+00:00",
        "open": 2309.26,
        "high": 2311.0,
        "low": 2278.5,
        "close": 2284.62,
        "quote_volume": 92782421.221225,
        "trades": 187648
      },
      {
        "open_time_utc": "2026-11-02T08:00+00:00",
        "open": 2284.61,
        "high": 2304.43,
        "low": 2282.63,
        "close": 2286.62,
        "quote_volume": 110720781.549245,
        "trades": 249466
      },
      {
        "open_time_utc": "2026-11-02T12:00+00:00",
        "open": 2286.62,
        "high": 2304.72,
        "low": 2264.4,
        "close": 2273.41,
        "quote_volume": 112795485.146162,
        "trades": 446294
      },
      {
        "open_time_utc": "2026-11-02T16:00+00:00",
        "open": 2273.4,
        "high": 2278.08,
        "low": 2237.38,
        "close": 2254.18,
        "quote_volume": 78573233.41041,
        "trades": 418374
      },
      {
        "open_time_utc": "2026-11-02T20:00+00:00",
        "open": 2254.17,
        "high": 2261.67,
        "low": 2245.24,
        "close": 2253.29,
        "quote_volume": 38459760.500092,
        "trades": 208068
      },
      {
        "open_time_utc": "2026-11-03T00:00+00:00",
        "open": 2253.3,
        "high": 2264.66,
        "low": 2244.7,
        "close": 2253.49,
        "quote_volume": 35240293.136721,
        "trades": 194008
      },
      {
        "open_time_utc": "2026-11-03T04:00+00:00",
        "open": 2253.49,
        "high": 2265.44,
        "low": 2241.15,
        "close": 2258.64,
        "quote_volume": 73612315.005438,
        "trades": 222347
      },
      {
        "open_time_utc": "2026-11-03T08:00+00:00",
        "open": 2258.65,
        "high": 2275.0,
        "low": 2250.68,
        "close": 2267.14,
        "quote_volume": 43811308.346587,
        "trades": 202424
      }
    ],
    "risks": [
      "日线趋势未完全确认",
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "24h 动量未确认",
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
        "price_usd": 2267.14,
        "pct_24h": -0.869,
        "volume_24h": 383193329.511496,
        "last_updated": null,
        "fetched_at_utc": "2026-11-03T12:05:41+00:00",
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
        "price_usd": 2262.41,
        "pct_24h": -0.96161,
        "volume_24h": 9110076078.0,
        "last_updated": "2026-11-03T12:04:55.000Z",
        "fetched_at_utc": "2026-11-03T12:05:41+00:00",
        "price_diff_pct": 0.20863290312905328,
        "pct_24h_diff": 0.09260999999999997,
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
        "fetched_at_utc": "2026-11-03T12:05:41+00:00",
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
    "symbol": "BTCUSDT",
    "base_asset": "BTC",
    "price": 77108.37,
    "score": 7.50340517504819,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 76541.65776,
    "entry_high": 76861.69350000001,
    "stop_loss": 75243.0468,
    "take_profit_1": 81561.145,
    "take_profit_2": 84823.5908,
    "risk_reward_1": 3.3315325119413264,
    "risk_reward_2": 5.568184998784032,
    "pct_24h": -1.034,
    "pct_3d": -0.5790288360434825,
    "pct_7d": -4.053086853265442,
    "quote_volume_24h": 1118515856.0429988,
    "trades_24h": 3325399,
    "high_low_range_24h": 2.441834465958914,
    "rsi_1h": 55.41001320686759,
    "rsi_4h": 40.345304674864025,
    "ema20_4h": 77681.31779428458,
    "ema50_4h": 78674.0756768396,
    "ema20_1d": 80141.39645908454,
    "ema50_1d": 80256.67233864812,
    "atr_4h": 675.4478571428554,
    "macd_hist_4h": -16.38636497471623,
    "volume_ratio_24h": 0.9784031163033706,
    "support_level": 76388.88,
    "recent_low_4h_18": 76388.88,
    "recent_high_4h_36": 81971.0,
    "distance_to_support_pct": 0.9418779277821532,
    "binance_trade_url": "https://www.binance.com/en/trade/BTC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BTC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BTC",
    "invalidation": "跌破 75243.047 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-01T12:00+00:00",
        "open": 77962.63,
        "high": 78138.01,
        "low": 77749.09,
        "close": 77988.03,
        "quote_volume": 92332237.2264473,
        "trades": 240891
      },
      {
        "open_time_utc": "2026-11-01T16:00+00:00",
        "open": 77988.03,
        "high": 78172.7,
        "low": 77622.81,
        "close": 77799.29,
        "quote_volume": 69120273.3657755,
        "trades": 158809
      },
      {
        "open_time_utc": "2026-11-01T20:00+00:00",
        "open": 77799.29,
        "high": 78422.23,
        "low": 77620.0,
        "close": 78354.0,
        "quote_volume": 81560601.3410691,
        "trades": 232257
      },
      {
        "open_time_utc": "2026-11-02T00:00+00:00",
        "open": 78354.01,
        "high": 78878.01,
        "low": 78044.11,
        "close": 78634.01,
        "quote_volume": 142873615.9907846,
        "trades": 398878
      },
      {
        "open_time_utc": "2026-11-02T04:00+00:00",
        "open": 78634.01,
        "high": 78723.76,
        "low": 77926.7,
        "close": 78113.85,
        "quote_volume": 103748975.798375,
        "trades": 268258
      },
      {
        "open_time_utc": "2026-11-02T08:00+00:00",
        "open": 78113.85,
        "high": 78405.66,
        "low": 77788.07,
        "close": 77894.16,
        "quote_volume": 150690222.8763747,
        "trades": 285376
      },
      {
        "open_time_utc": "2026-11-02T12:00+00:00",
        "open": 77894.17,
        "high": 78254.17,
        "low": 77298.28,
        "close": 77519.24,
        "quote_volume": 272425761.7698484,
        "trades": 947059
      },
      {
        "open_time_utc": "2026-11-02T16:00+00:00",
        "open": 77519.25,
        "high": 77685.74,
        "low": 76705.0,
        "close": 77096.29,
        "quote_volume": 195389616.4140518,
        "trades": 743665
      },
      {
        "open_time_utc": "2026-11-02T20:00+00:00",
        "open": 77096.28,
        "high": 77220.0,
        "low": 76714.76,
        "close": 76816.0,
        "quote_volume": 118115117.8948305,
        "trades": 426195
      },
      {
        "open_time_utc": "2026-11-03T00:00+00:00",
        "open": 76816.01,
        "high": 77314.01,
        "low": 76541.6,
        "close": 76937.05,
        "quote_volume": 241974287.6938082,
        "trades": 517956
      },
      {
        "open_time_utc": "2026-11-03T04:00+00:00",
        "open": 76937.06,
        "high": 77156.01,
        "low": 76388.88,
        "close": 76829.55,
        "quote_volume": 159875496.9199355,
        "trades": 350761
      },
      {
        "open_time_utc": "2026-11-03T08:00+00:00",
        "open": 76829.56,
        "high": 77279.07,
        "low": 76512.0,
        "close": 77108.37,
        "quote_volume": 129527865.5052424,
        "trades": 335434
      }
    ],
    "risks": [
      "日线趋势未完全确认",
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "24h 动量未确认",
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
        "price_usd": 77108.37,
        "pct_24h": -1.034,
        "volume_24h": 1118515856.0429988,
        "last_updated": null,
        "fetched_at_utc": "2026-11-03T12:05:41+00:00",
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
        "price_usd": 76939.0,
        "pct_24h": -1.10943,
        "volume_24h": 27268215907.0,
        "last_updated": "2026-11-03T12:04:55.000Z",
        "fetched_at_utc": "2026-11-03T12:05:41+00:00",
        "price_diff_pct": 0.2196519003060178,
        "pct_24h_diff": 0.07542999999999989,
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
        "fetched_at_utc": "2026-11-03T12:05:41+00:00",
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
  }
]
```
