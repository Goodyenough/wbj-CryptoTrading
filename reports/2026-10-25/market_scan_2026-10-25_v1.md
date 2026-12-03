---
created: 2026-10-25 20:06:09 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: 131f09d42452
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-10-25 20:06:09 CST
- Run ID：`20261025_120502_0b656b54`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：131f09d42452
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-10-25T12:05:06.129000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-0.7398113952159502; ETH 7d=-1.831181694841899.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- PEPEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 3 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=solana&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- DOGEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=dogecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SUIUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=sui&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=near&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `BNB` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 743.07 - 745.77 | 707.23 | 818.81 | 856.00 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 2 | `PEPE` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 4.3997034e-06 - 4.48341e-06 | 4.16655e-06 | 5.08445e-06 | 5.287828e-06 或跌破 4h 关键支撑 | 2.34-3.08 | 只观察 |
| 3 | `ZEC` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 1,209.58 - 1,222.48 | 1,101.77 | 1,444.55 | 1,558.81 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 4 | `XRP` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 1.2571 - 1.2677 | 1.2358 | 1.3922 | 1.4479 或跌破 4h 关键支撑 | 4.88-6.97 | 只观察 |
| 5 | `BTC` | `REJECT` | 回踩支撑/4h EMA 附近 | 79,379.18 - 79,693.48 | 78,032.43 | 84,473.51 | 87,852.45 或跌破 4h 关键支撑 | 3.28-5.53 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `BNB` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.23% | 0.05 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `PEPE` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.22% | 0.20 pts | EXTERNAL_IDENTITY_AMBIGUOUS, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 3 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `ZEC` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 0.26% | 0.07 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `XRP` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.01% | 0.05 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `BTC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.14% | 0.04 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. BNB `BNBUSDT`

![BNBUSDT evidence chart](charts/131f09d42452_BNBUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +1.47%，7d +2.81%，4h RSI 52.93，24h 成交额 $87.0M。
- 交易失效条件：跌破 707.23 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | BNBUSDT | 743.54 | +1.47% | $87.0M | 0.00% | 0.00 pts | 2026-10-25T12:05:27+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | binancecoin | 741.82 | +1.52% | $838.9M | 0.23% | 0.05 pts | 2026-10-25T12:04:48.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-25T12:05:27+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 743.54 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +1.47% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +2.81% | 判断短线趋势是否延续 |
| 4h EMA20 | 738.50 | 判断短期趋势支撑 |
| 4h EMA50 | 737.07 | 判断中期趋势支撑 |
| 1d EMA20 | 741.59 | 判断日线趋势 |
| 1d EMA50 | 733.87 | 判断日线趋势 |
| 4h RSI14 | 52.93 | 判断是否过热/过弱 |
| 4h ATR14 | 8.5607 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 718.00 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 751.86 | TP/压力参考 |
| 支撑位 | 741.59 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `741.59`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `743.07 - 745.77`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `707.23`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `818.81`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `856.00`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-23T20:00+00:00 | 741.53 | 743.56 | 733.10 | 739.59 | $17.3M | 65865 |
| 2026-10-24T00:00+00:00 | 739.59 | 741.53 | 734.00 | 739.97 | $8.6M | 85313 |
| 2026-10-24T04:00+00:00 | 739.97 | 741.41 | 735.34 | 735.63 | $14.7M | 52365 |
| 2026-10-24T08:00+00:00 | 735.63 | 736.15 | 731.00 | 731.76 | $15.1M | 75666 |
| 2026-10-24T12:00+00:00 | 731.76 | 733.16 | 718.00 | 721.63 | $31.5M | 157534 |
| 2026-10-24T16:00+00:00 | 721.64 | 730.74 | 720.00 | 730.16 | $7.9M | 90420 |
| 2026-10-24T20:00+00:00 | 730.17 | 740.00 | 730.17 | 740.00 | $7.2M | 48420 |
| 2026-10-25T00:00+00:00 | 740.00 | 746.60 | 738.82 | 745.47 | $13.4M | 87440 |
| 2026-10-25T04:00+00:00 | 745.48 | 748.65 | 741.65 | 744.49 | $14.8M | 72772 |
| 2026-10-25T08:00+00:00 | 744.50 | 744.70 | 735.38 | 743.54 | $12.2M | 97073 |

### 2. PEPE `PEPEUSDT`

![PEPEUSDT evidence chart](charts/131f09d42452_PEPEUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +1.82%，7d +14.32%，4h RSI 49.16，24h 成交额 $41.9M。
- 交易失效条件：跌破 4.16655e-06 或 4h 收盘重新失守关键支撑。
- 主要风险：BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 3 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/PEPE_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=PEPE)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=PEPE)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | PEPEUSDT | 4.47e-06 | +1.82% | $41.9M | 0.00% | 0.00 pts | 2026-10-25T12:05:27+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | pepe | 4.46e-06 | +2.02% | $332.9M | 0.22% | 0.20 pts | 2026-10-25T12:04:48.000Z | EXTERNAL_IDENTITY_AMBIGUOUS | [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 3 exact matches; selected highest market-cap rank |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-25T12:05:27+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 4.47e-06 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +1.82% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +14.32% | 判断短线趋势是否延续 |
| 4h EMA20 | 4.4895084e-06 | 判断短期趋势支撑 |
| 4h EMA50 | 4.3909216e-06 | 判断中期趋势支撑 |
| 1d EMA20 | 4.2642059e-06 | 判断日线趋势 |
| 1d EMA50 | 4.0468228e-06 | 判断日线趋势 |
| 4h RSI14 | 49.16 | 判断是否过热/过弱 |
| 4h ATR14 | 2.0071429e-07 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 4.23e-06 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 5.11e-06 | TP/压力参考 |
| 支撑位 | 4.3909216e-06 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `4.3909216e-06`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `4.3997034e-06 - 4.48341e-06`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `4.16655e-06`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `5.08445e-06`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `5.287828e-06`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-23T20:00+00:00 | 4.7e-06 | 4.71e-06 | 4.5e-06 | 4.57e-06 | $8.0M | 23390 |
| 2026-10-24T00:00+00:00 | 4.57e-06 | 4.6e-06 | 4.51e-06 | 4.58e-06 | $4.7M | 16235 |
| 2026-10-24T04:00+00:00 | 4.58e-06 | 4.61e-06 | 4.4e-06 | 4.41e-06 | $7.7M | 28633 |
| 2026-10-24T08:00+00:00 | 4.42e-06 | 4.43e-06 | 4.31e-06 | 4.39e-06 | $12.4M | 30967 |
| 2026-10-24T12:00+00:00 | 4.39e-06 | 4.44e-06 | 4.23e-06 | 4.29e-06 | $16.3M | 49016 |
| 2026-10-24T16:00+00:00 | 4.29e-06 | 4.5e-06 | 4.23e-06 | 4.47e-06 | $7.5M | 34467 |
| 2026-10-24T20:00+00:00 | 4.48e-06 | 4.56e-06 | 4.47e-06 | 4.51e-06 | $4.8M | 18613 |
| 2026-10-25T00:00+00:00 | 4.52e-06 | 4.54e-06 | 4.45e-06 | 4.49e-06 | $3.6M | 14128 |
| 2026-10-25T04:00+00:00 | 4.49e-06 | 4.51e-06 | 4.35e-06 | 4.39e-06 | $5.5M | 16322 |
| 2026-10-25T08:00+00:00 | 4.39e-06 | 4.49e-06 | 4.33e-06 | 4.47e-06 | $4.1M | 17387 |

### 3. ZEC `ZECUSDT`

![ZECUSDT evidence chart](charts/131f09d42452_ZECUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +5.56%，7d +8.15%，4h RSI 48.30，24h 成交额 $131.8M。
- 交易失效条件：跌破 1101.7717 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/ZEC_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=ZEC)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=ZEC)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | ZECUSDT | 1,218.82 | +5.56% | $131.8M | 0.00% | 0.00 pts | 2026-10-25T12:05:27+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_OK | CONFIRMED | no | zcash | 1,215.63 | +5.49% | $643.3M | 0.26% | 0.07 pts | 2026-10-25T12:04:48.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-25T12:05:27+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1,218.82 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +5.56% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +8.15% | 判断短线趋势是否延续 |
| 4h EMA20 | 1,205.93 | 判断短期趋势支撑 |
| 4h EMA50 | 1,207.17 | 判断中期趋势支撑 |
| 1d EMA20 | 1,232.14 | 判断日线趋势 |
| 1d EMA50 | 1,191.85 | 判断日线趋势 |
| 4h RSI14 | 48.30 | 判断是否过热/过弱 |
| 4h ATR14 | 37.7271 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 1,118.55 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1,368.40 | TP/压力参考 |
| 支撑位 | 1,207.17 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `1,207.17`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `1,209.58 - 1,222.48`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1,101.77`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1,444.55`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1,558.81`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-23T20:00+00:00 | 1,225.83 | 1,236.15 | 1,158.36 | 1,182.98 | $30.8M | 114509 |
| 2026-10-24T00:00+00:00 | 1,182.98 | 1,185.79 | 1,162.55 | 1,172.96 | $29.8M | 118033 |
| 2026-10-24T04:00+00:00 | 1,172.96 | 1,178.96 | 1,162.19 | 1,164.24 | $20.3M | 49998 |
| 2026-10-24T08:00+00:00 | 1,164.24 | 1,170.00 | 1,142.22 | 1,155.97 | $20.5M | 68740 |
| 2026-10-24T12:00+00:00 | 1,155.96 | 1,165.50 | 1,118.55 | 1,146.00 | $39.6M | 166926 |
| 2026-10-24T16:00+00:00 | 1,145.99 | 1,197.12 | 1,136.74 | 1,190.45 | $23.7M | 85644 |
| 2026-10-24T20:00+00:00 | 1,190.45 | 1,213.59 | 1,190.35 | 1,208.00 | $16.0M | 46994 |
| 2026-10-25T00:00+00:00 | 1,208.01 | 1,225.90 | 1,203.71 | 1,213.00 | $19.0M | 44400 |
| 2026-10-25T04:00+00:00 | 1,213.05 | 1,225.95 | 1,185.92 | 1,197.51 | $16.9M | 46245 |
| 2026-10-25T08:00+00:00 | 1,197.51 | 1,222.23 | 1,176.48 | 1,218.82 | $16.2M | 54209 |

### 4. XRP `XRPUSDT`

![XRPUSDT evidence chart](charts/131f09d42452_XRPUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +1.40%，7d +0.28%，4h RSI 39.87，24h 成交额 $102.8M。
- 交易失效条件：跌破 1.235781 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/XRP_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AXRPUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=XRP)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=XRP)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | XRPUSDT | 1.3001 | +1.40% | $102.8M | 0.00% | 0.00 pts | 2026-10-25T12:05:27+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ripple | 1.3000 | +1.44% | $1.33B | 0.01% | 0.05 pts | 2026-10-25T12:04:48.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-25T12:05:27+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1.3001 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +1.40% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +0.28% | 判断短线趋势是否延续 |
| 4h EMA20 | 1.3050 | 判断短期趋势支撑 |
| 4h EMA50 | 1.3185 | 判断中期趋势支撑 |
| 1d EMA20 | 1.3540 | 判断日线趋势 |
| 1d EMA50 | 1.3678 | 判断日线趋势 |
| 4h RSI14 | 39.87 | 判断是否过热/过弱 |
| 4h ATR14 | 0.01865 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 1.2546 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1.3992 | TP/压力参考 |
| 支撑位 | 1.2546 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `1.2546`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `1.2571 - 1.2677`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1.2358`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1.3922`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1.4479`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-23T20:00+00:00 | 1.3033 | 1.3112 | 1.2817 | 1.2950 | $20.0M | 82941 |
| 2026-10-24T00:00+00:00 | 1.2950 | 1.2961 | 1.2831 | 1.2913 | $10.2M | 51112 |
| 2026-10-24T04:00+00:00 | 1.2913 | 1.2946 | 1.2839 | 1.2852 | $9.7M | 42735 |
| 2026-10-24T08:00+00:00 | 1.2852 | 1.2863 | 1.2734 | 1.2817 | $14.2M | 67453 |
| 2026-10-24T12:00+00:00 | 1.2817 | 1.2880 | 1.2546 | 1.2683 | $35.4M | 173348 |
| 2026-10-24T16:00+00:00 | 1.2683 | 1.2915 | 1.2631 | 1.2887 | $14.5M | 81022 |
| 2026-10-24T20:00+00:00 | 1.2888 | 1.3016 | 1.2888 | 1.2996 | $11.8M | 53027 |
| 2026-10-25T00:00+00:00 | 1.2996 | 1.3133 | 1.2985 | 1.3112 | $15.1M | 62990 |
| 2026-10-25T04:00+00:00 | 1.3112 | 1.3159 | 1.2944 | 1.3019 | $13.6M | 54313 |
| 2026-10-25T08:00+00:00 | 1.3019 | 1.3035 | 1.2891 | 1.3001 | $12.5M | 67630 |

### 5. BTC `BTCUSDT`

![BTCUSDT evidence chart](charts/131f09d42452_BTCUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -0.09%，7d -1.71%，4h RSI 32.65，24h 成交额 $776.9M。
- 交易失效条件：跌破 78032.429 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | BTCUSDT | 80,580.97 | -0.09% | $776.9M | 0.00% | 0.00 pts | 2026-10-25T12:05:27+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | bitcoin | 80,472.00 | -0.05% | $19.42B | 0.14% | 0.04 pts | 2026-10-25T12:04:48.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-25T12:05:27+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 80,580.97 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -0.09% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -1.71% | 判断短线趋势是否延续 |
| 4h EMA20 | 81,189.56 | 判断短期趋势支撑 |
| 4h EMA50 | 81,765.27 | 判断中期趋势支撑 |
| 1d EMA20 | 82,338.18 | 判断日线趋势 |
| 1d EMA50 | 80,870.44 | 判断日线趋势 |
| 4h RSI14 | 32.65 | 判断是否过热/过弱 |
| 4h ATR14 | 675.35 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 79,220.74 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 84,898.00 | TP/压力参考 |
| 支撑位 | 79,220.74 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `79,220.74`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `79,379.18 - 79,693.48`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `78,032.43`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `84,473.51`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `87,852.45`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-23T20:00+00:00 | 81,282.33 | 81,500.00 | 80,513.00 | 81,189.43 | $175.5M | 214472 |
| 2026-10-24T00:00+00:00 | 81,189.44 | 81,213.64 | 80,601.99 | 80,977.92 | $102.6M | 199927 |
| 2026-10-24T04:00+00:00 | 80,977.92 | 81,097.47 | 80,696.00 | 80,732.01 | $165.1M | 165213 |
| 2026-10-24T08:00+00:00 | 80,732.01 | 80,828.91 | 80,451.18 | 80,599.41 | $110.8M | 190349 |
| 2026-10-24T12:00+00:00 | 80,599.41 | 80,846.01 | 79,220.74 | 79,803.75 | $346.0M | 570930 |
| 2026-10-24T16:00+00:00 | 79,803.74 | 80,638.67 | 79,580.00 | 80,489.11 | $135.0M | 306212 |
| 2026-10-24T20:00+00:00 | 80,489.11 | 80,933.56 | 80,304.71 | 80,888.16 | $82.4M | 156284 |
| 2026-10-25T00:00+00:00 | 80,888.15 | 81,033.69 | 80,771.72 | 80,862.98 | $75.8M | 161792 |
| 2026-10-25T04:00+00:00 | 80,862.98 | 80,959.97 | 80,430.45 | 80,672.83 | $61.2M | 148799 |
| 2026-10-25T08:00+00:00 | 80,672.84 | 80,697.04 | 80,087.70 | 80,580.97 | $76.8M | 208971 |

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
    "symbol": "BNBUSDT",
    "base_asset": "BNB",
    "price": 743.54,
    "score": 52.98179831708369,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 743.0740231769073,
    "entry_high": 745.7706199999999,
    "stop_loss": 707.23,
    "take_profit_1": 818.8069647653606,
    "take_profit_2": 855.9992863538141,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 1.472,
    "pct_3d": 1.4434621261733227,
    "pct_7d": 2.8124999999999956,
    "quote_volume_24h": 86962640.85874,
    "trades_24h": 553319,
    "high_low_range_24h": 4.268802228412261,
    "rsi_1h": 64.21568627450975,
    "rsi_4h": 52.92501616031027,
    "ema20_4h": 738.5040849086915,
    "ema50_4h": 737.0720433358953,
    "ema20_1d": 741.5908414939195,
    "ema50_1d": 733.8691207033147,
    "atr_4h": 8.56071428571428,
    "macd_hist_4h": 0.36349458506015675,
    "volume_ratio_24h": 1.0983764398411318,
    "support_level": 741.5908414939195,
    "recent_low_4h_18": 718.0,
    "recent_high_4h_36": 751.86,
    "distance_to_support_pct": 0.2628347596841829,
    "binance_trade_url": "https://www.binance.com/en/trade/BNB_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABNBUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BNB",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BNB",
    "invalidation": "跌破 707.23 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-10-23T12:00+00:00",
        "open": 747.71,
        "high": 750.5,
        "low": 743.0,
        "close": 748.45,
        "quote_volume": 20062669.43224,
        "trades": 118946
      },
      {
        "open_time_utc": "2026-10-23T16:00+00:00",
        "open": 748.45,
        "high": 749.15,
        "low": 740.0,
        "close": 741.53,
        "quote_volume": 15293328.11184,
        "trades": 95385
      },
      {
        "open_time_utc": "2026-10-23T20:00+00:00",
        "open": 741.53,
        "high": 743.56,
        "low": 733.1,
        "close": 739.59,
        "quote_volume": 17313973.89224,
        "trades": 65865
      },
      {
        "open_time_utc": "2026-10-24T00:00+00:00",
        "open": 739.59,
        "high": 741.53,
        "low": 734.0,
        "close": 739.97,
        "quote_volume": 8644389.03897,
        "trades": 85313
      },
      {
        "open_time_utc": "2026-10-24T04:00+00:00",
        "open": 739.97,
        "high": 741.41,
        "low": 735.34,
        "close": 735.63,
        "quote_volume": 14680276.98331,
        "trades": 52365
      },
      {
        "open_time_utc": "2026-10-24T08:00+00:00",
        "open": 735.63,
        "high": 736.15,
        "low": 731.0,
        "close": 731.76,
        "quote_volume": 15132959.08454,
        "trades": 75666
      },
      {
        "open_time_utc": "2026-10-24T12:00+00:00",
        "open": 731.76,
        "high": 733.16,
        "low": 718.0,
        "close": 721.63,
        "quote_volume": 31534187.20256,
        "trades": 157534
      },
      {
        "open_time_utc": "2026-10-24T16:00+00:00",
        "open": 721.64,
        "high": 730.74,
        "low": 720.0,
        "close": 730.16,
        "quote_volume": 7927174.85308,
        "trades": 90420
      },
      {
        "open_time_utc": "2026-10-24T20:00+00:00",
        "open": 730.17,
        "high": 740.0,
        "low": 730.17,
        "close": 740.0,
        "quote_volume": 7193355.14849,
        "trades": 48420
      },
      {
        "open_time_utc": "2026-10-25T00:00+00:00",
        "open": 740.0,
        "high": 746.6,
        "low": 738.82,
        "close": 745.47,
        "quote_volume": 13362939.41416,
        "trades": 87440
      },
      {
        "open_time_utc": "2026-10-25T04:00+00:00",
        "open": 745.48,
        "high": 748.65,
        "low": 741.65,
        "close": 744.49,
        "quote_volume": 14840096.20988,
        "trades": 72772
      },
      {
        "open_time_utc": "2026-10-25T08:00+00:00",
        "open": 744.5,
        "high": 744.7,
        "low": 735.38,
        "close": 743.54,
        "quote_volume": 12178671.98008,
        "trades": 97073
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
        "price_usd": 743.54,
        "pct_24h": 1.472,
        "volume_24h": 86962640.85874,
        "last_updated": null,
        "fetched_at_utc": "2026-10-25T12:05:27+00:00",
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
        "price_usd": 741.82,
        "pct_24h": 1.51972,
        "volume_24h": 838864337.0,
        "last_updated": "2026-10-25T12:04:48.000Z",
        "fetched_at_utc": "2026-10-25T12:05:27+00:00",
        "price_diff_pct": 0.2313258197272391,
        "pct_24h_diff": 0.047719999999999985,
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
        "fetched_at_utc": "2026-10-25T12:05:27+00:00",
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
    "price": 4.47e-06,
    "score": 41.532596239329955,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 4.399703408267275e-06,
    "entry_high": 4.48341e-06,
    "stop_loss": 4.16655e-06,
    "take_profit_1": 5.08445e-06,
    "take_profit_2": 5.287828e-06,
    "risk_reward_1": 2.337736812241321,
    "risk_reward_2": 3.0772751469183186,
    "pct_24h": 1.822,
    "pct_3d": -0.6666666666666599,
    "pct_7d": 14.322250639386214,
    "quote_volume_24h": 41889762.35479462,
    "trades_24h": 150015,
    "high_low_range_24h": 7.801418439716312,
    "rsi_1h": 45.71428571428578,
    "rsi_4h": 49.16201117318436,
    "ema20_4h": 4.4895084246869005e-06,
    "ema50_4h": 4.390921565137002e-06,
    "ema20_1d": 4.26420587911157e-06,
    "ema50_1d": 4.046822805397578e-06,
    "atr_4h": 2.0071428571428566e-07,
    "macd_hist_4h": -3.134933165840361e-08,
    "volume_ratio_24h": 0.8078943231236506,
    "support_level": 4.390921565137002e-06,
    "recent_low_4h_18": 4.23e-06,
    "recent_high_4h_36": 5.11e-06,
    "distance_to_support_pct": 1.800953027511687,
    "binance_trade_url": "https://www.binance.com/en/trade/PEPE_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=PEPE",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=PEPE",
    "invalidation": "跌破 4.16655e-06 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-10-23T12:00+00:00",
        "open": 5.06e-06,
        "high": 5.11e-06,
        "low": 4.79e-06,
        "close": 4.87e-06,
        "quote_volume": 33573529.46084048,
        "trades": 82638
      },
      {
        "open_time_utc": "2026-10-23T16:00+00:00",
        "open": 4.87e-06,
        "high": 4.88e-06,
        "low": 4.65e-06,
        "close": 4.7e-06,
        "quote_volume": 11783736.87203697,
        "trades": 30386
      },
      {
        "open_time_utc": "2026-10-23T20:00+00:00",
        "open": 4.7e-06,
        "high": 4.71e-06,
        "low": 4.5e-06,
        "close": 4.57e-06,
        "quote_volume": 8009606.53867128,
        "trades": 23390
      },
      {
        "open_time_utc": "2026-10-24T00:00+00:00",
        "open": 4.57e-06,
        "high": 4.6e-06,
        "low": 4.51e-06,
        "close": 4.58e-06,
        "quote_volume": 4668929.43591501,
        "trades": 16235
      },
      {
        "open_time_utc": "2026-10-24T04:00+00:00",
        "open": 4.58e-06,
        "high": 4.61e-06,
        "low": 4.4e-06,
        "close": 4.41e-06,
        "quote_volume": 7671038.44367682,
        "trades": 28633
      },
      {
        "open_time_utc": "2026-10-24T08:00+00:00",
        "open": 4.42e-06,
        "high": 4.43e-06,
        "low": 4.31e-06,
        "close": 4.39e-06,
        "quote_volume": 12421338.17161165,
        "trades": 30967
      },
      {
        "open_time_utc": "2026-10-24T12:00+00:00",
        "open": 4.39e-06,
        "high": 4.44e-06,
        "low": 4.23e-06,
        "close": 4.29e-06,
        "quote_volume": 16284636.44459442,
        "trades": 49016
      },
      {
        "open_time_utc": "2026-10-24T16:00+00:00",
        "open": 4.29e-06,
        "high": 4.5e-06,
        "low": 4.23e-06,
        "close": 4.47e-06,
        "quote_volume": 7514814.60806992,
        "trades": 34467
      },
      {
        "open_time_utc": "2026-10-24T20:00+00:00",
        "open": 4.48e-06,
        "high": 4.56e-06,
        "low": 4.47e-06,
        "close": 4.51e-06,
        "quote_volume": 4835019.47739686,
        "trades": 18613
      },
      {
        "open_time_utc": "2026-10-25T00:00+00:00",
        "open": 4.52e-06,
        "high": 4.54e-06,
        "low": 4.45e-06,
        "close": 4.49e-06,
        "quote_volume": 3555152.5373517,
        "trades": 14128
      },
      {
        "open_time_utc": "2026-10-25T04:00+00:00",
        "open": 4.49e-06,
        "high": 4.51e-06,
        "low": 4.35e-06,
        "close": 4.39e-06,
        "quote_volume": 5497081.22077954,
        "trades": 16322
      },
      {
        "open_time_utc": "2026-10-25T08:00+00:00",
        "open": 4.39e-06,
        "high": 4.49e-06,
        "low": 4.33e-06,
        "close": 4.47e-06,
        "quote_volume": 4128386.57986284,
        "trades": 17387
      }
    ],
    "risks": [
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
        "price_usd": 4.47e-06,
        "pct_24h": 1.822,
        "volume_24h": 41889762.35479462,
        "last_updated": null,
        "fetched_at_utc": "2026-10-25T12:05:27+00:00",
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
        "price_usd": 4.46e-06,
        "pct_24h": 2.02118,
        "volume_24h": 332869330.0,
        "last_updated": "2026-10-25T12:04:48.000Z",
        "fetched_at_utc": "2026-10-25T12:05:27+00:00",
        "price_diff_pct": 0.22371364653245526,
        "pct_24h_diff": 0.19918000000000013,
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
        "fetched_at_utc": "2026-10-25T12:05:27+00:00",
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
    "rank": 3,
    "symbol": "ZECUSDT",
    "base_asset": "ZEC",
    "price": 1218.82,
    "score": 31.621742514137182,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 1209.5846414071198,
    "entry_high": 1222.4764599999999,
    "stop_loss": 1101.7717499999999,
    "take_profit_1": 1444.5481521106797,
    "take_profit_2": 1558.8069528142396,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 5.557,
    "pct_3d": -2.583244081397773,
    "pct_7d": 8.154971071593353,
    "quote_volume_24h": 131756685.06918,
    "trades_24h": 445460,
    "high_low_range_24h": 9.601716507979097,
    "rsi_1h": 60.55075506743113,
    "rsi_4h": 48.296085662238404,
    "ema20_4h": 1205.9260429314702,
    "ema50_4h": 1207.1703008055088,
    "ema20_1d": 1232.1440085126035,
    "ema50_1d": 1191.8484952031135,
    "atr_4h": 37.72714285714286,
    "macd_hist_4h": -0.49550942486935856,
    "volume_ratio_24h": 0.6285243427321782,
    "support_level": 1207.1703008055088,
    "recent_low_4h_18": 1118.55,
    "recent_high_4h_36": 1368.4,
    "distance_to_support_pct": 0.9650418989530785,
    "binance_trade_url": "https://www.binance.com/en/trade/ZEC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ZEC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ZEC",
    "invalidation": "跌破 1101.7717 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-10-23T12:00+00:00",
        "open": 1229.76,
        "high": 1258.61,
        "low": 1213.76,
        "close": 1240.48,
        "quote_volume": 41344175.41642,
        "trades": 122018
      },
      {
        "open_time_utc": "2026-10-23T16:00+00:00",
        "open": 1240.67,
        "high": 1257.73,
        "low": 1223.72,
        "close": 1225.8,
        "quote_volume": 27424612.50242,
        "trades": 79319
      },
      {
        "open_time_utc": "2026-10-23T20:00+00:00",
        "open": 1225.83,
        "high": 1236.15,
        "low": 1158.36,
        "close": 1182.98,
        "quote_volume": 30784837.92187,
        "trades": 114509
      },
      {
        "open_time_utc": "2026-10-24T00:00+00:00",
        "open": 1182.98,
        "high": 1185.79,
        "low": 1162.55,
        "close": 1172.96,
        "quote_volume": 29794006.40052,
        "trades": 118033
      },
      {
        "open_time_utc": "2026-10-24T04:00+00:00",
        "open": 1172.96,
        "high": 1178.96,
        "low": 1162.19,
        "close": 1164.24,
        "quote_volume": 20349820.6536,
        "trades": 49998
      },
      {
        "open_time_utc": "2026-10-24T08:00+00:00",
        "open": 1164.24,
        "high": 1170.0,
        "low": 1142.22,
        "close": 1155.97,
        "quote_volume": 20482740.08824,
        "trades": 68740
      },
      {
        "open_time_utc": "2026-10-24T12:00+00:00",
        "open": 1155.96,
        "high": 1165.5,
        "low": 1118.55,
        "close": 1146.0,
        "quote_volume": 39566997.64525,
        "trades": 166926
      },
      {
        "open_time_utc": "2026-10-24T16:00+00:00",
        "open": 1145.99,
        "high": 1197.12,
        "low": 1136.74,
        "close": 1190.45,
        "quote_volume": 23720714.8165,
        "trades": 85644
      },
      {
        "open_time_utc": "2026-10-24T20:00+00:00",
        "open": 1190.45,
        "high": 1213.59,
        "low": 1190.35,
        "close": 1208.0,
        "quote_volume": 16020204.82613,
        "trades": 46994
      },
      {
        "open_time_utc": "2026-10-25T00:00+00:00",
        "open": 1208.01,
        "high": 1225.9,
        "low": 1203.71,
        "close": 1213.0,
        "quote_volume": 19004961.17147,
        "trades": 44400
      },
      {
        "open_time_utc": "2026-10-25T04:00+00:00",
        "open": 1213.05,
        "high": 1225.95,
        "low": 1185.92,
        "close": 1197.51,
        "quote_volume": 16919680.11961,
        "trades": 46245
      },
      {
        "open_time_utc": "2026-10-25T08:00+00:00",
        "open": 1197.51,
        "high": 1222.23,
        "low": 1176.48,
        "close": 1218.82,
        "quote_volume": 16176232.66972,
        "trades": 54209
      }
    ],
    "risks": [
      "日线趋势未完全确认",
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
        "price_usd": 1218.82,
        "pct_24h": 5.557,
        "volume_24h": 131756685.06918,
        "last_updated": null,
        "fetched_at_utc": "2026-10-25T12:05:27+00:00",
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
              "row_index": 37,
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
              "row_index": 38,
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
        "price_usd": 1215.63,
        "pct_24h": 5.48929,
        "volume_24h": 643313695.0,
        "last_updated": "2026-10-25T12:04:48.000Z",
        "fetched_at_utc": "2026-10-25T12:05:27+00:00",
        "price_diff_pct": 0.2617285571290123,
        "pct_24h_diff": 0.06771000000000083,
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
        "fetched_at_utc": "2026-10-25T12:05:27+00:00",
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
          "row_index": 37,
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
          "row_index": 38,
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
    "rank": 4,
    "symbol": "XRPUSDT",
    "base_asset": "XRP",
    "price": 1.3001,
    "score": 22.434114694774678,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 1.2571092,
    "entry_high": 1.267655,
    "stop_loss": 1.235781,
    "take_profit_1": 1.392204,
    "take_profit_2": 1.44789216,
    "risk_reward_1": 4.880320738616086,
    "risk_reward_2": 6.973774016863987,
    "pct_24h": 1.398,
    "pct_3d": -1.87924528301886,
    "pct_7d": 0.2776706517547245,
    "quote_volume_24h": 102785755.6997,
    "trades_24h": 492082,
    "high_low_range_24h": 4.88601944842979,
    "rsi_1h": 55.72755417956654,
    "rsi_4h": 39.8710865561694,
    "ema20_4h": 1.304975555816443,
    "ema50_4h": 1.3184644435558277,
    "ema20_1d": 1.354049046914717,
    "ema50_1d": 1.3677971862521787,
    "atr_4h": 0.018650000000000024,
    "macd_hist_4h": 0.0003155341778687381,
    "volume_ratio_24h": 0.953318544054582,
    "support_level": 1.2546,
    "recent_low_4h_18": 1.2546,
    "recent_high_4h_36": 1.3992,
    "distance_to_support_pct": 3.626653913597977,
    "binance_trade_url": "https://www.binance.com/en/trade/XRP_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AXRPUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=XRP",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=XRP",
    "invalidation": "跌破 1.235781 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-19T12:00+00:00",
        "open": 1.3034,
        "high": 1.3152,
        "low": 1.2936,
        "close": 1.2985,
        "quote_volume": 19713164.0596,
        "trades": 94558
      },
      {
        "open_time_utc": "2026-10-19T16:00+00:00",
        "open": 1.2984,
        "high": 1.306,
        "low": 1.2951,
        "close": 1.3011,
        "quote_volume": 7853777.15011,
        "trades": 47120
      },
      {
        "open_time_utc": "2026-10-19T20:00+00:00",
        "open": 1.3011,
        "high": 1.3113,
        "low": 1.2998,
        "close": 1.3041,
        "quote_volume": 8275581.4716,
        "trades": 34694
      },
      {
        "open_time_utc": "2026-10-20T00:00+00:00",
        "open": 1.3041,
        "high": 1.3072,
        "low": 1.2865,
        "close": 1.3067,
        "quote_volume": 15695684.68821,
        "trades": 85452
      },
      {
        "open_time_utc": "2026-10-20T04:00+00:00",
        "open": 1.3067,
        "high": 1.3081,
        "low": 1.2957,
        "close": 1.2972,
        "quote_volume": 12538977.55552,
        "trades": 50842
      },
      {
        "open_time_utc": "2026-10-20T08:00+00:00",
        "open": 1.2972,
        "high": 1.3027,
        "low": 1.2902,
        "close": 1.2974,
        "quote_volume": 17844917.78703,
        "trades": 62059
      },
      {
        "open_time_utc": "2026-10-20T12:00+00:00",
        "open": 1.2974,
        "high": 1.3465,
        "low": 1.2953,
        "close": 1.3224,
        "quote_volume": 38828247.83383,
        "trades": 165347
      },
      {
        "open_time_utc": "2026-10-20T16:00+00:00",
        "open": 1.3224,
        "high": 1.332,
        "low": 1.3161,
        "close": 1.3291,
        "quote_volume": 12781138.9473,
        "trades": 62362
      },
      {
        "open_time_utc": "2026-10-20T20:00+00:00",
        "open": 1.3291,
        "high": 1.3445,
        "low": 1.3264,
        "close": 1.3358,
        "quote_volume": 11286363.3382,
        "trades": 49251
      },
      {
        "open_time_utc": "2026-10-21T00:00+00:00",
        "open": 1.3358,
        "high": 1.3431,
        "low": 1.3315,
        "close": 1.3324,
        "quote_volume": 13674314.24525,
        "trades": 60081
      },
      {
        "open_time_utc": "2026-10-21T04:00+00:00",
        "open": 1.3324,
        "high": 1.35,
        "low": 1.3314,
        "close": 1.3465,
        "quote_volume": 14500311.91725,
        "trades": 52344
      },
      {
        "open_time_utc": "2026-10-21T08:00+00:00",
        "open": 1.3464,
        "high": 1.3693,
        "low": 1.3427,
        "close": 1.3557,
        "quote_volume": 27878682.22283,
        "trades": 89167
      },
      {
        "open_time_utc": "2026-10-21T12:00+00:00",
        "open": 1.3557,
        "high": 1.3882,
        "low": 1.3525,
        "close": 1.3806,
        "quote_volume": 34176839.17125,
        "trades": 143708
      },
      {
        "open_time_utc": "2026-10-21T16:00+00:00",
        "open": 1.3807,
        "high": 1.3992,
        "low": 1.3766,
        "close": 1.3889,
        "quote_volume": 31945437.50344,
        "trades": 112670
      },
      {
        "open_time_utc": "2026-10-21T20:00+00:00",
        "open": 1.389,
        "high": 1.3929,
        "low": 1.3614,
        "close": 1.3654,
        "quote_volume": 20823275.97629,
        "trades": 79619
      },
      {
        "open_time_utc": "2026-10-22T00:00+00:00",
        "open": 1.3654,
        "high": 1.3698,
        "low": 1.337,
        "close": 1.3454,
        "quote_volume": 26063449.96257,
        "trades": 118072
      },
      {
        "open_time_utc": "2026-10-22T04:00+00:00",
        "open": 1.3454,
        "high": 1.353,
        "low": 1.3371,
        "close": 1.34,
        "quote_volume": 21542853.60283,
        "trades": 91329
      },
      {
        "open_time_utc": "2026-10-22T08:00+00:00",
        "open": 1.34,
        "high": 1.3402,
        "low": 1.3252,
        "close": 1.326,
        "quote_volume": 17419729.4449,
        "trades": 78741
      },
      {
        "open_time_utc": "2026-10-22T12:00+00:00",
        "open": 1.3261,
        "high": 1.3328,
        "low": 1.3146,
        "close": 1.3222,
        "quote_volume": 18376931.61748,
        "trades": 88876
      },
      {
        "open_time_utc": "2026-10-22T16:00+00:00",
        "open": 1.3223,
        "high": 1.3264,
        "low": 1.3028,
        "close": 1.3057,
        "quote_volume": 22491047.06239,
        "trades": 97769
      },
      {
        "open_time_utc": "2026-10-22T20:00+00:00",
        "open": 1.3058,
        "high": 1.3117,
        "low": 1.2954,
        "close": 1.3094,
        "quote_volume": 12702104.27845,
        "trades": 53350
      },
      {
        "open_time_utc": "2026-10-23T00:00+00:00",
        "open": 1.3093,
        "high": 1.3257,
        "low": 1.3065,
        "close": 1.3221,
        "quote_volume": 13726272.16367,
        "trades": 68306
      },
      {
        "open_time_utc": "2026-10-23T04:00+00:00",
        "open": 1.3221,
        "high": 1.3307,
        "low": 1.3172,
        "close": 1.3225,
        "quote_volume": 15488027.62449,
        "trades": 47631
      },
      {
        "open_time_utc": "2026-10-23T08:00+00:00",
        "open": 1.3226,
        "high": 1.3294,
        "low": 1.3156,
        "close": 1.3205,
        "quote_volume": 13467793.67475,
        "trades": 73827
      },
      {
        "open_time_utc": "2026-10-23T12:00+00:00",
        "open": 1.3205,
        "high": 1.3283,
        "low": 1.3025,
        "close": 1.3133,
        "quote_volume": 24174062.18734,
        "trades": 158001
      },
      {
        "open_time_utc": "2026-10-23T16:00+00:00",
        "open": 1.3133,
        "high": 1.3165,
        "low": 1.3,
        "close": 1.3032,
        "quote_volume": 11481104.56491,
        "trades": 67504
      },
      {
        "open_time_utc": "2026-10-23T20:00+00:00",
        "open": 1.3033,
        "high": 1.3112,
        "low": 1.2817,
        "close": 1.295,
        "quote_volume": 19966377.64731,
        "trades": 82941
      },
      {
        "open_time_utc": "2026-10-24T00:00+00:00",
        "open": 1.295,
        "high": 1.2961,
        "low": 1.2831,
        "close": 1.2913,
        "quote_volume": 10173591.30551,
        "trades": 51112
      },
      {
        "open_time_utc": "2026-10-24T04:00+00:00",
        "open": 1.2913,
        "high": 1.2946,
        "low": 1.2839,
        "close": 1.2852,
        "quote_volume": 9667760.53548,
        "trades": 42735
      },
      {
        "open_time_utc": "2026-10-24T08:00+00:00",
        "open": 1.2852,
        "high": 1.2863,
        "low": 1.2734,
        "close": 1.2817,
        "quote_volume": 14157623.68435,
        "trades": 67453
      },
      {
        "open_time_utc": "2026-10-24T12:00+00:00",
        "open": 1.2817,
        "high": 1.288,
        "low": 1.2546,
        "close": 1.2683,
        "quote_volume": 35407084.17213,
        "trades": 173348
      },
      {
        "open_time_utc": "2026-10-24T16:00+00:00",
        "open": 1.2683,
        "high": 1.2915,
        "low": 1.2631,
        "close": 1.2887,
        "quote_volume": 14512095.04995,
        "trades": 81022
      },
      {
        "open_time_utc": "2026-10-24T20:00+00:00",
        "open": 1.2888,
        "high": 1.3016,
        "low": 1.2888,
        "close": 1.2996,
        "quote_volume": 11755913.28084,
        "trades": 53027
      },
      {
        "open_time_utc": "2026-10-25T00:00+00:00",
        "open": 1.2996,
        "high": 1.3133,
        "low": 1.2985,
        "close": 1.3112,
        "quote_volume": 15089841.18248,
        "trades": 62990
      },
      {
        "open_time_utc": "2026-10-25T04:00+00:00",
        "open": 1.3112,
        "high": 1.3159,
        "low": 1.2944,
        "close": 1.3019,
        "quote_volume": 13565790.08327,
        "trades": 54313
      },
      {
        "open_time_utc": "2026-10-25T08:00+00:00",
        "open": 1.3019,
        "high": 1.3035,
        "low": 1.2891,
        "close": 1.3001,
        "quote_volume": 12497702.08136,
        "trades": 67630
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
        "provider_asset_id": "XRPUSDT",
        "provider_symbol": "XRPUSDT",
        "price_usd": 1.3001,
        "pct_24h": 1.398,
        "volume_24h": 102785755.6997,
        "last_updated": null,
        "fetched_at_utc": "2026-10-25T12:05:27+00:00",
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
        "price_usd": 1.3,
        "pct_24h": 1.44417,
        "volume_24h": 1330306430.0,
        "last_updated": "2026-10-25T12:04:48.000Z",
        "fetched_at_utc": "2026-10-25T12:05:27+00:00",
        "price_diff_pct": 0.007691716021843626,
        "pct_24h_diff": 0.046170000000000044,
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
        "fetched_at_utc": "2026-10-25T12:05:27+00:00",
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
    "price": 80580.97,
    "score": 2.8214356470273962,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 79379.18148,
    "entry_high": 79693.4835,
    "stop_loss": 78032.4289,
    "take_profit_1": 84473.51,
    "take_profit_2": 87852.4504,
    "risk_reward_1": 3.2829082547771486,
    "risk_reward_2": 5.5296881830038,
    "pct_24h": -0.089,
    "pct_3d": -1.3542630837157676,
    "pct_7d": -1.7096796503551226,
    "quote_volume_24h": 776882523.7259208,
    "trades_24h": 1552938,
    "high_low_range_24h": 2.2884790018371515,
    "rsi_1h": 54.20711305712765,
    "rsi_4h": 32.64939673715563,
    "ema20_4h": 81189.55716794985,
    "ema50_4h": 81765.26898005464,
    "ema20_1d": 82338.1810809756,
    "ema50_1d": 80870.4408469976,
    "atr_4h": 675.3478571428568,
    "macd_hist_4h": -41.16959173817361,
    "volume_ratio_24h": 0.6574489351267603,
    "support_level": 79220.74,
    "recent_low_4h_18": 79220.74,
    "recent_high_4h_36": 84898.0,
    "distance_to_support_pct": 1.717012489406189,
    "binance_trade_url": "https://www.binance.com/en/trade/BTC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BTC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BTC",
    "invalidation": "跌破 78032.429 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-10-21T12:00+00:00",
        "open": 83500.01,
        "high": 84828.0,
        "low": 83266.38,
        "close": 84540.01,
        "quote_volume": 457475969.334617,
        "trades": 1091807
      },
      {
        "open_time_utc": "2026-10-21T16:00+00:00",
        "open": 84540.01,
        "high": 84898.0,
        "low": 84180.09,
        "close": 84489.59,
        "quote_volume": 270230427.514811,
        "trades": 571312
      },
      {
        "open_time_utc": "2026-10-21T20:00+00:00",
        "open": 84489.59,
        "high": 84847.31,
        "low": 84057.59,
        "close": 84093.42,
        "quote_volume": 185996795.2418769,
        "trades": 374399
      },
      {
        "open_time_utc": "2026-10-22T00:00+00:00",
        "open": 84093.42,
        "high": 84377.21,
        "low": 82670.74,
        "close": 82925.14,
        "quote_volume": 357331481.8776175,
        "trades": 765013
      },
      {
        "open_time_utc": "2026-10-22T04:00+00:00",
        "open": 82925.14,
        "high": 82991.57,
        "low": 82111.0,
        "close": 82239.46,
        "quote_volume": 315012906.339094,
        "trades": 491200
      },
      {
        "open_time_utc": "2026-10-22T08:00+00:00",
        "open": 82239.46,
        "high": 82267.79,
        "low": 81653.0,
        "close": 81750.01,
        "quote_volume": 259278999.3901754,
        "trades": 497177
      },
      {
        "open_time_utc": "2026-10-22T12:00+00:00",
        "open": 81750.01,
        "high": 82086.96,
        "low": 81328.0,
        "close": 81681.69,
        "quote_volume": 350053011.9640797,
        "trades": 871194
      },
      {
        "open_time_utc": "2026-10-22T16:00+00:00",
        "open": 81681.69,
        "high": 81764.01,
        "low": 80939.54,
        "close": 81494.39,
        "quote_volume": 221276262.4123436,
        "trades": 574780
      },
      {
        "open_time_utc": "2026-10-22T20:00+00:00",
        "open": 81494.4,
        "high": 81568.01,
        "low": 81200.0,
        "close": 81416.09,
        "quote_volume": 97959490.1524859,
        "trades": 257857
      },
      {
        "open_time_utc": "2026-10-23T00:00+00:00",
        "open": 81416.09,
        "high": 82033.84,
        "low": 81118.42,
        "close": 81889.32,
        "quote_volume": 237151577.8737253,
        "trades": 539326
      },
      {
        "open_time_utc": "2026-10-23T04:00+00:00",
        "open": 81889.32,
        "high": 81982.54,
        "low": 81542.01,
        "close": 81579.52,
        "quote_volume": 111461958.2731793,
        "trades": 285674
      },
      {
        "open_time_utc": "2026-10-23T08:00+00:00",
        "open": 81579.52,
        "high": 81914.83,
        "low": 81550.09,
        "close": 81726.1,
        "quote_volume": 122533136.7274773,
        "trades": 274056
      },
      {
        "open_time_utc": "2026-10-23T12:00+00:00",
        "open": 81726.09,
        "high": 82060.88,
        "low": 81099.0,
        "close": 81692.01,
        "quote_volume": 257611025.5520818,
        "trades": 630691
      },
      {
        "open_time_utc": "2026-10-23T16:00+00:00",
        "open": 81692.01,
        "high": 81846.26,
        "low": 81250.01,
        "close": 81282.33,
        "quote_volume": 112342971.0760278,
        "trades": 264164
      },
      {
        "open_time_utc": "2026-10-23T20:00+00:00",
        "open": 81282.33,
        "high": 81500.0,
        "low": 80513.0,
        "close": 81189.43,
        "quote_volume": 175522794.0318709,
        "trades": 214472
      },
      {
        "open_time_utc": "2026-10-24T00:00+00:00",
        "open": 81189.44,
        "high": 81213.64,
        "low": 80601.99,
        "close": 80977.92,
        "quote_volume": 102643228.970954,
        "trades": 199927
      },
      {
        "open_time_utc": "2026-10-24T04:00+00:00",
        "open": 80977.92,
        "high": 81097.47,
        "low": 80696.0,
        "close": 80732.01,
        "quote_volume": 165095810.5479767,
        "trades": 165213
      },
      {
        "open_time_utc": "2026-10-24T08:00+00:00",
        "open": 80732.01,
        "high": 80828.91,
        "low": 80451.18,
        "close": 80599.41,
        "quote_volume": 110838452.2732012,
        "trades": 190349
      },
      {
        "open_time_utc": "2026-10-24T12:00+00:00",
        "open": 80599.41,
        "high": 80846.01,
        "low": 79220.74,
        "close": 79803.75,
        "quote_volume": 345975714.7455993,
        "trades": 570930
      },
      {
        "open_time_utc": "2026-10-24T16:00+00:00",
        "open": 79803.74,
        "high": 80638.67,
        "low": 79580.0,
        "close": 80489.11,
        "quote_volume": 135035582.2766424,
        "trades": 306212
      },
      {
        "open_time_utc": "2026-10-24T20:00+00:00",
        "open": 80489.11,
        "high": 80933.56,
        "low": 80304.71,
        "close": 80888.16,
        "quote_volume": 82414754.0430945,
        "trades": 156284
      },
      {
        "open_time_utc": "2026-10-25T00:00+00:00",
        "open": 80888.15,
        "high": 81033.69,
        "low": 80771.72,
        "close": 80862.98,
        "quote_volume": 75760317.4888983,
        "trades": 161792
      },
      {
        "open_time_utc": "2026-10-25T04:00+00:00",
        "open": 80862.98,
        "high": 80959.97,
        "low": 80430.45,
        "close": 80672.83,
        "quote_volume": 61190744.00688,
        "trades": 148799
      },
      {
        "open_time_utc": "2026-10-25T08:00+00:00",
        "open": 80672.84,
        "high": 80697.04,
        "low": 80087.7,
        "close": 80580.97,
        "quote_volume": 76832813.6134103,
        "trades": 208971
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
        "price_usd": 80580.97,
        "pct_24h": -0.089,
        "volume_24h": 776882523.7259208,
        "last_updated": null,
        "fetched_at_utc": "2026-10-25T12:05:27+00:00",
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
        "price_usd": 80472.0,
        "pct_24h": -0.04877,
        "volume_24h": 19415532445.0,
        "last_updated": "2026-10-25T12:04:48.000Z",
        "fetched_at_utc": "2026-10-25T12:05:27+00:00",
        "price_diff_pct": 0.13523043964350534,
        "pct_24h_diff": 0.040229999999999995,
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
        "fetched_at_utc": "2026-10-25T12:05:27+00:00",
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
