---
created: 2026-10-28 20:05:54 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: 9d5b1c6caa1c
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-10-28 20:05:54 CST
- Run ID：`20261028_120502_ad16a8d9`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：9d5b1c6caa1c
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-10-28T12:05:05.720000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-2.55139973611358; ETH 7d=-4.035603462355041.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- PEPEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- TRXUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XAUTUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/search?query=XAUT: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=near&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ENAUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethena&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `ZEC` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 1,262.22 - 1,284.74 | 1,160.33 | 1,499.77 | 1,612.92 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 2 | `BNB` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 746.05 - 750.29 | 721.46 | 801.58 | 833.64 或跌破 4h 关键支撑 | 2.00-3.20 | 只观察 |
| 3 | `PEPE` | `WATCH_ONLY` | 趋势中，等回调入场 | 4.82125e-06 - 4.9498214e-06 | 4.14685e-06 | 6.3629071e-06 | 7.1015929e-06 或跌破 4h 关键支撑 | 2.00-3.00 | 只等回调 |
| 4 | `TRX` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 0.33229 - 0.33250 | 0.32249 | 0.35221 | 0.36630 或跌破 4h 关键支撑 | 2.00-3.42 | 只观察 |
| 5 | `SOL` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 102.92 - 103.06 | 97.6726 | 113.62 | 118.94 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `ZEC` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 0.21% | 0.24 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `BNB` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.30% | 0.11 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `PEPE` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.20% | 0.01 pts | EXTERNAL_IDENTITY_AMBIGUOUS, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `TRX` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.15% | 0.07 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `SOL` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.26% | 0.14 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. ZEC `ZECUSDT`

![ZECUSDT evidence chart](charts/9d5b1c6caa1c_ZECUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +4.10%，7d +0.35%，4h RSI 76.35，24h 成交额 $155.7M。
- 交易失效条件：跌破 1160.33 或 4h 收盘重新失守关键支撑。
- 主要风险：4h RSI 偏热；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/ZEC_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=ZEC)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=ZEC)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | ZECUSDT | 1,302.06 | +4.10% | $155.7M | 0.00% | 0.00 pts | 2026-10-28T12:05:22+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_OK | CONFIRMED | no | zcash | 1,299.31 | +4.33% | $804.9M | 0.21% | 0.24 pts | 2026-10-28T12:04:53.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-28T12:05:22+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1,302.06 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +4.10% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +0.35% | 判断短线趋势是否延续 |
| 4h EMA20 | 1,259.70 | 判断短期趋势支撑 |
| 4h EMA50 | 1,233.01 | 判断中期趋势支撑 |
| 1d EMA20 | 1,238.18 | 判断日线趋势 |
| 1d EMA50 | 1,198.89 | 判断日线趋势 |
| 4h RSI14 | 76.35 | 判断是否过热/过弱 |
| 4h ATR14 | 35.7736 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 1,178.00 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1,330.95 | TP/压力参考 |
| 支撑位 | 1,259.70 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `1,259.70`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `1,262.22 - 1,284.74`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1,160.33`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1,499.77`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1,612.92`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-26T20:00+00:00 | 1,228.49 | 1,238.89 | 1,210.49 | 1,233.26 | $23.5M | 60302 |
| 2026-10-27T00:00+00:00 | 1,233.34 | 1,242.59 | 1,217.00 | 1,222.25 | $13.8M | 65884 |
| 2026-10-27T04:00+00:00 | 1,222.35 | 1,241.99 | 1,212.49 | 1,236.89 | $13.9M | 45597 |
| 2026-10-27T08:00+00:00 | 1,236.89 | 1,264.97 | 1,234.34 | 1,249.48 | $28.6M | 70328 |
| 2026-10-27T12:00+00:00 | 1,249.47 | 1,298.90 | 1,245.75 | 1,293.51 | $36.2M | 96127 |
| 2026-10-27T16:00+00:00 | 1,293.50 | 1,318.31 | 1,286.00 | 1,299.07 | $43.8M | 261223 |
| 2026-10-27T20:00+00:00 | 1,299.07 | 1,326.68 | 1,291.16 | 1,309.60 | $18.4M | 63488 |
| 2026-10-28T00:00+00:00 | 1,309.50 | 1,327.45 | 1,291.77 | 1,322.67 | $22.5M | 72233 |
| 2026-10-28T04:00+00:00 | 1,322.63 | 1,330.95 | 1,302.32 | 1,311.32 | $18.7M | 70497 |
| 2026-10-28T08:00+00:00 | 1,311.18 | 1,327.04 | 1,298.11 | 1,302.06 | $15.8M | 46521 |

### 2. BNB `BNBUSDT`

![BNBUSDT evidence chart](charts/9d5b1c6caa1c_BNBUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +2.61%，7d +1.94%，4h RSI 72.59，24h 成交额 $96.2M。
- 交易失效条件：跌破 721.46325 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | BNBUSDT | 760.86 | +2.61% | $96.2M | 0.00% | 0.00 pts | 2026-10-28T12:05:22+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | binancecoin | 758.61 | +2.72% | $991.8M | 0.30% | 0.11 pts | 2026-10-28T12:04:53.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-28T12:05:22+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 760.86 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +2.61% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +1.94% | 判断短线趋势是否延续 |
| 4h EMA20 | 744.56 | 判断短期趋势支撑 |
| 4h EMA50 | 740.72 | 判断中期趋势支撑 |
| 1d EMA20 | 741.79 | 判断日线趋势 |
| 1d EMA50 | 734.84 | 判断日线趋势 |
| 4h RSI14 | 72.59 | 判断是否过热/过弱 |
| 4h ATR14 | 8.1864 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 732.45 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 762.20 | TP/压力参考 |
| 支撑位 | 744.56 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `744.56`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `746.05 - 750.29`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `721.46`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `801.58`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `833.64`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-26T20:00+00:00 | 743.05 | 743.56 | 739.49 | 742.88 | $8.3M | 36948 |
| 2026-10-27T00:00+00:00 | 742.87 | 746.50 | 737.60 | 739.21 | $12.1M | 105734 |
| 2026-10-27T04:00+00:00 | 739.21 | 739.38 | 734.78 | 736.42 | $14.7M | 101110 |
| 2026-10-27T08:00+00:00 | 736.43 | 741.49 | 734.09 | 740.36 | $9.0M | 65461 |
| 2026-10-27T12:00+00:00 | 740.36 | 754.29 | 739.40 | 750.10 | $24.4M | 132365 |
| 2026-10-27T16:00+00:00 | 750.10 | 752.90 | 747.94 | 749.11 | $12.4M | 85755 |
| 2026-10-27T20:00+00:00 | 749.10 | 750.03 | 743.41 | 744.94 | $8.8M | 58467 |
| 2026-10-28T00:00+00:00 | 744.94 | 748.86 | 742.00 | 747.27 | $11.7M | 94168 |
| 2026-10-28T04:00+00:00 | 747.27 | 747.79 | 744.30 | 745.94 | $10.1M | 57370 |
| 2026-10-28T08:00+00:00 | 745.95 | 762.20 | 745.95 | 760.86 | $28.4M | 152722 |

### 3. PEPE `PEPEUSDT`

![PEPEUSDT evidence chart](charts/9d5b1c6caa1c_PEPEUSDT.svg)

- 入选原因：趋势中，等回调入场；24h +16.86%，7d +8.71%，4h RSI 81.82，24h 成交额 $80.1M。
- 交易失效条件：跌破 4.14685e-06 或 4h 收盘重新失守关键支撑。
- 主要风险：距离支撑偏远，不能追市价；4h RSI 偏热；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/PEPE_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=PEPE)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=PEPE)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | PEPEUSDT | 4.99e-06 | +16.86% | $80.1M | 0.00% | 0.00 pts | 2026-10-28T12:05:22+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | pepe | 4.98e-06 | +16.87% | $624.8M | 0.20% | 0.01 pts | 2026-10-28T12:04:53.000Z | EXTERNAL_IDENTITY_AMBIGUOUS | [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-28T12:05:22+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 4.99e-06 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +16.86% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +8.71% | 判断短线趋势是否延续 |
| 4h EMA20 | 4.5463883e-06 | 判断短期趋势支撑 |
| 4h EMA50 | 4.4439521e-06 | 判断中期趋势支撑 |
| 1d EMA20 | 4.3022253e-06 | 判断日线趋势 |
| 1d EMA50 | 4.08734e-06 | 判断日线趋势 |
| 4h RSI14 | 81.82 | 判断是否过热/过弱 |
| 4h ATR14 | 1.6071429e-07 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 4.21e-06 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 5.11e-06 | TP/压力参考 |
| 支撑位 | 4.5463883e-06 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `4.5463883e-06`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `4.82125e-06 - 4.9498214e-06`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `4.14685e-06`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `6.3629071e-06`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `7.1015929e-06`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-26T20:00+00:00 | 4.32e-06 | 4.33e-06 | 4.25e-06 | 4.32e-06 | $2.2M | 9419 |
| 2026-10-27T00:00+00:00 | 4.32e-06 | 4.36e-06 | 4.28e-06 | 4.32e-06 | $2.2M | 11525 |
| 2026-10-27T04:00+00:00 | 4.31e-06 | 4.36e-06 | 4.28e-06 | 4.3e-06 | $2.8M | 9090 |
| 2026-10-27T08:00+00:00 | 4.3e-06 | 4.32e-06 | 4.26e-06 | 4.28e-06 | $2.6M | 8912 |
| 2026-10-27T12:00+00:00 | 4.28e-06 | 4.43e-06 | 4.26e-06 | 4.4e-06 | $7.8M | 21231 |
| 2026-10-27T16:00+00:00 | 4.41e-06 | 4.59e-06 | 4.38e-06 | 4.53e-06 | $8.0M | 24948 |
| 2026-10-27T20:00+00:00 | 4.52e-06 | 4.62e-06 | 4.47e-06 | 4.6e-06 | $5.4M | 15426 |
| 2026-10-28T00:00+00:00 | 4.6e-06 | 5.02e-06 | 4.56e-06 | 4.93e-06 | $27.1M | 71293 |
| 2026-10-28T04:00+00:00 | 4.92e-06 | 4.93e-06 | 4.71e-06 | 4.86e-06 | $12.0M | 36175 |
| 2026-10-28T08:00+00:00 | 4.86e-06 | 5.05e-06 | 4.85e-06 | 4.99e-06 | $19.2M | 41770 |

### 4. TRX `TRXUSDT`

![TRXUSDT evidence chart](charts/9d5b1c6caa1c_TRXUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +1.10%，7d +0.06%，4h RSI 61.73，24h 成交额 $30.9M。
- 交易失效条件：跌破 0.322489 或 4h 收盘重新失守关键支撑。
- 主要风险：BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/TRX_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ATRXUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=TRX)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=TRX)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | TRXUSDT | 0.33210 | +1.10% | $30.9M | 0.00% | 0.00 pts | 2026-10-28T12:05:22+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | tron | 0.33161 | +1.17% | $391.5M | 0.15% | 0.07 pts | 2026-10-28T12:04:53.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-28T12:05:22+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.33210 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +1.10% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +0.06% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.33029 | 判断短期趋势支撑 |
| 4h EMA50 | 0.33047 | 判断中期趋势支撑 |
| 1d EMA20 | 0.33163 | 判断日线趋势 |
| 1d EMA50 | 0.33324 | 判断日线趋势 |
| 4h RSI14 | 61.73 | 判断是否过热/过弱 |
| 4h ATR14 | 0.0012428571 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.32740 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 0.33260 | TP/压力参考 |
| 支撑位 | 0.33163 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.33163`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.33229 - 0.33250`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.32249`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `0.35221`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `0.36630`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-26T20:00+00:00 | 0.33030 | 0.33050 | 0.32940 | 0.32950 | $2.5M | 7824 |
| 2026-10-27T00:00+00:00 | 0.32940 | 0.33000 | 0.32910 | 0.32910 | $2.9M | 6381 |
| 2026-10-27T04:00+00:00 | 0.32910 | 0.32930 | 0.32810 | 0.32810 | $4.0M | 10608 |
| 2026-10-27T08:00+00:00 | 0.32810 | 0.32840 | 0.32740 | 0.32830 | $4.4M | 13449 |
| 2026-10-27T12:00+00:00 | 0.32830 | 0.32870 | 0.32780 | 0.32830 | $5.6M | 11117 |
| 2026-10-27T16:00+00:00 | 0.32830 | 0.33020 | 0.32760 | 0.33020 | $5.3M | 8260 |
| 2026-10-27T20:00+00:00 | 0.33020 | 0.33190 | 0.33010 | 0.33150 | $7.9M | 26175 |
| 2026-10-28T00:00+00:00 | 0.33160 | 0.33230 | 0.33100 | 0.33130 | $3.4M | 8621 |
| 2026-10-28T04:00+00:00 | 0.33130 | 0.33160 | 0.33090 | 0.33140 | $2.8M | 6700 |
| 2026-10-28T08:00+00:00 | 0.33150 | 0.33260 | 0.33120 | 0.33210 | $6.1M | 12583 |

### 5. SOL `SOLUSDT`

![SOLUSDT evidence chart](charts/9d5b1c6caa1c_SOLUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +2.49%，7d -3.99%，4h RSI 67.89，24h 成交额 $136.0M。
- 交易失效条件：跌破 97.6726 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | SOLUSDT | 102.75 | +2.49% | $136.0M | 0.00% | 0.00 pts | 2026-10-28T12:05:22+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | solana | 102.48 | +2.63% | $2.05B | 0.26% | 0.14 pts | 2026-10-28T12:04:53.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-28T12:05:22+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 102.75 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +2.49% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -3.99% | 判断短线趋势是否延续 |
| 4h EMA20 | 101.61 | 判断短期趋势支撑 |
| 4h EMA50 | 102.71 | 判断中期趋势支撑 |
| 1d EMA20 | 105.62 | 判断日线趋势 |
| 1d EMA50 | 105.81 | 判断日线趋势 |
| 4h RSI14 | 67.89 | 判断是否过热/过弱 |
| 4h ATR14 | 1.3286 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 99.1600 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 105.28 | TP/压力参考 |
| 支撑位 | 102.71 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `102.71`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `102.92 - 103.06`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `97.6726`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `113.62`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `118.94`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-26T20:00+00:00 | 100.49 | 101.00 | 99.9300 | 100.95 | $20.4M | 63044 |
| 2026-10-27T00:00+00:00 | 100.94 | 101.15 | 99.9900 | 100.17 | $20.3M | 66767 |
| 2026-10-27T04:00+00:00 | 100.18 | 100.42 | 99.4600 | 100.08 | $23.0M | 63808 |
| 2026-10-27T08:00+00:00 | 100.08 | 100.61 | 99.1600 | 100.13 | $24.4M | 84931 |
| 2026-10-27T12:00+00:00 | 100.12 | 101.30 | 99.8800 | 100.96 | $29.0M | 117129 |
| 2026-10-27T16:00+00:00 | 100.96 | 101.38 | 100.60 | 101.16 | $18.8M | 50871 |
| 2026-10-27T20:00+00:00 | 101.15 | 101.88 | 100.91 | 101.35 | $17.6M | 51120 |
| 2026-10-28T00:00+00:00 | 101.34 | 102.44 | 101.04 | 102.03 | $20.5M | 55771 |
| 2026-10-28T04:00+00:00 | 102.03 | 102.34 | 101.73 | 102.33 | $16.1M | 40549 |
| 2026-10-28T08:00+00:00 | 102.34 | 103.69 | 102.25 | 102.75 | $33.9M | 71045 |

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
    "price": 1302.06,
    "score": 50.19506856850667,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 1262.2160139635432,
    "entry_high": 1284.738120722099,
    "stop_loss": 1160.33,
    "take_profit_1": 1499.7712020284634,
    "take_profit_2": 1612.9182693712846,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 4.097,
    "pct_3d": 7.327969929770184,
    "pct_7d": 0.3522185142081913,
    "quote_volume_24h": 155747533.10394,
    "trades_24h": 610594,
    "high_low_range_24h": 6.839253461770012,
    "rsi_1h": 46.55236675363406,
    "rsi_4h": 76.35063923383584,
    "ema20_4h": 1259.696620722099,
    "ema50_4h": 1233.0100368453768,
    "ema20_1d": 1238.1836912482522,
    "ema50_1d": 1198.8897520004273,
    "atr_4h": 35.77357142857146,
    "macd_hist_4h": 8.80196992901109,
    "volume_ratio_24h": 0.8294272326742544,
    "support_level": 1259.696620722099,
    "recent_low_4h_18": 1178.0,
    "recent_high_4h_36": 1330.95,
    "distance_to_support_pct": 3.362982688134619,
    "binance_trade_url": "https://www.binance.com/en/trade/ZEC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ZEC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ZEC",
    "invalidation": "跌破 1160.33 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      }
    ],
    "risks": [
      "4h RSI 偏热",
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
        "price_usd": 1302.06,
        "pct_24h": 4.097,
        "volume_24h": 155747533.10394,
        "last_updated": null,
        "fetched_at_utc": "2026-10-28T12:05:22+00:00",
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
              "row_index": 34,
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
              "row_index": 35,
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
        "price_usd": 1299.31,
        "pct_24h": 4.3331,
        "volume_24h": 804921632.0,
        "last_updated": "2026-10-28T12:04:53.000Z",
        "fetched_at_utc": "2026-10-28T12:05:22+00:00",
        "price_diff_pct": 0.21120378477182314,
        "pct_24h_diff": 0.23609999999999953,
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
        "fetched_at_utc": "2026-10-28T12:05:22+00:00",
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
          "row_index": 34,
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
          "row_index": 35,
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
    "symbol": "BNBUSDT",
    "base_asset": "BNB",
    "price": 760.86,
    "score": 48.96586136225337,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 746.04775714046,
    "entry_high": 750.2891398607386,
    "stop_loss": 721.46325,
    "take_profit_1": 801.5788455017979,
    "take_profit_2": 833.6419993218699,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.2006334204687694,
    "pct_24h": 2.609,
    "pct_3d": 2.903744978969147,
    "pct_7d": 1.9413963583745364,
    "quote_volume_24h": 96224759.26213,
    "trades_24h": 584344,
    "high_low_range_24h": 3.083581282120651,
    "rsi_1h": 77.22734254992335,
    "rsi_4h": 72.58873815275984,
    "ema20_4h": 744.5586398607386,
    "ema50_4h": 740.7200228373375,
    "ema20_1d": 741.7947398170348,
    "ema50_1d": 734.8381769090213,
    "atr_4h": 8.186428571428548,
    "macd_hist_4h": 1.2918522494925435,
    "volume_ratio_24h": 1.1864513941813617,
    "support_level": 744.5586398607386,
    "recent_low_4h_18": 732.45,
    "recent_high_4h_36": 762.2,
    "distance_to_support_pct": 2.1893990972034594,
    "binance_trade_url": "https://www.binance.com/en/trade/BNB_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABNBUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BNB",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BNB",
    "invalidation": "跌破 721.46325 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
        "price_usd": 760.86,
        "pct_24h": 2.609,
        "volume_24h": 96224759.26213,
        "last_updated": null,
        "fetched_at_utc": "2026-10-28T12:05:22+00:00",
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
        "price_usd": 758.61,
        "pct_24h": 2.71609,
        "volume_24h": 991840306.0,
        "last_updated": "2026-10-28T12:04:53.000Z",
        "fetched_at_utc": "2026-10-28T12:05:22+00:00",
        "price_diff_pct": 0.2957180033120416,
        "pct_24h_diff": 0.10708999999999991,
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
        "fetched_at_utc": "2026-10-28T12:05:22+00:00",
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
    "symbol": "PEPEUSDT",
    "base_asset": "PEPE",
    "price": 4.99e-06,
    "score": 48.52456669219791,
    "setup": "趋势中，等回调入场",
    "verdict": "只等回调",
    "entry_low": 4.82125e-06,
    "entry_high": 4.949821428571429e-06,
    "stop_loss": 4.14685e-06,
    "take_profit_1": 6.362907142857143e-06,
    "take_profit_2": 7.101592857142857e-06,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 16.862,
    "pct_3d": 12.134831460674157,
    "pct_7d": 8.714596949891051,
    "quote_volume_24h": 80061959.24900556,
    "trades_24h": 211360,
    "high_low_range_24h": 18.54460093896715,
    "rsi_1h": 71.84466019417476,
    "rsi_4h": 81.81818181818178,
    "ema20_4h": 4.546388348384867e-06,
    "ema50_4h": 4.443952125879988e-06,
    "ema20_1d": 4.302225266279943e-06,
    "ema50_1d": 4.087339969429766e-06,
    "atr_4h": 1.6071428571428575e-07,
    "macd_hist_4h": 7.345773618666027e-08,
    "volume_ratio_24h": 1.6861116985205264,
    "support_level": 4.546388348384867e-06,
    "recent_low_4h_18": 4.21e-06,
    "recent_high_4h_36": 5.11e-06,
    "distance_to_support_pct": 9.757451797375127,
    "binance_trade_url": "https://www.binance.com/en/trade/PEPE_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=PEPE",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=PEPE",
    "invalidation": "跌破 4.14685e-06 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      }
    ],
    "risks": [
      "距离支撑偏远，不能追市价",
      "4h RSI 偏热",
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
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
        "price_usd": 4.99e-06,
        "pct_24h": 16.862,
        "volume_24h": 80061959.24900556,
        "last_updated": null,
        "fetched_at_utc": "2026-10-28T12:05:22+00:00",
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
        "price_usd": 4.98e-06,
        "pct_24h": 16.87076,
        "volume_24h": 624790838.0,
        "last_updated": "2026-10-28T12:04:53.000Z",
        "fetched_at_utc": "2026-10-28T12:05:22+00:00",
        "price_diff_pct": 0.20040080160320448,
        "pct_24h_diff": 0.008760000000002321,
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
        "fetched_at_utc": "2026-10-28T12:05:22+00:00",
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
    "rank": 4,
    "symbol": "TRXUSDT",
    "base_asset": "TRX",
    "price": 0.3321,
    "score": 38.57113366101913,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 0.33229249976900754,
    "entry_high": 0.33249924128643465,
    "stop_loss": 0.322489,
    "take_profit_1": 0.35220961158316333,
    "take_profit_2": 0.3662979960464899,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.4220822230294488,
    "pct_24h": 1.096,
    "pct_3d": 0.9422492401215843,
    "pct_7d": 0.06025911419103025,
    "quote_volume_24h": 30919824.56452,
    "trades_24h": 73392,
    "high_low_range_24h": 1.5262515262515208,
    "rsi_1h": 61.53846153846088,
    "rsi_4h": 61.72839506172832,
    "ema20_4h": 0.33028644666912865,
    "ema50_4h": 0.33046560965315985,
    "ema20_1d": 0.3316292412864347,
    "ema50_1d": 0.33323827785711485,
    "atr_4h": 0.0012428571428571328,
    "macd_hist_4h": 0.00031016707404553205,
    "volume_ratio_24h": 1.408661911692525,
    "support_level": 0.3316292412864347,
    "recent_low_4h_18": 0.3274,
    "recent_high_4h_36": 0.3326,
    "distance_to_support_pct": 0.14195331863353644,
    "binance_trade_url": "https://www.binance.com/en/trade/TRX_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ATRXUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=TRX",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=TRX",
    "invalidation": "跌破 0.322489 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-22T12:00+00:00",
        "open": 0.3306,
        "high": 0.3311,
        "low": 0.33,
        "close": 0.3306,
        "quote_volume": 3693733.93225,
        "trades": 11621
      },
      {
        "open_time_utc": "2026-10-22T16:00+00:00",
        "open": 0.3306,
        "high": 0.3308,
        "low": 0.3277,
        "close": 0.3283,
        "quote_volume": 10770705.30738,
        "trades": 13116
      },
      {
        "open_time_utc": "2026-10-22T20:00+00:00",
        "open": 0.3284,
        "high": 0.3286,
        "low": 0.3278,
        "close": 0.3286,
        "quote_volume": 2767237.42716,
        "trades": 7108
      },
      {
        "open_time_utc": "2026-10-23T00:00+00:00",
        "open": 0.3286,
        "high": 0.3295,
        "low": 0.3284,
        "close": 0.3294,
        "quote_volume": 3254790.38364,
        "trades": 7067
      },
      {
        "open_time_utc": "2026-10-23T04:00+00:00",
        "open": 0.3295,
        "high": 0.33,
        "low": 0.3293,
        "close": 0.3299,
        "quote_volume": 2298824.31278,
        "trades": 7230
      },
      {
        "open_time_utc": "2026-10-23T08:00+00:00",
        "open": 0.3299,
        "high": 0.3312,
        "low": 0.3294,
        "close": 0.3304,
        "quote_volume": 6089525.72317,
        "trades": 10439
      },
      {
        "open_time_utc": "2026-10-23T12:00+00:00",
        "open": 0.3304,
        "high": 0.3308,
        "low": 0.3296,
        "close": 0.3296,
        "quote_volume": 5237959.0678,
        "trades": 10632
      },
      {
        "open_time_utc": "2026-10-23T16:00+00:00",
        "open": 0.3296,
        "high": 0.3303,
        "low": 0.3295,
        "close": 0.3301,
        "quote_volume": 2891917.08126,
        "trades": 7385
      },
      {
        "open_time_utc": "2026-10-23T20:00+00:00",
        "open": 0.3301,
        "high": 0.3305,
        "low": 0.3293,
        "close": 0.3301,
        "quote_volume": 4008247.79606,
        "trades": 7580
      },
      {
        "open_time_utc": "2026-10-24T00:00+00:00",
        "open": 0.33,
        "high": 0.3303,
        "low": 0.3298,
        "close": 0.3299,
        "quote_volume": 2205876.39193,
        "trades": 5363
      },
      {
        "open_time_utc": "2026-10-24T04:00+00:00",
        "open": 0.3299,
        "high": 0.3302,
        "low": 0.3298,
        "close": 0.3298,
        "quote_volume": 1342797.71162,
        "trades": 5518
      },
      {
        "open_time_utc": "2026-10-24T08:00+00:00",
        "open": 0.3298,
        "high": 0.3306,
        "low": 0.3298,
        "close": 0.3305,
        "quote_volume": 2284448.44933,
        "trades": 7943
      },
      {
        "open_time_utc": "2026-10-24T12:00+00:00",
        "open": 0.3306,
        "high": 0.3306,
        "low": 0.3287,
        "close": 0.3291,
        "quote_volume": 4659729.50286,
        "trades": 9288
      },
      {
        "open_time_utc": "2026-10-24T16:00+00:00",
        "open": 0.3292,
        "high": 0.3297,
        "low": 0.329,
        "close": 0.3293,
        "quote_volume": 2783579.37775,
        "trades": 8096
      },
      {
        "open_time_utc": "2026-10-24T20:00+00:00",
        "open": 0.3292,
        "high": 0.3296,
        "low": 0.3291,
        "close": 0.3293,
        "quote_volume": 1275952.85587,
        "trades": 3618
      },
      {
        "open_time_utc": "2026-10-25T00:00+00:00",
        "open": 0.3293,
        "high": 0.3295,
        "low": 0.3288,
        "close": 0.3292,
        "quote_volume": 1544791.87055,
        "trades": 3658
      },
      {
        "open_time_utc": "2026-10-25T04:00+00:00",
        "open": 0.3292,
        "high": 0.3294,
        "low": 0.3287,
        "close": 0.3293,
        "quote_volume": 1677507.30559,
        "trades": 5069
      },
      {
        "open_time_utc": "2026-10-25T08:00+00:00",
        "open": 0.3293,
        "high": 0.3295,
        "low": 0.329,
        "close": 0.3293,
        "quote_volume": 1773697.56721,
        "trades": 7042
      },
      {
        "open_time_utc": "2026-10-25T12:00+00:00",
        "open": 0.3292,
        "high": 0.3295,
        "low": 0.3288,
        "close": 0.3294,
        "quote_volume": 2452254.28565,
        "trades": 7075
      },
      {
        "open_time_utc": "2026-10-25T16:00+00:00",
        "open": 0.3294,
        "high": 0.3311,
        "low": 0.3293,
        "close": 0.3311,
        "quote_volume": 3353745.94604,
        "trades": 8114
      },
      {
        "open_time_utc": "2026-10-25T20:00+00:00",
        "open": 0.3311,
        "high": 0.3317,
        "low": 0.3301,
        "close": 0.3304,
        "quote_volume": 4048607.03897,
        "trades": 8432
      },
      {
        "open_time_utc": "2026-10-26T00:00+00:00",
        "open": 0.3305,
        "high": 0.331,
        "low": 0.3299,
        "close": 0.3302,
        "quote_volume": 3720353.65686,
        "trades": 8270
      },
      {
        "open_time_utc": "2026-10-26T04:00+00:00",
        "open": 0.3303,
        "high": 0.3308,
        "low": 0.33,
        "close": 0.3304,
        "quote_volume": 2965224.34707,
        "trades": 6948
      },
      {
        "open_time_utc": "2026-10-26T08:00+00:00",
        "open": 0.3303,
        "high": 0.3316,
        "low": 0.3299,
        "close": 0.3309,
        "quote_volume": 5448303.73605,
        "trades": 10911
      },
      {
        "open_time_utc": "2026-10-26T12:00+00:00",
        "open": 0.3309,
        "high": 0.3317,
        "low": 0.3305,
        "close": 0.331,
        "quote_volume": 4364013.7413,
        "trades": 10197
      },
      {
        "open_time_utc": "2026-10-26T16:00+00:00",
        "open": 0.3309,
        "high": 0.3311,
        "low": 0.3303,
        "close": 0.3303,
        "quote_volume": 2698699.81934,
        "trades": 8421
      },
      {
        "open_time_utc": "2026-10-26T20:00+00:00",
        "open": 0.3303,
        "high": 0.3305,
        "low": 0.3294,
        "close": 0.3295,
        "quote_volume": 2532633.6713,
        "trades": 7824
      },
      {
        "open_time_utc": "2026-10-27T00:00+00:00",
        "open": 0.3294,
        "high": 0.33,
        "low": 0.3291,
        "close": 0.3291,
        "quote_volume": 2895683.44898,
        "trades": 6381
      },
      {
        "open_time_utc": "2026-10-27T04:00+00:00",
        "open": 0.3291,
        "high": 0.3293,
        "low": 0.3281,
        "close": 0.3281,
        "quote_volume": 4037833.36859,
        "trades": 10608
      },
      {
        "open_time_utc": "2026-10-27T08:00+00:00",
        "open": 0.3281,
        "high": 0.3284,
        "low": 0.3274,
        "close": 0.3283,
        "quote_volume": 4365360.84224,
        "trades": 13449
      },
      {
        "open_time_utc": "2026-10-27T12:00+00:00",
        "open": 0.3283,
        "high": 0.3287,
        "low": 0.3278,
        "close": 0.3283,
        "quote_volume": 5594108.47281,
        "trades": 11117
      },
      {
        "open_time_utc": "2026-10-27T16:00+00:00",
        "open": 0.3283,
        "high": 0.3302,
        "low": 0.3276,
        "close": 0.3302,
        "quote_volume": 5261852.11322,
        "trades": 8260
      },
      {
        "open_time_utc": "2026-10-27T20:00+00:00",
        "open": 0.3302,
        "high": 0.3319,
        "low": 0.3301,
        "close": 0.3315,
        "quote_volume": 7896342.2186,
        "trades": 26175
      },
      {
        "open_time_utc": "2026-10-28T00:00+00:00",
        "open": 0.3316,
        "high": 0.3323,
        "low": 0.331,
        "close": 0.3313,
        "quote_volume": 3393944.2833,
        "trades": 8621
      },
      {
        "open_time_utc": "2026-10-28T04:00+00:00",
        "open": 0.3313,
        "high": 0.3316,
        "low": 0.3309,
        "close": 0.3314,
        "quote_volume": 2788656.67436,
        "trades": 6700
      },
      {
        "open_time_utc": "2026-10-28T08:00+00:00",
        "open": 0.3315,
        "high": 0.3326,
        "low": 0.3312,
        "close": 0.3321,
        "quote_volume": 6067378.72723,
        "trades": 12583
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
        "provider_asset_id": "TRXUSDT",
        "provider_symbol": "TRXUSDT",
        "price_usd": 0.3321,
        "pct_24h": 1.096,
        "volume_24h": 30919824.56452,
        "last_updated": null,
        "fetched_at_utc": "2026-10-28T12:05:22+00:00",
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
        "provider_asset_id": "tron",
        "provider_symbol": "TRX",
        "price_usd": 0.331612,
        "pct_24h": 1.16762,
        "volume_24h": 391504023.0,
        "last_updated": "2026-10-28T12:04:53.000Z",
        "fetched_at_utc": "2026-10-28T12:05:22+00:00",
        "price_diff_pct": 0.14694369165913534,
        "pct_24h_diff": 0.07162000000000002,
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
        "provider_symbol": "TRX",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-10-28T12:05:22+00:00",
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
    "symbol": "SOLUSDT",
    "base_asset": "SOL",
    "price": 102.75,
    "score": 23.924934407479775,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 102.91995303850749,
    "entry_high": 103.05824999999999,
    "stop_loss": 97.67259999999999,
    "take_profit_1": 113.62210455776123,
    "take_profit_2": 118.93860607701498,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 2.489,
    "pct_3d": 1.7024646144709443,
    "pct_7d": -3.989908428331146,
    "quote_volume_24h": 136011638.35967,
    "trades_24h": 386117,
    "high_low_range_24h": 3.8145774929915888,
    "rsi_1h": 77.73279352226731,
    "rsi_4h": 67.88732394366193,
    "ema20_4h": 101.61491959384202,
    "ema50_4h": 102.71452399052643,
    "ema20_1d": 105.61987102262735,
    "ema50_1d": 105.8090083321259,
    "atr_4h": 1.3285714285714292,
    "macd_hist_4h": 0.34048149895694124,
    "volume_ratio_24h": 0.8284272393100042,
    "support_level": 102.71452399052643,
    "recent_low_4h_18": 99.16,
    "recent_high_4h_36": 105.28,
    "distance_to_support_pct": 0.034538454831212206,
    "binance_trade_url": "https://www.binance.com/en/trade/SOL_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ASOLUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=SOL",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=SOL",
    "invalidation": "跌破 97.6726 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-10-23T12:00+00:00",
        "open": 104.54,
        "high": 105.24,
        "low": 103.5,
        "close": 104.77,
        "quote_volume": 45832269.33595,
        "trades": 153718
      },
      {
        "open_time_utc": "2026-10-23T16:00+00:00",
        "open": 104.78,
        "high": 105.01,
        "low": 103.52,
        "close": 103.56,
        "quote_volume": 22065776.50189,
        "trades": 63931
      },
      {
        "open_time_utc": "2026-10-23T20:00+00:00",
        "open": 103.57,
        "high": 104.12,
        "low": 101.73,
        "close": 102.85,
        "quote_volume": 32640364.15736,
        "trades": 96706
      },
      {
        "open_time_utc": "2026-10-24T00:00+00:00",
        "open": 102.85,
        "high": 103.13,
        "low": 101.99,
        "close": 102.66,
        "quote_volume": 22118932.86973,
        "trades": 57967
      },
      {
        "open_time_utc": "2026-10-24T04:00+00:00",
        "open": 102.67,
        "high": 102.88,
        "low": 101.81,
        "close": 101.91,
        "quote_volume": 27096525.94377,
        "trades": 47726
      },
      {
        "open_time_utc": "2026-10-24T08:00+00:00",
        "open": 101.9,
        "high": 102.19,
        "low": 101.14,
        "close": 101.52,
        "quote_volume": 22972434.02459,
        "trades": 56018
      },
      {
        "open_time_utc": "2026-10-24T12:00+00:00",
        "open": 101.52,
        "high": 101.8,
        "low": 98.62,
        "close": 99.78,
        "quote_volume": 67491556.00509,
        "trades": 214200
      },
      {
        "open_time_utc": "2026-10-24T16:00+00:00",
        "open": 99.77,
        "high": 101.46,
        "low": 99.49,
        "close": 101.17,
        "quote_volume": 22079774.63223,
        "trades": 79086
      },
      {
        "open_time_utc": "2026-10-24T20:00+00:00",
        "open": 101.17,
        "high": 102.6,
        "low": 101.12,
        "close": 102.38,
        "quote_volume": 13456044.95868,
        "trades": 40203
      },
      {
        "open_time_utc": "2026-10-25T00:00+00:00",
        "open": 102.37,
        "high": 102.73,
        "low": 102.18,
        "close": 102.43,
        "quote_volume": 12497338.2539,
        "trades": 32972
      },
      {
        "open_time_utc": "2026-10-25T04:00+00:00",
        "open": 102.43,
        "high": 102.77,
        "low": 101.22,
        "close": 101.64,
        "quote_volume": 11055039.11881,
        "trades": 36821
      },
      {
        "open_time_utc": "2026-10-25T08:00+00:00",
        "open": 101.64,
        "high": 101.66,
        "low": 100.37,
        "close": 101.33,
        "quote_volume": 15566174.20961,
        "trades": 53532
      },
      {
        "open_time_utc": "2026-10-25T12:00+00:00",
        "open": 101.33,
        "high": 101.88,
        "low": 100.62,
        "close": 101.63,
        "quote_volume": 21263177.61259,
        "trades": 55249
      },
      {
        "open_time_utc": "2026-10-25T16:00+00:00",
        "open": 101.63,
        "high": 102.27,
        "low": 101.29,
        "close": 101.79,
        "quote_volume": 13146600.04165,
        "trades": 39607
      },
      {
        "open_time_utc": "2026-10-25T20:00+00:00",
        "open": 101.79,
        "high": 102.08,
        "low": 100.67,
        "close": 101.4,
        "quote_volume": 19265373.21994,
        "trades": 71829
      },
      {
        "open_time_utc": "2026-10-26T00:00+00:00",
        "open": 101.39,
        "high": 101.67,
        "low": 99.88,
        "close": 100.21,
        "quote_volume": 31405483.98763,
        "trades": 117565
      },
      {
        "open_time_utc": "2026-10-26T04:00+00:00",
        "open": 100.22,
        "high": 101.59,
        "low": 100.19,
        "close": 100.72,
        "quote_volume": 16291468.97232,
        "trades": 66354
      },
      {
        "open_time_utc": "2026-10-26T08:00+00:00",
        "open": 100.73,
        "high": 102.02,
        "low": 100.0,
        "close": 101.71,
        "quote_volume": 24879914.1069,
        "trades": 93259
      },
      {
        "open_time_utc": "2026-10-26T12:00+00:00",
        "open": 101.71,
        "high": 102.73,
        "low": 100.54,
        "close": 101.9,
        "quote_volume": 37462691.86836,
        "trades": 153800
      },
      {
        "open_time_utc": "2026-10-26T16:00+00:00",
        "open": 101.91,
        "high": 101.98,
        "low": 100.25,
        "close": 100.49,
        "quote_volume": 36087997.9687,
        "trades": 113775
      },
      {
        "open_time_utc": "2026-10-26T20:00+00:00",
        "open": 100.49,
        "high": 101.0,
        "low": 99.93,
        "close": 100.95,
        "quote_volume": 20396619.33716,
        "trades": 63044
      },
      {
        "open_time_utc": "2026-10-27T00:00+00:00",
        "open": 100.94,
        "high": 101.15,
        "low": 99.99,
        "close": 100.17,
        "quote_volume": 20330118.55142,
        "trades": 66767
      },
      {
        "open_time_utc": "2026-10-27T04:00+00:00",
        "open": 100.18,
        "high": 100.42,
        "low": 99.46,
        "close": 100.08,
        "quote_volume": 22982849.72917,
        "trades": 63808
      },
      {
        "open_time_utc": "2026-10-27T08:00+00:00",
        "open": 100.08,
        "high": 100.61,
        "low": 99.16,
        "close": 100.13,
        "quote_volume": 24387132.20543,
        "trades": 84931
      },
      {
        "open_time_utc": "2026-10-27T12:00+00:00",
        "open": 100.12,
        "high": 101.3,
        "low": 99.88,
        "close": 100.96,
        "quote_volume": 29006788.01973,
        "trades": 117129
      },
      {
        "open_time_utc": "2026-10-27T16:00+00:00",
        "open": 100.96,
        "high": 101.38,
        "low": 100.6,
        "close": 101.16,
        "quote_volume": 18773065.36328,
        "trades": 50871
      },
      {
        "open_time_utc": "2026-10-27T20:00+00:00",
        "open": 101.15,
        "high": 101.88,
        "low": 100.91,
        "close": 101.35,
        "quote_volume": 17647661.66283,
        "trades": 51120
      },
      {
        "open_time_utc": "2026-10-28T00:00+00:00",
        "open": 101.34,
        "high": 102.44,
        "low": 101.04,
        "close": 102.03,
        "quote_volume": 20519296.76811,
        "trades": 55771
      },
      {
        "open_time_utc": "2026-10-28T04:00+00:00",
        "open": 102.03,
        "high": 102.34,
        "low": 101.73,
        "close": 102.33,
        "quote_volume": 16096488.45093,
        "trades": 40549
      },
      {
        "open_time_utc": "2026-10-28T08:00+00:00",
        "open": 102.34,
        "high": 103.69,
        "low": 102.25,
        "close": 102.75,
        "quote_volume": 33864848.55992,
        "trades": 71045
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
        "price_usd": 102.75,
        "pct_24h": 2.489,
        "volume_24h": 136011638.35967,
        "last_updated": null,
        "fetched_at_utc": "2026-10-28T12:05:22+00:00",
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
        "price_usd": 102.48,
        "pct_24h": 2.6326,
        "volume_24h": 2051253711.0,
        "last_updated": "2026-10-28T12:04:53.000Z",
        "fetched_at_utc": "2026-10-28T12:05:22+00:00",
        "price_diff_pct": 0.26277372262773335,
        "pct_24h_diff": 0.14360000000000017,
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
        "fetched_at_utc": "2026-10-28T12:05:22+00:00",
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
  }
]
```
