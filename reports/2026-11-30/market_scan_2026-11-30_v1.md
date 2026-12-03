---
created: 2026-11-30 20:06:06 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: 298df202edb5
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-11-30 20:06:06 CST
- Run ID：`20261130_120503_e3f6f3db`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：298df202edb5
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-11-30T12:05:16.922000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-2.0532688504919516; ETH 7d=-3.9505199120817847.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ripple&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=near&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `ZEC` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 762.36 - 765.49 | 679.76 | 932.26 | 1,016.43 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 2 | `BTC` | `REJECT` | 回踩支撑/4h EMA 附近 | 58,353.47 - 58,845.22 | 57,363.44 | 61,937.67 | 64,415.17 或跌破 4h 关键支撑 | 2.70-4.71 | 只观察 |
| 3 | `BNB` | `REJECT` | 回踩支撑/4h EMA 附近 | 541.56 - 545.48 | 532.37 | 565.82 | 588.46 或跌破 4h 关键支撑 | 2.00-4.03 | 只观察 |
| 4 | `ETH` | `REJECT` | 回踩支撑/4h EMA 附近 | 1,606.44 - 1,622.26 | 1,579.18 | 1,746.44 | 1,816.30 或跌破 4h 关键支撑 | 3.76-5.74 | 只观察 |
| 5 | `SOL` | `REJECT` | 回踩支撑/4h EMA 附近 | 69.2582 - 69.9780 | 68.0832 | 73.5603 | 76.5028 或跌破 4h 关键支撑 | 2.57-4.49 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `ZEC` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 0.39% | 0.26 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `BTC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.18% | 0.10 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `BNB` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.20% | 0.06 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `ETH` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.19% | 0.13 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `SOL` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.17% | 0.08 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. ZEC `ZECUSDT`

![ZECUSDT evidence chart](charts/298df202edb5_ZECUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +5.59%，7d -3.03%，4h RSI 55.02，24h 成交额 $136.4M。
- 交易失效条件：跌破 679.75835 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/ZEC_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=ZEC)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=ZEC)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | ZECUSDT | 763.20 | +5.59% | $136.4M | 0.00% | 0.00 pts | 2026-11-30T12:05:47+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_OK | CONFIRMED | no | zcash | 760.24 | +5.84% | $714.5M | 0.39% | 0.26 pts | 2026-11-30T12:04:52.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-30T12:05:47+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 763.20 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +5.59% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -3.03% | 判断短线趋势是否延续 |
| 4h EMA20 | 743.42 | 判断短期趋势支撑 |
| 4h EMA50 | 760.84 | 判断中期趋势支撑 |
| 1d EMA20 | 855.56 | 判断日线趋势 |
| 1d EMA50 | 999.88 | 判断日线趋势 |
| 4h RSI14 | 55.02 | 判断是否过热/过弱 |
| 4h ATR14 | 25.3421 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 690.11 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 789.00 | TP/压力参考 |
| 支撑位 | 760.84 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `760.84`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `762.36 - 765.49`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `679.76`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `932.26`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1,016.43`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-28T20:00+00:00 | 721.65 | 723.66 | 711.19 | 719.73 | $9.9M | 40933 |
| 2026-11-29T00:00+00:00 | 719.82 | 734.78 | 715.32 | 723.66 | $8.3M | 44404 |
| 2026-11-29T04:00+00:00 | 723.70 | 732.39 | 715.92 | 717.20 | $7.6M | 34684 |
| 2026-11-29T08:00+00:00 | 717.23 | 720.00 | 690.11 | 718.67 | $29.8M | 94772 |
| 2026-11-29T12:00+00:00 | 718.67 | 748.77 | 711.85 | 743.31 | $25.5M | 114520 |
| 2026-11-29T16:00+00:00 | 743.28 | 762.50 | 733.38 | 755.89 | $28.5M | 75535 |
| 2026-11-29T20:00+00:00 | 755.91 | 757.99 | 718.10 | 751.58 | $20.8M | 98461 |
| 2026-11-30T00:00+00:00 | 751.67 | 787.00 | 749.01 | 769.53 | $30.4M | 104526 |
| 2026-11-30T04:00+00:00 | 769.59 | 776.43 | 753.99 | 759.22 | $14.6M | 77088 |
| 2026-11-30T08:00+00:00 | 759.10 | 779.10 | 746.87 | 763.20 | $16.4M | 77638 |

### 2. BTC `BTCUSDT`

![BTCUSDT evidence chart](charts/298df202edb5_BTCUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +0.35%，7d -3.17%，4h RSI 43.53，24h 成交额 $1.14B。
- 交易失效条件：跌破 57363.445 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/BTC_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=BTC)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=BTC)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | BTCUSDT | 59,384.77 | +0.35% | $1.14B | 0.00% | 0.00 pts | 2026-11-30T12:05:47+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | bitcoin | 59,275.00 | +0.45% | $24.97B | 0.18% | 0.10 pts | 2026-11-30T12:04:52.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-30T12:05:47+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 59,384.77 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +0.35% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -3.17% | 判断短线趋势是否延续 |
| 4h EMA20 | 59,888.54 | 判断短期趋势支撑 |
| 4h EMA50 | 60,565.80 | 判断中期趋势支撑 |
| 1d EMA20 | 63,981.83 | 判断日线趋势 |
| 1d EMA50 | 70,220.63 | 判断日线趋势 |
| 4h RSI14 | 43.53 | 判断是否过热/过弱 |
| 4h ATR14 | 868.88 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 58,237.00 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 62,248.91 | TP/压力参考 |
| 支撑位 | 58,237.00 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `58,237.00`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `58,353.47 - 58,845.22`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `57,363.44`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `61,937.67`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `64,415.17`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-28T20:00+00:00 | 59,342.66 | 59,458.01 | 59,162.85 | 59,373.34 | $80.5M | 270683 |
| 2026-11-29T00:00+00:00 | 59,373.34 | 59,433.56 | 59,126.73 | 59,293.03 | $40.4M | 220693 |
| 2026-11-29T04:00+00:00 | 59,293.03 | 59,647.05 | 59,263.24 | 59,381.12 | $112.5M | 234540 |
| 2026-11-29T08:00+00:00 | 59,381.11 | 59,381.11 | 58,237.00 | 59,092.23 | $249.9M | 811679 |
| 2026-11-29T12:00+00:00 | 59,092.23 | 60,189.81 | 58,700.02 | 59,984.30 | $267.7M | 1012259 |
| 2026-11-29T16:00+00:00 | 59,984.30 | 61,000.00 | 59,826.62 | 60,459.82 | $136.1M | 575718 |
| 2026-11-29T20:00+00:00 | 60,459.83 | 60,548.27 | 58,764.06 | 60,013.02 | $281.0M | 1005565 |
| 2026-11-30T00:00+00:00 | 60,013.02 | 60,652.01 | 59,644.06 | 60,437.61 | $185.2M | 991567 |
| 2026-11-30T04:00+00:00 | 60,437.61 | 60,638.54 | 59,503.90 | 59,702.45 | $113.5M | 587195 |
| 2026-11-30T08:00+00:00 | 59,702.44 | 59,858.30 | 59,247.00 | 59,384.77 | $151.2M | 727523 |

### 3. BNB `BNBUSDT`

![BNBUSDT evidence chart](charts/298df202edb5_BNBUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +0.73%，7d -0.77%，4h RSI 46.23，24h 成交额 $64.1M。
- 交易失效条件：跌破 532.3728 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/BNB_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ABNBUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=BNB)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=BNB)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | BNBUSDT | 552.22 | +0.73% | $64.1M | 0.00% | 0.00 pts | 2026-11-30T12:05:47+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | binancecoin | 551.11 | +0.79% | $618.3M | 0.20% | 0.06 pts | 2026-11-30T12:04:52.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-30T12:05:47+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 552.22 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +0.73% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -0.77% | 判断短线趋势是否延续 |
| 4h EMA20 | 553.75 | 判断短期趋势支撑 |
| 4h EMA50 | 557.78 | 判断中期趋势支撑 |
| 1d EMA20 | 587.32 | 判断日线趋势 |
| 1d EMA50 | 642.10 | 判断日线趋势 |
| 4h RSI14 | 46.23 | 判断是否过热/过弱 |
| 4h ATR14 | 7.1493 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 540.48 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 568.30 | TP/压力参考 |
| 支撑位 | 540.48 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `540.48`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `541.56 - 545.48`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `532.37`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `565.82`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `588.46`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-28T20:00+00:00 | 550.48 | 552.90 | 549.51 | 552.27 | $4.9M | 32414 |
| 2026-11-29T00:00+00:00 | 552.28 | 553.10 | 549.77 | 550.88 | $6.4M | 31296 |
| 2026-11-29T04:00+00:00 | 550.89 | 553.35 | 550.29 | 551.08 | $4.5M | 29320 |
| 2026-11-29T08:00+00:00 | 551.08 | 551.28 | 540.48 | 547.70 | $12.3M | 108172 |
| 2026-11-29T12:00+00:00 | 547.70 | 556.36 | 544.73 | 552.45 | $16.1M | 86546 |
| 2026-11-29T16:00+00:00 | 552.45 | 562.63 | 551.09 | 558.22 | $11.4M | 87641 |
| 2026-11-29T20:00+00:00 | 558.23 | 559.26 | 545.63 | 555.10 | $10.3M | 81178 |
| 2026-11-30T00:00+00:00 | 555.11 | 561.25 | 551.52 | 558.89 | $6.7M | 49852 |
| 2026-11-30T04:00+00:00 | 558.90 | 559.46 | 552.84 | 555.14 | $8.0M | 60826 |
| 2026-11-30T08:00+00:00 | 555.14 | 555.84 | 551.16 | 552.22 | $11.6M | 90037 |

### 4. ETH `ETHUSDT`

![ETHUSDT evidence chart](charts/298df202edb5_ETHUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +0.91%，7d -3.82%，4h RSI 46.07，24h 成交额 $458.5M。
- 交易失效条件：跌破 1579.1816 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | ETHUSDT | 1,656.19 | +0.91% | $458.5M | 0.00% | 0.00 pts | 2026-11-30T12:05:47+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ethereum | 1,653.12 | +1.04% | $8.72B | 0.19% | 0.13 pts | 2026-11-30T12:04:52.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-30T12:05:47+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1,656.19 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +0.91% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -3.82% | 判断短线趋势是否延续 |
| 4h EMA20 | 1,664.81 | 判断短期趋势支撑 |
| 4h EMA50 | 1,689.84 | 判断中期趋势支撑 |
| 1d EMA20 | 1,800.50 | 判断日线趋势 |
| 1d EMA50 | 2,031.58 | 判断日线趋势 |
| 4h RSI14 | 46.07 | 判断是否过热/过弱 |
| 4h ATR14 | 27.1843 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 1,603.23 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1,755.22 | TP/压力参考 |
| 支撑位 | 1,603.23 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `1,603.23`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `1,606.44 - 1,622.26`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1,579.18`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1,746.44`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1,816.30`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-28T20:00+00:00 | 1,647.00 | 1,649.96 | 1,637.82 | 1,647.40 | $27.3M | 128570 |
| 2026-11-29T00:00+00:00 | 1,647.39 | 1,648.69 | 1,637.80 | 1,643.49 | $17.6M | 92138 |
| 2026-11-29T04:00+00:00 | 1,643.49 | 1,656.09 | 1,641.48 | 1,648.62 | $27.6M | 130657 |
| 2026-11-29T08:00+00:00 | 1,648.61 | 1,648.61 | 1,603.23 | 1,638.34 | $103.8M | 458921 |
| 2026-11-29T12:00+00:00 | 1,638.34 | 1,668.03 | 1,624.81 | 1,659.98 | $103.1M | 455343 |
| 2026-11-29T16:00+00:00 | 1,659.99 | 1,681.43 | 1,652.16 | 1,668.88 | $51.6M | 234771 |
| 2026-11-29T20:00+00:00 | 1,668.88 | 1,671.14 | 1,620.00 | 1,656.21 | $86.2M | 387154 |
| 2026-11-30T00:00+00:00 | 1,656.20 | 1,684.31 | 1,643.35 | 1,675.26 | $93.9M | 405351 |
| 2026-11-30T04:00+00:00 | 1,675.27 | 1,691.27 | 1,659.50 | 1,664.48 | $64.8M | 274622 |
| 2026-11-30T08:00+00:00 | 1,664.47 | 1,668.50 | 1,647.79 | 1,656.19 | $57.1M | 310808 |

### 5. SOL `SOLUSDT`

![SOLUSDT evidence chart](charts/298df202edb5_SOLUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +0.70%，7d -1.65%，4h RSI 44.52，24h 成交额 $137.4M。
- 交易失效条件：跌破 68.0832 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | SOLUSDT | 71.0400 | +0.70% | $137.4M | 0.00% | 0.00 pts | 2026-11-30T12:05:47+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | solana | 70.9200 | +0.77% | $2.12B | 0.17% | 0.08 pts | 2026-11-30T12:04:52.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-30T12:05:47+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 71.0400 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +0.70% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -1.65% | 判断短线趋势是否延续 |
| 4h EMA20 | 71.3118 | 判断短期趋势支撑 |
| 4h EMA50 | 71.4723 | 判断中期趋势支撑 |
| 1d EMA20 | 75.1703 | 判断日线趋势 |
| 1d EMA50 | 85.1498 | 判断日线趋势 |
| 4h RSI14 | 44.52 | 判断是否过热/过弱 |
| 4h ATR14 | 1.2257 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 69.1200 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 73.9300 | TP/压力参考 |
| 支撑位 | 69.1200 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `69.1200`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `69.2582 - 69.9780`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `68.0832`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `73.5603`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `76.5028`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-28T20:00+00:00 | 70.5600 | 70.7500 | 70.0700 | 70.5300 | $12.3M | 35449 |
| 2026-11-29T00:00+00:00 | 70.5300 | 70.7600 | 70.1200 | 70.3600 | $13.4M | 37863 |
| 2026-11-29T04:00+00:00 | 70.3700 | 71.2200 | 70.2500 | 70.7400 | $17.5M | 43372 |
| 2026-11-29T08:00+00:00 | 70.7300 | 70.9000 | 69.1200 | 70.5000 | $34.7M | 108918 |
| 2026-11-29T12:00+00:00 | 70.5000 | 72.3100 | 70.1700 | 72.0800 | $29.7M | 104303 |
| 2026-11-29T16:00+00:00 | 72.0700 | 72.8900 | 71.6700 | 72.2700 | $26.4M | 66972 |
| 2026-11-29T20:00+00:00 | 72.2700 | 72.3900 | 69.7400 | 71.3900 | $26.4M | 103083 |
| 2026-11-30T00:00+00:00 | 71.3900 | 72.3400 | 70.7700 | 72.0000 | $20.4M | 84752 |
| 2026-11-30T04:00+00:00 | 72.0100 | 72.3400 | 71.5100 | 71.7500 | $12.5M | 48452 |
| 2026-11-30T08:00+00:00 | 71.7500 | 71.9600 | 70.9800 | 71.0400 | $21.6M | 66737 |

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
    "price": 763.2,
    "score": 26.10045641806797,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 762.3613455202951,
    "entry_high": 765.4896,
    "stop_loss": 679.75835,
    "take_profit_1": 932.2597182804429,
    "take_profit_2": 1016.4268410405906,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 5.586,
    "pct_3d": 0.14302397291729996,
    "pct_7d": -3.0290709493799417,
    "quote_volume_24h": 136409055.51524,
    "trades_24h": 548138,
    "high_low_range_24h": 10.556999367844355,
    "rsi_1h": 64.77044082677895,
    "rsi_4h": 55.01988071570578,
    "ema20_4h": 743.4171128923538,
    "ema50_4h": 760.8396661879193,
    "ema20_1d": 855.5613617817469,
    "ema50_1d": 999.880801726377,
    "atr_4h": 25.34214285714284,
    "macd_hist_4h": 5.87275212396752,
    "volume_ratio_24h": 0.8777651217797131,
    "support_level": 760.8396661879193,
    "recent_low_4h_18": 690.11,
    "recent_high_4h_36": 789.0,
    "distance_to_support_pct": 0.3102274916746639,
    "binance_trade_url": "https://www.binance.com/en/trade/ZEC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ZEC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ZEC",
    "invalidation": "跌破 679.75835 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-24T12:00+00:00",
        "open": 742.72,
        "high": 745.58,
        "low": 708.63,
        "close": 712.61,
        "quote_volume": 38437580.36566,
        "trades": 141587
      },
      {
        "open_time_utc": "2026-11-24T16:00+00:00",
        "open": 712.65,
        "high": 728.79,
        "low": 704.88,
        "close": 720.22,
        "quote_volume": 19579007.42963,
        "trades": 89269
      },
      {
        "open_time_utc": "2026-11-24T20:00+00:00",
        "open": 720.22,
        "high": 745.33,
        "low": 715.0,
        "close": 739.77,
        "quote_volume": 13791923.24946,
        "trades": 107261
      },
      {
        "open_time_utc": "2026-11-25T00:00+00:00",
        "open": 739.8,
        "high": 739.89,
        "low": 724.27,
        "close": 732.4,
        "quote_volume": 11115297.96678,
        "trades": 68709
      },
      {
        "open_time_utc": "2026-11-25T04:00+00:00",
        "open": 732.34,
        "high": 744.43,
        "low": 720.25,
        "close": 729.91,
        "quote_volume": 12591575.03338,
        "trades": 55396
      },
      {
        "open_time_utc": "2026-11-25T08:00+00:00",
        "open": 730.01,
        "high": 737.97,
        "low": 717.31,
        "close": 719.81,
        "quote_volume": 12443280.14498,
        "trades": 49897
      },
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
      }
    ],
    "risks": [
      "日线趋势未完全确认",
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "7d 趋势未确认",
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
        "price_usd": 763.2,
        "pct_24h": 5.586,
        "volume_24h": 136409055.51524,
        "last_updated": null,
        "fetched_at_utc": "2026-11-30T12:05:47+00:00",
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
              "row_index": 1,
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
              "row_index": 2,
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
        "price_usd": 760.24,
        "pct_24h": 5.84193,
        "volume_24h": 714509692.0,
        "last_updated": "2026-11-30T12:04:52.000Z",
        "fetched_at_utc": "2026-11-30T12:05:47+00:00",
        "price_diff_pct": 0.38784067085954355,
        "pct_24h_diff": 0.2559299999999993,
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
        "fetched_at_utc": "2026-11-30T12:05:47+00:00",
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
          "row_index": 1,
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
          "row_index": 2,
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
    "symbol": "BTCUSDT",
    "base_asset": "BTC",
    "price": 59384.77,
    "score": 15.924473667399056,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 58353.474,
    "entry_high": 58845.215000000004,
    "stop_loss": 57363.445,
    "take_profit_1": 61937.66545,
    "take_profit_2": 64415.172068,
    "risk_reward_1": 2.701126547911036,
    "risk_reward_2": 4.705744737335003,
    "pct_24h": 0.346,
    "pct_3d": -3.652475233228114,
    "pct_7d": -3.1696431701519034,
    "quote_volume_24h": 1143690205.5613453,
    "trades_24h": 4916580,
    "high_low_range_24h": 3.9181928728474036,
    "rsi_1h": 48.312640218496945,
    "rsi_4h": 43.533909274254235,
    "ema20_4h": 59888.539551545786,
    "ema50_4h": 60565.79798424983,
    "ema20_1d": 63981.82544297484,
    "ema50_1d": 70220.63478976658,
    "atr_4h": 868.8785714285726,
    "macd_hist_4h": 29.782931107651052,
    "volume_ratio_24h": 0.9464244881335702,
    "support_level": 58237.0,
    "recent_low_4h_18": 58237.0,
    "recent_high_4h_36": 62248.91,
    "distance_to_support_pct": 1.9708604495423776,
    "binance_trade_url": "https://www.binance.com/en/trade/BTC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BTC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BTC",
    "invalidation": "跌破 57363.445 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-24T12:00+00:00",
        "open": 60424.38,
        "high": 60687.53,
        "low": 59609.55,
        "close": 59721.61,
        "quote_volume": 256335184.1991423,
        "trades": 844947
      },
      {
        "open_time_utc": "2026-11-24T16:00+00:00",
        "open": 59721.61,
        "high": 60294.68,
        "low": 59260.0,
        "close": 59679.18,
        "quote_volume": 166840862.3256981,
        "trades": 622458
      },
      {
        "open_time_utc": "2026-11-24T20:00+00:00",
        "open": 59679.19,
        "high": 60106.0,
        "low": 59481.33,
        "close": 59832.0,
        "quote_volume": 97617563.5533505,
        "trades": 295775
      },
      {
        "open_time_utc": "2026-11-25T00:00+00:00",
        "open": 59832.0,
        "high": 59835.38,
        "low": 58952.48,
        "close": 59421.85,
        "quote_volume": 244049066.7384081,
        "trades": 1073916
      },
      {
        "open_time_utc": "2026-11-25T04:00+00:00",
        "open": 59421.85,
        "high": 59421.85,
        "low": 58633.12,
        "close": 58738.33,
        "quote_volume": 192342101.6780901,
        "trades": 808081
      },
      {
        "open_time_utc": "2026-11-25T08:00+00:00",
        "open": 58738.33,
        "high": 59489.63,
        "low": 58456.25,
        "close": 58640.34,
        "quote_volume": 288802247.0636703,
        "trades": 934985
      },
      {
        "open_time_utc": "2026-11-25T12:00+00:00",
        "open": 58640.34,
        "high": 58922.16,
        "low": 57300.38,
        "close": 58344.01,
        "quote_volume": 366522423.5061814,
        "trades": 1041367
      },
      {
        "open_time_utc": "2026-11-25T16:00+00:00",
        "open": 58344.01,
        "high": 60405.44,
        "low": 58103.21,
        "close": 59879.23,
        "quote_volume": 337746246.9583765,
        "trades": 1025029
      },
      {
        "open_time_utc": "2026-11-25T20:00+00:00",
        "open": 59879.23,
        "high": 60568.01,
        "low": 59795.23,
        "close": 60458.01,
        "quote_volume": 165699310.8784069,
        "trades": 487605
      },
      {
        "open_time_utc": "2026-11-26T00:00+00:00",
        "open": 60458.0,
        "high": 61622.38,
        "low": 60377.37,
        "close": 60779.98,
        "quote_volume": 248354375.816393,
        "trades": 1036362
      },
      {
        "open_time_utc": "2026-11-26T04:00+00:00",
        "open": 60779.98,
        "high": 61126.33,
        "low": 60380.01,
        "close": 60521.78,
        "quote_volume": 234757052.9871839,
        "trades": 666939
      },
      {
        "open_time_utc": "2026-11-26T08:00+00:00",
        "open": 60521.78,
        "high": 61070.01,
        "low": 60466.0,
        "close": 60714.01,
        "quote_volume": 167025269.295514,
        "trades": 723599
      },
      {
        "open_time_utc": "2026-11-26T12:00+00:00",
        "open": 60714.0,
        "high": 60989.07,
        "low": 59915.0,
        "close": 60618.79,
        "quote_volume": 161490821.8982387,
        "trades": 846153
      },
      {
        "open_time_utc": "2026-11-26T16:00+00:00",
        "open": 60618.8,
        "high": 60860.35,
        "low": 60348.04,
        "close": 60718.59,
        "quote_volume": 124310654.7212529,
        "trades": 589421
      },
      {
        "open_time_utc": "2026-11-26T20:00+00:00",
        "open": 60718.59,
        "high": 61006.0,
        "low": 60390.65,
        "close": 60577.18,
        "quote_volume": 65102380.616857,
        "trades": 307303
      },
      {
        "open_time_utc": "2026-11-27T00:00+00:00",
        "open": 60577.18,
        "high": 61881.03,
        "low": 60472.0,
        "close": 61411.0,
        "quote_volume": 226683648.1443403,
        "trades": 1042591
      },
      {
        "open_time_utc": "2026-11-27T04:00+00:00",
        "open": 61411.0,
        "high": 62025.0,
        "low": 61336.73,
        "close": 61673.45,
        "quote_volume": 182160545.9522251,
        "trades": 765586
      },
      {
        "open_time_utc": "2026-11-27T08:00+00:00",
        "open": 61672.09,
        "high": 62248.91,
        "low": 61415.65,
        "close": 61662.57,
        "quote_volume": 200930721.7507215,
        "trades": 541980
      },
      {
        "open_time_utc": "2026-11-27T12:00+00:00",
        "open": 61662.57,
        "high": 61707.41,
        "low": 58792.37,
        "close": 60116.98,
        "quote_volume": 412104629.7225102,
        "trades": 1512835
      },
      {
        "open_time_utc": "2026-11-27T16:00+00:00",
        "open": 60116.97,
        "high": 60559.62,
        "low": 59513.3,
        "close": 59910.33,
        "quote_volume": 164960018.6139569,
        "trades": 829834
      },
      {
        "open_time_utc": "2026-11-27T20:00+00:00",
        "open": 59910.33,
        "high": 59925.98,
        "low": 59580.0,
        "close": 59923.1,
        "quote_volume": 89459509.3480376,
        "trades": 314377
      },
      {
        "open_time_utc": "2026-11-28T00:00+00:00",
        "open": 59923.1,
        "high": 60266.01,
        "low": 59834.38,
        "close": 60029.2,
        "quote_volume": 78535091.0779766,
        "trades": 295475
      },
      {
        "open_time_utc": "2026-11-28T04:00+00:00",
        "open": 60029.2,
        "high": 60088.05,
        "low": 59188.34,
        "close": 59832.0,
        "quote_volume": 133031605.7084651,
        "trades": 632174
      },
      {
        "open_time_utc": "2026-11-28T08:00+00:00",
        "open": 59832.0,
        "high": 59861.78,
        "low": 59047.96,
        "close": 59238.3,
        "quote_volume": 114041441.3263526,
        "trades": 380083
      },
      {
        "open_time_utc": "2026-11-28T12:00+00:00",
        "open": 59238.3,
        "high": 59574.0,
        "low": 58934.56,
        "close": 59496.72,
        "quote_volume": 97446371.4537424,
        "trades": 502993
      },
      {
        "open_time_utc": "2026-11-28T16:00+00:00",
        "open": 59496.71,
        "high": 59711.08,
        "low": 59230.94,
        "close": 59342.67,
        "quote_volume": 60294499.8884464,
        "trades": 349392
      },
      {
        "open_time_utc": "2026-11-28T20:00+00:00",
        "open": 59342.66,
        "high": 59458.01,
        "low": 59162.85,
        "close": 59373.34,
        "quote_volume": 80450706.9339392,
        "trades": 270683
      },
      {
        "open_time_utc": "2026-11-29T00:00+00:00",
        "open": 59373.34,
        "high": 59433.56,
        "low": 59126.73,
        "close": 59293.03,
        "quote_volume": 40358133.173015,
        "trades": 220693
      },
      {
        "open_time_utc": "2026-11-29T04:00+00:00",
        "open": 59293.03,
        "high": 59647.05,
        "low": 59263.24,
        "close": 59381.12,
        "quote_volume": 112455868.7080625,
        "trades": 234540
      },
      {
        "open_time_utc": "2026-11-29T08:00+00:00",
        "open": 59381.11,
        "high": 59381.11,
        "low": 58237.0,
        "close": 59092.23,
        "quote_volume": 249940301.1282508,
        "trades": 811679
      },
      {
        "open_time_utc": "2026-11-29T12:00+00:00",
        "open": 59092.23,
        "high": 60189.81,
        "low": 58700.02,
        "close": 59984.3,
        "quote_volume": 267713965.6101459,
        "trades": 1012259
      },
      {
        "open_time_utc": "2026-11-29T16:00+00:00",
        "open": 59984.3,
        "high": 61000.0,
        "low": 59826.62,
        "close": 60459.82,
        "quote_volume": 136085992.3038669,
        "trades": 575718
      },
      {
        "open_time_utc": "2026-11-29T20:00+00:00",
        "open": 60459.83,
        "high": 60548.27,
        "low": 58764.06,
        "close": 60013.02,
        "quote_volume": 281010777.2016704,
        "trades": 1005565
      },
      {
        "open_time_utc": "2026-11-30T00:00+00:00",
        "open": 60013.02,
        "high": 60652.01,
        "low": 59644.06,
        "close": 60437.61,
        "quote_volume": 185214900.8153782,
        "trades": 991567
      },
      {
        "open_time_utc": "2026-11-30T04:00+00:00",
        "open": 60437.61,
        "high": 60638.54,
        "low": 59503.9,
        "close": 59702.45,
        "quote_volume": 113467610.6277931,
        "trades": 587195
      },
      {
        "open_time_utc": "2026-11-30T08:00+00:00",
        "open": 59702.44,
        "high": 59858.3,
        "low": 59247.0,
        "close": 59384.77,
        "quote_volume": 151179564.6919524,
        "trades": 727523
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
        "provider_asset_id": "BTCUSDT",
        "provider_symbol": "BTCUSDT",
        "price_usd": 59384.77,
        "pct_24h": 0.346,
        "volume_24h": 1143690205.5613453,
        "last_updated": null,
        "fetched_at_utc": "2026-11-30T12:05:47+00:00",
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
        "price_usd": 59275.0,
        "pct_24h": 0.45016,
        "volume_24h": 24971292995.0,
        "last_updated": "2026-11-30T12:04:52.000Z",
        "fetched_at_utc": "2026-11-30T12:05:47+00:00",
        "price_diff_pct": 0.18484537365387926,
        "pct_24h_diff": 0.10416000000000003,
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
        "fetched_at_utc": "2026-11-30T12:05:47+00:00",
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
    "price": 552.22,
    "score": 15.156101251237441,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 541.56096,
    "entry_high": 545.4845,
    "stop_loss": 532.3728,
    "take_profit_1": 565.8225900000001,
    "take_profit_2": 588.4554936000002,
    "risk_reward_1": 2.0,
    "risk_reward_2": 4.029869568687875,
    "pct_24h": 0.729,
    "pct_3d": -2.0851803255434564,
    "pct_7d": -0.7708756356579305,
    "quote_volume_24h": 64117845.40197,
    "trades_24h": 456948,
    "high_low_range_24h": 3.286031611991258,
    "rsi_1h": 53.301007086907816,
    "rsi_4h": 46.23139702352378,
    "ema20_4h": 553.7452950411549,
    "ema50_4h": 557.784505962297,
    "ema20_1d": 587.3174080051224,
    "ema50_1d": 642.1048070829436,
    "atr_4h": 7.149285714285725,
    "macd_hist_4h": 0.2663996703683866,
    "volume_ratio_24h": 1.1071698242339518,
    "support_level": 540.48,
    "recent_low_4h_18": 540.48,
    "recent_high_4h_36": 568.3,
    "distance_to_support_pct": 2.172143280047356,
    "binance_trade_url": "https://www.binance.com/en/trade/BNB_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABNBUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BNB",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BNB",
    "invalidation": "跌破 532.3728 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-24T12:00+00:00",
        "open": 551.51,
        "high": 554.53,
        "low": 544.6,
        "close": 546.0,
        "quote_volume": 10741882.26291,
        "trades": 100267
      },
      {
        "open_time_utc": "2026-11-24T16:00+00:00",
        "open": 545.98,
        "high": 551.76,
        "low": 543.61,
        "close": 547.9,
        "quote_volume": 7990859.83774,
        "trades": 61031
      },
      {
        "open_time_utc": "2026-11-24T20:00+00:00",
        "open": 547.9,
        "high": 550.89,
        "low": 546.4,
        "close": 548.62,
        "quote_volume": 3829143.12111,
        "trades": 31390
      },
      {
        "open_time_utc": "2026-11-25T00:00+00:00",
        "open": 548.63,
        "high": 548.77,
        "low": 539.72,
        "close": 543.55,
        "quote_volume": 7974170.5265,
        "trades": 78004
      },
      {
        "open_time_utc": "2026-11-25T04:00+00:00",
        "open": 543.56,
        "high": 544.92,
        "low": 537.4,
        "close": 539.22,
        "quote_volume": 7348271.92359,
        "trades": 62871
      },
      {
        "open_time_utc": "2026-11-25T08:00+00:00",
        "open": 539.21,
        "high": 544.55,
        "low": 537.81,
        "close": 538.94,
        "quote_volume": 8387777.92934,
        "trades": 85598
      },
      {
        "open_time_utc": "2026-11-25T12:00+00:00",
        "open": 538.95,
        "high": 541.41,
        "low": 526.72,
        "close": 537.16,
        "quote_volume": 24749237.94621,
        "trades": 173554
      },
      {
        "open_time_utc": "2026-11-25T16:00+00:00",
        "open": 537.16,
        "high": 555.38,
        "low": 534.61,
        "close": 552.16,
        "quote_volume": 10968869.89111,
        "trades": 86416
      },
      {
        "open_time_utc": "2026-11-25T20:00+00:00",
        "open": 552.16,
        "high": 555.87,
        "low": 549.85,
        "close": 554.03,
        "quote_volume": 6123309.62699,
        "trades": 50094
      },
      {
        "open_time_utc": "2026-11-26T00:00+00:00",
        "open": 554.03,
        "high": 563.08,
        "low": 553.55,
        "close": 558.87,
        "quote_volume": 8467244.04788,
        "trades": 87513
      },
      {
        "open_time_utc": "2026-11-26T04:00+00:00",
        "open": 558.88,
        "high": 561.36,
        "low": 554.19,
        "close": 554.24,
        "quote_volume": 7996162.25242,
        "trades": 72089
      },
      {
        "open_time_utc": "2026-11-26T08:00+00:00",
        "open": 554.24,
        "high": 556.82,
        "low": 550.11,
        "close": 551.87,
        "quote_volume": 17456514.15196,
        "trades": 97463
      },
      {
        "open_time_utc": "2026-11-26T12:00+00:00",
        "open": 551.87,
        "high": 554.54,
        "low": 544.61,
        "close": 550.77,
        "quote_volume": 8561516.36655,
        "trades": 102130
      },
      {
        "open_time_utc": "2026-11-26T16:00+00:00",
        "open": 550.77,
        "high": 555.32,
        "low": 549.76,
        "close": 554.85,
        "quote_volume": 3971768.59477,
        "trades": 51214
      },
      {
        "open_time_utc": "2026-11-26T20:00+00:00",
        "open": 554.84,
        "high": 557.5,
        "low": 552.78,
        "close": 554.21,
        "quote_volume": 3288817.88609,
        "trades": 32637
      },
      {
        "open_time_utc": "2026-11-27T00:00+00:00",
        "open": 554.22,
        "high": 565.16,
        "low": 553.9,
        "close": 562.59,
        "quote_volume": 9565768.8212,
        "trades": 76288
      },
      {
        "open_time_utc": "2026-11-27T04:00+00:00",
        "open": 562.6,
        "high": 568.25,
        "low": 561.88,
        "close": 565.09,
        "quote_volume": 9646552.67908,
        "trades": 87184
      },
      {
        "open_time_utc": "2026-11-27T08:00+00:00",
        "open": 565.09,
        "high": 568.3,
        "low": 562.15,
        "close": 564.06,
        "quote_volume": 9186600.63916,
        "trades": 101519
      },
      {
        "open_time_utc": "2026-11-27T12:00+00:00",
        "open": 564.06,
        "high": 564.52,
        "low": 542.85,
        "close": 554.11,
        "quote_volume": 19964168.0355,
        "trades": 157582
      },
      {
        "open_time_utc": "2026-11-27T16:00+00:00",
        "open": 554.05,
        "high": 557.53,
        "low": 548.9,
        "close": 554.04,
        "quote_volume": 8807559.34979,
        "trades": 68930
      },
      {
        "open_time_utc": "2026-11-27T20:00+00:00",
        "open": 554.05,
        "high": 554.96,
        "low": 550.65,
        "close": 554.72,
        "quote_volume": 3637860.05101,
        "trades": 37369
      },
      {
        "open_time_utc": "2026-11-28T00:00+00:00",
        "open": 554.72,
        "high": 557.15,
        "low": 553.5,
        "close": 555.36,
        "quote_volume": 3688632.34576,
        "trades": 34884
      },
      {
        "open_time_utc": "2026-11-28T04:00+00:00",
        "open": 555.37,
        "high": 556.09,
        "low": 547.92,
        "close": 552.14,
        "quote_volume": 11409650.81895,
        "trades": 95358
      },
      {
        "open_time_utc": "2026-11-28T08:00+00:00",
        "open": 552.15,
        "high": 552.5,
        "low": 548.01,
        "close": 549.54,
        "quote_volume": 6448074.59373,
        "trades": 69521
      },
      {
        "open_time_utc": "2026-11-28T12:00+00:00",
        "open": 549.53,
        "high": 553.42,
        "low": 548.28,
        "close": 552.49,
        "quote_volume": 8132219.5822,
        "trades": 65522
      },
      {
        "open_time_utc": "2026-11-28T16:00+00:00",
        "open": 552.49,
        "high": 554.3,
        "low": 550.42,
        "close": 550.47,
        "quote_volume": 4983713.64694,
        "trades": 49439
      },
      {
        "open_time_utc": "2026-11-28T20:00+00:00",
        "open": 550.48,
        "high": 552.9,
        "low": 549.51,
        "close": 552.27,
        "quote_volume": 4940766.7224,
        "trades": 32414
      },
      {
        "open_time_utc": "2026-11-29T00:00+00:00",
        "open": 552.28,
        "high": 553.1,
        "low": 549.77,
        "close": 550.88,
        "quote_volume": 6433885.87799,
        "trades": 31296
      },
      {
        "open_time_utc": "2026-11-29T04:00+00:00",
        "open": 550.89,
        "high": 553.35,
        "low": 550.29,
        "close": 551.08,
        "quote_volume": 4471794.78333,
        "trades": 29320
      },
      {
        "open_time_utc": "2026-11-29T08:00+00:00",
        "open": 551.08,
        "high": 551.28,
        "low": 540.48,
        "close": 547.7,
        "quote_volume": 12310666.07132,
        "trades": 108172
      },
      {
        "open_time_utc": "2026-11-29T12:00+00:00",
        "open": 547.7,
        "high": 556.36,
        "low": 544.73,
        "close": 552.45,
        "quote_volume": 16089273.91893,
        "trades": 86546
      },
      {
        "open_time_utc": "2026-11-29T16:00+00:00",
        "open": 552.45,
        "high": 562.63,
        "low": 551.09,
        "close": 558.22,
        "quote_volume": 11396753.9017,
        "trades": 87641
      },
      {
        "open_time_utc": "2026-11-29T20:00+00:00",
        "open": 558.23,
        "high": 559.26,
        "low": 545.63,
        "close": 555.1,
        "quote_volume": 10308853.75134,
        "trades": 81178
      },
      {
        "open_time_utc": "2026-11-30T00:00+00:00",
        "open": 555.11,
        "high": 561.25,
        "low": 551.52,
        "close": 558.89,
        "quote_volume": 6748147.04702,
        "trades": 49852
      },
      {
        "open_time_utc": "2026-11-30T04:00+00:00",
        "open": 558.9,
        "high": 559.46,
        "low": 552.84,
        "close": 555.14,
        "quote_volume": 8007301.81171,
        "trades": 60826
      },
      {
        "open_time_utc": "2026-11-30T08:00+00:00",
        "open": 555.14,
        "high": 555.84,
        "low": 551.16,
        "close": 552.22,
        "quote_volume": 11580273.24993,
        "trades": 90037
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
        "provider_asset_id": "BNBUSDT",
        "provider_symbol": "BNBUSDT",
        "price_usd": 552.22,
        "pct_24h": 0.729,
        "volume_24h": 64117845.40197,
        "last_updated": null,
        "fetched_at_utc": "2026-11-30T12:05:47+00:00",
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
        "price_usd": 551.11,
        "pct_24h": 0.78639,
        "volume_24h": 618315784.0,
        "last_updated": "2026-11-30T12:04:52.000Z",
        "fetched_at_utc": "2026-11-30T12:05:47+00:00",
        "price_diff_pct": 0.20100684509797065,
        "pct_24h_diff": 0.05739000000000005,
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
        "fetched_at_utc": "2026-11-30T12:05:47+00:00",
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
    "price": 1656.19,
    "score": 14.671991679347357,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 1606.4364600000001,
    "entry_high": 1622.259,
    "stop_loss": 1579.18155,
    "take_profit_1": 1746.4439,
    "take_profit_2": 1816.301656,
    "risk_reward_1": 3.7563411778020885,
    "risk_reward_2": 5.742845142691088,
    "pct_24h": 0.912,
    "pct_3d": -3.992881448289043,
    "pct_7d": -3.8200433224736763,
    "quote_volume_24h": 458524665.309845,
    "trades_24h": 2073030,
    "high_low_range_24h": 4.399382716049383,
    "rsi_1h": 55.839860748476966,
    "rsi_4h": 46.07434705976609,
    "ema20_4h": 1664.8068187765768,
    "ema50_4h": 1689.8427377089513,
    "ema20_1d": 1800.4992392952056,
    "ema50_1d": 2031.583173741898,
    "atr_4h": 27.184285714285725,
    "macd_hist_4h": 2.1317785212744162,
    "volume_ratio_24h": 0.8623365924276934,
    "support_level": 1603.23,
    "recent_low_4h_18": 1603.23,
    "recent_high_4h_36": 1755.22,
    "distance_to_support_pct": 3.3033313997367753,
    "binance_trade_url": "https://www.binance.com/en/trade/ETH_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ETH",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ETH",
    "invalidation": "跌破 1579.1816 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-24T12:00+00:00",
        "open": 1702.63,
        "high": 1708.16,
        "low": 1667.56,
        "close": 1677.73,
        "quote_volume": 136930706.638767,
        "trades": 682216
      },
      {
        "open_time_utc": "2026-11-24T16:00+00:00",
        "open": 1677.73,
        "high": 1689.43,
        "low": 1664.18,
        "close": 1673.7,
        "quote_volume": 84225833.867402,
        "trades": 493171
      },
      {
        "open_time_utc": "2026-11-24T20:00+00:00",
        "open": 1673.71,
        "high": 1688.55,
        "low": 1667.01,
        "close": 1680.11,
        "quote_volume": 44554561.518477,
        "trades": 248646
      },
      {
        "open_time_utc": "2026-11-25T00:00+00:00",
        "open": 1680.1,
        "high": 1680.11,
        "low": 1649.1,
        "close": 1664.44,
        "quote_volume": 61202558.791326,
        "trades": 388451
      },
      {
        "open_time_utc": "2026-11-25T04:00+00:00",
        "open": 1664.43,
        "high": 1667.19,
        "low": 1633.11,
        "close": 1640.95,
        "quote_volume": 86625029.727773,
        "trades": 387518
      },
      {
        "open_time_utc": "2026-11-25T08:00+00:00",
        "open": 1640.95,
        "high": 1656.8,
        "low": 1634.81,
        "close": 1638.83,
        "quote_volume": 59321940.265922,
        "trades": 326440
      },
      {
        "open_time_utc": "2026-11-25T12:00+00:00",
        "open": 1638.83,
        "high": 1671.62,
        "low": 1608.86,
        "close": 1648.6,
        "quote_volume": 206939109.22566,
        "trades": 816300
      },
      {
        "open_time_utc": "2026-11-25T16:00+00:00",
        "open": 1648.59,
        "high": 1698.72,
        "low": 1630.0,
        "close": 1684.34,
        "quote_volume": 179674405.722638,
        "trades": 615459
      },
      {
        "open_time_utc": "2026-11-25T20:00+00:00",
        "open": 1684.35,
        "high": 1696.92,
        "low": 1679.04,
        "close": 1692.65,
        "quote_volume": 75117974.67955,
        "trades": 289184
      },
      {
        "open_time_utc": "2026-11-26T00:00+00:00",
        "open": 1692.65,
        "high": 1730.0,
        "low": 1690.48,
        "close": 1697.83,
        "quote_volume": 89402123.661986,
        "trades": 399591
      },
      {
        "open_time_utc": "2026-11-26T04:00+00:00",
        "open": 1697.82,
        "high": 1707.08,
        "low": 1682.51,
        "close": 1689.76,
        "quote_volume": 62652475.766518,
        "trades": 243067
      },
      {
        "open_time_utc": "2026-11-26T08:00+00:00",
        "open": 1689.76,
        "high": 1706.06,
        "low": 1687.4,
        "close": 1700.36,
        "quote_volume": 50110706.097131,
        "trades": 249254
      },
      {
        "open_time_utc": "2026-11-26T12:00+00:00",
        "open": 1700.35,
        "high": 1711.68,
        "low": 1667.94,
        "close": 1692.54,
        "quote_volume": 73845654.869793,
        "trades": 374376
      },
      {
        "open_time_utc": "2026-11-26T16:00+00:00",
        "open": 1692.55,
        "high": 1708.72,
        "low": 1683.37,
        "close": 1704.58,
        "quote_volume": 49449911.651378,
        "trades": 243815
      },
      {
        "open_time_utc": "2026-11-26T20:00+00:00",
        "open": 1704.57,
        "high": 1710.38,
        "low": 1683.88,
        "close": 1689.85,
        "quote_volume": 46919572.863635,
        "trades": 176644
      },
      {
        "open_time_utc": "2026-11-27T00:00+00:00",
        "open": 1689.85,
        "high": 1739.02,
        "low": 1687.43,
        "close": 1728.64,
        "quote_volume": 93115950.091607,
        "trades": 432392
      },
      {
        "open_time_utc": "2026-11-27T04:00+00:00",
        "open": 1728.64,
        "high": 1755.22,
        "low": 1725.75,
        "close": 1735.44,
        "quote_volume": 88771931.112196,
        "trades": 343857
      },
      {
        "open_time_utc": "2026-11-27T08:00+00:00",
        "open": 1735.43,
        "high": 1744.0,
        "low": 1717.54,
        "close": 1724.04,
        "quote_volume": 87272865.892032,
        "trades": 258474
      },
      {
        "open_time_utc": "2026-11-27T12:00+00:00",
        "open": 1724.03,
        "high": 1728.59,
        "low": 1634.03,
        "close": 1672.46,
        "quote_volume": 199095405.596653,
        "trades": 780639
      },
      {
        "open_time_utc": "2026-11-27T16:00+00:00",
        "open": 1672.46,
        "high": 1687.6,
        "low": 1656.77,
        "close": 1671.26,
        "quote_volume": 66087758.453823,
        "trades": 339600
      },
      {
        "open_time_utc": "2026-11-27T20:00+00:00",
        "open": 1671.26,
        "high": 1671.4,
        "low": 1653.96,
        "close": 1662.48,
        "quote_volume": 59383394.997957,
        "trades": 153755
      },
      {
        "open_time_utc": "2026-11-28T00:00+00:00",
        "open": 1662.48,
        "high": 1672.8,
        "low": 1659.76,
        "close": 1665.99,
        "quote_volume": 41768814.402947,
        "trades": 145250
      },
      {
        "open_time_utc": "2026-11-28T04:00+00:00",
        "open": 1665.98,
        "high": 1667.84,
        "low": 1640.0,
        "close": 1657.87,
        "quote_volume": 64172500.363149,
        "trades": 287539
      },
      {
        "open_time_utc": "2026-11-28T08:00+00:00",
        "open": 1657.92,
        "high": 1659.19,
        "low": 1640.91,
        "close": 1648.54,
        "quote_volume": 71015646.929525,
        "trades": 273282
      },
      {
        "open_time_utc": "2026-11-28T12:00+00:00",
        "open": 1648.53,
        "high": 1654.52,
        "low": 1634.62,
        "close": 1650.94,
        "quote_volume": 53274811.717488,
        "trades": 286481
      },
      {
        "open_time_utc": "2026-11-28T16:00+00:00",
        "open": 1650.92,
        "high": 1657.25,
        "low": 1642.79,
        "close": 1647.01,
        "quote_volume": 47597936.721886,
        "trades": 204013
      },
      {
        "open_time_utc": "2026-11-28T20:00+00:00",
        "open": 1647.0,
        "high": 1649.96,
        "low": 1637.82,
        "close": 1647.4,
        "quote_volume": 27337503.919663,
        "trades": 128570
      },
      {
        "open_time_utc": "2026-11-29T00:00+00:00",
        "open": 1647.39,
        "high": 1648.69,
        "low": 1637.8,
        "close": 1643.49,
        "quote_volume": 17603976.514212,
        "trades": 92138
      },
      {
        "open_time_utc": "2026-11-29T04:00+00:00",
        "open": 1643.49,
        "high": 1656.09,
        "low": 1641.48,
        "close": 1648.62,
        "quote_volume": 27555781.766642,
        "trades": 130657
      },
      {
        "open_time_utc": "2026-11-29T08:00+00:00",
        "open": 1648.61,
        "high": 1648.61,
        "low": 1603.23,
        "close": 1638.34,
        "quote_volume": 103761908.644989,
        "trades": 458921
      },
      {
        "open_time_utc": "2026-11-29T12:00+00:00",
        "open": 1638.34,
        "high": 1668.03,
        "low": 1624.81,
        "close": 1659.98,
        "quote_volume": 103105347.604476,
        "trades": 455343
      },
      {
        "open_time_utc": "2026-11-29T16:00+00:00",
        "open": 1659.99,
        "high": 1681.43,
        "low": 1652.16,
        "close": 1668.88,
        "quote_volume": 51596622.517821,
        "trades": 234771
      },
      {
        "open_time_utc": "2026-11-29T20:00+00:00",
        "open": 1668.88,
        "high": 1671.14,
        "low": 1620.0,
        "close": 1656.21,
        "quote_volume": 86185777.693739,
        "trades": 387154
      },
      {
        "open_time_utc": "2026-11-30T00:00+00:00",
        "open": 1656.2,
        "high": 1684.31,
        "low": 1643.35,
        "close": 1675.26,
        "quote_volume": 93878805.009116,
        "trades": 405351
      },
      {
        "open_time_utc": "2026-11-30T04:00+00:00",
        "open": 1675.27,
        "high": 1691.27,
        "low": 1659.5,
        "close": 1664.48,
        "quote_volume": 64828310.039742,
        "trades": 274622
      },
      {
        "open_time_utc": "2026-11-30T08:00+00:00",
        "open": 1664.47,
        "high": 1668.5,
        "low": 1647.79,
        "close": 1656.19,
        "quote_volume": 57075486.106494,
        "trades": 310808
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
        "price_usd": 1656.19,
        "pct_24h": 0.912,
        "volume_24h": 458524665.309845,
        "last_updated": null,
        "fetched_at_utc": "2026-11-30T12:05:47+00:00",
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
        "price_usd": 1653.12,
        "pct_24h": 1.03993,
        "volume_24h": 8717999760.0,
        "last_updated": "2026-11-30T12:04:52.000Z",
        "fetched_at_utc": "2026-11-30T12:05:47+00:00",
        "price_diff_pct": 0.18536520568293274,
        "pct_24h_diff": 0.12793,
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
        "fetched_at_utc": "2026-11-30T12:05:47+00:00",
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
    "symbol": "SOLUSDT",
    "base_asset": "SOL",
    "price": 71.04,
    "score": 13.013979822882884,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 69.25824,
    "entry_high": 69.97800000000001,
    "stop_loss": 68.0832,
    "take_profit_1": 73.56035,
    "take_profit_2": 76.502764,
    "risk_reward_1": 2.568361869022487,
    "risk_reward_2": 4.48534386156933,
    "pct_24h": 0.696,
    "pct_3d": -2.9242962558076013,
    "pct_7d": -1.6475148830125907,
    "quote_volume_24h": 137404436.09134,
    "trades_24h": 475828,
    "high_low_range_24h": 4.516776598795524,
    "rsi_1h": 53.08370044052866,
    "rsi_4h": 44.5161290322581,
    "ema20_4h": 71.31180821075846,
    "ema50_4h": 71.4723496009874,
    "ema20_1d": 75.1703126398875,
    "ema50_1d": 85.1497524181046,
    "atr_4h": 1.2257142857142875,
    "macd_hist_4h": 0.01662345551039647,
    "volume_ratio_24h": 0.7574172632983769,
    "support_level": 69.12,
    "recent_low_4h_18": 69.12,
    "recent_high_4h_36": 73.93,
    "distance_to_support_pct": 2.77777777777779,
    "binance_trade_url": "https://www.binance.com/en/trade/SOL_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ASOLUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=SOL",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=SOL",
    "invalidation": "跌破 68.0832 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-24T12:00+00:00",
        "open": 70.9,
        "high": 70.98,
        "low": 68.58,
        "close": 69.05,
        "quote_volume": 55291008.44052,
        "trades": 208137
      },
      {
        "open_time_utc": "2026-11-24T16:00+00:00",
        "open": 69.06,
        "high": 69.85,
        "low": 68.57,
        "close": 69.01,
        "quote_volume": 22100692.88052,
        "trades": 105516
      },
      {
        "open_time_utc": "2026-11-24T20:00+00:00",
        "open": 69.02,
        "high": 70.11,
        "low": 68.9,
        "close": 69.69,
        "quote_volume": 13298006.35225,
        "trades": 60873
      },
      {
        "open_time_utc": "2026-11-25T00:00+00:00",
        "open": 69.69,
        "high": 69.91,
        "low": 68.5,
        "close": 69.34,
        "quote_volume": 38211681.06051,
        "trades": 112797
      },
      {
        "open_time_utc": "2026-11-25T04:00+00:00",
        "open": 69.33,
        "high": 69.43,
        "low": 67.72,
        "close": 67.81,
        "quote_volume": 36493104.24611,
        "trades": 100444
      },
      {
        "open_time_utc": "2026-11-25T08:00+00:00",
        "open": 67.82,
        "high": 68.51,
        "low": 67.29,
        "close": 67.55,
        "quote_volume": 25344961.06527,
        "trades": 109789
      },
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
        "price_usd": 71.04,
        "pct_24h": 0.696,
        "volume_24h": 137404436.09134,
        "last_updated": null,
        "fetched_at_utc": "2026-11-30T12:05:47+00:00",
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
        "price_usd": 70.92,
        "pct_24h": 0.77414,
        "volume_24h": 2122524918.0,
        "last_updated": "2026-11-30T12:04:52.000Z",
        "fetched_at_utc": "2026-11-30T12:05:47+00:00",
        "price_diff_pct": 0.1689189189189253,
        "pct_24h_diff": 0.0781400000000001,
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
        "fetched_at_utc": "2026-11-30T12:05:47+00:00",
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
