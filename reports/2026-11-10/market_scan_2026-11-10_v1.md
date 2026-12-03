---
created: 2026-11-10 20:06:41 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: 9dbd7ed06690
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-11-10 20:06:41 CST
- Run ID：`20261110_120503_8a7dab38`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：9dbd7ed06690
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-11-10T12:05:21.807000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-1.8844902103728356; ETH 7d=-5.239006075560637.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- PEPEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- AVAXUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- UNIUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=uniswap&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=solana&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=zcash&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ripple&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `PEPE` | `WAIT_PULLBACK` | 趋势中，等回调入场 | 5.10825e-06 - 5.2619643e-06 | 4.7083e-06 | 6.1387214e-06 | 6.6155286e-06 或跌破 4h 关键支撑 | 2.00-3.00 | 只等回调 |
| 2 | `AVAX` | `REJECT` | 趋势中，等回调入场 | 8.0249 - 8.2444 | 7.6564 | 9.1142 | 9.5693 或跌破 4h 关键支撑 | 2.05-3.00 | 只观察 |
| 3 | `BNB` | `REJECT` | 回踩支撑/4h EMA 附近 | 674.66 - 678.64 | 663.21 | 719.80 | 748.60 或跌破 4h 关键支撑 | 3.21-5.35 | 只观察 |
| 4 | `BTC` | `REJECT` | 回踩支撑/4h EMA 附近 | 73,657.02 - 74,133.68 | 72,407.35 | 80,790.03 | 84,021.63 或跌破 4h 关键支撑 | 4.63-6.81 | 只观察 |
| 5 | `UNI` | `REJECT` | 趋势中，等回调入场 | 6.7300 - 6.8915 | 6.5256 | 7.7809 | 8.0921 或跌破 4h 关键支撑 | 3.40-4.49 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `PEPE` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.38% | 0.17 pts | EXTERNAL_IDENTITY_AMBIGUOUS, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `AVAX` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.04% | 0.13 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `BNB` | DEGRADED (DATA_WARNING) | UNCONFIRMED | n/a | n/a | EXTERNAL_PROVIDER_RATE_LIMITED, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `BTC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | n/a | n/a | EXTERNAL_PROVIDER_RATE_LIMITED, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `UNI` | DEGRADED (DATA_WARNING) | UNCONFIRMED | n/a | n/a | EXTERNAL_PROVIDER_RATE_LIMITED, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=uniswap&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. PEPE `PEPEUSDT`

![PEPEUSDT evidence chart](charts/9dbd7ed06690_PEPEUSDT.svg)

- 入选原因：趋势中，等回调入场；24h +4.54%，7d +8.37%，4h RSI 66.67，24h 成交额 $67.8M。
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
| Binance | DATA_OK | CONFIRMED | no | PEPEUSDT | 5.31e-06 | +4.54% | $67.8M | 0.00% | 0.00 pts | 2026-11-10T12:05:57+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | pepe | 5.29e-06 | +4.72% | $451.6M | 0.38% | 0.17 pts | 2026-11-10T12:04:50.000Z | EXTERNAL_IDENTITY_AMBIGUOUS | [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-10T12:05:57+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 5.31e-06 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +4.54% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +8.37% | 判断短线趋势是否延续 |
| 4h EMA20 | 5.0933269e-06 | 判断短期趋势支撑 |
| 4h EMA50 | 4.9877655e-06 | 判断中期趋势支撑 |
| 1d EMA20 | 4.7551874e-06 | 判断日线趋势 |
| 1d EMA50 | 4.4219269e-06 | 判断日线趋势 |
| 4h RSI14 | 66.67 | 判断是否过热/过弱 |
| 4h ATR14 | 1.9214286e-07 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 4.78e-06 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 5.4e-06 | TP/压力参考 |
| 支撑位 | 5.0933269e-06 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `5.0933269e-06`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `5.10825e-06 - 5.2619643e-06`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `4.7083e-06`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `6.1387214e-06`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `6.6155286e-06`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-08T20:00+00:00 | 5.07e-06 | 5.12e-06 | 4.8e-06 | 4.96e-06 | $18.5M | 69335 |
| 2026-11-09T00:00+00:00 | 4.95e-06 | 5.19e-06 | 4.93e-06 | 5.07e-06 | $12.0M | 48417 |
| 2026-11-09T04:00+00:00 | 5.07e-06 | 5.1e-06 | 4.94e-06 | 5e-06 | $10.5M | 31077 |
| 2026-11-09T08:00+00:00 | 5.01e-06 | 5.24e-06 | 4.98e-06 | 5.02e-06 | $15.1M | 49396 |
| 2026-11-09T12:00+00:00 | 5.03e-06 | 5.35e-06 | 5.02e-06 | 5.32e-06 | $19.7M | 53740 |
| 2026-11-09T16:00+00:00 | 5.32e-06 | 5.4e-06 | 5.1e-06 | 5.13e-06 | $12.2M | 40538 |
| 2026-11-09T20:00+00:00 | 5.12e-06 | 5.17e-06 | 5.06e-06 | 5.12e-06 | $7.3M | 23409 |
| 2026-11-10T00:00+00:00 | 5.13e-06 | 5.17e-06 | 5.1e-06 | 5.16e-06 | $5.4M | 14623 |
| 2026-11-10T04:00+00:00 | 5.16e-06 | 5.37e-06 | 5.15e-06 | 5.35e-06 | $13.9M | 35133 |
| 2026-11-10T08:00+00:00 | 5.35e-06 | 5.38e-06 | 5.25e-06 | 5.31e-06 | $9.1M | 29209 |

### 2. AVAX `AVAXUSDT`

![AVAXUSDT evidence chart](charts/9dbd7ed06690_AVAXUSDT.svg)

- 入选原因：趋势中，等回调入场；24h +3.05%，7d -3.77%，4h RSI 52.10，24h 成交额 $64.2M。
- 交易失效条件：跌破 7.656405 或 4h 收盘重新失守关键支撑。
- 主要风险：成交量突增，可能是事件驱动；日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/AVAX_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AAVAXUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=AVAX)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=AVAX)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | AVAXUSDT | 8.3130 | +3.05% | $64.2M | 0.00% | 0.00 pts | 2026-11-10T12:05:57+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | avalanche-2 | 8.3100 | +3.18% | $572.1M | 0.04% | 0.13 pts | 2026-11-10T12:04:50.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-10T12:05:57+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 8.3130 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +3.05% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -3.77% | 判断短线趋势是否延续 |
| 4h EMA20 | 8.3597 | 判断短期趋势支撑 |
| 4h EMA50 | 8.4255 | 判断中期趋势支撑 |
| 1d EMA20 | 8.7419 | 判断日线趋势 |
| 1d EMA50 | 9.0446 | 判断日线趋势 |
| 4h RSI14 | 52.10 | 判断是否过热/过弱 |
| 4h ATR14 | 0.27443 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 7.7730 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 9.1600 | TP/压力参考 |
| 支撑位 | 7.7730 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `7.7730`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `8.0249 - 8.2444`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `7.6564`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `9.1142`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `9.5693`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-08T20:00+00:00 | 8.2100 | 8.2240 | 7.7730 | 7.9360 | $4.7M | 59730 |
| 2026-11-09T00:00+00:00 | 7.9360 | 8.1080 | 7.8930 | 8.0290 | $1.5M | 27594 |
| 2026-11-09T04:00+00:00 | 8.0290 | 8.0560 | 7.8140 | 7.8390 | $1.9M | 34232 |
| 2026-11-09T08:00+00:00 | 7.8390 | 8.0920 | 7.8370 | 8.0340 | $1.8M | 24250 |
| 2026-11-09T12:00+00:00 | 8.0340 | 9.0030 | 8.0340 | 8.9970 | $33.2M | 179520 |
| 2026-11-09T16:00+00:00 | 8.9970 | 9.0140 | 8.4870 | 8.5630 | $8.1M | 62778 |
| 2026-11-09T20:00+00:00 | 8.5620 | 8.7590 | 8.5460 | 8.6560 | $7.1M | 64087 |
| 2026-11-10T00:00+00:00 | 8.6560 | 8.7470 | 8.5660 | 8.5700 | $5.9M | 51382 |
| 2026-11-10T04:00+00:00 | 8.5700 | 8.6210 | 8.4510 | 8.4640 | $4.1M | 34049 |
| 2026-11-10T08:00+00:00 | 8.4650 | 8.4990 | 8.2600 | 8.3130 | $5.7M | 55292 |

### 3. BNB `BNBUSDT`

![BNBUSDT evidence chart](charts/9dbd7ed06690_BNBUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +0.56%，7d -1.84%，4h RSI 43.78，24h 成交额 $67.7M。
- 交易失效条件：跌破 663.21035 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/BNB_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ABNBUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=BNB)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=BNB)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | BNBUSDT | 688.70 | +0.56% | $67.7M | 0.00% | 0.00 pts | 2026-11-10T12:05:57+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-10T12:05:57+00:00 | EXTERNAL_PROVIDER_RATE_LIMITED | Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429 |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-10T12:05:57+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 688.70 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +0.56% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -1.84% | 判断短线趋势是否延续 |
| 4h EMA20 | 691.58 | 判断短期趋势支撑 |
| 4h EMA50 | 698.27 | 判断中期趋势支撑 |
| 1d EMA20 | 711.43 | 判断日线趋势 |
| 1d EMA50 | 721.73 | 判断日线趋势 |
| 4h RSI14 | 43.78 | 判断是否过热/过弱 |
| 4h ATR14 | 7.6157 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 673.31 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 723.42 | TP/压力参考 |
| 支撑位 | 673.31 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `673.31`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `674.66 - 678.64`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `663.21`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `719.80`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `748.60`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-08T20:00+00:00 | 697.97 | 698.32 | 678.37 | 685.21 | $40.6M | 165861 |
| 2026-11-09T00:00+00:00 | 685.21 | 691.81 | 683.33 | 687.86 | $11.6M | 130160 |
| 2026-11-09T04:00+00:00 | 687.87 | 689.60 | 673.31 | 676.00 | $21.6M | 137871 |
| 2026-11-09T08:00+00:00 | 676.00 | 687.00 | 675.01 | 683.47 | $11.6M | 102385 |
| 2026-11-09T12:00+00:00 | 683.48 | 691.80 | 683.30 | 690.96 | $12.6M | 100240 |
| 2026-11-09T16:00+00:00 | 690.97 | 690.98 | 684.80 | 688.17 | $8.6M | 72336 |
| 2026-11-09T20:00+00:00 | 688.17 | 691.50 | 687.38 | 691.44 | $15.1M | 40042 |
| 2026-11-10T00:00+00:00 | 691.43 | 692.64 | 687.50 | 689.16 | $9.0M | 132862 |
| 2026-11-10T04:00+00:00 | 689.17 | 692.50 | 688.90 | 691.09 | $10.3M | 60880 |
| 2026-11-10T08:00+00:00 | 691.10 | 691.37 | 687.00 | 688.70 | $12.3M | 87004 |

### 4. BTC `BTCUSDT`

![BTCUSDT evidence chart](charts/9dbd7ed06690_BTCUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -0.14%，7d -3.88%，4h RSI 38.81，24h 成交额 $880.4M。
- 交易失效条件：跌破 72407.35 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/BTC_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=BTC)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=BTC)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | BTCUSDT | 74,420.01 | -0.14% | $880.4M | 0.00% | 0.00 pts | 2026-11-10T12:05:57+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-10T12:05:57+00:00 | EXTERNAL_PROVIDER_RATE_LIMITED | Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429 |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-10T12:05:57+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 74,420.01 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -0.14% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -3.88% | 判断短线趋势是否延续 |
| 4h EMA20 | 75,341.54 | 判断短期趋势支撑 |
| 4h EMA50 | 76,440.47 | 判断中期趋势支撑 |
| 1d EMA20 | 78,216.54 | 判断日线趋势 |
| 1d EMA50 | 79,329.54 | 判断日线趋势 |
| 4h RSI14 | 38.81 | 判断是否过热/过弱 |
| 4h ATR14 | 890.98 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 73,510.00 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 81,196.01 | TP/压力参考 |
| 支撑位 | 73,510.00 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `73,510.00`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `73,657.02 - 74,133.68`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `72,407.35`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `80,790.03`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `84,021.63`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-08T20:00+00:00 | 75,929.04 | 75,943.13 | 73,510.00 | 74,851.44 | $386.4M | 608835 |
| 2026-11-09T00:00+00:00 | 74,851.44 | 75,599.22 | 74,485.60 | 74,852.67 | $196.4M | 566117 |
| 2026-11-09T04:00+00:00 | 74,852.68 | 75,091.82 | 73,772.03 | 73,870.02 | $262.6M | 498887 |
| 2026-11-09T08:00+00:00 | 73,870.02 | 74,818.26 | 73,750.00 | 74,372.01 | $233.5M | 485372 |
| 2026-11-09T12:00+00:00 | 74,372.00 | 75,568.18 | 74,356.01 | 75,533.53 | $244.7M | 524222 |
| 2026-11-09T16:00+00:00 | 75,533.54 | 75,545.71 | 74,416.45 | 74,878.01 | $134.3M | 389414 |
| 2026-11-09T20:00+00:00 | 74,878.01 | 75,397.28 | 74,675.88 | 75,368.41 | $100.1M | 231465 |
| 2026-11-10T00:00+00:00 | 75,368.41 | 75,442.01 | 74,379.05 | 74,562.23 | $137.3M | 373991 |
| 2026-11-10T04:00+00:00 | 74,562.23 | 74,996.01 | 74,543.62 | 74,848.60 | $112.8M | 339880 |
| 2026-11-10T08:00+00:00 | 74,848.60 | 74,890.01 | 74,115.65 | 74,420.01 | $152.9M | 553183 |

### 5. UNI `UNIUSDT`

![UNIUSDT evidence chart](charts/9dbd7ed06690_UNIUSDT.svg)

- 入选原因：趋势中，等回调入场；24h +1.97%，7d -4.56%，4h RSI 43.91，24h 成交额 $32.6M。
- 交易失效条件：跌破 6.525625 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=uniswap&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/UNI_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AUNIUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=UNI)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=UNI)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | UNIUSDT | 6.9420 | +1.97% | $32.6M | 0.00% | 0.00 pts | 2026-11-10T12:05:57+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-10T12:05:57+00:00 | EXTERNAL_PROVIDER_RATE_LIMITED | Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=uniswap&price_change_percentage=24h&per_page=1&page=1: HTTP 429 |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-10T12:05:57+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 6.9420 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +1.97% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -4.56% | 判断短线趋势是否延续 |
| 4h EMA20 | 6.9877 | 判断短期趋势支撑 |
| 4h EMA50 | 7.0486 | 判断中期趋势支撑 |
| 1d EMA20 | 7.1379 | 判断日线趋势 |
| 1d EMA50 | 7.1773 | 判断日线趋势 |
| 4h RSI14 | 43.91 | 判断是否过热/过弱 |
| 4h ATR14 | 0.20193 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 6.6250 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 7.8200 | TP/压力参考 |
| 支撑位 | 6.6250 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `6.6250`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `6.7300 - 6.8915`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `6.5256`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `7.7809`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `8.0921`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-08T20:00+00:00 | 7.0210 | 7.0220 | 6.6250 | 6.7910 | $10.7M | 43290 |
| 2026-11-09T00:00+00:00 | 6.7910 | 6.9910 | 6.7440 | 6.9340 | $6.3M | 27803 |
| 2026-11-09T04:00+00:00 | 6.9350 | 6.9730 | 6.6580 | 6.7030 | $6.1M | 28030 |
| 2026-11-09T08:00+00:00 | 6.7030 | 6.8710 | 6.6460 | 6.7800 | $7.2M | 32951 |
| 2026-11-09T12:00+00:00 | 6.7790 | 7.0070 | 6.7650 | 6.9880 | $5.7M | 25554 |
| 2026-11-09T16:00+00:00 | 6.9880 | 7.1100 | 6.8610 | 7.0720 | $6.5M | 28616 |
| 2026-11-09T20:00+00:00 | 7.0700 | 7.1080 | 6.9620 | 6.9860 | $3.6M | 16813 |
| 2026-11-10T00:00+00:00 | 6.9850 | 7.0630 | 6.8710 | 6.9110 | $4.4M | 17718 |
| 2026-11-10T04:00+00:00 | 6.9100 | 7.1370 | 6.8920 | 7.0460 | $7.0M | 24509 |
| 2026-11-10T08:00+00:00 | 7.0460 | 7.0840 | 6.9090 | 6.9420 | $5.3M | 21904 |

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
    "price": 5.31e-06,
    "score": 54.114842871074,
    "setup": "趋势中，等回调入场",
    "verdict": "只等回调",
    "entry_low": 5.10825e-06,
    "entry_high": 5.261964285714286e-06,
    "stop_loss": 4.7083e-06,
    "take_profit_1": 6.1387214285714275e-06,
    "take_profit_2": 6.61552857142857e-06,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 4.545,
    "pct_3d": 8.146639511201649,
    "pct_7d": 8.367346938775523,
    "quote_volume_24h": 67754660.2983151,
    "trades_24h": 196578,
    "high_low_range_24h": 7.569721115537842,
    "rsi_1h": 72.50000000000011,
    "rsi_4h": 66.66666666666671,
    "ema20_4h": 5.093326936495863e-06,
    "ema50_4h": 4.987765497196886e-06,
    "ema20_1d": 4.755187428303712e-06,
    "ema50_1d": 4.4219268511367146e-06,
    "atr_4h": 1.9214285714285718e-07,
    "macd_hist_4h": 2.9828608404699785e-08,
    "volume_ratio_24h": 1.268606135444285,
    "support_level": 5.093326936495863e-06,
    "recent_low_4h_18": 4.78e-06,
    "recent_high_4h_36": 5.4e-06,
    "distance_to_support_pct": 4.2540576367007255,
    "binance_trade_url": "https://www.binance.com/en/trade/PEPE_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=PEPE",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=PEPE",
    "invalidation": "跌破 4.7083e-06 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-09T12:00+00:00",
        "open": 5.03e-06,
        "high": 5.35e-06,
        "low": 5.02e-06,
        "close": 5.32e-06,
        "quote_volume": 19716255.98826846,
        "trades": 53740
      },
      {
        "open_time_utc": "2026-11-09T16:00+00:00",
        "open": 5.32e-06,
        "high": 5.4e-06,
        "low": 5.1e-06,
        "close": 5.13e-06,
        "quote_volume": 12184162.64426942,
        "trades": 40538
      },
      {
        "open_time_utc": "2026-11-09T20:00+00:00",
        "open": 5.12e-06,
        "high": 5.17e-06,
        "low": 5.06e-06,
        "close": 5.12e-06,
        "quote_volume": 7260820.34889204,
        "trades": 23409
      },
      {
        "open_time_utc": "2026-11-10T00:00+00:00",
        "open": 5.13e-06,
        "high": 5.17e-06,
        "low": 5.1e-06,
        "close": 5.16e-06,
        "quote_volume": 5378085.77730887,
        "trades": 14623
      },
      {
        "open_time_utc": "2026-11-10T04:00+00:00",
        "open": 5.16e-06,
        "high": 5.37e-06,
        "low": 5.15e-06,
        "close": 5.35e-06,
        "quote_volume": 13930953.15204962,
        "trades": 35133
      },
      {
        "open_time_utc": "2026-11-10T08:00+00:00",
        "open": 5.35e-06,
        "high": 5.38e-06,
        "low": 5.25e-06,
        "close": 5.31e-06,
        "quote_volume": 9084458.84000022,
        "trades": 29209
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
        "price_usd": 5.31e-06,
        "pct_24h": 4.545,
        "volume_24h": 67754660.2983151,
        "last_updated": null,
        "fetched_at_utc": "2026-11-10T12:05:57+00:00",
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
        "price_usd": 5.29e-06,
        "pct_24h": 4.71874,
        "volume_24h": 451645760.0,
        "last_updated": "2026-11-10T12:04:50.000Z",
        "fetched_at_utc": "2026-11-10T12:05:57+00:00",
        "price_diff_pct": 0.3766478342749493,
        "pct_24h_diff": 0.17374000000000045,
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
        "fetched_at_utc": "2026-11-10T12:05:57+00:00",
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
    "action": "WAIT_PULLBACK",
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
    "symbol": "AVAXUSDT",
    "base_asset": "AVAX",
    "price": 8.313,
    "score": 12.70238020368829,
    "setup": "趋势中，等回调入场",
    "verdict": "只观察",
    "entry_low": 8.02485,
    "entry_high": 8.244392857142858,
    "stop_loss": 7.6564049999999995,
    "take_profit_1": 9.1142,
    "take_profit_2": 9.569270714285715,
    "risk_reward_1": 2.0484000818517623,
    "risk_reward_2": 3.0,
    "pct_24h": 3.05,
    "pct_3d": 0.9226660191817393,
    "pct_7d": -3.7735849056603654,
    "quote_volume_24h": 64183122.02399,
    "trades_24h": 448268,
    "high_low_range_24h": 11.891757696127115,
    "rsi_1h": 17.366412213740418,
    "rsi_4h": 52.10428305400375,
    "ema20_4h": 8.359651758837979,
    "ema50_4h": 8.42545871286947,
    "ema20_1d": 8.741902836960445,
    "ema50_1d": 9.044593628681728,
    "atr_4h": 0.2744285714285713,
    "macd_hist_4h": 0.04086853804991843,
    "volume_ratio_24h": 5.573031059431377,
    "support_level": 7.773,
    "recent_low_4h_18": 7.773,
    "recent_high_4h_36": 9.16,
    "distance_to_support_pct": 6.94712466229257,
    "binance_trade_url": "https://www.binance.com/en/trade/AVAX_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AAVAXUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=AVAX",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=AVAX",
    "invalidation": "跌破 7.656405 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-04T12:00+00:00",
        "open": 8.669,
        "high": 9.16,
        "low": 8.615,
        "close": 8.947,
        "quote_volume": 5701604.54596,
        "trades": 49877
      },
      {
        "open_time_utc": "2026-11-04T16:00+00:00",
        "open": 8.948,
        "high": 8.992,
        "low": 8.716,
        "close": 8.719,
        "quote_volume": 2163911.50244,
        "trades": 25595
      },
      {
        "open_time_utc": "2026-11-04T20:00+00:00",
        "open": 8.718,
        "high": 8.828,
        "low": 8.698,
        "close": 8.738,
        "quote_volume": 1478598.28159,
        "trades": 13498
      },
      {
        "open_time_utc": "2026-11-05T00:00+00:00",
        "open": 8.738,
        "high": 8.861,
        "low": 8.638,
        "close": 8.777,
        "quote_volume": 1798493.21565,
        "trades": 22291
      },
      {
        "open_time_utc": "2026-11-05T04:00+00:00",
        "open": 8.776,
        "high": 8.824,
        "low": 8.722,
        "close": 8.739,
        "quote_volume": 1103915.54481,
        "trades": 14703
      },
      {
        "open_time_utc": "2026-11-05T08:00+00:00",
        "open": 8.74,
        "high": 8.81,
        "low": 8.726,
        "close": 8.751,
        "quote_volume": 760035.07359,
        "trades": 10666
      },
      {
        "open_time_utc": "2026-11-05T12:00+00:00",
        "open": 8.75,
        "high": 8.751,
        "low": 8.134,
        "close": 8.197,
        "quote_volume": 5331769.77792,
        "trades": 45481
      },
      {
        "open_time_utc": "2026-11-05T16:00+00:00",
        "open": 8.196,
        "high": 8.447,
        "low": 8.156,
        "close": 8.403,
        "quote_volume": 4240018.17458,
        "trades": 45123
      },
      {
        "open_time_utc": "2026-11-05T20:00+00:00",
        "open": 8.403,
        "high": 8.445,
        "low": 8.084,
        "close": 8.174,
        "quote_volume": 1973521.49972,
        "trades": 27631
      },
      {
        "open_time_utc": "2026-11-06T00:00+00:00",
        "open": 8.175,
        "high": 8.348,
        "low": 8.172,
        "close": 8.295,
        "quote_volume": 1823246.67546,
        "trades": 15159
      },
      {
        "open_time_utc": "2026-11-06T04:00+00:00",
        "open": 8.295,
        "high": 8.329,
        "low": 8.198,
        "close": 8.256,
        "quote_volume": 805405.07441,
        "trades": 11249
      },
      {
        "open_time_utc": "2026-11-06T08:00+00:00",
        "open": 8.254,
        "high": 8.411,
        "low": 8.24,
        "close": 8.389,
        "quote_volume": 1700652.93532,
        "trades": 14014
      },
      {
        "open_time_utc": "2026-11-06T12:00+00:00",
        "open": 8.39,
        "high": 8.476,
        "low": 8.288,
        "close": 8.414,
        "quote_volume": 2828644.246,
        "trades": 40270
      },
      {
        "open_time_utc": "2026-11-06T16:00+00:00",
        "open": 8.414,
        "high": 8.454,
        "low": 8.344,
        "close": 8.402,
        "quote_volume": 2002968.11625,
        "trades": 21703
      },
      {
        "open_time_utc": "2026-11-06T20:00+00:00",
        "open": 8.402,
        "high": 8.447,
        "low": 8.333,
        "close": 8.343,
        "quote_volume": 741928.14563,
        "trades": 11715
      },
      {
        "open_time_utc": "2026-11-07T00:00+00:00",
        "open": 8.343,
        "high": 8.358,
        "low": 8.259,
        "close": 8.307,
        "quote_volume": 526064.45132,
        "trades": 7495
      },
      {
        "open_time_utc": "2026-11-07T04:00+00:00",
        "open": 8.308,
        "high": 8.37,
        "low": 8.289,
        "close": 8.344,
        "quote_volume": 842602.24334,
        "trades": 7902
      },
      {
        "open_time_utc": "2026-11-07T08:00+00:00",
        "open": 8.343,
        "high": 8.359,
        "low": 8.263,
        "close": 8.274,
        "quote_volume": 860888.65241,
        "trades": 9923
      },
      {
        "open_time_utc": "2026-11-07T12:00+00:00",
        "open": 8.275,
        "high": 8.29,
        "low": 8.185,
        "close": 8.217,
        "quote_volume": 571551.3256,
        "trades": 9579
      },
      {
        "open_time_utc": "2026-11-07T16:00+00:00",
        "open": 8.217,
        "high": 8.271,
        "low": 8.18,
        "close": 8.205,
        "quote_volume": 1283539.12477,
        "trades": 9470
      },
      {
        "open_time_utc": "2026-11-07T20:00+00:00",
        "open": 8.204,
        "high": 8.238,
        "low": 8.134,
        "close": 8.233,
        "quote_volume": 506984.13613,
        "trades": 10631
      },
      {
        "open_time_utc": "2026-11-08T00:00+00:00",
        "open": 8.232,
        "high": 8.232,
        "low": 8.155,
        "close": 8.2,
        "quote_volume": 414998.9743,
        "trades": 6966
      },
      {
        "open_time_utc": "2026-11-08T04:00+00:00",
        "open": 8.201,
        "high": 8.213,
        "low": 8.16,
        "close": 8.198,
        "quote_volume": 760910.79642,
        "trades": 10304
      },
      {
        "open_time_utc": "2026-11-08T08:00+00:00",
        "open": 8.197,
        "high": 8.213,
        "low": 8.125,
        "close": 8.193,
        "quote_volume": 965676.39929,
        "trades": 14157
      },
      {
        "open_time_utc": "2026-11-08T12:00+00:00",
        "open": 8.194,
        "high": 8.255,
        "low": 8.146,
        "close": 8.248,
        "quote_volume": 842853.92016,
        "trades": 13784
      },
      {
        "open_time_utc": "2026-11-08T16:00+00:00",
        "open": 8.249,
        "high": 8.273,
        "low": 8.143,
        "close": 8.21,
        "quote_volume": 911372.32068,
        "trades": 12061
      },
      {
        "open_time_utc": "2026-11-08T20:00+00:00",
        "open": 8.21,
        "high": 8.224,
        "low": 7.773,
        "close": 7.936,
        "quote_volume": 4697154.91927,
        "trades": 59730
      },
      {
        "open_time_utc": "2026-11-09T00:00+00:00",
        "open": 7.936,
        "high": 8.108,
        "low": 7.893,
        "close": 8.029,
        "quote_volume": 1534091.97417,
        "trades": 27594
      },
      {
        "open_time_utc": "2026-11-09T04:00+00:00",
        "open": 8.029,
        "high": 8.056,
        "low": 7.814,
        "close": 7.839,
        "quote_volume": 1894551.09919,
        "trades": 34232
      },
      {
        "open_time_utc": "2026-11-09T08:00+00:00",
        "open": 7.839,
        "high": 8.092,
        "low": 7.837,
        "close": 8.034,
        "quote_volume": 1823291.15797,
        "trades": 24250
      },
      {
        "open_time_utc": "2026-11-09T12:00+00:00",
        "open": 8.034,
        "high": 9.003,
        "low": 8.034,
        "close": 8.997,
        "quote_volume": 33194147.09884,
        "trades": 179520
      },
      {
        "open_time_utc": "2026-11-09T16:00+00:00",
        "open": 8.997,
        "high": 9.014,
        "low": 8.487,
        "close": 8.563,
        "quote_volume": 8079570.83962,
        "trades": 62778
      },
      {
        "open_time_utc": "2026-11-09T20:00+00:00",
        "open": 8.562,
        "high": 8.759,
        "low": 8.546,
        "close": 8.656,
        "quote_volume": 7103177.96721,
        "trades": 64087
      },
      {
        "open_time_utc": "2026-11-10T00:00+00:00",
        "open": 8.656,
        "high": 8.747,
        "low": 8.566,
        "close": 8.57,
        "quote_volume": 5901273.1613,
        "trades": 51382
      },
      {
        "open_time_utc": "2026-11-10T04:00+00:00",
        "open": 8.57,
        "high": 8.621,
        "low": 8.451,
        "close": 8.464,
        "quote_volume": 4096418.42953,
        "trades": 34049
      },
      {
        "open_time_utc": "2026-11-10T08:00+00:00",
        "open": 8.465,
        "high": 8.499,
        "low": 8.26,
        "close": 8.313,
        "quote_volume": 5723687.99989,
        "trades": 55292
      }
    ],
    "risks": [
      "成交量突增，可能是事件驱动",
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
        "provider_asset_id": "AVAXUSDT",
        "provider_symbol": "AVAXUSDT",
        "price_usd": 8.313,
        "pct_24h": 3.05,
        "volume_24h": 64183122.02399,
        "last_updated": null,
        "fetched_at_utc": "2026-11-10T12:05:57+00:00",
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
        "provider_asset_id": "avalanche-2",
        "provider_symbol": "AVAX",
        "price_usd": 8.31,
        "pct_24h": 3.17827,
        "volume_24h": 572083573.0,
        "last_updated": "2026-11-10T12:04:50.000Z",
        "fetched_at_utc": "2026-11-10T12:05:57+00:00",
        "price_diff_pct": 0.03608805485384474,
        "pct_24h_diff": 0.1282700000000001,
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
        "provider_symbol": "AVAX",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-11-10T12:05:57+00:00",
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
    "price": 688.7,
    "score": 12.685334551281471,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 674.65662,
    "entry_high": 678.641,
    "stop_loss": 663.21035,
    "take_profit_1": 719.8028999999999,
    "take_profit_2": 748.595016,
    "risk_reward_1": 3.2112377459917365,
    "risk_reward_2": 5.35375377833474,
    "pct_24h": 0.562,
    "pct_3d": -0.8237089945565934,
    "pct_7d": -1.8358562102682496,
    "quote_volume_24h": 67724727.47736,
    "trades_24h": 493156,
    "high_low_range_24h": 1.3668959461437202,
    "rsi_1h": 42.487479131886964,
    "rsi_4h": 43.78369547459577,
    "ema20_4h": 691.584191891571,
    "ema50_4h": 698.2687193884778,
    "ema20_1d": 711.4277561334846,
    "ema50_1d": 721.726518117656,
    "atr_4h": 7.615714285714286,
    "macd_hist_4h": 0.3092512468735733,
    "volume_ratio_24h": 0.799184275224392,
    "support_level": 673.31,
    "recent_low_4h_18": 673.31,
    "recent_high_4h_36": 723.42,
    "distance_to_support_pct": 2.2857227725713525,
    "binance_trade_url": "https://www.binance.com/en/trade/BNB_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABNBUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BNB",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BNB",
    "invalidation": "跌破 663.21035 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-09T12:00+00:00",
        "open": 683.48,
        "high": 691.8,
        "low": 683.3,
        "close": 690.96,
        "quote_volume": 12571276.14497,
        "trades": 100240
      },
      {
        "open_time_utc": "2026-11-09T16:00+00:00",
        "open": 690.97,
        "high": 690.98,
        "low": 684.8,
        "close": 688.17,
        "quote_volume": 8557884.85898,
        "trades": 72336
      },
      {
        "open_time_utc": "2026-11-09T20:00+00:00",
        "open": 688.17,
        "high": 691.5,
        "low": 687.38,
        "close": 691.44,
        "quote_volume": 15103229.00267,
        "trades": 40042
      },
      {
        "open_time_utc": "2026-11-10T00:00+00:00",
        "open": 691.43,
        "high": 692.64,
        "low": 687.5,
        "close": 689.16,
        "quote_volume": 9007564.26995,
        "trades": 132862
      },
      {
        "open_time_utc": "2026-11-10T04:00+00:00",
        "open": 689.17,
        "high": 692.5,
        "low": 688.9,
        "close": 691.09,
        "quote_volume": 10263401.20669,
        "trades": 60880
      },
      {
        "open_time_utc": "2026-11-10T08:00+00:00",
        "open": 691.1,
        "high": 691.37,
        "low": 687.0,
        "close": 688.7,
        "quote_volume": 12338014.69169,
        "trades": 87004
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
    "data_quality_message": "DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_OK",
        "provider_asset_id": "BNBUSDT",
        "provider_symbol": "BNBUSDT",
        "price_usd": 688.7,
        "pct_24h": 0.562,
        "volume_24h": 67724727.47736,
        "last_updated": null,
        "fetched_at_utc": "2026-11-10T12:05:57+00:00",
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
        "provider_symbol": "BNB",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-11-10T12:05:57+00:00",
        "price_diff_pct": null,
        "pct_24h_diff": null,
        "volume_note": "External provider data unavailable.",
        "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
        "blocking": false,
        "identity_status": "UNCONFIRMED",
        "issues": [
          {
            "provider": "CoinGecko",
            "code": "EXTERNAL_PROVIDER_RATE_LIMITED",
            "severity": "WARNING",
            "blocking": false,
            "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
            "context": {}
          }
        ]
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
        "fetched_at_utc": "2026-11-10T12:05:57+00:00",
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
        "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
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
    "symbol": "BTCUSDT",
    "base_asset": "BTC",
    "price": 74420.01,
    "score": 9.551410816799503,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 73657.02,
    "entry_high": 74133.683,
    "stop_loss": 72407.35,
    "take_profit_1": 80790.02995,
    "take_profit_2": 84021.631148,
    "risk_reward_1": 4.633515792826821,
    "risk_reward_2": 6.805288602195634,
    "pct_24h": -0.137,
    "pct_3d": -1.9494946420715697,
    "pct_7d": -3.8843776488458492,
    "quote_volume_24h": 880413648.4722483,
    "trades_24h": 2413257,
    "high_low_range_24h": 1.9598155045526866,
    "rsi_1h": 38.14722200515754,
    "rsi_4h": 38.808334130247744,
    "ema20_4h": 75341.5440545217,
    "ema50_4h": 76440.47056466239,
    "ema20_1d": 78216.54216127383,
    "ema50_1d": 79329.54224083658,
    "atr_4h": 890.9757142857145,
    "macd_hist_4h": 12.725698255400175,
    "volume_ratio_24h": 0.7234715551737347,
    "support_level": 73510.0,
    "recent_low_4h_18": 73510.0,
    "recent_high_4h_36": 81196.01,
    "distance_to_support_pct": 1.2379404162698782,
    "binance_trade_url": "https://www.binance.com/en/trade/BTC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BTC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BTC",
    "invalidation": "跌破 72407.35 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-09T12:00+00:00",
        "open": 74372.0,
        "high": 75568.18,
        "low": 74356.01,
        "close": 75533.53,
        "quote_volume": 244713373.0312261,
        "trades": 524222
      },
      {
        "open_time_utc": "2026-11-09T16:00+00:00",
        "open": 75533.54,
        "high": 75545.71,
        "low": 74416.45,
        "close": 74878.01,
        "quote_volume": 134297446.7178645,
        "trades": 389414
      },
      {
        "open_time_utc": "2026-11-09T20:00+00:00",
        "open": 74878.01,
        "high": 75397.28,
        "low": 74675.88,
        "close": 75368.41,
        "quote_volume": 100050280.1179485,
        "trades": 231465
      },
      {
        "open_time_utc": "2026-11-10T00:00+00:00",
        "open": 75368.41,
        "high": 75442.01,
        "low": 74379.05,
        "close": 74562.23,
        "quote_volume": 137286177.9317963,
        "trades": 373991
      },
      {
        "open_time_utc": "2026-11-10T04:00+00:00",
        "open": 74562.23,
        "high": 74996.01,
        "low": 74543.62,
        "close": 74848.6,
        "quote_volume": 112794596.7971766,
        "trades": 339880
      },
      {
        "open_time_utc": "2026-11-10T08:00+00:00",
        "open": 74848.6,
        "high": 74890.01,
        "low": 74115.65,
        "close": 74420.01,
        "quote_volume": 152881701.1109175,
        "trades": 553183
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
    "data_quality_message": "DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_OK",
        "provider_asset_id": "BTCUSDT",
        "provider_symbol": "BTCUSDT",
        "price_usd": 74420.01,
        "pct_24h": -0.137,
        "volume_24h": 880413648.4722483,
        "last_updated": null,
        "fetched_at_utc": "2026-11-10T12:05:57+00:00",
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
        "provider_symbol": "BTC",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-11-10T12:05:57+00:00",
        "price_diff_pct": null,
        "pct_24h_diff": null,
        "volume_note": "External provider data unavailable.",
        "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
        "blocking": false,
        "identity_status": "UNCONFIRMED",
        "issues": [
          {
            "provider": "CoinGecko",
            "code": "EXTERNAL_PROVIDER_RATE_LIMITED",
            "severity": "WARNING",
            "blocking": false,
            "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
            "context": {}
          }
        ]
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
        "fetched_at_utc": "2026-11-10T12:05:57+00:00",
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
        "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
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
    "rank": 5,
    "symbol": "UNIUSDT",
    "base_asset": "UNI",
    "price": 6.942,
    "score": 5.139392266135101,
    "setup": "趋势中，等回调入场",
    "verdict": "只观察",
    "entry_low": 6.7299750000000005,
    "entry_high": 6.8915178571428575,
    "stop_loss": 6.525625,
    "take_profit_1": 7.7809,
    "take_profit_2": 8.092136,
    "risk_reward_1": 3.4025978906230336,
    "risk_reward_2": 4.494188942054753,
    "pct_24h": 1.969,
    "pct_3d": -1.3780366529336452,
    "pct_7d": -4.564201264778667,
    "quote_volume_24h": 32606605.04826,
    "trades_24h": 135001,
    "high_low_range_24h": 5.079505300353349,
    "rsi_1h": 38.76106194690268,
    "rsi_4h": 43.9121756487026,
    "ema20_4h": 6.987727626260525,
    "ema50_4h": 7.0486418255594225,
    "ema20_1d": 7.137899843940989,
    "ema50_1d": 7.177256676139507,
    "atr_4h": 0.20192857142857137,
    "macd_hist_4h": 0.010405675678747374,
    "volume_ratio_24h": 0.6796034686992017,
    "support_level": 6.625,
    "recent_low_4h_18": 6.625,
    "recent_high_4h_36": 7.82,
    "distance_to_support_pct": 4.78490566037737,
    "binance_trade_url": "https://www.binance.com/en/trade/UNI_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AUNIUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=UNI",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=UNI",
    "invalidation": "跌破 6.525625 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-09T12:00+00:00",
        "open": 6.779,
        "high": 7.007,
        "low": 6.765,
        "close": 6.988,
        "quote_volume": 5710715.04473,
        "trades": 25554
      },
      {
        "open_time_utc": "2026-11-09T16:00+00:00",
        "open": 6.988,
        "high": 7.11,
        "low": 6.861,
        "close": 7.072,
        "quote_volume": 6493533.72149,
        "trades": 28616
      },
      {
        "open_time_utc": "2026-11-09T20:00+00:00",
        "open": 7.07,
        "high": 7.108,
        "low": 6.962,
        "close": 6.986,
        "quote_volume": 3566850.17734,
        "trades": 16813
      },
      {
        "open_time_utc": "2026-11-10T00:00+00:00",
        "open": 6.985,
        "high": 7.063,
        "low": 6.871,
        "close": 6.911,
        "quote_volume": 4426257.22597,
        "trades": 17718
      },
      {
        "open_time_utc": "2026-11-10T04:00+00:00",
        "open": 6.91,
        "high": 7.137,
        "low": 6.892,
        "close": 7.046,
        "quote_volume": 7032181.53526,
        "trades": 24509
      },
      {
        "open_time_utc": "2026-11-10T08:00+00:00",
        "open": 7.046,
        "high": 7.084,
        "low": 6.909,
        "close": 6.942,
        "quote_volume": 5340284.22025,
        "trades": 21904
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
    "data_quality_message": "DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=uniswap&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_OK",
        "provider_asset_id": "UNIUSDT",
        "provider_symbol": "UNIUSDT",
        "price_usd": 6.942,
        "pct_24h": 1.969,
        "volume_24h": 32606605.04826,
        "last_updated": null,
        "fetched_at_utc": "2026-11-10T12:05:57+00:00",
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
        "provider_symbol": "UNI",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-11-10T12:05:57+00:00",
        "price_diff_pct": null,
        "pct_24h_diff": null,
        "volume_note": "External provider data unavailable.",
        "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=uniswap&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
        "blocking": false,
        "identity_status": "UNCONFIRMED",
        "issues": [
          {
            "provider": "CoinGecko",
            "code": "EXTERNAL_PROVIDER_RATE_LIMITED",
            "severity": "WARNING",
            "blocking": false,
            "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=uniswap&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
            "context": {}
          }
        ]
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
        "fetched_at_utc": "2026-11-10T12:05:57+00:00",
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
        "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=uniswap&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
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
