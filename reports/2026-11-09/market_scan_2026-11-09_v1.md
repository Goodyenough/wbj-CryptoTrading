---
created: 2026-11-09 20:06:11 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: 3cbfb224234b
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-11-09 20:06:11 CST
- Run ID：`20261109_120503_43dbe9f3`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：3cbfb224234b
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-11-09T12:05:07.762000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-4.470173826479817; ETH 7d=-6.498015655009648.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- PEPEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- UNIUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=zcash&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=solana&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- DOGEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=dogecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=near&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ripple&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `PEPE` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 4.9843007e-06 - 5.03506e-06 | 4.7083e-06 | 5.612441e-06 | 5.9138214e-06 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 2 | `BNB` | `REJECT` | 回踩支撑/4h EMA 附近 | 674.66 - 677.85 | 663.21 | 719.80 | 748.60 或跌破 4h 关键支撑 | 3.34-5.55 | 只观察 |
| 3 | `BTC` | `REJECT` | 回踩支撑/4h EMA 附近 | 73,657.02 - 73,957.58 | 72,407.35 | 80,790.03 | 84,021.63 或跌破 4h 关键支撑 | 4.99-7.30 | 只观察 |
| 4 | `UNI` | `REJECT` | 回踩支撑/4h EMA 附近 | 6.6383 - 6.7471 | 6.4921 | 7.7809 | 8.0921 或跌破 4h 关键支撑 | 5.43-6.98 | 只观察 |
| 5 | `ETH` | `REJECT` | 回踩支撑/4h EMA 附近 | 2,064.12 - 2,082.26 | 2,029.10 | 2,437.75 | 2,535.26 或跌破 4h 关键支撑 | 8.27-10.48 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `PEPE` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.20% | 0.69 pts | EXTERNAL_IDENTITY_AMBIGUOUS, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `BNB` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.06% | 0.03 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `BTC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.07% | 0.07 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `UNI` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.15% | 0.26 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `ETH` | DEGRADED (DATA_WARNING) | UNCONFIRMED | n/a | n/a | EXTERNAL_PROVIDER_RATE_LIMITED, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. PEPE `PEPEUSDT`

![PEPEUSDT evidence chart](charts/3cbfb224234b_PEPEUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +1.40%，7d +3.72%，4h RSI 53.97，24h 成交额 $72.9M。
- 交易失效条件：跌破 4.7083e-06 或 4h 收盘重新失守关键支撑。
- 主要风险：BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/PEPE_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=PEPE)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=PEPE)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | PEPEUSDT | 5.02e-06 | +1.40% | $72.9M | 0.00% | 0.00 pts | 2026-11-09T12:05:32+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | pepe | 5.03e-06 | +0.71% | $504.2M | 0.20% | 0.69 pts | 2026-11-09T12:04:47.000Z | EXTERNAL_IDENTITY_AMBIGUOUS | [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-09T12:05:32+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 5.02e-06 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +1.40% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +3.72% | 判断短线趋势是否延续 |
| 4h EMA20 | 4.974352e-06 | 判断短期趋势支撑 |
| 4h EMA50 | 4.9254676e-06 | 判断中期趋势支撑 |
| 1d EMA20 | 4.7167861e-06 | 判断日线趋势 |
| 1d EMA50 | 4.3934733e-06 | 判断日线趋势 |
| 4h RSI14 | 53.97 | 判断是否过热/过弱 |
| 4h ATR14 | 1.5071429e-07 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 4.78e-06 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 5.33e-06 | TP/压力参考 |
| 支撑位 | 4.974352e-06 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `4.974352e-06`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `4.9843007e-06 - 5.03506e-06`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `4.7083e-06`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `5.612441e-06`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `5.9138214e-06`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-07T20:00+00:00 | 4.88e-06 | 4.88e-06 | 4.81e-06 | 4.87e-06 | $2.2M | 7987 |
| 2026-11-08T00:00+00:00 | 4.87e-06 | 4.89e-06 | 4.78e-06 | 4.88e-06 | $2.8M | 12024 |
| 2026-11-08T04:00+00:00 | 4.89e-06 | 4.94e-06 | 4.86e-06 | 4.92e-06 | $2.7M | 12196 |
| 2026-11-08T08:00+00:00 | 4.91e-06 | 5.01e-06 | 4.85e-06 | 4.99e-06 | $5.3M | 21064 |
| 2026-11-08T12:00+00:00 | 5e-06 | 5.13e-06 | 4.97e-06 | 5.07e-06 | $9.8M | 37180 |
| 2026-11-08T16:00+00:00 | 5.07e-06 | 5.11e-06 | 4.98e-06 | 5.08e-06 | $7.3M | 29583 |
| 2026-11-08T20:00+00:00 | 5.07e-06 | 5.12e-06 | 4.8e-06 | 4.96e-06 | $18.5M | 69335 |
| 2026-11-09T00:00+00:00 | 4.95e-06 | 5.19e-06 | 4.93e-06 | 5.07e-06 | $12.0M | 48417 |
| 2026-11-09T04:00+00:00 | 5.07e-06 | 5.1e-06 | 4.94e-06 | 5e-06 | $10.5M | 31077 |
| 2026-11-09T08:00+00:00 | 5.01e-06 | 5.24e-06 | 4.98e-06 | 5.02e-06 | $15.1M | 49396 |

### 2. BNB `BNBUSDT`

![BNBUSDT evidence chart](charts/3cbfb224234b_BNBUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -2.07%，7d -3.01%，4h RSI 38.62，24h 成交额 $96.7M。
- 交易失效条件：跌破 663.21035 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/BNB_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ABNBUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=BNB)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=BNB)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | BNBUSDT | 683.47 | -2.07% | $96.7M | 0.00% | 0.00 pts | 2026-11-09T12:05:32+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | binancecoin | 683.04 | -2.10% | $878.5M | 0.06% | 0.03 pts | 2026-11-09T12:04:47.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-09T12:05:32+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 683.47 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -2.07% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -3.01% | 判断短线趋势是否延续 |
| 4h EMA20 | 692.99 | 判断短期趋势支撑 |
| 4h EMA50 | 700.58 | 判断中期趋势支撑 |
| 1d EMA20 | 713.53 | 判断日线趋势 |
| 1d EMA50 | 722.96 | 判断日线趋势 |
| 4h RSI14 | 38.62 | 判断是否过热/过弱 |
| 4h ATR14 | 6.4914 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 673.31 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 723.42 | TP/压力参考 |
| 支撑位 | 673.31 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `673.31`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `674.66 - 677.85`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `663.21`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `719.80`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `748.60`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-07T20:00+00:00 | 697.00 | 697.44 | 693.90 | 696.20 | $4.9M | 30057 |
| 2026-11-08T00:00+00:00 | 696.20 | 696.37 | 694.20 | 696.31 | $7.6M | 84250 |
| 2026-11-08T04:00+00:00 | 696.31 | 702.00 | 695.82 | 700.30 | $6.1M | 45149 |
| 2026-11-08T08:00+00:00 | 700.30 | 701.01 | 696.87 | 699.13 | $4.8M | 50255 |
| 2026-11-08T12:00+00:00 | 699.13 | 700.40 | 696.21 | 698.69 | $5.8M | 50337 |
| 2026-11-08T16:00+00:00 | 698.70 | 699.00 | 695.51 | 697.96 | $5.3M | 40067 |
| 2026-11-08T20:00+00:00 | 697.97 | 698.32 | 678.37 | 685.21 | $40.6M | 165861 |
| 2026-11-09T00:00+00:00 | 685.21 | 691.81 | 683.33 | 687.86 | $11.6M | 130160 |
| 2026-11-09T04:00+00:00 | 687.87 | 689.60 | 673.31 | 676.00 | $21.6M | 137871 |
| 2026-11-09T08:00+00:00 | 676.00 | 687.00 | 675.01 | 683.47 | $11.6M | 102385 |

### 3. BTC `BTCUSDT`

![BTCUSDT evidence chart](charts/3cbfb224234b_BTCUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -2.01%，7d -4.42%，4h RSI 28.64，24h 成交额 $1.18B。
- 交易失效条件：跌破 72407.35 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | BTCUSDT | 74,372.01 | -2.01% | $1.18B | 0.00% | 0.00 pts | 2026-11-09T12:05:32+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | bitcoin | 74,322.00 | -2.08% | $27.95B | 0.07% | 0.07 pts | 2026-11-09T12:03:54.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-09T12:05:32+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 74,372.01 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -2.01% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -4.42% | 判断短线趋势是否延续 |
| 4h EMA20 | 75,719.99 | 判断短期趋势支撑 |
| 4h EMA50 | 76,864.77 | 判断中期趋势支撑 |
| 1d EMA20 | 78,516.35 | 判断日线趋势 |
| 1d EMA50 | 79,491.77 | 判断日线趋势 |
| 4h RSI14 | 28.64 | 判断是否过热/过弱 |
| 4h ATR14 | 639.40 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 73,510.00 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 81,196.01 | TP/压力参考 |
| 支撑位 | 73,510.00 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `73,510.00`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `73,657.02 - 73,957.58`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `72,407.35`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `80,790.03`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `84,021.63`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-07T20:00+00:00 | 75,805.19 | 75,924.00 | 75,571.08 | 75,867.59 | $70.8M | 126823 |
| 2026-11-08T00:00+00:00 | 75,867.58 | 75,928.95 | 75,655.76 | 75,918.01 | $77.7M | 97515 |
| 2026-11-08T04:00+00:00 | 75,918.01 | 76,000.01 | 75,779.89 | 75,975.64 | $80.6M | 88605 |
| 2026-11-08T08:00+00:00 | 75,975.64 | 76,037.07 | 75,803.75 | 75,981.09 | $63.6M | 94340 |
| 2026-11-08T12:00+00:00 | 75,981.08 | 76,200.00 | 75,894.44 | 76,073.74 | $48.0M | 119312 |
| 2026-11-08T16:00+00:00 | 76,073.75 | 76,095.32 | 75,668.00 | 75,929.03 | $54.9M | 124034 |
| 2026-11-08T20:00+00:00 | 75,929.04 | 75,943.13 | 73,510.00 | 74,851.44 | $386.4M | 608835 |
| 2026-11-09T00:00+00:00 | 74,851.44 | 75,599.22 | 74,485.60 | 74,852.67 | $196.4M | 566117 |
| 2026-11-09T04:00+00:00 | 74,852.68 | 75,091.82 | 73,772.03 | 73,870.02 | $262.6M | 498887 |
| 2026-11-09T08:00+00:00 | 73,870.02 | 74,818.26 | 73,750.00 | 74,372.01 | $233.5M | 485372 |

### 4. UNI `UNIUSDT`

![UNIUSDT evidence chart](charts/3cbfb224234b_UNIUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -3.34%，7d -6.28%，4h RSI 39.76，24h 成交额 $34.6M。
- 交易失效条件：跌破 6.4920821 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/UNI_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AUNIUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=UNI)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=UNI)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | UNIUSDT | 6.7800 | -3.34% | $34.6M | 0.00% | 0.00 pts | 2026-11-09T12:05:32+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | uniswap | 6.7700 | -3.60% | $412.8M | 0.15% | 0.26 pts | 2026-11-09T12:04:47.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-09T12:05:32+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 6.7800 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -3.34% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -6.28% | 判断短线趋势是否延续 |
| 4h EMA20 | 6.9878 | 判断短期趋势支撑 |
| 4h EMA50 | 7.0683 | 判断中期趋势支撑 |
| 1d EMA20 | 7.1539 | 判断日线趋势 |
| 1d EMA50 | 7.1851 | 判断日线趋势 |
| 4h RSI14 | 39.76 | 判断是否过热/过弱 |
| 4h ATR14 | 0.17443 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 6.6250 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 7.8200 | TP/压力参考 |
| 支撑位 | 6.6250 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `6.6250`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `6.6383 - 6.7471`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `6.4921`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `7.7809`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `8.0921`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-07T20:00+00:00 | 7.1400 | 7.2330 | 7.0440 | 7.2260 | $4.2M | 16590 |
| 2026-11-08T00:00+00:00 | 7.2250 | 7.2450 | 7.0860 | 7.1250 | $5.8M | 18858 |
| 2026-11-08T04:00+00:00 | 7.1240 | 7.1470 | 7.0480 | 7.1020 | $2.1M | 8793 |
| 2026-11-08T08:00+00:00 | 7.1020 | 7.1030 | 7.0100 | 7.0380 | $2.3M | 8609 |
| 2026-11-08T12:00+00:00 | 7.0390 | 7.0530 | 6.9510 | 7.0070 | $2.6M | 12205 |
| 2026-11-08T16:00+00:00 | 7.0070 | 7.0420 | 6.9420 | 7.0200 | $1.8M | 8836 |
| 2026-11-08T20:00+00:00 | 7.0210 | 7.0220 | 6.6250 | 6.7910 | $10.7M | 43290 |
| 2026-11-09T00:00+00:00 | 6.7910 | 6.9910 | 6.7440 | 6.9340 | $6.3M | 27803 |
| 2026-11-09T04:00+00:00 | 6.9350 | 6.9730 | 6.6580 | 6.7030 | $6.1M | 28030 |
| 2026-11-09T08:00+00:00 | 6.7030 | 6.8710 | 6.6460 | 6.7800 | $7.2M | 32951 |

### 5. ETH `ETHUSDT`

![ETHUSDT evidence chart](charts/3cbfb224234b_ETHUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -5.62%，7d -7.55%，4h RSI 19.71，24h 成交额 $802.3M。
- 交易失效条件：跌破 2029.1 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/ETH_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=ETH)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=ETH)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | ETHUSDT | 2,113.30 | -5.62% | $802.3M | 0.00% | 0.00 pts | 2026-11-09T12:05:32+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-09T12:05:32+00:00 | EXTERNAL_PROVIDER_RATE_LIMITED | Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429 |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-09T12:05:32+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 2,113.30 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -5.62% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -7.55% | 判断短线趋势是否延续 |
| 4h EMA20 | 2,208.74 | 判断短期趋势支撑 |
| 4h EMA50 | 2,253.44 | 判断中期趋势支撑 |
| 1d EMA20 | 2,308.20 | 判断日线趋势 |
| 1d EMA50 | 2,381.23 | 判断日线趋势 |
| 4h RSI14 | 19.71 | 判断是否过热/过弱 |
| 4h ATR14 | 31.8029 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 2,060.00 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 2,450.00 | TP/压力参考 |
| 支撑位 | 2,060.00 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `2,060.00`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `2,064.12 - 2,082.26`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `2,029.10`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `2,437.75`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `2,535.26`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-07T20:00+00:00 | 2,235.57 | 2,241.37 | 2,223.15 | 2,240.24 | $28.8M | 103094 |
| 2026-11-08T00:00+00:00 | 2,240.24 | 2,240.24 | 2,229.56 | 2,238.24 | $21.5M | 69744 |
| 2026-11-08T04:00+00:00 | 2,238.25 | 2,242.49 | 2,232.69 | 2,241.41 | $17.4M | 54200 |
| 2026-11-08T08:00+00:00 | 2,241.41 | 2,243.37 | 2,233.48 | 2,240.44 | $17.0M | 105347 |
| 2026-11-08T12:00+00:00 | 2,240.44 | 2,246.00 | 2,235.66 | 2,242.02 | $22.0M | 76836 |
| 2026-11-08T16:00+00:00 | 2,242.03 | 2,243.56 | 2,225.00 | 2,232.42 | $21.8M | 101105 |
| 2026-11-08T20:00+00:00 | 2,232.42 | 2,232.43 | 2,060.00 | 2,127.46 | $319.7M | 957069 |
| 2026-11-09T00:00+00:00 | 2,127.46 | 2,160.50 | 2,117.67 | 2,140.77 | $119.4M | 611575 |
| 2026-11-09T04:00+00:00 | 2,140.78 | 2,146.75 | 2,083.10 | 2,094.01 | $171.9M | 610640 |
| 2026-11-09T08:00+00:00 | 2,094.02 | 2,133.84 | 2,089.42 | 2,113.30 | $146.7M | 560474 |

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
    "price": 5.02e-06,
    "score": 53.214933868865,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 4.984300687168861e-06,
    "entry_high": 5.03506e-06,
    "stop_loss": 4.7083e-06,
    "take_profit_1": 5.612441030753289e-06,
    "take_profit_2": 5.913821374337719e-06,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 1.403,
    "pct_3d": -1.3752455795677854,
    "pct_7d": 3.7190082644628086,
    "quote_volume_24h": 72920001.39450479,
    "trades_24h": 264588,
    "high_low_range_24h": 9.166666666666679,
    "rsi_1h": 60.00000000000002,
    "rsi_4h": 53.96825396825401,
    "ema20_4h": 4.9743519832024554e-06,
    "ema50_4h": 4.925467643891928e-06,
    "ema20_1d": 4.716786104561079e-06,
    "ema50_1d": 4.393473311258945e-06,
    "atr_4h": 1.5071428571428585e-07,
    "macd_hist_4h": 7.117287066988883e-09,
    "volume_ratio_24h": 1.506493163280042,
    "support_level": 4.9743519832024554e-06,
    "recent_low_4h_18": 4.78e-06,
    "recent_high_4h_36": 5.33e-06,
    "distance_to_support_pct": 0.9176676067895961,
    "binance_trade_url": "https://www.binance.com/en/trade/PEPE_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=PEPE",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=PEPE",
    "invalidation": "跌破 4.7083e-06 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-06T12:00+00:00",
        "open": 5.08e-06,
        "high": 5.2e-06,
        "low": 5.01e-06,
        "close": 5.09e-06,
        "quote_volume": 19202945.17487175,
        "trades": 68172
      },
      {
        "open_time_utc": "2026-11-06T16:00+00:00",
        "open": 5.09e-06,
        "high": 5.15e-06,
        "low": 5.01e-06,
        "close": 5.07e-06,
        "quote_volume": 5879066.82919547,
        "trades": 29378
      },
      {
        "open_time_utc": "2026-11-06T20:00+00:00",
        "open": 5.07e-06,
        "high": 5.1e-06,
        "low": 4.94e-06,
        "close": 4.99e-06,
        "quote_volume": 5908655.89931395,
        "trades": 16052
      },
      {
        "open_time_utc": "2026-11-07T00:00+00:00",
        "open": 4.99e-06,
        "high": 5.05e-06,
        "low": 4.95e-06,
        "close": 4.97e-06,
        "quote_volume": 3150207.30183779,
        "trades": 10197
      },
      {
        "open_time_utc": "2026-11-07T04:00+00:00",
        "open": 4.97e-06,
        "high": 5e-06,
        "low": 4.88e-06,
        "close": 4.94e-06,
        "quote_volume": 3875026.04667023,
        "trades": 10038
      },
      {
        "open_time_utc": "2026-11-07T08:00+00:00",
        "open": 4.95e-06,
        "high": 5e-06,
        "low": 4.9e-06,
        "close": 4.9e-06,
        "quote_volume": 2986928.66924307,
        "trades": 9609
      },
      {
        "open_time_utc": "2026-11-07T12:00+00:00",
        "open": 4.91e-06,
        "high": 4.98e-06,
        "low": 4.86e-06,
        "close": 4.88e-06,
        "quote_volume": 3385970.04365576,
        "trades": 14226
      },
      {
        "open_time_utc": "2026-11-07T16:00+00:00",
        "open": 4.89e-06,
        "high": 4.91e-06,
        "low": 4.85e-06,
        "close": 4.88e-06,
        "quote_volume": 2137478.10731502,
        "trades": 9551
      },
      {
        "open_time_utc": "2026-11-07T20:00+00:00",
        "open": 4.88e-06,
        "high": 4.88e-06,
        "low": 4.81e-06,
        "close": 4.87e-06,
        "quote_volume": 2182806.38268165,
        "trades": 7987
      },
      {
        "open_time_utc": "2026-11-08T00:00+00:00",
        "open": 4.87e-06,
        "high": 4.89e-06,
        "low": 4.78e-06,
        "close": 4.88e-06,
        "quote_volume": 2805769.53859547,
        "trades": 12024
      },
      {
        "open_time_utc": "2026-11-08T04:00+00:00",
        "open": 4.89e-06,
        "high": 4.94e-06,
        "low": 4.86e-06,
        "close": 4.92e-06,
        "quote_volume": 2733420.8728515,
        "trades": 12196
      },
      {
        "open_time_utc": "2026-11-08T08:00+00:00",
        "open": 4.91e-06,
        "high": 5.01e-06,
        "low": 4.85e-06,
        "close": 4.99e-06,
        "quote_volume": 5279433.26041115,
        "trades": 21064
      },
      {
        "open_time_utc": "2026-11-08T12:00+00:00",
        "open": 5e-06,
        "high": 5.13e-06,
        "low": 4.97e-06,
        "close": 5.07e-06,
        "quote_volume": 9793741.98490618,
        "trades": 37180
      },
      {
        "open_time_utc": "2026-11-08T16:00+00:00",
        "open": 5.07e-06,
        "high": 5.11e-06,
        "low": 4.98e-06,
        "close": 5.08e-06,
        "quote_volume": 7258837.12311502,
        "trades": 29583
      },
      {
        "open_time_utc": "2026-11-08T20:00+00:00",
        "open": 5.07e-06,
        "high": 5.12e-06,
        "low": 4.8e-06,
        "close": 4.96e-06,
        "quote_volume": 18517763.88722424,
        "trades": 69335
      },
      {
        "open_time_utc": "2026-11-09T00:00+00:00",
        "open": 4.95e-06,
        "high": 5.19e-06,
        "low": 4.93e-06,
        "close": 5.07e-06,
        "quote_volume": 12008624.10757873,
        "trades": 48417
      },
      {
        "open_time_utc": "2026-11-09T04:00+00:00",
        "open": 5.07e-06,
        "high": 5.1e-06,
        "low": 4.94e-06,
        "close": 5e-06,
        "quote_volume": 10489511.47754471,
        "trades": 31077
      },
      {
        "open_time_utc": "2026-11-09T08:00+00:00",
        "open": 5.01e-06,
        "high": 5.24e-06,
        "low": 4.98e-06,
        "close": 5.02e-06,
        "quote_volume": 15094594.7535038,
        "trades": 49396
      }
    ],
    "risks": [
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
        "price_usd": 5.02e-06,
        "pct_24h": 1.403,
        "volume_24h": 72920001.39450479,
        "last_updated": null,
        "fetched_at_utc": "2026-11-09T12:05:32+00:00",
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
        "price_usd": 5.03e-06,
        "pct_24h": 0.70804,
        "volume_24h": 504209488.0,
        "last_updated": "2026-11-09T12:04:47.000Z",
        "fetched_at_utc": "2026-11-09T12:05:32+00:00",
        "price_diff_pct": 0.19920318725099412,
        "pct_24h_diff": 0.69496,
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
        "fetched_at_utc": "2026-11-09T12:05:32+00:00",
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
    "symbol": "BNBUSDT",
    "base_asset": "BNB",
    "price": 683.47,
    "score": 4.80694968731504,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 674.65662,
    "entry_high": 677.8539999999999,
    "stop_loss": 663.21035,
    "take_profit_1": 719.8028999999999,
    "take_profit_2": 748.595016,
    "risk_reward_1": 3.3382693392697025,
    "risk_reward_2": 5.545414167617198,
    "pct_24h": -2.073,
    "pct_3d": -1.7974654444093185,
    "pct_7d": -3.007124003065298,
    "quote_volume_24h": 96706042.01322,
    "trades_24h": 628309,
    "high_low_range_24h": 4.023406751719127,
    "rsi_1h": 54.21295041994041,
    "rsi_4h": 38.61597607859888,
    "ema20_4h": 692.9884656329225,
    "ema50_4h": 700.5802327216383,
    "ema20_1d": 713.531730451131,
    "ema50_1d": 722.9624320238443,
    "atr_4h": 6.491428571428571,
    "macd_hist_4h": -1.318453097236039,
    "volume_ratio_24h": 1.1919617501115398,
    "support_level": 673.31,
    "recent_low_4h_18": 673.31,
    "recent_high_4h_36": 723.42,
    "distance_to_support_pct": 1.5089631818924643,
    "binance_trade_url": "https://www.binance.com/en/trade/BNB_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABNBUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BNB",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BNB",
    "invalidation": "跌破 663.21035 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-03T12:00+00:00",
        "open": 697.66,
        "high": 703.3,
        "low": 695.23,
        "close": 701.49,
        "quote_volume": 17029313.57134,
        "trades": 109045
      },
      {
        "open_time_utc": "2026-11-03T16:00+00:00",
        "open": 701.49,
        "high": 701.64,
        "low": 695.83,
        "close": 696.94,
        "quote_volume": 8602912.02046,
        "trades": 63407
      },
      {
        "open_time_utc": "2026-11-03T20:00+00:00",
        "open": 696.94,
        "high": 702.22,
        "low": 694.6,
        "close": 698.14,
        "quote_volume": 6738080.99455,
        "trades": 33437
      },
      {
        "open_time_utc": "2026-11-04T00:00+00:00",
        "open": 698.15,
        "high": 699.33,
        "low": 680.74,
        "close": 686.16,
        "quote_volume": 28130697.48236,
        "trades": 186708
      },
      {
        "open_time_utc": "2026-11-04T04:00+00:00",
        "open": 686.16,
        "high": 705.38,
        "low": 685.76,
        "close": 703.44,
        "quote_volume": 21156812.23908,
        "trades": 96397
      },
      {
        "open_time_utc": "2026-11-04T08:00+00:00",
        "open": 703.44,
        "high": 705.7,
        "low": 700.97,
        "close": 702.19,
        "quote_volume": 22710290.03293,
        "trades": 127281
      },
      {
        "open_time_utc": "2026-11-04T12:00+00:00",
        "open": 702.19,
        "high": 721.59,
        "low": 698.29,
        "close": 716.88,
        "quote_volume": 37667097.13813,
        "trades": 203117
      },
      {
        "open_time_utc": "2026-11-04T16:00+00:00",
        "open": 716.88,
        "high": 720.62,
        "low": 713.76,
        "close": 713.81,
        "quote_volume": 14459509.89086,
        "trades": 91178
      },
      {
        "open_time_utc": "2026-11-04T20:00+00:00",
        "open": 713.81,
        "high": 723.42,
        "low": 713.53,
        "close": 719.99,
        "quote_volume": 8873301.47859,
        "trades": 51683
      },
      {
        "open_time_utc": "2026-11-05T00:00+00:00",
        "open": 719.99,
        "high": 722.0,
        "low": 714.1,
        "close": 714.9,
        "quote_volume": 18008258.52269,
        "trades": 133191
      },
      {
        "open_time_utc": "2026-11-05T04:00+00:00",
        "open": 714.91,
        "high": 716.79,
        "low": 712.0,
        "close": 712.38,
        "quote_volume": 12540151.19068,
        "trades": 95811
      },
      {
        "open_time_utc": "2026-11-05T08:00+00:00",
        "open": 712.39,
        "high": 717.77,
        "low": 712.19,
        "close": 716.91,
        "quote_volume": 7865082.5608,
        "trades": 87422
      },
      {
        "open_time_utc": "2026-11-05T12:00+00:00",
        "open": 716.91,
        "high": 716.91,
        "low": 686.48,
        "close": 688.97,
        "quote_volume": 45043892.5152,
        "trades": 233168
      },
      {
        "open_time_utc": "2026-11-05T16:00+00:00",
        "open": 688.97,
        "high": 697.17,
        "low": 687.6,
        "close": 693.38,
        "quote_volume": 29085073.12737,
        "trades": 137631
      },
      {
        "open_time_utc": "2026-11-05T20:00+00:00",
        "open": 693.39,
        "high": 693.9,
        "low": 683.94,
        "close": 689.72,
        "quote_volume": 11804369.20673,
        "trades": 78859
      },
      {
        "open_time_utc": "2026-11-06T00:00+00:00",
        "open": 689.73,
        "high": 696.3,
        "low": 689.55,
        "close": 693.76,
        "quote_volume": 17234092.13158,
        "trades": 140469
      },
      {
        "open_time_utc": "2026-11-06T04:00+00:00",
        "open": 693.76,
        "high": 693.95,
        "low": 686.51,
        "close": 690.43,
        "quote_volume": 15840144.93135,
        "trades": 72622
      },
      {
        "open_time_utc": "2026-11-06T08:00+00:00",
        "open": 690.43,
        "high": 697.81,
        "low": 689.19,
        "close": 696.54,
        "quote_volume": 10857381.04913,
        "trades": 87022
      },
      {
        "open_time_utc": "2026-11-06T12:00+00:00",
        "open": 696.54,
        "high": 699.51,
        "low": 692.95,
        "close": 696.22,
        "quote_volume": 12803654.05155,
        "trades": 107097
      },
      {
        "open_time_utc": "2026-11-06T16:00+00:00",
        "open": 696.22,
        "high": 698.12,
        "low": 692.47,
        "close": 693.99,
        "quote_volume": 7694146.70782,
        "trades": 68061
      },
      {
        "open_time_utc": "2026-11-06T20:00+00:00",
        "open": 693.99,
        "high": 696.47,
        "low": 692.4,
        "close": 693.67,
        "quote_volume": 5522955.1936,
        "trades": 29648
      },
      {
        "open_time_utc": "2026-11-07T00:00+00:00",
        "open": 693.67,
        "high": 697.19,
        "low": 693.02,
        "close": 694.13,
        "quote_volume": 4840612.12818,
        "trades": 91017
      },
      {
        "open_time_utc": "2026-11-07T04:00+00:00",
        "open": 694.13,
        "high": 695.5,
        "low": 693.65,
        "close": 694.94,
        "quote_volume": 6835470.88278,
        "trades": 38389
      },
      {
        "open_time_utc": "2026-11-07T08:00+00:00",
        "open": 694.94,
        "high": 696.51,
        "low": 694.1,
        "close": 694.8,
        "quote_volume": 4609265.63073,
        "trades": 43438
      },
      {
        "open_time_utc": "2026-11-07T12:00+00:00",
        "open": 694.8,
        "high": 695.89,
        "low": 693.4,
        "close": 693.94,
        "quote_volume": 6427992.10597,
        "trades": 42083
      },
      {
        "open_time_utc": "2026-11-07T16:00+00:00",
        "open": 693.95,
        "high": 697.51,
        "low": 693.8,
        "close": 696.99,
        "quote_volume": 7034117.36864,
        "trades": 36889
      },
      {
        "open_time_utc": "2026-11-07T20:00+00:00",
        "open": 697.0,
        "high": 697.44,
        "low": 693.9,
        "close": 696.2,
        "quote_volume": 4926199.09602,
        "trades": 30057
      },
      {
        "open_time_utc": "2026-11-08T00:00+00:00",
        "open": 696.2,
        "high": 696.37,
        "low": 694.2,
        "close": 696.31,
        "quote_volume": 7567567.05185,
        "trades": 84250
      },
      {
        "open_time_utc": "2026-11-08T04:00+00:00",
        "open": 696.31,
        "high": 702.0,
        "low": 695.82,
        "close": 700.3,
        "quote_volume": 6140134.19081,
        "trades": 45149
      },
      {
        "open_time_utc": "2026-11-08T08:00+00:00",
        "open": 700.3,
        "high": 701.01,
        "low": 696.87,
        "close": 699.13,
        "quote_volume": 4780201.45387,
        "trades": 50255
      },
      {
        "open_time_utc": "2026-11-08T12:00+00:00",
        "open": 699.13,
        "high": 700.4,
        "low": 696.21,
        "close": 698.69,
        "quote_volume": 5802421.86285,
        "trades": 50337
      },
      {
        "open_time_utc": "2026-11-08T16:00+00:00",
        "open": 698.7,
        "high": 699.0,
        "low": 695.51,
        "close": 697.96,
        "quote_volume": 5278832.81633,
        "trades": 40067
      },
      {
        "open_time_utc": "2026-11-08T20:00+00:00",
        "open": 697.97,
        "high": 698.32,
        "low": 678.37,
        "close": 685.21,
        "quote_volume": 40565258.28081,
        "trades": 165861
      },
      {
        "open_time_utc": "2026-11-09T00:00+00:00",
        "open": 685.21,
        "high": 691.81,
        "low": 683.33,
        "close": 687.86,
        "quote_volume": 11635172.29078,
        "trades": 130160
      },
      {
        "open_time_utc": "2026-11-09T04:00+00:00",
        "open": 687.87,
        "high": 689.6,
        "low": 673.31,
        "close": 676.0,
        "quote_volume": 21649066.68825,
        "trades": 137871
      },
      {
        "open_time_utc": "2026-11-09T08:00+00:00",
        "open": 676.0,
        "high": 687.0,
        "low": 675.01,
        "close": 683.47,
        "quote_volume": 11570089.41218,
        "trades": 102385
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
        "provider_asset_id": "BNBUSDT",
        "provider_symbol": "BNBUSDT",
        "price_usd": 683.47,
        "pct_24h": -2.073,
        "volume_24h": 96706042.01322,
        "last_updated": null,
        "fetched_at_utc": "2026-11-09T12:05:32+00:00",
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
        "price_usd": 683.04,
        "pct_24h": -2.10088,
        "volume_24h": 878493736.0,
        "last_updated": "2026-11-09T12:04:47.000Z",
        "fetched_at_utc": "2026-11-09T12:05:32+00:00",
        "price_diff_pct": 0.06291424641901819,
        "pct_24h_diff": 0.027880000000000127,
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
        "fetched_at_utc": "2026-11-09T12:05:32+00:00",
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
    "symbol": "BTCUSDT",
    "base_asset": "BTC",
    "price": 74372.01,
    "score": 2.2439934477293377,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 73657.02,
    "entry_high": 73957.5815,
    "stop_loss": 72407.35,
    "take_profit_1": 80790.02995,
    "take_profit_2": 84021.631148,
    "risk_reward_1": 4.9878391793426,
    "risk_reward_2": 7.296206954423279,
    "pct_24h": -2.014,
    "pct_3d": -2.1932090228633183,
    "pct_7d": -4.415997787374337,
    "quote_volume_24h": 1184285658.2495782,
    "trades_24h": 2409900,
    "high_low_range_24h": 3.6593660726431887,
    "rsi_1h": 52.93718326810117,
    "rsi_4h": 28.641290463851504,
    "ema20_4h": 75719.98844014696,
    "ema50_4h": 76864.77463081868,
    "ema20_1d": 78516.34551148262,
    "ema50_1d": 79491.77383467637,
    "atr_4h": 639.4021428571442,
    "macd_hist_4h": -113.73292501543699,
    "volume_ratio_24h": 0.9781068813386543,
    "support_level": 73510.0,
    "recent_low_4h_18": 73510.0,
    "recent_high_4h_36": 81196.01,
    "distance_to_support_pct": 1.1726431777989266,
    "binance_trade_url": "https://www.binance.com/en/trade/BTC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BTC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BTC",
    "invalidation": "跌破 72407.35 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-06T12:00+00:00",
        "open": 76147.72,
        "high": 76378.0,
        "low": 74888.0,
        "close": 75866.01,
        "quote_volume": 377014079.965568,
        "trades": 1172264
      },
      {
        "open_time_utc": "2026-11-06T16:00+00:00",
        "open": 75866.01,
        "high": 76150.0,
        "low": 75410.0,
        "close": 75888.01,
        "quote_volume": 161348122.561627,
        "trades": 610209
      },
      {
        "open_time_utc": "2026-11-06T20:00+00:00",
        "open": 75888.0,
        "high": 76208.25,
        "low": 75732.0,
        "close": 75844.0,
        "quote_volume": 192323898.5135853,
        "trades": 211274
      },
      {
        "open_time_utc": "2026-11-07T00:00+00:00",
        "open": 75844.0,
        "high": 76102.52,
        "low": 75790.0,
        "close": 75893.66,
        "quote_volume": 84684872.0244465,
        "trades": 128846
      },
      {
        "open_time_utc": "2026-11-07T04:00+00:00",
        "open": 75893.66,
        "high": 76120.32,
        "low": 75847.3,
        "close": 76094.95,
        "quote_volume": 90387048.8352611,
        "trades": 105257
      },
      {
        "open_time_utc": "2026-11-07T08:00+00:00",
        "open": 76094.95,
        "high": 76249.99,
        "low": 75931.25,
        "close": 75984.5,
        "quote_volume": 56184015.0798346,
        "trades": 112729
      },
      {
        "open_time_utc": "2026-11-07T12:00+00:00",
        "open": 75984.51,
        "high": 76017.83,
        "low": 75600.82,
        "close": 75758.01,
        "quote_volume": 61585037.0320659,
        "trades": 123764
      },
      {
        "open_time_utc": "2026-11-07T16:00+00:00",
        "open": 75758.01,
        "high": 75891.52,
        "low": 75695.89,
        "close": 75805.19,
        "quote_volume": 32341623.302479,
        "trades": 88750
      },
      {
        "open_time_utc": "2026-11-07T20:00+00:00",
        "open": 75805.19,
        "high": 75924.0,
        "low": 75571.08,
        "close": 75867.59,
        "quote_volume": 70798887.4944412,
        "trades": 126823
      },
      {
        "open_time_utc": "2026-11-08T00:00+00:00",
        "open": 75867.58,
        "high": 75928.95,
        "low": 75655.76,
        "close": 75918.01,
        "quote_volume": 77749004.2904346,
        "trades": 97515
      },
      {
        "open_time_utc": "2026-11-08T04:00+00:00",
        "open": 75918.01,
        "high": 76000.01,
        "low": 75779.89,
        "close": 75975.64,
        "quote_volume": 80559450.7747375,
        "trades": 88605
      },
      {
        "open_time_utc": "2026-11-08T08:00+00:00",
        "open": 75975.64,
        "high": 76037.07,
        "low": 75803.75,
        "close": 75981.09,
        "quote_volume": 63629857.2586021,
        "trades": 94340
      },
      {
        "open_time_utc": "2026-11-08T12:00+00:00",
        "open": 75981.08,
        "high": 76200.0,
        "low": 75894.44,
        "close": 76073.74,
        "quote_volume": 48019923.6428821,
        "trades": 119312
      },
      {
        "open_time_utc": "2026-11-08T16:00+00:00",
        "open": 76073.75,
        "high": 76095.32,
        "low": 75668.0,
        "close": 75929.03,
        "quote_volume": 54931305.6765001,
        "trades": 124034
      },
      {
        "open_time_utc": "2026-11-08T20:00+00:00",
        "open": 75929.04,
        "high": 75943.13,
        "low": 73510.0,
        "close": 74851.44,
        "quote_volume": 386418289.7611732,
        "trades": 608835
      },
      {
        "open_time_utc": "2026-11-09T00:00+00:00",
        "open": 74851.44,
        "high": 75599.22,
        "low": 74485.6,
        "close": 74852.67,
        "quote_volume": 196437253.310983,
        "trades": 566117
      },
      {
        "open_time_utc": "2026-11-09T04:00+00:00",
        "open": 74852.68,
        "high": 75091.82,
        "low": 73772.03,
        "close": 73870.02,
        "quote_volume": 262638282.2344162,
        "trades": 498887
      },
      {
        "open_time_utc": "2026-11-09T08:00+00:00",
        "open": 73870.02,
        "high": 74818.26,
        "low": 73750.0,
        "close": 74372.01,
        "quote_volume": 233483962.4582451,
        "trades": 485372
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
        "price_usd": 74372.01,
        "pct_24h": -2.014,
        "volume_24h": 1184285658.2495782,
        "last_updated": null,
        "fetched_at_utc": "2026-11-09T12:05:32+00:00",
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
        "price_usd": 74322.0,
        "pct_24h": -2.08454,
        "volume_24h": 27945723510.0,
        "last_updated": "2026-11-09T12:03:54.000Z",
        "fetched_at_utc": "2026-11-09T12:05:32+00:00",
        "price_diff_pct": 0.06724303941764484,
        "pct_24h_diff": 0.07054000000000027,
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
        "fetched_at_utc": "2026-11-09T12:05:32+00:00",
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
    "symbol": "UNIUSDT",
    "base_asset": "UNI",
    "price": 6.78,
    "score": -1.5087148416645455,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 6.63825,
    "entry_high": 6.7471,
    "stop_loss": 6.492082142857142,
    "take_profit_1": 7.7809,
    "take_profit_2": 8.092136,
    "risk_reward_1": 5.425043620695789,
    "risk_reward_2": 6.976624292276457,
    "pct_24h": -3.341,
    "pct_3d": -2.4460431654676262,
    "pct_7d": -6.27591927011335,
    "quote_volume_24h": 34625932.86184,
    "trades_24h": 153320,
    "high_low_range_24h": 6.4603773584905655,
    "rsi_1h": 57.18654434250767,
    "rsi_4h": 39.761092150170676,
    "ema20_4h": 6.987804595815819,
    "ema50_4h": 7.068332346247473,
    "ema20_1d": 7.153889299709967,
    "ema50_1d": 7.185149420843429,
    "atr_4h": 0.17442857142857157,
    "macd_hist_4h": -0.028035281141504657,
    "volume_ratio_24h": 0.7059406647741915,
    "support_level": 6.625,
    "recent_low_4h_18": 6.625,
    "recent_high_4h_36": 7.82,
    "distance_to_support_pct": 2.3396226415094423,
    "binance_trade_url": "https://www.binance.com/en/trade/UNI_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AUNIUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=UNI",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=UNI",
    "invalidation": "跌破 6.4920821 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-03T12:00+00:00",
        "open": 7.189,
        "high": 7.407,
        "low": 7.168,
        "close": 7.35,
        "quote_volume": 12747620.10907,
        "trades": 44710
      },
      {
        "open_time_utc": "2026-11-03T16:00+00:00",
        "open": 7.351,
        "high": 7.353,
        "low": 7.191,
        "close": 7.223,
        "quote_volume": 3781508.89769,
        "trades": 18761
      },
      {
        "open_time_utc": "2026-11-03T20:00+00:00",
        "open": 7.224,
        "high": 7.305,
        "low": 7.135,
        "close": 7.22,
        "quote_volume": 4226522.57234,
        "trades": 19626
      },
      {
        "open_time_utc": "2026-11-04T00:00+00:00",
        "open": 7.221,
        "high": 7.255,
        "low": 6.941,
        "close": 7.106,
        "quote_volume": 8879423.62536,
        "trades": 44234
      },
      {
        "open_time_utc": "2026-11-04T04:00+00:00",
        "open": 7.104,
        "high": 7.548,
        "low": 7.087,
        "close": 7.473,
        "quote_volume": 14961205.58884,
        "trades": 45976
      },
      {
        "open_time_utc": "2026-11-04T08:00+00:00",
        "open": 7.475,
        "high": 7.55,
        "low": 7.429,
        "close": 7.439,
        "quote_volume": 8336429.21974,
        "trades": 24777
      },
      {
        "open_time_utc": "2026-11-04T12:00+00:00",
        "open": 7.438,
        "high": 7.75,
        "low": 7.255,
        "close": 7.67,
        "quote_volume": 20214169.55865,
        "trades": 66100
      },
      {
        "open_time_utc": "2026-11-04T16:00+00:00",
        "open": 7.67,
        "high": 7.785,
        "low": 7.541,
        "close": 7.547,
        "quote_volume": 7747780.37469,
        "trades": 41723
      },
      {
        "open_time_utc": "2026-11-04T20:00+00:00",
        "open": 7.547,
        "high": 7.82,
        "low": 7.533,
        "close": 7.627,
        "quote_volume": 7990269.91005,
        "trades": 30969
      },
      {
        "open_time_utc": "2026-11-05T00:00+00:00",
        "open": 7.626,
        "high": 7.818,
        "low": 7.6,
        "close": 7.708,
        "quote_volume": 7057049.81198,
        "trades": 28717
      },
      {
        "open_time_utc": "2026-11-05T04:00+00:00",
        "open": 7.706,
        "high": 7.754,
        "low": 7.545,
        "close": 7.588,
        "quote_volume": 9510246.2028,
        "trades": 26042
      },
      {
        "open_time_utc": "2026-11-05T08:00+00:00",
        "open": 7.586,
        "high": 7.659,
        "low": 7.377,
        "close": 7.431,
        "quote_volume": 9817402.23181,
        "trades": 24829
      },
      {
        "open_time_utc": "2026-11-05T12:00+00:00",
        "open": 7.43,
        "high": 7.43,
        "low": 6.587,
        "close": 6.776,
        "quote_volume": 43998539.29289,
        "trades": 110102
      },
      {
        "open_time_utc": "2026-11-05T16:00+00:00",
        "open": 6.776,
        "high": 6.965,
        "low": 6.717,
        "close": 6.85,
        "quote_volume": 20413628.06928,
        "trades": 91934
      },
      {
        "open_time_utc": "2026-11-05T20:00+00:00",
        "open": 6.849,
        "high": 6.892,
        "low": 6.717,
        "close": 6.816,
        "quote_volume": 9915575.84907,
        "trades": 40272
      },
      {
        "open_time_utc": "2026-11-06T00:00+00:00",
        "open": 6.817,
        "high": 7.031,
        "low": 6.812,
        "close": 6.974,
        "quote_volume": 7092508.06508,
        "trades": 34671
      },
      {
        "open_time_utc": "2026-11-06T04:00+00:00",
        "open": 6.972,
        "high": 7.073,
        "low": 6.86,
        "close": 7.067,
        "quote_volume": 5454945.07277,
        "trades": 25916
      },
      {
        "open_time_utc": "2026-11-06T08:00+00:00",
        "open": 7.066,
        "high": 7.095,
        "low": 6.965,
        "close": 6.996,
        "quote_volume": 6142046.28211,
        "trades": 25017
      },
      {
        "open_time_utc": "2026-11-06T12:00+00:00",
        "open": 6.996,
        "high": 7.132,
        "low": 6.886,
        "close": 6.954,
        "quote_volume": 8837514.15696,
        "trades": 43044
      },
      {
        "open_time_utc": "2026-11-06T16:00+00:00",
        "open": 6.954,
        "high": 6.977,
        "low": 6.861,
        "close": 6.895,
        "quote_volume": 3461363.6178,
        "trades": 21016
      },
      {
        "open_time_utc": "2026-11-06T20:00+00:00",
        "open": 6.895,
        "high": 6.985,
        "low": 6.863,
        "close": 6.889,
        "quote_volume": 1805081.44536,
        "trades": 11163
      },
      {
        "open_time_utc": "2026-11-07T00:00+00:00",
        "open": 6.889,
        "high": 7.021,
        "low": 6.88,
        "close": 7.02,
        "quote_volume": 3198982.70917,
        "trades": 12312
      },
      {
        "open_time_utc": "2026-11-07T04:00+00:00",
        "open": 7.021,
        "high": 7.062,
        "low": 6.986,
        "close": 7.026,
        "quote_volume": 2772448.19374,
        "trades": 13720
      },
      {
        "open_time_utc": "2026-11-07T08:00+00:00",
        "open": 7.027,
        "high": 7.07,
        "low": 6.973,
        "close": 7.049,
        "quote_volume": 2869587.74931,
        "trades": 14365
      },
      {
        "open_time_utc": "2026-11-07T12:00+00:00",
        "open": 7.049,
        "high": 7.105,
        "low": 6.967,
        "close": 7.022,
        "quote_volume": 3515686.98453,
        "trades": 16881
      },
      {
        "open_time_utc": "2026-11-07T16:00+00:00",
        "open": 7.022,
        "high": 7.216,
        "low": 7.011,
        "close": 7.141,
        "quote_volume": 3807511.38706,
        "trades": 15872
      },
      {
        "open_time_utc": "2026-11-07T20:00+00:00",
        "open": 7.14,
        "high": 7.233,
        "low": 7.044,
        "close": 7.226,
        "quote_volume": 4177036.52722,
        "trades": 16590
      },
      {
        "open_time_utc": "2026-11-08T00:00+00:00",
        "open": 7.225,
        "high": 7.245,
        "low": 7.086,
        "close": 7.125,
        "quote_volume": 5803461.35522,
        "trades": 18858
      },
      {
        "open_time_utc": "2026-11-08T04:00+00:00",
        "open": 7.124,
        "high": 7.147,
        "low": 7.048,
        "close": 7.102,
        "quote_volume": 2083886.76615,
        "trades": 8793
      },
      {
        "open_time_utc": "2026-11-08T08:00+00:00",
        "open": 7.102,
        "high": 7.103,
        "low": 7.01,
        "close": 7.038,
        "quote_volume": 2303584.15243,
        "trades": 8609
      },
      {
        "open_time_utc": "2026-11-08T12:00+00:00",
        "open": 7.039,
        "high": 7.053,
        "low": 6.951,
        "close": 7.007,
        "quote_volume": 2598086.15438,
        "trades": 12205
      },
      {
        "open_time_utc": "2026-11-08T16:00+00:00",
        "open": 7.007,
        "high": 7.042,
        "low": 6.942,
        "close": 7.02,
        "quote_volume": 1773019.71054,
        "trades": 8836
      },
      {
        "open_time_utc": "2026-11-08T20:00+00:00",
        "open": 7.021,
        "high": 7.022,
        "low": 6.625,
        "close": 6.791,
        "quote_volume": 10703865.98082,
        "trades": 43290
      },
      {
        "open_time_utc": "2026-11-09T00:00+00:00",
        "open": 6.791,
        "high": 6.991,
        "low": 6.744,
        "close": 6.934,
        "quote_volume": 6263195.7481,
        "trades": 27803
      },
      {
        "open_time_utc": "2026-11-09T04:00+00:00",
        "open": 6.935,
        "high": 6.973,
        "low": 6.658,
        "close": 6.703,
        "quote_volume": 6123268.71219,
        "trades": 28030
      },
      {
        "open_time_utc": "2026-11-09T08:00+00:00",
        "open": 6.703,
        "high": 6.871,
        "low": 6.646,
        "close": 6.78,
        "quote_volume": 7164008.96707,
        "trades": 32951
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
        "provider_asset_id": "UNIUSDT",
        "provider_symbol": "UNIUSDT",
        "price_usd": 6.78,
        "pct_24h": -3.341,
        "volume_24h": 34625932.86184,
        "last_updated": null,
        "fetched_at_utc": "2026-11-09T12:05:32+00:00",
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
        "price_usd": 6.77,
        "pct_24h": -3.60103,
        "volume_24h": 412750959.0,
        "last_updated": "2026-11-09T12:04:47.000Z",
        "fetched_at_utc": "2026-11-09T12:05:32+00:00",
        "price_diff_pct": 0.14749262536874153,
        "pct_24h_diff": 0.26003,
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
        "fetched_at_utc": "2026-11-09T12:05:32+00:00",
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
    "price": 2113.3,
    "score": -1.8954894856728934,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 2064.12,
    "entry_high": 2082.262,
    "stop_loss": 2029.1,
    "take_profit_1": 2437.75,
    "take_profit_2": 2535.26,
    "risk_reward_1": 8.26833140550228,
    "risk_reward_2": 10.479893855888992,
    "pct_24h": -5.616,
    "pct_3d": -5.61200562763794,
    "pct_7d": -7.547400932706861,
    "quote_volume_24h": 802265193.494692,
    "trades_24h": 2926797,
    "high_low_range_24h": 9.029126213592242,
    "rsi_1h": 44.54094292803973,
    "rsi_4h": 19.714167547447047,
    "ema20_4h": 2208.7389581629277,
    "ema50_4h": 2253.4352122976793,
    "ema20_1d": 2308.1982501754524,
    "ema50_1d": 2381.2325301223195,
    "atr_4h": 31.80285714285713,
    "macd_hist_4h": -13.519782206471312,
    "volume_ratio_24h": 1.6643939195277926,
    "support_level": 2060.0,
    "recent_low_4h_18": 2060.0,
    "recent_high_4h_36": 2450.0,
    "distance_to_support_pct": 2.5873786407767163,
    "binance_trade_url": "https://www.binance.com/en/trade/ETH_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ETH",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ETH",
    "invalidation": "跌破 2029.1 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-06T12:00+00:00",
        "open": 2243.87,
        "high": 2251.0,
        "low": 2210.0,
        "close": 2230.71,
        "quote_volume": 122128121.095463,
        "trades": 515861
      },
      {
        "open_time_utc": "2026-11-06T16:00+00:00",
        "open": 2230.7,
        "high": 2238.34,
        "low": 2216.78,
        "close": 2235.79,
        "quote_volume": 53424614.000412,
        "trades": 288422
      },
      {
        "open_time_utc": "2026-11-06T20:00+00:00",
        "open": 2235.79,
        "high": 2254.26,
        "low": 2225.36,
        "close": 2238.67,
        "quote_volume": 44356648.990599,
        "trades": 137740
      },
      {
        "open_time_utc": "2026-11-07T00:00+00:00",
        "open": 2238.66,
        "high": 2250.74,
        "low": 2238.66,
        "close": 2245.11,
        "quote_volume": 28820476.953365,
        "trades": 128423
      },
      {
        "open_time_utc": "2026-11-07T04:00+00:00",
        "open": 2245.12,
        "high": 2249.88,
        "low": 2240.43,
        "close": 2245.99,
        "quote_volume": 20706644.292582,
        "trades": 71500
      },
      {
        "open_time_utc": "2026-11-07T08:00+00:00",
        "open": 2245.98,
        "high": 2251.54,
        "low": 2242.16,
        "close": 2245.3,
        "quote_volume": 21324142.31035,
        "trades": 83186
      },
      {
        "open_time_utc": "2026-11-07T12:00+00:00",
        "open": 2245.3,
        "high": 2248.11,
        "low": 2232.31,
        "close": 2237.28,
        "quote_volume": 27596776.220211,
        "trades": 95663
      },
      {
        "open_time_utc": "2026-11-07T16:00+00:00",
        "open": 2237.29,
        "high": 2239.71,
        "low": 2229.92,
        "close": 2235.57,
        "quote_volume": 19329538.775744,
        "trades": 64781
      },
      {
        "open_time_utc": "2026-11-07T20:00+00:00",
        "open": 2235.57,
        "high": 2241.37,
        "low": 2223.15,
        "close": 2240.24,
        "quote_volume": 28841162.19148,
        "trades": 103094
      },
      {
        "open_time_utc": "2026-11-08T00:00+00:00",
        "open": 2240.24,
        "high": 2240.24,
        "low": 2229.56,
        "close": 2238.24,
        "quote_volume": 21488498.772505,
        "trades": 69744
      },
      {
        "open_time_utc": "2026-11-08T04:00+00:00",
        "open": 2238.25,
        "high": 2242.49,
        "low": 2232.69,
        "close": 2241.41,
        "quote_volume": 17358359.610342,
        "trades": 54200
      },
      {
        "open_time_utc": "2026-11-08T08:00+00:00",
        "open": 2241.41,
        "high": 2243.37,
        "low": 2233.48,
        "close": 2240.44,
        "quote_volume": 17008794.212979,
        "trades": 105347
      },
      {
        "open_time_utc": "2026-11-08T12:00+00:00",
        "open": 2240.44,
        "high": 2246.0,
        "low": 2235.66,
        "close": 2242.02,
        "quote_volume": 22022088.722326,
        "trades": 76836
      },
      {
        "open_time_utc": "2026-11-08T16:00+00:00",
        "open": 2242.03,
        "high": 2243.56,
        "low": 2225.0,
        "close": 2232.42,
        "quote_volume": 21809301.026761,
        "trades": 101105
      },
      {
        "open_time_utc": "2026-11-08T20:00+00:00",
        "open": 2232.42,
        "high": 2232.43,
        "low": 2060.0,
        "close": 2127.46,
        "quote_volume": 319716261.768781,
        "trades": 957069
      },
      {
        "open_time_utc": "2026-11-09T00:00+00:00",
        "open": 2127.46,
        "high": 2160.5,
        "low": 2117.67,
        "close": 2140.77,
        "quote_volume": 119448489.80761,
        "trades": 611575
      },
      {
        "open_time_utc": "2026-11-09T04:00+00:00",
        "open": 2140.78,
        "high": 2146.75,
        "low": 2083.1,
        "close": 2094.01,
        "quote_volume": 171924516.389144,
        "trades": 610640
      },
      {
        "open_time_utc": "2026-11-09T08:00+00:00",
        "open": 2094.02,
        "high": 2133.84,
        "low": 2089.42,
        "close": 2113.3,
        "quote_volume": 146697281.002352,
        "trades": 560474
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
    "data_quality_message": "DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_OK",
        "provider_asset_id": "ETHUSDT",
        "provider_symbol": "ETHUSDT",
        "price_usd": 2113.3,
        "pct_24h": -5.616,
        "volume_24h": 802265193.494692,
        "last_updated": null,
        "fetched_at_utc": "2026-11-09T12:05:32+00:00",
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
        "provider_symbol": "ETH",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-11-09T12:05:32+00:00",
        "price_diff_pct": null,
        "pct_24h_diff": null,
        "volume_note": "External provider data unavailable.",
        "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
        "blocking": false,
        "identity_status": "UNCONFIRMED",
        "issues": [
          {
            "provider": "CoinGecko",
            "code": "EXTERNAL_PROVIDER_RATE_LIMITED",
            "severity": "WARNING",
            "blocking": false,
            "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
            "context": {}
          }
        ]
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
        "fetched_at_utc": "2026-11-09T12:05:32+00:00",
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
        "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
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
