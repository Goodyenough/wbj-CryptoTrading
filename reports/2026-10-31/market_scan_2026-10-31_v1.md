---
created: 2026-10-31 20:05:58 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: 1b820dc30ad1
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-10-31 20:05:58 CST
- Run ID：`20261031_120503_fce69a67`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：1b820dc30ad1
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-10-31T12:05:06.546000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-4.7058588784278825; ETH 7d=-5.949907857262526.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- PEPEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- LINKUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- UNIUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=near&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=solana&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ENAUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethena&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `ZEC` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 1,267.88 - 1,285.54 | 1,162.30 | 1,505.52 | 1,619.92 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 2 | `PEPE` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 4.955805e-06 - 5.09524e-06 | 4.24535e-06 | 6.5858675e-06 | 7.36604e-06 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 3 | `LINK` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 11.4103 - 11.5546 | 10.1189 | 14.2094 | 15.5729 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 4 | `UNI` | `WATCH_ONLY` | 涨幅较远，只等深回调 | 6.4102 - 6.7163 | 6.1602 | 7.4834 | 7.7827 或跌破 4h 关键支撑 | 2.28-3.03 | 只等回调 |
| 5 | `ETH` | `REJECT` | 回踩支撑/4h EMA 附近 | 2,178.43 - 2,201.80 | 2,141.47 | 2,379.59 | 2,474.78 或跌破 4h 关键支撑 | 3.89-5.85 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `ZEC` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 0.38% | 0.09 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `PEPE` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.59% | 0.52 pts | EXTERNAL_IDENTITY_AMBIGUOUS, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `LINK` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.17% | 0.07 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `UNI` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.26% | 0.13 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `ETH` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.11% | 0.11 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. ZEC `ZECUSDT`

![ZECUSDT evidence chart](charts/1b820dc30ad1_ZECUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +3.23%，7d +10.38%，4h RSI 54.89，24h 成交额 $117.0M。
- 交易失效条件：跌破 1162.3 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_ERROR | CONFIRMED | yes | ZECUSDT | 1,281.69 | +3.23% | $117.0M | 0.00% | 0.00 pts | 2026-10-31T12:05:26+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_OK | CONFIRMED | no | zcash | 1,276.87 | +3.32% | $759.6M | 0.38% | 0.09 pts | 2026-10-31T12:04:57.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-31T12:05:26+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1,281.69 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +3.23% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +10.38% | 判断短线趋势是否延续 |
| 4h EMA20 | 1,265.35 | 判断短期趋势支撑 |
| 4h EMA50 | 1,252.00 | 判断中期趋势支撑 |
| 1d EMA20 | 1,245.58 | 判断日线趋势 |
| 1d EMA50 | 1,206.71 | 判断日线趋势 |
| 4h RSI14 | 54.89 | 判断是否过热/过弱 |
| 4h ATR14 | 56.6179 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 1,180.00 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1,398.14 | TP/压力参考 |
| 支撑位 | 1,265.35 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `1,265.35`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `1,267.88 - 1,285.54`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1,162.30`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1,505.52`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1,619.92`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-29T20:00+00:00 | 1,327.80 | 1,328.98 | 1,207.00 | 1,223.00 | $96.4M | 274764 |
| 2026-10-30T00:00+00:00 | 1,222.99 | 1,287.85 | 1,180.00 | 1,279.90 | $65.6M | 252574 |
| 2026-10-30T04:00+00:00 | 1,279.84 | 1,290.50 | 1,245.11 | 1,250.88 | $23.0M | 86898 |
| 2026-10-30T08:00+00:00 | 1,250.73 | 1,277.12 | 1,232.30 | 1,239.68 | $18.1M | 75851 |
| 2026-10-30T12:00+00:00 | 1,239.31 | 1,261.31 | 1,215.73 | 1,227.40 | $35.0M | 124073 |
| 2026-10-30T16:00+00:00 | 1,227.43 | 1,243.87 | 1,208.10 | 1,229.81 | $23.8M | 109082 |
| 2026-10-30T20:00+00:00 | 1,229.72 | 1,273.00 | 1,220.79 | 1,269.94 | $11.6M | 43540 |
| 2026-10-31T00:00+00:00 | 1,269.92 | 1,297.77 | 1,262.70 | 1,264.99 | $23.4M | 97814 |
| 2026-10-31T04:00+00:00 | 1,265.00 | 1,277.47 | 1,254.15 | 1,272.66 | $11.0M | 68286 |
| 2026-10-31T08:00+00:00 | 1,272.69 | 1,289.00 | 1,260.43 | 1,281.69 | $13.0M | 52049 |

### 2. PEPE `PEPEUSDT`

![PEPEUSDT evidence chart](charts/1b820dc30ad1_PEPEUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -3.98%，7d +14.93%，4h RSI 52.08，24h 成交额 $103.2M。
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
| Binance | DATA_OK | CONFIRMED | no | PEPEUSDT | 5.08e-06 | -3.98% | $103.2M | 0.00% | 0.00 pts | 2026-10-31T12:05:26+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | pepe | 5.05e-06 | -3.45% | $934.9M | 0.59% | 0.52 pts | 2026-10-31T12:04:57.000Z | EXTERNAL_IDENTITY_AMBIGUOUS | [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-31T12:05:26+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 5.08e-06 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -3.98% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +14.93% | 判断短线趋势是否延续 |
| 4h EMA20 | 4.9459132e-06 | 判断短期趋势支撑 |
| 4h EMA50 | 4.7416825e-06 | 判断中期趋势支撑 |
| 1d EMA20 | 4.4419159e-06 | 判断日线趋势 |
| 1d EMA50 | 4.1727526e-06 | 判断日线趋势 |
| 4h RSI14 | 52.08 | 判断是否过热/过弱 |
| 4h ATR14 | 4.0714286e-07 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 4.31e-06 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 5.68e-06 | TP/压力参考 |
| 支撑位 | 4.9459132e-06 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `4.9459132e-06`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `4.955805e-06 - 5.09524e-06`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `4.24535e-06`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `6.5858675e-06`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `7.36604e-06`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-29T20:00+00:00 | 5.25e-06 | 5.26e-06 | 4.4e-06 | 4.56e-06 | $72.9M | 301746 |
| 2026-10-30T00:00+00:00 | 4.55e-06 | 4.94e-06 | 4.31e-06 | 4.92e-06 | $36.4M | 167062 |
| 2026-10-30T04:00+00:00 | 4.93e-06 | 5.08e-06 | 4.83e-06 | 4.9e-06 | $25.3M | 66700 |
| 2026-10-30T08:00+00:00 | 4.9e-06 | 5.5e-06 | 4.84e-06 | 5.29e-06 | $49.9M | 119230 |
| 2026-10-30T12:00+00:00 | 5.28e-06 | 5.41e-06 | 4.96e-06 | 5.08e-06 | $49.9M | 174005 |
| 2026-10-30T16:00+00:00 | 5.08e-06 | 5.29e-06 | 5.01e-06 | 5.09e-06 | $19.8M | 87030 |
| 2026-10-30T20:00+00:00 | 5.09e-06 | 5.11e-06 | 4.91e-06 | 4.94e-06 | $7.7M | 31071 |
| 2026-10-31T00:00+00:00 | 4.94e-06 | 5.05e-06 | 4.9e-06 | 4.93e-06 | $6.5M | 23646 |
| 2026-10-31T04:00+00:00 | 4.92e-06 | 5.14e-06 | 4.81e-06 | 5.07e-06 | $11.0M | 37163 |
| 2026-10-31T08:00+00:00 | 5.07e-06 | 5.15e-06 | 4.98e-06 | 5.08e-06 | $9.3M | 30704 |

### 3. LINK `LINKUSDT`

![LINKUSDT evidence chart](charts/1b820dc30ad1_LINKUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +3.69%，7d -0.88%，4h RSI 51.93，24h 成交额 $33.3M。
- 交易失效条件：跌破 10.118905 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/LINK_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ALINKUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=LINK)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=LINK)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | LINKUSDT | 11.5200 | +3.69% | $33.3M | 0.00% | 0.00 pts | 2026-10-31T12:05:26+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | chainlink | 11.5000 | +3.76% | $425.7M | 0.17% | 0.07 pts | 2026-10-31T12:04:57.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-31T12:05:26+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 11.5200 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +3.69% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -0.88% | 判断短线趋势是否延续 |
| 4h EMA20 | 11.3875 | 判断短期趋势支撑 |
| 4h EMA50 | 11.5691 | 判断中期趋势支撑 |
| 1d EMA20 | 11.9762 | 判断日线趋势 |
| 1d EMA50 | 12.1482 | 判断日线趋势 |
| 4h RSI14 | 51.93 | 判断是否过热/过弱 |
| 4h ATR14 | 0.39057 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 10.2730 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 12.0160 | TP/压力参考 |
| 支撑位 | 11.3875 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `11.3875`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `11.4103 - 11.5546`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `10.1189`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `14.2094`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `15.5729`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-29T20:00+00:00 | 11.6930 | 11.6980 | 10.5400 | 10.6200 | $31.0M | 203617 |
| 2026-10-30T00:00+00:00 | 10.6210 | 10.9870 | 10.2730 | 10.9650 | $17.3M | 116536 |
| 2026-10-30T04:00+00:00 | 10.9650 | 11.1900 | 10.9120 | 11.0520 | $8.5M | 56947 |
| 2026-10-30T08:00+00:00 | 11.0520 | 11.1850 | 10.9600 | 11.0850 | $5.2M | 34795 |
| 2026-10-30T12:00+00:00 | 11.0850 | 11.2960 | 10.9140 | 11.0600 | $11.1M | 66305 |
| 2026-10-30T16:00+00:00 | 11.0590 | 11.2730 | 11.0230 | 11.1400 | $4.7M | 52038 |
| 2026-10-30T20:00+00:00 | 11.1380 | 11.4740 | 11.0910 | 11.4650 | $3.8M | 36368 |
| 2026-10-31T00:00+00:00 | 11.4660 | 11.7490 | 11.4590 | 11.4810 | $7.0M | 67228 |
| 2026-10-31T04:00+00:00 | 11.4810 | 11.5220 | 11.3330 | 11.3900 | $3.3M | 32232 |
| 2026-10-31T08:00+00:00 | 11.3890 | 11.5890 | 11.3240 | 11.5200 | $3.6M | 33189 |

### 4. UNI `UNIUSDT`

![UNIUSDT evidence chart](charts/1b820dc30ad1_UNIUSDT.svg)

- 入选原因：涨幅较远，只等深回调；24h +0.61%，7d +1.93%，4h RSI 49.37，24h 成交额 $50.8M。
- 交易失效条件：跌破 6.16019 或 4h 收盘重新失守关键支撑。
- 主要风险：距离支撑偏远，不能追市价；日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/UNI_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AUNIUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=UNI)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=UNI)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | UNIUSDT | 6.9580 | +0.61% | $50.8M | 0.00% | 0.00 pts | 2026-10-31T12:05:26+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | uniswap | 6.9400 | +0.73% | $580.6M | 0.26% | 0.13 pts | 2026-10-31T12:04:57.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-31T12:05:26+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 6.9580 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +0.61% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +1.93% | 判断短线趋势是否延续 |
| 4h EMA20 | 6.9939 | 判断短期趋势支撑 |
| 4h EMA50 | 7.0429 | 判断中期趋势支撑 |
| 1d EMA20 | 7.2546 | 判断日线趋势 |
| 1d EMA50 | 7.2224 | 判断日线趋势 |
| 4h RSI14 | 49.37 | 判断是否过热/过弱 |
| 4h ATR14 | 0.32221 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 6.2540 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 7.5210 | TP/压力参考 |
| 支撑位 | 6.2540 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `6.2540`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `6.4102 - 6.7163`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `6.1602`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `7.4834`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `7.7827`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-29T20:00+00:00 | 7.1760 | 7.1800 | 6.2540 | 6.4710 | $51.1M | 265467 |
| 2026-10-30T00:00+00:00 | 6.4690 | 6.7700 | 6.2610 | 6.7340 | $28.1M | 105558 |
| 2026-10-30T04:00+00:00 | 6.7340 | 6.8920 | 6.6720 | 6.7020 | $11.7M | 46750 |
| 2026-10-30T08:00+00:00 | 6.7010 | 6.9790 | 6.6680 | 6.8850 | $14.6M | 62838 |
| 2026-10-30T12:00+00:00 | 6.8830 | 7.1670 | 6.7900 | 6.9580 | $18.9M | 71438 |
| 2026-10-30T16:00+00:00 | 6.9570 | 7.0580 | 6.8510 | 6.9680 | $6.8M | 39334 |
| 2026-10-30T20:00+00:00 | 6.9680 | 7.2080 | 6.9000 | 7.1610 | $6.1M | 28695 |
| 2026-10-31T00:00+00:00 | 7.1620 | 7.2470 | 6.9760 | 6.9840 | $8.7M | 42143 |
| 2026-10-31T04:00+00:00 | 6.9850 | 7.0610 | 6.8930 | 6.9840 | $6.2M | 27930 |
| 2026-10-31T08:00+00:00 | 6.9830 | 7.0210 | 6.9240 | 6.9580 | $4.1M | 19515 |

### 5. ETH `ETHUSDT`

![ETHUSDT evidence chart](charts/1b820dc30ad1_ETHUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +0.52%，7d -5.09%，4h RSI 37.09，24h 成交额 $493.4M。
- 交易失效条件：跌破 2141.4688 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | ETHUSDT | 2,248.64 | +0.52% | $493.4M | 0.00% | 0.00 pts | 2026-10-31T12:05:26+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ethereum | 2,246.19 | +0.62% | $10.21B | 0.11% | 0.11 pts | 2026-10-31T12:04:57.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-31T12:05:26+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 2,248.64 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +0.52% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -5.09% | 判断短线趋势是否延续 |
| 4h EMA20 | 2,278.62 | 判断短期趋势支撑 |
| 4h EMA50 | 2,322.86 | 判断中期趋势支撑 |
| 1d EMA20 | 2,393.39 | 判断日线趋势 |
| 1d EMA50 | 2,435.88 | 判断日线趋势 |
| 4h RSI14 | 37.09 | 判断是否过热/过弱 |
| 4h ATR14 | 39.6029 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 2,174.08 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 2,391.55 | TP/压力参考 |
| 支撑位 | 2,174.08 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `2,174.08`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `2,178.43 - 2,201.80`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `2,141.47`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `2,379.59`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `2,474.78`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-29T20:00+00:00 | 2,336.90 | 2,337.10 | 2,233.00 | 2,253.13 | $476.5M | 1164281 |
| 2026-10-30T00:00+00:00 | 2,253.13 | 2,257.80 | 2,174.08 | 2,237.82 | $337.4M | 1386429 |
| 2026-10-30T04:00+00:00 | 2,237.82 | 2,259.02 | 2,226.80 | 2,237.07 | $144.1M | 501806 |
| 2026-10-30T08:00+00:00 | 2,237.07 | 2,252.70 | 2,221.27 | 2,236.62 | $114.9M | 462426 |
| 2026-10-30T12:00+00:00 | 2,236.63 | 2,262.49 | 2,208.40 | 2,227.44 | $224.9M | 755071 |
| 2026-10-30T16:00+00:00 | 2,227.42 | 2,247.75 | 2,217.46 | 2,240.32 | $161.5M | 493538 |
| 2026-10-30T20:00+00:00 | 2,240.31 | 2,248.22 | 2,234.21 | 2,245.54 | $50.0M | 147162 |
| 2026-10-31T00:00+00:00 | 2,245.54 | 2,252.62 | 2,239.38 | 2,240.00 | $27.0M | 136775 |
| 2026-10-31T04:00+00:00 | 2,240.00 | 2,249.00 | 2,237.00 | 2,244.04 | $18.1M | 67796 |
| 2026-10-31T08:00+00:00 | 2,244.04 | 2,252.00 | 2,238.57 | 2,248.64 | $16.4M | 125335 |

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
    "price": 1281.69,
    "score": 51.93569492844435,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 1267.8769286044724,
    "entry_high": 1285.53507,
    "stop_loss": 1162.3,
    "take_profit_1": 1505.5179979067088,
    "take_profit_2": 1619.9239972089451,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 3.23,
    "pct_3d": -0.13713039074370048,
    "pct_7d": 10.375384297413914,
    "quote_volume_24h": 117043977.73147,
    "trades_24h": 492677,
    "high_low_range_24h": 7.422398808045694,
    "rsi_1h": 72.55374530029883,
    "rsi_4h": 54.890808229759145,
    "ema20_4h": 1265.3462361322079,
    "ema50_4h": 1252.0001752326275,
    "ema20_1d": 1245.5773943507465,
    "ema50_1d": 1206.7055963876812,
    "atr_4h": 56.61785714285712,
    "macd_hist_4h": -1.7966678850318605,
    "volume_ratio_24h": 0.6428948403269172,
    "support_level": 1265.3462361322079,
    "recent_low_4h_18": 1180.0,
    "recent_high_4h_36": 1398.14,
    "distance_to_support_pct": 1.2916436150907096,
    "binance_trade_url": "https://www.binance.com/en/trade/ZEC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ZEC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ZEC",
    "invalidation": "跌破 1162.3 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-25T12:00+00:00",
        "open": 1218.86,
        "high": 1223.55,
        "low": 1196.11,
        "close": 1210.5,
        "quote_volume": 21807313.76881,
        "trades": 63673
      },
      {
        "open_time_utc": "2026-10-25T16:00+00:00",
        "open": 1210.55,
        "high": 1238.96,
        "low": 1205.19,
        "close": 1218.55,
        "quote_volume": 23546843.09621,
        "trades": 59503
      },
      {
        "open_time_utc": "2026-10-25T20:00+00:00",
        "open": 1218.55,
        "high": 1225.34,
        "low": 1184.24,
        "close": 1213.76,
        "quote_volume": 31517882.27503,
        "trades": 83750
      },
      {
        "open_time_utc": "2026-10-26T00:00+00:00",
        "open": 1213.71,
        "high": 1219.79,
        "low": 1178.0,
        "close": 1187.05,
        "quote_volume": 31746679.20075,
        "trades": 132393
      },
      {
        "open_time_utc": "2026-10-26T04:00+00:00",
        "open": 1187.05,
        "high": 1220.4,
        "low": 1185.99,
        "close": 1200.36,
        "quote_volume": 19307390.12606,
        "trades": 70172
      },
      {
        "open_time_utc": "2026-10-26T08:00+00:00",
        "open": 1200.33,
        "high": 1242.14,
        "low": 1191.91,
        "close": 1226.8,
        "quote_volume": 24901998.3649,
        "trades": 87035
      },
      {
        "open_time_utc": "2026-10-26T12:00+00:00",
        "open": 1226.73,
        "high": 1268.34,
        "low": 1215.68,
        "close": 1248.29,
        "quote_volume": 51007700.0017,
        "trades": 137036
      },
      {
        "open_time_utc": "2026-10-26T16:00+00:00",
        "open": 1248.3,
        "high": 1256.0,
        "low": 1220.81,
        "close": 1228.3,
        "quote_volume": 32361168.0398,
        "trades": 82126
      },
      {
        "open_time_utc": "2026-10-26T20:00+00:00",
        "open": 1228.49,
        "high": 1238.89,
        "low": 1210.49,
        "close": 1233.26,
        "quote_volume": 23545702.23048,
        "trades": 60302
      },
      {
        "open_time_utc": "2026-10-27T00:00+00:00",
        "open": 1233.34,
        "high": 1242.59,
        "low": 1217.0,
        "close": 1222.25,
        "quote_volume": 13783943.32151,
        "trades": 65884
      },
      {
        "open_time_utc": "2026-10-27T04:00+00:00",
        "open": 1222.35,
        "high": 1241.99,
        "low": 1212.49,
        "close": 1236.89,
        "quote_volume": 13935520.56624,
        "trades": 45597
      },
      {
        "open_time_utc": "2026-10-27T08:00+00:00",
        "open": 1236.89,
        "high": 1264.97,
        "low": 1234.34,
        "close": 1249.48,
        "quote_volume": 28621330.78513,
        "trades": 70328
      },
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
        "price_usd": 1281.69,
        "pct_24h": 3.23,
        "volume_24h": 117043977.73147,
        "last_updated": null,
        "fetched_at_utc": "2026-10-31T12:05:26+00:00",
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
              "row_index": 31,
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
              "row_index": 32,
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
        "price_usd": 1276.87,
        "pct_24h": 3.31972,
        "volume_24h": 759588433.0,
        "last_updated": "2026-10-31T12:04:57.000Z",
        "fetched_at_utc": "2026-10-31T12:05:26+00:00",
        "price_diff_pct": 0.3760659753918782,
        "pct_24h_diff": 0.0897199999999998,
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
        "fetched_at_utc": "2026-10-31T12:05:26+00:00",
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
          "row_index": 31,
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
          "row_index": 32,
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
    "price": 5.08e-06,
    "score": 48.936611512439576,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 4.955805023946899e-06,
    "entry_high": 5.095239999999999e-06,
    "stop_loss": 4.24535e-06,
    "take_profit_1": 6.585867535920347e-06,
    "take_profit_2": 7.3660400478937955e-06,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": -3.977,
    "pct_3d": 3.462321792260692,
    "pct_7d": 14.93212669683257,
    "quote_volume_24h": 103240637.95112269,
    "trades_24h": 380847,
    "high_low_range_24h": 12.474012474012476,
    "rsi_1h": 57.95454545454543,
    "rsi_4h": 52.08333333333332,
    "ema20_4h": 4.945913197551795e-06,
    "ema50_4h": 4.74168249450492e-06,
    "ema20_1d": 4.441915899861502e-06,
    "ema50_1d": 4.172752645277831e-06,
    "atr_4h": 4.0714285714285705e-07,
    "macd_hist_4h": -1.5842203698625587e-08,
    "volume_ratio_24h": 1.1178342963764325,
    "support_level": 4.945913197551795e-06,
    "recent_low_4h_18": 4.31e-06,
    "recent_high_4h_36": 5.68e-06,
    "distance_to_support_pct": 2.7110625903134844,
    "binance_trade_url": "https://www.binance.com/en/trade/PEPE_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=PEPE",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=PEPE",
    "invalidation": "跌破 4.24535e-06 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-25T12:00+00:00",
        "open": 4.46e-06,
        "high": 4.49e-06,
        "low": 4.37e-06,
        "close": 4.39e-06,
        "quote_volume": 4606122.0707958,
        "trades": 20642
      },
      {
        "open_time_utc": "2026-10-25T16:00+00:00",
        "open": 4.39e-06,
        "high": 4.43e-06,
        "low": 4.35e-06,
        "close": 4.36e-06,
        "quote_volume": 1913441.19345842,
        "trades": 10992
      },
      {
        "open_time_utc": "2026-10-25T20:00+00:00",
        "open": 4.36e-06,
        "high": 4.38e-06,
        "low": 4.23e-06,
        "close": 4.28e-06,
        "quote_volume": 3601456.44542797,
        "trades": 14480
      },
      {
        "open_time_utc": "2026-10-26T00:00+00:00",
        "open": 4.29e-06,
        "high": 4.3e-06,
        "low": 4.21e-06,
        "close": 4.29e-06,
        "quote_volume": 4268703.51414186,
        "trades": 19041
      },
      {
        "open_time_utc": "2026-10-26T04:00+00:00",
        "open": 4.29e-06,
        "high": 4.47e-06,
        "low": 4.27e-06,
        "close": 4.41e-06,
        "quote_volume": 7221806.11099785,
        "trades": 29841
      },
      {
        "open_time_utc": "2026-10-26T08:00+00:00",
        "open": 4.42e-06,
        "high": 4.45e-06,
        "low": 4.35e-06,
        "close": 4.37e-06,
        "quote_volume": 3795937.04566375,
        "trades": 13585
      },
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
        "price_usd": 5.08e-06,
        "pct_24h": -3.977,
        "volume_24h": 103240637.95112269,
        "last_updated": null,
        "fetched_at_utc": "2026-10-31T12:05:26+00:00",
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
        "price_usd": 5.05e-06,
        "pct_24h": -3.4549,
        "volume_24h": 934925393.0,
        "last_updated": "2026-10-31T12:04:57.000Z",
        "fetched_at_utc": "2026-10-31T12:05:26+00:00",
        "price_diff_pct": 0.5905511811023566,
        "pct_24h_diff": 0.5221,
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
        "fetched_at_utc": "2026-10-31T12:05:26+00:00",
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
    "symbol": "LINKUSDT",
    "base_asset": "LINK",
    "price": 11.52,
    "score": 25.1274351188517,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 11.410261366213389,
    "entry_high": 11.554559999999999,
    "stop_loss": 10.118905,
    "take_profit_1": 14.209422049320079,
    "take_profit_2": 15.572927732426772,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 3.692,
    "pct_3d": -0.7324429125377119,
    "pct_7d": -0.8776458440888035,
    "quote_volume_24h": 33282974.696,
    "trades_24h": 286122,
    "high_low_range_24h": 7.650723840938256,
    "rsi_1h": 63.177570093457945,
    "rsi_4h": 51.925545571245166,
    "ema20_4h": 11.387486393426535,
    "ema50_4h": 11.569078988786307,
    "ema20_1d": 11.976232942074429,
    "ema50_1d": 12.14819092263579,
    "atr_4h": 0.39057142857142857,
    "macd_hist_4h": 0.029988946573935873,
    "volume_ratio_24h": 1.3122589349110143,
    "support_level": 11.387486393426535,
    "recent_low_4h_18": 10.273,
    "recent_high_4h_36": 12.016,
    "distance_to_support_pct": 1.1636774086505985,
    "binance_trade_url": "https://www.binance.com/en/trade/LINK_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ALINKUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=LINK",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=LINK",
    "invalidation": "跌破 10.118905 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-25T12:00+00:00",
        "open": 11.41,
        "high": 11.458,
        "low": 11.32,
        "close": 11.431,
        "quote_volume": 1676868.24591,
        "trades": 23424
      },
      {
        "open_time_utc": "2026-10-25T16:00+00:00",
        "open": 11.43,
        "high": 11.549,
        "low": 11.394,
        "close": 11.491,
        "quote_volume": 1879889.52673,
        "trades": 22141
      },
      {
        "open_time_utc": "2026-10-25T20:00+00:00",
        "open": 11.492,
        "high": 11.554,
        "low": 11.324,
        "close": 11.456,
        "quote_volume": 3128239.16542,
        "trades": 40485
      },
      {
        "open_time_utc": "2026-10-26T00:00+00:00",
        "open": 11.455,
        "high": 11.495,
        "low": 11.267,
        "close": 11.33,
        "quote_volume": 3457907.79798,
        "trades": 44241
      },
      {
        "open_time_utc": "2026-10-26T04:00+00:00",
        "open": 11.331,
        "high": 11.483,
        "low": 11.316,
        "close": 11.357,
        "quote_volume": 1387670.85911,
        "trades": 19466
      },
      {
        "open_time_utc": "2026-10-26T08:00+00:00",
        "open": 11.358,
        "high": 11.517,
        "low": 11.273,
        "close": 11.478,
        "quote_volume": 1850943.85878,
        "trades": 22309
      },
      {
        "open_time_utc": "2026-10-26T12:00+00:00",
        "open": 11.477,
        "high": 11.629,
        "low": 11.354,
        "close": 11.534,
        "quote_volume": 3801070.25637,
        "trades": 44644
      },
      {
        "open_time_utc": "2026-10-26T16:00+00:00",
        "open": 11.534,
        "high": 11.548,
        "low": 11.343,
        "close": 11.382,
        "quote_volume": 3128284.82598,
        "trades": 40691
      },
      {
        "open_time_utc": "2026-10-26T20:00+00:00",
        "open": 11.383,
        "high": 11.409,
        "low": 11.251,
        "close": 11.406,
        "quote_volume": 1595192.67795,
        "trades": 30094
      },
      {
        "open_time_utc": "2026-10-27T00:00+00:00",
        "open": 11.406,
        "high": 11.425,
        "low": 11.274,
        "close": 11.338,
        "quote_volume": 3549087.71464,
        "trades": 50503
      },
      {
        "open_time_utc": "2026-10-27T04:00+00:00",
        "open": 11.339,
        "high": 11.432,
        "low": 11.312,
        "close": 11.377,
        "quote_volume": 1871974.54705,
        "trades": 21508
      },
      {
        "open_time_utc": "2026-10-27T08:00+00:00",
        "open": 11.377,
        "high": 11.409,
        "low": 11.228,
        "close": 11.323,
        "quote_volume": 1703070.66774,
        "trades": 20538
      },
      {
        "open_time_utc": "2026-10-27T12:00+00:00",
        "open": 11.322,
        "high": 11.5,
        "low": 11.279,
        "close": 11.457,
        "quote_volume": 3847558.96811,
        "trades": 35171
      },
      {
        "open_time_utc": "2026-10-27T16:00+00:00",
        "open": 11.457,
        "high": 11.518,
        "low": 11.437,
        "close": 11.489,
        "quote_volume": 1541408.69554,
        "trades": 16151
      },
      {
        "open_time_utc": "2026-10-27T20:00+00:00",
        "open": 11.489,
        "high": 11.6,
        "low": 11.441,
        "close": 11.583,
        "quote_volume": 1352079.59647,
        "trades": 14107
      },
      {
        "open_time_utc": "2026-10-28T00:00+00:00",
        "open": 11.582,
        "high": 11.827,
        "low": 11.552,
        "close": 11.752,
        "quote_volume": 2202862.93171,
        "trades": 21761
      },
      {
        "open_time_utc": "2026-10-28T04:00+00:00",
        "open": 11.753,
        "high": 11.788,
        "low": 11.7,
        "close": 11.781,
        "quote_volume": 1449091.46952,
        "trades": 13899
      },
      {
        "open_time_utc": "2026-10-28T08:00+00:00",
        "open": 11.782,
        "high": 11.891,
        "low": 11.754,
        "close": 11.768,
        "quote_volume": 1896995.88505,
        "trades": 17539
      },
      {
        "open_time_utc": "2026-10-28T12:00+00:00",
        "open": 11.767,
        "high": 11.767,
        "low": 11.483,
        "close": 11.571,
        "quote_volume": 4727710.74182,
        "trades": 42664
      },
      {
        "open_time_utc": "2026-10-28T16:00+00:00",
        "open": 11.571,
        "high": 11.861,
        "low": 11.465,
        "close": 11.858,
        "quote_volume": 3603124.42656,
        "trades": 39221
      },
      {
        "open_time_utc": "2026-10-28T20:00+00:00",
        "open": 11.858,
        "high": 11.995,
        "low": 11.714,
        "close": 11.819,
        "quote_volume": 3315461.36692,
        "trades": 32827
      },
      {
        "open_time_utc": "2026-10-29T00:00+00:00",
        "open": 11.82,
        "high": 11.843,
        "low": 11.289,
        "close": 11.4,
        "quote_volume": 4429187.29809,
        "trades": 37298
      },
      {
        "open_time_utc": "2026-10-29T04:00+00:00",
        "open": 11.399,
        "high": 11.613,
        "low": 11.355,
        "close": 11.367,
        "quote_volume": 2426874.11129,
        "trades": 21838
      },
      {
        "open_time_utc": "2026-10-29T08:00+00:00",
        "open": 11.366,
        "high": 11.646,
        "low": 11.365,
        "close": 11.624,
        "quote_volume": 2294887.53534,
        "trades": 23281
      },
      {
        "open_time_utc": "2026-10-29T12:00+00:00",
        "open": 11.624,
        "high": 11.975,
        "low": 11.566,
        "close": 11.969,
        "quote_volume": 5670400.20926,
        "trades": 53783
      },
      {
        "open_time_utc": "2026-10-29T16:00+00:00",
        "open": 11.97,
        "high": 12.016,
        "low": 11.63,
        "close": 11.694,
        "quote_volume": 3549504.53821,
        "trades": 36730
      },
      {
        "open_time_utc": "2026-10-29T20:00+00:00",
        "open": 11.693,
        "high": 11.698,
        "low": 10.54,
        "close": 10.62,
        "quote_volume": 30976047.06058,
        "trades": 203617
      },
      {
        "open_time_utc": "2026-10-30T00:00+00:00",
        "open": 10.621,
        "high": 10.987,
        "low": 10.273,
        "close": 10.965,
        "quote_volume": 17319280.33691,
        "trades": 116536
      },
      {
        "open_time_utc": "2026-10-30T04:00+00:00",
        "open": 10.965,
        "high": 11.19,
        "low": 10.912,
        "close": 11.052,
        "quote_volume": 8468986.76023,
        "trades": 56947
      },
      {
        "open_time_utc": "2026-10-30T08:00+00:00",
        "open": 11.052,
        "high": 11.185,
        "low": 10.96,
        "close": 11.085,
        "quote_volume": 5199931.29248,
        "trades": 34795
      },
      {
        "open_time_utc": "2026-10-30T12:00+00:00",
        "open": 11.085,
        "high": 11.296,
        "low": 10.914,
        "close": 11.06,
        "quote_volume": 11083716.80281,
        "trades": 66305
      },
      {
        "open_time_utc": "2026-10-30T16:00+00:00",
        "open": 11.059,
        "high": 11.273,
        "low": 11.023,
        "close": 11.14,
        "quote_volume": 4735611.58048,
        "trades": 52038
      },
      {
        "open_time_utc": "2026-10-30T20:00+00:00",
        "open": 11.138,
        "high": 11.474,
        "low": 11.091,
        "close": 11.465,
        "quote_volume": 3833751.84946,
        "trades": 36368
      },
      {
        "open_time_utc": "2026-10-31T00:00+00:00",
        "open": 11.466,
        "high": 11.749,
        "low": 11.459,
        "close": 11.481,
        "quote_volume": 6980003.7628,
        "trades": 67228
      },
      {
        "open_time_utc": "2026-10-31T04:00+00:00",
        "open": 11.481,
        "high": 11.522,
        "low": 11.333,
        "close": 11.39,
        "quote_volume": 3266355.69682,
        "trades": 32232
      },
      {
        "open_time_utc": "2026-10-31T08:00+00:00",
        "open": 11.389,
        "high": 11.589,
        "low": 11.324,
        "close": 11.52,
        "quote_volume": 3570260.24351,
        "trades": 33189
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
        "provider_asset_id": "LINKUSDT",
        "provider_symbol": "LINKUSDT",
        "price_usd": 11.52,
        "pct_24h": 3.692,
        "volume_24h": 33282974.696,
        "last_updated": null,
        "fetched_at_utc": "2026-10-31T12:05:26+00:00",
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
        "provider_asset_id": "chainlink",
        "provider_symbol": "LINK",
        "price_usd": 11.5,
        "pct_24h": 3.75756,
        "volume_24h": 425712768.0,
        "last_updated": "2026-10-31T12:04:57.000Z",
        "fetched_at_utc": "2026-10-31T12:05:26+00:00",
        "price_diff_pct": 0.1736111111111074,
        "pct_24h_diff": 0.06555999999999962,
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
        "provider_symbol": "LINK",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-10-31T12:05:26+00:00",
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
    "symbol": "UNIUSDT",
    "base_asset": "UNI",
    "price": 6.958,
    "score": 24.898666087528305,
    "setup": "涨幅较远，只等深回调",
    "verdict": "只等回调",
    "entry_low": 6.410235714285714,
    "entry_high": 6.716339285714286,
    "stop_loss": 6.160189999999999,
    "take_profit_1": 7.483395,
    "take_profit_2": 7.7827308,
    "risk_reward_1": 2.2825929210674825,
    "risk_reward_2": 3.025181996911417,
    "pct_24h": 0.608,
    "pct_3d": -0.9960159362549681,
    "pct_7d": 1.9337825959566457,
    "quote_volume_24h": 50776770.21773,
    "trades_24h": 227793,
    "high_low_range_24h": 6.730486008836523,
    "rsi_1h": 48.88888888888887,
    "rsi_4h": 49.368191721132895,
    "ema20_4h": 6.993890153603409,
    "ema50_4h": 7.042859397149128,
    "ema20_1d": 7.25464712488006,
    "ema50_1d": 7.22236642786357,
    "atr_4h": 0.32221428571428573,
    "macd_hist_4h": 0.0018591733991513253,
    "volume_ratio_24h": 1.2372638790146595,
    "support_level": 6.254,
    "recent_low_4h_18": 6.254,
    "recent_high_4h_36": 7.521,
    "distance_to_support_pct": 11.256795650783502,
    "binance_trade_url": "https://www.binance.com/en/trade/UNI_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AUNIUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=UNI",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=UNI",
    "invalidation": "跌破 6.16019 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-25T12:00+00:00",
        "open": 6.762,
        "high": 6.895,
        "low": 6.694,
        "close": 6.861,
        "quote_volume": 4130753.02276,
        "trades": 18343
      },
      {
        "open_time_utc": "2026-10-25T16:00+00:00",
        "open": 6.86,
        "high": 6.998,
        "low": 6.834,
        "close": 6.994,
        "quote_volume": 4048243.8833,
        "trades": 17064
      },
      {
        "open_time_utc": "2026-10-25T20:00+00:00",
        "open": 6.994,
        "high": 7.04,
        "low": 6.836,
        "close": 6.923,
        "quote_volume": 3675055.15387,
        "trades": 22784
      },
      {
        "open_time_utc": "2026-10-26T00:00+00:00",
        "open": 6.922,
        "high": 6.969,
        "low": 6.78,
        "close": 6.828,
        "quote_volume": 3826510.07647,
        "trades": 29586
      },
      {
        "open_time_utc": "2026-10-26T04:00+00:00",
        "open": 6.829,
        "high": 7.004,
        "low": 6.822,
        "close": 6.947,
        "quote_volume": 3196732.09365,
        "trades": 20030
      },
      {
        "open_time_utc": "2026-10-26T08:00+00:00",
        "open": 6.948,
        "high": 7.117,
        "low": 6.903,
        "close": 7.037,
        "quote_volume": 4449752.6062,
        "trades": 25239
      },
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
      }
    ],
    "risks": [
      "距离支撑偏远，不能追市价",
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
        "price_usd": 6.958,
        "pct_24h": 0.608,
        "volume_24h": 50776770.21773,
        "last_updated": null,
        "fetched_at_utc": "2026-10-31T12:05:26+00:00",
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
        "price_usd": 6.94,
        "pct_24h": 0.73365,
        "volume_24h": 580606839.0,
        "last_updated": "2026-10-31T12:04:57.000Z",
        "fetched_at_utc": "2026-10-31T12:05:26+00:00",
        "price_diff_pct": 0.25869502730669436,
        "pct_24h_diff": 0.12565000000000004,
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
        "fetched_at_utc": "2026-10-31T12:05:26+00:00",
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
    "symbol": "ETHUSDT",
    "base_asset": "ETH",
    "price": 2248.64,
    "score": 9.79521812882474,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 2178.42816,
    "entry_high": 2201.8019999999997,
    "stop_loss": 2141.4688,
    "take_profit_1": 2379.59225,
    "take_profit_2": 2474.7759400000004,
    "risk_reward_1": 3.894998137576041,
    "risk_reward_2": 5.851647032414481,
    "pct_24h": 0.516,
    "pct_3d": -3.9042735042735144,
    "pct_7d": -5.085432565678394,
    "quote_volume_24h": 493401328.002224,
    "trades_24h": 1703853,
    "high_low_range_24h": 2.4492845499003657,
    "rsi_1h": 59.77057758100197,
    "rsi_4h": 37.09229256615217,
    "ema20_4h": 2278.6170019056885,
    "ema50_4h": 2322.8595698039117,
    "ema20_1d": 2393.391617893746,
    "ema50_1d": 2435.8774068636717,
    "atr_4h": 39.60285714285705,
    "macd_hist_4h": -3.098708884643564,
    "volume_ratio_24h": 0.8475436530275384,
    "support_level": 2174.08,
    "recent_low_4h_18": 2174.08,
    "recent_high_4h_36": 2391.55,
    "distance_to_support_pct": 3.429496614659988,
    "binance_trade_url": "https://www.binance.com/en/trade/ETH_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ETH",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ETH",
    "invalidation": "跌破 2141.4688 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-25T12:00+00:00",
        "open": 2339.86,
        "high": 2350.43,
        "low": 2326.39,
        "close": 2344.44,
        "quote_volume": 51123519.944924,
        "trades": 212347
      },
      {
        "open_time_utc": "2026-10-25T16:00+00:00",
        "open": 2344.45,
        "high": 2365.4,
        "low": 2341.91,
        "close": 2351.05,
        "quote_volume": 34891470.341464,
        "trades": 171463
      },
      {
        "open_time_utc": "2026-10-25T20:00+00:00",
        "open": 2351.05,
        "high": 2352.9,
        "low": 2308.7,
        "close": 2329.87,
        "quote_volume": 65257047.245801,
        "trades": 369539
      },
      {
        "open_time_utc": "2026-10-26T00:00+00:00",
        "open": 2329.86,
        "high": 2338.45,
        "low": 2293.09,
        "close": 2303.1,
        "quote_volume": 91457631.151776,
        "trades": 599368
      },
      {
        "open_time_utc": "2026-10-26T04:00+00:00",
        "open": 2303.1,
        "high": 2329.85,
        "low": 2302.14,
        "close": 2318.71,
        "quote_volume": 51001490.298629,
        "trades": 279588
      },
      {
        "open_time_utc": "2026-10-26T08:00+00:00",
        "open": 2318.72,
        "high": 2338.27,
        "low": 2304.44,
        "close": 2334.05,
        "quote_volume": 63823217.803804,
        "trades": 306879
      },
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
        "price_usd": 2248.64,
        "pct_24h": 0.516,
        "volume_24h": 493401328.002224,
        "last_updated": null,
        "fetched_at_utc": "2026-10-31T12:05:26+00:00",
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
        "price_usd": 2246.19,
        "pct_24h": 0.62131,
        "volume_24h": 10205750058.0,
        "last_updated": "2026-10-31T12:04:57.000Z",
        "fetched_at_utc": "2026-10-31T12:05:26+00:00",
        "price_diff_pct": 0.10895474597978415,
        "pct_24h_diff": 0.10531000000000001,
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
        "fetched_at_utc": "2026-10-31T12:05:26+00:00",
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
