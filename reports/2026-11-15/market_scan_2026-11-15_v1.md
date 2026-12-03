---
created: 2026-11-15 20:07:03 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: eef530b6b823
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-11-15 20:07:03 CST
- Run ID：`20261115_120503_76edd9c2`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：eef530b6b823
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-11-15T12:05:09.908000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-15.44479006121059; ETH 7d=-21.026318608720484.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- TRXUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XAUTUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- LINKUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=near&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=zcash&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SUIUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=sui&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- TAOUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bittensor&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `TRX` | `REJECT` | 回踩支撑/4h EMA 附近 | 0.30561 - 0.30647 | 0.30042 | 0.31890 | 0.33165 或跌破 4h 关键支撑 | 2.29-4.56 | 只观察 |
| 2 | `XAUT` | `REJECT` | 回踩支撑/4h EMA 附近 | 3,771.46 - 3,784.01 | 3,707.47 | 4,109.16 | 4,273.53 或跌破 4h 关键支撑 | 4.72-7.06 | 只观察 |
| 3 | `XRP` | `REJECT` | 趋势中，等回调入场 | 0.92923 - 0.95496 | 0.87960 | 1.1112 | 1.1557 或跌破 4h 关键支撑 | 2.71-3.42 | 只观察 |
| 4 | `BTC` | `REJECT` | 趋势中，等回调入场 | 63,579.77 - 64,929.28 | 61,075.91 | 75,190.34 | 78,197.95 或跌破 4h 关键支撑 | 3.44-4.39 | 只观察 |
| 5 | `LINK` | `REJECT` | 趋势中，等回调入场 | 8.8941 - 9.1523 | 8.4454 | 10.7759 | 11.2069 或跌破 4h 关键支撑 | 3.03-3.78 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `TRX` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.01% | 0.06 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `XAUT` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.04% | 0.03 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `XRP` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.12% | 0.21 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `BTC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.15% | 0.02 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `LINK` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.03% | 0.06 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. TRX `TRXUSDT`

![TRXUSDT evidence chart](charts/eef530b6b823_TRXUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -1.28%，7d -3.53%，4h RSI 43.02，24h 成交额 $38.1M。
- 交易失效条件：跌破 0.300425 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/TRX_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ATRXUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=TRX)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=TRX)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | TRXUSDT | 0.30910 | -1.28% | $38.1M | 0.00% | 0.00 pts | 2026-11-15T12:06:24+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | tron | 0.30913 | -1.22% | $423.6M | 0.01% | 0.06 pts | 2026-11-15T12:05:49.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-15T12:06:24+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.30910 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -1.28% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -3.53% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.31151 | 判断短期趋势支撑 |
| 4h EMA50 | 0.31495 | 判断中期趋势支撑 |
| 1d EMA20 | 0.31946 | 判断日线趋势 |
| 1d EMA50 | 0.32566 | 判断日线趋势 |
| 4h RSI14 | 43.02 | 判断是否过热/过弱 |
| 4h ATR14 | 0.0021071429 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.30500 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 0.32050 | TP/压力参考 |
| 支撑位 | 0.30500 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.30500`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.30561 - 0.30647`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.30042`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `0.31890`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `0.33165`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-13T20:00+00:00 | 0.31360 | 0.31360 | 0.31210 | 0.31220 | $2.7M | 8066 |
| 2026-11-14T00:00+00:00 | 0.31220 | 0.31250 | 0.31150 | 0.31150 | $2.7M | 8368 |
| 2026-11-14T04:00+00:00 | 0.31160 | 0.31320 | 0.31140 | 0.31290 | $3.4M | 9258 |
| 2026-11-14T08:00+00:00 | 0.31300 | 0.31400 | 0.31280 | 0.31320 | $3.8M | 9299 |
| 2026-11-14T12:00+00:00 | 0.31310 | 0.31320 | 0.30940 | 0.30980 | $9.4M | 15495 |
| 2026-11-14T16:00+00:00 | 0.30990 | 0.31020 | 0.30680 | 0.30860 | $7.0M | 18156 |
| 2026-11-14T20:00+00:00 | 0.30850 | 0.30880 | 0.30610 | 0.30690 | $7.2M | 14488 |
| 2026-11-15T00:00+00:00 | 0.30690 | 0.30830 | 0.30500 | 0.30750 | $6.9M | 14567 |
| 2026-11-15T04:00+00:00 | 0.30750 | 0.30780 | 0.30590 | 0.30630 | $3.3M | 7454 |
| 2026-11-15T08:00+00:00 | 0.30630 | 0.30940 | 0.30610 | 0.30910 | $4.2M | 11342 |

### 2. XAUT `XAUTUSDT`

![XAUTUSDT evidence chart](charts/eef530b6b823_XAUTUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -1.17%，7d -5.83%，4h RSI 23.21，24h 成交额 $30.8M。
- 交易失效条件：跌破 3707.471 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/XAUT_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AXAUTUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=XAUT)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=XAUT)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | XAUTUSDT | 3,821.32 | -1.17% | $30.8M | 0.00% | 0.00 pts | 2026-11-15T12:06:24+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | tether-gold | 3,819.80 | -1.14% | $262.6M | 0.04% | 0.03 pts | 2026-11-15T12:05:49.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-15T12:06:24+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 3,821.32 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -1.17% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -5.83% | 判断短线趋势是否延续 |
| 4h EMA20 | 3,874.42 | 判断短期趋势支撑 |
| 4h EMA50 | 3,939.22 | 判断中期趋势支撑 |
| 1d EMA20 | 3,986.01 | 判断日线趋势 |
| 1d EMA50 | 4,073.09 | 判断日线趋势 |
| 4h RSI14 | 23.21 | 判断是否过热/过弱 |
| 4h ATR14 | 28.6900 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 3,763.93 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 4,129.81 | TP/压力参考 |
| 支撑位 | 3,763.93 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `3,763.93`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `3,771.46 - 3,784.01`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `3,707.47`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `4,109.16`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `4,273.53`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-13T20:00+00:00 | 3,868.42 | 3,881.08 | 3,866.00 | 3,876.15 | $1.9M | 2215 |
| 2026-11-14T00:00+00:00 | 3,875.84 | 3,878.24 | 3,863.05 | 3,863.06 | $1.7M | 3207 |
| 2026-11-14T04:00+00:00 | 3,863.05 | 3,866.93 | 3,859.00 | 3,865.76 | $1.0M | 2306 |
| 2026-11-14T08:00+00:00 | 3,865.76 | 3,868.85 | 3,864.79 | 3,866.67 | $309,507 | 1115 |
| 2026-11-14T12:00+00:00 | 3,866.67 | 3,867.65 | 3,802.01 | 3,838.26 | $6.8M | 12615 |
| 2026-11-14T16:00+00:00 | 3,838.50 | 3,840.06 | 3,820.62 | 3,834.89 | $3.0M | 5764 |
| 2026-11-14T20:00+00:00 | 3,834.89 | 3,835.69 | 3,763.93 | 3,802.99 | $12.3M | 26375 |
| 2026-11-15T00:00+00:00 | 3,802.98 | 3,838.58 | 3,786.92 | 3,824.01 | $4.7M | 8928 |
| 2026-11-15T04:00+00:00 | 3,824.02 | 3,831.92 | 3,810.29 | 3,817.12 | $1.9M | 3801 |
| 2026-11-15T08:00+00:00 | 3,817.12 | 3,830.73 | 3,811.16 | 3,821.32 | $2.1M | 4676 |

### 3. XRP `XRPUSDT`

![XRPUSDT evidence chart](charts/eef530b6b823_XRPUSDT.svg)

- 入选原因：趋势中，等回调入场；24h -3.55%，7d -17.25%，4h RSI 41.56，24h 成交额 $266.1M。
- 交易失效条件：跌破 0.879605 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/XRP_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AXRPUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=XRP)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=XRP)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | XRPUSDT | 0.96300 | -3.55% | $266.1M | 0.00% | 0.00 pts | 2026-11-15T12:06:24+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ripple | 0.96181 | -3.34% | $3.94B | 0.12% | 0.21 pts | 2026-11-15T12:05:49.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-15T12:06:24+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.96300 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -3.55% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -17.25% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.99532 | 判断短期趋势支撑 |
| 4h EMA50 | 1.0589 | 判断中期趋势支撑 |
| 1d EMA20 | 1.1498 | 判断日线趋势 |
| 1d EMA50 | 1.2500 | 判断日线趋势 |
| 4h RSI14 | 41.56 | 判断是否过热/过弱 |
| 4h ATR14 | 0.03216 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.89300 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1.1168 | TP/压力参考 |
| 支撑位 | 0.89300 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.89300`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.92923 - 0.95496`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.87960`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1.1112`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1.1557`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-13T20:00+00:00 | 1.0280 | 1.0297 | 1.0013 | 1.0110 | $15.6M | 65115 |
| 2026-11-14T00:00+00:00 | 1.0109 | 1.0138 | 0.98430 | 0.99050 | $29.3M | 146850 |
| 2026-11-14T04:00+00:00 | 0.99060 | 1.0004 | 0.98000 | 0.98270 | $18.9M | 94635 |
| 2026-11-14T08:00+00:00 | 0.98260 | 0.99540 | 0.98180 | 0.99480 | $15.6M | 67134 |
| 2026-11-14T12:00+00:00 | 0.99480 | 0.99830 | 0.96690 | 0.97190 | $33.2M | 167979 |
| 2026-11-14T16:00+00:00 | 0.97180 | 0.97310 | 0.94570 | 0.95340 | $45.6M | 237011 |
| 2026-11-14T20:00+00:00 | 0.95350 | 0.95750 | 0.89300 | 0.91440 | $81.3M | 342179 |
| 2026-11-15T00:00+00:00 | 0.91440 | 0.96850 | 0.89920 | 0.96710 | $61.2M | 301930 |
| 2026-11-15T04:00+00:00 | 0.96720 | 0.97940 | 0.94310 | 0.94780 | $27.0M | 117173 |
| 2026-11-15T08:00+00:00 | 0.94770 | 0.97250 | 0.94570 | 0.96300 | $17.7M | 116828 |

### 4. BTC `BTCUSDT`

![BTCUSDT evidence chart](charts/eef530b6b823_BTCUSDT.svg)

- 入选原因：趋势中，等回调入场；24h -2.90%，7d -13.99%，4h RSI 32.70，24h 成交额 $2.69B。
- 交易失效条件：跌破 61075.91 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | BTCUSDT | 65,351.00 | -2.90% | $2.69B | 0.00% | 0.00 pts | 2026-11-15T12:06:24+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | bitcoin | 65,254.00 | -2.88% | $56.41B | 0.15% | 0.02 pts | 2026-11-15T12:05:49.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-15T12:06:24+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 65,351.00 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -2.90% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -13.99% | 判断短线趋势是否延续 |
| 4h EMA20 | 67,869.39 | 判断短期趋势支撑 |
| 4h EMA50 | 71,239.32 | 判断中期趋势支撑 |
| 1d EMA20 | 74,918.38 | 判断日线趋势 |
| 1d EMA50 | 77,660.64 | 判断日线趋势 |
| 4h RSI14 | 32.70 | 判断是否过热/过弱 |
| 4h ATR14 | 1,686.89 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 62,006.00 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 75,568.18 | TP/压力参考 |
| 支撑位 | 62,006.00 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `62,006.00`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `63,579.77 - 64,929.28`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `61,075.91`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `75,190.34`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `78,197.95`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-13T20:00+00:00 | 69,060.50 | 69,118.02 | 67,865.00 | 68,314.00 | $145.1M | 493848 |
| 2026-11-14T00:00+00:00 | 68,314.01 | 68,446.21 | 66,613.55 | 66,755.66 | $334.9M | 1052259 |
| 2026-11-14T04:00+00:00 | 66,755.91 | 67,460.01 | 66,456.00 | 67,165.42 | $228.8M | 984149 |
| 2026-11-14T08:00+00:00 | 67,165.42 | 67,523.05 | 66,966.79 | 67,272.79 | $182.8M | 587780 |
| 2026-11-14T12:00+00:00 | 67,272.79 | 67,322.87 | 65,066.66 | 65,742.01 | $534.3M | 1635734 |
| 2026-11-14T16:00+00:00 | 65,742.00 | 66,189.88 | 65,000.00 | 65,727.61 | $298.5M | 1565037 |
| 2026-11-14T20:00+00:00 | 65,727.61 | 65,884.01 | 63,320.00 | 64,150.00 | $574.7M | 1658069 |
| 2026-11-15T00:00+00:00 | 64,150.01 | 65,595.77 | 62,006.00 | 64,825.99 | $730.1M | 2646996 |
| 2026-11-15T04:00+00:00 | 64,826.00 | 65,169.23 | 63,777.00 | 64,012.60 | $212.9M | 1024711 |
| 2026-11-15T08:00+00:00 | 64,012.59 | 66,132.01 | 63,873.26 | 65,351.00 | $342.6M | 1271313 |

### 5. LINK `LINKUSDT`

![LINKUSDT evidence chart](charts/eef530b6b823_LINKUSDT.svg)

- 入选原因：趋势中，等回调入场；24h -4.10%，7d -13.97%，4h RSI 38.58，24h 成交额 $41.7M。
- 交易失效条件：跌破 8.44539 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/LINK_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ALINKUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=LINK)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=LINK)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | LINKUSDT | 9.2330 | -4.10% | $41.7M | 0.00% | 0.00 pts | 2026-11-15T12:06:24+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | chainlink | 9.2300 | -4.04% | $438.1M | 0.03% | 0.06 pts | 2026-11-15T12:05:49.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-15T12:06:24+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 9.2330 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -4.10% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -13.97% | 判断短线趋势是否延续 |
| 4h EMA20 | 9.5876 | 判断短期趋势支撑 |
| 4h EMA50 | 10.0844 | 判断中期趋势支撑 |
| 1d EMA20 | 10.7190 | 判断日线趋势 |
| 1d EMA50 | 11.4140 | 判断日线趋势 |
| 4h RSI14 | 38.58 | 判断是否过热/过弱 |
| 4h ATR14 | 0.32279 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 8.5740 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 10.8300 | TP/压力参考 |
| 支撑位 | 8.5740 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `8.5740`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `8.8941 - 9.1523`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `8.4454`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `10.7759`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `11.2069`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-13T20:00+00:00 | 10.0360 | 10.0410 | 9.7280 | 9.8580 | $2.3M | 29971 |
| 2026-11-14T00:00+00:00 | 9.8580 | 9.8990 | 9.5410 | 9.5610 | $6.6M | 65354 |
| 2026-11-14T04:00+00:00 | 9.5620 | 9.7260 | 9.5120 | 9.5700 | $3.3M | 40848 |
| 2026-11-14T08:00+00:00 | 9.5700 | 9.6710 | 9.5500 | 9.6160 | $1.5M | 22926 |
| 2026-11-14T12:00+00:00 | 9.6150 | 9.6340 | 9.1840 | 9.2790 | $6.0M | 71481 |
| 2026-11-14T16:00+00:00 | 9.2780 | 9.2810 | 9.0160 | 9.0710 | $5.5M | 73856 |
| 2026-11-14T20:00+00:00 | 9.0720 | 9.1130 | 8.5740 | 8.8850 | $12.2M | 125044 |
| 2026-11-15T00:00+00:00 | 8.8860 | 9.2000 | 8.6210 | 9.1190 | $9.5M | 100205 |
| 2026-11-15T04:00+00:00 | 9.1180 | 9.1710 | 8.9850 | 9.0380 | $3.7M | 39353 |
| 2026-11-15T08:00+00:00 | 9.0370 | 9.3010 | 8.9930 | 9.2330 | $4.7M | 46130 |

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
    "symbol": "TRXUSDT",
    "base_asset": "TRX",
    "price": 0.3091,
    "score": 4.9258664955946365,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 0.30561,
    "entry_high": 0.306475,
    "stop_loss": 0.300425,
    "take_profit_1": 0.3188975,
    "take_profit_2": 0.3316534,
    "risk_reward_1": 2.2883845126835802,
    "risk_reward_2": 4.5591277258566985,
    "pct_24h": -1.277,
    "pct_3d": -2.2454142947501587,
    "pct_7d": -3.526841448189777,
    "quote_volume_24h": 38081686.68878,
    "trades_24h": 81824,
    "high_low_range_24h": 2.688524590163932,
    "rsi_1h": 55.46218487394949,
    "rsi_4h": 43.016759776536254,
    "ema20_4h": 0.31151045275100975,
    "ema50_4h": 0.3149477034602438,
    "ema20_1d": 0.31946041438439854,
    "ema50_1d": 0.3256602955238632,
    "atr_4h": 0.002107142857142855,
    "macd_hist_4h": -0.0003782389147983737,
    "volume_ratio_24h": 1.7087565707354728,
    "support_level": 0.305,
    "recent_low_4h_18": 0.305,
    "recent_high_4h_36": 0.3205,
    "distance_to_support_pct": 1.344262295081955,
    "binance_trade_url": "https://www.binance.com/en/trade/TRX_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ATRXUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=TRX",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=TRX",
    "invalidation": "跌破 0.300425 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-09T12:00+00:00",
        "open": 0.3178,
        "high": 0.3182,
        "low": 0.3176,
        "close": 0.3178,
        "quote_volume": 3923846.3791,
        "trades": 9434
      },
      {
        "open_time_utc": "2026-11-09T16:00+00:00",
        "open": 0.3177,
        "high": 0.3179,
        "low": 0.3168,
        "close": 0.3169,
        "quote_volume": 2902489.17217,
        "trades": 8713
      },
      {
        "open_time_utc": "2026-11-09T20:00+00:00",
        "open": 0.3168,
        "high": 0.3179,
        "low": 0.3166,
        "close": 0.3178,
        "quote_volume": 3249098.17928,
        "trades": 7215
      },
      {
        "open_time_utc": "2026-11-10T00:00+00:00",
        "open": 0.3177,
        "high": 0.318,
        "low": 0.3173,
        "close": 0.3179,
        "quote_volume": 1748066.66514,
        "trades": 5091
      },
      {
        "open_time_utc": "2026-11-10T04:00+00:00",
        "open": 0.318,
        "high": 0.3192,
        "low": 0.3174,
        "close": 0.3191,
        "quote_volume": 3338996.10427,
        "trades": 6603
      },
      {
        "open_time_utc": "2026-11-10T08:00+00:00",
        "open": 0.319,
        "high": 0.3198,
        "low": 0.319,
        "close": 0.3193,
        "quote_volume": 3073052.63186,
        "trades": 9693
      },
      {
        "open_time_utc": "2026-11-10T12:00+00:00",
        "open": 0.3193,
        "high": 0.3205,
        "low": 0.3185,
        "close": 0.3193,
        "quote_volume": 7687979.64425,
        "trades": 13341
      },
      {
        "open_time_utc": "2026-11-10T16:00+00:00",
        "open": 0.3193,
        "high": 0.3194,
        "low": 0.3175,
        "close": 0.3178,
        "quote_volume": 5670092.89162,
        "trades": 8891
      },
      {
        "open_time_utc": "2026-11-10T20:00+00:00",
        "open": 0.3179,
        "high": 0.3184,
        "low": 0.3177,
        "close": 0.3178,
        "quote_volume": 1694640.64728,
        "trades": 5222
      },
      {
        "open_time_utc": "2026-11-11T00:00+00:00",
        "open": 0.3178,
        "high": 0.3186,
        "low": 0.3173,
        "close": 0.3176,
        "quote_volume": 4137924.01916,
        "trades": 5497
      },
      {
        "open_time_utc": "2026-11-11T04:00+00:00",
        "open": 0.3176,
        "high": 0.3183,
        "low": 0.3174,
        "close": 0.3177,
        "quote_volume": 2729984.55313,
        "trades": 6107
      },
      {
        "open_time_utc": "2026-11-11T08:00+00:00",
        "open": 0.3176,
        "high": 0.3179,
        "low": 0.3173,
        "close": 0.3173,
        "quote_volume": 2118957.33117,
        "trades": 9206
      },
      {
        "open_time_utc": "2026-11-11T12:00+00:00",
        "open": 0.3174,
        "high": 0.3175,
        "low": 0.3165,
        "close": 0.3168,
        "quote_volume": 3470260.50672,
        "trades": 10699
      },
      {
        "open_time_utc": "2026-11-11T16:00+00:00",
        "open": 0.3167,
        "high": 0.3172,
        "low": 0.3162,
        "close": 0.3171,
        "quote_volume": 3712378.8298,
        "trades": 7515
      },
      {
        "open_time_utc": "2026-11-11T20:00+00:00",
        "open": 0.3171,
        "high": 0.3179,
        "low": 0.3168,
        "close": 0.317,
        "quote_volume": 3253559.97288,
        "trades": 6369
      },
      {
        "open_time_utc": "2026-11-12T00:00+00:00",
        "open": 0.3169,
        "high": 0.3175,
        "low": 0.3169,
        "close": 0.3173,
        "quote_volume": 2199898.59086,
        "trades": 5584
      },
      {
        "open_time_utc": "2026-11-12T04:00+00:00",
        "open": 0.3173,
        "high": 0.3177,
        "low": 0.3168,
        "close": 0.317,
        "quote_volume": 2822570.65092,
        "trades": 6537
      },
      {
        "open_time_utc": "2026-11-12T08:00+00:00",
        "open": 0.3171,
        "high": 0.3173,
        "low": 0.3162,
        "close": 0.3164,
        "quote_volume": 2720706.40889,
        "trades": 8481
      },
      {
        "open_time_utc": "2026-11-12T12:00+00:00",
        "open": 0.3163,
        "high": 0.3167,
        "low": 0.3154,
        "close": 0.3158,
        "quote_volume": 4490954.45387,
        "trades": 12624
      },
      {
        "open_time_utc": "2026-11-12T16:00+00:00",
        "open": 0.3158,
        "high": 0.3163,
        "low": 0.3157,
        "close": 0.3159,
        "quote_volume": 2162061.1743,
        "trades": 6551
      },
      {
        "open_time_utc": "2026-11-12T20:00+00:00",
        "open": 0.3158,
        "high": 0.3161,
        "low": 0.3156,
        "close": 0.3158,
        "quote_volume": 1594773.72059,
        "trades": 3724
      },
      {
        "open_time_utc": "2026-11-13T00:00+00:00",
        "open": 0.3157,
        "high": 0.3158,
        "low": 0.3116,
        "close": 0.3116,
        "quote_volume": 10741355.4029,
        "trades": 14537
      },
      {
        "open_time_utc": "2026-11-13T04:00+00:00",
        "open": 0.3117,
        "high": 0.312,
        "low": 0.3107,
        "close": 0.311,
        "quote_volume": 7474952.77635,
        "trades": 11986
      },
      {
        "open_time_utc": "2026-11-13T08:00+00:00",
        "open": 0.3111,
        "high": 0.3127,
        "low": 0.3107,
        "close": 0.3127,
        "quote_volume": 3302703.12856,
        "trades": 8612
      },
      {
        "open_time_utc": "2026-11-13T12:00+00:00",
        "open": 0.3127,
        "high": 0.3137,
        "low": 0.3124,
        "close": 0.3132,
        "quote_volume": 4896891.94894,
        "trades": 14168
      },
      {
        "open_time_utc": "2026-11-13T16:00+00:00",
        "open": 0.3132,
        "high": 0.3138,
        "low": 0.3128,
        "close": 0.3136,
        "quote_volume": 2844092.29346,
        "trades": 6796
      },
      {
        "open_time_utc": "2026-11-13T20:00+00:00",
        "open": 0.3136,
        "high": 0.3136,
        "low": 0.3121,
        "close": 0.3122,
        "quote_volume": 2707583.77521,
        "trades": 8066
      },
      {
        "open_time_utc": "2026-11-14T00:00+00:00",
        "open": 0.3122,
        "high": 0.3125,
        "low": 0.3115,
        "close": 0.3115,
        "quote_volume": 2721051.84682,
        "trades": 8368
      },
      {
        "open_time_utc": "2026-11-14T04:00+00:00",
        "open": 0.3116,
        "high": 0.3132,
        "low": 0.3114,
        "close": 0.3129,
        "quote_volume": 3424331.19762,
        "trades": 9258
      },
      {
        "open_time_utc": "2026-11-14T08:00+00:00",
        "open": 0.313,
        "high": 0.314,
        "low": 0.3128,
        "close": 0.3132,
        "quote_volume": 3782843.62083,
        "trades": 9299
      },
      {
        "open_time_utc": "2026-11-14T12:00+00:00",
        "open": 0.3131,
        "high": 0.3132,
        "low": 0.3094,
        "close": 0.3098,
        "quote_volume": 9442184.05737,
        "trades": 15495
      },
      {
        "open_time_utc": "2026-11-14T16:00+00:00",
        "open": 0.3099,
        "high": 0.3102,
        "low": 0.3068,
        "close": 0.3086,
        "quote_volume": 6985226.03831,
        "trades": 18156
      },
      {
        "open_time_utc": "2026-11-14T20:00+00:00",
        "open": 0.3085,
        "high": 0.3088,
        "low": 0.3061,
        "close": 0.3069,
        "quote_volume": 7165995.02566,
        "trades": 14488
      },
      {
        "open_time_utc": "2026-11-15T00:00+00:00",
        "open": 0.3069,
        "high": 0.3083,
        "low": 0.305,
        "close": 0.3075,
        "quote_volume": 6911444.376,
        "trades": 14567
      },
      {
        "open_time_utc": "2026-11-15T04:00+00:00",
        "open": 0.3075,
        "high": 0.3078,
        "low": 0.3059,
        "close": 0.3063,
        "quote_volume": 3259883.46001,
        "trades": 7454
      },
      {
        "open_time_utc": "2026-11-15T08:00+00:00",
        "open": 0.3063,
        "high": 0.3094,
        "low": 0.3061,
        "close": 0.3091,
        "quote_volume": 4175441.16957,
        "trades": 11342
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
        "provider_asset_id": "TRXUSDT",
        "provider_symbol": "TRXUSDT",
        "price_usd": 0.3091,
        "pct_24h": -1.277,
        "volume_24h": 38081686.68878,
        "last_updated": null,
        "fetched_at_utc": "2026-11-15T12:06:24+00:00",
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
        "price_usd": 0.309134,
        "pct_24h": -1.22062,
        "volume_24h": 423596775.0,
        "last_updated": "2026-11-15T12:05:49.000Z",
        "fetched_at_utc": "2026-11-15T12:06:24+00:00",
        "price_diff_pct": 0.010999676480114528,
        "pct_24h_diff": 0.056379999999999875,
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
        "fetched_at_utc": "2026-11-15T12:06:24+00:00",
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
    "rank": 2,
    "symbol": "XAUTUSDT",
    "base_asset": "XAUT",
    "price": 3821.32,
    "score": -1.807130041647362,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 3771.45786,
    "entry_high": 3784.013,
    "stop_loss": 3707.4710499999997,
    "take_profit_1": 4109.16095,
    "take_profit_2": 4273.527388,
    "risk_reward_1": 4.716835471970297,
    "risk_reward_2": 7.056092404145603,
    "pct_24h": -1.166,
    "pct_3d": -2.8311626227540576,
    "pct_7d": -5.8340541193227295,
    "quote_volume_24h": 30770932.0891,
    "trades_24h": 62152,
    "high_low_range_24h": 2.7556304182065006,
    "rsi_1h": 70.10697787503068,
    "rsi_4h": 23.208151382824227,
    "ema20_4h": 3874.415252023347,
    "ema50_4h": 3939.218069409395,
    "ema20_1d": 3986.01077832287,
    "ema50_1d": 4073.0900141480033,
    "atr_4h": 28.68999999999999,
    "macd_hist_4h": -0.31159533303052456,
    "volume_ratio_24h": 1.1442484407072055,
    "support_level": 3763.93,
    "recent_low_4h_18": 3763.93,
    "recent_high_4h_36": 4129.81,
    "distance_to_support_pct": 1.5247361135834137,
    "binance_trade_url": "https://www.binance.com/en/trade/XAUT_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AXAUTUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=XAUT",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=XAUT",
    "invalidation": "跌破 3707.471 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-09T12:00+00:00",
        "open": 4096.15,
        "high": 4114.81,
        "low": 4093.97,
        "close": 4105.74,
        "quote_volume": 5498421.626802,
        "trades": 19356
      },
      {
        "open_time_utc": "2026-11-09T16:00+00:00",
        "open": 4105.73,
        "high": 4121.45,
        "low": 4086.24,
        "close": 4118.51,
        "quote_volume": 3553192.590862,
        "trades": 14974
      },
      {
        "open_time_utc": "2026-11-09T20:00+00:00",
        "open": 4119.16,
        "high": 4129.81,
        "low": 4116.65,
        "close": 4120.66,
        "quote_volume": 2012345.564994,
        "trades": 10062
      },
      {
        "open_time_utc": "2026-11-10T00:00+00:00",
        "open": 4120.66,
        "high": 4125.0,
        "low": 4095.5,
        "close": 4097.48,
        "quote_volume": 3810757.06252,
        "trades": 11243
      },
      {
        "open_time_utc": "2026-11-10T04:00+00:00",
        "open": 4097.75,
        "high": 4113.35,
        "low": 4097.25,
        "close": 4100.89,
        "quote_volume": 1598168.664309,
        "trades": 7966
      },
      {
        "open_time_utc": "2026-11-10T08:00+00:00",
        "open": 4100.28,
        "high": 4107.99,
        "low": 4057.1,
        "close": 4060.54,
        "quote_volume": 5422413.853996,
        "trades": 18535
      },
      {
        "open_time_utc": "2026-11-10T12:00+00:00",
        "open": 4061.66,
        "high": 4072.28,
        "low": 4024.34,
        "close": 4031.99,
        "quote_volume": 8540353.911774,
        "trades": 25174
      },
      {
        "open_time_utc": "2026-11-10T16:00+00:00",
        "open": 4031.99,
        "high": 4033.76,
        "low": 4005.52,
        "close": 4021.42,
        "quote_volume": 3649946.513986,
        "trades": 12949
      },
      {
        "open_time_utc": "2026-11-10T20:00+00:00",
        "open": 4021.41,
        "high": 4030.84,
        "low": 4017.32,
        "close": 4030.67,
        "quote_volume": 1813005.580307,
        "trades": 5210
      },
      {
        "open_time_utc": "2026-11-11T00:00+00:00",
        "open": 4030.76,
        "high": 4043.86,
        "low": 4019.39,
        "close": 4038.64,
        "quote_volume": 1122085.030583,
        "trades": 5576
      },
      {
        "open_time_utc": "2026-11-11T04:00+00:00",
        "open": 4038.1,
        "high": 4056.21,
        "low": 4033.48,
        "close": 4048.52,
        "quote_volume": 1571908.154818,
        "trades": 5827
      },
      {
        "open_time_utc": "2026-11-11T08:00+00:00",
        "open": 4048.52,
        "high": 4049.2,
        "low": 4034.18,
        "close": 4034.18,
        "quote_volume": 2356147.164389,
        "trades": 9201
      },
      {
        "open_time_utc": "2026-11-11T12:00+00:00",
        "open": 4034.19,
        "high": 4035.93,
        "low": 3992.89,
        "close": 3997.29,
        "quote_volume": 4120486.860831,
        "trades": 12936
      },
      {
        "open_time_utc": "2026-11-11T16:00+00:00",
        "open": 3996.95,
        "high": 3999.67,
        "low": 3977.79,
        "close": 3980.15,
        "quote_volume": 5099495.532494,
        "trades": 11157
      },
      {
        "open_time_utc": "2026-11-11T20:00+00:00",
        "open": 3980.14,
        "high": 3987.62,
        "low": 3971.52,
        "close": 3972.09,
        "quote_volume": 3502726.560229,
        "trades": 8266
      },
      {
        "open_time_utc": "2026-11-12T00:00+00:00",
        "open": 3972.35,
        "high": 3994.82,
        "low": 3963.54,
        "close": 3976.68,
        "quote_volume": 3651571.528884,
        "trades": 12000
      },
      {
        "open_time_utc": "2026-11-12T04:00+00:00",
        "open": 3977.3,
        "high": 3977.43,
        "low": 3950.0,
        "close": 3959.04,
        "quote_volume": 3183699.801745,
        "trades": 10435
      },
      {
        "open_time_utc": "2026-11-12T08:00+00:00",
        "open": 3959.04,
        "high": 3959.04,
        "low": 3921.74,
        "close": 3938.91,
        "quote_volume": 3940666.766662,
        "trades": 9809
      },
      {
        "open_time_utc": "2026-11-12T12:00+00:00",
        "open": 3938.41,
        "high": 3943.69,
        "low": 3850.48,
        "close": 3867.35,
        "quote_volume": 23361763.893546,
        "trades": 55458
      },
      {
        "open_time_utc": "2026-11-12T16:00+00:00",
        "open": 3867.43,
        "high": 3884.24,
        "low": 3862.72,
        "close": 3881.29,
        "quote_volume": 13140560.859392,
        "trades": 33437
      },
      {
        "open_time_utc": "2026-11-12T20:00+00:00",
        "open": 3881.72,
        "high": 3883.45,
        "low": 3870.39,
        "close": 3879.49,
        "quote_volume": 4377628.181106,
        "trades": 9397
      },
      {
        "open_time_utc": "2026-11-13T00:00+00:00",
        "open": 3879.48,
        "high": 3915.26,
        "low": 3876.9,
        "close": 3913.35,
        "quote_volume": 8382244.658535,
        "trades": 18764
      },
      {
        "open_time_utc": "2026-11-13T04:00+00:00",
        "open": 3913.35,
        "high": 3913.71,
        "low": 3877.99,
        "close": 3888.09,
        "quote_volume": 3893052.520347,
        "trades": 10572
      },
      {
        "open_time_utc": "2026-11-13T08:00+00:00",
        "open": 3887.32,
        "high": 3895.24,
        "low": 3876.85,
        "close": 3883.68,
        "quote_volume": 2149825.454835,
        "trades": 6733
      },
      {
        "open_time_utc": "2026-11-13T12:00+00:00",
        "open": 3883.01,
        "high": 3896.0,
        "low": 3864.14,
        "close": 3865.12,
        "quote_volume": 5457063.604625,
        "trades": 10453
      },
      {
        "open_time_utc": "2026-11-13T16:00+00:00",
        "open": 3865.4,
        "high": 3883.33,
        "low": 3859.6,
        "close": 3868.95,
        "quote_volume": 1515998.490295,
        "trades": 2859
      },
      {
        "open_time_utc": "2026-11-13T20:00+00:00",
        "open": 3868.42,
        "high": 3881.08,
        "low": 3866.0,
        "close": 3876.15,
        "quote_volume": 1887129.153927,
        "trades": 2215
      },
      {
        "open_time_utc": "2026-11-14T00:00+00:00",
        "open": 3875.84,
        "high": 3878.24,
        "low": 3863.05,
        "close": 3863.06,
        "quote_volume": 1719647.209774,
        "trades": 3207
      },
      {
        "open_time_utc": "2026-11-14T04:00+00:00",
        "open": 3863.05,
        "high": 3866.93,
        "low": 3859.0,
        "close": 3865.76,
        "quote_volume": 1001987.58405,
        "trades": 2306
      },
      {
        "open_time_utc": "2026-11-14T08:00+00:00",
        "open": 3865.76,
        "high": 3868.85,
        "low": 3864.79,
        "close": 3866.67,
        "quote_volume": 309506.679992,
        "trades": 1115
      },
      {
        "open_time_utc": "2026-11-14T12:00+00:00",
        "open": 3866.67,
        "high": 3867.65,
        "low": 3802.01,
        "close": 3838.26,
        "quote_volume": 6775873.827439,
        "trades": 12615
      },
      {
        "open_time_utc": "2026-11-14T16:00+00:00",
        "open": 3838.5,
        "high": 3840.06,
        "low": 3820.62,
        "close": 3834.89,
        "quote_volume": 3037597.182195,
        "trades": 5764
      },
      {
        "open_time_utc": "2026-11-14T20:00+00:00",
        "open": 3834.89,
        "high": 3835.69,
        "low": 3763.93,
        "close": 3802.99,
        "quote_volume": 12290243.312234,
        "trades": 26375
      },
      {
        "open_time_utc": "2026-11-15T00:00+00:00",
        "open": 3802.98,
        "high": 3838.58,
        "low": 3786.92,
        "close": 3824.01,
        "quote_volume": 4677230.613797,
        "trades": 8928
      },
      {
        "open_time_utc": "2026-11-15T04:00+00:00",
        "open": 3824.02,
        "high": 3831.92,
        "low": 3810.29,
        "close": 3817.12,
        "quote_volume": 1887130.006498,
        "trades": 3801
      },
      {
        "open_time_utc": "2026-11-15T08:00+00:00",
        "open": 3817.12,
        "high": 3830.73,
        "low": 3811.16,
        "close": 3821.32,
        "quote_volume": 2102387.883199,
        "trades": 4676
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
        "provider_asset_id": "XAUTUSDT",
        "provider_symbol": "XAUTUSDT",
        "price_usd": 3821.32,
        "pct_24h": -1.166,
        "volume_24h": 30770932.0891,
        "last_updated": null,
        "fetched_at_utc": "2026-11-15T12:06:24+00:00",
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
        "provider_asset_id": "tether-gold",
        "provider_symbol": "XAUT",
        "price_usd": 3819.8,
        "pct_24h": -1.13853,
        "volume_24h": 262601394.0,
        "last_updated": "2026-11-15T12:05:49.000Z",
        "fetched_at_utc": "2026-11-15T12:06:24+00:00",
        "price_diff_pct": 0.039776831042675875,
        "pct_24h_diff": 0.027469999999999883,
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
        "provider_symbol": "XAUT",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-11-15T12:06:24+00:00",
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
    "symbol": "XRPUSDT",
    "base_asset": "XRP",
    "price": 0.963,
    "score": -8.93204896702676,
    "setup": "趋势中，等回调入场",
    "verdict": "只观察",
    "entry_low": 0.9292349999999999,
    "entry_high": 0.9549607142857143,
    "stop_loss": 0.879605,
    "take_profit_1": 1.111216,
    "take_profit_2": 1.15566464,
    "risk_reward_1": 2.7061995656646483,
    "risk_reward_2": 3.417459092467711,
    "pct_24h": -3.552,
    "pct_3d": -7.162826568977165,
    "pct_7d": -17.253823681044857,
    "quote_volume_24h": 266069555.69735,
    "trades_24h": 1285608,
    "high_low_range_24h": 11.791713325867859,
    "rsi_1h": 66.3557213930348,
    "rsi_4h": 41.56250000000001,
    "ema20_4h": 0.99532276174881,
    "ema50_4h": 1.0589042937255426,
    "ema20_1d": 1.149764536225854,
    "ema50_1d": 1.2499686644743235,
    "atr_4h": 0.03215714285714288,
    "macd_hist_4h": -0.0014261893442014464,
    "volume_ratio_24h": 1.9763570336194352,
    "support_level": 0.893,
    "recent_low_4h_18": 0.893,
    "recent_high_4h_36": 1.1168,
    "distance_to_support_pct": 7.838745800671898,
    "binance_trade_url": "https://www.binance.com/en/trade/XRP_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AXRPUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=XRP",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=XRP",
    "invalidation": "跌破 0.879605 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-09T12:00+00:00",
        "open": 1.081,
        "high": 1.1168,
        "low": 1.0797,
        "close": 1.1148,
        "quote_volume": 29483455.30491,
        "trades": 166913
      },
      {
        "open_time_utc": "2026-11-09T16:00+00:00",
        "open": 1.1147,
        "high": 1.1148,
        "low": 1.084,
        "close": 1.0943,
        "quote_volume": 19073341.87259,
        "trades": 117672
      },
      {
        "open_time_utc": "2026-11-09T20:00+00:00",
        "open": 1.0944,
        "high": 1.1073,
        "low": 1.0883,
        "close": 1.0989,
        "quote_volume": 16115044.11602,
        "trades": 79677
      },
      {
        "open_time_utc": "2026-11-10T00:00+00:00",
        "open": 1.0989,
        "high": 1.1058,
        "low": 1.0899,
        "close": 1.0934,
        "quote_volume": 16431072.22468,
        "trades": 79300
      },
      {
        "open_time_utc": "2026-11-10T04:00+00:00",
        "open": 1.0934,
        "high": 1.1063,
        "low": 1.0901,
        "close": 1.096,
        "quote_volume": 17226060.13174,
        "trades": 65929
      },
      {
        "open_time_utc": "2026-11-10T08:00+00:00",
        "open": 1.0961,
        "high": 1.097,
        "low": 1.0751,
        "close": 1.0791,
        "quote_volume": 21444220.76217,
        "trades": 99839
      },
      {
        "open_time_utc": "2026-11-10T12:00+00:00",
        "open": 1.0792,
        "high": 1.0849,
        "low": 1.0311,
        "close": 1.0419,
        "quote_volume": 53637964.1393,
        "trades": 194050
      },
      {
        "open_time_utc": "2026-11-10T16:00+00:00",
        "open": 1.0419,
        "high": 1.0738,
        "low": 1.0388,
        "close": 1.066,
        "quote_volume": 38932527.55728,
        "trades": 145314
      },
      {
        "open_time_utc": "2026-11-10T20:00+00:00",
        "open": 1.066,
        "high": 1.0672,
        "low": 1.0505,
        "close": 1.0565,
        "quote_volume": 13221536.49704,
        "trades": 56661
      },
      {
        "open_time_utc": "2026-11-11T00:00+00:00",
        "open": 1.0565,
        "high": 1.0652,
        "low": 1.0471,
        "close": 1.0585,
        "quote_volume": 21281955.46565,
        "trades": 72990
      },
      {
        "open_time_utc": "2026-11-11T04:00+00:00",
        "open": 1.0586,
        "high": 1.0638,
        "low": 1.0497,
        "close": 1.0597,
        "quote_volume": 17297868.79594,
        "trades": 61034
      },
      {
        "open_time_utc": "2026-11-11T08:00+00:00",
        "open": 1.0598,
        "high": 1.0677,
        "low": 1.0544,
        "close": 1.0587,
        "quote_volume": 11779903.40604,
        "trades": 74047
      },
      {
        "open_time_utc": "2026-11-11T12:00+00:00",
        "open": 1.0587,
        "high": 1.0795,
        "low": 1.0518,
        "close": 1.0727,
        "quote_volume": 19721178.96857,
        "trades": 97209
      },
      {
        "open_time_utc": "2026-11-11T16:00+00:00",
        "open": 1.0726,
        "high": 1.0808,
        "low": 1.0547,
        "close": 1.0598,
        "quote_volume": 19940738.41683,
        "trades": 94572
      },
      {
        "open_time_utc": "2026-11-11T20:00+00:00",
        "open": 1.0598,
        "high": 1.0685,
        "low": 1.041,
        "close": 1.0524,
        "quote_volume": 20492037.87241,
        "trades": 89388
      },
      {
        "open_time_utc": "2026-11-12T00:00+00:00",
        "open": 1.0523,
        "high": 1.0611,
        "low": 1.0423,
        "close": 1.0482,
        "quote_volume": 15774582.27658,
        "trades": 80186
      },
      {
        "open_time_utc": "2026-11-12T04:00+00:00",
        "open": 1.0483,
        "high": 1.05,
        "low": 1.0372,
        "close": 1.044,
        "quote_volume": 10169937.30426,
        "trades": 50837
      },
      {
        "open_time_utc": "2026-11-12T08:00+00:00",
        "open": 1.044,
        "high": 1.0568,
        "low": 1.0353,
        "close": 1.0386,
        "quote_volume": 11005991.84672,
        "trades": 67289
      },
      {
        "open_time_utc": "2026-11-12T12:00+00:00",
        "open": 1.0385,
        "high": 1.0403,
        "low": 1.0164,
        "close": 1.0269,
        "quote_volume": 32190588.42565,
        "trades": 170839
      },
      {
        "open_time_utc": "2026-11-12T16:00+00:00",
        "open": 1.0269,
        "high": 1.035,
        "low": 1.0201,
        "close": 1.0332,
        "quote_volume": 11561013.42723,
        "trades": 76515
      },
      {
        "open_time_utc": "2026-11-12T20:00+00:00",
        "open": 1.0332,
        "high": 1.044,
        "low": 1.0301,
        "close": 1.0413,
        "quote_volume": 12771056.74951,
        "trades": 57515
      },
      {
        "open_time_utc": "2026-11-13T00:00+00:00",
        "open": 1.0412,
        "high": 1.0439,
        "low": 0.9975,
        "close": 1.0062,
        "quote_volume": 30500401.43575,
        "trades": 144485
      },
      {
        "open_time_utc": "2026-11-13T04:00+00:00",
        "open": 1.0062,
        "high": 1.033,
        "low": 1.0012,
        "close": 1.0256,
        "quote_volume": 35228181.4386,
        "trades": 159027
      },
      {
        "open_time_utc": "2026-11-13T08:00+00:00",
        "open": 1.0257,
        "high": 1.0338,
        "low": 1.0169,
        "close": 1.0235,
        "quote_volume": 16639520.08653,
        "trades": 83653
      },
      {
        "open_time_utc": "2026-11-13T12:00+00:00",
        "open": 1.0236,
        "high": 1.0437,
        "low": 1.0089,
        "close": 1.0209,
        "quote_volume": 29838247.87183,
        "trades": 133010
      },
      {
        "open_time_utc": "2026-11-13T16:00+00:00",
        "open": 1.0208,
        "high": 1.0298,
        "low": 1.0107,
        "close": 1.0279,
        "quote_volume": 10670514.72678,
        "trades": 56022
      },
      {
        "open_time_utc": "2026-11-13T20:00+00:00",
        "open": 1.028,
        "high": 1.0297,
        "low": 1.0013,
        "close": 1.011,
        "quote_volume": 15562727.9237,
        "trades": 65115
      },
      {
        "open_time_utc": "2026-11-14T00:00+00:00",
        "open": 1.0109,
        "high": 1.0138,
        "low": 0.9843,
        "close": 0.9905,
        "quote_volume": 29265662.2046,
        "trades": 146850
      },
      {
        "open_time_utc": "2026-11-14T04:00+00:00",
        "open": 0.9906,
        "high": 1.0004,
        "low": 0.98,
        "close": 0.9827,
        "quote_volume": 18947961.76393,
        "trades": 94635
      },
      {
        "open_time_utc": "2026-11-14T08:00+00:00",
        "open": 0.9826,
        "high": 0.9954,
        "low": 0.9818,
        "close": 0.9948,
        "quote_volume": 15573069.05265,
        "trades": 67134
      },
      {
        "open_time_utc": "2026-11-14T12:00+00:00",
        "open": 0.9948,
        "high": 0.9983,
        "low": 0.9669,
        "close": 0.9719,
        "quote_volume": 33151875.70348,
        "trades": 167979
      },
      {
        "open_time_utc": "2026-11-14T16:00+00:00",
        "open": 0.9718,
        "high": 0.9731,
        "low": 0.9457,
        "close": 0.9534,
        "quote_volume": 45638546.46799,
        "trades": 237011
      },
      {
        "open_time_utc": "2026-11-14T20:00+00:00",
        "open": 0.9535,
        "high": 0.9575,
        "low": 0.893,
        "close": 0.9144,
        "quote_volume": 81321417.1345,
        "trades": 342179
      },
      {
        "open_time_utc": "2026-11-15T00:00+00:00",
        "open": 0.9144,
        "high": 0.9685,
        "low": 0.8992,
        "close": 0.9671,
        "quote_volume": 61184801.08,
        "trades": 301930
      },
      {
        "open_time_utc": "2026-11-15T04:00+00:00",
        "open": 0.9672,
        "high": 0.9794,
        "low": 0.9431,
        "close": 0.9478,
        "quote_volume": 26982021.91346,
        "trades": 117173
      },
      {
        "open_time_utc": "2026-11-15T08:00+00:00",
        "open": 0.9477,
        "high": 0.9725,
        "low": 0.9457,
        "close": 0.963,
        "quote_volume": 17744081.72873,
        "trades": 116828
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
        "provider_asset_id": "XRPUSDT",
        "provider_symbol": "XRPUSDT",
        "price_usd": 0.963,
        "pct_24h": -3.552,
        "volume_24h": 266069555.69735,
        "last_updated": null,
        "fetched_at_utc": "2026-11-15T12:06:24+00:00",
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
        "price_usd": 0.961814,
        "pct_24h": -3.34498,
        "volume_24h": 3940994383.0,
        "last_updated": "2026-11-15T12:05:49.000Z",
        "fetched_at_utc": "2026-11-15T12:06:24+00:00",
        "price_diff_pct": 0.12315680166147668,
        "pct_24h_diff": 0.20701999999999998,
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
        "fetched_at_utc": "2026-11-15T12:06:24+00:00",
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
    "symbol": "BTCUSDT",
    "base_asset": "BTC",
    "price": 65351.0,
    "score": -9.05915316227823,
    "setup": "趋势中，等回调入场",
    "verdict": "只观察",
    "entry_low": 63579.770000000004,
    "entry_high": 64929.27857142857,
    "stop_loss": 61075.909999999996,
    "take_profit_1": 75190.3391,
    "take_profit_2": 78197.952664,
    "risk_reward_1": 3.4404346772852428,
    "risk_reward_2": 4.386637422776313,
    "pct_24h": -2.9,
    "pct_3d": -10.367023250040642,
    "pct_7d": -13.989219006420239,
    "quote_volume_24h": 2694997702.5876236,
    "trades_24h": 9832268,
    "high_low_range_24h": 8.500322549430717,
    "rsi_1h": 55.422355207210266,
    "rsi_4h": 32.70343508637251,
    "ema20_4h": 67869.38607624175,
    "ema50_4h": 71239.31786195825,
    "ema20_1d": 74918.38434523746,
    "ema50_1d": 77660.63974617166,
    "atr_4h": 1686.885714285714,
    "macd_hist_4h": -216.9910054588995,
    "volume_ratio_24h": 2.026814134009223,
    "support_level": 62006.0,
    "recent_low_4h_18": 62006.0,
    "recent_high_4h_36": 75568.18,
    "distance_to_support_pct": 5.394639228461773,
    "binance_trade_url": "https://www.binance.com/en/trade/BTC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BTC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BTC",
    "invalidation": "跌破 61075.91 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-10T12:00+00:00",
        "open": 74420.02,
        "high": 74843.82,
        "low": 72866.0,
        "close": 73216.01,
        "quote_volume": 419873786.9936445,
        "trades": 1222994
      },
      {
        "open_time_utc": "2026-11-10T16:00+00:00",
        "open": 73216.01,
        "high": 73679.66,
        "low": 72727.27,
        "close": 73473.07,
        "quote_volume": 274305848.5826536,
        "trades": 968961
      },
      {
        "open_time_utc": "2026-11-10T20:00+00:00",
        "open": 73473.07,
        "high": 74055.71,
        "low": 73312.01,
        "close": 73796.06,
        "quote_volume": 120563249.4720192,
        "trades": 436702
      },
      {
        "open_time_utc": "2026-11-11T00:00+00:00",
        "open": 73796.06,
        "high": 74034.64,
        "low": 73209.12,
        "close": 73770.16,
        "quote_volume": 203594174.885549,
        "trades": 584910
      },
      {
        "open_time_utc": "2026-11-11T04:00+00:00",
        "open": 73770.16,
        "high": 74112.0,
        "low": 73478.0,
        "close": 74089.27,
        "quote_volume": 243855968.7896265,
        "trades": 548777
      },
      {
        "open_time_utc": "2026-11-11T08:00+00:00",
        "open": 74089.27,
        "high": 74179.64,
        "low": 73563.0,
        "close": 73992.38,
        "quote_volume": 148676461.1303246,
        "trades": 547303
      },
      {
        "open_time_utc": "2026-11-11T12:00+00:00",
        "open": 73992.38,
        "high": 74474.0,
        "low": 73390.13,
        "close": 73991.97,
        "quote_volume": 186923532.8170496,
        "trades": 864843
      },
      {
        "open_time_utc": "2026-11-11T16:00+00:00",
        "open": 73991.97,
        "high": 74780.0,
        "low": 73920.0,
        "close": 74394.99,
        "quote_volume": 250018994.6774644,
        "trades": 731489
      },
      {
        "open_time_utc": "2026-11-11T20:00+00:00",
        "open": 74395.0,
        "high": 74811.45,
        "low": 73480.0,
        "close": 74015.19,
        "quote_volume": 161298193.5964522,
        "trades": 427121
      },
      {
        "open_time_utc": "2026-11-12T00:00+00:00",
        "open": 74015.2,
        "high": 74217.49,
        "low": 73589.6,
        "close": 73807.45,
        "quote_volume": 118901227.2193769,
        "trades": 451769
      },
      {
        "open_time_utc": "2026-11-12T04:00+00:00",
        "open": 73807.46,
        "high": 73866.72,
        "low": 73422.0,
        "close": 73660.61,
        "quote_volume": 87096002.3809641,
        "trades": 273295
      },
      {
        "open_time_utc": "2026-11-12T08:00+00:00",
        "open": 73660.6,
        "high": 73696.86,
        "low": 72789.0,
        "close": 72957.41,
        "quote_volume": 121694301.9024177,
        "trades": 412999
      },
      {
        "open_time_utc": "2026-11-12T12:00+00:00",
        "open": 72957.41,
        "high": 73152.01,
        "low": 71255.02,
        "close": 71710.05,
        "quote_volume": 462170621.1319158,
        "trades": 1484580
      },
      {
        "open_time_utc": "2026-11-12T16:00+00:00",
        "open": 71710.05,
        "high": 72223.8,
        "low": 71438.74,
        "close": 71686.75,
        "quote_volume": 211675017.9652364,
        "trades": 629015
      },
      {
        "open_time_utc": "2026-11-12T20:00+00:00",
        "open": 71686.75,
        "high": 71701.22,
        "low": 71113.06,
        "close": 71460.0,
        "quote_volume": 101181517.3498,
        "trades": 286254
      },
      {
        "open_time_utc": "2026-11-13T00:00+00:00",
        "open": 71460.0,
        "high": 71514.01,
        "low": 68527.89,
        "close": 68965.01,
        "quote_volume": 595734435.3191861,
        "trades": 1583550
      },
      {
        "open_time_utc": "2026-11-13T04:00+00:00",
        "open": 68965.01,
        "high": 69371.19,
        "low": 67568.0,
        "close": 68594.01,
        "quote_volume": 508829663.5368844,
        "trades": 1514124
      },
      {
        "open_time_utc": "2026-11-13T08:00+00:00",
        "open": 68594.01,
        "high": 69571.37,
        "low": 68516.29,
        "close": 69318.23,
        "quote_volume": 293644440.1024586,
        "trades": 850397
      },
      {
        "open_time_utc": "2026-11-13T12:00+00:00",
        "open": 69318.23,
        "high": 70214.31,
        "low": 68103.0,
        "close": 68899.65,
        "quote_volume": 390241881.6692568,
        "trades": 1285015
      },
      {
        "open_time_utc": "2026-11-13T16:00+00:00",
        "open": 68899.65,
        "high": 69134.01,
        "low": 68383.99,
        "close": 69060.5,
        "quote_volume": 116460424.1693084,
        "trades": 499893
      },
      {
        "open_time_utc": "2026-11-13T20:00+00:00",
        "open": 69060.5,
        "high": 69118.02,
        "low": 67865.0,
        "close": 68314.0,
        "quote_volume": 145118041.8267665,
        "trades": 493848
      },
      {
        "open_time_utc": "2026-11-14T00:00+00:00",
        "open": 68314.01,
        "high": 68446.21,
        "low": 66613.55,
        "close": 66755.66,
        "quote_volume": 334890071.8267036,
        "trades": 1052259
      },
      {
        "open_time_utc": "2026-11-14T04:00+00:00",
        "open": 66755.91,
        "high": 67460.01,
        "low": 66456.0,
        "close": 67165.42,
        "quote_volume": 228826357.7813419,
        "trades": 984149
      },
      {
        "open_time_utc": "2026-11-14T08:00+00:00",
        "open": 67165.42,
        "high": 67523.05,
        "low": 66966.79,
        "close": 67272.79,
        "quote_volume": 182755083.4169833,
        "trades": 587780
      },
      {
        "open_time_utc": "2026-11-14T12:00+00:00",
        "open": 67272.79,
        "high": 67322.87,
        "low": 65066.66,
        "close": 65742.01,
        "quote_volume": 534265883.3019812,
        "trades": 1635734
      },
      {
        "open_time_utc": "2026-11-14T16:00+00:00",
        "open": 65742.0,
        "high": 66189.88,
        "low": 65000.0,
        "close": 65727.61,
        "quote_volume": 298453554.7141606,
        "trades": 1565037
      },
      {
        "open_time_utc": "2026-11-14T20:00+00:00",
        "open": 65727.61,
        "high": 65884.01,
        "low": 63320.0,
        "close": 64150.0,
        "quote_volume": 574696735.6349636,
        "trades": 1658069
      },
      {
        "open_time_utc": "2026-11-15T00:00+00:00",
        "open": 64150.01,
        "high": 65595.77,
        "low": 62006.0,
        "close": 64825.99,
        "quote_volume": 730142413.5849757,
        "trades": 2646996
      },
      {
        "open_time_utc": "2026-11-15T04:00+00:00",
        "open": 64826.0,
        "high": 65169.23,
        "low": 63777.0,
        "close": 64012.6,
        "quote_volume": 212869420.9514101,
        "trades": 1024711
      },
      {
        "open_time_utc": "2026-11-15T08:00+00:00",
        "open": 64012.59,
        "high": 66132.01,
        "low": 63873.26,
        "close": 65351.0,
        "quote_volume": 342627594.7562711,
        "trades": 1271313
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
        "price_usd": 65351.0,
        "pct_24h": -2.9,
        "volume_24h": 2694997702.5876236,
        "last_updated": null,
        "fetched_at_utc": "2026-11-15T12:06:24+00:00",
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
        "price_usd": 65254.0,
        "pct_24h": -2.88015,
        "volume_24h": 56410431534.0,
        "last_updated": "2026-11-15T12:05:49.000Z",
        "fetched_at_utc": "2026-11-15T12:06:24+00:00",
        "price_diff_pct": 0.14842925127389023,
        "pct_24h_diff": 0.019849999999999923,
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
        "fetched_at_utc": "2026-11-15T12:06:24+00:00",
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
    "symbol": "LINKUSDT",
    "base_asset": "LINK",
    "price": 9.233,
    "score": -9.561860323150821,
    "setup": "趋势中，等回调入场",
    "verdict": "只观察",
    "entry_low": 8.894075,
    "entry_high": 9.152303571428572,
    "stop_loss": 8.44539,
    "take_profit_1": 10.77585,
    "take_profit_2": 11.206884,
    "risk_reward_1": 3.033338319411456,
    "risk_reward_2": 3.7793309342468095,
    "pct_24h": -4.102,
    "pct_3d": -7.549814759186935,
    "pct_7d": -13.967573611628758,
    "quote_volume_24h": 41746974.37636,
    "trades_24h": 456548,
    "high_low_range_24h": 12.304641940751115,
    "rsi_1h": 68.61788617886181,
    "rsi_4h": 38.58303249097473,
    "ema20_4h": 9.587631305148486,
    "ema50_4h": 10.08440938914599,
    "ema20_1d": 10.71901478010725,
    "ema50_1d": 11.413959705619398,
    "atr_4h": 0.32278571428571406,
    "macd_hist_4h": -0.04412630653271166,
    "volume_ratio_24h": 1.999993538817829,
    "support_level": 8.574,
    "recent_low_4h_18": 8.574,
    "recent_high_4h_36": 10.83,
    "distance_to_support_pct": 7.686027525075811,
    "binance_trade_url": "https://www.binance.com/en/trade/LINK_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ALINKUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=LINK",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=LINK",
    "invalidation": "跌破 8.44539 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-09T12:00+00:00",
        "open": 10.521,
        "high": 10.83,
        "low": 10.521,
        "close": 10.791,
        "quote_volume": 7098974.04751,
        "trades": 65956
      },
      {
        "open_time_utc": "2026-11-09T16:00+00:00",
        "open": 10.792,
        "high": 10.806,
        "low": 10.578,
        "close": 10.684,
        "quote_volume": 2869323.19796,
        "trades": 33252
      },
      {
        "open_time_utc": "2026-11-09T20:00+00:00",
        "open": 10.684,
        "high": 10.734,
        "low": 10.631,
        "close": 10.663,
        "quote_volume": 2451009.21024,
        "trades": 23777
      },
      {
        "open_time_utc": "2026-11-10T00:00+00:00",
        "open": 10.662,
        "high": 10.68,
        "low": 10.518,
        "close": 10.573,
        "quote_volume": 1598036.68939,
        "trades": 20703
      },
      {
        "open_time_utc": "2026-11-10T04:00+00:00",
        "open": 10.573,
        "high": 10.693,
        "low": 10.559,
        "close": 10.643,
        "quote_volume": 2077326.72187,
        "trades": 20901
      },
      {
        "open_time_utc": "2026-11-10T08:00+00:00",
        "open": 10.643,
        "high": 10.665,
        "low": 10.412,
        "close": 10.461,
        "quote_volume": 2956762.86407,
        "trades": 31027
      },
      {
        "open_time_utc": "2026-11-10T12:00+00:00",
        "open": 10.461,
        "high": 10.605,
        "low": 10.102,
        "close": 10.263,
        "quote_volume": 8939434.41071,
        "trades": 83320
      },
      {
        "open_time_utc": "2026-11-10T16:00+00:00",
        "open": 10.264,
        "high": 10.333,
        "low": 10.133,
        "close": 10.307,
        "quote_volume": 3955460.09563,
        "trades": 51736
      },
      {
        "open_time_utc": "2026-11-10T20:00+00:00",
        "open": 10.308,
        "high": 10.382,
        "low": 10.23,
        "close": 10.296,
        "quote_volume": 1331905.30778,
        "trades": 20479
      },
      {
        "open_time_utc": "2026-11-11T00:00+00:00",
        "open": 10.295,
        "high": 10.45,
        "low": 10.288,
        "close": 10.388,
        "quote_volume": 1743632.36566,
        "trades": 20680
      },
      {
        "open_time_utc": "2026-11-11T04:00+00:00",
        "open": 10.389,
        "high": 10.42,
        "low": 10.235,
        "close": 10.353,
        "quote_volume": 1480724.34655,
        "trades": 19190
      },
      {
        "open_time_utc": "2026-11-11T08:00+00:00",
        "open": 10.354,
        "high": 10.432,
        "low": 10.3,
        "close": 10.398,
        "quote_volume": 2119505.33901,
        "trades": 24502
      },
      {
        "open_time_utc": "2026-11-11T12:00+00:00",
        "open": 10.399,
        "high": 10.55,
        "low": 10.282,
        "close": 10.496,
        "quote_volume": 2277045.45365,
        "trades": 37615
      },
      {
        "open_time_utc": "2026-11-11T16:00+00:00",
        "open": 10.497,
        "high": 10.592,
        "low": 10.414,
        "close": 10.467,
        "quote_volume": 2612851.36125,
        "trades": 34129
      },
      {
        "open_time_utc": "2026-11-11T20:00+00:00",
        "open": 10.467,
        "high": 10.51,
        "low": 10.02,
        "close": 10.19,
        "quote_volume": 7989246.77909,
        "trades": 73135
      },
      {
        "open_time_utc": "2026-11-12T00:00+00:00",
        "open": 10.189,
        "high": 10.258,
        "low": 10.083,
        "close": 10.113,
        "quote_volume": 2884789.28825,
        "trades": 33147
      },
      {
        "open_time_utc": "2026-11-12T04:00+00:00",
        "open": 10.113,
        "high": 10.134,
        "low": 10.016,
        "close": 10.109,
        "quote_volume": 1932999.99801,
        "trades": 19759
      },
      {
        "open_time_utc": "2026-11-12T08:00+00:00",
        "open": 10.109,
        "high": 10.122,
        "low": 9.935,
        "close": 10.0,
        "quote_volume": 2605086.16222,
        "trades": 23493
      },
      {
        "open_time_utc": "2026-11-12T12:00+00:00",
        "open": 10.0,
        "high": 10.03,
        "low": 9.77,
        "close": 9.969,
        "quote_volume": 8015565.3369,
        "trades": 69883
      },
      {
        "open_time_utc": "2026-11-12T16:00+00:00",
        "open": 9.968,
        "high": 10.08,
        "low": 9.942,
        "close": 10.054,
        "quote_volume": 2948366.65595,
        "trades": 34870
      },
      {
        "open_time_utc": "2026-11-12T20:00+00:00",
        "open": 10.053,
        "high": 10.15,
        "low": 10.007,
        "close": 10.149,
        "quote_volume": 2034199.78032,
        "trades": 20263
      },
      {
        "open_time_utc": "2026-11-13T00:00+00:00",
        "open": 10.149,
        "high": 10.166,
        "low": 9.623,
        "close": 9.739,
        "quote_volume": 5208374.06069,
        "trades": 63759
      },
      {
        "open_time_utc": "2026-11-13T04:00+00:00",
        "open": 9.738,
        "high": 9.975,
        "low": 9.64,
        "close": 9.883,
        "quote_volume": 5343137.28796,
        "trades": 63273
      },
      {
        "open_time_utc": "2026-11-13T08:00+00:00",
        "open": 9.883,
        "high": 10.02,
        "low": 9.846,
        "close": 10.006,
        "quote_volume": 2289144.87717,
        "trades": 27344
      },
      {
        "open_time_utc": "2026-11-13T12:00+00:00",
        "open": 10.007,
        "high": 10.25,
        "low": 9.797,
        "close": 9.933,
        "quote_volume": 5407290.79883,
        "trades": 58549
      },
      {
        "open_time_utc": "2026-11-13T16:00+00:00",
        "open": 9.932,
        "high": 10.061,
        "low": 9.837,
        "close": 10.037,
        "quote_volume": 2037718.12456,
        "trades": 29363
      },
      {
        "open_time_utc": "2026-11-13T20:00+00:00",
        "open": 10.036,
        "high": 10.041,
        "low": 9.728,
        "close": 9.858,
        "quote_volume": 2293384.65086,
        "trades": 29971
      },
      {
        "open_time_utc": "2026-11-14T00:00+00:00",
        "open": 9.858,
        "high": 9.899,
        "low": 9.541,
        "close": 9.561,
        "quote_volume": 6566987.75365,
        "trades": 65354
      },
      {
        "open_time_utc": "2026-11-14T04:00+00:00",
        "open": 9.562,
        "high": 9.726,
        "low": 9.512,
        "close": 9.57,
        "quote_volume": 3314175.0928,
        "trades": 40848
      },
      {
        "open_time_utc": "2026-11-14T08:00+00:00",
        "open": 9.57,
        "high": 9.671,
        "low": 9.55,
        "close": 9.616,
        "quote_volume": 1502794.98587,
        "trades": 22926
      },
      {
        "open_time_utc": "2026-11-14T12:00+00:00",
        "open": 9.615,
        "high": 9.634,
        "low": 9.184,
        "close": 9.279,
        "quote_volume": 6021542.0671,
        "trades": 71481
      },
      {
        "open_time_utc": "2026-11-14T16:00+00:00",
        "open": 9.278,
        "high": 9.281,
        "low": 9.016,
        "close": 9.071,
        "quote_volume": 5517758.62227,
        "trades": 73856
      },
      {
        "open_time_utc": "2026-11-14T20:00+00:00",
        "open": 9.072,
        "high": 9.113,
        "low": 8.574,
        "close": 8.885,
        "quote_volume": 12166985.09524,
        "trades": 125044
      },
      {
        "open_time_utc": "2026-11-15T00:00+00:00",
        "open": 8.886,
        "high": 9.2,
        "low": 8.621,
        "close": 9.119,
        "quote_volume": 9532803.29775,
        "trades": 100205
      },
      {
        "open_time_utc": "2026-11-15T04:00+00:00",
        "open": 9.118,
        "high": 9.171,
        "low": 8.985,
        "close": 9.038,
        "quote_volume": 3737227.91896,
        "trades": 39353
      },
      {
        "open_time_utc": "2026-11-15T08:00+00:00",
        "open": 9.037,
        "high": 9.301,
        "low": 8.993,
        "close": 9.233,
        "quote_volume": 4728282.71734,
        "trades": 46130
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
        "provider_asset_id": "LINKUSDT",
        "provider_symbol": "LINKUSDT",
        "price_usd": 9.233,
        "pct_24h": -4.102,
        "volume_24h": 41746974.37636,
        "last_updated": null,
        "fetched_at_utc": "2026-11-15T12:06:24+00:00",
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
        "price_usd": 9.23,
        "pct_24h": -4.04083,
        "volume_24h": 438147602.0,
        "last_updated": "2026-11-15T12:05:49.000Z",
        "fetched_at_utc": "2026-11-15T12:06:24+00:00",
        "price_diff_pct": 0.03249214773096625,
        "pct_24h_diff": 0.06117000000000061,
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
        "fetched_at_utc": "2026-11-15T12:06:24+00:00",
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
