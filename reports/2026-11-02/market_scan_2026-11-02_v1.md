---
created: 2026-11-02 20:06:22 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: 0df6e273cc57
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-11-02 20:06:22 CST
- Run ID：`20261102_120513_3f2abd52`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：0df6e273cc57
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-11-02T12:05:20.988000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-2.245786833834673; ETH 7d=-2.34176155751179.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- UNIUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- PEPEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ripple&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- TRXUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=tron&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=solana&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=near&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `ZEC` | `WAIT_PULLBACK` | 回踩支撑/4h EMA 附近 | 1,252.71 - 1,254.06 | 1,189.98 | 1,391.15 | 1,446.80 或跌破 4h 关键支撑 | 2.17-3.05 | 只观察 |
| 2 | `UNI` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 7.1459 - 7.1985 | 6.6882 | 8.1403 | 8.6244 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 3 | `ETH` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 2,280.83 - 2,290.14 | 2,175.27 | 2,505.91 | 2,616.12 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 4 | `PEPE` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 4.8148674e-06 - 4.86455e-06 | 4.6672087e-06 | 5.6516e-06 | 5.877664e-06 或跌破 4h 关键支撑 | 4.71-6.02 | 只观察 |
| 5 | `BTC` | `REJECT` | 回踩支撑/4h EMA 附近 | 76,478.63 - 76,667.44 | 75,181.09 | 81,561.15 | 84,823.59 或跌破 4h 关键支撑 | 3.58-5.93 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `ZEC` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 0.08% | 0.00 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `UNI` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.10% | 0.00 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `ETH` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.13% | 0.02 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `PEPE` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.21% | 0.22 pts | EXTERNAL_IDENTITY_AMBIGUOUS, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `BTC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | n/a | n/a | EXTERNAL_PROVIDER_RATE_LIMITED, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. ZEC `ZECUSDT`

![ZECUSDT evidence chart](charts/0df6e273cc57_ZECUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +0.50%，7d +0.99%，4h RSI 45.88，24h 成交额 $108.6M。
- 交易失效条件：跌破 1189.9785 或 4h 收盘重新失守关键支撑。
- 主要风险：BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/ZEC_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=ZEC)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=ZEC)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | ZECUSDT | 1,250.31 | +0.50% | $108.6M | 0.00% | 0.00 pts | 2026-11-02T12:05:43+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_OK | CONFIRMED | no | zcash | 1,249.29 | +0.50% | $567.2M | 0.08% | 0.00 pts | 2026-11-02T12:04:56.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-02T12:05:43+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1,250.31 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +0.50% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +0.99% | 判断短线趋势是否延续 |
| 4h EMA20 | 1,255.26 | 判断短期趋势支撑 |
| 4h EMA50 | 1,250.21 | 判断中期趋势支撑 |
| 1d EMA20 | 1,245.03 | 判断日线趋势 |
| 1d EMA50 | 1,209.52 | 判断日线趋势 |
| 4h RSI14 | 45.88 | 判断是否过热/过弱 |
| 4h ATR14 | 27.3364 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 1,208.10 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1,398.14 | TP/压力参考 |
| 支撑位 | 1,250.21 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `1,250.21`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `1,252.71 - 1,254.06`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1,189.98`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1,391.15`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1,446.80`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-31T20:00+00:00 | 1,273.75 | 1,285.29 | 1,244.14 | 1,251.42 | $12.7M | 51649 |
| 2026-11-01T00:00+00:00 | 1,251.48 | 1,264.00 | 1,238.84 | 1,244.04 | $21.0M | 55929 |
| 2026-11-01T04:00+00:00 | 1,244.00 | 1,255.51 | 1,239.45 | 1,245.53 | $9.5M | 47634 |
| 2026-11-01T08:00+00:00 | 1,245.53 | 1,254.53 | 1,242.00 | 1,242.16 | $13.7M | 69125 |
| 2026-11-01T12:00+00:00 | 1,242.24 | 1,247.78 | 1,219.45 | 1,238.30 | $24.4M | 66621 |
| 2026-11-01T16:00+00:00 | 1,238.28 | 1,240.09 | 1,214.72 | 1,217.83 | $8.8M | 26127 |
| 2026-11-01T20:00+00:00 | 1,217.87 | 1,242.91 | 1,210.62 | 1,234.56 | $10.6M | 36435 |
| 2026-11-02T00:00+00:00 | 1,234.68 | 1,281.20 | 1,220.00 | 1,278.17 | $25.9M | 77940 |
| 2026-11-02T04:00+00:00 | 1,278.17 | 1,284.96 | 1,258.02 | 1,263.00 | $27.3M | 90975 |
| 2026-11-02T08:00+00:00 | 1,262.90 | 1,269.08 | 1,242.90 | 1,250.31 | $11.7M | 45270 |

### 2. UNI `UNIUSDT`

![UNIUSDT evidence chart](charts/0df6e273cc57_UNIUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -0.43%，7d +2.41%，4h RSI 60.30，24h 成交额 $40.1M。
- 交易失效条件：跌破 6.68815 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/UNI_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AUNIUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=UNI)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=UNI)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | UNIUSDT | 7.1770 | -0.43% | $40.1M | 0.00% | 0.00 pts | 2026-11-02T12:05:43+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | uniswap | 7.1700 | -0.43% | $432.6M | 0.10% | 0.00 pts | 2026-11-02T12:04:56.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-02T12:05:43+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 7.1770 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -0.43% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +2.41% | 判断短线趋势是否延续 |
| 4h EMA20 | 7.1316 | 判断短期趋势支撑 |
| 4h EMA50 | 7.0929 | 判断中期趋势支撑 |
| 1d EMA20 | 7.2380 | 判断日线趋势 |
| 1d EMA50 | 7.2177 | 判断日线趋势 |
| 4h RSI14 | 60.30 | 判断是否过热/过弱 |
| 4h ATR14 | 0.16650 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 6.7900 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 7.5210 | TP/压力参考 |
| 支撑位 | 7.1316 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `7.1316`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `7.1459 - 7.1985`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `6.6882`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `8.1403`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `8.6244`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-31T20:00+00:00 | 7.1190 | 7.1850 | 7.0780 | 7.1030 | $3.4M | 12034 |
| 2026-11-01T00:00+00:00 | 7.1020 | 7.1770 | 7.0750 | 7.1080 | $3.0M | 12102 |
| 2026-11-01T04:00+00:00 | 7.1090 | 7.3300 | 7.0210 | 7.2870 | $10.2M | 34747 |
| 2026-11-01T08:00+00:00 | 7.2880 | 7.3170 | 7.2150 | 7.2170 | $10.0M | 55101 |
| 2026-11-01T12:00+00:00 | 7.2170 | 7.4000 | 7.1700 | 7.2550 | $10.7M | 47518 |
| 2026-11-01T16:00+00:00 | 7.2560 | 7.2610 | 7.0600 | 7.1190 | $5.3M | 26787 |
| 2026-11-01T20:00+00:00 | 7.1210 | 7.2650 | 7.1000 | 7.2170 | $2.8M | 15314 |
| 2026-11-02T00:00+00:00 | 7.2170 | 7.3480 | 7.1600 | 7.3010 | $5.1M | 29067 |
| 2026-11-02T04:00+00:00 | 7.3000 | 7.3130 | 7.1330 | 7.1940 | $7.2M | 43077 |
| 2026-11-02T08:00+00:00 | 7.1930 | 7.3220 | 7.1320 | 7.1770 | $9.3M | 34946 |

### 3. ETH `ETHUSDT`

![ETHUSDT evidence chart](charts/0df6e273cc57_ETHUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +0.75%，7d -1.61%，4h RSI 69.77，24h 成交额 $457.7M。
- 交易失效条件：跌破 2175.274 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/ETH_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=ETH)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=ETH)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | ETHUSDT | 2,286.62 | +0.75% | $457.7M | 0.00% | 0.00 pts | 2026-11-02T12:05:43+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ethereum | 2,283.75 | +0.73% | $8.57B | 0.13% | 0.02 pts | 2026-11-02T12:04:56.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-02T12:05:43+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 2,286.62 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +0.75% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -1.61% | 判断短线趋势是否延续 |
| 4h EMA20 | 2,276.28 | 判断短期趋势支撑 |
| 4h EMA50 | 2,302.71 | 判断中期趋势支撑 |
| 1d EMA20 | 2,370.28 | 判断日线趋势 |
| 1d EMA50 | 2,422.78 | 判断日线趋势 |
| 4h RSI14 | 69.77 | 判断是否过热/过弱 |
| 4h ATR14 | 19.8036 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 2,208.40 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 2,391.55 | TP/压力参考 |
| 支撑位 | 2,276.28 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `2,276.28`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `2,280.83 - 2,290.14`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `2,175.27`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `2,505.91`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `2,616.12`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-31T20:00+00:00 | 2,254.69 | 2,268.76 | 2,251.36 | 2,255.66 | $31.8M | 112286 |
| 2026-11-01T00:00+00:00 | 2,255.65 | 2,276.31 | 2,254.60 | 2,268.43 | $29.8M | 116912 |
| 2026-11-01T04:00+00:00 | 2,268.43 | 2,274.35 | 2,264.90 | 2,270.30 | $23.0M | 79544 |
| 2026-11-01T08:00+00:00 | 2,270.30 | 2,278.00 | 2,266.88 | 2,270.32 | $40.5M | 177942 |
| 2026-11-01T12:00+00:00 | 2,270.32 | 2,273.22 | 2,255.31 | 2,266.97 | $40.6M | 170917 |
| 2026-11-01T16:00+00:00 | 2,266.97 | 2,271.77 | 2,254.65 | 2,259.30 | $29.1M | 98013 |
| 2026-11-01T20:00+00:00 | 2,259.31 | 2,277.81 | 2,247.84 | 2,275.31 | $41.3M | 157018 |
| 2026-11-02T00:00+00:00 | 2,275.30 | 2,317.84 | 2,268.47 | 2,309.25 | $142.9M | 441288 |
| 2026-11-02T04:00+00:00 | 2,309.26 | 2,311.00 | 2,278.50 | 2,284.62 | $92.8M | 187648 |
| 2026-11-02T08:00+00:00 | 2,284.61 | 2,304.43 | 2,282.63 | 2,286.62 | $110.7M | 249466 |

### 4. PEPE `PEPEUSDT`

![PEPEUSDT evidence chart](charts/0df6e273cc57_PEPEUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -1.42%，7d +11.49%，4h RSI 45.12，24h 成交额 $33.9M。
- 交易失效条件：跌破 4.6672087e-06 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | PEPEUSDT | 4.85e-06 | -1.42% | $33.9M | 0.00% | 0.00 pts | 2026-11-02T12:05:43+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | pepe | 4.84e-06 | -1.65% | $307.4M | 0.21% | 0.22 pts | 2026-11-02T12:04:56.000Z | EXTERNAL_IDENTITY_AMBIGUOUS | [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-02T12:05:43+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 4.85e-06 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -1.42% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +11.49% | 判断短线趋势是否延续 |
| 4h EMA20 | 4.9203963e-06 | 判断短期趋势支撑 |
| 4h EMA50 | 4.8052569e-06 | 判断中期趋势支撑 |
| 1d EMA20 | 4.5317271e-06 | 判断日线趋势 |
| 1d EMA50 | 4.2316799e-06 | 判断日线趋势 |
| 4h RSI14 | 45.12 | 判断是否过热/过弱 |
| 4h ATR14 | 1.5e-07 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 4.77e-06 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 5.68e-06 | TP/压力参考 |
| 支撑位 | 4.8052569e-06 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `4.8052569e-06`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `4.8148674e-06 - 4.86455e-06`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `4.6672087e-06`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `5.6516e-06`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `5.877664e-06`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-31T20:00+00:00 | 5.01e-06 | 5.07e-06 | 4.97e-06 | 5e-06 | $4.4M | 19078 |
| 2026-11-01T00:00+00:00 | 5e-06 | 5.1e-06 | 4.98e-06 | 5.05e-06 | $7.2M | 33108 |
| 2026-11-01T04:00+00:00 | 5.05e-06 | 5.05e-06 | 4.91e-06 | 5.01e-06 | $8.4M | 37433 |
| 2026-11-01T08:00+00:00 | 5e-06 | 5.05e-06 | 4.89e-06 | 4.91e-06 | $8.8M | 49288 |
| 2026-11-01T12:00+00:00 | 4.92e-06 | 4.95e-06 | 4.8e-06 | 4.82e-06 | $9.6M | 41446 |
| 2026-11-01T16:00+00:00 | 4.81e-06 | 4.92e-06 | 4.81e-06 | 4.9e-06 | $3.0M | 16271 |
| 2026-11-01T20:00+00:00 | 4.9e-06 | 4.94e-06 | 4.82e-06 | 4.88e-06 | $2.7M | 15480 |
| 2026-11-02T00:00+00:00 | 4.89e-06 | 5e-06 | 4.86e-06 | 4.92e-06 | $6.0M | 25602 |
| 2026-11-02T04:00+00:00 | 4.92e-06 | 4.95e-06 | 4.77e-06 | 4.82e-06 | $7.1M | 24512 |
| 2026-11-02T08:00+00:00 | 4.81e-06 | 4.91e-06 | 4.81e-06 | 4.85e-06 | $5.6M | 20644 |

### 5. BTC `BTCUSDT`

![BTCUSDT evidence chart](charts/0df6e273cc57_BTCUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -0.14%，7d -3.04%，4h RSI 63.31，24h 成交额 $639.9M。
- 交易失效条件：跌破 75181.09 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/BTC_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=BTC)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=BTC)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | BTCUSDT | 77,894.16 | -0.14% | $639.9M | 0.00% | 0.00 pts | 2026-11-02T12:05:43+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-02T12:05:43+00:00 | EXTERNAL_PROVIDER_RATE_LIMITED | Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429 |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-02T12:05:43+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 77,894.16 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -0.14% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -3.04% | 判断短线趋势是否延续 |
| 4h EMA20 | 78,216.79 | 判断短期趋势支撑 |
| 4h EMA50 | 79,127.72 | 判断中期趋势支撑 |
| 1d EMA20 | 80,491.44 | 判断日线趋势 |
| 1d EMA50 | 80,397.04 | 判断日线趋势 |
| 4h RSI14 | 63.31 | 判断是否过热/过弱 |
| 4h ATR14 | 487.81 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 76,325.98 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 81,971.00 | TP/压力参考 |
| 支撑位 | 76,325.98 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `76,325.98`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `76,478.63 - 76,667.44`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `75,181.09`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `81,561.15`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `84,823.59`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-31T20:00+00:00 | 77,588.83 | 77,764.01 | 77,450.00 | 77,582.02 | $39.7M | 119842 |
| 2026-11-01T00:00+00:00 | 77,582.02 | 77,897.03 | 77,517.20 | 77,802.00 | $60.4M | 146370 |
| 2026-11-01T04:00+00:00 | 77,802.01 | 78,068.00 | 77,721.14 | 77,991.28 | $99.5M | 156844 |
| 2026-11-01T08:00+00:00 | 77,991.28 | 78,285.00 | 77,913.66 | 77,962.62 | $107.3M | 212037 |
| 2026-11-01T12:00+00:00 | 77,962.63 | 78,138.01 | 77,749.09 | 77,988.03 | $92.3M | 240891 |
| 2026-11-01T16:00+00:00 | 77,988.03 | 78,172.70 | 77,622.81 | 77,799.29 | $69.1M | 158809 |
| 2026-11-01T20:00+00:00 | 77,799.29 | 78,422.23 | 77,620.00 | 78,354.00 | $81.6M | 232257 |
| 2026-11-02T00:00+00:00 | 78,354.01 | 78,878.01 | 78,044.11 | 78,634.01 | $142.9M | 398878 |
| 2026-11-02T04:00+00:00 | 78,634.01 | 78,723.76 | 77,926.70 | 78,113.85 | $103.7M | 268258 |
| 2026-11-02T08:00+00:00 | 78,113.85 | 78,405.66 | 77,788.07 | 77,894.16 | $150.7M | 285376 |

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
    "symbol": "ZECUSDT",
    "base_asset": "ZEC",
    "price": 1250.31,
    "score": 25.009683961242843,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 1252.7090118098122,
    "entry_high": 1254.0609299999999,
    "stop_loss": 1189.9785,
    "take_profit_1": 1391.1493,
    "take_profit_2": 1446.795272,
    "risk_reward_1": 2.172717186889435,
    "risk_reward_2": 3.050324333381711,
    "pct_24h": 0.503,
    "pct_3d": 0.1610189858207045,
    "pct_7d": 0.991082679073374,
    "quote_volume_24h": 108575819.70557,
    "trades_24h": 341523,
    "high_low_range_24h": 6.140655201467027,
    "rsi_1h": 54.66752432258581,
    "rsi_4h": 45.877330936868105,
    "ema20_4h": 1255.2597715217696,
    "ema50_4h": 1250.2085946205711,
    "ema20_1d": 1245.0315634338951,
    "ema50_1d": 1209.5162621493757,
    "atr_4h": 27.33642857142854,
    "macd_hist_4h": -0.23143437411193712,
    "volume_ratio_24h": 0.6465855187441886,
    "support_level": 1250.2085946205711,
    "recent_low_4h_18": 1208.1,
    "recent_high_4h_36": 1398.14,
    "distance_to_support_pct": 0.008111076812711282,
    "binance_trade_url": "https://www.binance.com/en/trade/ZEC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ZEC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ZEC",
    "invalidation": "跌破 1189.9785 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-27T12:00+00:00",
        "open": 1249.47,
        "high": 1298.9,
        "low": 1245.75,
        "close": 1293.51,
        "quote_volume": 36231995.07036,
        "trades": 96127
      },
      {
        "open_time_utc": "2026-10-27T16:00+00:00",
        "open": 1293.5,
        "high": 1318.31,
        "low": 1286.0,
        "close": 1299.07,
        "quote_volume": 43768139.30058,
        "trades": 261223
      },
      {
        "open_time_utc": "2026-10-27T20:00+00:00",
        "open": 1299.07,
        "high": 1326.68,
        "low": 1291.16,
        "close": 1309.6,
        "quote_volume": 18442424.89036,
        "trades": 63488
      },
      {
        "open_time_utc": "2026-10-28T00:00+00:00",
        "open": 1309.5,
        "high": 1327.45,
        "low": 1291.77,
        "close": 1322.67,
        "quote_volume": 22526071.7837,
        "trades": 72233
      },
      {
        "open_time_utc": "2026-10-28T04:00+00:00",
        "open": 1322.63,
        "high": 1330.95,
        "low": 1302.32,
        "close": 1311.32,
        "quote_volume": 18692858.60942,
        "trades": 70497
      },
      {
        "open_time_utc": "2026-10-28T08:00+00:00",
        "open": 1311.18,
        "high": 1327.04,
        "low": 1298.11,
        "close": 1302.06,
        "quote_volume": 15751353.62367,
        "trades": 46521
      },
      {
        "open_time_utc": "2026-10-28T12:00+00:00",
        "open": 1302.06,
        "high": 1302.6,
        "low": 1265.02,
        "close": 1276.0,
        "quote_volume": 30460464.65255,
        "trades": 99474
      },
      {
        "open_time_utc": "2026-10-28T16:00+00:00",
        "open": 1276.0,
        "high": 1300.33,
        "low": 1263.89,
        "close": 1299.25,
        "quote_volume": 29603087.27888,
        "trades": 106979
      },
      {
        "open_time_utc": "2026-10-28T20:00+00:00",
        "open": 1299.22,
        "high": 1319.32,
        "low": 1283.0,
        "close": 1311.01,
        "quote_volume": 35640989.74357,
        "trades": 150104
      },
      {
        "open_time_utc": "2026-10-29T00:00+00:00",
        "open": 1311.08,
        "high": 1317.14,
        "low": 1230.4,
        "close": 1239.9,
        "quote_volume": 45107063.01137,
        "trades": 193229
      },
      {
        "open_time_utc": "2026-10-29T04:00+00:00",
        "open": 1239.89,
        "high": 1256.72,
        "low": 1234.18,
        "close": 1240.52,
        "quote_volume": 17485744.41312,
        "trades": 67873
      },
      {
        "open_time_utc": "2026-10-29T08:00+00:00",
        "open": 1240.57,
        "high": 1276.07,
        "low": 1237.68,
        "close": 1274.31,
        "quote_volume": 19588305.05245,
        "trades": 62532
      },
      {
        "open_time_utc": "2026-10-29T12:00+00:00",
        "open": 1274.4,
        "high": 1363.0,
        "low": 1261.63,
        "close": 1358.27,
        "quote_volume": 54952242.20986,
        "trades": 135898
      },
      {
        "open_time_utc": "2026-10-29T16:00+00:00",
        "open": 1358.28,
        "high": 1398.14,
        "low": 1308.35,
        "close": 1327.72,
        "quote_volume": 59744739.2726,
        "trades": 146356
      },
      {
        "open_time_utc": "2026-10-29T20:00+00:00",
        "open": 1327.8,
        "high": 1328.98,
        "low": 1207.0,
        "close": 1223.0,
        "quote_volume": 96425038.82746,
        "trades": 274764
      },
      {
        "open_time_utc": "2026-10-30T00:00+00:00",
        "open": 1222.99,
        "high": 1287.85,
        "low": 1180.0,
        "close": 1279.9,
        "quote_volume": 65623608.93834,
        "trades": 252574
      },
      {
        "open_time_utc": "2026-10-30T04:00+00:00",
        "open": 1279.84,
        "high": 1290.5,
        "low": 1245.11,
        "close": 1250.88,
        "quote_volume": 22974697.17639,
        "trades": 86898
      },
      {
        "open_time_utc": "2026-10-30T08:00+00:00",
        "open": 1250.73,
        "high": 1277.12,
        "low": 1232.3,
        "close": 1239.68,
        "quote_volume": 18107490.89293,
        "trades": 75851
      },
      {
        "open_time_utc": "2026-10-30T12:00+00:00",
        "open": 1239.31,
        "high": 1261.31,
        "low": 1215.73,
        "close": 1227.4,
        "quote_volume": 34980859.22308,
        "trades": 124073
      },
      {
        "open_time_utc": "2026-10-30T16:00+00:00",
        "open": 1227.43,
        "high": 1243.87,
        "low": 1208.1,
        "close": 1229.81,
        "quote_volume": 23759219.32505,
        "trades": 109082
      },
      {
        "open_time_utc": "2026-10-30T20:00+00:00",
        "open": 1229.72,
        "high": 1273.0,
        "low": 1220.79,
        "close": 1269.94,
        "quote_volume": 11571635.88454,
        "trades": 43540
      },
      {
        "open_time_utc": "2026-10-31T00:00+00:00",
        "open": 1269.92,
        "high": 1297.77,
        "low": 1262.7,
        "close": 1264.99,
        "quote_volume": 23435224.18565,
        "trades": 97814
      },
      {
        "open_time_utc": "2026-10-31T04:00+00:00",
        "open": 1265.0,
        "high": 1277.47,
        "low": 1254.15,
        "close": 1272.66,
        "quote_volume": 10981300.80988,
        "trades": 68286
      },
      {
        "open_time_utc": "2026-10-31T08:00+00:00",
        "open": 1272.69,
        "high": 1289.0,
        "low": 1260.43,
        "close": 1281.69,
        "quote_volume": 12987796.42805,
        "trades": 52049
      },
      {
        "open_time_utc": "2026-10-31T12:00+00:00",
        "open": 1281.56,
        "high": 1290.83,
        "low": 1273.2,
        "close": 1284.84,
        "quote_volume": 13429209.46015,
        "trades": 54348
      },
      {
        "open_time_utc": "2026-10-31T16:00+00:00",
        "open": 1284.85,
        "high": 1288.41,
        "low": 1270.43,
        "close": 1273.76,
        "quote_volume": 7762152.76471,
        "trades": 33569
      },
      {
        "open_time_utc": "2026-10-31T20:00+00:00",
        "open": 1273.75,
        "high": 1285.29,
        "low": 1244.14,
        "close": 1251.42,
        "quote_volume": 12687282.83911,
        "trades": 51649
      },
      {
        "open_time_utc": "2026-11-01T00:00+00:00",
        "open": 1251.48,
        "high": 1264.0,
        "low": 1238.84,
        "close": 1244.04,
        "quote_volume": 21030183.38082,
        "trades": 55929
      },
      {
        "open_time_utc": "2026-11-01T04:00+00:00",
        "open": 1244.0,
        "high": 1255.51,
        "low": 1239.45,
        "close": 1245.53,
        "quote_volume": 9462020.54437,
        "trades": 47634
      },
      {
        "open_time_utc": "2026-11-01T08:00+00:00",
        "open": 1245.53,
        "high": 1254.53,
        "low": 1242.0,
        "close": 1242.16,
        "quote_volume": 13721755.49222,
        "trades": 69125
      },
      {
        "open_time_utc": "2026-11-01T12:00+00:00",
        "open": 1242.24,
        "high": 1247.78,
        "low": 1219.45,
        "close": 1238.3,
        "quote_volume": 24408452.69749,
        "trades": 66621
      },
      {
        "open_time_utc": "2026-11-01T16:00+00:00",
        "open": 1238.28,
        "high": 1240.09,
        "low": 1214.72,
        "close": 1217.83,
        "quote_volume": 8801165.08268,
        "trades": 26127
      },
      {
        "open_time_utc": "2026-11-01T20:00+00:00",
        "open": 1217.87,
        "high": 1242.91,
        "low": 1210.62,
        "close": 1234.56,
        "quote_volume": 10647921.10771,
        "trades": 36435
      },
      {
        "open_time_utc": "2026-11-02T00:00+00:00",
        "open": 1234.68,
        "high": 1281.2,
        "low": 1220.0,
        "close": 1278.17,
        "quote_volume": 25944722.39452,
        "trades": 77940
      },
      {
        "open_time_utc": "2026-11-02T04:00+00:00",
        "open": 1278.17,
        "high": 1284.96,
        "low": 1258.02,
        "close": 1263.0,
        "quote_volume": 27315822.93672,
        "trades": 90975
      },
      {
        "open_time_utc": "2026-11-02T08:00+00:00",
        "open": 1262.9,
        "high": 1269.08,
        "low": 1242.9,
        "close": 1250.31,
        "quote_volume": 11744321.13205,
        "trades": 45270
      }
    ],
    "risks": [
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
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
        "price_usd": 1250.31,
        "pct_24h": 0.503,
        "volume_24h": 108575819.70557,
        "last_updated": null,
        "fetched_at_utc": "2026-11-02T12:05:43+00:00",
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
              "row_index": 29,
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
              "row_index": 30,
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
        "price_usd": 1249.29,
        "pct_24h": 0.50324,
        "volume_24h": 567220731.0,
        "last_updated": "2026-11-02T12:04:56.000Z",
        "fetched_at_utc": "2026-11-02T12:05:43+00:00",
        "price_diff_pct": 0.08157976821748061,
        "pct_24h_diff": 0.00024000000000001798,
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
        "fetched_at_utc": "2026-11-02T12:05:43+00:00",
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
          "row_index": 29,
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
          "row_index": 30,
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
    "rank": 2,
    "symbol": "UNIUSDT",
    "base_asset": "UNI",
    "price": 7.177,
    "score": 38.72817797215947,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 7.145899945585426,
    "entry_high": 7.198530999999999,
    "stop_loss": 6.68815,
    "take_profit_1": 8.140346418378138,
    "take_profit_2": 8.624411891170851,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": -0.43,
    "pct_3d": 3.2513307437778804,
    "pct_7d": 2.4115296803652875,
    "quote_volume_24h": 40099073.20189,
    "trades_24h": 195890,
    "high_low_range_24h": 4.815864022662897,
    "rsi_1h": 49.722735674676514,
    "rsi_4h": 60.29882604055493,
    "ema20_4h": 7.131636672240944,
    "ema50_4h": 7.092915239247854,
    "ema20_1d": 7.23799459031367,
    "ema50_1d": 7.217670578162694,
    "atr_4h": 0.1664999999999999,
    "macd_hist_4h": 0.013001134254032862,
    "volume_ratio_24h": 0.8490507936434918,
    "support_level": 7.131636672240944,
    "recent_low_4h_18": 6.79,
    "recent_high_4h_36": 7.521,
    "distance_to_support_pct": 0.6360857941014597,
    "binance_trade_url": "https://www.binance.com/en/trade/UNI_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AUNIUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=UNI",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=UNI",
    "invalidation": "跌破 6.68815 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      }
    ],
    "risks": [
      "日线趋势未完全确认",
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "24h 动量未确认",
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
        "price_usd": 7.177,
        "pct_24h": -0.43,
        "volume_24h": 40099073.20189,
        "last_updated": null,
        "fetched_at_utc": "2026-11-02T12:05:43+00:00",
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
        "price_usd": 7.17,
        "pct_24h": -0.42702,
        "volume_24h": 432590433.0,
        "last_updated": "2026-11-02T12:04:56.000Z",
        "fetched_at_utc": "2026-11-02T12:05:43+00:00",
        "price_diff_pct": 0.09753378849100841,
        "pct_24h_diff": 0.0029799999999999827,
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
        "fetched_at_utc": "2026-11-02T12:05:43+00:00",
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
    "rank": 3,
    "symbol": "ETHUSDT",
    "base_asset": "ETH",
    "price": 2286.62,
    "score": 25.588086066496437,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 2280.8315276724397,
    "entry_high": 2290.1414697329733,
    "stop_loss": 2175.274,
    "take_profit_1": 2505.9114961081204,
    "take_profit_2": 2616.1239948108273,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 0.752,
    "pct_3d": 2.3128241152966744,
    "pct_7d": -1.6084337349397626,
    "quote_volume_24h": 457718552.827143,
    "trades_24h": 1308700,
    "high_low_range_24h": 3.1141006477329425,
    "rsi_1h": 60.546838297472405,
    "rsi_4h": 69.7676390773405,
    "ema20_4h": 2276.2789697329736,
    "ema50_4h": 2302.7076391641413,
    "ema20_1d": 2370.2777188274335,
    "ema50_1d": 2422.776654364004,
    "atr_4h": 19.803571428571363,
    "macd_hist_4h": 7.5222829767628685,
    "volume_ratio_24h": 0.8192905478657123,
    "support_level": 2276.2789697329736,
    "recent_low_4h_18": 2208.4,
    "recent_high_4h_36": 2391.55,
    "distance_to_support_pct": 0.4542953831462748,
    "binance_trade_url": "https://www.binance.com/en/trade/ETH_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ETH",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ETH",
    "invalidation": "跌破 2175.274 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
        "provider_asset_id": "ETHUSDT",
        "provider_symbol": "ETHUSDT",
        "price_usd": 2286.62,
        "pct_24h": 0.752,
        "volume_24h": 457718552.827143,
        "last_updated": null,
        "fetched_at_utc": "2026-11-02T12:05:43+00:00",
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
        "price_usd": 2283.75,
        "pct_24h": 0.72812,
        "volume_24h": 8572960480.0,
        "last_updated": "2026-11-02T12:04:56.000Z",
        "fetched_at_utc": "2026-11-02T12:05:43+00:00",
        "price_diff_pct": 0.12551276556663943,
        "pct_24h_diff": 0.023880000000000012,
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
        "fetched_at_utc": "2026-11-02T12:05:43+00:00",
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
    "symbol": "PEPEUSDT",
    "base_asset": "PEPE",
    "price": 4.85e-06,
    "score": 21.366711525449745,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 4.8148673703072005e-06,
    "entry_high": 4.86455e-06,
    "stop_loss": 4.667208685153599e-06,
    "take_profit_1": 5.651599999999999e-06,
    "take_profit_2": 5.8776639999999995e-06,
    "risk_reward_1": 4.70661631795013,
    "risk_reward_2": 6.017132259979113,
    "pct_24h": -1.423,
    "pct_3d": -9.51492537313433,
    "pct_7d": 11.494252873563227,
    "quote_volume_24h": 33862578.34025138,
    "trades_24h": 142746,
    "high_low_range_24h": 4.8218029350104885,
    "rsi_1h": 43.3333333333334,
    "rsi_4h": 45.1219512195122,
    "ema20_4h": 4.920396346914947e-06,
    "ema50_4h": 4.805256856594012e-06,
    "ema20_1d": 4.531727077147267e-06,
    "ema50_1d": 4.231679859579436e-06,
    "atr_4h": 1.5000000000000026e-07,
    "macd_hist_4h": -3.404886091602605e-08,
    "volume_ratio_24h": 0.320291054734751,
    "support_level": 4.805256856594012e-06,
    "recent_low_4h_18": 4.77e-06,
    "recent_high_4h_36": 5.68e-06,
    "distance_to_support_pct": 0.9311290684615336,
    "binance_trade_url": "https://www.binance.com/en/trade/PEPE_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=PEPE",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=PEPE",
    "invalidation": "跌破 4.6672087e-06 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
        "price_usd": 4.85e-06,
        "pct_24h": -1.423,
        "volume_24h": 33862578.34025138,
        "last_updated": null,
        "fetched_at_utc": "2026-11-02T12:05:43+00:00",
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
        "price_usd": 4.84e-06,
        "pct_24h": -1.64708,
        "volume_24h": 307386594.0,
        "last_updated": "2026-11-02T12:04:56.000Z",
        "fetched_at_utc": "2026-11-02T12:05:43+00:00",
        "price_diff_pct": 0.2061855670103073,
        "pct_24h_diff": 0.22408000000000006,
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
        "fetched_at_utc": "2026-11-02T12:05:43+00:00",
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
    "rank": 5,
    "symbol": "BTCUSDT",
    "base_asset": "BTC",
    "price": 77894.16,
    "score": 18.415971296211282,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 76478.63196,
    "entry_high": 76667.4445,
    "stop_loss": 75181.0903,
    "take_profit_1": 81561.145,
    "take_profit_2": 84823.5908,
    "risk_reward_1": 3.5835440841526056,
    "risk_reward_2": 5.927342820934361,
    "pct_24h": -0.141,
    "pct_3d": 0.5395337791049393,
    "pct_7d": -3.0355629730404954,
    "quote_volume_24h": 639923883.0190436,
    "trades_24h": 1584852,
    "high_low_range_24h": 1.6207291935068202,
    "rsi_1h": 50.09767650923181,
    "rsi_4h": 63.30843666065719,
    "ema20_4h": 78216.78989666919,
    "ema50_4h": 79127.72177689802,
    "ema20_1d": 80491.43819099964,
    "ema50_1d": 80397.04304686925,
    "atr_4h": 487.8064285714271,
    "macd_hist_4h": 159.33637449928767,
    "volume_ratio_24h": 0.5195430357305338,
    "support_level": 76325.98,
    "recent_low_4h_18": 76325.98,
    "recent_high_4h_36": 81971.0,
    "distance_to_support_pct": 2.054582201237376,
    "binance_trade_url": "https://www.binance.com/en/trade/BTC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BTC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BTC",
    "invalidation": "跌破 75181.09 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
    "data_quality_message": "DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_OK",
        "provider_asset_id": "BTCUSDT",
        "provider_symbol": "BTCUSDT",
        "price_usd": 77894.16,
        "pct_24h": -0.141,
        "volume_24h": 639923883.0190436,
        "last_updated": null,
        "fetched_at_utc": "2026-11-02T12:05:43+00:00",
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
        "fetched_at_utc": "2026-11-02T12:05:43+00:00",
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
        "fetched_at_utc": "2026-11-02T12:05:43+00:00",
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
  }
]
```
