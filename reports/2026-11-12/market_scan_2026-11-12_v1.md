---
created: 2026-11-12 20:06:03 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: 75510ca9d711
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-11-12 20:06:03 CST
- Run ID：`20261112_120503_b26237e4`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：75510ca9d711
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-11-12T12:05:08.293000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-8.060244452419196; ETH 7d=-15.188009618041665.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=near&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- DOGEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=dogecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ripple&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- PEPEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=pepe&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=zcash&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- UNIUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `BTC` | `REJECT` | 回踩支撑/4h EMA 附近 | 72,872.72 - 73,176.28 | 71,636.36 | 75,996.11 | 79,035.95 或跌破 4h 关键支撑 | 2.14-4.33 | 只观察 |
| 2 | `SOL` | `REJECT` | 回踩支撑/4h EMA 附近 | 81.5027 - 82.4760 | 80.1199 | 91.1619 | 94.8084 或跌破 4h 关键支撑 | 4.91-6.86 | 只观察 |
| 3 | `BNB` | `REJECT` | 回踩支撑/4h EMA 附近 | 663.62 - 666.40 | 652.37 | 698.49 | 726.43 或跌破 4h 关键支撑 | 2.65-4.86 | 只观察 |
| 4 | `ETH` | `REJECT` | 回踩支撑/4h EMA 附近 | 2,010.01 - 2,028.83 | 1,975.91 | 2,242.99 | 2,332.71 或跌破 4h 关键支撑 | 5.14-7.20 | 只观察 |
| 5 | `NEAR` | `REJECT` | 回踩支撑/4h EMA 附近 | 3.4288 - 3.4593 | 3.2918 | 3.8079 | 3.9602 或跌破 4h 关键支撑 | 2.39-3.39 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `BTC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.12% | 0.07 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `SOL` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.13% | 0.02 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `BNB` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.09% | 0.02 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `ETH` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.10% | 0.03 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `NEAR` | DEGRADED (DATA_WARNING) | UNCONFIRMED | n/a | n/a | EXTERNAL_PROVIDER_RATE_LIMITED, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=near&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. BTC `BTCUSDT`

![BTCUSDT evidence chart](charts/75510ca9d711_BTCUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -1.27%，7d -8.42%，4h RSI 33.22，24h 成交额 $929.0M。
- 交易失效条件：跌破 71636.361 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | BTCUSDT | 72,957.41 | -1.27% | $929.0M | 0.00% | 0.00 pts | 2026-11-12T12:05:30+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | bitcoin | 72,872.00 | -1.34% | $23.21B | 0.12% | 0.07 pts | 2026-11-12T12:03:53.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-12T12:05:30+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 72,957.41 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -1.27% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -8.42% | 判断短线趋势是否延续 |
| 4h EMA20 | 74,228.74 | 判断短期趋势支撑 |
| 4h EMA50 | 75,429.02 | 判断中期趋势支撑 |
| 1d EMA20 | 77,435.51 | 判断日线趋势 |
| 1d EMA50 | 78,910.94 | 判断日线趋势 |
| 4h RSI14 | 33.22 | 判断是否过热/过弱 |
| 4h ATR14 | 873.76 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 72,727.27 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 76,378.00 | TP/压力参考 |
| 支撑位 | 72,727.27 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `72,727.27`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `72,872.72 - 73,176.28`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `71,636.36`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `75,996.11`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `79,035.95`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-10T20:00+00:00 | 73,473.07 | 74,055.71 | 73,312.01 | 73,796.06 | $120.6M | 436702 |
| 2026-11-11T00:00+00:00 | 73,796.06 | 74,034.64 | 73,209.12 | 73,770.16 | $203.6M | 584910 |
| 2026-11-11T04:00+00:00 | 73,770.16 | 74,112.00 | 73,478.00 | 74,089.27 | $243.9M | 548777 |
| 2026-11-11T08:00+00:00 | 74,089.27 | 74,179.64 | 73,563.00 | 73,992.38 | $148.7M | 547303 |
| 2026-11-11T12:00+00:00 | 73,992.38 | 74,474.00 | 73,390.13 | 73,991.97 | $186.9M | 864843 |
| 2026-11-11T16:00+00:00 | 73,991.97 | 74,780.00 | 73,920.00 | 74,394.99 | $250.0M | 731489 |
| 2026-11-11T20:00+00:00 | 74,395.00 | 74,811.45 | 73,480.00 | 74,015.19 | $161.3M | 427121 |
| 2026-11-12T00:00+00:00 | 74,015.20 | 74,217.49 | 73,589.60 | 73,807.45 | $118.9M | 451769 |
| 2026-11-12T04:00+00:00 | 73,807.46 | 73,866.72 | 73,422.00 | 73,660.61 | $87.1M | 273295 |
| 2026-11-12T08:00+00:00 | 73,660.60 | 73,696.86 | 72,789.00 | 72,957.41 | $121.7M | 412999 |

### 2. SOL `SOLUSDT`

![SOLUSDT evidence chart](charts/75510ca9d711_SOLUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -1.61%，7d -13.48%，4h RSI 31.92，24h 成交额 $137.4M。
- 交易失效条件：跌破 80.1199 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/SOL_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ASOLUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=SOL)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=SOL)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | SOLUSDT | 82.4900 | -1.61% | $137.4M | 0.00% | 0.00 pts | 2026-11-12T12:05:30+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | solana | 82.3800 | -1.59% | $1.84B | 0.13% | 0.02 pts | 2026-11-12T12:04:50.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-12T12:05:30+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 82.4900 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -1.61% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -13.48% | 判断短线趋势是否延续 |
| 4h EMA20 | 84.7341 | 判断短期趋势支撑 |
| 4h EMA50 | 87.8558 | 判断中期趋势支撑 |
| 1d EMA20 | 93.1478 | 判断日线趋势 |
| 1d EMA50 | 99.0132 | 判断日线趋势 |
| 4h RSI14 | 31.92 | 判断是否过热/过弱 |
| 4h ATR14 | 1.6229 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 81.3400 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 91.6200 | TP/压力参考 |
| 支撑位 | 81.3400 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `81.3400`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `81.5027 - 82.4760`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `80.1199`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `91.1619`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `94.8084`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-10T20:00+00:00 | 82.9500 | 83.6800 | 82.6100 | 83.3500 | $17.1M | 55454 |
| 2026-11-11T00:00+00:00 | 83.3500 | 84.0700 | 82.8600 | 83.3500 | $21.3M | 62476 |
| 2026-11-11T04:00+00:00 | 83.3400 | 83.4700 | 82.2900 | 83.3700 | $22.2M | 64954 |
| 2026-11-11T08:00+00:00 | 83.3700 | 84.1500 | 82.8700 | 83.9600 | $20.0M | 66491 |
| 2026-11-11T12:00+00:00 | 83.9700 | 85.4100 | 83.5900 | 84.8500 | $31.2M | 107096 |
| 2026-11-11T16:00+00:00 | 84.8400 | 85.8500 | 84.5000 | 84.8500 | $26.0M | 86270 |
| 2026-11-11T20:00+00:00 | 84.8500 | 85.1600 | 82.1900 | 83.2800 | $32.0M | 98223 |
| 2026-11-12T00:00+00:00 | 83.2800 | 83.9200 | 82.9400 | 83.3700 | $19.1M | 83326 |
| 2026-11-12T04:00+00:00 | 83.3800 | 83.4500 | 82.5000 | 83.0200 | $13.2M | 46311 |
| 2026-11-12T08:00+00:00 | 83.0100 | 83.5000 | 82.1000 | 82.4900 | $15.7M | 51351 |

### 3. BNB `BNBUSDT`

![BNBUSDT evidence chart](charts/75510ca9d711_BNBUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -2.32%，7d -6.53%，4h RSI 27.10，24h 成交额 $61.1M。
- 交易失效条件：跌破 652.3655 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/BNB_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ABNBUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=BNB)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=BNB)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | BNBUSDT | 664.41 | -2.32% | $61.1M | 0.00% | 0.00 pts | 2026-11-12T12:05:30+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | binancecoin | 663.80 | -2.34% | $558.1M | 0.09% | 0.02 pts | 2026-11-12T12:04:50.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-12T12:05:30+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 664.41 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -2.32% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -6.53% | 判断短线趋势是否延续 |
| 4h EMA20 | 682.07 | 判断短期趋势支撑 |
| 4h EMA50 | 691.12 | 判断中期趋势支撑 |
| 1d EMA20 | 705.75 | 判断日线趋势 |
| 1d EMA50 | 718.53 | 判断日线趋势 |
| 4h RSI14 | 27.10 | 判断是否过热/过弱 |
| 4h ATR14 | 8.0186 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 662.30 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 702.00 | TP/压力参考 |
| 支撑位 | 662.30 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `662.30`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `663.62 - 666.40`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `652.37`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `698.49`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `726.43`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-10T20:00+00:00 | 675.22 | 681.01 | 673.41 | 680.58 | $7.4M | 49388 |
| 2026-11-11T00:00+00:00 | 680.59 | 684.64 | 678.00 | 683.11 | $7.5M | 76951 |
| 2026-11-11T04:00+00:00 | 683.11 | 684.31 | 676.77 | 681.77 | $10.1M | 84213 |
| 2026-11-11T08:00+00:00 | 681.77 | 683.51 | 678.51 | 681.46 | $7.3M | 88737 |
| 2026-11-11T12:00+00:00 | 681.46 | 686.92 | 678.70 | 684.35 | $9.9M | 113617 |
| 2026-11-11T16:00+00:00 | 684.36 | 689.30 | 683.49 | 686.27 | $11.0M | 89076 |
| 2026-11-11T20:00+00:00 | 686.28 | 688.00 | 676.88 | 679.76 | $8.6M | 76776 |
| 2026-11-12T00:00+00:00 | 679.76 | 682.76 | 677.21 | 678.54 | $6.1M | 71316 |
| 2026-11-12T04:00+00:00 | 678.54 | 679.03 | 670.97 | 674.19 | $7.9M | 80096 |
| 2026-11-12T08:00+00:00 | 674.20 | 674.71 | 662.30 | 664.41 | $17.3M | 150383 |

### 4. ETH `ETHUSDT`

![ETHUSDT evidence chart](charts/75510ca9d711_ETHUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -1.55%，7d -15.49%，4h RSI 29.83，24h 成交额 $360.2M。
- 交易失效条件：跌破 1975.91 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | ETHUSDT | 2,022.76 | -1.55% | $360.2M | 0.00% | 0.00 pts | 2026-11-12T12:05:30+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ethereum | 2,020.81 | -1.52% | $8.54B | 0.10% | 0.03 pts | 2026-11-12T12:04:50.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-12T12:05:30+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 2,022.76 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -1.55% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -15.49% | 判断短线趋势是否延续 |
| 4h EMA20 | 2,088.35 | 判断短期趋势支撑 |
| 4h EMA50 | 2,160.04 | 判断中期趋势支撑 |
| 1d EMA20 | 2,248.76 | 判断日线趋势 |
| 1d EMA50 | 2,347.12 | 判断日线趋势 |
| 4h RSI14 | 29.83 | 判断是否过热/过弱 |
| 4h ATR14 | 35.6043 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 2,006.00 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 2,254.26 | TP/压力参考 |
| 支撑位 | 2,006.00 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `2,006.00`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `2,010.01 - 2,028.83`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1,975.91`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `2,242.99`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `2,332.71`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-10T20:00+00:00 | 2,044.67 | 2,065.02 | 2,039.70 | 2,053.21 | $53.9M | 174332 |
| 2026-11-11T00:00+00:00 | 2,053.22 | 2,069.53 | 2,043.57 | 2,062.76 | $58.5M | 261327 |
| 2026-11-11T04:00+00:00 | 2,062.77 | 2,073.41 | 2,052.14 | 2,069.67 | $60.8M | 229917 |
| 2026-11-11T08:00+00:00 | 2,069.67 | 2,070.70 | 2,047.79 | 2,057.13 | $52.6M | 252305 |
| 2026-11-11T12:00+00:00 | 2,057.13 | 2,090.63 | 2,044.40 | 2,075.31 | $85.9M | 393260 |
| 2026-11-11T16:00+00:00 | 2,075.31 | 2,103.78 | 2,068.22 | 2,078.39 | $74.5M | 297860 |
| 2026-11-11T20:00+00:00 | 2,078.44 | 2,085.11 | 2,035.83 | 2,056.36 | $68.9M | 265254 |
| 2026-11-12T00:00+00:00 | 2,056.35 | 2,066.42 | 2,047.05 | 2,055.12 | $43.0M | 238256 |
| 2026-11-12T04:00+00:00 | 2,055.12 | 2,056.73 | 2,040.20 | 2,051.53 | $31.7M | 187953 |
| 2026-11-12T08:00+00:00 | 2,051.52 | 2,053.28 | 2,013.38 | 2,022.76 | $53.5M | 300233 |

### 5. NEAR `NEARUSDT`

![NEARUSDT evidence chart](charts/75510ca9d711_NEARUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -9.03%，7d -12.46%，4h RSI 40.65，24h 成交额 $67.4M。
- 交易失效条件：跌破 3.2918026 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=near&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/NEAR_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ANEARUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=NEAR)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=NEAR)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | NEARUSDT | 3.4490 | -9.03% | $67.4M | 0.00% | 0.00 pts | 2026-11-12T12:05:30+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-12T12:05:30+00:00 | EXTERNAL_PROVIDER_RATE_LIMITED | Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=near&price_change_percentage=24h&per_page=1&page=1: HTTP 429 |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-12T12:05:30+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 3.4490 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -9.03% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -12.46% | 判断短线趋势是否延续 |
| 4h EMA20 | 3.6187 | 判断短期趋势支撑 |
| 4h EMA50 | 3.7370 | 判断中期趋势支撑 |
| 1d EMA20 | 4.0335 | 判断日线趋势 |
| 1d EMA50 | 4.1182 | 判断日线趋势 |
| 4h RSI14 | 40.65 | 判断是否过热/过弱 |
| 4h ATR14 | 0.13243 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 3.4220 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 3.8270 | TP/压力参考 |
| 支撑位 | 3.4220 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `3.4220`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `3.4288 - 3.4593`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `3.2918`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `3.8079`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `3.9602`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-10T20:00+00:00 | 3.5780 | 3.6120 | 3.5300 | 3.5870 | $6.9M | 33507 |
| 2026-11-11T00:00+00:00 | 3.5860 | 3.7240 | 3.5840 | 3.6900 | $14.9M | 51021 |
| 2026-11-11T04:00+00:00 | 3.6900 | 3.6980 | 3.5770 | 3.6290 | $7.5M | 34579 |
| 2026-11-11T08:00+00:00 | 3.6300 | 3.7920 | 3.5630 | 3.7870 | $16.5M | 61196 |
| 2026-11-11T12:00+00:00 | 3.7870 | 3.8090 | 3.6920 | 3.7470 | $24.7M | 91140 |
| 2026-11-11T16:00+00:00 | 3.7470 | 3.8150 | 3.6880 | 3.7220 | $8.6M | 46605 |
| 2026-11-11T20:00+00:00 | 3.7230 | 3.7380 | 3.5300 | 3.5860 | $14.1M | 54664 |
| 2026-11-12T00:00+00:00 | 3.5860 | 3.6300 | 3.5410 | 3.5610 | $10.3M | 36970 |
| 2026-11-12T04:00+00:00 | 3.5610 | 3.5660 | 3.4930 | 3.5060 | $5.8M | 21805 |
| 2026-11-12T08:00+00:00 | 3.5050 | 3.5230 | 3.4220 | 3.4490 | $9.3M | 27773 |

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
    "symbol": "BTCUSDT",
    "base_asset": "BTC",
    "price": 72957.41,
    "score": 3.792530223897316,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 72872.72454000001,
    "entry_high": 73176.28223,
    "stop_loss": 71636.36095,
    "take_profit_1": 75996.11,
    "take_profit_2": 79035.9544,
    "risk_reward_1": 2.1407072790768717,
    "risk_reward_2": 4.330572182961896,
    "pct_24h": -1.268,
    "pct_3d": -2.619840843991328,
    "pct_7d": -8.41630784862194,
    "quote_volume_24h": 929014245.1424015,
    "trades_24h": 3167429,
    "high_low_range_24h": 2.7785104892222634,
    "rsi_1h": 17.195772041986416,
    "rsi_4h": 33.219920032121166,
    "ema20_4h": 74228.74143210957,
    "ema50_4h": 75429.01887270091,
    "ema20_1d": 77435.51021679625,
    "ema50_1d": 78910.93691683744,
    "atr_4h": 873.7578571428583,
    "macd_hist_4h": 8.1874873148181,
    "volume_ratio_24h": 0.8057979302345916,
    "support_level": 72727.27,
    "recent_low_4h_18": 72727.27,
    "recent_high_4h_36": 76378.0,
    "distance_to_support_pct": 0.3164425118665992,
    "binance_trade_url": "https://www.binance.com/en/trade/BTC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BTC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BTC",
    "invalidation": "跌破 71636.361 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-06T12:00+00:00",
        "open": 76147.72,
        "high": 76378.0,
        "low": 74888.0,
        "close": 75866.01,
        "quote_volume": 377014079.965568,
        "trades": 1172264
      },
      {
        "open_time_utc": "2026-11-06T16:00+00:00",
        "open": 75866.01,
        "high": 76150.0,
        "low": 75410.0,
        "close": 75888.01,
        "quote_volume": 161348122.561627,
        "trades": 610209
      },
      {
        "open_time_utc": "2026-11-06T20:00+00:00",
        "open": 75888.0,
        "high": 76208.25,
        "low": 75732.0,
        "close": 75844.0,
        "quote_volume": 192323898.5135853,
        "trades": 211274
      },
      {
        "open_time_utc": "2026-11-07T00:00+00:00",
        "open": 75844.0,
        "high": 76102.52,
        "low": 75790.0,
        "close": 75893.66,
        "quote_volume": 84684872.0244465,
        "trades": 128846
      },
      {
        "open_time_utc": "2026-11-07T04:00+00:00",
        "open": 75893.66,
        "high": 76120.32,
        "low": 75847.3,
        "close": 76094.95,
        "quote_volume": 90387048.8352611,
        "trades": 105257
      },
      {
        "open_time_utc": "2026-11-07T08:00+00:00",
        "open": 76094.95,
        "high": 76249.99,
        "low": 75931.25,
        "close": 75984.5,
        "quote_volume": 56184015.0798346,
        "trades": 112729
      },
      {
        "open_time_utc": "2026-11-07T12:00+00:00",
        "open": 75984.51,
        "high": 76017.83,
        "low": 75600.82,
        "close": 75758.01,
        "quote_volume": 61585037.0320659,
        "trades": 123764
      },
      {
        "open_time_utc": "2026-11-07T16:00+00:00",
        "open": 75758.01,
        "high": 75891.52,
        "low": 75695.89,
        "close": 75805.19,
        "quote_volume": 32341623.302479,
        "trades": 88750
      },
      {
        "open_time_utc": "2026-11-07T20:00+00:00",
        "open": 75805.19,
        "high": 75924.0,
        "low": 75571.08,
        "close": 75867.59,
        "quote_volume": 70798887.4944412,
        "trades": 126823
      },
      {
        "open_time_utc": "2026-11-08T00:00+00:00",
        "open": 75867.58,
        "high": 75928.95,
        "low": 75655.76,
        "close": 75918.01,
        "quote_volume": 77749004.2904346,
        "trades": 97515
      },
      {
        "open_time_utc": "2026-11-08T04:00+00:00",
        "open": 75918.01,
        "high": 76000.01,
        "low": 75779.89,
        "close": 75975.64,
        "quote_volume": 80559450.7747375,
        "trades": 88605
      },
      {
        "open_time_utc": "2026-11-08T08:00+00:00",
        "open": 75975.64,
        "high": 76037.07,
        "low": 75803.75,
        "close": 75981.09,
        "quote_volume": 63629857.2586021,
        "trades": 94340
      },
      {
        "open_time_utc": "2026-11-08T12:00+00:00",
        "open": 75981.08,
        "high": 76200.0,
        "low": 75894.44,
        "close": 76073.74,
        "quote_volume": 48019923.6428821,
        "trades": 119312
      },
      {
        "open_time_utc": "2026-11-08T16:00+00:00",
        "open": 76073.75,
        "high": 76095.32,
        "low": 75668.0,
        "close": 75929.03,
        "quote_volume": 54931305.6765001,
        "trades": 124034
      },
      {
        "open_time_utc": "2026-11-08T20:00+00:00",
        "open": 75929.04,
        "high": 75943.13,
        "low": 73510.0,
        "close": 74851.44,
        "quote_volume": 386418289.7611732,
        "trades": 608835
      },
      {
        "open_time_utc": "2026-11-09T00:00+00:00",
        "open": 74851.44,
        "high": 75599.22,
        "low": 74485.6,
        "close": 74852.67,
        "quote_volume": 196437253.310983,
        "trades": 566117
      },
      {
        "open_time_utc": "2026-11-09T04:00+00:00",
        "open": 74852.68,
        "high": 75091.82,
        "low": 73772.03,
        "close": 73870.02,
        "quote_volume": 262638282.2344162,
        "trades": 498887
      },
      {
        "open_time_utc": "2026-11-09T08:00+00:00",
        "open": 73870.02,
        "high": 74818.26,
        "low": 73750.0,
        "close": 74372.01,
        "quote_volume": 233483962.4582451,
        "trades": 485372
      },
      {
        "open_time_utc": "2026-11-09T12:00+00:00",
        "open": 74372.0,
        "high": 75568.18,
        "low": 74356.01,
        "close": 75533.53,
        "quote_volume": 244713373.0312261,
        "trades": 524222
      },
      {
        "open_time_utc": "2026-11-09T16:00+00:00",
        "open": 75533.54,
        "high": 75545.71,
        "low": 74416.45,
        "close": 74878.01,
        "quote_volume": 134297446.7178645,
        "trades": 389414
      },
      {
        "open_time_utc": "2026-11-09T20:00+00:00",
        "open": 74878.01,
        "high": 75397.28,
        "low": 74675.88,
        "close": 75368.41,
        "quote_volume": 100050280.1179485,
        "trades": 231465
      },
      {
        "open_time_utc": "2026-11-10T00:00+00:00",
        "open": 75368.41,
        "high": 75442.01,
        "low": 74379.05,
        "close": 74562.23,
        "quote_volume": 137286177.9317963,
        "trades": 373991
      },
      {
        "open_time_utc": "2026-11-10T04:00+00:00",
        "open": 74562.23,
        "high": 74996.01,
        "low": 74543.62,
        "close": 74848.6,
        "quote_volume": 112794596.7971766,
        "trades": 339880
      },
      {
        "open_time_utc": "2026-11-10T08:00+00:00",
        "open": 74848.6,
        "high": 74890.01,
        "low": 74115.65,
        "close": 74420.01,
        "quote_volume": 152881701.1109175,
        "trades": 553183
      },
      {
        "open_time_utc": "2026-11-10T12:00+00:00",
        "open": 74420.02,
        "high": 74843.82,
        "low": 72866.0,
        "close": 73216.01,
        "quote_volume": 419873786.9936445,
        "trades": 1222994
      },
      {
        "open_time_utc": "2026-11-10T16:00+00:00",
        "open": 73216.01,
        "high": 73679.66,
        "low": 72727.27,
        "close": 73473.07,
        "quote_volume": 274305848.5826536,
        "trades": 968961
      },
      {
        "open_time_utc": "2026-11-10T20:00+00:00",
        "open": 73473.07,
        "high": 74055.71,
        "low": 73312.01,
        "close": 73796.06,
        "quote_volume": 120563249.4720192,
        "trades": 436702
      },
      {
        "open_time_utc": "2026-11-11T00:00+00:00",
        "open": 73796.06,
        "high": 74034.64,
        "low": 73209.12,
        "close": 73770.16,
        "quote_volume": 203594174.885549,
        "trades": 584910
      },
      {
        "open_time_utc": "2026-11-11T04:00+00:00",
        "open": 73770.16,
        "high": 74112.0,
        "low": 73478.0,
        "close": 74089.27,
        "quote_volume": 243855968.7896265,
        "trades": 548777
      },
      {
        "open_time_utc": "2026-11-11T08:00+00:00",
        "open": 74089.27,
        "high": 74179.64,
        "low": 73563.0,
        "close": 73992.38,
        "quote_volume": 148676461.1303246,
        "trades": 547303
      },
      {
        "open_time_utc": "2026-11-11T12:00+00:00",
        "open": 73992.38,
        "high": 74474.0,
        "low": 73390.13,
        "close": 73991.97,
        "quote_volume": 186923532.8170496,
        "trades": 864843
      },
      {
        "open_time_utc": "2026-11-11T16:00+00:00",
        "open": 73991.97,
        "high": 74780.0,
        "low": 73920.0,
        "close": 74394.99,
        "quote_volume": 250018994.6774644,
        "trades": 731489
      },
      {
        "open_time_utc": "2026-11-11T20:00+00:00",
        "open": 74395.0,
        "high": 74811.45,
        "low": 73480.0,
        "close": 74015.19,
        "quote_volume": 161298193.5964522,
        "trades": 427121
      },
      {
        "open_time_utc": "2026-11-12T00:00+00:00",
        "open": 74015.2,
        "high": 74217.49,
        "low": 73589.6,
        "close": 73807.45,
        "quote_volume": 118901227.2193769,
        "trades": 451769
      },
      {
        "open_time_utc": "2026-11-12T04:00+00:00",
        "open": 73807.46,
        "high": 73866.72,
        "low": 73422.0,
        "close": 73660.61,
        "quote_volume": 87096002.3809641,
        "trades": 273295
      },
      {
        "open_time_utc": "2026-11-12T08:00+00:00",
        "open": 73660.6,
        "high": 73696.86,
        "low": 72789.0,
        "close": 72957.41,
        "quote_volume": 121694301.9024177,
        "trades": 412999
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
        "price_usd": 72957.41,
        "pct_24h": -1.268,
        "volume_24h": 929014245.1424015,
        "last_updated": null,
        "fetched_at_utc": "2026-11-12T12:05:30+00:00",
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
        "price_usd": 72872.0,
        "pct_24h": -1.33884,
        "volume_24h": 23205544995.0,
        "last_updated": "2026-11-12T12:03:53.000Z",
        "fetched_at_utc": "2026-11-12T12:05:30+00:00",
        "price_diff_pct": 0.11706830053315145,
        "pct_24h_diff": 0.07084000000000001,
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
        "fetched_at_utc": "2026-11-12T12:05:30+00:00",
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
    "rank": 2,
    "symbol": "SOLUSDT",
    "base_asset": "SOL",
    "price": 82.49,
    "score": -1.8429328577671455,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 81.50268,
    "entry_high": 82.476,
    "stop_loss": 80.1199,
    "take_profit_1": 91.1619,
    "take_profit_2": 94.80837600000001,
    "risk_reward_1": 4.906581650119831,
    "risk_reward_2": 6.8571529441972086,
    "pct_24h": -1.613,
    "pct_3d": -4.767951974139928,
    "pct_7d": -13.478078456052033,
    "quote_volume_24h": 137377974.33598,
    "trades_24h": 473293,
    "high_low_range_24h": 4.567600487210721,
    "rsi_1h": 25.5319148936168,
    "rsi_4h": 31.91721132897598,
    "ema20_4h": 84.73409791877285,
    "ema50_4h": 87.85583898859089,
    "ema20_1d": 93.14777897199336,
    "ema50_1d": 99.01324357265959,
    "atr_4h": 1.6228571428571417,
    "macd_hist_4h": 0.07802920310798456,
    "volume_ratio_24h": 0.8520265572342676,
    "support_level": 81.34,
    "recent_low_4h_18": 81.34,
    "recent_high_4h_36": 91.62,
    "distance_to_support_pct": 1.4138185394639624,
    "binance_trade_url": "https://www.binance.com/en/trade/SOL_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ASOLUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=SOL",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=SOL",
    "invalidation": "跌破 80.1199 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-06T12:00+00:00",
        "open": 90.43,
        "high": 91.62,
        "low": 89.69,
        "close": 90.75,
        "quote_volume": 52038319.08038,
        "trades": 174014
      },
      {
        "open_time_utc": "2026-11-06T16:00+00:00",
        "open": 90.74,
        "high": 90.82,
        "low": 89.65,
        "close": 90.17,
        "quote_volume": 21183299.17881,
        "trades": 95313
      },
      {
        "open_time_utc": "2026-11-06T20:00+00:00",
        "open": 90.18,
        "high": 90.72,
        "low": 89.72,
        "close": 90.13,
        "quote_volume": 12618109.03468,
        "trades": 44110
      },
      {
        "open_time_utc": "2026-11-07T00:00+00:00",
        "open": 90.14,
        "high": 90.67,
        "low": 89.76,
        "close": 90.06,
        "quote_volume": 9688466.09057,
        "trades": 25715
      },
      {
        "open_time_utc": "2026-11-07T04:00+00:00",
        "open": 90.06,
        "high": 90.32,
        "low": 89.92,
        "close": 90.23,
        "quote_volume": 5733521.99527,
        "trades": 20776
      },
      {
        "open_time_utc": "2026-11-07T08:00+00:00",
        "open": 90.22,
        "high": 90.39,
        "low": 89.7,
        "close": 89.99,
        "quote_volume": 6961791.32878,
        "trades": 21665
      },
      {
        "open_time_utc": "2026-11-07T12:00+00:00",
        "open": 89.98,
        "high": 90.15,
        "low": 89.2,
        "close": 89.56,
        "quote_volume": 12970617.36985,
        "trades": 33875
      },
      {
        "open_time_utc": "2026-11-07T16:00+00:00",
        "open": 89.57,
        "high": 89.95,
        "low": 89.44,
        "close": 89.64,
        "quote_volume": 7264643.43716,
        "trades": 22548
      },
      {
        "open_time_utc": "2026-11-07T20:00+00:00",
        "open": 89.65,
        "high": 89.85,
        "low": 88.73,
        "close": 89.81,
        "quote_volume": 10018314.1232,
        "trades": 36088
      },
      {
        "open_time_utc": "2026-11-08T00:00+00:00",
        "open": 89.82,
        "high": 89.82,
        "low": 88.83,
        "close": 89.32,
        "quote_volume": 8307321.93612,
        "trades": 25366
      },
      {
        "open_time_utc": "2026-11-08T04:00+00:00",
        "open": 89.32,
        "high": 89.45,
        "low": 88.92,
        "close": 89.35,
        "quote_volume": 8429600.70229,
        "trades": 22772
      },
      {
        "open_time_utc": "2026-11-08T08:00+00:00",
        "open": 89.35,
        "high": 89.87,
        "low": 89.03,
        "close": 89.7,
        "quote_volume": 7926827.23718,
        "trades": 25909
      },
      {
        "open_time_utc": "2026-11-08T12:00+00:00",
        "open": 89.7,
        "high": 89.93,
        "low": 89.09,
        "close": 89.71,
        "quote_volume": 10207594.10693,
        "trades": 34108
      },
      {
        "open_time_utc": "2026-11-08T16:00+00:00",
        "open": 89.72,
        "high": 90.01,
        "low": 88.9,
        "close": 89.6,
        "quote_volume": 14693529.02173,
        "trades": 42623
      },
      {
        "open_time_utc": "2026-11-08T20:00+00:00",
        "open": 89.59,
        "high": 89.6,
        "low": 85.02,
        "close": 86.54,
        "quote_volume": 72615401.45259,
        "trades": 231205
      },
      {
        "open_time_utc": "2026-11-09T00:00+00:00",
        "open": 86.54,
        "high": 88.46,
        "low": 86.23,
        "close": 87.47,
        "quote_volume": 36976995.31207,
        "trades": 122421
      },
      {
        "open_time_utc": "2026-11-09T04:00+00:00",
        "open": 87.48,
        "high": 87.87,
        "low": 85.14,
        "close": 85.57,
        "quote_volume": 30817806.35032,
        "trades": 110210
      },
      {
        "open_time_utc": "2026-11-09T08:00+00:00",
        "open": 85.58,
        "high": 87.29,
        "low": 85.44,
        "close": 86.11,
        "quote_volume": 29423711.68624,
        "trades": 109486
      },
      {
        "open_time_utc": "2026-11-09T12:00+00:00",
        "open": 86.11,
        "high": 88.07,
        "low": 86.07,
        "close": 87.94,
        "quote_volume": 38048879.09248,
        "trades": 123519
      },
      {
        "open_time_utc": "2026-11-09T16:00+00:00",
        "open": 87.94,
        "high": 87.96,
        "low": 86.15,
        "close": 86.55,
        "quote_volume": 29268127.74979,
        "trades": 89483
      },
      {
        "open_time_utc": "2026-11-09T20:00+00:00",
        "open": 86.55,
        "high": 87.06,
        "low": 86.26,
        "close": 86.74,
        "quote_volume": 17569860.43585,
        "trades": 63007
      },
      {
        "open_time_utc": "2026-11-10T00:00+00:00",
        "open": 86.73,
        "high": 86.82,
        "low": 85.51,
        "close": 85.81,
        "quote_volume": 16574737.83367,
        "trades": 50835
      },
      {
        "open_time_utc": "2026-11-10T04:00+00:00",
        "open": 85.81,
        "high": 86.61,
        "low": 85.76,
        "close": 86.1,
        "quote_volume": 12750762.44961,
        "trades": 43809
      },
      {
        "open_time_utc": "2026-11-10T08:00+00:00",
        "open": 86.09,
        "high": 86.18,
        "low": 84.2,
        "close": 84.7,
        "quote_volume": 35353667.49425,
        "trades": 95008
      },
      {
        "open_time_utc": "2026-11-10T12:00+00:00",
        "open": 84.71,
        "high": 85.24,
        "low": 81.34,
        "close": 82.3,
        "quote_volume": 82273126.74377,
        "trades": 266543
      },
      {
        "open_time_utc": "2026-11-10T16:00+00:00",
        "open": 82.29,
        "high": 83.3,
        "low": 81.52,
        "close": 82.95,
        "quote_volume": 42235283.28233,
        "trades": 156649
      },
      {
        "open_time_utc": "2026-11-10T20:00+00:00",
        "open": 82.95,
        "high": 83.68,
        "low": 82.61,
        "close": 83.35,
        "quote_volume": 17145693.77993,
        "trades": 55454
      },
      {
        "open_time_utc": "2026-11-11T00:00+00:00",
        "open": 83.35,
        "high": 84.07,
        "low": 82.86,
        "close": 83.35,
        "quote_volume": 21333725.57754,
        "trades": 62476
      },
      {
        "open_time_utc": "2026-11-11T04:00+00:00",
        "open": 83.34,
        "high": 83.47,
        "low": 82.29,
        "close": 83.37,
        "quote_volume": 22216035.98785,
        "trades": 64954
      },
      {
        "open_time_utc": "2026-11-11T08:00+00:00",
        "open": 83.37,
        "high": 84.15,
        "low": 82.87,
        "close": 83.96,
        "quote_volume": 20049015.63886,
        "trades": 66491
      },
      {
        "open_time_utc": "2026-11-11T12:00+00:00",
        "open": 83.97,
        "high": 85.41,
        "low": 83.59,
        "close": 84.85,
        "quote_volume": 31197828.64491,
        "trades": 107096
      },
      {
        "open_time_utc": "2026-11-11T16:00+00:00",
        "open": 84.84,
        "high": 85.85,
        "low": 84.5,
        "close": 84.85,
        "quote_volume": 25974473.08778,
        "trades": 86270
      },
      {
        "open_time_utc": "2026-11-11T20:00+00:00",
        "open": 84.85,
        "high": 85.16,
        "low": 82.19,
        "close": 83.28,
        "quote_volume": 31965501.09395,
        "trades": 98223
      },
      {
        "open_time_utc": "2026-11-12T00:00+00:00",
        "open": 83.28,
        "high": 83.92,
        "low": 82.94,
        "close": 83.37,
        "quote_volume": 19149782.45883,
        "trades": 83326
      },
      {
        "open_time_utc": "2026-11-12T04:00+00:00",
        "open": 83.38,
        "high": 83.45,
        "low": 82.5,
        "close": 83.02,
        "quote_volume": 13214244.54621,
        "trades": 46311
      },
      {
        "open_time_utc": "2026-11-12T08:00+00:00",
        "open": 83.01,
        "high": 83.5,
        "low": 82.1,
        "close": 82.49,
        "quote_volume": 15726047.69866,
        "trades": 51351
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
        "provider_asset_id": "SOLUSDT",
        "provider_symbol": "SOLUSDT",
        "price_usd": 82.49,
        "pct_24h": -1.613,
        "volume_24h": 137377974.33598,
        "last_updated": null,
        "fetched_at_utc": "2026-11-12T12:05:30+00:00",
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
        "provider_asset_id": "solana",
        "provider_symbol": "SOL",
        "price_usd": 82.38,
        "pct_24h": -1.59207,
        "volume_24h": 1836580757.0,
        "last_updated": "2026-11-12T12:04:50.000Z",
        "fetched_at_utc": "2026-11-12T12:05:30+00:00",
        "price_diff_pct": 0.13334949690871553,
        "pct_24h_diff": 0.020929999999999893,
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
        "provider_symbol": "SOL",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-11-12T12:05:30+00:00",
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
    "rank": 3,
    "symbol": "BNBUSDT",
    "base_asset": "BNB",
    "price": 664.41,
    "score": -2.9880366726413143,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 663.6246,
    "entry_high": 666.4032299999999,
    "stop_loss": 652.3655,
    "take_profit_1": 698.49,
    "take_profit_2": 726.4296,
    "risk_reward_1": 2.646662447429185,
    "risk_reward_2": 4.855603251474596,
    "pct_24h": -2.324,
    "pct_3d": -3.286801845732845,
    "pct_7d": -6.533023844692975,
    "quote_volume_24h": 61130584.69302,
    "trades_24h": 583628,
    "high_low_range_24h": 4.076702400724752,
    "rsi_1h": 16.33504492939673,
    "rsi_4h": 27.09605774569681,
    "ema20_4h": 682.0736943132595,
    "ema50_4h": 691.123197505808,
    "ema20_1d": 705.753696364822,
    "ema50_1d": 718.5255387039517,
    "atr_4h": 8.01857142857142,
    "macd_hist_4h": -1.0623913278106105,
    "volume_ratio_24h": 0.818060310721072,
    "support_level": 662.3,
    "recent_low_4h_18": 662.3,
    "recent_high_4h_36": 702.0,
    "distance_to_support_pct": 0.31858674316775915,
    "binance_trade_url": "https://www.binance.com/en/trade/BNB_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABNBUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BNB",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BNB",
    "invalidation": "跌破 652.3655 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-06T12:00+00:00",
        "open": 696.54,
        "high": 699.51,
        "low": 692.95,
        "close": 696.22,
        "quote_volume": 12803654.05155,
        "trades": 107097
      },
      {
        "open_time_utc": "2026-11-06T16:00+00:00",
        "open": 696.22,
        "high": 698.12,
        "low": 692.47,
        "close": 693.99,
        "quote_volume": 7694146.70782,
        "trades": 68061
      },
      {
        "open_time_utc": "2026-11-06T20:00+00:00",
        "open": 693.99,
        "high": 696.47,
        "low": 692.4,
        "close": 693.67,
        "quote_volume": 5522955.1936,
        "trades": 29648
      },
      {
        "open_time_utc": "2026-11-07T00:00+00:00",
        "open": 693.67,
        "high": 697.19,
        "low": 693.02,
        "close": 694.13,
        "quote_volume": 4840612.12818,
        "trades": 91017
      },
      {
        "open_time_utc": "2026-11-07T04:00+00:00",
        "open": 694.13,
        "high": 695.5,
        "low": 693.65,
        "close": 694.94,
        "quote_volume": 6835470.88278,
        "trades": 38389
      },
      {
        "open_time_utc": "2026-11-07T08:00+00:00",
        "open": 694.94,
        "high": 696.51,
        "low": 694.1,
        "close": 694.8,
        "quote_volume": 4609265.63073,
        "trades": 43438
      },
      {
        "open_time_utc": "2026-11-07T12:00+00:00",
        "open": 694.8,
        "high": 695.89,
        "low": 693.4,
        "close": 693.94,
        "quote_volume": 6427992.10597,
        "trades": 42083
      },
      {
        "open_time_utc": "2026-11-07T16:00+00:00",
        "open": 693.95,
        "high": 697.51,
        "low": 693.8,
        "close": 696.99,
        "quote_volume": 7034117.36864,
        "trades": 36889
      },
      {
        "open_time_utc": "2026-11-07T20:00+00:00",
        "open": 697.0,
        "high": 697.44,
        "low": 693.9,
        "close": 696.2,
        "quote_volume": 4926199.09602,
        "trades": 30057
      },
      {
        "open_time_utc": "2026-11-08T00:00+00:00",
        "open": 696.2,
        "high": 696.37,
        "low": 694.2,
        "close": 696.31,
        "quote_volume": 7567567.05185,
        "trades": 84250
      },
      {
        "open_time_utc": "2026-11-08T04:00+00:00",
        "open": 696.31,
        "high": 702.0,
        "low": 695.82,
        "close": 700.3,
        "quote_volume": 6140134.19081,
        "trades": 45149
      },
      {
        "open_time_utc": "2026-11-08T08:00+00:00",
        "open": 700.3,
        "high": 701.01,
        "low": 696.87,
        "close": 699.13,
        "quote_volume": 4780201.45387,
        "trades": 50255
      },
      {
        "open_time_utc": "2026-11-08T12:00+00:00",
        "open": 699.13,
        "high": 700.4,
        "low": 696.21,
        "close": 698.69,
        "quote_volume": 5802421.86285,
        "trades": 50337
      },
      {
        "open_time_utc": "2026-11-08T16:00+00:00",
        "open": 698.7,
        "high": 699.0,
        "low": 695.51,
        "close": 697.96,
        "quote_volume": 5278832.81633,
        "trades": 40067
      },
      {
        "open_time_utc": "2026-11-08T20:00+00:00",
        "open": 697.97,
        "high": 698.32,
        "low": 678.37,
        "close": 685.21,
        "quote_volume": 40565258.28081,
        "trades": 165861
      },
      {
        "open_time_utc": "2026-11-09T00:00+00:00",
        "open": 685.21,
        "high": 691.81,
        "low": 683.33,
        "close": 687.86,
        "quote_volume": 11635172.29078,
        "trades": 130160
      },
      {
        "open_time_utc": "2026-11-09T04:00+00:00",
        "open": 687.87,
        "high": 689.6,
        "low": 673.31,
        "close": 676.0,
        "quote_volume": 21649066.68825,
        "trades": 137871
      },
      {
        "open_time_utc": "2026-11-09T08:00+00:00",
        "open": 676.0,
        "high": 687.0,
        "low": 675.01,
        "close": 683.47,
        "quote_volume": 11570089.41218,
        "trades": 102385
      },
      {
        "open_time_utc": "2026-11-09T12:00+00:00",
        "open": 683.48,
        "high": 691.8,
        "low": 683.3,
        "close": 690.96,
        "quote_volume": 12571276.14497,
        "trades": 100240
      },
      {
        "open_time_utc": "2026-11-09T16:00+00:00",
        "open": 690.97,
        "high": 690.98,
        "low": 684.8,
        "close": 688.17,
        "quote_volume": 8557884.85898,
        "trades": 72336
      },
      {
        "open_time_utc": "2026-11-09T20:00+00:00",
        "open": 688.17,
        "high": 691.5,
        "low": 687.38,
        "close": 691.44,
        "quote_volume": 15103229.00267,
        "trades": 40042
      },
      {
        "open_time_utc": "2026-11-10T00:00+00:00",
        "open": 691.43,
        "high": 692.64,
        "low": 687.5,
        "close": 689.16,
        "quote_volume": 9007564.26995,
        "trades": 132862
      },
      {
        "open_time_utc": "2026-11-10T04:00+00:00",
        "open": 689.17,
        "high": 692.5,
        "low": 688.9,
        "close": 691.09,
        "quote_volume": 10263401.20669,
        "trades": 60880
      },
      {
        "open_time_utc": "2026-11-10T08:00+00:00",
        "open": 691.1,
        "high": 691.37,
        "low": 687.0,
        "close": 688.7,
        "quote_volume": 12338014.69169,
        "trades": 87004
      },
      {
        "open_time_utc": "2026-11-10T12:00+00:00",
        "open": 688.7,
        "high": 691.4,
        "low": 674.74,
        "close": 677.01,
        "quote_volume": 24259566.14108,
        "trades": 172993
      },
      {
        "open_time_utc": "2026-11-10T16:00+00:00",
        "open": 677.01,
        "high": 679.74,
        "low": 670.06,
        "close": 675.21,
        "quote_volume": 15423774.0197,
        "trades": 107248
      },
      {
        "open_time_utc": "2026-11-10T20:00+00:00",
        "open": 675.22,
        "high": 681.01,
        "low": 673.41,
        "close": 680.58,
        "quote_volume": 7433906.70484,
        "trades": 49388
      },
      {
        "open_time_utc": "2026-11-11T00:00+00:00",
        "open": 680.59,
        "high": 684.64,
        "low": 678.0,
        "close": 683.11,
        "quote_volume": 7511497.47256,
        "trades": 76951
      },
      {
        "open_time_utc": "2026-11-11T04:00+00:00",
        "open": 683.11,
        "high": 684.31,
        "low": 676.77,
        "close": 681.77,
        "quote_volume": 10061006.74002,
        "trades": 84213
      },
      {
        "open_time_utc": "2026-11-11T08:00+00:00",
        "open": 681.77,
        "high": 683.51,
        "low": 678.51,
        "close": 681.46,
        "quote_volume": 7285687.71128,
        "trades": 88737
      },
      {
        "open_time_utc": "2026-11-11T12:00+00:00",
        "open": 681.46,
        "high": 686.92,
        "low": 678.7,
        "close": 684.35,
        "quote_volume": 9876049.67802,
        "trades": 113617
      },
      {
        "open_time_utc": "2026-11-11T16:00+00:00",
        "open": 684.36,
        "high": 689.3,
        "low": 683.49,
        "close": 686.27,
        "quote_volume": 10983556.28075,
        "trades": 89076
      },
      {
        "open_time_utc": "2026-11-11T20:00+00:00",
        "open": 686.28,
        "high": 688.0,
        "low": 676.88,
        "close": 679.76,
        "quote_volume": 8556201.55875,
        "trades": 76776
      },
      {
        "open_time_utc": "2026-11-12T00:00+00:00",
        "open": 679.76,
        "high": 682.76,
        "low": 677.21,
        "close": 678.54,
        "quote_volume": 6078009.30117,
        "trades": 71316
      },
      {
        "open_time_utc": "2026-11-12T04:00+00:00",
        "open": 678.54,
        "high": 679.03,
        "low": 670.97,
        "close": 674.19,
        "quote_volume": 7940808.57269,
        "trades": 80096
      },
      {
        "open_time_utc": "2026-11-12T08:00+00:00",
        "open": 674.2,
        "high": 674.71,
        "low": 662.3,
        "close": 664.41,
        "quote_volume": 17287935.29778,
        "trades": 150383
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
        "provider_asset_id": "BNBUSDT",
        "provider_symbol": "BNBUSDT",
        "price_usd": 664.41,
        "pct_24h": -2.324,
        "volume_24h": 61130584.69302,
        "last_updated": null,
        "fetched_at_utc": "2026-11-12T12:05:30+00:00",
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
        "provider_asset_id": "binancecoin",
        "provider_symbol": "BNB",
        "price_usd": 663.8,
        "pct_24h": -2.34162,
        "volume_24h": 558050739.0,
        "last_updated": "2026-11-12T12:04:50.000Z",
        "fetched_at_utc": "2026-11-12T12:05:30+00:00",
        "price_diff_pct": 0.09181077948857086,
        "pct_24h_diff": 0.01761999999999997,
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
        "provider_symbol": "BNB",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-11-12T12:05:30+00:00",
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
    "price": 2022.76,
    "score": -3.540170820946898,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 2010.012,
    "entry_high": 2028.8282799999997,
    "stop_loss": 1975.91,
    "take_profit_1": 2242.9887000000003,
    "take_profit_2": 2332.7082480000004,
    "risk_reward_1": 5.138309368804662,
    "risk_reward_2": 7.200347045539345,
    "pct_24h": -1.548,
    "pct_3d": -4.690194600197906,
    "pct_7d": -15.487685140696483,
    "quote_volume_24h": 360185109.514207,
    "trades_24h": 1695323,
    "high_low_range_24h": 4.489962153195126,
    "rsi_1h": 22.116279069767785,
    "rsi_4h": 29.83418143533956,
    "ema20_4h": 2088.350821427839,
    "ema50_4h": 2160.044471927453,
    "ema20_1d": 2248.757821910613,
    "ema50_1d": 2347.1230160646614,
    "atr_4h": 35.604285714285815,
    "macd_hist_4h": 2.0880615546416266,
    "volume_ratio_24h": 0.6712259072232352,
    "support_level": 2006.0,
    "recent_low_4h_18": 2006.0,
    "recent_high_4h_36": 2254.26,
    "distance_to_support_pct": 0.8354935194416768,
    "binance_trade_url": "https://www.binance.com/en/trade/ETH_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ETH",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ETH",
    "invalidation": "跌破 1975.91 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-06T12:00+00:00",
        "open": 2243.87,
        "high": 2251.0,
        "low": 2210.0,
        "close": 2230.71,
        "quote_volume": 122128121.095463,
        "trades": 515861
      },
      {
        "open_time_utc": "2026-11-06T16:00+00:00",
        "open": 2230.7,
        "high": 2238.34,
        "low": 2216.78,
        "close": 2235.79,
        "quote_volume": 53424614.000412,
        "trades": 288422
      },
      {
        "open_time_utc": "2026-11-06T20:00+00:00",
        "open": 2235.79,
        "high": 2254.26,
        "low": 2225.36,
        "close": 2238.67,
        "quote_volume": 44356648.990599,
        "trades": 137740
      },
      {
        "open_time_utc": "2026-11-07T00:00+00:00",
        "open": 2238.66,
        "high": 2250.74,
        "low": 2238.66,
        "close": 2245.11,
        "quote_volume": 28820476.953365,
        "trades": 128423
      },
      {
        "open_time_utc": "2026-11-07T04:00+00:00",
        "open": 2245.12,
        "high": 2249.88,
        "low": 2240.43,
        "close": 2245.99,
        "quote_volume": 20706644.292582,
        "trades": 71500
      },
      {
        "open_time_utc": "2026-11-07T08:00+00:00",
        "open": 2245.98,
        "high": 2251.54,
        "low": 2242.16,
        "close": 2245.3,
        "quote_volume": 21324142.31035,
        "trades": 83186
      },
      {
        "open_time_utc": "2026-11-07T12:00+00:00",
        "open": 2245.3,
        "high": 2248.11,
        "low": 2232.31,
        "close": 2237.28,
        "quote_volume": 27596776.220211,
        "trades": 95663
      },
      {
        "open_time_utc": "2026-11-07T16:00+00:00",
        "open": 2237.29,
        "high": 2239.71,
        "low": 2229.92,
        "close": 2235.57,
        "quote_volume": 19329538.775744,
        "trades": 64781
      },
      {
        "open_time_utc": "2026-11-07T20:00+00:00",
        "open": 2235.57,
        "high": 2241.37,
        "low": 2223.15,
        "close": 2240.24,
        "quote_volume": 28841162.19148,
        "trades": 103094
      },
      {
        "open_time_utc": "2026-11-08T00:00+00:00",
        "open": 2240.24,
        "high": 2240.24,
        "low": 2229.56,
        "close": 2238.24,
        "quote_volume": 21488498.772505,
        "trades": 69744
      },
      {
        "open_time_utc": "2026-11-08T04:00+00:00",
        "open": 2238.25,
        "high": 2242.49,
        "low": 2232.69,
        "close": 2241.41,
        "quote_volume": 17358359.610342,
        "trades": 54200
      },
      {
        "open_time_utc": "2026-11-08T08:00+00:00",
        "open": 2241.41,
        "high": 2243.37,
        "low": 2233.48,
        "close": 2240.44,
        "quote_volume": 17008794.212979,
        "trades": 105347
      },
      {
        "open_time_utc": "2026-11-08T12:00+00:00",
        "open": 2240.44,
        "high": 2246.0,
        "low": 2235.66,
        "close": 2242.02,
        "quote_volume": 22022088.722326,
        "trades": 76836
      },
      {
        "open_time_utc": "2026-11-08T16:00+00:00",
        "open": 2242.03,
        "high": 2243.56,
        "low": 2225.0,
        "close": 2232.42,
        "quote_volume": 21809301.026761,
        "trades": 101105
      },
      {
        "open_time_utc": "2026-11-08T20:00+00:00",
        "open": 2232.42,
        "high": 2232.43,
        "low": 2060.0,
        "close": 2127.46,
        "quote_volume": 319716261.768781,
        "trades": 957069
      },
      {
        "open_time_utc": "2026-11-09T00:00+00:00",
        "open": 2127.46,
        "high": 2160.5,
        "low": 2117.67,
        "close": 2140.77,
        "quote_volume": 119448489.80761,
        "trades": 611575
      },
      {
        "open_time_utc": "2026-11-09T04:00+00:00",
        "open": 2140.78,
        "high": 2146.75,
        "low": 2083.1,
        "close": 2094.01,
        "quote_volume": 171924516.389144,
        "trades": 610640
      },
      {
        "open_time_utc": "2026-11-09T08:00+00:00",
        "open": 2094.02,
        "high": 2133.84,
        "low": 2089.42,
        "close": 2113.3,
        "quote_volume": 146697281.002352,
        "trades": 560474
      },
      {
        "open_time_utc": "2026-11-09T12:00+00:00",
        "open": 2113.3,
        "high": 2151.9,
        "low": 2113.2,
        "close": 2147.54,
        "quote_volume": 83219942.861717,
        "trades": 352462
      },
      {
        "open_time_utc": "2026-11-09T16:00+00:00",
        "open": 2147.55,
        "high": 2148.24,
        "low": 2117.01,
        "close": 2128.85,
        "quote_volume": 80790697.676349,
        "trades": 247058
      },
      {
        "open_time_utc": "2026-11-09T20:00+00:00",
        "open": 2128.84,
        "high": 2137.3,
        "low": 2122.02,
        "close": 2135.24,
        "quote_volume": 39160326.461936,
        "trades": 150642
      },
      {
        "open_time_utc": "2026-11-10T00:00+00:00",
        "open": 2135.23,
        "high": 2136.77,
        "low": 2108.14,
        "close": 2114.7,
        "quote_volume": 46320358.559043,
        "trades": 231750
      },
      {
        "open_time_utc": "2026-11-10T04:00+00:00",
        "open": 2114.71,
        "high": 2132.07,
        "low": 2113.35,
        "close": 2116.0,
        "quote_volume": 49956280.473978,
        "trades": 200920
      },
      {
        "open_time_utc": "2026-11-10T08:00+00:00",
        "open": 2115.99,
        "high": 2118.52,
        "low": 2084.0,
        "close": 2094.56,
        "quote_volume": 98378508.598696,
        "trades": 398668
      },
      {
        "open_time_utc": "2026-11-10T12:00+00:00",
        "open": 2094.57,
        "high": 2109.09,
        "low": 2006.0,
        "close": 2024.22,
        "quote_volume": 283199683.425678,
        "trades": 832883
      },
      {
        "open_time_utc": "2026-11-10T16:00+00:00",
        "open": 2024.21,
        "high": 2049.38,
        "low": 2009.58,
        "close": 2044.66,
        "quote_volume": 160567703.117647,
        "trades": 485666
      },
      {
        "open_time_utc": "2026-11-10T20:00+00:00",
        "open": 2044.67,
        "high": 2065.02,
        "low": 2039.7,
        "close": 2053.21,
        "quote_volume": 53857433.029378,
        "trades": 174332
      },
      {
        "open_time_utc": "2026-11-11T00:00+00:00",
        "open": 2053.22,
        "high": 2069.53,
        "low": 2043.57,
        "close": 2062.76,
        "quote_volume": 58549005.049903,
        "trades": 261327
      },
      {
        "open_time_utc": "2026-11-11T04:00+00:00",
        "open": 2062.77,
        "high": 2073.41,
        "low": 2052.14,
        "close": 2069.67,
        "quote_volume": 60777158.689143,
        "trades": 229917
      },
      {
        "open_time_utc": "2026-11-11T08:00+00:00",
        "open": 2069.67,
        "high": 2070.7,
        "low": 2047.79,
        "close": 2057.13,
        "quote_volume": 52600782.374698,
        "trades": 252305
      },
      {
        "open_time_utc": "2026-11-11T12:00+00:00",
        "open": 2057.13,
        "high": 2090.63,
        "low": 2044.4,
        "close": 2075.31,
        "quote_volume": 85910011.330208,
        "trades": 393260
      },
      {
        "open_time_utc": "2026-11-11T16:00+00:00",
        "open": 2075.31,
        "high": 2103.78,
        "low": 2068.22,
        "close": 2078.39,
        "quote_volume": 74500958.664531,
        "trades": 297860
      },
      {
        "open_time_utc": "2026-11-11T20:00+00:00",
        "open": 2078.44,
        "high": 2085.11,
        "low": 2035.83,
        "close": 2056.36,
        "quote_volume": 68877649.406674,
        "trades": 265254
      },
      {
        "open_time_utc": "2026-11-12T00:00+00:00",
        "open": 2056.35,
        "high": 2066.42,
        "low": 2047.05,
        "close": 2055.12,
        "quote_volume": 42958926.349761,
        "trades": 238256
      },
      {
        "open_time_utc": "2026-11-12T04:00+00:00",
        "open": 2055.12,
        "high": 2056.73,
        "low": 2040.2,
        "close": 2051.53,
        "quote_volume": 31687867.675767,
        "trades": 187953
      },
      {
        "open_time_utc": "2026-11-12T08:00+00:00",
        "open": 2051.52,
        "high": 2053.28,
        "low": 2013.38,
        "close": 2022.76,
        "quote_volume": 53481471.067264,
        "trades": 300233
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
        "price_usd": 2022.76,
        "pct_24h": -1.548,
        "volume_24h": 360185109.514207,
        "last_updated": null,
        "fetched_at_utc": "2026-11-12T12:05:30+00:00",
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
        "price_usd": 2020.81,
        "pct_24h": -1.51777,
        "volume_24h": 8543888310.0,
        "last_updated": "2026-11-12T12:04:50.000Z",
        "fetched_at_utc": "2026-11-12T12:05:30+00:00",
        "price_diff_pct": 0.0964029346042064,
        "pct_24h_diff": 0.03022999999999998,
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
        "fetched_at_utc": "2026-11-12T12:05:30+00:00",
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
    "symbol": "NEARUSDT",
    "base_asset": "NEAR",
    "price": 3.449,
    "score": -6.057524053057289,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 3.4288440000000002,
    "entry_high": 3.4593469999999993,
    "stop_loss": 3.2918026428571423,
    "take_profit_1": 3.807865,
    "take_profit_2": 3.9601796,
    "risk_reward_1": 2.388618263683694,
    "risk_reward_2": 3.388761033722622,
    "pct_24h": -9.026,
    "pct_3d": -3.335201793721976,
    "pct_7d": -12.461928934010158,
    "quote_volume_24h": 67429465.9845,
    "trades_24h": 268026,
    "high_low_range_24h": 11.484511981297473,
    "rsi_1h": 19.7831978319783,
    "rsi_4h": 40.64837905236905,
    "ema20_4h": 3.6187316542909156,
    "ema50_4h": 3.736982877786993,
    "ema20_1d": 4.033491891338837,
    "ema50_1d": 4.118190482811397,
    "atr_4h": 0.13242857142857137,
    "macd_hist_4h": -0.009934008181615175,
    "volume_ratio_24h": 1.0459365490767114,
    "support_level": 3.422,
    "recent_low_4h_18": 3.422,
    "recent_high_4h_36": 3.827,
    "distance_to_support_pct": 0.7890122735242366,
    "binance_trade_url": "https://www.binance.com/en/trade/NEAR_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ANEARUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=NEAR",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=NEAR",
    "invalidation": "跌破 3.2918026 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-06T12:00+00:00",
        "open": 3.737,
        "high": 3.827,
        "low": 3.684,
        "close": 3.76,
        "quote_volume": 22066057.7282,
        "trades": 83696
      },
      {
        "open_time_utc": "2026-11-06T16:00+00:00",
        "open": 3.759,
        "high": 3.795,
        "low": 3.704,
        "close": 3.737,
        "quote_volume": 7007618.5805,
        "trades": 40461
      },
      {
        "open_time_utc": "2026-11-06T20:00+00:00",
        "open": 3.737,
        "high": 3.765,
        "low": 3.693,
        "close": 3.714,
        "quote_volume": 5576141.408,
        "trades": 25149
      },
      {
        "open_time_utc": "2026-11-07T00:00+00:00",
        "open": 3.714,
        "high": 3.78,
        "low": 3.699,
        "close": 3.752,
        "quote_volume": 5810550.0861,
        "trades": 25321
      },
      {
        "open_time_utc": "2026-11-07T04:00+00:00",
        "open": 3.751,
        "high": 3.776,
        "low": 3.731,
        "close": 3.741,
        "quote_volume": 3728972.1375,
        "trades": 19387
      },
      {
        "open_time_utc": "2026-11-07T08:00+00:00",
        "open": 3.741,
        "high": 3.759,
        "low": 3.675,
        "close": 3.704,
        "quote_volume": 4655070.6389,
        "trades": 19192
      },
      {
        "open_time_utc": "2026-11-07T12:00+00:00",
        "open": 3.705,
        "high": 3.729,
        "low": 3.656,
        "close": 3.682,
        "quote_volume": 8069237.9703,
        "trades": 35265
      },
      {
        "open_time_utc": "2026-11-07T16:00+00:00",
        "open": 3.681,
        "high": 3.686,
        "low": 3.633,
        "close": 3.648,
        "quote_volume": 6337158.7078,
        "trades": 23558
      },
      {
        "open_time_utc": "2026-11-07T20:00+00:00",
        "open": 3.647,
        "high": 3.743,
        "low": 3.621,
        "close": 3.736,
        "quote_volume": 6359612.3808,
        "trades": 30751
      },
      {
        "open_time_utc": "2026-11-08T00:00+00:00",
        "open": 3.736,
        "high": 3.738,
        "low": 3.681,
        "close": 3.706,
        "quote_volume": 3277756.1004,
        "trades": 18578
      },
      {
        "open_time_utc": "2026-11-08T04:00+00:00",
        "open": 3.706,
        "high": 3.724,
        "low": 3.66,
        "close": 3.709,
        "quote_volume": 2388954.7047,
        "trades": 13786
      },
      {
        "open_time_utc": "2026-11-08T08:00+00:00",
        "open": 3.709,
        "high": 3.746,
        "low": 3.684,
        "close": 3.718,
        "quote_volume": 3696936.5551,
        "trades": 19741
      },
      {
        "open_time_utc": "2026-11-08T12:00+00:00",
        "open": 3.719,
        "high": 3.735,
        "low": 3.674,
        "close": 3.701,
        "quote_volume": 4142018.8882,
        "trades": 22477
      },
      {
        "open_time_utc": "2026-11-08T16:00+00:00",
        "open": 3.702,
        "high": 3.713,
        "low": 3.585,
        "close": 3.64,
        "quote_volume": 27858073.1942,
        "trades": 90545
      },
      {
        "open_time_utc": "2026-11-08T20:00+00:00",
        "open": 3.64,
        "high": 3.689,
        "low": 3.446,
        "close": 3.586,
        "quote_volume": 24027796.2602,
        "trades": 108695
      },
      {
        "open_time_utc": "2026-11-09T00:00+00:00",
        "open": 3.586,
        "high": 3.659,
        "low": 3.558,
        "close": 3.614,
        "quote_volume": 8257231.3571,
        "trades": 50506
      },
      {
        "open_time_utc": "2026-11-09T04:00+00:00",
        "open": 3.614,
        "high": 3.638,
        "low": 3.461,
        "close": 3.478,
        "quote_volume": 10426664.3956,
        "trades": 44137
      },
      {
        "open_time_utc": "2026-11-09T08:00+00:00",
        "open": 3.478,
        "high": 3.579,
        "low": 3.458,
        "close": 3.511,
        "quote_volume": 9945826.7444,
        "trades": 49832
      },
      {
        "open_time_utc": "2026-11-09T12:00+00:00",
        "open": 3.512,
        "high": 3.678,
        "low": 3.508,
        "close": 3.675,
        "quote_volume": 15952056.9704,
        "trades": 77212
      },
      {
        "open_time_utc": "2026-11-09T16:00+00:00",
        "open": 3.676,
        "high": 3.68,
        "low": 3.565,
        "close": 3.614,
        "quote_volume": 8878800.1286,
        "trades": 58686
      },
      {
        "open_time_utc": "2026-11-09T20:00+00:00",
        "open": 3.615,
        "high": 3.669,
        "low": 3.6,
        "close": 3.63,
        "quote_volume": 6941832.859,
        "trades": 47677
      },
      {
        "open_time_utc": "2026-11-10T00:00+00:00",
        "open": 3.63,
        "high": 3.653,
        "low": 3.549,
        "close": 3.599,
        "quote_volume": 8046991.7532,
        "trades": 37854
      },
      {
        "open_time_utc": "2026-11-10T04:00+00:00",
        "open": 3.599,
        "high": 3.657,
        "low": 3.591,
        "close": 3.638,
        "quote_volume": 6229508.9608,
        "trades": 32224
      },
      {
        "open_time_utc": "2026-11-10T08:00+00:00",
        "open": 3.637,
        "high": 3.646,
        "low": 3.559,
        "close": 3.611,
        "quote_volume": 7687853.8756,
        "trades": 38519
      },
      {
        "open_time_utc": "2026-11-10T12:00+00:00",
        "open": 3.612,
        "high": 3.765,
        "low": 3.498,
        "close": 3.561,
        "quote_volume": 33917002.1778,
        "trades": 125083
      },
      {
        "open_time_utc": "2026-11-10T16:00+00:00",
        "open": 3.561,
        "high": 3.618,
        "low": 3.471,
        "close": 3.577,
        "quote_volume": 21756300.2941,
        "trades": 79230
      },
      {
        "open_time_utc": "2026-11-10T20:00+00:00",
        "open": 3.578,
        "high": 3.612,
        "low": 3.53,
        "close": 3.587,
        "quote_volume": 6860248.6162,
        "trades": 33507
      },
      {
        "open_time_utc": "2026-11-11T00:00+00:00",
        "open": 3.586,
        "high": 3.724,
        "low": 3.584,
        "close": 3.69,
        "quote_volume": 14906475.5858,
        "trades": 51021
      },
      {
        "open_time_utc": "2026-11-11T04:00+00:00",
        "open": 3.69,
        "high": 3.698,
        "low": 3.577,
        "close": 3.629,
        "quote_volume": 7456950.5697,
        "trades": 34579
      },
      {
        "open_time_utc": "2026-11-11T08:00+00:00",
        "open": 3.63,
        "high": 3.792,
        "low": 3.563,
        "close": 3.787,
        "quote_volume": 16525851.7166,
        "trades": 61196
      },
      {
        "open_time_utc": "2026-11-11T12:00+00:00",
        "open": 3.787,
        "high": 3.809,
        "low": 3.692,
        "close": 3.747,
        "quote_volume": 24668184.9381,
        "trades": 91140
      },
      {
        "open_time_utc": "2026-11-11T16:00+00:00",
        "open": 3.747,
        "high": 3.815,
        "low": 3.688,
        "close": 3.722,
        "quote_volume": 8578799.3372,
        "trades": 46605
      },
      {
        "open_time_utc": "2026-11-11T20:00+00:00",
        "open": 3.723,
        "high": 3.738,
        "low": 3.53,
        "close": 3.586,
        "quote_volume": 14123187.5299,
        "trades": 54664
      },
      {
        "open_time_utc": "2026-11-12T00:00+00:00",
        "open": 3.586,
        "high": 3.63,
        "low": 3.541,
        "close": 3.561,
        "quote_volume": 10295671.1339,
        "trades": 36970
      },
      {
        "open_time_utc": "2026-11-12T04:00+00:00",
        "open": 3.561,
        "high": 3.566,
        "low": 3.493,
        "close": 3.506,
        "quote_volume": 5761122.5437,
        "trades": 21805
      },
      {
        "open_time_utc": "2026-11-12T08:00+00:00",
        "open": 3.505,
        "high": 3.523,
        "low": 3.422,
        "close": 3.449,
        "quote_volume": 9282985.1832,
        "trades": 27773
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
    "data_quality_message": "DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=near&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_OK",
        "provider_asset_id": "NEARUSDT",
        "provider_symbol": "NEARUSDT",
        "price_usd": 3.449,
        "pct_24h": -9.026,
        "volume_24h": 67429465.9845,
        "last_updated": null,
        "fetched_at_utc": "2026-11-12T12:05:30+00:00",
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
        "provider_symbol": "NEAR",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-11-12T12:05:30+00:00",
        "price_diff_pct": null,
        "pct_24h_diff": null,
        "volume_note": "External provider data unavailable.",
        "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=near&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
        "blocking": false,
        "identity_status": "UNCONFIRMED",
        "issues": [
          {
            "provider": "CoinGecko",
            "code": "EXTERNAL_PROVIDER_RATE_LIMITED",
            "severity": "WARNING",
            "blocking": false,
            "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=near&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
            "context": {}
          }
        ]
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
        "fetched_at_utc": "2026-11-12T12:05:30+00:00",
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
        "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=near&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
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
