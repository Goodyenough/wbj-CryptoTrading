---
created: 2026-10-23 20:06:26 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: f6e09c93955f
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-10-23 20:06:26 CST
- Run ID：`20261023_120502_94f08933`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：f6e09c93955f
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-10-23T12:05:12.734000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-1.0089739395007125; ETH 7d=-2.1678241499050066.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- PEPEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 3 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- WLDUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- DOGEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=dogecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ripple&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XAUTUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=tether-gold&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `PEPE` | `WATCH_ONLY` | 涨幅较远，只等深回调 | 4.8077143e-06 - 4.9542857e-06 | 4.1173e-06 | 6.4084e-06 | 7.1721e-06 或跌破 4h 关键支撑 | 2.00-3.00 | 只等回调 |
| 2 | `BNB` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 743.47 - 746.66 | 714.74 | 805.72 | 837.95 或跌破 4h 关键支撑 | 2.00-3.06 | 只观察 |
| 3 | `WLD` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 0.53909 - 0.54363 | 0.51043 | 0.60322 | 0.63415 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 4 | `ZEC` | `REJECT` | 回踩支撑/4h EMA 附近 | 1,218.55 - 1,233.52 | 1,120.02 | 1,438.05 | 1,544.06 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 5 | `SOL` | `REJECT` | 回踩支撑/4h EMA 附近 | 103.25 - 104.13 | 101.49 | 108.65 | 113.00 或跌破 4h 关键支撑 | 2.26-4.24 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `PEPE` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.59% | 0.42 pts | EXTERNAL_IDENTITY_AMBIGUOUS, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 3 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `BNB` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.15% | 0.03 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `WLD` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 0.37% | 0.04 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `ZEC` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 0.39% | 0.03 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `SOL` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.20% | 0.01 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. PEPE `PEPEUSDT`

![PEPEUSDT evidence chart](charts/f6e09c93955f_PEPEUSDT.svg)

- 入选原因：涨幅较远，只等深回调；24h +12.92%，7d +24.26%，4h RSI 74.78，24h 成交额 $75.3M。
- 交易失效条件：跌破 4.1173e-06 或 4h 收盘重新失守关键支撑。
- 主要风险：距离支撑偏远，不能追市价；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 3 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/PEPE_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=PEPE)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=PEPE)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | PEPEUSDT | 5.07e-06 | +12.92% | $75.3M | 0.00% | 0.00 pts | 2026-10-23T12:05:47+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | pepe | 5.04e-06 | +12.50% | $543.7M | 0.59% | 0.42 pts | 2026-10-23T12:04:53.000Z | EXTERNAL_IDENTITY_AMBIGUOUS | [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 3 exact matches; selected highest market-cap rank |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-23T12:05:47+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 5.07e-06 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +12.92% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +24.26% | 判断短线趋势是否延续 |
| 4h EMA20 | 4.503677e-06 | 判断短期趋势支撑 |
| 4h EMA50 | 4.3286627e-06 | 判断中期趋势支撑 |
| 1d EMA20 | 4.2034205e-06 | 判断日线趋势 |
| 1d EMA50 | 4.0057287e-06 | 判断日线趋势 |
| 4h RSI14 | 74.78 | 判断是否过热/过弱 |
| 4h ATR14 | 1.5428571e-07 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 4.18e-06 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 5.11e-06 | TP/压力参考 |
| 支撑位 | 4.503677e-06 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `4.503677e-06`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `4.8077143e-06 - 4.9542857e-06`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `4.1173e-06`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `6.4084e-06`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `7.1721e-06`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-21T20:00+00:00 | 4.67e-06 | 4.7e-06 | 4.59e-06 | 4.63e-06 | $3.3M | 8196 |
| 2026-10-22T00:00+00:00 | 4.64e-06 | 4.64e-06 | 4.49e-06 | 4.53e-06 | $5.7M | 14760 |
| 2026-10-22T04:00+00:00 | 4.53e-06 | 4.56e-06 | 4.47e-06 | 4.5e-06 | $5.4M | 15172 |
| 2026-10-22T08:00+00:00 | 4.5e-06 | 4.52e-06 | 4.38e-06 | 4.49e-06 | $8.6M | 28100 |
| 2026-10-22T12:00+00:00 | 4.49e-06 | 4.53e-06 | 4.39e-06 | 4.44e-06 | $7.5M | 23004 |
| 2026-10-22T16:00+00:00 | 4.43e-06 | 4.45e-06 | 4.33e-06 | 4.4e-06 | $5.3M | 16540 |
| 2026-10-22T20:00+00:00 | 4.4e-06 | 4.42e-06 | 4.36e-06 | 4.4e-06 | $3.3M | 12252 |
| 2026-10-23T00:00+00:00 | 4.4e-06 | 4.54e-06 | 4.38e-06 | 4.5e-06 | $6.5M | 23234 |
| 2026-10-23T04:00+00:00 | 4.51e-06 | 4.65e-06 | 4.49e-06 | 4.63e-06 | $8.0M | 23471 |
| 2026-10-23T08:00+00:00 | 4.64e-06 | 5.11e-06 | 4.62e-06 | 5.07e-06 | $44.1M | 119130 |

### 2. BNB `BNBUSDT`

![BNBUSDT evidence chart](charts/f6e09c93955f_BNBUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +1.91%，7d +2.66%，4h RSI 57.83，24h 成交额 $83.2M。
- 交易失效条件：跌破 714.7357 或 4h 收盘重新失守关键支撑。
- 主要风险：BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/BNB_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ABNBUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=BNB)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=BNB)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | BNBUSDT | 747.70 | +1.91% | $83.2M | 0.00% | 0.00 pts | 2026-10-23T12:05:47+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | binancecoin | 746.55 | +1.94% | $772.0M | 0.15% | 0.03 pts | 2026-10-23T12:04:53.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-23T12:05:47+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 747.70 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +1.91% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +2.66% | 判断短线趋势是否延续 |
| 4h EMA20 | 737.92 | 判断短期趋势支撑 |
| 4h EMA50 | 736.37 | 判断中期趋势支撑 |
| 1d EMA20 | 741.99 | 判断日线趋势 |
| 1d EMA50 | 733.37 | 判断日线趋势 |
| 4h RSI14 | 57.83 | 判断是否过热/过弱 |
| 4h ATR14 | 6.6693 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 725.62 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 751.86 | TP/压力参考 |
| 支撑位 | 741.99 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `741.99`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `743.47 - 746.66`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `714.74`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `805.72`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `837.95`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-21T20:00+00:00 | 749.01 | 751.00 | 746.04 | 746.31 | $10.2M | 64191 |
| 2026-10-22T00:00+00:00 | 746.32 | 749.75 | 740.00 | 742.11 | $17.1M | 74450 |
| 2026-10-22T04:00+00:00 | 742.10 | 742.78 | 736.77 | 737.32 | $12.0M | 66167 |
| 2026-10-22T08:00+00:00 | 737.32 | 737.63 | 730.35 | 733.12 | $15.0M | 81212 |
| 2026-10-22T12:00+00:00 | 733.12 | 735.49 | 729.76 | 731.12 | $13.6M | 114941 |
| 2026-10-22T16:00+00:00 | 731.13 | 733.49 | 725.62 | 731.93 | $11.5M | 96923 |
| 2026-10-22T20:00+00:00 | 731.93 | 733.22 | 729.29 | 731.28 | $4.4M | 46551 |
| 2026-10-23T00:00+00:00 | 731.28 | 741.00 | 730.10 | 739.92 | $9.8M | 62854 |
| 2026-10-23T04:00+00:00 | 739.93 | 746.57 | 738.53 | 744.82 | $15.8M | 71693 |
| 2026-10-23T08:00+00:00 | 744.83 | 749.27 | 743.16 | 747.70 | $27.4M | 98473 |

### 3. WLD `WLDUSDT`

![WLDUSDT evidence chart](charts/f6e09c93955f_WLDUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -0.24%，7d +1.88%，4h RSI 35.39，24h 成交额 $50.2M。
- 交易失效条件：跌破 0.510427 或 4h 收盘重新失守关键支撑。
- 主要风险：BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/WLD_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AWLDUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=WLD)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=WLD)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | WLDUSDT | 0.54200 | -0.24% | $50.2M | 0.00% | 0.00 pts | 2026-10-23T12:05:47+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_OK | CONFIRMED | no | worldcoin-wld | 0.54002 | -0.20% | $333.9M | 0.37% | 0.04 pts | 2026-10-23T12:04:53.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-23T12:05:47+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.54200 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -0.24% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +1.88% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.54985 | 判断短期趋势支撑 |
| 4h EMA50 | 0.53801 | 判断中期趋势支撑 |
| 1d EMA20 | 0.52601 | 判断日线趋势 |
| 1d EMA50 | 0.48671 | 判断日线趋势 |
| 4h RSI14 | 35.39 | 判断是否过热/过弱 |
| 4h ATR14 | 0.02311 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.51820 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 0.59830 | TP/压力参考 |
| 支撑位 | 0.53801 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.53801`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.53909 - 0.54363`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.51043`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `0.60322`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `0.63415`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-21T20:00+00:00 | 0.56960 | 0.58490 | 0.56880 | 0.58420 | $5.8M | 50782 |
| 2026-10-22T00:00+00:00 | 0.58430 | 0.58980 | 0.56680 | 0.57190 | $12.2M | 99468 |
| 2026-10-22T04:00+00:00 | 0.57190 | 0.57530 | 0.53810 | 0.54030 | $13.0M | 69098 |
| 2026-10-22T08:00+00:00 | 0.54010 | 0.55310 | 0.53570 | 0.54630 | $7.3M | 51955 |
| 2026-10-22T12:00+00:00 | 0.54650 | 0.55100 | 0.51820 | 0.53220 | $12.8M | 65560 |
| 2026-10-22T16:00+00:00 | 0.53230 | 0.56660 | 0.52290 | 0.55420 | $13.9M | 94560 |
| 2026-10-22T20:00+00:00 | 0.55420 | 0.55700 | 0.53750 | 0.54590 | $4.3M | 33458 |
| 2026-10-23T00:00+00:00 | 0.54590 | 0.56250 | 0.54380 | 0.55310 | $6.9M | 54503 |
| 2026-10-23T04:00+00:00 | 0.55310 | 0.56000 | 0.54440 | 0.54660 | $5.4M | 35159 |
| 2026-10-23T08:00+00:00 | 0.54660 | 0.55240 | 0.53450 | 0.54200 | $7.3M | 70011 |

### 4. ZEC `ZECUSDT`

![ZECUSDT evidence chart](charts/f6e09c93955f_ZECUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -1.96%，7d +0.58%，4h RSI 44.14，24h 成交额 $182.5M。
- 交易失效条件：跌破 1120.0238 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/ZEC_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=ZEC)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=ZEC)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | ZECUSDT | 1,229.83 | -1.96% | $182.5M | 0.00% | 0.00 pts | 2026-10-23T12:05:47+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_OK | CONFIRMED | no | zcash | 1,225.07 | -1.93% | $853.6M | 0.39% | 0.03 pts | 2026-10-23T12:04:53.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-23T12:05:47+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1,229.83 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -1.96% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +0.58% | 判断短线趋势是否延续 |
| 4h EMA20 | 1,233.62 | 判断短期趋势支撑 |
| 4h EMA50 | 1,216.12 | 判断中期趋势支撑 |
| 1d EMA20 | 1,240.13 | 判断日线趋势 |
| 1d EMA50 | 1,191.49 | 判断日线趋势 |
| 4h RSI14 | 44.14 | 判断是否过热/过弱 |
| 4h ATR14 | 42.7771 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 1,137.08 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1,368.40 | TP/压力参考 |
| 支撑位 | 1,216.12 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `1,216.12`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `1,218.55 - 1,233.52`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1,120.02`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1,438.05`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1,544.06`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-21T20:00+00:00 | 1,356.96 | 1,361.86 | 1,305.00 | 1,315.75 | $39.2M | 121767 |
| 2026-10-22T00:00+00:00 | 1,315.67 | 1,337.85 | 1,287.75 | 1,294.89 | $37.2M | 97920 |
| 2026-10-22T04:00+00:00 | 1,294.90 | 1,299.06 | 1,256.97 | 1,279.00 | $60.8M | 299670 |
| 2026-10-22T08:00+00:00 | 1,279.00 | 1,283.13 | 1,226.00 | 1,250.86 | $57.6M | 133671 |
| 2026-10-22T12:00+00:00 | 1,250.92 | 1,262.84 | 1,217.19 | 1,234.94 | $55.4M | 130766 |
| 2026-10-22T16:00+00:00 | 1,234.86 | 1,242.44 | 1,187.50 | 1,216.83 | $31.8M | 124209 |
| 2026-10-22T20:00+00:00 | 1,216.75 | 1,226.25 | 1,203.74 | 1,219.19 | $13.0M | 47704 |
| 2026-10-23T00:00+00:00 | 1,219.49 | 1,245.00 | 1,211.21 | 1,226.49 | $34.3M | 94321 |
| 2026-10-23T04:00+00:00 | 1,226.41 | 1,238.78 | 1,213.24 | 1,220.09 | $22.5M | 80151 |
| 2026-10-23T08:00+00:00 | 1,220.09 | 1,238.28 | 1,198.62 | 1,229.83 | $25.6M | 76968 |

### 5. SOL `SOLUSDT`

![SOLUSDT evidence chart](charts/f6e09c93955f_SOLUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +0.15%，7d -1.05%，4h RSI 42.45，24h 成交额 $148.3M。
- 交易失效条件：跌破 101.4944 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/SOL_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ASOLUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=SOL)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=SOL)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | SOLUSDT | 104.54 | +0.15% | $148.3M | 0.00% | 0.00 pts | 2026-10-23T12:05:47+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | solana | 104.33 | +0.15% | $2.07B | 0.20% | 0.01 pts | 2026-10-23T12:04:53.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-23T12:05:47+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 104.54 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +0.15% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -1.05% | 判断短线趋势是否延续 |
| 4h EMA20 | 105.00 | 判断短期趋势支撑 |
| 4h EMA50 | 105.78 | 判断中期趋势支撑 |
| 1d EMA20 | 108.17 | 判断日线趋势 |
| 1d EMA50 | 106.70 | 判断日线趋势 |
| 4h RSI14 | 42.45 | 判断是否过热/过弱 |
| 4h ATR14 | 1.5586 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 103.04 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 109.20 | TP/压力参考 |
| 支撑位 | 103.04 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `103.04`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `103.25 - 104.13`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `101.49`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `108.65`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `113.00`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-21T20:00+00:00 | 108.30 | 108.52 | 106.72 | 106.97 | $23.0M | 69313 |
| 2026-10-22T00:00+00:00 | 106.97 | 107.50 | 105.04 | 105.52 | $36.2M | 109725 |
| 2026-10-22T04:00+00:00 | 105.53 | 105.72 | 104.22 | 104.44 | $38.2M | 79565 |
| 2026-10-22T08:00+00:00 | 104.43 | 104.80 | 103.55 | 104.46 | $25.7M | 66343 |
| 2026-10-22T12:00+00:00 | 104.47 | 105.28 | 103.95 | 104.61 | $41.1M | 108602 |
| 2026-10-22T16:00+00:00 | 104.62 | 104.91 | 103.04 | 103.63 | $31.7M | 99027 |
| 2026-10-22T20:00+00:00 | 103.64 | 104.10 | 103.06 | 103.65 | $17.4M | 56486 |
| 2026-10-23T00:00+00:00 | 103.65 | 104.85 | 103.46 | 104.25 | $18.0M | 66565 |
| 2026-10-23T04:00+00:00 | 104.26 | 104.79 | 103.84 | 104.32 | $18.5M | 49184 |
| 2026-10-23T08:00+00:00 | 104.31 | 104.91 | 103.82 | 104.54 | $22.3M | 61500 |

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
    "symbol": "PEPEUSDT",
    "base_asset": "PEPE",
    "price": 5.07e-06,
    "score": 59.449287788239545,
    "setup": "涨幅较远，只等深回调",
    "verdict": "只等回调",
    "entry_low": 4.807714285714286e-06,
    "entry_high": 4.954285714285714e-06,
    "stop_loss": 4.1172999999999995e-06,
    "take_profit_1": 6.4083999999999995e-06,
    "take_profit_2": 7.1720999999999995e-06,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 12.918,
    "pct_3d": 20.427553444180504,
    "pct_7d": 24.264705882352942,
    "quote_volume_24h": 75319471.83150068,
    "trades_24h": 218569,
    "high_low_range_24h": 18.01385681293304,
    "rsi_1h": 92.30769230769236,
    "rsi_4h": 74.78260869565219,
    "ema20_4h": 4.503677035226851e-06,
    "ema50_4h": 4.328662685156757e-06,
    "ema20_1d": 4.20342047241744e-06,
    "ema50_1d": 4.005728749761771e-06,
    "atr_4h": 1.542857142857142e-07,
    "macd_hist_4h": 1.775829413675871e-08,
    "volume_ratio_24h": 2.443232677447061,
    "support_level": 4.503677035226851e-06,
    "recent_low_4h_18": 4.18e-06,
    "recent_high_4h_36": 5.11e-06,
    "distance_to_support_pct": 12.574679763746044,
    "binance_trade_url": "https://www.binance.com/en/trade/PEPE_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=PEPE",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=PEPE",
    "invalidation": "跌破 4.1173e-06 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-10-21T12:00+00:00",
        "open": 4.58e-06,
        "high": 4.79e-06,
        "low": 4.54e-06,
        "close": 4.69e-06,
        "quote_volume": 16098900.49257872,
        "trades": 34304
      },
      {
        "open_time_utc": "2026-10-21T16:00+00:00",
        "open": 4.69e-06,
        "high": 4.72e-06,
        "low": 4.62e-06,
        "close": 4.66e-06,
        "quote_volume": 5489583.38491199,
        "trades": 16137
      },
      {
        "open_time_utc": "2026-10-21T20:00+00:00",
        "open": 4.67e-06,
        "high": 4.7e-06,
        "low": 4.59e-06,
        "close": 4.63e-06,
        "quote_volume": 3265162.03900174,
        "trades": 8196
      },
      {
        "open_time_utc": "2026-10-22T00:00+00:00",
        "open": 4.64e-06,
        "high": 4.64e-06,
        "low": 4.49e-06,
        "close": 4.53e-06,
        "quote_volume": 5656507.95646526,
        "trades": 14760
      },
      {
        "open_time_utc": "2026-10-22T04:00+00:00",
        "open": 4.53e-06,
        "high": 4.56e-06,
        "low": 4.47e-06,
        "close": 4.5e-06,
        "quote_volume": 5396623.40623588,
        "trades": 15172
      },
      {
        "open_time_utc": "2026-10-22T08:00+00:00",
        "open": 4.5e-06,
        "high": 4.52e-06,
        "low": 4.38e-06,
        "close": 4.49e-06,
        "quote_volume": 8564476.86226125,
        "trades": 28100
      },
      {
        "open_time_utc": "2026-10-22T12:00+00:00",
        "open": 4.49e-06,
        "high": 4.53e-06,
        "low": 4.39e-06,
        "close": 4.44e-06,
        "quote_volume": 7493074.17785902,
        "trades": 23004
      },
      {
        "open_time_utc": "2026-10-22T16:00+00:00",
        "open": 4.43e-06,
        "high": 4.45e-06,
        "low": 4.33e-06,
        "close": 4.4e-06,
        "quote_volume": 5338684.54049057,
        "trades": 16540
      },
      {
        "open_time_utc": "2026-10-22T20:00+00:00",
        "open": 4.4e-06,
        "high": 4.42e-06,
        "low": 4.36e-06,
        "close": 4.4e-06,
        "quote_volume": 3284942.30822693,
        "trades": 12252
      },
      {
        "open_time_utc": "2026-10-23T00:00+00:00",
        "open": 4.4e-06,
        "high": 4.54e-06,
        "low": 4.38e-06,
        "close": 4.5e-06,
        "quote_volume": 6455628.30525472,
        "trades": 23234
      },
      {
        "open_time_utc": "2026-10-23T04:00+00:00",
        "open": 4.51e-06,
        "high": 4.65e-06,
        "low": 4.49e-06,
        "close": 4.63e-06,
        "quote_volume": 7992294.0562032,
        "trades": 23471
      },
      {
        "open_time_utc": "2026-10-23T08:00+00:00",
        "open": 4.64e-06,
        "high": 5.11e-06,
        "low": 4.62e-06,
        "close": 5.07e-06,
        "quote_volume": 44067620.1189123,
        "trades": 119130
      }
    ],
    "risks": [
      "距离支撑偏远，不能追市价",
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "External validation is degraded; this candidate is not a clean data sample.",
      "Paper mode allows degraded validation; candidate is excluded from clean-data samples."
    ],
    "data_quality_status": "DATA_WARNING",
    "data_quality_message": "DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 3 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_OK",
        "provider_asset_id": "PEPEUSDT",
        "provider_symbol": "PEPEUSDT",
        "price_usd": 5.07e-06,
        "pct_24h": 12.918,
        "volume_24h": 75319471.83150068,
        "last_updated": null,
        "fetched_at_utc": "2026-10-23T12:05:47+00:00",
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
        "price_usd": 5.04e-06,
        "pct_24h": 12.50145,
        "volume_24h": 543654684.0,
        "last_updated": "2026-10-23T12:04:53.000Z",
        "fetched_at_utc": "2026-10-23T12:05:47+00:00",
        "price_diff_pct": 0.5917159763313553,
        "pct_24h_diff": 0.4165499999999991,
        "volume_note": "CoinGecko total market volume; not the same venue scope as Binance quoteVolume.",
        "message": "[EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 3 exact matches; selected highest market-cap rank",
        "blocking": false,
        "identity_status": "UNCONFIRMED",
        "issues": [
          {
            "provider": "CoinGecko",
            "code": "EXTERNAL_IDENTITY_AMBIGUOUS",
            "severity": "WARNING",
            "blocking": false,
            "message": "CoinGecko symbol mapping has 3 exact matches; selected highest market-cap rank",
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
        "fetched_at_utc": "2026-10-23T12:05:47+00:00",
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
        "message": "CoinGecko symbol mapping has 3 exact matches; selected highest market-cap rank",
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
    "rank": 2,
    "symbol": "BNBUSDT",
    "base_asset": "BNB",
    "price": 747.7,
    "score": 53.59835784597753,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 743.470513504801,
    "entry_high": 746.6550404239531,
    "stop_loss": 714.7357,
    "take_profit_1": 805.7169308931311,
    "take_profit_2": 837.9456081288564,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.062703051585944,
    "pct_24h": 1.913,
    "pct_3d": 2.220217100046473,
    "pct_7d": 2.662327854896973,
    "quote_volume_24h": 83233998.80368,
    "trades_24h": 492241,
    "high_low_range_24h": 3.2592817177034883,
    "rsi_1h": 88.3603238866399,
    "rsi_4h": 57.82617979927401,
    "ema20_4h": 737.9230723410606,
    "ema50_4h": 736.3742820345024,
    "ema20_1d": 741.9865404239531,
    "ema50_1d": 733.3675809880845,
    "atr_4h": 6.6692857142857225,
    "macd_hist_4h": 0.05225380555912906,
    "volume_ratio_24h": 1.2119052480029493,
    "support_level": 741.9865404239531,
    "recent_low_4h_18": 725.62,
    "recent_high_4h_36": 751.86,
    "distance_to_support_pct": 0.7700219970004252,
    "binance_trade_url": "https://www.binance.com/en/trade/BNB_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABNBUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BNB",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BNB",
    "invalidation": "跌破 714.7357 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-17T12:00+00:00",
        "open": 721.1,
        "high": 723.08,
        "low": 714.76,
        "close": 714.89,
        "quote_volume": 12286423.2673,
        "trades": 97380
      },
      {
        "open_time_utc": "2026-10-17T16:00+00:00",
        "open": 714.89,
        "high": 717.9,
        "low": 711.01,
        "close": 717.72,
        "quote_volume": 11855110.3096,
        "trades": 84819
      },
      {
        "open_time_utc": "2026-10-17T20:00+00:00",
        "open": 717.72,
        "high": 722.5,
        "low": 710.15,
        "close": 718.02,
        "quote_volume": 10989974.11067,
        "trades": 72920
      },
      {
        "open_time_utc": "2026-10-18T00:00+00:00",
        "open": 718.03,
        "high": 723.45,
        "low": 716.93,
        "close": 722.51,
        "quote_volume": 5890072.47509,
        "trades": 38596
      },
      {
        "open_time_utc": "2026-10-18T04:00+00:00",
        "open": 722.52,
        "high": 722.63,
        "low": 718.92,
        "close": 720.87,
        "quote_volume": 6871646.60833,
        "trades": 36109
      },
      {
        "open_time_utc": "2026-10-18T08:00+00:00",
        "open": 720.87,
        "high": 724.24,
        "low": 720.0,
        "close": 723.43,
        "quote_volume": 7063481.24316,
        "trades": 59496
      },
      {
        "open_time_utc": "2026-10-18T12:00+00:00",
        "open": 723.43,
        "high": 724.25,
        "low": 711.36,
        "close": 713.03,
        "quote_volume": 13665052.85589,
        "trades": 86598
      },
      {
        "open_time_utc": "2026-10-18T16:00+00:00",
        "open": 713.03,
        "high": 713.77,
        "low": 706.0,
        "close": 706.8,
        "quote_volume": 10861909.54858,
        "trades": 72921
      },
      {
        "open_time_utc": "2026-10-18T20:00+00:00",
        "open": 706.8,
        "high": 723.97,
        "low": 705.86,
        "close": 723.36,
        "quote_volume": 10345249.31497,
        "trades": 67472
      },
      {
        "open_time_utc": "2026-10-19T00:00+00:00",
        "open": 723.36,
        "high": 728.76,
        "low": 721.8,
        "close": 726.55,
        "quote_volume": 10394496.71318,
        "trades": 62895
      },
      {
        "open_time_utc": "2026-10-19T04:00+00:00",
        "open": 726.56,
        "high": 729.49,
        "low": 726.14,
        "close": 726.85,
        "quote_volume": 13802256.40722,
        "trades": 59907
      },
      {
        "open_time_utc": "2026-10-19T08:00+00:00",
        "open": 726.85,
        "high": 727.96,
        "low": 723.19,
        "close": 725.88,
        "quote_volume": 14154653.91599,
        "trades": 93275
      },
      {
        "open_time_utc": "2026-10-19T12:00+00:00",
        "open": 725.89,
        "high": 730.75,
        "low": 724.45,
        "close": 724.77,
        "quote_volume": 23195049.20789,
        "trades": 113792
      },
      {
        "open_time_utc": "2026-10-19T16:00+00:00",
        "open": 724.77,
        "high": 728.48,
        "low": 724.0,
        "close": 726.96,
        "quote_volume": 6877854.87387,
        "trades": 47876
      },
      {
        "open_time_utc": "2026-10-19T20:00+00:00",
        "open": 726.96,
        "high": 733.64,
        "low": 726.76,
        "close": 732.13,
        "quote_volume": 6755580.84975,
        "trades": 39640
      },
      {
        "open_time_utc": "2026-10-20T00:00+00:00",
        "open": 732.14,
        "high": 732.39,
        "low": 725.0,
        "close": 730.6,
        "quote_volume": 7643977.22667,
        "trades": 57319
      },
      {
        "open_time_utc": "2026-10-20T04:00+00:00",
        "open": 730.61,
        "high": 731.97,
        "low": 728.0,
        "close": 728.58,
        "quote_volume": 7656987.19047,
        "trades": 50108
      },
      {
        "open_time_utc": "2026-10-20T08:00+00:00",
        "open": 728.58,
        "high": 729.9,
        "low": 727.0,
        "close": 728.68,
        "quote_volume": 10052113.71411,
        "trades": 63364
      },
      {
        "open_time_utc": "2026-10-20T12:00+00:00",
        "open": 728.69,
        "high": 741.99,
        "low": 728.37,
        "close": 734.25,
        "quote_volume": 24880354.61099,
        "trades": 160747
      },
      {
        "open_time_utc": "2026-10-20T16:00+00:00",
        "open": 734.26,
        "high": 739.63,
        "low": 733.27,
        "close": 739.08,
        "quote_volume": 10250216.82614,
        "trades": 85060
      },
      {
        "open_time_utc": "2026-10-20T20:00+00:00",
        "open": 739.09,
        "high": 743.0,
        "low": 738.44,
        "close": 741.69,
        "quote_volume": 6103147.7694,
        "trades": 42150
      },
      {
        "open_time_utc": "2026-10-21T00:00+00:00",
        "open": 741.7,
        "high": 744.52,
        "low": 739.89,
        "close": 740.37,
        "quote_volume": 9412196.59642,
        "trades": 51245
      },
      {
        "open_time_utc": "2026-10-21T04:00+00:00",
        "open": 740.37,
        "high": 748.0,
        "low": 740.21,
        "close": 747.46,
        "quote_volume": 10246057.44058,
        "trades": 60276
      },
      {
        "open_time_utc": "2026-10-21T08:00+00:00",
        "open": 747.47,
        "high": 749.99,
        "low": 745.62,
        "close": 746.77,
        "quote_volume": 13882326.87181,
        "trades": 73791
      },
      {
        "open_time_utc": "2026-10-21T12:00+00:00",
        "open": 746.78,
        "high": 750.48,
        "low": 744.0,
        "close": 749.53,
        "quote_volume": 25182170.15094,
        "trades": 137824
      },
      {
        "open_time_utc": "2026-10-21T16:00+00:00",
        "open": 749.53,
        "high": 751.86,
        "low": 747.71,
        "close": 749.01,
        "quote_volume": 12221751.46493,
        "trades": 82950
      },
      {
        "open_time_utc": "2026-10-21T20:00+00:00",
        "open": 749.01,
        "high": 751.0,
        "low": 746.04,
        "close": 746.31,
        "quote_volume": 10232462.97099,
        "trades": 64191
      },
      {
        "open_time_utc": "2026-10-22T00:00+00:00",
        "open": 746.32,
        "high": 749.75,
        "low": 740.0,
        "close": 742.11,
        "quote_volume": 17116795.48567,
        "trades": 74450
      },
      {
        "open_time_utc": "2026-10-22T04:00+00:00",
        "open": 742.1,
        "high": 742.78,
        "low": 736.77,
        "close": 737.32,
        "quote_volume": 11963611.91715,
        "trades": 66167
      },
      {
        "open_time_utc": "2026-10-22T08:00+00:00",
        "open": 737.32,
        "high": 737.63,
        "low": 730.35,
        "close": 733.12,
        "quote_volume": 14962764.31472,
        "trades": 81212
      },
      {
        "open_time_utc": "2026-10-22T12:00+00:00",
        "open": 733.12,
        "high": 735.49,
        "low": 729.76,
        "close": 731.12,
        "quote_volume": 13600679.41764,
        "trades": 114941
      },
      {
        "open_time_utc": "2026-10-22T16:00+00:00",
        "open": 731.13,
        "high": 733.49,
        "low": 725.62,
        "close": 731.93,
        "quote_volume": 11513158.43914,
        "trades": 96923
      },
      {
        "open_time_utc": "2026-10-22T20:00+00:00",
        "open": 731.93,
        "high": 733.22,
        "low": 729.29,
        "close": 731.28,
        "quote_volume": 4394871.8268,
        "trades": 46551
      },
      {
        "open_time_utc": "2026-10-23T00:00+00:00",
        "open": 731.28,
        "high": 741.0,
        "low": 730.1,
        "close": 739.92,
        "quote_volume": 9757344.87903,
        "trades": 62854
      },
      {
        "open_time_utc": "2026-10-23T04:00+00:00",
        "open": 739.93,
        "high": 746.57,
        "low": 738.53,
        "close": 744.82,
        "quote_volume": 15817461.87097,
        "trades": 71693
      },
      {
        "open_time_utc": "2026-10-23T08:00+00:00",
        "open": 744.83,
        "high": 749.27,
        "low": 743.16,
        "close": 747.7,
        "quote_volume": 27375724.99569,
        "trades": 98473
      }
    ],
    "risks": [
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
        "provider_asset_id": "BNBUSDT",
        "provider_symbol": "BNBUSDT",
        "price_usd": 747.7,
        "pct_24h": 1.913,
        "volume_24h": 83233998.80368,
        "last_updated": null,
        "fetched_at_utc": "2026-10-23T12:05:47+00:00",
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
        "price_usd": 746.55,
        "pct_24h": 1.94387,
        "volume_24h": 772000388.0,
        "last_updated": "2026-10-23T12:04:53.000Z",
        "fetched_at_utc": "2026-10-23T12:05:47+00:00",
        "price_diff_pct": 0.15380500200616434,
        "pct_24h_diff": 0.030869999999999953,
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
        "fetched_at_utc": "2026-10-23T12:05:47+00:00",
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
    "symbol": "WLDUSDT",
    "base_asset": "WLD",
    "price": 0.542,
    "score": 21.419756240249576,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 0.5390889676675188,
    "entry_high": 0.5436259999999999,
    "stop_loss": 0.510427,
    "take_profit_1": 0.6032184515012782,
    "take_profit_2": 0.6341489353350376,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": -0.24,
    "pct_3d": -2.00687036702224,
    "pct_7d": 1.8796992481203034,
    "quote_volume_24h": 50242727.21201,
    "trades_24h": 353099,
    "high_low_range_24h": 9.3400231570822,
    "rsi_1h": 47.76119402985074,
    "rsi_4h": 35.394581861012966,
    "ema20_4h": 0.5498536915727801,
    "ema50_4h": 0.5380129417839509,
    "ema20_1d": 0.5260126222655099,
    "ema50_1d": 0.48671474267670223,
    "atr_4h": 0.02310714285714289,
    "macd_hist_4h": -0.004853695987314414,
    "volume_ratio_24h": 0.9456498754558657,
    "support_level": 0.5380129417839509,
    "recent_low_4h_18": 0.5182,
    "recent_high_4h_36": 0.5983,
    "distance_to_support_pct": 0.7410710610099569,
    "binance_trade_url": "https://www.binance.com/en/trade/WLD_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AWLDUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=WLD",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=WLD",
    "invalidation": "跌破 0.510427 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-17T12:00+00:00",
        "open": 0.5137,
        "high": 0.5137,
        "low": 0.4941,
        "close": 0.4959,
        "quote_volume": 7686024.77157,
        "trades": 45865
      },
      {
        "open_time_utc": "2026-10-17T16:00+00:00",
        "open": 0.4958,
        "high": 0.5052,
        "low": 0.4866,
        "close": 0.5042,
        "quote_volume": 5857442.41918,
        "trades": 35258
      },
      {
        "open_time_utc": "2026-10-17T20:00+00:00",
        "open": 0.5042,
        "high": 0.507,
        "low": 0.478,
        "close": 0.4925,
        "quote_volume": 6316339.92647,
        "trades": 53964
      },
      {
        "open_time_utc": "2026-10-18T00:00+00:00",
        "open": 0.4925,
        "high": 0.499,
        "low": 0.4881,
        "close": 0.4967,
        "quote_volume": 4549501.14892,
        "trades": 39213
      },
      {
        "open_time_utc": "2026-10-18T04:00+00:00",
        "open": 0.4967,
        "high": 0.4971,
        "low": 0.4836,
        "close": 0.4892,
        "quote_volume": 2861073.1334,
        "trades": 21218
      },
      {
        "open_time_utc": "2026-10-18T08:00+00:00",
        "open": 0.4892,
        "high": 0.5126,
        "low": 0.4877,
        "close": 0.4989,
        "quote_volume": 7089706.96419,
        "trades": 50064
      },
      {
        "open_time_utc": "2026-10-18T12:00+00:00",
        "open": 0.4989,
        "high": 0.5022,
        "low": 0.4731,
        "close": 0.4767,
        "quote_volume": 7340543.47354,
        "trades": 76601
      },
      {
        "open_time_utc": "2026-10-18T16:00+00:00",
        "open": 0.4766,
        "high": 0.4804,
        "low": 0.4598,
        "close": 0.4627,
        "quote_volume": 4854830.02218,
        "trades": 40660
      },
      {
        "open_time_utc": "2026-10-18T20:00+00:00",
        "open": 0.4627,
        "high": 0.4907,
        "low": 0.4565,
        "close": 0.4892,
        "quote_volume": 6158901.12401,
        "trades": 59274
      },
      {
        "open_time_utc": "2026-10-19T00:00+00:00",
        "open": 0.4892,
        "high": 0.4955,
        "low": 0.4828,
        "close": 0.4918,
        "quote_volume": 3341155.05946,
        "trades": 31009
      },
      {
        "open_time_utc": "2026-10-19T04:00+00:00",
        "open": 0.4917,
        "high": 0.5105,
        "low": 0.4895,
        "close": 0.5079,
        "quote_volume": 4571305.0608,
        "trades": 31356
      },
      {
        "open_time_utc": "2026-10-19T08:00+00:00",
        "open": 0.5079,
        "high": 0.5118,
        "low": 0.4945,
        "close": 0.4984,
        "quote_volume": 7049488.39877,
        "trades": 58797
      },
      {
        "open_time_utc": "2026-10-19T12:00+00:00",
        "open": 0.4983,
        "high": 0.5164,
        "low": 0.498,
        "close": 0.5067,
        "quote_volume": 11555870.65109,
        "trades": 94125
      },
      {
        "open_time_utc": "2026-10-19T16:00+00:00",
        "open": 0.5066,
        "high": 0.518,
        "low": 0.5013,
        "close": 0.5068,
        "quote_volume": 4788432.52567,
        "trades": 36888
      },
      {
        "open_time_utc": "2026-10-19T20:00+00:00",
        "open": 0.5069,
        "high": 0.5375,
        "low": 0.5069,
        "close": 0.5335,
        "quote_volume": 8220185.25582,
        "trades": 84902
      },
      {
        "open_time_utc": "2026-10-20T00:00+00:00",
        "open": 0.5334,
        "high": 0.5495,
        "low": 0.5224,
        "close": 0.5442,
        "quote_volume": 15426005.03009,
        "trades": 172915
      },
      {
        "open_time_utc": "2026-10-20T04:00+00:00",
        "open": 0.5442,
        "high": 0.5543,
        "low": 0.5343,
        "close": 0.5399,
        "quote_volume": 13187240.30578,
        "trades": 111627
      },
      {
        "open_time_utc": "2026-10-20T08:00+00:00",
        "open": 0.5398,
        "high": 0.5451,
        "low": 0.528,
        "close": 0.5436,
        "quote_volume": 10708046.01475,
        "trades": 59926
      },
      {
        "open_time_utc": "2026-10-20T12:00+00:00",
        "open": 0.5435,
        "high": 0.5858,
        "low": 0.5426,
        "close": 0.5632,
        "quote_volume": 29789484.9646,
        "trades": 223929
      },
      {
        "open_time_utc": "2026-10-20T16:00+00:00",
        "open": 0.5631,
        "high": 0.5853,
        "low": 0.556,
        "close": 0.5824,
        "quote_volume": 15939743.47104,
        "trades": 89931
      },
      {
        "open_time_utc": "2026-10-20T20:00+00:00",
        "open": 0.5825,
        "high": 0.5961,
        "low": 0.5798,
        "close": 0.5877,
        "quote_volume": 15612652.94557,
        "trades": 92500
      },
      {
        "open_time_utc": "2026-10-21T00:00+00:00",
        "open": 0.5876,
        "high": 0.5941,
        "low": 0.5792,
        "close": 0.5916,
        "quote_volume": 13693281.52588,
        "trades": 82203
      },
      {
        "open_time_utc": "2026-10-21T04:00+00:00",
        "open": 0.5916,
        "high": 0.5983,
        "low": 0.579,
        "close": 0.5839,
        "quote_volume": 8071108.52808,
        "trades": 46617
      },
      {
        "open_time_utc": "2026-10-21T08:00+00:00",
        "open": 0.584,
        "high": 0.5949,
        "low": 0.5758,
        "close": 0.5941,
        "quote_volume": 9716532.30249,
        "trades": 44030
      },
      {
        "open_time_utc": "2026-10-21T12:00+00:00",
        "open": 0.5941,
        "high": 0.5968,
        "low": 0.5655,
        "close": 0.5739,
        "quote_volume": 13667471.01931,
        "trades": 69502
      },
      {
        "open_time_utc": "2026-10-21T16:00+00:00",
        "open": 0.5739,
        "high": 0.5778,
        "low": 0.5659,
        "close": 0.5695,
        "quote_volume": 4691575.97946,
        "trades": 25759
      },
      {
        "open_time_utc": "2026-10-21T20:00+00:00",
        "open": 0.5696,
        "high": 0.5849,
        "low": 0.5688,
        "close": 0.5842,
        "quote_volume": 5848095.83853,
        "trades": 50782
      },
      {
        "open_time_utc": "2026-10-22T00:00+00:00",
        "open": 0.5843,
        "high": 0.5898,
        "low": 0.5668,
        "close": 0.5719,
        "quote_volume": 12194467.23516,
        "trades": 99468
      },
      {
        "open_time_utc": "2026-10-22T04:00+00:00",
        "open": 0.5719,
        "high": 0.5753,
        "low": 0.5381,
        "close": 0.5403,
        "quote_volume": 12962708.41491,
        "trades": 69098
      },
      {
        "open_time_utc": "2026-10-22T08:00+00:00",
        "open": 0.5401,
        "high": 0.5531,
        "low": 0.5357,
        "close": 0.5463,
        "quote_volume": 7251506.64156,
        "trades": 51955
      },
      {
        "open_time_utc": "2026-10-22T12:00+00:00",
        "open": 0.5465,
        "high": 0.551,
        "low": 0.5182,
        "close": 0.5322,
        "quote_volume": 12822397.0362,
        "trades": 65560
      },
      {
        "open_time_utc": "2026-10-22T16:00+00:00",
        "open": 0.5323,
        "high": 0.5666,
        "low": 0.5229,
        "close": 0.5542,
        "quote_volume": 13877491.94491,
        "trades": 94560
      },
      {
        "open_time_utc": "2026-10-22T20:00+00:00",
        "open": 0.5542,
        "high": 0.557,
        "low": 0.5375,
        "close": 0.5459,
        "quote_volume": 4315369.80233,
        "trades": 33458
      },
      {
        "open_time_utc": "2026-10-23T00:00+00:00",
        "open": 0.5459,
        "high": 0.5625,
        "low": 0.5438,
        "close": 0.5531,
        "quote_volume": 6900902.54208,
        "trades": 54503
      },
      {
        "open_time_utc": "2026-10-23T04:00+00:00",
        "open": 0.5531,
        "high": 0.56,
        "low": 0.5444,
        "close": 0.5466,
        "quote_volume": 5362792.04891,
        "trades": 35159
      },
      {
        "open_time_utc": "2026-10-23T08:00+00:00",
        "open": 0.5466,
        "high": 0.5524,
        "low": 0.5345,
        "close": 0.542,
        "quote_volume": 7304973.63979,
        "trades": 70011
      }
    ],
    "risks": [
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "24h 动量未确认",
      "Blocking data-quality issue detected; paper plan creation is not allowed."
    ],
    "data_quality_status": "DATA_ERROR",
    "data_quality_message": "BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_ERROR",
        "provider_asset_id": "WLDUSDT",
        "provider_symbol": "WLDUSDT",
        "price_usd": 0.542,
        "pct_24h": -0.24,
        "volume_24h": 50242727.21201,
        "last_updated": null,
        "fetched_at_utc": "2026-10-23T12:05:47+00:00",
        "price_diff_pct": 0.0,
        "pct_24h_diff": 0.0,
        "volume_note": "Binance USDT spot 24h quoteVolume.",
        "message": "[BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.",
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
              "symbol": "WLDUSDT",
              "interval": "1d",
              "row_index": 38,
              "open_time": 1780444800000,
              "range_pct": 48.543689320388374
            }
          }
        ]
      },
      {
        "provider": "CoinGecko",
        "status": "DATA_OK",
        "provider_asset_id": "worldcoin-wld",
        "provider_symbol": "WLD",
        "price_usd": 0.54002,
        "pct_24h": -0.20488,
        "volume_24h": 333910110.0,
        "last_updated": "2026-10-23T12:04:53.000Z",
        "fetched_at_utc": "2026-10-23T12:05:47+00:00",
        "price_diff_pct": 0.36531365313654846,
        "pct_24h_diff": 0.035119999999999985,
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
        "provider_symbol": "WLD",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-10-23T12:05:47+00:00",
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
          "symbol": "WLDUSDT",
          "interval": "1d",
          "row_index": 38,
          "open_time": 1780444800000,
          "range_pct": 48.543689320388374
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
    "rank": 4,
    "symbol": "ZECUSDT",
    "base_asset": "ZEC",
    "price": 1229.83,
    "score": 15.563865994651689,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 1218.5483724228957,
    "entry_high": 1233.51949,
    "stop_loss": 1120.0238,
    "take_profit_1": 1438.0541936343438,
    "take_profit_2": 1544.0643248457918,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": -1.956,
    "pct_3d": 6.809852182522436,
    "pct_7d": 0.5823130586974701,
    "quote_volume_24h": 182453812.18521,
    "trades_24h": 552759,
    "high_low_range_24h": 6.344421052631577,
    "rsi_1h": 54.661506077273025,
    "rsi_4h": 44.13748428152271,
    "ema20_4h": 1233.622607284271,
    "ema50_4h": 1216.1161401426104,
    "ema20_1d": 1240.1281644408296,
    "ema50_1d": 1191.4894958876566,
    "atr_4h": 42.777142857142834,
    "macd_hist_4h": -9.282469973851676,
    "volume_ratio_24h": 0.9095779013893197,
    "support_level": 1216.1161401426104,
    "recent_low_4h_18": 1137.08,
    "recent_high_4h_36": 1368.4,
    "distance_to_support_pct": 1.1276768233485779,
    "binance_trade_url": "https://www.binance.com/en/trade/ZEC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ZEC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ZEC",
    "invalidation": "跌破 1120.0238 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-10-21T12:00+00:00",
        "open": 1286.4,
        "high": 1350.0,
        "low": 1283.54,
        "close": 1341.46,
        "quote_volume": 63541300.74266,
        "trades": 200439
      },
      {
        "open_time_utc": "2026-10-21T16:00+00:00",
        "open": 1341.46,
        "high": 1368.4,
        "low": 1330.45,
        "close": 1357.03,
        "quote_volume": 65626660.37455,
        "trades": 235051
      },
      {
        "open_time_utc": "2026-10-21T20:00+00:00",
        "open": 1356.96,
        "high": 1361.86,
        "low": 1305.0,
        "close": 1315.75,
        "quote_volume": 39171435.32933,
        "trades": 121767
      },
      {
        "open_time_utc": "2026-10-22T00:00+00:00",
        "open": 1315.67,
        "high": 1337.85,
        "low": 1287.75,
        "close": 1294.89,
        "quote_volume": 37191978.40901,
        "trades": 97920
      },
      {
        "open_time_utc": "2026-10-22T04:00+00:00",
        "open": 1294.9,
        "high": 1299.06,
        "low": 1256.97,
        "close": 1279.0,
        "quote_volume": 60808891.61648,
        "trades": 299670
      },
      {
        "open_time_utc": "2026-10-22T08:00+00:00",
        "open": 1279.0,
        "high": 1283.13,
        "low": 1226.0,
        "close": 1250.86,
        "quote_volume": 57641093.19116,
        "trades": 133671
      },
      {
        "open_time_utc": "2026-10-22T12:00+00:00",
        "open": 1250.92,
        "high": 1262.84,
        "low": 1217.19,
        "close": 1234.94,
        "quote_volume": 55439741.64534,
        "trades": 130766
      },
      {
        "open_time_utc": "2026-10-22T16:00+00:00",
        "open": 1234.86,
        "high": 1242.44,
        "low": 1187.5,
        "close": 1216.83,
        "quote_volume": 31769078.86973,
        "trades": 124209
      },
      {
        "open_time_utc": "2026-10-22T20:00+00:00",
        "open": 1216.75,
        "high": 1226.25,
        "low": 1203.74,
        "close": 1219.19,
        "quote_volume": 13025791.31855,
        "trades": 47704
      },
      {
        "open_time_utc": "2026-10-23T00:00+00:00",
        "open": 1219.49,
        "high": 1245.0,
        "low": 1211.21,
        "close": 1226.49,
        "quote_volume": 34283434.76938,
        "trades": 94321
      },
      {
        "open_time_utc": "2026-10-23T04:00+00:00",
        "open": 1226.41,
        "high": 1238.78,
        "low": 1213.24,
        "close": 1220.09,
        "quote_volume": 22512295.10297,
        "trades": 80151
      },
      {
        "open_time_utc": "2026-10-23T08:00+00:00",
        "open": 1220.09,
        "high": 1238.28,
        "low": 1198.62,
        "close": 1229.83,
        "quote_volume": 25557997.85293,
        "trades": 76968
      }
    ],
    "risks": [
      "日线趋势未完全确认",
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
        "price_usd": 1229.83,
        "pct_24h": -1.956,
        "volume_24h": 182453812.18521,
        "last_updated": null,
        "fetched_at_utc": "2026-10-23T12:05:47+00:00",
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
              "row_index": 39,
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
              "row_index": 40,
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
        "price_usd": 1225.07,
        "pct_24h": -1.92618,
        "volume_24h": 853600127.0,
        "last_updated": "2026-10-23T12:04:53.000Z",
        "fetched_at_utc": "2026-10-23T12:05:47+00:00",
        "price_diff_pct": 0.3870453639933968,
        "pct_24h_diff": 0.029819999999999958,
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
        "fetched_at_utc": "2026-10-23T12:05:47+00:00",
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
          "row_index": 39,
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
          "row_index": 40,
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
    "symbol": "SOLUSDT",
    "base_asset": "SOL",
    "price": 104.54,
    "score": 11.618844960924669,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 103.24608,
    "entry_high": 104.131,
    "stop_loss": 101.4944,
    "take_profit_1": 108.654,
    "take_profit_2": 113.00016,
    "risk_reward_1": 2.263055228927955,
    "risk_reward_2": 4.243858641654576,
    "pct_24h": 0.153,
    "pct_3d": 0.04785146904011661,
    "pct_7d": -1.050638902035017,
    "quote_volume_24h": 148281916.45802,
    "trades_24h": 440878,
    "high_low_range_24h": 2.1739130434782483,
    "rsi_1h": 58.749999999999964,
    "rsi_4h": 42.44851258581241,
    "ema20_4h": 105.00372363867046,
    "ema50_4h": 105.78015264679395,
    "ema20_1d": 108.16545755198108,
    "ema50_1d": 106.70410040846436,
    "atr_4h": 1.5585714285714272,
    "macd_hist_4h": -0.22857072780667675,
    "volume_ratio_24h": 0.8275852201674122,
    "support_level": 103.04,
    "recent_low_4h_18": 103.04,
    "recent_high_4h_36": 109.2,
    "distance_to_support_pct": 1.4557453416149002,
    "binance_trade_url": "https://www.binance.com/en/trade/SOL_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ASOLUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=SOL",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=SOL",
    "invalidation": "跌破 101.4944 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-17T12:00+00:00",
        "open": 104.67,
        "high": 104.69,
        "low": 103.48,
        "close": 103.62,
        "quote_volume": 17910945.81473,
        "trades": 60045
      },
      {
        "open_time_utc": "2026-10-17T16:00+00:00",
        "open": 103.62,
        "high": 104.23,
        "low": 102.96,
        "close": 104.11,
        "quote_volume": 17540601.8584,
        "trades": 54099
      },
      {
        "open_time_utc": "2026-10-17T20:00+00:00",
        "open": 104.1,
        "high": 104.34,
        "low": 101.25,
        "close": 103.47,
        "quote_volume": 30988922.5546,
        "trades": 106793
      },
      {
        "open_time_utc": "2026-10-18T00:00+00:00",
        "open": 103.46,
        "high": 104.79,
        "low": 103.2,
        "close": 104.52,
        "quote_volume": 23246801.33897,
        "trades": 61385
      },
      {
        "open_time_utc": "2026-10-18T04:00+00:00",
        "open": 104.53,
        "high": 104.59,
        "low": 103.21,
        "close": 103.31,
        "quote_volume": 11176676.98708,
        "trades": 38441
      },
      {
        "open_time_utc": "2026-10-18T08:00+00:00",
        "open": 103.3,
        "high": 104.37,
        "low": 102.99,
        "close": 104.0,
        "quote_volume": 25265289.81599,
        "trades": 55296
      },
      {
        "open_time_utc": "2026-10-18T12:00+00:00",
        "open": 104.01,
        "high": 104.32,
        "low": 101.75,
        "close": 102.23,
        "quote_volume": 37496304.30458,
        "trades": 141314
      },
      {
        "open_time_utc": "2026-10-18T16:00+00:00",
        "open": 102.22,
        "high": 102.52,
        "low": 100.43,
        "close": 100.83,
        "quote_volume": 24777697.12336,
        "trades": 96640
      },
      {
        "open_time_utc": "2026-10-18T20:00+00:00",
        "open": 100.83,
        "high": 104.34,
        "low": 100.49,
        "close": 104.11,
        "quote_volume": 34681860.85628,
        "trades": 122170
      },
      {
        "open_time_utc": "2026-10-19T00:00+00:00",
        "open": 104.11,
        "high": 105.9,
        "low": 103.77,
        "close": 105.25,
        "quote_volume": 28491304.14612,
        "trades": 80911
      },
      {
        "open_time_utc": "2026-10-19T04:00+00:00",
        "open": 105.25,
        "high": 106.22,
        "low": 105.11,
        "close": 105.65,
        "quote_volume": 24037374.39017,
        "trades": 59178
      },
      {
        "open_time_utc": "2026-10-19T08:00+00:00",
        "open": 105.65,
        "high": 105.98,
        "low": 104.37,
        "close": 104.69,
        "quote_volume": 34110130.47131,
        "trades": 71277
      },
      {
        "open_time_utc": "2026-10-19T12:00+00:00",
        "open": 104.69,
        "high": 105.61,
        "low": 103.54,
        "close": 104.15,
        "quote_volume": 62993215.76199,
        "trades": 148873
      },
      {
        "open_time_utc": "2026-10-19T16:00+00:00",
        "open": 104.15,
        "high": 104.75,
        "low": 103.66,
        "close": 104.03,
        "quote_volume": 25221625.51853,
        "trades": 81755
      },
      {
        "open_time_utc": "2026-10-19T20:00+00:00",
        "open": 104.03,
        "high": 105.69,
        "low": 103.96,
        "close": 105.08,
        "quote_volume": 21318950.84974,
        "trades": 61480
      },
      {
        "open_time_utc": "2026-10-20T00:00+00:00",
        "open": 105.08,
        "high": 105.45,
        "low": 103.67,
        "close": 105.34,
        "quote_volume": 27154561.354,
        "trades": 106605
      },
      {
        "open_time_utc": "2026-10-20T04:00+00:00",
        "open": 105.34,
        "high": 105.5,
        "low": 104.23,
        "close": 104.41,
        "quote_volume": 16829421.06119,
        "trades": 67345
      },
      {
        "open_time_utc": "2026-10-20T08:00+00:00",
        "open": 104.4,
        "high": 104.5,
        "low": 103.78,
        "close": 104.12,
        "quote_volume": 20042001.34749,
        "trades": 71196
      },
      {
        "open_time_utc": "2026-10-20T12:00+00:00",
        "open": 104.11,
        "high": 108.25,
        "low": 103.89,
        "close": 105.89,
        "quote_volume": 89519958.18101,
        "trades": 270092
      },
      {
        "open_time_utc": "2026-10-20T16:00+00:00",
        "open": 105.89,
        "high": 106.83,
        "low": 105.31,
        "close": 106.1,
        "quote_volume": 38820428.28097,
        "trades": 125948
      },
      {
        "open_time_utc": "2026-10-20T20:00+00:00",
        "open": 106.1,
        "high": 107.18,
        "low": 105.92,
        "close": 106.54,
        "quote_volume": 23350211.19362,
        "trades": 63172
      },
      {
        "open_time_utc": "2026-10-21T00:00+00:00",
        "open": 106.53,
        "high": 107.13,
        "low": 105.85,
        "close": 105.86,
        "quote_volume": 23022521.49384,
        "trades": 69944
      },
      {
        "open_time_utc": "2026-10-21T04:00+00:00",
        "open": 105.85,
        "high": 106.99,
        "low": 105.63,
        "close": 106.83,
        "quote_volume": 18801312.4949,
        "trades": 60648
      },
      {
        "open_time_utc": "2026-10-21T08:00+00:00",
        "open": 106.84,
        "high": 107.26,
        "low": 106.0,
        "close": 106.87,
        "quote_volume": 26335984.22189,
        "trades": 70872
      },
      {
        "open_time_utc": "2026-10-21T12:00+00:00",
        "open": 106.88,
        "high": 108.92,
        "low": 106.26,
        "close": 108.49,
        "quote_volume": 66351654.06493,
        "trades": 170423
      },
      {
        "open_time_utc": "2026-10-21T16:00+00:00",
        "open": 108.49,
        "high": 109.2,
        "low": 107.34,
        "close": 108.31,
        "quote_volume": 43112785.26916,
        "trades": 124964
      },
      {
        "open_time_utc": "2026-10-21T20:00+00:00",
        "open": 108.3,
        "high": 108.52,
        "low": 106.72,
        "close": 106.97,
        "quote_volume": 22982887.84533,
        "trades": 69313
      },
      {
        "open_time_utc": "2026-10-22T00:00+00:00",
        "open": 106.97,
        "high": 107.5,
        "low": 105.04,
        "close": 105.52,
        "quote_volume": 36219837.70135,
        "trades": 109725
      },
      {
        "open_time_utc": "2026-10-22T04:00+00:00",
        "open": 105.53,
        "high": 105.72,
        "low": 104.22,
        "close": 104.44,
        "quote_volume": 38164648.54983,
        "trades": 79565
      },
      {
        "open_time_utc": "2026-10-22T08:00+00:00",
        "open": 104.43,
        "high": 104.8,
        "low": 103.55,
        "close": 104.46,
        "quote_volume": 25726846.51165,
        "trades": 66343
      },
      {
        "open_time_utc": "2026-10-22T12:00+00:00",
        "open": 104.47,
        "high": 105.28,
        "low": 103.95,
        "close": 104.61,
        "quote_volume": 41139803.224,
        "trades": 108602
      },
      {
        "open_time_utc": "2026-10-22T16:00+00:00",
        "open": 104.62,
        "high": 104.91,
        "low": 103.04,
        "close": 103.63,
        "quote_volume": 31674891.61872,
        "trades": 99027
      },
      {
        "open_time_utc": "2026-10-22T20:00+00:00",
        "open": 103.64,
        "high": 104.1,
        "low": 103.06,
        "close": 103.65,
        "quote_volume": 17387736.07354,
        "trades": 56486
      },
      {
        "open_time_utc": "2026-10-23T00:00+00:00",
        "open": 103.65,
        "high": 104.85,
        "low": 103.46,
        "close": 104.25,
        "quote_volume": 18006193.14317,
        "trades": 66565
      },
      {
        "open_time_utc": "2026-10-23T04:00+00:00",
        "open": 104.26,
        "high": 104.79,
        "low": 103.84,
        "close": 104.32,
        "quote_volume": 18518311.50509,
        "trades": 49184
      },
      {
        "open_time_utc": "2026-10-23T08:00+00:00",
        "open": 104.31,
        "high": 104.91,
        "low": 103.82,
        "close": 104.54,
        "quote_volume": 22276499.14565,
        "trades": 61500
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
        "provider_asset_id": "SOLUSDT",
        "provider_symbol": "SOLUSDT",
        "price_usd": 104.54,
        "pct_24h": 0.153,
        "volume_24h": 148281916.45802,
        "last_updated": null,
        "fetched_at_utc": "2026-10-23T12:05:47+00:00",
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
        "price_usd": 104.33,
        "pct_24h": 0.1475,
        "volume_24h": 2070396589.0,
        "last_updated": "2026-10-23T12:04:53.000Z",
        "fetched_at_utc": "2026-10-23T12:05:47+00:00",
        "price_diff_pct": 0.2008800459154467,
        "pct_24h_diff": 0.005500000000000005,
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
        "fetched_at_utc": "2026-10-23T12:05:47+00:00",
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
