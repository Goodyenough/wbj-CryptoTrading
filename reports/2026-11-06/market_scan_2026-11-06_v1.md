---
created: 2026-11-06 20:07:55 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: b2de070e67d4
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-11-06 20:07:55 CST
- Run ID：`20261106_120503_c549a927`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：b2de070e67d4
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-11-06T12:06:18.457000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-2.4411256093422096; ETH 7d=-0.6710664719745352.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- PEPEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XAUTUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=solana&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- UNIUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=uniswap&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SUIUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=sui&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- DOGEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=dogecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `ZEC` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 1,268.28 - 1,295.17 | 1,141.50 | 1,562.19 | 1,702.43 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 2 | `PEPE` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 4.9223246e-06 - 5.0579996e-06 | 4.56055e-06 | 5.8493862e-06 | 6.2789983e-06 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 3 | `XAUT` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 4,037.24 - 4,057.96 | 3,837.17 | 4,468.48 | 4,678.92 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 4 | `ETH` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 2,210.69 - 2,243.67 | 2,165.75 | 2,437.75 | 2,535.26 或跌破 4h 关键支撑 | 3.43-5.01 | 只观察 |
| 5 | `BTC` | `REJECT` | 回踩支撑/4h EMA 附近 | 75,358.84 - 76,135.74 | 74,080.29 | 80,790.03 | 84,021.63 或跌破 4h 关键支撑 | 3.03-4.96 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `ZEC` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 0.04% | 0.20 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `PEPE` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.39% | 0.02 pts | EXTERNAL_IDENTITY_AMBIGUOUS, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `XAUT` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.05% | 0.00 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `ETH` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.17% | 0.00 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `BTC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.10% | 0.01 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. ZEC `ZECUSDT`

![ZECUSDT evidence chart](charts/b2de070e67d4_ZECUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -1.91%，7d +3.44%，4h RSI 64.42，24h 成交额 $290.1M。
- 交易失效条件：跌破 1141.4968 或 4h 收盘重新失守关键支撑。
- 主要风险：BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/ZEC_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=ZEC)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=ZEC)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | ZECUSDT | 1,291.30 | -1.91% | $290.1M | 0.00% | 0.00 pts | 2026-11-06T12:07:19+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_OK | CONFIRMED | no | zcash | 1,290.77 | -1.71% | $1.35B | 0.04% | 0.20 pts | 2026-11-06T12:06:47.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-06T12:07:19+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1,291.30 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -1.91% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +3.44% | 判断短线趋势是否延续 |
| 4h EMA20 | 1,265.75 | 判断短期趋势支撑 |
| 4h EMA50 | 1,252.50 | 判断中期趋势支撑 |
| 1d EMA20 | 1,243.11 | 判断日线趋势 |
| 1d EMA50 | 1,213.37 | 判断日线趋势 |
| 4h RSI14 | 64.42 | 判断是否过热/过弱 |
| 4h ATR14 | 56.8243 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 1,158.88 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1,351.55 | TP/压力参考 |
| 支撑位 | 1,265.75 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `1,265.75`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `1,268.28 - 1,295.17`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1,141.50`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1,562.19`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1,702.43`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-04T20:00+00:00 | 1,276.58 | 1,322.66 | 1,272.81 | 1,296.78 | $21.5M | 63777 |
| 2026-11-05T00:00+00:00 | 1,296.78 | 1,329.21 | 1,284.00 | 1,313.36 | $18.7M | 61226 |
| 2026-11-05T04:00+00:00 | 1,313.54 | 1,335.22 | 1,310.40 | 1,318.14 | $15.3M | 54071 |
| 2026-11-05T08:00+00:00 | 1,318.22 | 1,332.51 | 1,313.64 | 1,319.53 | $11.8M | 46734 |
| 2026-11-05T12:00+00:00 | 1,319.52 | 1,325.00 | 1,213.33 | 1,238.10 | $69.0M | 177590 |
| 2026-11-05T16:00+00:00 | 1,238.10 | 1,289.79 | 1,220.45 | 1,248.52 | $70.0M | 279157 |
| 2026-11-05T20:00+00:00 | 1,248.53 | 1,288.00 | 1,233.41 | 1,281.11 | $50.7M | 147675 |
| 2026-11-06T00:00+00:00 | 1,281.11 | 1,333.34 | 1,276.38 | 1,282.18 | $49.3M | 174274 |
| 2026-11-06T04:00+00:00 | 1,282.19 | 1,288.32 | 1,247.83 | 1,265.11 | $27.4M | 87126 |
| 2026-11-06T08:00+00:00 | 1,265.22 | 1,297.86 | 1,256.65 | 1,291.30 | $23.8M | 94845 |

### 2. PEPE `PEPEUSDT`

![PEPEUSDT evidence chart](charts/b2de070e67d4_PEPEUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +3.04%，7d -5.41%，4h RSI 59.12，24h 成交额 $67.8M。
- 交易失效条件：跌破 4.56055e-06 或 4h 收盘重新失守关键支撑。
- 主要风险：BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/PEPE_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=PEPE)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=PEPE)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | PEPEUSDT | 5.07e-06 | +3.04% | $67.8M | 0.00% | 0.00 pts | 2026-11-06T12:07:19+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | pepe | 5.09e-06 | +3.02% | $490.9M | 0.39% | 0.02 pts | 2026-11-06T12:06:47.000Z | EXTERNAL_IDENTITY_AMBIGUOUS | [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-06T12:07:19+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 5.07e-06 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +3.04% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -5.41% | 判断短线趋势是否延续 |
| 4h EMA20 | 4.9124996e-06 | 判断短期趋势支撑 |
| 4h EMA50 | 4.8596707e-06 | 判断中期趋势支撑 |
| 1d EMA20 | 4.6389264e-06 | 判断日线趋势 |
| 1d EMA50 | 4.3239513e-06 | 判断日线趋势 |
| 4h RSI14 | 59.12 | 判断是否过热/过弱 |
| 4h ATR14 | 2.0785714e-07 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 4.63e-06 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 5.33e-06 | TP/压力参考 |
| 支撑位 | 4.9124996e-06 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `4.9124996e-06`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `4.9223246e-06 - 5.0579996e-06`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `4.56055e-06`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `5.8493862e-06`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `6.2789983e-06`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-04T20:00+00:00 | 4.95e-06 | 5.11e-06 | 4.93e-06 | 4.97e-06 | $5.3M | 22425 |
| 2026-11-05T00:00+00:00 | 4.97e-06 | 5.1e-06 | 4.95e-06 | 4.99e-06 | $6.7M | 18626 |
| 2026-11-05T04:00+00:00 | 4.99e-06 | 5.05e-06 | 4.92e-06 | 4.94e-06 | $7.0M | 18354 |
| 2026-11-05T08:00+00:00 | 4.94e-06 | 5.06e-06 | 4.92e-06 | 4.96e-06 | $4.2M | 15007 |
| 2026-11-05T12:00+00:00 | 4.96e-06 | 4.96e-06 | 4.63e-06 | 4.7e-06 | $23.9M | 58223 |
| 2026-11-05T16:00+00:00 | 4.7e-06 | 4.86e-06 | 4.66e-06 | 4.83e-06 | $10.6M | 36055 |
| 2026-11-05T20:00+00:00 | 4.83e-06 | 4.86e-06 | 4.71e-06 | 4.8e-06 | $7.0M | 23973 |
| 2026-11-06T00:00+00:00 | 4.79e-06 | 4.93e-06 | 4.79e-06 | 4.9e-06 | $7.2M | 24798 |
| 2026-11-06T04:00+00:00 | 4.89e-06 | 4.98e-06 | 4.87e-06 | 4.96e-06 | $5.3M | 20911 |
| 2026-11-06T08:00+00:00 | 4.97e-06 | 5.15e-06 | 4.94e-06 | 5.07e-06 | $13.9M | 46511 |

### 3. XAUT `XAUTUSDT`

![XAUTUSDT evidence chart](charts/b2de070e67d4_XAUTUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -1.34%，7d +2.45%，4h RSI 66.09，24h 成交额 $57.8M。
- 交易失效条件：跌破 3837.166 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/XAUT_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AXAUTUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=XAUT)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=XAUT)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | XAUTUSDT | 4,050.24 | -1.34% | $57.8M | 0.00% | 0.00 pts | 2026-11-06T12:07:19+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | tether-gold | 4,048.09 | -1.35% | $315.5M | 0.05% | 0.00 pts | 2026-11-06T12:06:47.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-06T12:07:19+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 4,050.24 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -1.34% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +2.45% | 判断短线趋势是否延续 |
| 4h EMA20 | 4,029.19 | 判断短期趋势支撑 |
| 4h EMA50 | 3,999.05 | 判断中期趋势支撑 |
| 1d EMA20 | 4,024.40 | 判断日线趋势 |
| 1d EMA50 | 4,116.11 | 判断日线趋势 |
| 4h RSI14 | 66.09 | 判断是否过热/过弱 |
| 4h ATR14 | 41.1114 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 3,895.60 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 4,128.31 | TP/压力参考 |
| 支撑位 | 4,029.19 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `4,029.19`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `4,037.24 - 4,057.96`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `3,837.17`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `4,468.48`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `4,678.92`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-04T20:00+00:00 | 4,043.99 | 4,055.90 | 4,040.82 | 4,050.62 | $2.3M | 6704 |
| 2026-11-05T00:00+00:00 | 4,050.62 | 4,128.31 | 4,047.42 | 4,121.24 | $16.2M | 40475 |
| 2026-11-05T04:00+00:00 | 4,121.24 | 4,126.20 | 4,090.81 | 4,109.72 | $18.0M | 39021 |
| 2026-11-05T08:00+00:00 | 4,109.36 | 4,118.04 | 4,102.88 | 4,114.49 | $4.0M | 10912 |
| 2026-11-05T12:00+00:00 | 4,114.25 | 4,118.46 | 4,062.30 | 4,069.25 | $31.2M | 47875 |
| 2026-11-05T16:00+00:00 | 4,069.70 | 4,113.92 | 4,069.70 | 4,103.20 | $8.9M | 18029 |
| 2026-11-05T20:00+00:00 | 4,103.20 | 4,103.20 | 4,058.94 | 4,074.03 | $3.7M | 12554 |
| 2026-11-06T00:00+00:00 | 4,074.02 | 4,094.80 | 4,030.01 | 4,033.99 | $5.5M | 18270 |
| 2026-11-06T04:00+00:00 | 4,033.98 | 4,044.21 | 4,025.00 | 4,043.69 | $5.0M | 17151 |
| 2026-11-06T08:00+00:00 | 4,043.40 | 4,070.78 | 4,039.27 | 4,050.24 | $3.4M | 9023 |

### 4. ETH `ETHUSDT`

![ETHUSDT evidence chart](charts/b2de070e67d4_ETHUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -7.17%，7d +0.40%，4h RSI 49.40，24h 成交额 $898.4M。
- 交易失效条件：跌破 2165.7509 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/ETH_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=ETH)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=ETH)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | ETHUSDT | 2,243.87 | -7.17% | $898.4M | 0.00% | 0.00 pts | 2026-11-06T12:07:19+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ethereum | 2,239.99 | -7.17% | $18.06B | 0.17% | 0.00 pts | 2026-11-06T12:05:45.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-06T12:07:19+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 2,243.87 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -7.17% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +0.40% | 判断短线趋势是否延续 |
| 4h EMA20 | 2,297.48 | 判断短期趋势支撑 |
| 4h EMA50 | 2,304.03 | 判断中期趋势支撑 |
| 1d EMA20 | 2,346.66 | 判断日线趋势 |
| 1d EMA50 | 2,404.33 | 判断日线趋势 |
| 4h RSI14 | 49.40 | 判断是否过热/过弱 |
| 4h ATR14 | 53.4193 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 2,206.28 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 2,450.00 | TP/压力参考 |
| 支撑位 | 2,206.28 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `2,206.28`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `2,210.69 - 2,243.67`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `2,165.75`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `2,437.75`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `2,535.26`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-04T20:00+00:00 | 2,406.46 | 2,444.75 | 2,405.23 | 2,424.61 | $67.8M | 208169 |
| 2026-11-05T00:00+00:00 | 2,424.60 | 2,437.10 | 2,407.66 | 2,424.41 | $56.2M | 322534 |
| 2026-11-05T04:00+00:00 | 2,424.41 | 2,434.91 | 2,411.80 | 2,416.13 | $64.2M | 215279 |
| 2026-11-05T08:00+00:00 | 2,416.12 | 2,427.10 | 2,411.52 | 2,421.00 | $69.5M | 212291 |
| 2026-11-05T12:00+00:00 | 2,421.00 | 2,421.00 | 2,236.78 | 2,252.70 | $351.6M | 954092 |
| 2026-11-05T16:00+00:00 | 2,252.70 | 2,287.11 | 2,240.79 | 2,262.05 | $160.6M | 670432 |
| 2026-11-05T20:00+00:00 | 2,262.04 | 2,262.04 | 2,206.28 | 2,238.01 | $141.5M | 396438 |
| 2026-11-06T00:00+00:00 | 2,238.01 | 2,250.03 | 2,227.64 | 2,236.26 | $52.1M | 420503 |
| 2026-11-06T04:00+00:00 | 2,236.26 | 2,236.43 | 2,213.47 | 2,228.85 | $85.1M | 340207 |
| 2026-11-06T08:00+00:00 | 2,228.86 | 2,249.41 | 2,223.17 | 2,243.87 | $112.7M | 330540 |

### 5. BTC `BTCUSDT`

![BTCUSDT evidence chart](charts/b2de070e67d4_BTCUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -5.03%，7d -1.71%，4h RSI 48.39，24h 成交额 $2.07B。
- 交易失效条件：跌破 74080.294 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | BTCUSDT | 76,147.73 | -5.03% | $2.07B | 0.00% | 0.00 pts | 2026-11-06T12:07:19+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | bitcoin | 76,068.00 | -5.04% | $45.16B | 0.10% | 0.01 pts | 2026-11-06T12:05:45.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-06T12:07:19+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 76,147.73 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -5.03% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -1.71% | 判断短线趋势是否延续 |
| 4h EMA20 | 77,592.26 | 判断短期趋势支撑 |
| 4h EMA50 | 78,276.39 | 判断中期趋势支撑 |
| 1d EMA20 | 79,577.08 | 判断日线趋势 |
| 1d EMA50 | 80,001.04 | 判断日线趋势 |
| 4h RSI14 | 48.39 | 判断是否过热/过弱 |
| 4h ATR14 | 1,324.74 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 75,208.42 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 81,196.01 | TP/压力参考 |
| 支撑位 | 75,208.42 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `75,208.42`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `75,358.84 - 76,135.74`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `74,080.29`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `80,790.03`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `84,021.63`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-04T20:00+00:00 | 79,997.79 | 80,962.00 | 79,952.00 | 80,504.01 | $130.8M | 474110 |
| 2026-11-05T00:00+00:00 | 80,504.01 | 80,918.01 | 80,256.00 | 80,543.11 | $173.6M | 500208 |
| 2026-11-05T04:00+00:00 | 80,543.11 | 80,794.01 | 80,294.27 | 80,358.95 | $165.7M | 350909 |
| 2026-11-05T08:00+00:00 | 80,358.96 | 80,643.18 | 80,228.32 | 80,390.01 | $188.6M | 330659 |
| 2026-11-05T12:00+00:00 | 80,390.01 | 80,390.02 | 75,568.00 | 76,029.79 | $754.8M | 1465420 |
| 2026-11-05T16:00+00:00 | 76,029.78 | 77,006.01 | 75,641.97 | 76,368.25 | $451.9M | 1422239 |
| 2026-11-05T20:00+00:00 | 76,368.26 | 76,400.00 | 75,208.42 | 76,088.01 | $290.8M | 860351 |
| 2026-11-06T00:00+00:00 | 76,088.01 | 76,416.24 | 75,778.00 | 75,912.71 | $184.6M | 720848 |
| 2026-11-06T04:00+00:00 | 75,912.71 | 75,920.01 | 75,304.11 | 75,615.55 | $213.1M | 440489 |
| 2026-11-06T08:00+00:00 | 75,615.55 | 76,300.00 | 75,483.76 | 76,147.73 | $176.0M | 468264 |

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
    "price": 1291.3,
    "score": 51.738320960385195,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 1268.284195947273,
    "entry_high": 1295.1738999999998,
    "stop_loss": 1141.4968000000001,
    "take_profit_1": 1562.193543920909,
    "take_profit_2": 1702.4257918945452,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": -1.905,
    "pct_3d": 6.922248902873229,
    "pct_7d": 3.444684771288964,
    "quote_volume_24h": 290146966.10004,
    "trades_24h": 961402,
    "high_low_range_24h": 9.890961238904495,
    "rsi_1h": 59.20385769817447,
    "rsi_4h": 64.41666666666666,
    "ema20_4h": 1265.7526905661407,
    "ema50_4h": 1252.4979198377978,
    "ema20_1d": 1243.107339747836,
    "ema50_1d": 1213.3666881769618,
    "atr_4h": 56.82428571428568,
    "macd_hist_4h": 0.9525855705146711,
    "volume_ratio_24h": 1.9243872904613273,
    "support_level": 1265.7526905661407,
    "recent_low_4h_18": 1158.88,
    "recent_high_4h_36": 1351.55,
    "distance_to_support_pct": 2.0183492102578526,
    "binance_trade_url": "https://www.binance.com/en/trade/ZEC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ZEC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ZEC",
    "invalidation": "跌破 1141.4968 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-02T12:00+00:00",
        "open": 1250.36,
        "high": 1278.0,
        "low": 1237.73,
        "close": 1254.67,
        "quote_volume": 24022747.19773,
        "trades": 86528
      },
      {
        "open_time_utc": "2026-11-02T16:00+00:00",
        "open": 1254.65,
        "high": 1259.45,
        "low": 1127.25,
        "close": 1152.19,
        "quote_volume": 79572380.73823,
        "trades": 199355
      },
      {
        "open_time_utc": "2026-11-02T20:00+00:00",
        "open": 1152.11,
        "high": 1167.03,
        "low": 1126.25,
        "close": 1134.55,
        "quote_volume": 32762877.53768,
        "trades": 99893
      },
      {
        "open_time_utc": "2026-11-03T00:00+00:00",
        "open": 1134.57,
        "high": 1161.51,
        "low": 1128.55,
        "close": 1136.58,
        "quote_volume": 17843472.58007,
        "trades": 70266
      },
      {
        "open_time_utc": "2026-11-03T04:00+00:00",
        "open": 1136.58,
        "high": 1145.4,
        "low": 1120.03,
        "close": 1139.15,
        "quote_volume": 12738394.34393,
        "trades": 46574
      },
      {
        "open_time_utc": "2026-11-03T08:00+00:00",
        "open": 1139.09,
        "high": 1186.66,
        "low": 1124.69,
        "close": 1182.07,
        "quote_volume": 40186174.0299,
        "trades": 87260
      },
      {
        "open_time_utc": "2026-11-03T12:00+00:00",
        "open": 1182.02,
        "high": 1216.46,
        "low": 1175.05,
        "close": 1204.13,
        "quote_volume": 40158239.4088,
        "trades": 107895
      },
      {
        "open_time_utc": "2026-11-03T16:00+00:00",
        "open": 1204.24,
        "high": 1229.63,
        "low": 1190.0,
        "close": 1207.26,
        "quote_volume": 19112417.02356,
        "trades": 59863
      },
      {
        "open_time_utc": "2026-11-03T20:00+00:00",
        "open": 1207.28,
        "high": 1245.13,
        "low": 1201.71,
        "close": 1219.04,
        "quote_volume": 20983206.21246,
        "trades": 46674
      },
      {
        "open_time_utc": "2026-11-04T00:00+00:00",
        "open": 1219.02,
        "high": 1225.1,
        "low": 1158.88,
        "close": 1187.5,
        "quote_volume": 37147737.90903,
        "trades": 119441
      },
      {
        "open_time_utc": "2026-11-04T04:00+00:00",
        "open": 1187.4,
        "high": 1287.89,
        "low": 1183.49,
        "close": 1281.72,
        "quote_volume": 50074774.41761,
        "trades": 125009
      },
      {
        "open_time_utc": "2026-11-04T08:00+00:00",
        "open": 1281.78,
        "high": 1325.27,
        "low": 1278.4,
        "close": 1298.68,
        "quote_volume": 48717482.20429,
        "trades": 124867
      },
      {
        "open_time_utc": "2026-11-04T12:00+00:00",
        "open": 1298.67,
        "high": 1351.55,
        "low": 1270.92,
        "close": 1306.1,
        "quote_volume": 72178057.53687,
        "trades": 151583
      },
      {
        "open_time_utc": "2026-11-04T16:00+00:00",
        "open": 1306.25,
        "high": 1326.47,
        "low": 1275.84,
        "close": 1276.5,
        "quote_volume": 37563100.82993,
        "trades": 94411
      },
      {
        "open_time_utc": "2026-11-04T20:00+00:00",
        "open": 1276.58,
        "high": 1322.66,
        "low": 1272.81,
        "close": 1296.78,
        "quote_volume": 21458759.10301,
        "trades": 63777
      },
      {
        "open_time_utc": "2026-11-05T00:00+00:00",
        "open": 1296.78,
        "high": 1329.21,
        "low": 1284.0,
        "close": 1313.36,
        "quote_volume": 18675517.3622,
        "trades": 61226
      },
      {
        "open_time_utc": "2026-11-05T04:00+00:00",
        "open": 1313.54,
        "high": 1335.22,
        "low": 1310.4,
        "close": 1318.14,
        "quote_volume": 15323137.96998,
        "trades": 54071
      },
      {
        "open_time_utc": "2026-11-05T08:00+00:00",
        "open": 1318.22,
        "high": 1332.51,
        "low": 1313.64,
        "close": 1319.53,
        "quote_volume": 11804805.13078,
        "trades": 46734
      },
      {
        "open_time_utc": "2026-11-05T12:00+00:00",
        "open": 1319.52,
        "high": 1325.0,
        "low": 1213.33,
        "close": 1238.1,
        "quote_volume": 69040565.39228,
        "trades": 177590
      },
      {
        "open_time_utc": "2026-11-05T16:00+00:00",
        "open": 1238.1,
        "high": 1289.79,
        "low": 1220.45,
        "close": 1248.52,
        "quote_volume": 70045481.80537,
        "trades": 279157
      },
      {
        "open_time_utc": "2026-11-05T20:00+00:00",
        "open": 1248.53,
        "high": 1288.0,
        "low": 1233.41,
        "close": 1281.11,
        "quote_volume": 50686602.44669,
        "trades": 147675
      },
      {
        "open_time_utc": "2026-11-06T00:00+00:00",
        "open": 1281.11,
        "high": 1333.34,
        "low": 1276.38,
        "close": 1282.18,
        "quote_volume": 49270913.25846,
        "trades": 174274
      },
      {
        "open_time_utc": "2026-11-06T04:00+00:00",
        "open": 1282.19,
        "high": 1288.32,
        "low": 1247.83,
        "close": 1265.11,
        "quote_volume": 27403764.43354,
        "trades": 87126
      },
      {
        "open_time_utc": "2026-11-06T08:00+00:00",
        "open": 1265.22,
        "high": 1297.86,
        "low": 1256.65,
        "close": 1291.3,
        "quote_volume": 23812602.87218,
        "trades": 94845
      }
    ],
    "risks": [
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "24h 动量未确认",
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
        "price_usd": 1291.3,
        "pct_24h": -1.905,
        "volume_24h": 290146966.10004,
        "last_updated": null,
        "fetched_at_utc": "2026-11-06T12:07:19+00:00",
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
              "row_index": 25,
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
              "row_index": 26,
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
        "price_usd": 1290.77,
        "pct_24h": -1.70665,
        "volume_24h": 1349344724.0,
        "last_updated": "2026-11-06T12:06:47.000Z",
        "fetched_at_utc": "2026-11-06T12:07:19+00:00",
        "price_diff_pct": 0.04104390923874954,
        "pct_24h_diff": 0.19835000000000003,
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
        "fetched_at_utc": "2026-11-06T12:07:19+00:00",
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
          "row_index": 25,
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
          "row_index": 26,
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
    "symbol": "PEPEUSDT",
    "base_asset": "PEPE",
    "price": 5.07e-06,
    "score": 43.97537047422127,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 4.922324562103736e-06,
    "entry_high": 5.0579995629777805e-06,
    "stop_loss": 4.56055e-06,
    "take_profit_1": 5.8493861876222755e-06,
    "take_profit_2": 6.278998250163034e-06,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 3.036,
    "pct_3d": 3.469387755102038,
    "pct_7d": -5.410447761194037,
    "quote_volume_24h": 67784988.5460493,
    "trades_24h": 210428,
    "high_low_range_24h": 11.23110151187905,
    "rsi_1h": 76.08695652173903,
    "rsi_4h": 59.12408759124089,
    "ema20_4h": 4.912499562977781e-06,
    "ema50_4h": 4.859670667746831e-06,
    "ema20_1d": 4.6389263967752725e-06,
    "ema50_1d": 4.323951313450618e-06,
    "atr_4h": 2.0785714285714286e-07,
    "macd_hist_4h": 7.364782162130456e-09,
    "volume_ratio_24h": 1.1795332994210745,
    "support_level": 4.912499562977781e-06,
    "recent_low_4h_18": 4.63e-06,
    "recent_high_4h_36": 5.33e-06,
    "distance_to_support_pct": 3.206116051575747,
    "binance_trade_url": "https://www.binance.com/en/trade/PEPE_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=PEPE",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=PEPE",
    "invalidation": "跌破 4.56055e-06 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-03T12:00+00:00",
        "open": 4.79e-06,
        "high": 5.01e-06,
        "low": 4.76e-06,
        "close": 4.89e-06,
        "quote_volume": 19767258.11818956,
        "trades": 47995
      },
      {
        "open_time_utc": "2026-11-03T16:00+00:00",
        "open": 4.89e-06,
        "high": 4.91e-06,
        "low": 4.81e-06,
        "close": 4.87e-06,
        "quote_volume": 4874333.62544879,
        "trades": 16201
      },
      {
        "open_time_utc": "2026-11-03T20:00+00:00",
        "open": 4.87e-06,
        "high": 4.94e-06,
        "low": 4.82e-06,
        "close": 4.87e-06,
        "quote_volume": 3364160.37549016,
        "trades": 11085
      },
      {
        "open_time_utc": "2026-11-04T00:00+00:00",
        "open": 4.86e-06,
        "high": 4.89e-06,
        "low": 4.72e-06,
        "close": 4.82e-06,
        "quote_volume": 7278141.50015599,
        "trades": 28843
      },
      {
        "open_time_utc": "2026-11-04T04:00+00:00",
        "open": 4.81e-06,
        "high": 5.03e-06,
        "low": 4.8e-06,
        "close": 5e-06,
        "quote_volume": 10437997.47150385,
        "trades": 35365
      },
      {
        "open_time_utc": "2026-11-04T08:00+00:00",
        "open": 5e-06,
        "high": 5.18e-06,
        "low": 4.99e-06,
        "close": 5.03e-06,
        "quote_volume": 10588751.18347372,
        "trades": 35174
      },
      {
        "open_time_utc": "2026-11-04T12:00+00:00",
        "open": 5.03e-06,
        "high": 5.33e-06,
        "low": 4.86e-06,
        "close": 5.17e-06,
        "quote_volume": 28383496.60044533,
        "trades": 79032
      },
      {
        "open_time_utc": "2026-11-04T16:00+00:00",
        "open": 5.16e-06,
        "high": 5.21e-06,
        "low": 4.93e-06,
        "close": 4.95e-06,
        "quote_volume": 11103949.32921816,
        "trades": 42165
      },
      {
        "open_time_utc": "2026-11-04T20:00+00:00",
        "open": 4.95e-06,
        "high": 5.11e-06,
        "low": 4.93e-06,
        "close": 4.97e-06,
        "quote_volume": 5260285.780398,
        "trades": 22425
      },
      {
        "open_time_utc": "2026-11-05T00:00+00:00",
        "open": 4.97e-06,
        "high": 5.1e-06,
        "low": 4.95e-06,
        "close": 4.99e-06,
        "quote_volume": 6714101.70870928,
        "trades": 18626
      },
      {
        "open_time_utc": "2026-11-05T04:00+00:00",
        "open": 4.99e-06,
        "high": 5.05e-06,
        "low": 4.92e-06,
        "close": 4.94e-06,
        "quote_volume": 6961144.16451969,
        "trades": 18354
      },
      {
        "open_time_utc": "2026-11-05T08:00+00:00",
        "open": 4.94e-06,
        "high": 5.06e-06,
        "low": 4.92e-06,
        "close": 4.96e-06,
        "quote_volume": 4184785.85003756,
        "trades": 15007
      },
      {
        "open_time_utc": "2026-11-05T12:00+00:00",
        "open": 4.96e-06,
        "high": 4.96e-06,
        "low": 4.63e-06,
        "close": 4.7e-06,
        "quote_volume": 23921876.75772711,
        "trades": 58223
      },
      {
        "open_time_utc": "2026-11-05T16:00+00:00",
        "open": 4.7e-06,
        "high": 4.86e-06,
        "low": 4.66e-06,
        "close": 4.83e-06,
        "quote_volume": 10632808.50361449,
        "trades": 36055
      },
      {
        "open_time_utc": "2026-11-05T20:00+00:00",
        "open": 4.83e-06,
        "high": 4.86e-06,
        "low": 4.71e-06,
        "close": 4.8e-06,
        "quote_volume": 6963178.1768126,
        "trades": 23973
      },
      {
        "open_time_utc": "2026-11-06T00:00+00:00",
        "open": 4.79e-06,
        "high": 4.93e-06,
        "low": 4.79e-06,
        "close": 4.9e-06,
        "quote_volume": 7192337.99555472,
        "trades": 24798
      },
      {
        "open_time_utc": "2026-11-06T04:00+00:00",
        "open": 4.89e-06,
        "high": 4.98e-06,
        "low": 4.87e-06,
        "close": 4.96e-06,
        "quote_volume": 5284363.58628802,
        "trades": 20911
      },
      {
        "open_time_utc": "2026-11-06T08:00+00:00",
        "open": 4.97e-06,
        "high": 5.15e-06,
        "low": 4.94e-06,
        "close": 5.07e-06,
        "quote_volume": 13903153.20990711,
        "trades": 46511
      }
    ],
    "risks": [
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "7d 趋势未确认",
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
        "price_usd": 5.07e-06,
        "pct_24h": 3.036,
        "volume_24h": 67784988.5460493,
        "last_updated": null,
        "fetched_at_utc": "2026-11-06T12:07:19+00:00",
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
        "price_usd": 5.09e-06,
        "pct_24h": 3.01833,
        "volume_24h": 490919312.0,
        "last_updated": "2026-11-06T12:06:47.000Z",
        "fetched_at_utc": "2026-11-06T12:07:19+00:00",
        "price_diff_pct": 0.3944773175542536,
        "pct_24h_diff": 0.017669999999999852,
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
        "fetched_at_utc": "2026-11-06T12:07:19+00:00",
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
    "symbol": "XAUTUSDT",
    "base_asset": "XAUT",
    "price": 4050.24,
    "score": 37.191529388653635,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 4037.244585090244,
    "entry_high": 4057.9642126649146,
    "stop_loss": 3837.1659999999997,
    "take_profit_1": 4468.481196632738,
    "take_profit_2": 4678.919595510317,
    "risk_reward_1": 2.0,
    "risk_reward_2": 2.999999999999998,
    "pct_24h": -1.344,
    "pct_3d": 3.103091891231391,
    "pct_7d": 2.4487596846282766,
    "quote_volume_24h": 57807573.34443,
    "trades_24h": 122731,
    "high_low_range_24h": 2.3219875776397503,
    "rsi_1h": 38.72216844143268,
    "rsi_4h": 66.09334625323002,
    "ema20_4h": 4029.1862126649144,
    "ema50_4h": 3999.0488950058425,
    "ema20_1d": 4024.3950446294148,
    "ema50_1d": 4116.112127004785,
    "atr_4h": 41.11142857142863,
    "macd_hist_4h": -2.051546323907438,
    "volume_ratio_24h": 2.191211073776266,
    "support_level": 4029.1862126649144,
    "recent_low_4h_18": 3895.6,
    "recent_high_4h_36": 4128.31,
    "distance_to_support_pct": 0.5225320008518608,
    "binance_trade_url": "https://www.binance.com/en/trade/XAUT_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AXAUTUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=XAUT",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=XAUT",
    "invalidation": "跌破 3837.166 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-31T12:00+00:00",
        "open": 3879.96,
        "high": 3880.76,
        "low": 3877.5,
        "close": 3880.0,
        "quote_volume": 935330.336674,
        "trades": 2522
      },
      {
        "open_time_utc": "2026-10-31T16:00+00:00",
        "open": 3880.0,
        "high": 3881.01,
        "low": 3878.41,
        "close": 3879.31,
        "quote_volume": 879390.1949,
        "trades": 2818
      },
      {
        "open_time_utc": "2026-10-31T20:00+00:00",
        "open": 3879.32,
        "high": 3880.71,
        "low": 3878.49,
        "close": 3879.71,
        "quote_volume": 562096.845044,
        "trades": 1680
      },
      {
        "open_time_utc": "2026-11-01T00:00+00:00",
        "open": 3879.72,
        "high": 3881.76,
        "low": 3878.35,
        "close": 3879.52,
        "quote_volume": 1370775.57743,
        "trades": 20512
      },
      {
        "open_time_utc": "2026-11-01T04:00+00:00",
        "open": 3879.52,
        "high": 3880.26,
        "low": 3876.3,
        "close": 3879.63,
        "quote_volume": 3013762.953838,
        "trades": 45061
      },
      {
        "open_time_utc": "2026-11-01T08:00+00:00",
        "open": 3879.64,
        "high": 3881.36,
        "low": 3877.0,
        "close": 3877.67,
        "quote_volume": 1597934.615027,
        "trades": 3554
      },
      {
        "open_time_utc": "2026-11-01T12:00+00:00",
        "open": 3877.67,
        "high": 3878.37,
        "low": 3875.51,
        "close": 3877.0,
        "quote_volume": 1329640.519457,
        "trades": 3235
      },
      {
        "open_time_utc": "2026-11-01T16:00+00:00",
        "open": 3877.0,
        "high": 3877.82,
        "low": 3873.76,
        "close": 3874.55,
        "quote_volume": 1717275.506326,
        "trades": 2878
      },
      {
        "open_time_utc": "2026-11-01T20:00+00:00",
        "open": 3874.94,
        "high": 3896.46,
        "low": 3874.4,
        "close": 3893.72,
        "quote_volume": 1812770.473689,
        "trades": 4225
      },
      {
        "open_time_utc": "2026-11-02T00:00+00:00",
        "open": 3893.73,
        "high": 3908.35,
        "low": 3887.34,
        "close": 3897.35,
        "quote_volume": 2473719.699622,
        "trades": 7932
      },
      {
        "open_time_utc": "2026-11-02T04:00+00:00",
        "open": 3897.41,
        "high": 3913.16,
        "low": 3893.48,
        "close": 3900.32,
        "quote_volume": 1953487.678506,
        "trades": 7130
      },
      {
        "open_time_utc": "2026-11-02T08:00+00:00",
        "open": 3899.63,
        "high": 3902.05,
        "low": 3888.1,
        "close": 3896.64,
        "quote_volume": 2073623.882567,
        "trades": 6615
      },
      {
        "open_time_utc": "2026-11-02T12:00+00:00",
        "open": 3896.64,
        "high": 3955.72,
        "low": 3893.39,
        "close": 3948.85,
        "quote_volume": 7235761.810282,
        "trades": 19842
      },
      {
        "open_time_utc": "2026-11-02T16:00+00:00",
        "open": 3948.55,
        "high": 3958.71,
        "low": 3926.54,
        "close": 3933.83,
        "quote_volume": 3585264.46771,
        "trades": 9945
      },
      {
        "open_time_utc": "2026-11-02T20:00+00:00",
        "open": 3933.73,
        "high": 3940.52,
        "low": 3928.09,
        "close": 3938.98,
        "quote_volume": 1922017.51961,
        "trades": 6322
      },
      {
        "open_time_utc": "2026-11-03T00:00+00:00",
        "open": 3939.02,
        "high": 3954.92,
        "low": 3917.02,
        "close": 3918.2,
        "quote_volume": 2658301.35985,
        "trades": 9348
      },
      {
        "open_time_utc": "2026-11-03T04:00+00:00",
        "open": 3918.04,
        "high": 3922.19,
        "low": 3902.57,
        "close": 3902.57,
        "quote_volume": 2155164.104449,
        "trades": 7601
      },
      {
        "open_time_utc": "2026-11-03T08:00+00:00",
        "open": 3902.57,
        "high": 3906.53,
        "low": 3891.09,
        "close": 3902.15,
        "quote_volume": 2429414.347553,
        "trades": 6935
      },
      {
        "open_time_utc": "2026-11-03T12:00+00:00",
        "open": 3902.15,
        "high": 3962.6,
        "low": 3895.6,
        "close": 3931.8,
        "quote_volume": 7969056.25751,
        "trades": 20704
      },
      {
        "open_time_utc": "2026-11-03T16:00+00:00",
        "open": 3931.79,
        "high": 3932.44,
        "low": 3915.16,
        "close": 3916.85,
        "quote_volume": 2132292.228625,
        "trades": 5280
      },
      {
        "open_time_utc": "2026-11-03T20:00+00:00",
        "open": 3916.84,
        "high": 3936.09,
        "low": 3914.14,
        "close": 3934.56,
        "quote_volume": 2075057.478119,
        "trades": 5240
      },
      {
        "open_time_utc": "2026-11-04T00:00+00:00",
        "open": 3934.56,
        "high": 3959.07,
        "low": 3916.75,
        "close": 3930.66,
        "quote_volume": 5537126.130613,
        "trades": 15223
      },
      {
        "open_time_utc": "2026-11-04T04:00+00:00",
        "open": 3930.11,
        "high": 4018.84,
        "low": 3929.74,
        "close": 4012.0,
        "quote_volume": 6850622.135542,
        "trades": 19254
      },
      {
        "open_time_utc": "2026-11-04T08:00+00:00",
        "open": 4011.99,
        "high": 4039.63,
        "low": 4011.14,
        "close": 4031.21,
        "quote_volume": 7257199.056349,
        "trades": 20093
      },
      {
        "open_time_utc": "2026-11-04T12:00+00:00",
        "open": 4031.21,
        "high": 4039.26,
        "low": 4015.33,
        "close": 4035.65,
        "quote_volume": 5608614.836422,
        "trades": 17089
      },
      {
        "open_time_utc": "2026-11-04T16:00+00:00",
        "open": 4035.65,
        "high": 4056.0,
        "low": 4029.08,
        "close": 4043.98,
        "quote_volume": 3592421.663609,
        "trades": 11279
      },
      {
        "open_time_utc": "2026-11-04T20:00+00:00",
        "open": 4043.99,
        "high": 4055.9,
        "low": 4040.82,
        "close": 4050.62,
        "quote_volume": 2294860.086651,
        "trades": 6704
      },
      {
        "open_time_utc": "2026-11-05T00:00+00:00",
        "open": 4050.62,
        "high": 4128.31,
        "low": 4047.42,
        "close": 4121.24,
        "quote_volume": 16240549.552942,
        "trades": 40475
      },
      {
        "open_time_utc": "2026-11-05T04:00+00:00",
        "open": 4121.24,
        "high": 4126.2,
        "low": 4090.81,
        "close": 4109.72,
        "quote_volume": 18004818.850602,
        "trades": 39021
      },
      {
        "open_time_utc": "2026-11-05T08:00+00:00",
        "open": 4109.36,
        "high": 4118.04,
        "low": 4102.88,
        "close": 4114.49,
        "quote_volume": 3992438.412209,
        "trades": 10912
      },
      {
        "open_time_utc": "2026-11-05T12:00+00:00",
        "open": 4114.25,
        "high": 4118.46,
        "low": 4062.3,
        "close": 4069.25,
        "quote_volume": 31216932.562933,
        "trades": 47875
      },
      {
        "open_time_utc": "2026-11-05T16:00+00:00",
        "open": 4069.7,
        "high": 4113.92,
        "low": 4069.7,
        "close": 4103.2,
        "quote_volume": 8940530.915434,
        "trades": 18029
      },
      {
        "open_time_utc": "2026-11-05T20:00+00:00",
        "open": 4103.2,
        "high": 4103.2,
        "low": 4058.94,
        "close": 4074.03,
        "quote_volume": 3713234.51933,
        "trades": 12554
      },
      {
        "open_time_utc": "2026-11-06T00:00+00:00",
        "open": 4074.02,
        "high": 4094.8,
        "low": 4030.01,
        "close": 4033.99,
        "quote_volume": 5500512.230394,
        "trades": 18270
      },
      {
        "open_time_utc": "2026-11-06T04:00+00:00",
        "open": 4033.98,
        "high": 4044.21,
        "low": 4025.0,
        "close": 4043.69,
        "quote_volume": 5033332.227437,
        "trades": 17151
      },
      {
        "open_time_utc": "2026-11-06T08:00+00:00",
        "open": 4043.4,
        "high": 4070.78,
        "low": 4039.27,
        "close": 4050.24,
        "quote_volume": 3421290.495591,
        "trades": 9023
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
        "provider_asset_id": "XAUTUSDT",
        "provider_symbol": "XAUTUSDT",
        "price_usd": 4050.24,
        "pct_24h": -1.344,
        "volume_24h": 57807573.34443,
        "last_updated": null,
        "fetched_at_utc": "2026-11-06T12:07:19+00:00",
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
        "provider_asset_id": "tether-gold",
        "provider_symbol": "XAUT",
        "price_usd": 4048.09,
        "pct_24h": -1.34549,
        "volume_24h": 315492757.0,
        "last_updated": "2026-11-06T12:06:47.000Z",
        "fetched_at_utc": "2026-11-06T12:07:19+00:00",
        "price_diff_pct": 0.05308327407757654,
        "pct_24h_diff": 0.0014899999999999913,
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
        "provider_symbol": "XAUT",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-11-06T12:07:19+00:00",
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
    "price": 2243.87,
    "score": 21.469012942906083,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 2210.6925600000004,
    "entry_high": 2243.6735000000003,
    "stop_loss": 2165.7508514285714,
    "take_profit_1": 2437.75,
    "take_profit_2": 2535.26,
    "risk_reward_1": 3.4276331215434337,
    "risk_reward_2": 5.014912008073933,
    "pct_24h": -7.168,
    "pct_3d": -1.711820232593786,
    "pct_7d": 0.40001252835659695,
    "quote_volume_24h": 898373618.199488,
    "trades_24h": 3117616,
    "high_low_range_24h": 9.53188171945536,
    "rsi_1h": 60.25512397878754,
    "rsi_4h": 49.39695279253851,
    "ema20_4h": 2297.478838274388,
    "ema50_4h": 2304.0289751037167,
    "ema20_1d": 2346.664677883196,
    "ema50_1d": 2404.327421841928,
    "atr_4h": 53.41928571428571,
    "macd_hist_4h": -16.794775135179044,
    "volume_ratio_24h": 2.01905482370511,
    "support_level": 2206.28,
    "recent_low_4h_18": 2206.28,
    "recent_high_4h_36": 2450.0,
    "distance_to_support_pct": 1.7037728665445728,
    "binance_trade_url": "https://www.binance.com/en/trade/ETH_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ETH",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ETH",
    "invalidation": "跌破 2165.7509 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-03T12:00+00:00",
        "open": 2267.13,
        "high": 2309.0,
        "low": 2264.14,
        "close": 2299.41,
        "quote_volume": 101208511.361182,
        "trades": 409128
      },
      {
        "open_time_utc": "2026-11-03T16:00+00:00",
        "open": 2299.41,
        "high": 2303.83,
        "low": 2284.51,
        "close": 2287.04,
        "quote_volume": 39900583.906363,
        "trades": 186234
      },
      {
        "open_time_utc": "2026-11-03T20:00+00:00",
        "open": 2287.03,
        "high": 2299.99,
        "low": 2273.21,
        "close": 2274.77,
        "quote_volume": 41470994.46309,
        "trades": 184609
      },
      {
        "open_time_utc": "2026-11-04T00:00+00:00",
        "open": 2274.77,
        "high": 2281.15,
        "low": 2226.44,
        "close": 2249.34,
        "quote_volume": 83868473.092018,
        "trades": 484016
      },
      {
        "open_time_utc": "2026-11-04T04:00+00:00",
        "open": 2249.34,
        "high": 2313.5,
        "low": 2247.64,
        "close": 2303.6,
        "quote_volume": 112271955.792591,
        "trades": 486205
      },
      {
        "open_time_utc": "2026-11-04T08:00+00:00",
        "open": 2303.61,
        "high": 2339.27,
        "low": 2303.5,
        "close": 2327.96,
        "quote_volume": 95105744.423812,
        "trades": 283084
      },
      {
        "open_time_utc": "2026-11-04T12:00+00:00",
        "open": 2327.96,
        "high": 2450.0,
        "low": 2310.0,
        "close": 2425.99,
        "quote_volume": 313006090.539548,
        "trades": 774887
      },
      {
        "open_time_utc": "2026-11-04T16:00+00:00",
        "open": 2426.0,
        "high": 2446.28,
        "low": 2405.59,
        "close": 2406.47,
        "quote_volume": 136891955.581602,
        "trades": 376563
      },
      {
        "open_time_utc": "2026-11-04T20:00+00:00",
        "open": 2406.46,
        "high": 2444.75,
        "low": 2405.23,
        "close": 2424.61,
        "quote_volume": 67769176.785203,
        "trades": 208169
      },
      {
        "open_time_utc": "2026-11-05T00:00+00:00",
        "open": 2424.6,
        "high": 2437.1,
        "low": 2407.66,
        "close": 2424.41,
        "quote_volume": 56176798.401365,
        "trades": 322534
      },
      {
        "open_time_utc": "2026-11-05T04:00+00:00",
        "open": 2424.41,
        "high": 2434.91,
        "low": 2411.8,
        "close": 2416.13,
        "quote_volume": 64230915.651108,
        "trades": 215279
      },
      {
        "open_time_utc": "2026-11-05T08:00+00:00",
        "open": 2416.12,
        "high": 2427.1,
        "low": 2411.52,
        "close": 2421.0,
        "quote_volume": 69464959.136422,
        "trades": 212291
      },
      {
        "open_time_utc": "2026-11-05T12:00+00:00",
        "open": 2421.0,
        "high": 2421.0,
        "low": 2236.78,
        "close": 2252.7,
        "quote_volume": 351585937.951004,
        "trades": 954092
      },
      {
        "open_time_utc": "2026-11-05T16:00+00:00",
        "open": 2252.7,
        "high": 2287.11,
        "low": 2240.79,
        "close": 2262.05,
        "quote_volume": 160618911.47222,
        "trades": 670432
      },
      {
        "open_time_utc": "2026-11-05T20:00+00:00",
        "open": 2262.04,
        "high": 2262.04,
        "low": 2206.28,
        "close": 2238.01,
        "quote_volume": 141465916.589468,
        "trades": 396438
      },
      {
        "open_time_utc": "2026-11-06T00:00+00:00",
        "open": 2238.01,
        "high": 2250.03,
        "low": 2227.64,
        "close": 2236.26,
        "quote_volume": 52054002.559834,
        "trades": 420503
      },
      {
        "open_time_utc": "2026-11-06T04:00+00:00",
        "open": 2236.26,
        "high": 2236.43,
        "low": 2213.47,
        "close": 2228.85,
        "quote_volume": 85085841.563189,
        "trades": 340207
      },
      {
        "open_time_utc": "2026-11-06T08:00+00:00",
        "open": 2228.86,
        "high": 2249.41,
        "low": 2223.17,
        "close": 2243.87,
        "quote_volume": 112712260.497571,
        "trades": 330540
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
        "provider_asset_id": "ETHUSDT",
        "provider_symbol": "ETHUSDT",
        "price_usd": 2243.87,
        "pct_24h": -7.168,
        "volume_24h": 898373618.199488,
        "last_updated": null,
        "fetched_at_utc": "2026-11-06T12:07:19+00:00",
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
        "price_usd": 2239.99,
        "pct_24h": -7.17118,
        "volume_24h": 18057882997.0,
        "last_updated": "2026-11-06T12:05:45.000Z",
        "fetched_at_utc": "2026-11-06T12:07:19+00:00",
        "price_diff_pct": 0.17291554323557556,
        "pct_24h_diff": 0.0031799999999995165,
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
        "fetched_at_utc": "2026-11-06T12:07:19+00:00",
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
    "rank": 5,
    "symbol": "BTCUSDT",
    "base_asset": "BTC",
    "price": 76147.73,
    "score": 16.849605027303554,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 75358.83684,
    "entry_high": 76135.7405,
    "stop_loss": 74080.2937,
    "take_profit_1": 80790.02995,
    "take_profit_2": 84021.631148,
    "risk_reward_1": 3.025048887819946,
    "risk_reward_2": 4.96362774148018,
    "pct_24h": -5.028,
    "pct_3d": -1.6529766714939775,
    "pct_7d": -1.7146179824371721,
    "quote_volume_24h": 2067879662.079171,
    "trades_24h": 5373560,
    "high_low_range_24h": 6.692734669868083,
    "rsi_1h": 56.14455702911078,
    "rsi_4h": 48.393740425206175,
    "ema20_4h": 77592.2640900967,
    "ema50_4h": 78276.38653041799,
    "ema20_1d": 79577.08134288984,
    "ema50_1d": 80001.03949988107,
    "atr_4h": 1324.7435714285687,
    "macd_hist_4h": -368.8711439213571,
    "volume_ratio_24h": 2.1339623821954685,
    "support_level": 75208.42,
    "recent_low_4h_18": 75208.42,
    "recent_high_4h_36": 81196.01,
    "distance_to_support_pct": 1.2489426050966035,
    "binance_trade_url": "https://www.binance.com/en/trade/BTC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BTC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BTC",
    "invalidation": "跌破 74080.294 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-03T12:00+00:00",
        "open": 77108.37,
        "high": 77886.86,
        "low": 77002.44,
        "close": 77688.47,
        "quote_volume": 238114390.1067567,
        "trades": 802192
      },
      {
        "open_time_utc": "2026-11-03T16:00+00:00",
        "open": 77688.47,
        "high": 77892.85,
        "low": 77380.0,
        "close": 77612.0,
        "quote_volume": 120222811.3927152,
        "trades": 427595
      },
      {
        "open_time_utc": "2026-11-03T20:00+00:00",
        "open": 77612.0,
        "high": 78063.3,
        "low": 77421.19,
        "close": 77453.86,
        "quote_volume": 79699578.7341913,
        "trades": 289788
      },
      {
        "open_time_utc": "2026-11-04T00:00+00:00",
        "open": 77453.85,
        "high": 77544.01,
        "low": 75736.38,
        "close": 76496.04,
        "quote_volume": 301251862.146543,
        "trades": 997123
      },
      {
        "open_time_utc": "2026-11-04T04:00+00:00",
        "open": 76496.05,
        "high": 78374.42,
        "low": 76434.11,
        "close": 78140.0,
        "quote_volume": 249794774.5314625,
        "trades": 697339
      },
      {
        "open_time_utc": "2026-11-04T08:00+00:00",
        "open": 78140.01,
        "high": 78718.0,
        "low": 78140.01,
        "close": 78477.25,
        "quote_volume": 163701390.9423202,
        "trades": 365150
      },
      {
        "open_time_utc": "2026-11-04T12:00+00:00",
        "open": 78477.24,
        "high": 81196.01,
        "low": 78001.77,
        "close": 80296.01,
        "quote_volume": 575332944.1008508,
        "trades": 1300218
      },
      {
        "open_time_utc": "2026-11-04T16:00+00:00",
        "open": 80296.01,
        "high": 80751.98,
        "low": 79952.75,
        "close": 79997.8,
        "quote_volume": 326359049.5820675,
        "trades": 721773
      },
      {
        "open_time_utc": "2026-11-04T20:00+00:00",
        "open": 79997.79,
        "high": 80962.0,
        "low": 79952.0,
        "close": 80504.01,
        "quote_volume": 130842767.4954705,
        "trades": 474110
      },
      {
        "open_time_utc": "2026-11-05T00:00+00:00",
        "open": 80504.01,
        "high": 80918.01,
        "low": 80256.0,
        "close": 80543.11,
        "quote_volume": 173626066.83279,
        "trades": 500208
      },
      {
        "open_time_utc": "2026-11-05T04:00+00:00",
        "open": 80543.11,
        "high": 80794.01,
        "low": 80294.27,
        "close": 80358.95,
        "quote_volume": 165712398.601158,
        "trades": 350909
      },
      {
        "open_time_utc": "2026-11-05T08:00+00:00",
        "open": 80358.96,
        "high": 80643.18,
        "low": 80228.32,
        "close": 80390.01,
        "quote_volume": 188637382.2111581,
        "trades": 330659
      },
      {
        "open_time_utc": "2026-11-05T12:00+00:00",
        "open": 80390.01,
        "high": 80390.02,
        "low": 75568.0,
        "close": 76029.79,
        "quote_volume": 754754431.7134632,
        "trades": 1465420
      },
      {
        "open_time_utc": "2026-11-05T16:00+00:00",
        "open": 76029.78,
        "high": 77006.01,
        "low": 75641.97,
        "close": 76368.25,
        "quote_volume": 451935165.4630993,
        "trades": 1422239
      },
      {
        "open_time_utc": "2026-11-05T20:00+00:00",
        "open": 76368.26,
        "high": 76400.0,
        "low": 75208.42,
        "close": 76088.01,
        "quote_volume": 290795442.0747764,
        "trades": 860351
      },
      {
        "open_time_utc": "2026-11-06T00:00+00:00",
        "open": 76088.01,
        "high": 76416.24,
        "low": 75778.0,
        "close": 75912.71,
        "quote_volume": 184583653.033885,
        "trades": 720848
      },
      {
        "open_time_utc": "2026-11-06T04:00+00:00",
        "open": 75912.71,
        "high": 75920.01,
        "low": 75304.11,
        "close": 75615.55,
        "quote_volume": 213062105.6947241,
        "trades": 440489
      },
      {
        "open_time_utc": "2026-11-06T08:00+00:00",
        "open": 75615.55,
        "high": 76300.0,
        "low": 75483.76,
        "close": 76147.73,
        "quote_volume": 175965652.1384259,
        "trades": 468264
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
        "price_usd": 76147.73,
        "pct_24h": -5.028,
        "volume_24h": 2067879662.079171,
        "last_updated": null,
        "fetched_at_utc": "2026-11-06T12:07:19+00:00",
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
        "price_usd": 76068.0,
        "pct_24h": -5.03618,
        "volume_24h": 45156874850.0,
        "last_updated": "2026-11-06T12:05:45.000Z",
        "fetched_at_utc": "2026-11-06T12:07:19+00:00",
        "price_diff_pct": 0.10470436873166926,
        "pct_24h_diff": 0.008180000000000298,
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
        "fetched_at_utc": "2026-11-06T12:07:19+00:00",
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
