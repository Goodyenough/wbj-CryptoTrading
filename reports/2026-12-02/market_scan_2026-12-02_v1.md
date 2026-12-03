---
created: 2026-12-02 20:06:04 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: 6a4574bbc1de
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-12-02 20:06:04 CST
- Run ID：`20261202_120503_188a2b3b`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：6a4574bbc1de
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-12-02T12:05:09.164000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-0.22676828453002118; ETH 7d=-0.9874353464951691.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ripple&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- PEPEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/search?query=PEPE: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- WLFIUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=world-liberty-financial&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- TRUMPUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=official-trump&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `BNB` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 561.42 - 566.12 | 536.33 | 618.66 | 646.10 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 2 | `ZEC` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 800.21 - 810.52 | 701.17 | 1,013.75 | 1,117.94 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 3 | `SOL` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 72.4699 - 72.7777 | 68.6939 | 80.4835 | 84.4134 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 4 | `NEAR` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 3.1150 - 3.1374 | 2.8289 | 3.7207 | 4.0180 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 5 | `ETH` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 1,677.89 - 1,686.75 | 1,593.94 | 1,859.07 | 1,947.45 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `BNB` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.18% | 0.05 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `ZEC` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 0.13% | 0.06 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `SOL` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.12% | 0.04 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `NEAR` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.06% | 0.04 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `ETH` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.13% | 0.05 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. BNB `BNBUSDT`

![BNBUSDT evidence chart](charts/6a4574bbc1de_BNBUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +0.05%，7d +4.60%，4h RSI 56.28，24h 成交额 $81.4M。
- 交易失效条件：跌破 536.3325 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/BNB_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ABNBUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=BNB)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=BNB)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | BNBUSDT | 565.26 | +0.05% | $81.4M | 0.00% | 0.00 pts | 2026-12-02T12:05:33+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | binancecoin | 564.26 | -0.00% | $797.2M | 0.18% | 0.05 pts | 2026-12-02T12:04:55.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-12-02T12:05:33+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 565.26 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +0.05% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +4.60% | 判断短线趋势是否延续 |
| 4h EMA20 | 560.30 | 判断短期趋势支撑 |
| 4h EMA50 | 559.09 | 判断中期趋势支撑 |
| 1d EMA20 | 582.47 | 判断日线趋势 |
| 1d EMA50 | 635.82 | 判断日线趋势 |
| 4h RSI14 | 56.28 | 判断是否过热/过弱 |
| 4h ATR14 | 8.3143 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 544.50 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 574.35 | TP/压力参考 |
| 支撑位 | 560.30 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `560.30`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `561.42 - 566.12`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `536.33`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `618.66`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `646.10`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-30T20:00+00:00 | 546.19 | 556.15 | 544.50 | 554.72 | $14.0M | 62694 |
| 2026-12-01T00:00+00:00 | 554.72 | 566.17 | 552.57 | 565.90 | $13.1M | 95570 |
| 2026-12-01T04:00+00:00 | 565.91 | 566.11 | 559.74 | 563.17 | $10.5M | 73748 |
| 2026-12-01T08:00+00:00 | 563.17 | 568.82 | 561.62 | 564.72 | $16.2M | 126289 |
| 2026-12-01T12:00+00:00 | 564.72 | 565.99 | 557.02 | 563.11 | $11.2M | 112241 |
| 2026-12-01T16:00+00:00 | 563.10 | 565.35 | 560.01 | 562.69 | $6.9M | 57520 |
| 2026-12-01T20:00+00:00 | 562.70 | 572.94 | 561.93 | 565.92 | $31.6M | 149225 |
| 2026-12-02T00:00+00:00 | 565.92 | 569.08 | 562.86 | 565.47 | $13.6M | 82415 |
| 2026-12-02T04:00+00:00 | 565.47 | 569.84 | 564.77 | 569.50 | $6.9M | 69061 |
| 2026-12-02T08:00+00:00 | 569.50 | 574.35 | 562.63 | 565.26 | $11.2M | 102156 |

### 2. ZEC `ZECUSDT`

![ZECUSDT evidence chart](charts/6a4574bbc1de_ZECUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -4.29%，7d +12.92%，4h RSI 58.96，24h 成交额 $140.9M。
- 交易失效条件：跌破 701.17225 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/ZEC_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=ZEC)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=ZEC)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | ZECUSDT | 808.10 | -4.29% | $140.9M | 0.00% | 0.00 pts | 2026-12-02T12:05:33+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_OK | CONFIRMED | no | zcash | 807.06 | -4.23% | $715.3M | 0.13% | 0.06 pts | 2026-12-02T12:04:55.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-12-02T12:05:33+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 808.10 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -4.29% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +12.92% | 判断短线趋势是否延续 |
| 4h EMA20 | 798.61 | 判断短期趋势支撑 |
| 4h EMA50 | 784.07 | 判断中期趋势支撑 |
| 1d EMA20 | 851.85 | 判断日线趋势 |
| 1d EMA50 | 987.21 | 判断日线趋势 |
| 4h RSI14 | 58.96 | 判断是否过热/过弱 |
| 4h ATR14 | 35.5643 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 711.85 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 883.48 | TP/压力参考 |
| 支撑位 | 798.61 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `798.61`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `800.21 - 810.52`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `701.17`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1,013.75`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1,117.94`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-30T20:00+00:00 | 763.99 | 849.85 | 761.39 | 844.36 | $56.9M | 157742 |
| 2026-12-01T00:00+00:00 | 844.47 | 867.66 | 820.72 | 850.00 | $30.8M | 109504 |
| 2026-12-01T04:00+00:00 | 850.12 | 851.06 | 836.13 | 846.95 | $21.4M | 124862 |
| 2026-12-01T08:00+00:00 | 846.95 | 853.69 | 835.51 | 842.33 | $22.8M | 113928 |
| 2026-12-01T12:00+00:00 | 842.32 | 866.80 | 832.00 | 847.05 | $34.8M | 167057 |
| 2026-12-01T16:00+00:00 | 847.04 | 883.48 | 841.01 | 865.69 | $34.8M | 140477 |
| 2026-12-01T20:00+00:00 | 865.67 | 874.78 | 822.32 | 826.75 | $20.4M | 92872 |
| 2026-12-02T00:00+00:00 | 826.84 | 830.13 | 789.51 | 797.19 | $23.0M | 92467 |
| 2026-12-02T04:00+00:00 | 797.17 | 808.94 | 793.81 | 804.01 | $13.0M | 78492 |
| 2026-12-02T08:00+00:00 | 803.96 | 816.61 | 794.36 | 808.10 | $15.0M | 75215 |

### 3. SOL `SOLUSDT`

![SOLUSDT evidence chart](charts/6a4574bbc1de_SOLUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -1.48%，7d +6.86%，4h RSI 53.19，24h 成交额 $133.1M。
- 交易失效条件：跌破 68.6939 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/SOL_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ASOLUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=SOL)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=SOL)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | SOLUSDT | 72.5600 | -1.48% | $133.1M | 0.00% | 0.00 pts | 2026-12-02T12:05:33+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | solana | 72.4700 | -1.51% | $2.21B | 0.12% | 0.04 pts | 2026-12-02T12:04:55.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-12-02T12:05:33+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 72.5600 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -1.48% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +6.86% | 判断短线趋势是否延续 |
| 4h EMA20 | 72.3252 | 判断短期趋势支撑 |
| 4h EMA50 | 71.8852 | 判断中期趋势支撑 |
| 1d EMA20 | 74.6910 | 判断日线趋势 |
| 1d EMA50 | 84.1797 | 判断日线趋势 |
| 4h RSI14 | 53.19 | 判断是否过热/过弱 |
| 4h ATR14 | 1.3721 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 69.7400 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 74.2500 | TP/压力参考 |
| 支撑位 | 72.3252 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `72.3252`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `72.4699 - 72.7777`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `68.6939`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `80.4835`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `84.4134`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-30T20:00+00:00 | 70.3300 | 72.8600 | 70.2000 | 72.5700 | $32.0M | 115931 |
| 2026-12-01T00:00+00:00 | 72.5700 | 74.0900 | 71.9600 | 73.9300 | $36.8M | 147340 |
| 2026-12-01T04:00+00:00 | 73.9300 | 73.9600 | 72.9100 | 73.1900 | $21.6M | 68695 |
| 2026-12-01T08:00+00:00 | 73.1800 | 73.9600 | 72.9800 | 73.6300 | $20.7M | 62382 |
| 2026-12-01T12:00+00:00 | 73.6300 | 74.2500 | 72.6100 | 73.4500 | $32.7M | 126980 |
| 2026-12-01T16:00+00:00 | 73.4400 | 73.9900 | 72.9000 | 73.7100 | $22.4M | 67149 |
| 2026-12-01T20:00+00:00 | 73.7100 | 73.8800 | 72.1200 | 72.4900 | $18.7M | 62995 |
| 2026-12-02T00:00+00:00 | 72.4800 | 72.7300 | 71.9300 | 72.4500 | $17.3M | 64183 |
| 2026-12-02T04:00+00:00 | 72.4500 | 72.9600 | 72.1700 | 72.8100 | $21.5M | 56371 |
| 2026-12-02T08:00+00:00 | 72.8000 | 73.7500 | 72.2000 | 72.5600 | $20.4M | 67969 |

### 4. NEAR `NEARUSDT`

![NEARUSDT evidence chart](charts/6a4574bbc1de_NEARUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -4.28%，7d +11.44%，4h RSI 58.93，24h 成交额 $68.2M。
- 交易失效条件：跌破 2.82892 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/NEAR_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ANEARUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=NEAR)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=NEAR)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | NEARUSDT | 3.1280 | -4.28% | $68.2M | 0.00% | 0.00 pts | 2026-12-02T12:05:33+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | near | 3.1300 | -4.32% | $549.0M | 0.06% | 0.04 pts | 2026-12-02T12:04:55.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-12-02T12:05:33+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 3.1280 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -4.28% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +11.44% | 判断短线趋势是否延续 |
| 4h EMA20 | 3.1088 | 判断短期趋势支撑 |
| 4h EMA50 | 3.0645 | 判断中期趋势支撑 |
| 1d EMA20 | 3.1976 | 判断日线趋势 |
| 1d EMA50 | 3.5503 | 判断日线趋势 |
| 4h RSI14 | 58.93 | 判断是否过热/过弱 |
| 4h ATR14 | 0.11386 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 2.8720 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 3.3570 | TP/压力参考 |
| 支撑位 | 3.1088 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `3.1088`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `3.1150 - 3.1374`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `2.8289`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `3.7207`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `4.0180`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-30T20:00+00:00 | 2.9320 | 3.1420 | 2.9230 | 3.1410 | $15.2M | 66238 |
| 2026-12-01T00:00+00:00 | 3.1410 | 3.3240 | 3.0760 | 3.3220 | $19.1M | 87786 |
| 2026-12-01T04:00+00:00 | 3.3210 | 3.3460 | 3.2440 | 3.2770 | $8.1M | 39593 |
| 2026-12-01T08:00+00:00 | 3.2770 | 3.3210 | 3.2380 | 3.2710 | $8.2M | 35501 |
| 2026-12-01T12:00+00:00 | 3.2710 | 3.2860 | 3.1850 | 3.2430 | $13.5M | 57105 |
| 2026-12-01T16:00+00:00 | 3.2430 | 3.3570 | 3.2230 | 3.2700 | $16.9M | 58507 |
| 2026-12-01T20:00+00:00 | 3.2700 | 3.2980 | 3.1440 | 3.1500 | $10.4M | 39457 |
| 2026-12-02T00:00+00:00 | 3.1500 | 3.1570 | 3.0780 | 3.1040 | $9.6M | 47576 |
| 2026-12-02T04:00+00:00 | 3.1040 | 3.1510 | 3.0870 | 3.1150 | $7.4M | 30720 |
| 2026-12-02T08:00+00:00 | 3.1160 | 3.1580 | 3.0580 | 3.1280 | $10.4M | 40416 |

### 5. ETH `ETHUSDT`

![ETHUSDT evidence chart](charts/6a4574bbc1de_ETHUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -1.64%，7d +2.05%，4h RSI 51.56，24h 成交额 $470.4M。
- 交易失效条件：跌破 1593.9369 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | ETHUSDT | 1,681.70 | -1.64% | $470.4M | 0.00% | 0.00 pts | 2026-12-02T12:05:33+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ethereum | 1,679.44 | -1.69% | $9.40B | 0.13% | 0.05 pts | 2026-12-02T12:04:55.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-12-02T12:05:33+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1,681.70 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -1.64% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +2.05% | 判断短线趋势是否延续 |
| 4h EMA20 | 1,674.54 | 判断短期趋势支撑 |
| 4h EMA50 | 1,684.44 | 判断中期趋势支撑 |
| 1d EMA20 | 1,775.82 | 判断日线趋势 |
| 1d EMA50 | 2,003.32 | 判断日线趋势 |
| 4h RSI14 | 51.56 | 判断是否过热/过弱 |
| 4h ATR14 | 33.2200 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 1,618.21 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1,755.22 | TP/压力参考 |
| 支撑位 | 1,674.54 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `1,674.54`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `1,677.89 - 1,686.75`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1,593.94`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1,859.07`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1,947.45`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-30T20:00+00:00 | 1,622.94 | 1,674.38 | 1,618.21 | 1,665.49 | $137.5M | 387062 |
| 2026-12-01T00:00+00:00 | 1,665.50 | 1,709.06 | 1,654.53 | 1,706.11 | $137.5M | 692205 |
| 2026-12-01T04:00+00:00 | 1,706.26 | 1,707.31 | 1,689.54 | 1,704.11 | $134.1M | 420992 |
| 2026-12-01T08:00+00:00 | 1,704.12 | 1,720.37 | 1,694.24 | 1,709.24 | $111.0M | 527710 |
| 2026-12-01T12:00+00:00 | 1,709.23 | 1,726.00 | 1,684.84 | 1,699.32 | $132.4M | 643013 |
| 2026-12-01T16:00+00:00 | 1,699.31 | 1,703.87 | 1,678.52 | 1,689.43 | $75.5M | 391080 |
| 2026-12-01T20:00+00:00 | 1,689.44 | 1,690.84 | 1,650.00 | 1,663.52 | $81.3M | 339360 |
| 2026-12-02T00:00+00:00 | 1,663.52 | 1,672.19 | 1,654.13 | 1,665.01 | $62.8M | 362991 |
| 2026-12-02T04:00+00:00 | 1,665.01 | 1,680.50 | 1,662.15 | 1,677.43 | $46.9M | 253813 |
| 2026-12-02T08:00+00:00 | 1,677.43 | 1,698.48 | 1,663.46 | 1,681.70 | $70.9M | 396711 |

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
    "price": 565.26,
    "score": 46.01061255932599,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 561.4239503617877,
    "entry_high": 566.1233436744388,
    "stop_loss": 536.3325,
    "take_profit_1": 618.6559410543398,
    "take_profit_2": 646.0970880724531,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 0.048,
    "pct_3d": 3.255151249451993,
    "pct_7d": 4.602231721534444,
    "quote_volume_24h": 81445036.21188,
    "trades_24h": 572049,
    "high_low_range_24h": 3.1111988797529744,
    "rsi_1h": 38.84224480777733,
    "rsi_4h": 56.283290589859945,
    "ema20_4h": 560.3033436744388,
    "ema50_4h": 559.0919326452982,
    "ema20_1d": 582.4707127417483,
    "ema50_1d": 635.8205733888926,
    "atr_4h": 8.31428571428573,
    "macd_hist_4h": 1.063498718683368,
    "volume_ratio_24h": 1.347239092908312,
    "support_level": 560.3033436744388,
    "recent_low_4h_18": 544.5,
    "recent_high_4h_36": 574.35,
    "distance_to_support_pct": 0.8846380057373482,
    "binance_trade_url": "https://www.binance.com/en/trade/BNB_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABNBUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BNB",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BNB",
    "invalidation": "跌破 536.3325 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-30T12:00+00:00",
        "open": 552.22,
        "high": 556.12,
        "low": 547.85,
        "close": 550.84,
        "quote_volume": 22169303.15202,
        "trades": 132246
      },
      {
        "open_time_utc": "2026-11-30T16:00+00:00",
        "open": 550.84,
        "high": 555.18,
        "low": 545.5,
        "close": 546.18,
        "quote_volume": 7404918.08643,
        "trades": 67995
      },
      {
        "open_time_utc": "2026-11-30T20:00+00:00",
        "open": 546.19,
        "high": 556.15,
        "low": 544.5,
        "close": 554.72,
        "quote_volume": 13969104.4241,
        "trades": 62694
      },
      {
        "open_time_utc": "2026-12-01T00:00+00:00",
        "open": 554.72,
        "high": 566.17,
        "low": 552.57,
        "close": 565.9,
        "quote_volume": 13094783.92197,
        "trades": 95570
      },
      {
        "open_time_utc": "2026-12-01T04:00+00:00",
        "open": 565.91,
        "high": 566.11,
        "low": 559.74,
        "close": 563.17,
        "quote_volume": 10494921.2741,
        "trades": 73748
      },
      {
        "open_time_utc": "2026-12-01T08:00+00:00",
        "open": 563.17,
        "high": 568.82,
        "low": 561.62,
        "close": 564.72,
        "quote_volume": 16213323.82852,
        "trades": 126289
      },
      {
        "open_time_utc": "2026-12-01T12:00+00:00",
        "open": 564.72,
        "high": 565.99,
        "low": 557.02,
        "close": 563.11,
        "quote_volume": 11248695.62769,
        "trades": 112241
      },
      {
        "open_time_utc": "2026-12-01T16:00+00:00",
        "open": 563.1,
        "high": 565.35,
        "low": 560.01,
        "close": 562.69,
        "quote_volume": 6869593.7289,
        "trades": 57520
      },
      {
        "open_time_utc": "2026-12-01T20:00+00:00",
        "open": 562.7,
        "high": 572.94,
        "low": 561.93,
        "close": 565.92,
        "quote_volume": 31553666.18996,
        "trades": 149225
      },
      {
        "open_time_utc": "2026-12-02T00:00+00:00",
        "open": 565.92,
        "high": 569.08,
        "low": 562.86,
        "close": 565.47,
        "quote_volume": 13628843.09133,
        "trades": 82415
      },
      {
        "open_time_utc": "2026-12-02T04:00+00:00",
        "open": 565.47,
        "high": 569.84,
        "low": 564.77,
        "close": 569.5,
        "quote_volume": 6897204.23446,
        "trades": 69061
      },
      {
        "open_time_utc": "2026-12-02T08:00+00:00",
        "open": 569.5,
        "high": 574.35,
        "low": 562.63,
        "close": 565.26,
        "quote_volume": 11239976.13046,
        "trades": 102156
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
        "provider_asset_id": "BNBUSDT",
        "provider_symbol": "BNBUSDT",
        "price_usd": 565.26,
        "pct_24h": 0.048,
        "volume_24h": 81445036.21188,
        "last_updated": null,
        "fetched_at_utc": "2026-12-02T12:05:33+00:00",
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
        "price_usd": 564.26,
        "pct_24h": -0.00129,
        "volume_24h": 797210768.0,
        "last_updated": "2026-12-02T12:04:55.000Z",
        "fetched_at_utc": "2026-12-02T12:05:33+00:00",
        "price_diff_pct": 0.1769097406503202,
        "pct_24h_diff": 0.04929,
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
        "fetched_at_utc": "2026-12-02T12:05:33+00:00",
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
    "symbol": "ZECUSDT",
    "base_asset": "ZEC",
    "price": 808.1,
    "score": 42.174697946158304,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 800.2055532865726,
    "entry_high": 810.5242999999999,
    "stop_loss": 701.17225,
    "take_profit_1": 1013.7502799298588,
    "take_profit_2": 1117.9429565731452,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.000000000000001,
    "pct_24h": -4.293,
    "pct_3d": 12.360956618464947,
    "pct_7d": 12.921481771306409,
    "quote_volume_24h": 140925719.42839,
    "trades_24h": 646514,
    "high_low_range_24h": 11.90231915998532,
    "rsi_1h": 30.211164541082937,
    "rsi_4h": 58.95768498304614,
    "ema20_4h": 798.6083366133458,
    "ema50_4h": 784.0672457591296,
    "ema20_1d": 851.8522252468535,
    "ema50_1d": 987.2099990520688,
    "atr_4h": 35.56428571428571,
    "macd_hist_4h": -0.7139598312347815,
    "volume_ratio_24h": 0.8887851674761438,
    "support_level": 798.6083366133458,
    "recent_low_4h_18": 711.85,
    "recent_high_4h_36": 883.48,
    "distance_to_support_pct": 1.1885254575359827,
    "binance_trade_url": "https://www.binance.com/en/trade/ZEC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ZEC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ZEC",
    "invalidation": "跌破 701.17225 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-12-01T12:00+00:00",
        "open": 842.32,
        "high": 866.8,
        "low": 832.0,
        "close": 847.05,
        "quote_volume": 34824203.81997,
        "trades": 167057
      },
      {
        "open_time_utc": "2026-12-01T16:00+00:00",
        "open": 847.04,
        "high": 883.48,
        "low": 841.01,
        "close": 865.69,
        "quote_volume": 34787095.67922,
        "trades": 140477
      },
      {
        "open_time_utc": "2026-12-01T20:00+00:00",
        "open": 865.67,
        "high": 874.78,
        "low": 822.32,
        "close": 826.75,
        "quote_volume": 20405616.06081,
        "trades": 92872
      },
      {
        "open_time_utc": "2026-12-02T00:00+00:00",
        "open": 826.84,
        "high": 830.13,
        "low": 789.51,
        "close": 797.19,
        "quote_volume": 22990407.49533,
        "trades": 92467
      },
      {
        "open_time_utc": "2026-12-02T04:00+00:00",
        "open": 797.17,
        "high": 808.94,
        "low": 793.81,
        "close": 804.01,
        "quote_volume": 12955173.3452,
        "trades": 78492
      },
      {
        "open_time_utc": "2026-12-02T08:00+00:00",
        "open": 803.96,
        "high": 816.61,
        "low": 794.36,
        "close": 808.1,
        "quote_volume": 15001317.52057,
        "trades": 75215
      }
    ],
    "risks": [
      "日线趋势未完全确认",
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
        "provider_asset_id": "ZECUSDT",
        "provider_symbol": "ZECUSDT",
        "price_usd": 808.1,
        "pct_24h": -4.293,
        "volume_24h": 140925719.42839,
        "last_updated": null,
        "fetched_at_utc": "2026-12-02T12:05:33+00:00",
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
              "symbol": "ZECUSDT",
              "interval": "1d",
              "row_index": 0,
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
        "price_usd": 807.06,
        "pct_24h": -4.22892,
        "volume_24h": 715258166.0,
        "last_updated": "2026-12-02T12:04:55.000Z",
        "fetched_at_utc": "2026-12-02T12:05:33+00:00",
        "price_diff_pct": 0.12869694344760269,
        "pct_24h_diff": 0.06408000000000058,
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
        "fetched_at_utc": "2026-12-02T12:05:33+00:00",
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
    "symbol": "SOLUSDT",
    "base_asset": "SOL",
    "price": 72.56,
    "score": 41.729213809502,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 72.46987436161194,
    "entry_high": 72.77767999999999,
    "stop_loss": 68.6939,
    "take_profit_1": 80.48353154241792,
    "take_profit_2": 84.4134087232239,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": -1.479,
    "pct_3d": 2.7470971396204913,
    "pct_7d": 6.8630338733431495,
    "quote_volume_24h": 133141212.17138,
    "trades_24h": 445465,
    "high_low_range_24h": 3.2253579869317317,
    "rsi_1h": 40.223463687150876,
    "rsi_4h": 53.18906605922553,
    "ema20_4h": 72.32522391378437,
    "ema50_4h": 71.885224744563,
    "ema20_1d": 74.6909815349345,
    "ema50_1d": 84.17968380145719,
    "atr_4h": 1.3721428571428536,
    "macd_hist_4h": 0.009092271603608482,
    "volume_ratio_24h": 0.8904923853559907,
    "support_level": 72.32522391378437,
    "recent_low_4h_18": 69.74,
    "recent_high_4h_36": 74.25,
    "distance_to_support_pct": 0.3246116271903965,
    "binance_trade_url": "https://www.binance.com/en/trade/SOL_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ASOLUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=SOL",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=SOL",
    "invalidation": "跌破 68.6939 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-12-01T12:00+00:00",
        "open": 73.63,
        "high": 74.25,
        "low": 72.61,
        "close": 73.45,
        "quote_volume": 32719093.3048,
        "trades": 126980
      },
      {
        "open_time_utc": "2026-12-01T16:00+00:00",
        "open": 73.44,
        "high": 73.99,
        "low": 72.9,
        "close": 73.71,
        "quote_volume": 22413729.8152,
        "trades": 67149
      },
      {
        "open_time_utc": "2026-12-01T20:00+00:00",
        "open": 73.71,
        "high": 73.88,
        "low": 72.12,
        "close": 72.49,
        "quote_volume": 18739892.57058,
        "trades": 62995
      },
      {
        "open_time_utc": "2026-12-02T00:00+00:00",
        "open": 72.48,
        "high": 72.73,
        "low": 71.93,
        "close": 72.45,
        "quote_volume": 17264458.14446,
        "trades": 64183
      },
      {
        "open_time_utc": "2026-12-02T04:00+00:00",
        "open": 72.45,
        "high": 72.96,
        "low": 72.17,
        "close": 72.81,
        "quote_volume": 21527225.05876,
        "trades": 56371
      },
      {
        "open_time_utc": "2026-12-02T08:00+00:00",
        "open": 72.8,
        "high": 73.75,
        "low": 72.2,
        "close": 72.56,
        "quote_volume": 20386128.31703,
        "trades": 67969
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
        "provider_asset_id": "SOLUSDT",
        "provider_symbol": "SOLUSDT",
        "price_usd": 72.56,
        "pct_24h": -1.479,
        "volume_24h": 133141212.17138,
        "last_updated": null,
        "fetched_at_utc": "2026-12-02T12:05:33+00:00",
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
        "price_usd": 72.47,
        "pct_24h": -1.51442,
        "volume_24h": 2214638042.0,
        "last_updated": "2026-12-02T12:04:55.000Z",
        "fetched_at_utc": "2026-12-02T12:05:33+00:00",
        "price_diff_pct": 0.12403528114664196,
        "pct_24h_diff": 0.03542000000000001,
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
        "fetched_at_utc": "2026-12-02T12:05:33+00:00",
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
    "symbol": "NEARUSDT",
    "base_asset": "NEAR",
    "price": 3.128,
    "score": 39.688676732478925,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 3.115000114646708,
    "entry_high": 3.137384,
    "stop_loss": 2.8289199999999997,
    "take_profit_1": 3.720736171970062,
    "take_profit_2": 4.018008229293416,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0000000000000013,
    "pct_24h": -4.28,
    "pct_3d": 7.086614173228356,
    "pct_7d": 11.435696473102963,
    "quote_volume_24h": 68233388.1111,
    "trades_24h": 273961,
    "high_low_range_24h": 9.777632439502959,
    "rsi_1h": 34.959349593496,
    "rsi_4h": 58.93333333333332,
    "ema20_4h": 3.1087825495476125,
    "ema50_4h": 3.064547610554578,
    "ema20_1d": 3.197583025952654,
    "ema50_1d": 3.550280488538117,
    "atr_4h": 0.11385714285714281,
    "macd_hist_4h": -0.0005062459034134853,
    "volume_ratio_24h": 1.2350335394086314,
    "support_level": 3.1087825495476125,
    "recent_low_4h_18": 2.872,
    "recent_high_4h_36": 3.357,
    "distance_to_support_pct": 0.6181664412386878,
    "binance_trade_url": "https://www.binance.com/en/trade/NEAR_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ANEARUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=NEAR",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=NEAR",
    "invalidation": "跌破 2.82892 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-12-01T12:00+00:00",
        "open": 3.271,
        "high": 3.286,
        "low": 3.185,
        "close": 3.243,
        "quote_volume": 13474692.5408,
        "trades": 57105
      },
      {
        "open_time_utc": "2026-12-01T16:00+00:00",
        "open": 3.243,
        "high": 3.357,
        "low": 3.223,
        "close": 3.27,
        "quote_volume": 16891712.5373,
        "trades": 58507
      },
      {
        "open_time_utc": "2026-12-01T20:00+00:00",
        "open": 3.27,
        "high": 3.298,
        "low": 3.144,
        "close": 3.15,
        "quote_volume": 10440531.9085,
        "trades": 39457
      },
      {
        "open_time_utc": "2026-12-02T00:00+00:00",
        "open": 3.15,
        "high": 3.157,
        "low": 3.078,
        "close": 3.104,
        "quote_volume": 9565832.6359,
        "trades": 47576
      },
      {
        "open_time_utc": "2026-12-02T04:00+00:00",
        "open": 3.104,
        "high": 3.151,
        "low": 3.087,
        "close": 3.115,
        "quote_volume": 7418918.5855,
        "trades": 30720
      },
      {
        "open_time_utc": "2026-12-02T08:00+00:00",
        "open": 3.116,
        "high": 3.158,
        "low": 3.058,
        "close": 3.128,
        "quote_volume": 10361176.5385,
        "trades": 40416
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
        "provider_asset_id": "NEARUSDT",
        "provider_symbol": "NEARUSDT",
        "price_usd": 3.128,
        "pct_24h": -4.28,
        "volume_24h": 68233388.1111,
        "last_updated": null,
        "fetched_at_utc": "2026-12-02T12:05:33+00:00",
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
        "price_usd": 3.13,
        "pct_24h": -4.32416,
        "volume_24h": 548983885.0,
        "last_updated": "2026-12-02T12:04:55.000Z",
        "fetched_at_utc": "2026-12-02T12:05:33+00:00",
        "price_diff_pct": 0.06393861892582416,
        "pct_24h_diff": 0.044159999999999755,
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
        "fetched_at_utc": "2026-12-02T12:05:33+00:00",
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
    "price": 1681.7,
    "score": 28.41345506148452,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 1677.886010413766,
    "entry_high": 1686.7450999999999,
    "stop_loss": 1593.93685,
    "take_profit_1": 1859.0729656206486,
    "take_profit_2": 1947.4516708275314,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": -1.64,
    "pct_3d": 2.891510242040085,
    "pct_7d": 2.052333907808812,
    "quote_volume_24h": 470415069.759895,
    "trades_24h": 2389543,
    "high_low_range_24h": 4.6060606060606135,
    "rsi_1h": 50.41174364482638,
    "rsi_4h": 51.55917102459811,
    "ema20_4h": 1674.5369365406846,
    "ema50_4h": 1684.444053808567,
    "ema20_1d": 1775.820147833364,
    "ema50_1d": 2003.3155077376814,
    "atr_4h": 33.21999999999998,
    "macd_hist_4h": 1.6025444480347018,
    "volume_ratio_24h": 0.9010076373803376,
    "support_level": 1674.5369365406846,
    "recent_low_4h_18": 1618.21,
    "recent_high_4h_36": 1755.22,
    "distance_to_support_pct": 0.4277638374530657,
    "binance_trade_url": "https://www.binance.com/en/trade/ETH_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ETH",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ETH",
    "invalidation": "跌破 1593.9369 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-30T12:00+00:00",
        "open": 1656.18,
        "high": 1669.9,
        "low": 1620.5,
        "close": 1634.43,
        "quote_volume": 131708733.016513,
        "trades": 631122
      },
      {
        "open_time_utc": "2026-11-30T16:00+00:00",
        "open": 1634.42,
        "high": 1652.02,
        "low": 1622.2,
        "close": 1622.94,
        "quote_volume": 138658799.094744,
        "trades": 545244
      },
      {
        "open_time_utc": "2026-11-30T20:00+00:00",
        "open": 1622.94,
        "high": 1674.38,
        "low": 1618.21,
        "close": 1665.49,
        "quote_volume": 137478606.806577,
        "trades": 387062
      },
      {
        "open_time_utc": "2026-12-01T00:00+00:00",
        "open": 1665.5,
        "high": 1709.06,
        "low": 1654.53,
        "close": 1706.11,
        "quote_volume": 137539412.263517,
        "trades": 692205
      },
      {
        "open_time_utc": "2026-12-01T04:00+00:00",
        "open": 1706.26,
        "high": 1707.31,
        "low": 1689.54,
        "close": 1704.11,
        "quote_volume": 134120947.706609,
        "trades": 420992
      },
      {
        "open_time_utc": "2026-12-01T08:00+00:00",
        "open": 1704.12,
        "high": 1720.37,
        "low": 1694.24,
        "close": 1709.24,
        "quote_volume": 110989613.556567,
        "trades": 527710
      },
      {
        "open_time_utc": "2026-12-01T12:00+00:00",
        "open": 1709.23,
        "high": 1726.0,
        "low": 1684.84,
        "close": 1699.32,
        "quote_volume": 132409211.851412,
        "trades": 643013
      },
      {
        "open_time_utc": "2026-12-01T16:00+00:00",
        "open": 1699.31,
        "high": 1703.87,
        "low": 1678.52,
        "close": 1689.43,
        "quote_volume": 75479544.699978,
        "trades": 391080
      },
      {
        "open_time_utc": "2026-12-01T20:00+00:00",
        "open": 1689.44,
        "high": 1690.84,
        "low": 1650.0,
        "close": 1663.52,
        "quote_volume": 81332259.813843,
        "trades": 339360
      },
      {
        "open_time_utc": "2026-12-02T00:00+00:00",
        "open": 1663.52,
        "high": 1672.19,
        "low": 1654.13,
        "close": 1665.01,
        "quote_volume": 62824575.612947,
        "trades": 362991
      },
      {
        "open_time_utc": "2026-12-02T04:00+00:00",
        "open": 1665.01,
        "high": 1680.5,
        "low": 1662.15,
        "close": 1677.43,
        "quote_volume": 46895318.768875,
        "trades": 253813
      },
      {
        "open_time_utc": "2026-12-02T08:00+00:00",
        "open": 1677.43,
        "high": 1698.48,
        "low": 1663.46,
        "close": 1681.7,
        "quote_volume": 70948775.492878,
        "trades": 396711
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
        "price_usd": 1681.7,
        "pct_24h": -1.64,
        "volume_24h": 470415069.759895,
        "last_updated": null,
        "fetched_at_utc": "2026-12-02T12:05:33+00:00",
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
        "price_usd": 1679.44,
        "pct_24h": -1.68859,
        "volume_24h": 9396495023.0,
        "last_updated": "2026-12-02T12:04:55.000Z",
        "fetched_at_utc": "2026-12-02T12:05:33+00:00",
        "price_diff_pct": 0.13438782184694006,
        "pct_24h_diff": 0.04859000000000013,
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
        "fetched_at_utc": "2026-12-02T12:05:33+00:00",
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
