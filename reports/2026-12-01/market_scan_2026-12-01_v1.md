---
created: 2026-12-01 20:06:47 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: b7430dc2b3c9
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-12-01 20:06:47 CST
- Run ID：`20261201_120502_7fa8e717`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：b7430dc2b3c9
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-12-01T12:05:18.206000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-2.706291548047335; ETH 7d=-2.6399321895186123.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- PEPEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 4 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- DOGEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ripple&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- TRXUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=tron&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `NEAR` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 3.2090 - 3.2780 | 2.8112 | 4.1082 | 4.5405 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 2 | `PEPE` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 3.5468471e-06 - 3.6307676e-06 | 3.2111e-06 | 4.3442221e-06 | 4.7219295e-06 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 3 | `DOGE` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 0.05816 - 0.05899 | 0.05450 | 0.06672 | 0.07080 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 4 | `SOL` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 72.0336 - 72.9854 | 68.0832 | 81.3621 | 85.7884 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 5 | `ZEC` | `WATCH_ONLY` | 趋势中，等回调入场 | 806.30 - 833.75 | 679.76 | 1,100.55 | 1,240.82 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `NEAR` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.03% | 0.16 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `PEPE` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.00% | 0.19 pts | EXTERNAL_IDENTITY_AMBIGUOUS, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 4 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `DOGE` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.00% | 0.06 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `SOL` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.07% | 0.13 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `ZEC` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 0.04% | 0.26 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. NEAR `NEARUSDT`

![NEARUSDT evidence chart](charts/b7430dc2b3c9_NEARUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +10.69%，7d +12.52%，4h RSI 75.00，24h 成交额 $69.1M。
- 交易失效条件：跌破 2.81119 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/NEAR_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ANEARUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=NEAR)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=NEAR)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | NEARUSDT | 3.2710 | +10.69% | $69.1M | 0.00% | 0.00 pts | 2026-12-01T12:06:06+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | near | 3.2700 | +10.53% | $596.9M | 0.03% | 0.16 pts | 2026-12-01T12:05:52.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-12-01T12:06:06+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 3.2710 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +10.69% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +12.52% | 判断短线趋势是否延续 |
| 4h EMA20 | 3.0670 | 判断短期趋势支撑 |
| 4h EMA50 | 3.0373 | 判断中期趋势支撑 |
| 1d EMA20 | 3.2026 | 判断日线趋势 |
| 1d EMA50 | 3.5666 | 判断日线趋势 |
| 4h RSI14 | 75.00 | 判断是否过热/过弱 |
| 4h ATR14 | 0.10779 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 2.8540 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 3.3460 | TP/压力参考 |
| 支撑位 | 3.2026 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `3.2026`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `3.2090 - 3.2780`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `2.8112`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `4.1082`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `4.5405`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-29T20:00+00:00 | 2.9970 | 3.0060 | 2.8720 | 2.9620 | $8.1M | 45589 |
| 2026-11-30T00:00+00:00 | 2.9610 | 3.0110 | 2.9290 | 2.9940 | $8.3M | 40060 |
| 2026-11-30T04:00+00:00 | 2.9930 | 3.0180 | 2.9720 | 2.9940 | $5.4M | 24647 |
| 2026-11-30T08:00+00:00 | 2.9930 | 3.0300 | 2.9590 | 2.9650 | $4.3M | 26128 |
| 2026-11-30T12:00+00:00 | 2.9640 | 3.0100 | 2.9000 | 2.9430 | $12.0M | 55669 |
| 2026-11-30T16:00+00:00 | 2.9430 | 3.0120 | 2.9290 | 2.9310 | $6.6M | 38579 |
| 2026-11-30T20:00+00:00 | 2.9320 | 3.1420 | 2.9230 | 3.1410 | $15.2M | 66238 |
| 2026-12-01T00:00+00:00 | 3.1410 | 3.3240 | 3.0760 | 3.3220 | $19.1M | 87786 |
| 2026-12-01T04:00+00:00 | 3.3210 | 3.3460 | 3.2440 | 3.2770 | $8.1M | 39593 |
| 2026-12-01T08:00+00:00 | 3.2770 | 3.3210 | 3.2380 | 3.2710 | $8.2M | 35501 |

### 2. PEPE `PEPEUSDT`

![PEPEUSDT evidence chart](charts/b7430dc2b3c9_PEPEUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +4.30%，7d +5.81%，4h RSI 65.59，24h 成交额 $42.0M。
- 交易失效条件：跌破 3.2111e-06 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 4 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/PEPE_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=PEPE)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=PEPE)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | PEPEUSDT | 3.64e-06 | +4.30% | $42.0M | 0.00% | 0.00 pts | 2026-12-01T12:06:06+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | pepe | 3.64e-06 | +4.48% | $411.8M | 0.00% | 0.19 pts | 2026-12-01T12:05:52.000Z | EXTERNAL_IDENTITY_AMBIGUOUS | [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 4 exact matches; selected highest market-cap rank |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-12-01T12:06:06+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 3.64e-06 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +4.30% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +5.81% | 判断短线趋势是否延续 |
| 4h EMA20 | 3.5397676e-06 | 判断短期趋势支撑 |
| 4h EMA50 | 3.537713e-06 | 判断中期趋势支撑 |
| 1d EMA20 | 3.7566693e-06 | 判断日线趋势 |
| 1d EMA50 | 4.0211532e-06 | 判断日线趋势 |
| 4h RSI14 | 65.59 | 判断是否过热/过弱 |
| 4h ATR14 | 1.3e-07 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 3.26e-06 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 3.87e-06 | TP/压力参考 |
| 支撑位 | 3.5397676e-06 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `3.5397676e-06`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `3.5468471e-06 - 3.6307676e-06`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `3.2111e-06`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `4.3442221e-06`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `4.7219295e-06`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-29T20:00+00:00 | 3.52e-06 | 3.53e-06 | 3.38e-06 | 3.47e-06 | $5.6M | 15740 |
| 2026-11-30T00:00+00:00 | 3.48e-06 | 3.59e-06 | 3.47e-06 | 3.54e-06 | $6.4M | 17253 |
| 2026-11-30T04:00+00:00 | 3.55e-06 | 3.56e-06 | 3.51e-06 | 3.52e-06 | $3.1M | 8674 |
| 2026-11-30T08:00+00:00 | 3.52e-06 | 3.55e-06 | 3.48e-06 | 3.48e-06 | $2.8M | 9609 |
| 2026-11-30T12:00+00:00 | 3.49e-06 | 3.53e-06 | 3.42e-06 | 3.45e-06 | $6.7M | 17351 |
| 2026-11-30T16:00+00:00 | 3.45e-06 | 3.52e-06 | 3.44e-06 | 3.46e-06 | $2.7M | 8758 |
| 2026-11-30T20:00+00:00 | 3.46e-06 | 3.63e-06 | 3.45e-06 | 3.59e-06 | $5.7M | 15285 |
| 2026-12-01T00:00+00:00 | 3.6e-06 | 3.87e-06 | 3.55e-06 | 3.82e-06 | $13.7M | 38799 |
| 2026-12-01T04:00+00:00 | 3.82e-06 | 3.86e-06 | 3.66e-06 | 3.68e-06 | $7.6M | 27769 |
| 2026-12-01T08:00+00:00 | 3.68e-06 | 3.71e-06 | 3.62e-06 | 3.64e-06 | $5.9M | 13963 |

### 3. DOGE `DOGEUSDT`

![DOGEUSDT evidence chart](charts/b7430dc2b3c9_DOGEUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +2.70%，7d +6.73%，4h RSI 68.84，24h 成交额 $31.0M。
- 交易失效条件：跌破 0.05450005 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/DOGE_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ADOGEUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=DOGE)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=DOGE)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | DOGEUSDT | 0.05935 | +2.70% | $31.0M | 0.00% | 0.00 pts | 2026-12-01T12:06:06+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | dogecoin | 0.05935 | +2.64% | $515.0M | 0.00% | 0.06 pts | 2026-12-01T12:05:52.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-12-01T12:06:06+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.05935 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +2.70% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +6.73% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.05804 | 判断短期趋势支撑 |
| 4h EMA50 | 0.05748 | 判断中期趋势支撑 |
| 1d EMA20 | 0.05998 | 判断日线趋势 |
| 1d EMA50 | 0.06771 | 判断日线趋势 |
| 4h RSI14 | 68.84 | 判断是否过热/过弱 |
| 4h ATR14 | 0.0013571429 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.05533 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 0.06083 | TP/压力参考 |
| 支撑位 | 0.05804 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.05804`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.05816 - 0.05899`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.05450`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `0.06672`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `0.07080`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-29T20:00+00:00 | 0.05806 | 0.05816 | 0.05617 | 0.05750 | $3.3M | 50445 |
| 2026-11-30T00:00+00:00 | 0.05750 | 0.05811 | 0.05700 | 0.05781 | $2.7M | 34615 |
| 2026-11-30T04:00+00:00 | 0.05781 | 0.05802 | 0.05740 | 0.05796 | $1.8M | 20785 |
| 2026-11-30T08:00+00:00 | 0.05796 | 0.05859 | 0.05738 | 0.05798 | $6.2M | 37376 |
| 2026-11-30T12:00+00:00 | 0.05798 | 0.05857 | 0.05713 | 0.05751 | $6.9M | 67760 |
| 2026-11-30T16:00+00:00 | 0.05750 | 0.05876 | 0.05737 | 0.05749 | $4.2M | 44089 |
| 2026-11-30T20:00+00:00 | 0.05750 | 0.05972 | 0.05747 | 0.05933 | $6.1M | 47812 |
| 2026-12-01T00:00+00:00 | 0.05933 | 0.06083 | 0.05890 | 0.06042 | $6.6M | 58814 |
| 2026-12-01T04:00+00:00 | 0.06041 | 0.06050 | 0.05914 | 0.05931 | $4.1M | 28597 |
| 2026-12-01T08:00+00:00 | 0.05931 | 0.05952 | 0.05892 | 0.05935 | $3.0M | 27386 |

### 4. SOL `SOLUSDT`

![SOLUSDT evidence chart](charts/b7430dc2b3c9_SOLUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +3.92%，7d +4.06%，4h RSI 65.80，24h 成交额 $157.3M。
- 交易失效条件：跌破 68.0832 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/SOL_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ASOLUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=SOL)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=SOL)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | SOLUSDT | 73.6300 | +3.92% | $157.3M | 0.00% | 0.00 pts | 2026-12-01T12:06:06+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | solana | 73.5800 | +3.79% | $2.55B | 0.07% | 0.13 pts | 2026-12-01T12:05:52.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-12-01T12:06:06+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 73.6300 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +3.92% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +4.06% | 判断短线趋势是否延续 |
| 4h EMA20 | 71.8899 | 判断短期趋势支撑 |
| 4h EMA50 | 71.6534 | 判断中期趋势支撑 |
| 1d EMA20 | 74.9227 | 判断日线趋势 |
| 1d EMA50 | 84.6564 | 判断日线趋势 |
| 4h RSI14 | 65.80 | 判断是否过热/过弱 |
| 4h ATR14 | 1.5650 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 69.1200 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 74.0900 | TP/压力参考 |
| 支撑位 | 71.8899 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `71.8899`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `72.0336 - 72.9854`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `68.0832`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `81.3621`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `85.7884`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-29T20:00+00:00 | 72.2700 | 72.3900 | 69.7400 | 71.3900 | $26.4M | 103083 |
| 2026-11-30T00:00+00:00 | 71.3900 | 72.3400 | 70.7700 | 72.0000 | $20.4M | 84752 |
| 2026-11-30T04:00+00:00 | 72.0100 | 72.3400 | 71.5100 | 71.7500 | $12.5M | 48452 |
| 2026-11-30T08:00+00:00 | 71.7500 | 71.9600 | 70.9800 | 71.0400 | $21.6M | 66737 |
| 2026-11-30T12:00+00:00 | 71.0300 | 71.7900 | 70.1600 | 70.7200 | $29.1M | 124269 |
| 2026-11-30T16:00+00:00 | 70.7200 | 71.5500 | 70.2300 | 70.3200 | $17.3M | 86410 |
| 2026-11-30T20:00+00:00 | 70.3300 | 72.8600 | 70.2000 | 72.5700 | $32.0M | 115931 |
| 2026-12-01T00:00+00:00 | 72.5700 | 74.0900 | 71.9600 | 73.9300 | $36.8M | 147340 |
| 2026-12-01T04:00+00:00 | 73.9300 | 73.9600 | 72.9100 | 73.1900 | $21.6M | 68695 |
| 2026-12-01T08:00+00:00 | 73.1800 | 73.9600 | 72.9800 | 73.6300 | $20.7M | 62382 |

### 5. ZEC `ZECUSDT`

![ZECUSDT evidence chart](charts/b7430dc2b3c9_ZECUSDT.svg)

- 入选原因：趋势中，等回调入场；24h +11.24%，7d +14.22%，4h RSI 82.98，24h 成交额 $199.9M。
- 交易失效条件：跌破 679.75835 或 4h 收盘重新失守关键支撑。
- 主要风险：距离支撑偏远，不能追市价；4h RSI 偏热；日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/ZEC_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=ZEC)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=ZEC)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | ZECUSDT | 842.33 | +11.24% | $199.9M | 0.00% | 0.00 pts | 2026-12-01T12:06:06+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_OK | CONFIRMED | no | zcash | 842.69 | +10.98% | $1.01B | 0.04% | 0.26 pts | 2026-12-01T12:05:52.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-12-01T12:06:06+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 842.33 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +11.24% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +14.22% | 判断短线趋势是否延续 |
| 4h EMA20 | 779.79 | 判断短期趋势支撑 |
| 4h EMA50 | 773.10 | 判断中期趋势支撑 |
| 1d EMA20 | 854.49 | 判断日线趋势 |
| 1d EMA50 | 993.76 | 判断日线趋势 |
| 4h RSI14 | 82.98 | 判断是否过热/过弱 |
| 4h ATR14 | 34.3179 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 690.11 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 867.66 | TP/压力参考 |
| 支撑位 | 779.79 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `779.79`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `806.30 - 833.75`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `679.76`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1,100.55`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1,240.82`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-29T20:00+00:00 | 755.91 | 757.99 | 718.10 | 751.58 | $20.8M | 98461 |
| 2026-11-30T00:00+00:00 | 751.67 | 787.00 | 749.01 | 769.53 | $30.4M | 104526 |
| 2026-11-30T04:00+00:00 | 769.59 | 776.43 | 753.99 | 759.22 | $14.6M | 77088 |
| 2026-11-30T08:00+00:00 | 759.10 | 779.10 | 746.87 | 763.20 | $16.4M | 77638 |
| 2026-11-30T12:00+00:00 | 763.17 | 775.80 | 742.05 | 765.82 | $36.2M | 116870 |
| 2026-11-30T16:00+00:00 | 765.80 | 791.88 | 758.64 | 763.94 | $32.6M | 94218 |
| 2026-11-30T20:00+00:00 | 763.99 | 849.85 | 761.39 | 844.36 | $56.9M | 157742 |
| 2026-12-01T00:00+00:00 | 844.47 | 867.66 | 820.72 | 850.00 | $30.8M | 109504 |
| 2026-12-01T04:00+00:00 | 850.12 | 851.06 | 836.13 | 846.95 | $21.4M | 124862 |
| 2026-12-01T08:00+00:00 | 846.95 | 853.69 | 835.51 | 842.33 | $22.8M | 113928 |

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
    "symbol": "NEARUSDT",
    "base_asset": "NEAR",
    "price": 3.271,
    "score": 54.00384415713884,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 3.2089969486773224,
    "entry_high": 3.2780417651470284,
    "stop_loss": 2.81119,
    "take_profit_1": 4.1081780707365265,
    "take_profit_2": 4.540507427648702,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 10.687,
    "pct_3d": 9.986550100874236,
    "pct_7d": 12.521499828001371,
    "quote_volume_24h": 69050376.4743,
    "trades_24h": 322980,
    "high_low_range_24h": 15.379310344827601,
    "rsi_1h": 73.58490566037736,
    "rsi_4h": 75.0,
    "ema20_4h": 3.0669638338545653,
    "ema50_4h": 3.0373083724516423,
    "ema20_1d": 3.2025917651470284,
    "ema50_1d": 3.566619633212868,
    "atr_4h": 0.1077857142857143,
    "macd_hist_4h": 0.038103670632466405,
    "volume_ratio_24h": 1.2882945472780625,
    "support_level": 3.2025917651470284,
    "recent_low_4h_18": 2.854,
    "recent_high_4h_36": 3.346,
    "distance_to_support_pct": 2.1360273137975394,
    "binance_trade_url": "https://www.binance.com/en/trade/NEAR_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ANEARUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=NEAR",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=NEAR",
    "invalidation": "跌破 2.81119 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-25T12:00+00:00",
        "open": 2.815,
        "high": 2.83,
        "low": 2.715,
        "close": 2.741,
        "quote_volume": 17409884.9796,
        "trades": 75508
      },
      {
        "open_time_utc": "2026-11-25T16:00+00:00",
        "open": 2.74,
        "high": 2.951,
        "low": 2.714,
        "close": 2.92,
        "quote_volume": 13969157.2369,
        "trades": 70178
      },
      {
        "open_time_utc": "2026-11-25T20:00+00:00",
        "open": 2.92,
        "high": 3.055,
        "low": 2.917,
        "close": 3.055,
        "quote_volume": 20832294.712,
        "trades": 82555
      },
      {
        "open_time_utc": "2026-11-26T00:00+00:00",
        "open": 3.054,
        "high": 3.138,
        "low": 3.041,
        "close": 3.052,
        "quote_volume": 13776138.7193,
        "trades": 48621
      },
      {
        "open_time_utc": "2026-11-26T04:00+00:00",
        "open": 3.052,
        "high": 3.094,
        "low": 3.039,
        "close": 3.053,
        "quote_volume": 13868620.4207,
        "trades": 56391
      },
      {
        "open_time_utc": "2026-11-26T08:00+00:00",
        "open": 3.054,
        "high": 3.093,
        "low": 3.034,
        "close": 3.072,
        "quote_volume": 10809662.186,
        "trades": 26574
      },
      {
        "open_time_utc": "2026-11-26T12:00+00:00",
        "open": 3.071,
        "high": 3.116,
        "low": 2.962,
        "close": 3.064,
        "quote_volume": 18040945.2741,
        "trades": 63397
      },
      {
        "open_time_utc": "2026-11-26T16:00+00:00",
        "open": 3.063,
        "high": 3.113,
        "low": 3.035,
        "close": 3.081,
        "quote_volume": 11887190.5767,
        "trades": 53721
      },
      {
        "open_time_utc": "2026-11-26T20:00+00:00",
        "open": 3.08,
        "high": 3.109,
        "low": 3.029,
        "close": 3.05,
        "quote_volume": 4179717.8381,
        "trades": 24644
      },
      {
        "open_time_utc": "2026-11-27T00:00+00:00",
        "open": 3.051,
        "high": 3.166,
        "low": 3.048,
        "close": 3.106,
        "quote_volume": 7681168.4688,
        "trades": 44198
      },
      {
        "open_time_utc": "2026-11-27T04:00+00:00",
        "open": 3.106,
        "high": 3.141,
        "low": 3.075,
        "close": 3.085,
        "quote_volume": 5920335.0333,
        "trades": 28877
      },
      {
        "open_time_utc": "2026-11-27T08:00+00:00",
        "open": 3.085,
        "high": 3.146,
        "low": 3.084,
        "close": 3.12,
        "quote_volume": 7535644.1012,
        "trades": 34282
      },
      {
        "open_time_utc": "2026-11-27T12:00+00:00",
        "open": 3.12,
        "high": 3.134,
        "low": 2.931,
        "close": 3.007,
        "quote_volume": 26540008.0116,
        "trades": 109655
      },
      {
        "open_time_utc": "2026-11-27T16:00+00:00",
        "open": 3.006,
        "high": 3.068,
        "low": 2.989,
        "close": 3.056,
        "quote_volume": 6494843.9291,
        "trades": 35330
      },
      {
        "open_time_utc": "2026-11-27T20:00+00:00",
        "open": 3.055,
        "high": 3.067,
        "low": 3.012,
        "close": 3.021,
        "quote_volume": 4255258.0915,
        "trades": 24773
      },
      {
        "open_time_utc": "2026-11-28T00:00+00:00",
        "open": 3.021,
        "high": 3.068,
        "low": 3.008,
        "close": 3.059,
        "quote_volume": 4717447.8057,
        "trades": 21661
      },
      {
        "open_time_utc": "2026-11-28T04:00+00:00",
        "open": 3.058,
        "high": 3.072,
        "low": 2.997,
        "close": 3.032,
        "quote_volume": 5484612.2662,
        "trades": 31981
      },
      {
        "open_time_utc": "2026-11-28T08:00+00:00",
        "open": 3.031,
        "high": 3.036,
        "low": 2.974,
        "close": 2.987,
        "quote_volume": 3478285.8079,
        "trades": 16452
      },
      {
        "open_time_utc": "2026-11-28T12:00+00:00",
        "open": 2.988,
        "high": 3.008,
        "low": 2.945,
        "close": 2.963,
        "quote_volume": 4001569.2924,
        "trades": 17960
      },
      {
        "open_time_utc": "2026-11-28T16:00+00:00",
        "open": 2.962,
        "high": 2.968,
        "low": 2.922,
        "close": 2.938,
        "quote_volume": 3029804.722,
        "trades": 14990
      },
      {
        "open_time_utc": "2026-11-28T20:00+00:00",
        "open": 2.938,
        "high": 2.973,
        "low": 2.913,
        "close": 2.97,
        "quote_volume": 2460686.078,
        "trades": 13594
      },
      {
        "open_time_utc": "2026-11-29T00:00+00:00",
        "open": 2.97,
        "high": 2.97,
        "low": 2.928,
        "close": 2.931,
        "quote_volume": 3013174.0926,
        "trades": 10892
      },
      {
        "open_time_utc": "2026-11-29T04:00+00:00",
        "open": 2.93,
        "high": 2.962,
        "low": 2.916,
        "close": 2.936,
        "quote_volume": 3750131.9645,
        "trades": 11696
      },
      {
        "open_time_utc": "2026-11-29T08:00+00:00",
        "open": 2.936,
        "high": 2.942,
        "low": 2.854,
        "close": 2.915,
        "quote_volume": 9367947.577,
        "trades": 37060
      },
      {
        "open_time_utc": "2026-11-29T12:00+00:00",
        "open": 2.914,
        "high": 3.007,
        "low": 2.901,
        "close": 2.957,
        "quote_volume": 7095735.9342,
        "trades": 41888
      },
      {
        "open_time_utc": "2026-11-29T16:00+00:00",
        "open": 2.958,
        "high": 3.032,
        "low": 2.941,
        "close": 2.997,
        "quote_volume": 6297780.1649,
        "trades": 28909
      },
      {
        "open_time_utc": "2026-11-29T20:00+00:00",
        "open": 2.997,
        "high": 3.006,
        "low": 2.872,
        "close": 2.962,
        "quote_volume": 8145822.8771,
        "trades": 45589
      },
      {
        "open_time_utc": "2026-11-30T00:00+00:00",
        "open": 2.961,
        "high": 3.011,
        "low": 2.929,
        "close": 2.994,
        "quote_volume": 8280530.4419,
        "trades": 40060
      },
      {
        "open_time_utc": "2026-11-30T04:00+00:00",
        "open": 2.993,
        "high": 3.018,
        "low": 2.972,
        "close": 2.994,
        "quote_volume": 5362080.8933,
        "trades": 24647
      },
      {
        "open_time_utc": "2026-11-30T08:00+00:00",
        "open": 2.993,
        "high": 3.03,
        "low": 2.959,
        "close": 2.965,
        "quote_volume": 4267150.6907,
        "trades": 26128
      },
      {
        "open_time_utc": "2026-11-30T12:00+00:00",
        "open": 2.964,
        "high": 3.01,
        "low": 2.9,
        "close": 2.943,
        "quote_volume": 11989370.1838,
        "trades": 55669
      },
      {
        "open_time_utc": "2026-11-30T16:00+00:00",
        "open": 2.943,
        "high": 3.012,
        "low": 2.929,
        "close": 2.931,
        "quote_volume": 6577078.9969,
        "trades": 38579
      },
      {
        "open_time_utc": "2026-11-30T20:00+00:00",
        "open": 2.932,
        "high": 3.142,
        "low": 2.923,
        "close": 3.141,
        "quote_volume": 15171865.5697,
        "trades": 66238
      },
      {
        "open_time_utc": "2026-12-01T00:00+00:00",
        "open": 3.141,
        "high": 3.324,
        "low": 3.076,
        "close": 3.322,
        "quote_volume": 19128221.0643,
        "trades": 87786
      },
      {
        "open_time_utc": "2026-12-01T04:00+00:00",
        "open": 3.321,
        "high": 3.346,
        "low": 3.244,
        "close": 3.277,
        "quote_volume": 8119363.2152,
        "trades": 39593
      },
      {
        "open_time_utc": "2026-12-01T08:00+00:00",
        "open": 3.277,
        "high": 3.321,
        "low": 3.238,
        "close": 3.271,
        "quote_volume": 8158514.2212,
        "trades": 35501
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
        "provider_asset_id": "NEARUSDT",
        "provider_symbol": "NEARUSDT",
        "price_usd": 3.271,
        "pct_24h": 10.687,
        "volume_24h": 69050376.4743,
        "last_updated": null,
        "fetched_at_utc": "2026-12-01T12:06:06+00:00",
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
        "provider_asset_id": "near",
        "provider_symbol": "NEAR",
        "price_usd": 3.27,
        "pct_24h": 10.53016,
        "volume_24h": 596864617.0,
        "last_updated": "2026-12-01T12:05:52.000Z",
        "fetched_at_utc": "2026-12-01T12:06:06+00:00",
        "price_diff_pct": 0.030571690614487612,
        "pct_24h_diff": 0.15683999999999898,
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
        "provider_symbol": "NEAR",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-12-01T12:06:06+00:00",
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
    "price": 3.64e-06,
    "score": 50.11109796634433,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 3.5468471381138304e-06,
    "entry_high": 3.6307676029080143e-06,
    "stop_loss": 3.2111e-06,
    "take_profit_1": 4.344222111532767e-06,
    "take_profit_2": 4.72192948204369e-06,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0000000000000013,
    "pct_24h": 4.298,
    "pct_3d": 6.432748538011701,
    "pct_7d": 5.813953488372081,
    "quote_volume_24h": 41976851.98494952,
    "trades_24h": 121441,
    "high_low_range_24h": 13.157894736842124,
    "rsi_1h": 62.26415094339624,
    "rsi_4h": 65.59139784946234,
    "ema20_4h": 3.5397676029080142e-06,
    "ema50_4h": 3.5377130314546064e-06,
    "ema20_1d": 3.7566692777715363e-06,
    "ema50_1d": 4.0211532252550736e-06,
    "atr_4h": 1.3000000000000005e-07,
    "macd_hist_4h": 2.738302458009035e-08,
    "volume_ratio_24h": 1.566187160723042,
    "support_level": 3.5397676029080142e-06,
    "recent_low_4h_18": 3.26e-06,
    "recent_high_4h_36": 3.87e-06,
    "distance_to_support_pct": 2.831609538706492,
    "binance_trade_url": "https://www.binance.com/en/trade/PEPE_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=PEPE",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=PEPE",
    "invalidation": "跌破 3.2111e-06 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-25T12:00+00:00",
        "open": 3.41e-06,
        "high": 3.47e-06,
        "low": 3.28e-06,
        "close": 3.31e-06,
        "quote_volume": 13342445.96925069,
        "trades": 33969
      },
      {
        "open_time_utc": "2026-11-25T16:00+00:00",
        "open": 3.31e-06,
        "high": 3.5e-06,
        "low": 3.25e-06,
        "close": 3.48e-06,
        "quote_volume": 10095886.47474972,
        "trades": 29648
      },
      {
        "open_time_utc": "2026-11-25T20:00+00:00",
        "open": 3.48e-06,
        "high": 3.51e-06,
        "low": 3.44e-06,
        "close": 3.49e-06,
        "quote_volume": 3098584.08242013,
        "trades": 6640
      },
      {
        "open_time_utc": "2026-11-26T00:00+00:00",
        "open": 3.48e-06,
        "high": 3.59e-06,
        "low": 3.48e-06,
        "close": 3.54e-06,
        "quote_volume": 6622519.57326695,
        "trades": 15579
      },
      {
        "open_time_utc": "2026-11-26T04:00+00:00",
        "open": 3.55e-06,
        "high": 3.6e-06,
        "low": 3.46e-06,
        "close": 3.5e-06,
        "quote_volume": 3223831.06707957,
        "trades": 7898
      },
      {
        "open_time_utc": "2026-11-26T08:00+00:00",
        "open": 3.5e-06,
        "high": 3.57e-06,
        "low": 3.49e-06,
        "close": 3.55e-06,
        "quote_volume": 2857276.64953902,
        "trades": 7766
      },
      {
        "open_time_utc": "2026-11-26T12:00+00:00",
        "open": 3.54e-06,
        "high": 3.57e-06,
        "low": 3.37e-06,
        "close": 3.46e-06,
        "quote_volume": 5283216.38186365,
        "trades": 12837
      },
      {
        "open_time_utc": "2026-11-26T16:00+00:00",
        "open": 3.47e-06,
        "high": 3.54e-06,
        "low": 3.45e-06,
        "close": 3.53e-06,
        "quote_volume": 3130172.27889552,
        "trades": 8129
      },
      {
        "open_time_utc": "2026-11-26T20:00+00:00",
        "open": 3.53e-06,
        "high": 3.54e-06,
        "low": 3.43e-06,
        "close": 3.48e-06,
        "quote_volume": 2402014.83515353,
        "trades": 5769
      },
      {
        "open_time_utc": "2026-11-27T00:00+00:00",
        "open": 3.47e-06,
        "high": 3.63e-06,
        "low": 3.47e-06,
        "close": 3.59e-06,
        "quote_volume": 4863773.14218054,
        "trades": 11945
      },
      {
        "open_time_utc": "2026-11-27T04:00+00:00",
        "open": 3.6e-06,
        "high": 3.64e-06,
        "low": 3.55e-06,
        "close": 3.61e-06,
        "quote_volume": 4484231.45017859,
        "trades": 9396
      },
      {
        "open_time_utc": "2026-11-27T08:00+00:00",
        "open": 3.6e-06,
        "high": 3.67e-06,
        "low": 3.59e-06,
        "close": 3.64e-06,
        "quote_volume": 3436805.64365931,
        "trades": 9415
      },
      {
        "open_time_utc": "2026-11-27T12:00+00:00",
        "open": 3.63e-06,
        "high": 3.65e-06,
        "low": 3.4e-06,
        "close": 3.5e-06,
        "quote_volume": 12721019.52373166,
        "trades": 32140
      },
      {
        "open_time_utc": "2026-11-27T16:00+00:00",
        "open": 3.5e-06,
        "high": 3.56e-06,
        "low": 3.46e-06,
        "close": 3.53e-06,
        "quote_volume": 3826232.9674424,
        "trades": 10907
      },
      {
        "open_time_utc": "2026-11-27T20:00+00:00",
        "open": 3.54e-06,
        "high": 3.56e-06,
        "low": 3.5e-06,
        "close": 3.55e-06,
        "quote_volume": 1666328.36586448,
        "trades": 4933
      },
      {
        "open_time_utc": "2026-11-28T00:00+00:00",
        "open": 3.54e-06,
        "high": 3.6e-06,
        "low": 3.49e-06,
        "close": 3.53e-06,
        "quote_volume": 1940482.08215286,
        "trades": 6354
      },
      {
        "open_time_utc": "2026-11-28T04:00+00:00",
        "open": 3.53e-06,
        "high": 3.55e-06,
        "low": 3.43e-06,
        "close": 3.49e-06,
        "quote_volume": 3559837.38575386,
        "trades": 10281
      },
      {
        "open_time_utc": "2026-11-28T08:00+00:00",
        "open": 3.49e-06,
        "high": 3.5e-06,
        "low": 3.42e-06,
        "close": 3.44e-06,
        "quote_volume": 1879934.58342516,
        "trades": 6052
      },
      {
        "open_time_utc": "2026-11-28T12:00+00:00",
        "open": 3.43e-06,
        "high": 3.46e-06,
        "low": 3.38e-06,
        "close": 3.39e-06,
        "quote_volume": 2585200.82264048,
        "trades": 8457
      },
      {
        "open_time_utc": "2026-11-28T16:00+00:00",
        "open": 3.39e-06,
        "high": 3.42e-06,
        "low": 3.36e-06,
        "close": 3.39e-06,
        "quote_volume": 2338202.48646922,
        "trades": 6232
      },
      {
        "open_time_utc": "2026-11-28T20:00+00:00",
        "open": 3.39e-06,
        "high": 3.4e-06,
        "low": 3.32e-06,
        "close": 3.38e-06,
        "quote_volume": 1772589.66484437,
        "trades": 6004
      },
      {
        "open_time_utc": "2026-11-29T00:00+00:00",
        "open": 3.38e-06,
        "high": 3.42e-06,
        "low": 3.34e-06,
        "close": 3.35e-06,
        "quote_volume": 1832294.14505988,
        "trades": 4751
      },
      {
        "open_time_utc": "2026-11-29T04:00+00:00",
        "open": 3.35e-06,
        "high": 3.38e-06,
        "low": 3.33e-06,
        "close": 3.36e-06,
        "quote_volume": 1411411.48249091,
        "trades": 4065
      },
      {
        "open_time_utc": "2026-11-29T08:00+00:00",
        "open": 3.35e-06,
        "high": 3.39e-06,
        "low": 3.26e-06,
        "close": 3.38e-06,
        "quote_volume": 4866423.51652734,
        "trades": 13186
      },
      {
        "open_time_utc": "2026-11-29T12:00+00:00",
        "open": 3.38e-06,
        "high": 3.54e-06,
        "low": 3.36e-06,
        "close": 3.49e-06,
        "quote_volume": 6447858.98217405,
        "trades": 19207
      },
      {
        "open_time_utc": "2026-11-29T16:00+00:00",
        "open": 3.49e-06,
        "high": 3.55e-06,
        "low": 3.46e-06,
        "close": 3.52e-06,
        "quote_volume": 4262052.60618903,
        "trades": 14405
      },
      {
        "open_time_utc": "2026-11-29T20:00+00:00",
        "open": 3.52e-06,
        "high": 3.53e-06,
        "low": 3.38e-06,
        "close": 3.47e-06,
        "quote_volume": 5553112.80251404,
        "trades": 15740
      },
      {
        "open_time_utc": "2026-11-30T00:00+00:00",
        "open": 3.48e-06,
        "high": 3.59e-06,
        "low": 3.47e-06,
        "close": 3.54e-06,
        "quote_volume": 6437795.10888336,
        "trades": 17253
      },
      {
        "open_time_utc": "2026-11-30T04:00+00:00",
        "open": 3.55e-06,
        "high": 3.56e-06,
        "low": 3.51e-06,
        "close": 3.52e-06,
        "quote_volume": 3083404.77097111,
        "trades": 8674
      },
      {
        "open_time_utc": "2026-11-30T08:00+00:00",
        "open": 3.52e-06,
        "high": 3.55e-06,
        "low": 3.48e-06,
        "close": 3.48e-06,
        "quote_volume": 2780687.37945243,
        "trades": 9609
      },
      {
        "open_time_utc": "2026-11-30T12:00+00:00",
        "open": 3.49e-06,
        "high": 3.53e-06,
        "low": 3.42e-06,
        "close": 3.45e-06,
        "quote_volume": 6678562.18392469,
        "trades": 17351
      },
      {
        "open_time_utc": "2026-11-30T16:00+00:00",
        "open": 3.45e-06,
        "high": 3.52e-06,
        "low": 3.44e-06,
        "close": 3.46e-06,
        "quote_volume": 2656084.90724512,
        "trades": 8758
      },
      {
        "open_time_utc": "2026-11-30T20:00+00:00",
        "open": 3.46e-06,
        "high": 3.63e-06,
        "low": 3.45e-06,
        "close": 3.59e-06,
        "quote_volume": 5681646.7480104,
        "trades": 15285
      },
      {
        "open_time_utc": "2026-12-01T00:00+00:00",
        "open": 3.6e-06,
        "high": 3.87e-06,
        "low": 3.55e-06,
        "close": 3.82e-06,
        "quote_volume": 13723467.1695254,
        "trades": 38799
      },
      {
        "open_time_utc": "2026-12-01T04:00+00:00",
        "open": 3.82e-06,
        "high": 3.86e-06,
        "low": 3.66e-06,
        "close": 3.68e-06,
        "quote_volume": 7574883.44307554,
        "trades": 27769
      },
      {
        "open_time_utc": "2026-12-01T08:00+00:00",
        "open": 3.68e-06,
        "high": 3.71e-06,
        "low": 3.62e-06,
        "close": 3.64e-06,
        "quote_volume": 5893380.56266328,
        "trades": 13963
      }
    ],
    "risks": [
      "日线趋势未完全确认",
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "External validation is degraded; this candidate is not a clean data sample.",
      "Paper mode allows degraded validation; candidate is excluded from clean-data samples."
    ],
    "data_quality_status": "DATA_WARNING",
    "data_quality_message": "DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 4 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_OK",
        "provider_asset_id": "PEPEUSDT",
        "provider_symbol": "PEPEUSDT",
        "price_usd": 3.64e-06,
        "pct_24h": 4.298,
        "volume_24h": 41976851.98494952,
        "last_updated": null,
        "fetched_at_utc": "2026-12-01T12:06:06+00:00",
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
        "price_usd": 3.64e-06,
        "pct_24h": 4.48328,
        "volume_24h": 411787334.0,
        "last_updated": "2026-12-01T12:05:52.000Z",
        "fetched_at_utc": "2026-12-01T12:06:06+00:00",
        "price_diff_pct": 0.0,
        "pct_24h_diff": 0.18527999999999967,
        "volume_note": "CoinGecko total market volume; not the same venue scope as Binance quoteVolume.",
        "message": "[EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 4 exact matches; selected highest market-cap rank",
        "blocking": false,
        "identity_status": "UNCONFIRMED",
        "issues": [
          {
            "provider": "CoinGecko",
            "code": "EXTERNAL_IDENTITY_AMBIGUOUS",
            "severity": "WARNING",
            "blocking": false,
            "message": "CoinGecko symbol mapping has 4 exact matches; selected highest market-cap rank",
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
        "fetched_at_utc": "2026-12-01T12:06:06+00:00",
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
        "message": "CoinGecko symbol mapping has 4 exact matches; selected highest market-cap rank",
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
    "symbol": "DOGEUSDT",
    "base_asset": "DOGE",
    "price": 0.05935,
    "score": 48.630869019153835,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 0.058157001240759815,
    "entry_high": 0.0589909194019559,
    "stop_loss": 0.054500049999999994,
    "take_profit_1": 0.06672178096407358,
    "take_profit_2": 0.07079569128543145,
    "risk_reward_1": 1.9999999999999982,
    "risk_reward_2": 3.0,
    "pct_24h": 2.697,
    "pct_3d": 4.821617802896516,
    "pct_7d": 6.725409099082902,
    "quote_volume_24h": 30988196.73094,
    "trades_24h": 274103,
    "high_low_range_24h": 6.476457202870645,
    "rsi_1h": 62.8019323671497,
    "rsi_4h": 68.8360450563204,
    "ema20_4h": 0.0580409194019559,
    "ema50_4h": 0.057481259938178736,
    "ema20_1d": 0.059980644948539774,
    "ema50_1d": 0.06770995586017285,
    "atr_4h": 0.0013571428571428588,
    "macd_hist_4h": 0.00020844564191638759,
    "volume_ratio_24h": 1.5021839563256243,
    "support_level": 0.0580409194019559,
    "recent_low_4h_18": 0.05533,
    "recent_high_4h_36": 0.06083,
    "distance_to_support_pct": 2.2554442822971366,
    "binance_trade_url": "https://www.binance.com/en/trade/DOGE_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ADOGEUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=DOGE",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=DOGE",
    "invalidation": "跌破 0.05450005 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-25T12:00+00:00",
        "open": 0.05366,
        "high": 0.05393,
        "low": 0.05221,
        "close": 0.05341,
        "quote_volume": 7758915.7771,
        "trades": 92124
      },
      {
        "open_time_utc": "2026-11-25T16:00+00:00",
        "open": 0.0534,
        "high": 0.05628,
        "low": 0.05311,
        "close": 0.05579,
        "quote_volume": 5567332.26653,
        "trades": 84816
      },
      {
        "open_time_utc": "2026-11-25T20:00+00:00",
        "open": 0.0558,
        "high": 0.05637,
        "low": 0.05557,
        "close": 0.05605,
        "quote_volume": 2942798.62847,
        "trades": 33066
      },
      {
        "open_time_utc": "2026-11-26T00:00+00:00",
        "open": 0.05605,
        "high": 0.05721,
        "low": 0.056,
        "close": 0.05687,
        "quote_volume": 3978464.54012,
        "trades": 42149
      },
      {
        "open_time_utc": "2026-11-26T04:00+00:00",
        "open": 0.05687,
        "high": 0.0571,
        "low": 0.05628,
        "close": 0.0565,
        "quote_volume": 2654359.25551,
        "trades": 26046
      },
      {
        "open_time_utc": "2026-11-26T08:00+00:00",
        "open": 0.05651,
        "high": 0.05693,
        "low": 0.05646,
        "close": 0.05686,
        "quote_volume": 1252344.82085,
        "trades": 20390
      },
      {
        "open_time_utc": "2026-11-26T12:00+00:00",
        "open": 0.05686,
        "high": 0.0573,
        "low": 0.05581,
        "close": 0.05664,
        "quote_volume": 4379977.45556,
        "trades": 45201
      },
      {
        "open_time_utc": "2026-11-26T16:00+00:00",
        "open": 0.05664,
        "high": 0.05724,
        "low": 0.05642,
        "close": 0.05713,
        "quote_volume": 2128289.18381,
        "trades": 26448
      },
      {
        "open_time_utc": "2026-11-26T20:00+00:00",
        "open": 0.05713,
        "high": 0.05716,
        "low": 0.05629,
        "close": 0.05648,
        "quote_volume": 1679597.23039,
        "trades": 17361
      },
      {
        "open_time_utc": "2026-11-27T00:00+00:00",
        "open": 0.05647,
        "high": 0.05805,
        "low": 0.05642,
        "close": 0.05773,
        "quote_volume": 3269666.23612,
        "trades": 31724
      },
      {
        "open_time_utc": "2026-11-27T04:00+00:00",
        "open": 0.05774,
        "high": 0.05833,
        "low": 0.05758,
        "close": 0.05817,
        "quote_volume": 2878394.40631,
        "trades": 24911
      },
      {
        "open_time_utc": "2026-11-27T08:00+00:00",
        "open": 0.05817,
        "high": 0.05894,
        "low": 0.058,
        "close": 0.05889,
        "quote_volume": 5862508.54394,
        "trades": 32135
      },
      {
        "open_time_utc": "2026-11-27T12:00+00:00",
        "open": 0.05888,
        "high": 0.0591,
        "low": 0.05628,
        "close": 0.0577,
        "quote_volume": 7901099.77029,
        "trades": 94802
      },
      {
        "open_time_utc": "2026-11-27T16:00+00:00",
        "open": 0.0577,
        "high": 0.05809,
        "low": 0.05719,
        "close": 0.05778,
        "quote_volume": 3489445.18252,
        "trades": 42420
      },
      {
        "open_time_utc": "2026-11-27T20:00+00:00",
        "open": 0.05777,
        "high": 0.05784,
        "low": 0.05715,
        "close": 0.05775,
        "quote_volume": 1247156.96044,
        "trades": 17213
      },
      {
        "open_time_utc": "2026-11-28T00:00+00:00",
        "open": 0.05775,
        "high": 0.05811,
        "low": 0.05738,
        "close": 0.05772,
        "quote_volume": 1660009.82375,
        "trades": 17050
      },
      {
        "open_time_utc": "2026-11-28T04:00+00:00",
        "open": 0.05772,
        "high": 0.05782,
        "low": 0.0565,
        "close": 0.05697,
        "quote_volume": 3137864.29582,
        "trades": 37427
      },
      {
        "open_time_utc": "2026-11-28T08:00+00:00",
        "open": 0.05696,
        "high": 0.05725,
        "low": 0.05632,
        "close": 0.05674,
        "quote_volume": 4114660.32681,
        "trades": 22708
      },
      {
        "open_time_utc": "2026-11-28T12:00+00:00",
        "open": 0.05675,
        "high": 0.05692,
        "low": 0.0562,
        "close": 0.05646,
        "quote_volume": 2567773.65911,
        "trades": 24747
      },
      {
        "open_time_utc": "2026-11-28T16:00+00:00",
        "open": 0.05646,
        "high": 0.05659,
        "low": 0.0562,
        "close": 0.05638,
        "quote_volume": 1443095.11858,
        "trades": 18358
      },
      {
        "open_time_utc": "2026-11-28T20:00+00:00",
        "open": 0.05638,
        "high": 0.05691,
        "low": 0.05625,
        "close": 0.05677,
        "quote_volume": 1418147.22023,
        "trades": 16287
      },
      {
        "open_time_utc": "2026-11-29T00:00+00:00",
        "open": 0.05676,
        "high": 0.05676,
        "low": 0.05622,
        "close": 0.05634,
        "quote_volume": 1416175.4913,
        "trades": 15227
      },
      {
        "open_time_utc": "2026-11-29T04:00+00:00",
        "open": 0.05635,
        "high": 0.05681,
        "low": 0.05625,
        "close": 0.05648,
        "quote_volume": 1565842.29858,
        "trades": 14365
      },
      {
        "open_time_utc": "2026-11-29T08:00+00:00",
        "open": 0.05648,
        "high": 0.05652,
        "low": 0.05533,
        "close": 0.05615,
        "quote_volume": 4876204.13694,
        "trades": 46706
      },
      {
        "open_time_utc": "2026-11-29T12:00+00:00",
        "open": 0.05614,
        "high": 0.05813,
        "low": 0.0559,
        "close": 0.05792,
        "quote_volume": 4882970.7201,
        "trades": 58413
      },
      {
        "open_time_utc": "2026-11-29T16:00+00:00",
        "open": 0.05793,
        "high": 0.0587,
        "low": 0.05758,
        "close": 0.05806,
        "quote_volume": 2567441.06145,
        "trades": 35205
      },
      {
        "open_time_utc": "2026-11-29T20:00+00:00",
        "open": 0.05806,
        "high": 0.05816,
        "low": 0.05617,
        "close": 0.0575,
        "quote_volume": 3338958.63092,
        "trades": 50445
      },
      {
        "open_time_utc": "2026-11-30T00:00+00:00",
        "open": 0.0575,
        "high": 0.05811,
        "low": 0.057,
        "close": 0.05781,
        "quote_volume": 2727028.05898,
        "trades": 34615
      },
      {
        "open_time_utc": "2026-11-30T04:00+00:00",
        "open": 0.05781,
        "high": 0.05802,
        "low": 0.0574,
        "close": 0.05796,
        "quote_volume": 1840968.34759,
        "trades": 20785
      },
      {
        "open_time_utc": "2026-11-30T08:00+00:00",
        "open": 0.05796,
        "high": 0.05859,
        "low": 0.05738,
        "close": 0.05798,
        "quote_volume": 6245208.14241,
        "trades": 37376
      },
      {
        "open_time_utc": "2026-11-30T12:00+00:00",
        "open": 0.05798,
        "high": 0.05857,
        "low": 0.05713,
        "close": 0.05751,
        "quote_volume": 6939547.04925,
        "trades": 67760
      },
      {
        "open_time_utc": "2026-11-30T16:00+00:00",
        "open": 0.0575,
        "high": 0.05876,
        "low": 0.05737,
        "close": 0.05749,
        "quote_volume": 4236544.42676,
        "trades": 44089
      },
      {
        "open_time_utc": "2026-11-30T20:00+00:00",
        "open": 0.0575,
        "high": 0.05972,
        "low": 0.05747,
        "close": 0.05933,
        "quote_volume": 6141610.26552,
        "trades": 47812
      },
      {
        "open_time_utc": "2026-12-01T00:00+00:00",
        "open": 0.05933,
        "high": 0.06083,
        "low": 0.0589,
        "close": 0.06042,
        "quote_volume": 6595547.43392,
        "trades": 58814
      },
      {
        "open_time_utc": "2026-12-01T04:00+00:00",
        "open": 0.06041,
        "high": 0.0605,
        "low": 0.05914,
        "close": 0.05931,
        "quote_volume": 4106070.81067,
        "trades": 28597
      },
      {
        "open_time_utc": "2026-12-01T08:00+00:00",
        "open": 0.05931,
        "high": 0.05952,
        "low": 0.05892,
        "close": 0.05935,
        "quote_volume": 2996497.42678,
        "trades": 27386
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
        "provider_asset_id": "DOGEUSDT",
        "provider_symbol": "DOGEUSDT",
        "price_usd": 0.05935,
        "pct_24h": 2.697,
        "volume_24h": 30988196.73094,
        "last_updated": null,
        "fetched_at_utc": "2026-12-01T12:06:06+00:00",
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
        "provider_asset_id": "dogecoin",
        "provider_symbol": "DOGE",
        "price_usd": 0.059348,
        "pct_24h": 2.63839,
        "volume_24h": 515049220.0,
        "last_updated": "2026-12-01T12:05:52.000Z",
        "fetched_at_utc": "2026-12-01T12:06:06+00:00",
        "price_diff_pct": 0.0033698399326065713,
        "pct_24h_diff": 0.05861000000000027,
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
        "provider_symbol": "DOGE",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-12-01T12:06:06+00:00",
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
    "symbol": "SOLUSDT",
    "base_asset": "SOL",
    "price": 73.63,
    "score": 48.46730303075162,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 72.03364821771027,
    "entry_high": 72.98536848074878,
    "stop_loss": 68.0832,
    "take_profit_1": 81.36212504768855,
    "take_profit_2": 85.78843339691807,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 3.92,
    "pct_3d": 3.8797968397291216,
    "pct_7d": 4.055963821367992,
    "quote_volume_24h": 157307548.04358,
    "trades_24h": 603673,
    "high_low_range_24h": 5.601482326111751,
    "rsi_1h": 72.27926078028754,
    "rsi_4h": 65.79710144927533,
    "ema20_4h": 71.88986848074877,
    "ema50_4h": 71.65341353212618,
    "ema20_1d": 74.92266379813744,
    "ema50_1d": 84.65635077238011,
    "atr_4h": 1.5649999999999997,
    "macd_hist_4h": 0.25270243479305426,
    "volume_ratio_24h": 1.0163549863495907,
    "support_level": 71.88986848074877,
    "recent_low_4h_18": 69.12,
    "recent_high_4h_36": 74.09,
    "distance_to_support_pct": 2.4205518190886677,
    "binance_trade_url": "https://www.binance.com/en/trade/SOL_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ASOLUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=SOL",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=SOL",
    "invalidation": "跌破 68.0832 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-25T12:00+00:00",
        "open": 67.56,
        "high": 68.1,
        "low": 65.84,
        "close": 67.73,
        "quote_volume": 66576204.91212,
        "trades": 246204
      },
      {
        "open_time_utc": "2026-11-25T16:00+00:00",
        "open": 67.72,
        "high": 71.07,
        "low": 67.23,
        "close": 70.32,
        "quote_volume": 49986417.46397,
        "trades": 212335
      },
      {
        "open_time_utc": "2026-11-25T20:00+00:00",
        "open": 70.33,
        "high": 70.97,
        "low": 70.1,
        "close": 70.47,
        "quote_volume": 25492173.44447,
        "trades": 74644
      },
      {
        "open_time_utc": "2026-11-26T00:00+00:00",
        "open": 70.47,
        "high": 71.95,
        "low": 70.41,
        "close": 71.03,
        "quote_volume": 31692295.90357,
        "trades": 90416
      },
      {
        "open_time_utc": "2026-11-26T04:00+00:00",
        "open": 71.04,
        "high": 71.4,
        "low": 70.54,
        "close": 70.84,
        "quote_volume": 15541853.80292,
        "trades": 49623
      },
      {
        "open_time_utc": "2026-11-26T08:00+00:00",
        "open": 70.85,
        "high": 71.34,
        "low": 70.45,
        "close": 70.88,
        "quote_volume": 15193270.6167,
        "trades": 46413
      },
      {
        "open_time_utc": "2026-11-26T12:00+00:00",
        "open": 70.87,
        "high": 71.59,
        "low": 69.71,
        "close": 71.06,
        "quote_volume": 32755902.38188,
        "trades": 95597
      },
      {
        "open_time_utc": "2026-11-26T16:00+00:00",
        "open": 71.05,
        "high": 71.59,
        "low": 70.54,
        "close": 71.28,
        "quote_volume": 12622182.54849,
        "trades": 60012
      },
      {
        "open_time_utc": "2026-11-26T20:00+00:00",
        "open": 71.28,
        "high": 71.84,
        "low": 70.84,
        "close": 71.03,
        "quote_volume": 10496749.81413,
        "trades": 43773
      },
      {
        "open_time_utc": "2026-11-27T00:00+00:00",
        "open": 71.03,
        "high": 73.21,
        "low": 70.92,
        "close": 72.75,
        "quote_volume": 33216237.00496,
        "trades": 85429
      },
      {
        "open_time_utc": "2026-11-27T04:00+00:00",
        "open": 72.74,
        "high": 73.51,
        "low": 72.51,
        "close": 73.29,
        "quote_volume": 23059752.85777,
        "trades": 61389
      },
      {
        "open_time_utc": "2026-11-27T08:00+00:00",
        "open": 73.29,
        "high": 73.93,
        "low": 72.89,
        "close": 73.16,
        "quote_volume": 27978268.12933,
        "trades": 62221
      },
      {
        "open_time_utc": "2026-11-27T12:00+00:00",
        "open": 73.15,
        "high": 73.53,
        "low": 70.12,
        "close": 72.15,
        "quote_volume": 67657914.59048,
        "trades": 207746
      },
      {
        "open_time_utc": "2026-11-27T16:00+00:00",
        "open": 72.14,
        "high": 72.65,
        "low": 71.33,
        "close": 72.04,
        "quote_volume": 25327913.21819,
        "trades": 91706
      },
      {
        "open_time_utc": "2026-11-27T20:00+00:00",
        "open": 72.05,
        "high": 72.15,
        "low": 71.26,
        "close": 71.66,
        "quote_volume": 11193817.57333,
        "trades": 40148
      },
      {
        "open_time_utc": "2026-11-28T00:00+00:00",
        "open": 71.65,
        "high": 72.28,
        "low": 71.53,
        "close": 71.72,
        "quote_volume": 16830301.14608,
        "trades": 43141
      },
      {
        "open_time_utc": "2026-11-28T04:00+00:00",
        "open": 71.72,
        "high": 71.81,
        "low": 70.76,
        "close": 71.27,
        "quote_volume": 17334703.74042,
        "trades": 61251
      },
      {
        "open_time_utc": "2026-11-28T08:00+00:00",
        "open": 71.26,
        "high": 71.29,
        "low": 70.48,
        "close": 70.95,
        "quote_volume": 16859608.59326,
        "trades": 48521
      },
      {
        "open_time_utc": "2026-11-28T12:00+00:00",
        "open": 70.96,
        "high": 71.2,
        "low": 70.13,
        "close": 70.7,
        "quote_volume": 12201267.98905,
        "trades": 52569
      },
      {
        "open_time_utc": "2026-11-28T16:00+00:00",
        "open": 70.69,
        "high": 70.84,
        "low": 70.07,
        "close": 70.55,
        "quote_volume": 11869416.8044,
        "trades": 39781
      },
      {
        "open_time_utc": "2026-11-28T20:00+00:00",
        "open": 70.56,
        "high": 70.75,
        "low": 70.07,
        "close": 70.53,
        "quote_volume": 12272931.84177,
        "trades": 35449
      },
      {
        "open_time_utc": "2026-11-29T00:00+00:00",
        "open": 70.53,
        "high": 70.76,
        "low": 70.12,
        "close": 70.36,
        "quote_volume": 13418771.28317,
        "trades": 37863
      },
      {
        "open_time_utc": "2026-11-29T04:00+00:00",
        "open": 70.37,
        "high": 71.22,
        "low": 70.25,
        "close": 70.74,
        "quote_volume": 17517900.61859,
        "trades": 43372
      },
      {
        "open_time_utc": "2026-11-29T08:00+00:00",
        "open": 70.73,
        "high": 70.9,
        "low": 69.12,
        "close": 70.5,
        "quote_volume": 34723620.98284,
        "trades": 108918
      },
      {
        "open_time_utc": "2026-11-29T12:00+00:00",
        "open": 70.5,
        "high": 72.31,
        "low": 70.17,
        "close": 72.08,
        "quote_volume": 29746875.53698,
        "trades": 104303
      },
      {
        "open_time_utc": "2026-11-29T16:00+00:00",
        "open": 72.07,
        "high": 72.89,
        "low": 71.67,
        "close": 72.27,
        "quote_volume": 26428738.89537,
        "trades": 66972
      },
      {
        "open_time_utc": "2026-11-29T20:00+00:00",
        "open": 72.27,
        "high": 72.39,
        "low": 69.74,
        "close": 71.39,
        "quote_volume": 26434733.53728,
        "trades": 103083
      },
      {
        "open_time_utc": "2026-11-30T00:00+00:00",
        "open": 71.39,
        "high": 72.34,
        "low": 70.77,
        "close": 72.0,
        "quote_volume": 20431816.42657,
        "trades": 84752
      },
      {
        "open_time_utc": "2026-11-30T04:00+00:00",
        "open": 72.01,
        "high": 72.34,
        "low": 71.51,
        "close": 71.75,
        "quote_volume": 12542447.28286,
        "trades": 48452
      },
      {
        "open_time_utc": "2026-11-30T08:00+00:00",
        "open": 71.75,
        "high": 71.96,
        "low": 70.98,
        "close": 71.04,
        "quote_volume": 21581365.9283,
        "trades": 66737
      },
      {
        "open_time_utc": "2026-11-30T12:00+00:00",
        "open": 71.03,
        "high": 71.79,
        "low": 70.16,
        "close": 70.72,
        "quote_volume": 29060008.20608,
        "trades": 124269
      },
      {
        "open_time_utc": "2026-11-30T16:00+00:00",
        "open": 70.72,
        "high": 71.55,
        "low": 70.23,
        "close": 70.32,
        "quote_volume": 17274665.20138,
        "trades": 86410
      },
      {
        "open_time_utc": "2026-11-30T20:00+00:00",
        "open": 70.33,
        "high": 72.86,
        "low": 70.2,
        "close": 72.57,
        "quote_volume": 32047972.37744,
        "trades": 115931
      },
      {
        "open_time_utc": "2026-12-01T00:00+00:00",
        "open": 72.57,
        "high": 74.09,
        "low": 71.96,
        "close": 73.93,
        "quote_volume": 36763592.25304,
        "trades": 147340
      },
      {
        "open_time_utc": "2026-12-01T04:00+00:00",
        "open": 73.93,
        "high": 73.96,
        "low": 72.91,
        "close": 73.19,
        "quote_volume": 21593796.28215,
        "trades": 68695
      },
      {
        "open_time_utc": "2026-12-01T08:00+00:00",
        "open": 73.18,
        "high": 73.96,
        "low": 72.98,
        "close": 73.63,
        "quote_volume": 20748390.19801,
        "trades": 62382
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
        "provider_asset_id": "SOLUSDT",
        "provider_symbol": "SOLUSDT",
        "price_usd": 73.63,
        "pct_24h": 3.92,
        "volume_24h": 157307548.04358,
        "last_updated": null,
        "fetched_at_utc": "2026-12-01T12:06:06+00:00",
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
        "price_usd": 73.58,
        "pct_24h": 3.79211,
        "volume_24h": 2549050615.0,
        "last_updated": "2026-12-01T12:05:52.000Z",
        "fetched_at_utc": "2026-12-01T12:06:06+00:00",
        "price_diff_pct": 0.06790710308297862,
        "pct_24h_diff": 0.12788999999999984,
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
        "fetched_at_utc": "2026-12-01T12:06:06+00:00",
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
    "symbol": "ZECUSDT",
    "base_asset": "ZEC",
    "price": 842.33,
    "score": 41.87647017693918,
    "setup": "趋势中，等回调入场",
    "verdict": "只观察",
    "entry_low": 806.2962500000001,
    "entry_high": 833.7505357142858,
    "stop_loss": 679.75835,
    "take_profit_1": 1100.5534785714287,
    "take_profit_2": 1240.8185214285718,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.000000000000001,
    "pct_24h": 11.24,
    "pct_3d": 17.312888220383837,
    "pct_7d": 14.218883480005973,
    "quote_volume_24h": 199928573.32566,
    "trades_24h": 715383,
    "high_low_range_24h": 16.92743076612089,
    "rsi_1h": 66.26245952637927,
    "rsi_4h": 82.9767131662314,
    "ema20_4h": 779.7914264593677,
    "ema50_4h": 773.1013421067543,
    "ema20_1d": 854.4945646901335,
    "ema50_1d": 993.7612119579444,
    "atr_4h": 34.317857142857136,
    "macd_hist_4h": 12.716753932519453,
    "volume_ratio_24h": 1.4020153147742813,
    "support_level": 779.7914264593677,
    "recent_low_4h_18": 690.11,
    "recent_high_4h_36": 867.66,
    "distance_to_support_pct": 8.019910378418471,
    "binance_trade_url": "https://www.binance.com/en/trade/ZEC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ZEC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ZEC",
    "invalidation": "跌破 679.75835 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-25T12:00+00:00",
        "open": 719.88,
        "high": 722.6,
        "low": 674.63,
        "close": 692.45,
        "quote_volume": 53718007.73423,
        "trades": 194700
      },
      {
        "open_time_utc": "2026-11-25T16:00+00:00",
        "open": 692.4,
        "high": 767.52,
        "low": 682.92,
        "close": 750.17,
        "quote_volume": 43487353.95444,
        "trades": 180571
      },
      {
        "open_time_utc": "2026-11-25T20:00+00:00",
        "open": 750.13,
        "high": 775.88,
        "low": 750.13,
        "close": 771.41,
        "quote_volume": 30047634.08778,
        "trades": 191137
      },
      {
        "open_time_utc": "2026-11-26T00:00+00:00",
        "open": 771.3,
        "high": 789.0,
        "low": 764.83,
        "close": 767.85,
        "quote_volume": 30548926.6317,
        "trades": 135453
      },
      {
        "open_time_utc": "2026-11-26T04:00+00:00",
        "open": 767.86,
        "high": 772.78,
        "low": 745.21,
        "close": 745.64,
        "quote_volume": 24982659.06772,
        "trades": 147413
      },
      {
        "open_time_utc": "2026-11-26T08:00+00:00",
        "open": 745.64,
        "high": 756.13,
        "low": 726.17,
        "close": 726.57,
        "quote_volume": 25060436.68578,
        "trades": 76821
      },
      {
        "open_time_utc": "2026-11-26T12:00+00:00",
        "open": 726.55,
        "high": 734.54,
        "low": 662.62,
        "close": 701.56,
        "quote_volume": 59396784.92832,
        "trades": 180714
      },
      {
        "open_time_utc": "2026-11-26T16:00+00:00",
        "open": 701.67,
        "high": 719.4,
        "low": 691.46,
        "close": 717.48,
        "quote_volume": 25334394.10719,
        "trades": 120305
      },
      {
        "open_time_utc": "2026-11-26T20:00+00:00",
        "open": 717.47,
        "high": 723.63,
        "low": 676.98,
        "close": 682.52,
        "quote_volume": 20666029.73344,
        "trades": 100262
      },
      {
        "open_time_utc": "2026-11-27T00:00+00:00",
        "open": 682.57,
        "high": 757.69,
        "low": 681.71,
        "close": 757.03,
        "quote_volume": 45932687.52088,
        "trades": 168894
      },
      {
        "open_time_utc": "2026-11-27T04:00+00:00",
        "open": 757.03,
        "high": 766.14,
        "low": 737.65,
        "close": 742.41,
        "quote_volume": 31481109.86544,
        "trades": 156276
      },
      {
        "open_time_utc": "2026-11-27T08:00+00:00",
        "open": 742.4,
        "high": 761.5,
        "low": 741.69,
        "close": 756.13,
        "quote_volume": 28240662.48679,
        "trades": 134870
      },
      {
        "open_time_utc": "2026-11-27T12:00+00:00",
        "open": 756.17,
        "high": 764.54,
        "low": 711.78,
        "close": 740.49,
        "quote_volume": 41826642.68334,
        "trades": 164253
      },
      {
        "open_time_utc": "2026-11-27T16:00+00:00",
        "open": 740.4,
        "high": 760.55,
        "low": 728.12,
        "close": 744.79,
        "quote_volume": 24397869.09732,
        "trades": 107093
      },
      {
        "open_time_utc": "2026-11-27T20:00+00:00",
        "open": 744.74,
        "high": 745.59,
        "low": 721.7,
        "close": 735.54,
        "quote_volume": 12115778.926,
        "trades": 57951
      },
      {
        "open_time_utc": "2026-11-28T00:00+00:00",
        "open": 735.56,
        "high": 762.5,
        "low": 731.52,
        "close": 751.08,
        "quote_volume": 17074284.09628,
        "trades": 72115
      },
      {
        "open_time_utc": "2026-11-28T04:00+00:00",
        "open": 751.09,
        "high": 754.91,
        "low": 734.76,
        "close": 738.56,
        "quote_volume": 10388822.55508,
        "trades": 68868
      },
      {
        "open_time_utc": "2026-11-28T08:00+00:00",
        "open": 738.5,
        "high": 739.51,
        "low": 717.08,
        "close": 720.23,
        "quote_volume": 10162499.96393,
        "trades": 45280
      },
      {
        "open_time_utc": "2026-11-28T12:00+00:00",
        "open": 720.21,
        "high": 729.78,
        "low": 710.53,
        "close": 722.1,
        "quote_volume": 16602584.18686,
        "trades": 76658
      },
      {
        "open_time_utc": "2026-11-28T16:00+00:00",
        "open": 722.1,
        "high": 726.72,
        "low": 710.64,
        "close": 721.51,
        "quote_volume": 7596742.25555,
        "trades": 46365
      },
      {
        "open_time_utc": "2026-11-28T20:00+00:00",
        "open": 721.65,
        "high": 723.66,
        "low": 711.19,
        "close": 719.73,
        "quote_volume": 9891748.51182,
        "trades": 40933
      },
      {
        "open_time_utc": "2026-11-29T00:00+00:00",
        "open": 719.82,
        "high": 734.78,
        "low": 715.32,
        "close": 723.66,
        "quote_volume": 8321686.21438,
        "trades": 44404
      },
      {
        "open_time_utc": "2026-11-29T04:00+00:00",
        "open": 723.7,
        "high": 732.39,
        "low": 715.92,
        "close": 717.2,
        "quote_volume": 7568780.75656,
        "trades": 34684
      },
      {
        "open_time_utc": "2026-11-29T08:00+00:00",
        "open": 717.23,
        "high": 720.0,
        "low": 690.11,
        "close": 718.67,
        "quote_volume": 29838382.41618,
        "trades": 94772
      },
      {
        "open_time_utc": "2026-11-29T12:00+00:00",
        "open": 718.67,
        "high": 748.77,
        "low": 711.85,
        "close": 743.31,
        "quote_volume": 25502173.06893,
        "trades": 114520
      },
      {
        "open_time_utc": "2026-11-29T16:00+00:00",
        "open": 743.28,
        "high": 762.5,
        "low": 733.38,
        "close": 755.89,
        "quote_volume": 28520417.26192,
        "trades": 75535
      },
      {
        "open_time_utc": "2026-11-29T20:00+00:00",
        "open": 755.91,
        "high": 757.99,
        "low": 718.1,
        "close": 751.58,
        "quote_volume": 20779313.81265,
        "trades": 98461
      },
      {
        "open_time_utc": "2026-11-30T00:00+00:00",
        "open": 751.67,
        "high": 787.0,
        "low": 749.01,
        "close": 769.53,
        "quote_volume": 30405429.84266,
        "trades": 104526
      },
      {
        "open_time_utc": "2026-11-30T04:00+00:00",
        "open": 769.59,
        "high": 776.43,
        "low": 753.99,
        "close": 759.22,
        "quote_volume": 14631920.42144,
        "trades": 77088
      },
      {
        "open_time_utc": "2026-11-30T08:00+00:00",
        "open": 759.1,
        "high": 779.1,
        "low": 746.87,
        "close": 763.2,
        "quote_volume": 16400894.31786,
        "trades": 77638
      },
      {
        "open_time_utc": "2026-11-30T12:00+00:00",
        "open": 763.17,
        "high": 775.8,
        "low": 742.05,
        "close": 765.82,
        "quote_volume": 36169502.50295,
        "trades": 116870
      },
      {
        "open_time_utc": "2026-11-30T16:00+00:00",
        "open": 765.8,
        "high": 791.88,
        "low": 758.64,
        "close": 763.94,
        "quote_volume": 32619610.03431,
        "trades": 94218
      },
      {
        "open_time_utc": "2026-11-30T20:00+00:00",
        "open": 763.99,
        "high": 849.85,
        "low": 761.39,
        "close": 844.36,
        "quote_volume": 56873166.89583,
        "trades": 157742
      },
      {
        "open_time_utc": "2026-12-01T00:00+00:00",
        "open": 844.47,
        "high": 867.66,
        "low": 820.72,
        "close": 850.0,
        "quote_volume": 30789048.71502,
        "trades": 109504
      },
      {
        "open_time_utc": "2026-12-01T04:00+00:00",
        "open": 850.12,
        "high": 851.06,
        "low": 836.13,
        "close": 846.95,
        "quote_volume": 21418995.36177,
        "trades": 124862
      },
      {
        "open_time_utc": "2026-12-01T08:00+00:00",
        "open": 846.95,
        "high": 853.69,
        "low": 835.51,
        "close": 842.33,
        "quote_volume": 22823804.18206,
        "trades": 113928
      }
    ],
    "risks": [
      "距离支撑偏远，不能追市价",
      "4h RSI 偏热",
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
        "price_usd": 842.33,
        "pct_24h": 11.24,
        "volume_24h": 199928573.32566,
        "last_updated": null,
        "fetched_at_utc": "2026-12-01T12:06:06+00:00",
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
              "row_index": 0,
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
              "row_index": 1,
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
        "price_usd": 842.69,
        "pct_24h": 10.97671,
        "volume_24h": 1005032070.0,
        "last_updated": "2026-12-01T12:05:52.000Z",
        "fetched_at_utc": "2026-12-01T12:06:06+00:00",
        "price_diff_pct": 0.04273859413769112,
        "pct_24h_diff": 0.2632899999999996,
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
        "fetched_at_utc": "2026-12-01T12:06:06+00:00",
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
          "row_index": 0,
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
          "row_index": 1,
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
  }
]
```
