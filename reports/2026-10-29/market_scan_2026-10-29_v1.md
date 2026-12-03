---
created: 2026-10-29 20:06:08 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: bd9ddcfb1703
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-10-29 20:06:08 CST
- Run ID：`20261029_120503_04845fce`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：bd9ddcfb1703
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-10-29T12:05:05.545000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-3.270077492388823; ETH 7d=-4.611603389172769.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- PEPEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SUIUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=sui&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=solana&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ENAUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethena&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=near&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ripple&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `PEPE` | `WATCH_ONLY` | 趋势中，等回调入场 | 4.7336738e-06 - 4.8648214e-06 | 4.18625e-06 | 6.0252429e-06 | 6.6382405e-06 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 2 | `ZEC` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 1,267.51 - 1,278.13 | 1,192.33 | 1,433.80 | 1,514.28 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 3 | `BNB` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 735.56 - 741.21 | 723.08 | 768.99 | 799.75 或跌破 4h 关键支撑 | 2.00-4.01 | 只观察 |
| 4 | `BTC` | `REJECT` | 回踩支撑/4h EMA 附近 | 79,610.25 - 79,981.35 | 78,259.58 | 82,868.25 | 86,182.98 或跌破 4h 关键支撑 | 2.00-4.16 | 只观察 |
| 5 | `ETH` | `REJECT` | 回踩支撑/4h EMA 附近 | 2,298.03 - 2,315.91 | 2,259.04 | 2,405.68 | 2,501.91 或跌破 4h 关键支撑 | 2.06-4.07 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `PEPE` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.61% | 0.09 pts | EXTERNAL_IDENTITY_AMBIGUOUS, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `ZEC` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 0.41% | 0.12 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `BNB` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.14% | 0.02 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `BTC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.15% | 0.04 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `ETH` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.18% | 0.01 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. PEPE `PEPEUSDT`

![PEPEUSDT evidence chart](charts/bd9ddcfb1703_PEPEUSDT.svg)

- 入选原因：趋势中，等回调入场；24h -2.00%，7d +9.33%，4h RSI 72.39，24h 成交额 $106.2M。
- 交易失效条件：跌破 4.18625e-06 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | PEPEUSDT | 4.92e-06 | -2.00% | $106.2M | 0.00% | 0.00 pts | 2026-10-29T12:05:34+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | pepe | 4.89e-06 | -1.92% | $810.3M | 0.61% | 0.09 pts | 2026-10-29T12:04:51.000Z | EXTERNAL_IDENTITY_AMBIGUOUS | [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-29T12:05:34+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 4.92e-06 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -2.00% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +9.33% | 判断短线趋势是否延续 |
| 4h EMA20 | 4.7242254e-06 | 判断短期趋势支撑 |
| 4h EMA50 | 4.5517327e-06 | 判断中期趋势支撑 |
| 1d EMA20 | 4.3715371e-06 | 判断日线趋势 |
| 1d EMA50 | 4.1243259e-06 | 判断日线趋势 |
| 4h RSI14 | 72.39 | 判断是否过热/过弱 |
| 4h ATR14 | 2.2071429e-07 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 4.25e-06 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 5.23e-06 | TP/压力参考 |
| 支撑位 | 4.7242254e-06 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `4.7242254e-06`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `4.7336738e-06 - 4.8648214e-06`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `4.18625e-06`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `6.0252429e-06`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `6.6382405e-06`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-27T20:00+00:00 | 4.52e-06 | 4.62e-06 | 4.47e-06 | 4.6e-06 | $5.4M | 15426 |
| 2026-10-28T00:00+00:00 | 4.6e-06 | 5.02e-06 | 4.56e-06 | 4.93e-06 | $27.1M | 71293 |
| 2026-10-28T04:00+00:00 | 4.92e-06 | 4.93e-06 | 4.71e-06 | 4.86e-06 | $12.0M | 36175 |
| 2026-10-28T08:00+00:00 | 4.86e-06 | 5.05e-06 | 4.85e-06 | 4.99e-06 | $19.2M | 41770 |
| 2026-10-28T12:00+00:00 | 4.99e-06 | 5e-06 | 4.8e-06 | 4.85e-06 | $15.6M | 37967 |
| 2026-10-28T16:00+00:00 | 4.84e-06 | 4.98e-06 | 4.79e-06 | 4.97e-06 | $14.1M | 40052 |
| 2026-10-28T20:00+00:00 | 4.98e-06 | 5.23e-06 | 4.94e-06 | 5.03e-06 | $24.2M | 64743 |
| 2026-10-29T00:00+00:00 | 5.02e-06 | 5.15e-06 | 4.86e-06 | 4.96e-06 | $20.2M | 49564 |
| 2026-10-29T04:00+00:00 | 4.96e-06 | 5.18e-06 | 4.9e-06 | 4.91e-06 | $18.3M | 44170 |
| 2026-10-29T08:00+00:00 | 4.91e-06 | 5.07e-06 | 4.78e-06 | 4.92e-06 | $14.3M | 41712 |

### 2. ZEC `ZECUSDT`

![ZECUSDT evidence chart](charts/bd9ddcfb1703_ZECUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -2.36%，7d +1.85%，4h RSI 59.05，24h 成交额 $178.1M。
- 交易失效条件：跌破 1192.3327 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_ERROR | CONFIRMED | yes | ZECUSDT | 1,274.31 | -2.36% | $178.1M | 0.00% | 0.00 pts | 2026-10-29T12:05:34+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_OK | CONFIRMED | no | zcash | 1,269.06 | -2.25% | $837.0M | 0.41% | 0.12 pts | 2026-10-29T12:04:51.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-29T12:05:34+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1,274.31 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -2.36% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +1.85% | 判断短线趋势是否延续 |
| 4h EMA20 | 1,264.98 | 判断短期趋势支撑 |
| 4h EMA50 | 1,241.92 | 判断中期趋势支撑 |
| 1d EMA20 | 1,245.12 | 判断日线趋势 |
| 1d EMA50 | 1,203.31 | 判断日线趋势 |
| 4h RSI14 | 59.05 | 判断是否过热/过弱 |
| 4h ATR14 | 38.0257 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 1,210.49 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1,330.95 | TP/压力参考 |
| 支撑位 | 1,264.98 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `1,264.98`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `1,267.51 - 1,278.13`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1,192.33`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1,433.80`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1,514.28`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-27T20:00+00:00 | 1,299.07 | 1,326.68 | 1,291.16 | 1,309.60 | $18.4M | 63488 |
| 2026-10-28T00:00+00:00 | 1,309.50 | 1,327.45 | 1,291.77 | 1,322.67 | $22.5M | 72233 |
| 2026-10-28T04:00+00:00 | 1,322.63 | 1,330.95 | 1,302.32 | 1,311.32 | $18.7M | 70497 |
| 2026-10-28T08:00+00:00 | 1,311.18 | 1,327.04 | 1,298.11 | 1,302.06 | $15.8M | 46521 |
| 2026-10-28T12:00+00:00 | 1,302.06 | 1,302.60 | 1,265.02 | 1,276.00 | $30.5M | 99474 |
| 2026-10-28T16:00+00:00 | 1,276.00 | 1,300.33 | 1,263.89 | 1,299.25 | $29.6M | 106979 |
| 2026-10-28T20:00+00:00 | 1,299.22 | 1,319.32 | 1,283.00 | 1,311.01 | $35.6M | 150104 |
| 2026-10-29T00:00+00:00 | 1,311.08 | 1,317.14 | 1,230.40 | 1,239.90 | $45.1M | 193229 |
| 2026-10-29T04:00+00:00 | 1,239.89 | 1,256.72 | 1,234.18 | 1,240.52 | $17.5M | 67873 |
| 2026-10-29T08:00+00:00 | 1,240.57 | 1,276.07 | 1,237.68 | 1,274.31 | $19.6M | 62532 |

### 3. BNB `BNBUSDT`

![BNBUSDT evidence chart](charts/bd9ddcfb1703_BNBUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -2.60%，7d +0.94%，4h RSI 50.37，24h 成交额 $202.3M。
- 交易失效条件：跌破 723.07865 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/BNB_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ABNBUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=BNB)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=BNB)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | BNBUSDT | 739.84 | -2.60% | $202.3M | 0.00% | 0.00 pts | 2026-10-29T12:05:34+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | binancecoin | 738.79 | -2.58% | $1.61B | 0.14% | 0.02 pts | 2026-10-29T12:04:51.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-29T12:05:34+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 739.84 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -2.60% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +0.94% | 判断短线趋势是否延续 |
| 4h EMA20 | 746.69 | 判断短期趋势支撑 |
| 4h EMA50 | 742.77 | 判断中期趋势支撑 |
| 1d EMA20 | 743.51 | 判断日线趋势 |
| 1d EMA50 | 735.83 | 判断日线趋势 |
| 4h RSI14 | 50.37 | 判断是否过热/过弱 |
| 4h ATR14 | 10.1693 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 734.09 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 762.20 | TP/压力参考 |
| 支撑位 | 734.09 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `734.09`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `735.56 - 741.21`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `723.08`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `768.99`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `799.75`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-27T20:00+00:00 | 749.10 | 750.03 | 743.41 | 744.94 | $8.8M | 58467 |
| 2026-10-28T00:00+00:00 | 744.94 | 748.86 | 742.00 | 747.27 | $11.7M | 94168 |
| 2026-10-28T04:00+00:00 | 747.27 | 747.79 | 744.30 | 745.94 | $10.1M | 57370 |
| 2026-10-28T08:00+00:00 | 745.95 | 762.20 | 745.95 | 760.86 | $28.4M | 152722 |
| 2026-10-28T12:00+00:00 | 760.86 | 761.42 | 747.00 | 749.76 | $18.7M | 150051 |
| 2026-10-28T16:00+00:00 | 749.77 | 755.19 | 746.67 | 755.18 | $12.7M | 102426 |
| 2026-10-28T20:00+00:00 | 755.18 | 760.00 | 751.88 | 759.85 | $13.0M | 94912 |
| 2026-10-29T00:00+00:00 | 759.85 | 761.00 | 744.35 | 746.94 | $27.6M | 176473 |
| 2026-10-29T04:00+00:00 | 746.94 | 759.38 | 745.45 | 748.47 | $36.2M | 145467 |
| 2026-10-29T08:00+00:00 | 748.47 | 753.95 | 738.30 | 739.84 | $93.7M | 289840 |

### 4. BTC `BTCUSDT`

![BTCUSDT evidence chart](charts/bd9ddcfb1703_BTCUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -1.34%，7d -1.86%，4h RSI 53.17，24h 成交额 $1.14B。
- 交易失效条件：跌破 78259.58 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | BTCUSDT | 80,170.02 | -1.34% | $1.14B | 0.00% | 0.00 pts | 2026-10-29T12:05:34+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | bitcoin | 80,049.00 | -1.30% | $27.35B | 0.15% | 0.04 pts | 2026-10-29T12:04:51.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-29T12:05:34+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 80,170.02 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -1.34% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -1.86% | 判断短线趋势是否延续 |
| 4h EMA20 | 80,595.70 | 判断短期趋势支撑 |
| 4h EMA50 | 80,985.34 | 判断中期趋势支撑 |
| 1d EMA20 | 81,795.76 | 判断日线趋势 |
| 1d EMA50 | 80,841.71 | 判断日线趋势 |
| 4h RSI14 | 53.17 | 判断是否过热/过弱 |
| 4h ATR14 | 757.15 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 79,451.35 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 82,060.88 | TP/压力参考 |
| 支撑位 | 79,451.35 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `79,451.35`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `79,610.25 - 79,981.35`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `78,259.58`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `82,868.25`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `86,182.98`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-27T20:00+00:00 | 80,817.75 | 81,300.00 | 80,638.00 | 80,909.77 | $154.9M | 340574 |
| 2026-10-28T00:00+00:00 | 80,909.77 | 81,226.01 | 80,621.22 | 81,145.11 | $149.5M | 293915 |
| 2026-10-28T04:00+00:00 | 81,145.11 | 81,145.11 | 80,858.08 | 81,082.00 | $78.3M | 152270 |
| 2026-10-28T08:00+00:00 | 81,082.00 | 81,823.00 | 81,082.00 | 81,341.96 | $170.5M | 399270 |
| 2026-10-28T12:00+00:00 | 81,341.95 | 81,341.96 | 80,397.14 | 80,553.13 | $201.5M | 585816 |
| 2026-10-28T16:00+00:00 | 80,553.13 | 81,621.17 | 80,400.00 | 81,585.39 | $290.1M | 715634 |
| 2026-10-28T20:00+00:00 | 81,585.39 | 81,788.56 | 80,986.29 | 81,343.50 | $172.7M | 397808 |
| 2026-10-29T00:00+00:00 | 81,343.51 | 81,380.01 | 79,710.00 | 79,858.01 | $189.0M | 571368 |
| 2026-10-29T04:00+00:00 | 79,858.01 | 80,527.02 | 79,782.00 | 79,861.89 | $138.1M | 319002 |
| 2026-10-29T08:00+00:00 | 79,861.89 | 80,374.42 | 79,852.35 | 80,170.02 | $153.7M | 381840 |

### 5. ETH `ETHUSDT`

![ETHUSDT evidence chart](charts/bd9ddcfb1703_ETHUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -1.34%，7d -3.15%，4h RSI 52.75，24h 成交额 $486.1M。
- 交易失效条件：跌破 2259.0384 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | ETHUSDT | 2,325.28 | -1.34% | $486.1M | 0.00% | 0.00 pts | 2026-10-29T12:05:34+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ethereum | 2,321.13 | -1.34% | $10.71B | 0.18% | 0.01 pts | 2026-10-29T12:04:51.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-29T12:05:34+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 2,325.28 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -1.34% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -3.15% | 判断短线趋势是否延续 |
| 4h EMA20 | 2,340.30 | 判断短期趋势支撑 |
| 4h EMA50 | 2,363.40 | 判断中期趋势支撑 |
| 1d EMA20 | 2,425.36 | 判断日线趋势 |
| 1d EMA50 | 2,451.43 | 判断日线趋势 |
| 4h RSI14 | 52.75 | 判断是否过热/过弱 |
| 4h ATR14 | 32.1064 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 2,293.44 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 2,417.77 | TP/压力参考 |
| 支撑位 | 2,293.44 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `2,293.44`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `2,298.03 - 2,315.91`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `2,259.04`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `2,405.68`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `2,501.91`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-27T20:00+00:00 | 2,347.98 | 2,364.35 | 2,340.14 | 2,350.36 | $42.2M | 155452 |
| 2026-10-28T00:00+00:00 | 2,350.35 | 2,369.26 | 2,340.78 | 2,360.63 | $50.1M | 239834 |
| 2026-10-28T04:00+00:00 | 2,360.63 | 2,361.37 | 2,350.99 | 2,361.36 | $30.4M | 107945 |
| 2026-10-28T08:00+00:00 | 2,361.36 | 2,387.50 | 2,359.91 | 2,361.64 | $66.7M | 254010 |
| 2026-10-28T12:00+00:00 | 2,361.65 | 2,362.33 | 2,323.20 | 2,334.87 | $76.2M | 374000 |
| 2026-10-28T16:00+00:00 | 2,334.86 | 2,371.93 | 2,326.79 | 2,371.51 | $108.6M | 495208 |
| 2026-10-28T20:00+00:00 | 2,371.52 | 2,391.55 | 2,348.25 | 2,359.68 | $88.1M | 308899 |
| 2026-10-29T00:00+00:00 | 2,359.69 | 2,361.48 | 2,293.44 | 2,309.03 | $104.9M | 485527 |
| 2026-10-29T04:00+00:00 | 2,309.03 | 2,335.46 | 2,305.00 | 2,310.36 | $59.8M | 296926 |
| 2026-10-29T08:00+00:00 | 2,310.36 | 2,330.93 | 2,310.00 | 2,325.28 | $50.9M | 284200 |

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
    "price": 4.92e-06,
    "score": 44.85145054136127,
    "setup": "趋势中，等回调入场",
    "verdict": "只观察",
    "entry_low": 4.733673808598594e-06,
    "entry_high": 4.8648214285714286e-06,
    "stop_loss": 4.18625e-06,
    "take_profit_1": 6.025242855755034e-06,
    "take_profit_2": 6.638240474340045e-06,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": -2.004,
    "pct_3d": 13.103448275862073,
    "pct_7d": 9.333333333333327,
    "quote_volume_24h": 106209692.52297883,
    "trades_24h": 277954,
    "high_low_range_24h": 9.414225941422583,
    "rsi_1h": 38.57142857142864,
    "rsi_4h": 72.38805970149252,
    "ema20_4h": 4.7242253578828286e-06,
    "ema50_4h": 4.551732749580297e-06,
    "ema20_1d": 4.3715371471386235e-06,
    "ema50_1d": 4.124325902479694e-06,
    "atr_4h": 2.207142857142857e-07,
    "macd_hist_4h": 3.573533692633112e-08,
    "volume_ratio_24h": 2.0121361731862772,
    "support_level": 4.7242253578828286e-06,
    "recent_low_4h_18": 4.25e-06,
    "recent_high_4h_36": 5.23e-06,
    "distance_to_support_pct": 4.144058068493761,
    "binance_trade_url": "https://www.binance.com/en/trade/PEPE_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=PEPE",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=PEPE",
    "invalidation": "跌破 4.18625e-06 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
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
        "price_usd": 4.92e-06,
        "pct_24h": -2.004,
        "volume_24h": 106209692.52297883,
        "last_updated": null,
        "fetched_at_utc": "2026-10-29T12:05:34+00:00",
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
        "price_usd": 4.89e-06,
        "pct_24h": -1.91762,
        "volume_24h": 810256917.0,
        "last_updated": "2026-10-29T12:04:51.000Z",
        "fetched_at_utc": "2026-10-29T12:05:34+00:00",
        "price_diff_pct": 0.6097560975609869,
        "pct_24h_diff": 0.0863799999999999,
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
        "fetched_at_utc": "2026-10-29T12:05:34+00:00",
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
    "rank": 2,
    "symbol": "ZECUSDT",
    "base_asset": "ZEC",
    "price": 1274.31,
    "score": 43.22108051600754,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 1267.5075861674522,
    "entry_high": 1278.1329299999998,
    "stop_loss": 1192.33265,
    "take_profit_1": 1433.795474251178,
    "take_profit_2": 1514.2830823349038,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": -2.364,
    "pct_3d": 2.92963070660075,
    "pct_7d": 1.851911057115907,
    "quote_volume_24h": 178090745.44012,
    "trades_24h": 680126,
    "high_low_range_24h": 7.226918075422617,
    "rsi_1h": 40.063965884861375,
    "rsi_4h": 59.050135595577494,
    "ema20_4h": 1264.977630905641,
    "ema50_4h": 1241.9244549945884,
    "ema20_1d": 1245.1195303290071,
    "ema50_1d": 1203.3067665745525,
    "atr_4h": 38.02571428571428,
    "macd_hist_4h": -4.393855732123594,
    "volume_ratio_24h": 1.1168184216121764,
    "support_level": 1264.977630905641,
    "recent_low_4h_18": 1210.49,
    "recent_high_4h_36": 1330.95,
    "distance_to_support_pct": 0.7377497329875693,
    "binance_trade_url": "https://www.binance.com/en/trade/ZEC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ZEC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ZEC",
    "invalidation": "跌破 1192.3327 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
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
        "price_usd": 1274.31,
        "pct_24h": -2.364,
        "volume_24h": 178090745.44012,
        "last_updated": null,
        "fetched_at_utc": "2026-10-29T12:05:34+00:00",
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
              "row_index": 33,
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
              "row_index": 34,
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
        "price_usd": 1269.06,
        "pct_24h": -2.24653,
        "volume_24h": 837022126.0,
        "last_updated": "2026-10-29T12:04:51.000Z",
        "fetched_at_utc": "2026-10-29T12:05:34+00:00",
        "price_diff_pct": 0.41198766391223485,
        "pct_24h_diff": 0.11746999999999996,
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
        "fetched_at_utc": "2026-10-29T12:05:34+00:00",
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
          "row_index": 33,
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
          "row_index": 34,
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
    "rank": 3,
    "symbol": "BNBUSDT",
    "base_asset": "BNB",
    "price": 739.84,
    "score": 24.458019755760056,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 735.55818,
    "entry_high": 741.2085000000001,
    "stop_loss": 723.07865,
    "take_profit_1": 768.9927200000002,
    "take_profit_2": 799.7524288000002,
    "risk_reward_1": 2.0,
    "risk_reward_2": 4.0098224008457475,
    "pct_24h": -2.599,
    "pct_3d": -0.31394424458007775,
    "pct_7d": 0.9386596812922976,
    "quote_volume_24h": 202296229.36805,
    "trades_24h": 957573,
    "high_low_range_24h": 3.0746309088446555,
    "rsi_1h": 34.07368235501498,
    "rsi_4h": 50.372913460400135,
    "ema20_4h": 746.6887659254376,
    "ema50_4h": 742.7710211811983,
    "ema20_1d": 743.5142885275808,
    "ema50_1d": 735.8262665339529,
    "atr_4h": 10.169285714285715,
    "macd_hist_4h": -0.628150042710554,
    "volume_ratio_24h": 2.480160367259711,
    "support_level": 734.09,
    "recent_low_4h_18": 734.09,
    "recent_high_4h_36": 762.2,
    "distance_to_support_pct": 0.7832827037556722,
    "binance_trade_url": "https://www.binance.com/en/trade/BNB_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABNBUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BNB",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BNB",
    "invalidation": "跌破 723.07865 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-10-25T12:00+00:00",
        "open": 743.54,
        "high": 743.54,
        "low": 735.82,
        "close": 742.69,
        "quote_volume": 7902304.64779,
        "trades": 76128
      },
      {
        "open_time_utc": "2026-10-25T16:00+00:00",
        "open": 742.7,
        "high": 744.18,
        "low": 740.49,
        "close": 742.28,
        "quote_volume": 7086237.22471,
        "trades": 51947
      },
      {
        "open_time_utc": "2026-10-25T20:00+00:00",
        "open": 742.29,
        "high": 742.95,
        "low": 735.58,
        "close": 738.69,
        "quote_volume": 5807565.17374,
        "trades": 48835
      },
      {
        "open_time_utc": "2026-10-26T00:00+00:00",
        "open": 738.68,
        "high": 742.86,
        "low": 734.08,
        "close": 736.55,
        "quote_volume": 11999595.10994,
        "trades": 115867
      },
      {
        "open_time_utc": "2026-10-26T04:00+00:00",
        "open": 736.55,
        "high": 743.5,
        "low": 736.26,
        "close": 738.66,
        "quote_volume": 10204875.47668,
        "trades": 98737
      },
      {
        "open_time_utc": "2026-10-26T08:00+00:00",
        "open": 738.66,
        "high": 743.93,
        "low": 732.45,
        "close": 743.43,
        "quote_volume": 13433188.62233,
        "trades": 112591
      },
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
        "provider_asset_id": "BNBUSDT",
        "provider_symbol": "BNBUSDT",
        "price_usd": 739.84,
        "pct_24h": -2.599,
        "volume_24h": 202296229.36805,
        "last_updated": null,
        "fetched_at_utc": "2026-10-29T12:05:34+00:00",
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
        "price_usd": 738.79,
        "pct_24h": -2.57919,
        "volume_24h": 1613992819.0,
        "last_updated": "2026-10-29T12:04:51.000Z",
        "fetched_at_utc": "2026-10-29T12:05:34+00:00",
        "price_diff_pct": 0.14192257785468052,
        "pct_24h_diff": 0.019810000000000105,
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
        "fetched_at_utc": "2026-10-29T12:05:34+00:00",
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
    "symbol": "BTCUSDT",
    "base_asset": "BTC",
    "price": 80170.02,
    "score": 17.04719436954936,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 79610.25270000001,
    "entry_high": 79981.35250000001,
    "stop_loss": 78259.57975,
    "take_profit_1": 82868.24830000002,
    "take_profit_2": 86182.97823200002,
    "risk_reward_1": 2.0,
    "risk_reward_2": 4.157714248294113,
    "pct_24h": -1.345,
    "pct_3d": -0.20252024362180654,
    "pct_7d": -1.8573404925102621,
    "quote_volume_24h": 1142238547.2918997,
    "trades_24h": 2964186,
    "high_low_range_24h": 2.6076527411867945,
    "rsi_1h": 29.849778849480202,
    "rsi_4h": 53.165979496926745,
    "ema20_4h": 80595.70085366967,
    "ema50_4h": 80985.33927195589,
    "ema20_1d": 81795.75867942985,
    "ema50_1d": 80841.71032973746,
    "atr_4h": 757.1464285714267,
    "macd_hist_4h": -23.109948277855295,
    "volume_ratio_24h": 1.1796728414136681,
    "support_level": 79451.35,
    "recent_low_4h_18": 79451.35,
    "recent_high_4h_36": 82060.88,
    "distance_to_support_pct": 0.9045409549365724,
    "binance_trade_url": "https://www.binance.com/en/trade/BTC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BTC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BTC",
    "invalidation": "跌破 78259.58 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-10-25T12:00+00:00",
        "open": 80580.97,
        "high": 80800.0,
        "low": 80245.0,
        "close": 80636.11,
        "quote_volume": 76669293.1660061,
        "trades": 242139
      },
      {
        "open_time_utc": "2026-10-25T16:00+00:00",
        "open": 80636.11,
        "high": 80951.57,
        "low": 80534.0,
        "close": 80567.47,
        "quote_volume": 88488455.8404299,
        "trades": 196765
      },
      {
        "open_time_utc": "2026-10-25T20:00+00:00",
        "open": 80567.47,
        "high": 80732.01,
        "low": 79845.86,
        "close": 80154.09,
        "quote_volume": 124833973.1197638,
        "trades": 432330
      },
      {
        "open_time_utc": "2026-10-26T00:00+00:00",
        "open": 80154.09,
        "high": 80386.01,
        "low": 79368.67,
        "close": 79598.02,
        "quote_volume": 213437687.8616765,
        "trades": 790080
      },
      {
        "open_time_utc": "2026-10-26T04:00+00:00",
        "open": 79598.02,
        "high": 80300.0,
        "low": 79580.01,
        "close": 80046.71,
        "quote_volume": 130014935.6562199,
        "trades": 430463
      },
      {
        "open_time_utc": "2026-10-26T08:00+00:00",
        "open": 80046.72,
        "high": 80575.45,
        "low": 79673.8,
        "close": 80416.01,
        "quote_volume": 160458038.9960861,
        "trades": 441426
      },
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
        "price_usd": 80170.02,
        "pct_24h": -1.345,
        "volume_24h": 1142238547.2918997,
        "last_updated": null,
        "fetched_at_utc": "2026-10-29T12:05:34+00:00",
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
        "price_usd": 80049.0,
        "pct_24h": -1.30422,
        "volume_24h": 27346380467.0,
        "last_updated": "2026-10-29T12:04:51.000Z",
        "fetched_at_utc": "2026-10-29T12:05:34+00:00",
        "price_diff_pct": 0.15095418461914326,
        "pct_24h_diff": 0.04078000000000004,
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
        "fetched_at_utc": "2026-10-29T12:05:34+00:00",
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
    "symbol": "ETHUSDT",
    "base_asset": "ETH",
    "price": 2325.28,
    "score": 15.204482393216708,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 2298.02688,
    "entry_high": 2315.9145,
    "stop_loss": 2259.0384,
    "take_profit_1": 2405.68115,
    "take_profit_2": 2501.908396,
    "risk_reward_1": 2.0593729195913526,
    "risk_reward_2": 4.066939134349703,
    "pct_24h": -1.345,
    "pct_3d": 0.05507745266781772,
    "pct_7d": -3.146424971468076,
    "quote_volume_24h": 486055722.232808,
    "trades_24h": 2238929,
    "high_low_range_24h": 4.27785335565789,
    "rsi_1h": 31.143622107477555,
    "rsi_4h": 52.75277924827953,
    "ema20_4h": 2340.3017794337925,
    "ema50_4h": 2363.3953814329407,
    "ema20_1d": 2425.357570992176,
    "ema50_1d": 2451.4345454983386,
    "atr_4h": 32.10642857142862,
    "macd_hist_4h": -0.3022387341665578,
    "volume_ratio_24h": 1.0380138704182482,
    "support_level": 2293.44,
    "recent_low_4h_18": 2293.44,
    "recent_high_4h_36": 2417.77,
    "distance_to_support_pct": 1.388307520580434,
    "binance_trade_url": "https://www.binance.com/en/trade/ETH_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ETH",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ETH",
    "invalidation": "跌破 2259.0384 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-23T12:00+00:00",
        "open": 2403.03,
        "high": 2417.77,
        "low": 2378.51,
        "close": 2407.85,
        "quote_volume": 115137179.742877,
        "trades": 523633
      },
      {
        "open_time_utc": "2026-10-23T16:00+00:00",
        "open": 2407.86,
        "high": 2413.98,
        "low": 2393.24,
        "close": 2394.51,
        "quote_volume": 61426539.079673,
        "trades": 308721
      },
      {
        "open_time_utc": "2026-10-23T20:00+00:00",
        "open": 2394.52,
        "high": 2405.22,
        "low": 2351.55,
        "close": 2387.6,
        "quote_volume": 90424163.551368,
        "trades": 210874
      },
      {
        "open_time_utc": "2026-10-24T00:00+00:00",
        "open": 2387.61,
        "high": 2390.24,
        "low": 2369.8,
        "close": 2382.82,
        "quote_volume": 40633974.205796,
        "trades": 191215
      },
      {
        "open_time_utc": "2026-10-24T04:00+00:00",
        "open": 2382.81,
        "high": 2386.21,
        "low": 2373.09,
        "close": 2375.01,
        "quote_volume": 29027364.711613,
        "trades": 98283
      },
      {
        "open_time_utc": "2026-10-24T08:00+00:00",
        "open": 2375.0,
        "high": 2375.94,
        "low": 2357.3,
        "close": 2365.74,
        "quote_volume": 39307581.456385,
        "trades": 170618
      },
      {
        "open_time_utc": "2026-10-24T12:00+00:00",
        "open": 2365.73,
        "high": 2373.18,
        "low": 2282.46,
        "close": 2306.41,
        "quote_volume": 223226623.334637,
        "trades": 909756
      },
      {
        "open_time_utc": "2026-10-24T16:00+00:00",
        "open": 2306.41,
        "high": 2342.79,
        "low": 2294.84,
        "close": 2339.62,
        "quote_volume": 87028102.392919,
        "trades": 384166
      },
      {
        "open_time_utc": "2026-10-24T20:00+00:00",
        "open": 2339.62,
        "high": 2362.0,
        "low": 2334.31,
        "close": 2358.82,
        "quote_volume": 47589064.905895,
        "trades": 150648
      },
      {
        "open_time_utc": "2026-10-25T00:00+00:00",
        "open": 2358.82,
        "high": 2371.52,
        "low": 2355.57,
        "close": 2362.8,
        "quote_volume": 35984584.800739,
        "trades": 143445
      },
      {
        "open_time_utc": "2026-10-25T04:00+00:00",
        "open": 2362.81,
        "high": 2369.51,
        "low": 2336.85,
        "close": 2347.99,
        "quote_volume": 39286911.347657,
        "trades": 155509
      },
      {
        "open_time_utc": "2026-10-25T08:00+00:00",
        "open": 2348.0,
        "high": 2348.54,
        "low": 2318.0,
        "close": 2339.85,
        "quote_volume": 47160673.323676,
        "trades": 250131
      },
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
        "price_usd": 2325.28,
        "pct_24h": -1.345,
        "volume_24h": 486055722.232808,
        "last_updated": null,
        "fetched_at_utc": "2026-10-29T12:05:34+00:00",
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
        "price_usd": 2321.13,
        "pct_24h": -1.33791,
        "volume_24h": 10711819127.0,
        "last_updated": "2026-10-29T12:04:51.000Z",
        "fetched_at_utc": "2026-10-29T12:05:34+00:00",
        "price_diff_pct": 0.17847313011766713,
        "pct_24h_diff": 0.007090000000000041,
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
        "fetched_at_utc": "2026-10-29T12:05:34+00:00",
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
