---
created: 2026-11-25 20:10:09 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: f0072b799082
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-11-25 20:10:09 CST
- Run ID：`20261125_120503_9483fd5c`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：f0072b799082
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-11-25T12:05:44.352000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-7.876148911387448; ETH 7d=-7.933124369821587.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=zcash&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `XRP` | `REJECT` | 回踩支撑/4h EMA 附近 | 0.90661 - 0.91173 | 0.88005 | 1.0209 | 1.0617 或跌破 4h 关键支撑 | 3.84-5.24 | 只观察 |
| 2 | `SOL` | `REJECT` | 回踩支撑/4h EMA 附近 | 67.4246 - 67.7526 | 65.2533 | 78.0876 | 81.2111 或跌破 4h 关键支撑 | 4.50-5.83 | 只观察 |
| 3 | `BTC` | `REJECT` | 回踩支撑/4h EMA 附近 | 58,573.16 - 58,816.26 | 57,284.82 | 64,280.10 | 66,851.31 或跌破 4h 关键支撑 | 3.96-5.79 | 只观察 |
| 4 | `ETH` | `REJECT` | 回踩支撑/4h EMA 附近 | 1,636.38 - 1,643.75 | 1,595.65 | 1,835.84 | 1,909.28 或跌破 4h 关键支撑 | 4.41-6.06 | 只观察 |
| 5 | `BNB` | `REJECT` | 回踩支撑/4h EMA 附近 | 538.47 - 540.56 | 527.60 | 591.03 | 614.67 或跌破 4h 关键支撑 | 4.32-6.31 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `XRP` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.33% | 0.06 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `SOL` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.04% | 0.10 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `BTC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.32% | 0.02 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `ETH` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.09% | 0.07 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `BNB` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.15% | 0.05 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. XRP `XRPUSDT`

![XRPUSDT evidence chart](charts/f0072b799082_XRPUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -2.68%，7d -7.53%，4h RSI 43.47，24h 成交额 $83.4M。
- 交易失效条件：跌破 0.88004866 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | XRPUSDT | 0.90900 | -2.68% | $83.4M | 0.00% | 0.00 pts | 2026-11-25T12:09:14+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ripple | 0.90602 | -2.75% | $1.35B | 0.33% | 0.06 pts | 2026-11-25T12:08:46.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-25T12:09:14+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.90900 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -2.68% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -7.53% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.92931 | 判断短期趋势支撑 |
| 4h EMA50 | 0.94812 | 判断中期趋势支撑 |
| 1d EMA20 | 1.0191 | 判断日线趋势 |
| 1d EMA50 | 1.1496 | 判断日线趋势 |
| 4h RSI14 | 43.47 | 判断是否过热/过弱 |
| 4h ATR14 | 0.02532 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.90480 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1.0260 | TP/压力参考 |
| 支撑位 | 0.90480 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.90480`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.90661 - 0.91173`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.88005`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1.0209`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1.0617`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-23T20:00+00:00 | 0.94400 | 0.94770 | 0.93390 | 0.94070 | $19.1M | 90507 |
| 2026-11-24T00:00+00:00 | 0.94060 | 0.95490 | 0.93230 | 0.94870 | $19.1M | 107752 |
| 2026-11-24T04:00+00:00 | 0.94860 | 0.96150 | 0.94250 | 0.94390 | $18.2M | 64746 |
| 2026-11-24T08:00+00:00 | 0.94380 | 0.94850 | 0.92450 | 0.93400 | $19.2M | 84854 |
| 2026-11-24T12:00+00:00 | 0.93400 | 0.93510 | 0.90960 | 0.91410 | $25.1M | 100545 |
| 2026-11-24T16:00+00:00 | 0.91400 | 0.92830 | 0.90930 | 0.91760 | $9.2M | 70641 |
| 2026-11-24T20:00+00:00 | 0.91760 | 0.92770 | 0.91600 | 0.92510 | $11.8M | 50839 |
| 2026-11-25T00:00+00:00 | 0.92500 | 0.92550 | 0.91110 | 0.92100 | $13.0M | 60137 |
| 2026-11-25T04:00+00:00 | 0.92090 | 0.92370 | 0.91000 | 0.91470 | $13.4M | 56916 |
| 2026-11-25T08:00+00:00 | 0.91480 | 0.92740 | 0.90480 | 0.90900 | $11.1M | 62792 |

### 2. SOL `SOLUSDT`

![SOLUSDT evidence chart](charts/f0072b799082_SOLUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -4.59%，7d -9.07%，4h RSI 36.23，24h 成交额 $190.3M。
- 交易失效条件：跌破 65.253294 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/SOL_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ASOLUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=SOL)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=SOL)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | SOLUSDT | 67.5500 | -4.59% | $190.3M | 0.00% | 0.00 pts | 2026-11-25T12:09:14+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | solana | 67.5200 | -4.49% | $2.56B | 0.04% | 0.10 pts | 2026-11-25T12:08:46.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-25T12:09:14+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 67.5500 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -4.59% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -9.07% | 判断短线趋势是否延续 |
| 4h EMA20 | 70.2120 | 判断短期趋势支撑 |
| 4h EMA50 | 71.8827 | 判断中期趋势支撑 |
| 1d EMA20 | 77.8515 | 判断日线趋势 |
| 1d EMA50 | 88.2837 | 判断日线趋势 |
| 4h RSI14 | 36.23 | 判断是否过热/过弱 |
| 4h ATR14 | 2.0307 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 67.2900 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 78.4800 | TP/压力参考 |
| 支撑位 | 67.2900 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `67.2900`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `67.4246 - 67.7526`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `65.2533`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `78.0876`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `81.2111`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-23T20:00+00:00 | 73.0900 | 73.4300 | 71.6000 | 72.0300 | $34.4M | 109308 |
| 2026-11-24T00:00+00:00 | 72.0200 | 72.6900 | 70.1100 | 71.4000 | $31.4M | 141496 |
| 2026-11-24T04:00+00:00 | 71.3900 | 72.1000 | 71.3600 | 71.5000 | $19.5M | 90415 |
| 2026-11-24T08:00+00:00 | 71.4900 | 71.6900 | 69.9400 | 70.9000 | $30.4M | 124111 |
| 2026-11-24T12:00+00:00 | 70.9000 | 70.9800 | 68.5800 | 69.0500 | $55.3M | 208137 |
| 2026-11-24T16:00+00:00 | 69.0600 | 69.8500 | 68.5700 | 69.0100 | $22.1M | 105516 |
| 2026-11-24T20:00+00:00 | 69.0200 | 70.1100 | 68.9000 | 69.6900 | $13.3M | 60873 |
| 2026-11-25T00:00+00:00 | 69.6900 | 69.9100 | 68.5000 | 69.3400 | $38.2M | 112797 |
| 2026-11-25T04:00+00:00 | 69.3300 | 69.4300 | 67.7200 | 67.8100 | $36.5M | 100444 |
| 2026-11-25T08:00+00:00 | 67.8200 | 68.5100 | 67.2900 | 67.5500 | $25.3M | 109789 |

### 3. BTC `BTCUSDT`

![BTCUSDT evidence chart](charts/f0072b799082_BTCUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -2.99%，7d -8.50%，4h RSI 29.53，24h 成交额 $1.24B。
- 交易失效条件：跌破 57284.819 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | BTCUSDT | 58,640.34 | -2.99% | $1.24B | 0.00% | 0.00 pts | 2026-11-25T12:09:14+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | bitcoin | 58,454.00 | -2.97% | $29.19B | 0.32% | 0.02 pts | 2026-11-25T12:08:46.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-25T12:09:14+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 58,640.34 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -2.99% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -8.50% | 判断短线趋势是否延续 |
| 4h EMA20 | 60,173.64 | 判断短期趋势支撑 |
| 4h EMA50 | 61,846.16 | 判断中期趋势支撑 |
| 1d EMA20 | 66,549.21 | 判断日线趋势 |
| 1d EMA50 | 72,478.66 | 判断日线趋势 |
| 4h RSI14 | 29.53 | 判断是否过热/过弱 |
| 4h ATR14 | 1,225.99 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 58,456.25 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 64,603.12 | TP/压力参考 |
| 支撑位 | 58,456.25 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `58,456.25`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `58,573.16 - 58,816.26`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `57,284.82`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `64,280.10`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `66,851.31`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-23T20:00+00:00 | 61,257.76 | 61,608.48 | 61,060.60 | 61,270.93 | $124.6M | 371313 |
| 2026-11-24T00:00+00:00 | 61,270.92 | 61,682.01 | 59,455.31 | 60,338.34 | $302.5M | 1114281 |
| 2026-11-24T04:00+00:00 | 60,338.34 | 60,768.56 | 60,279.91 | 60,436.01 | $133.5M | 796307 |
| 2026-11-24T08:00+00:00 | 60,436.01 | 60,564.00 | 59,390.86 | 60,424.37 | $229.2M | 1178498 |
| 2026-11-24T12:00+00:00 | 60,424.38 | 60,687.53 | 59,609.55 | 59,721.61 | $256.3M | 844947 |
| 2026-11-24T16:00+00:00 | 59,721.61 | 60,294.68 | 59,260.00 | 59,679.18 | $166.8M | 622458 |
| 2026-11-24T20:00+00:00 | 59,679.19 | 60,106.00 | 59,481.33 | 59,832.00 | $97.6M | 295775 |
| 2026-11-25T00:00+00:00 | 59,832.00 | 59,835.38 | 58,952.48 | 59,421.85 | $244.0M | 1073916 |
| 2026-11-25T04:00+00:00 | 59,421.85 | 59,421.85 | 58,633.12 | 58,738.33 | $192.3M | 808081 |
| 2026-11-25T08:00+00:00 | 58,738.33 | 59,489.63 | 58,456.25 | 58,640.34 | $288.8M | 934985 |

### 4. ETH `ETHUSDT`

![ETHUSDT evidence chart](charts/f0072b799082_ETHUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -3.65%，7d -8.72%，4h RSI 28.86，24h 成交额 $473.8M。
- 交易失效条件：跌破 1595.6451 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | ETHUSDT | 1,638.83 | -3.65% | $473.8M | 0.00% | 0.00 pts | 2026-11-25T12:09:14+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ethereum | 1,637.41 | -3.57% | $10.06B | 0.09% | 0.07 pts | 2026-11-25T12:08:46.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-25T12:09:14+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1,638.83 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -3.65% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -8.72% | 判断短线趋势是否延续 |
| 4h EMA20 | 1,688.82 | 判断短期趋势支撑 |
| 4h EMA50 | 1,739.31 | 判断中期趋势支撑 |
| 1d EMA20 | 1,886.90 | 判断日线趋势 |
| 1d EMA50 | 2,112.17 | 判断日线趋势 |
| 4h RSI14 | 28.86 | 判断是否过热/过弱 |
| 4h ATR14 | 38.6229 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 1,633.11 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1,845.07 | TP/压力参考 |
| 支撑位 | 1,633.11 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `1,633.11`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `1,636.38 - 1,643.75`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1,595.65`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1,835.84`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1,909.28`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-23T20:00+00:00 | 1,731.84 | 1,736.11 | 1,703.52 | 1,710.65 | $108.4M | 379820 |
| 2026-11-24T00:00+00:00 | 1,710.61 | 1,721.88 | 1,669.00 | 1,696.44 | $106.1M | 545420 |
| 2026-11-24T04:00+00:00 | 1,696.44 | 1,709.99 | 1,693.15 | 1,697.98 | $58.9M | 315590 |
| 2026-11-24T08:00+00:00 | 1,697.97 | 1,704.00 | 1,672.70 | 1,702.63 | $73.8M | 417716 |
| 2026-11-24T12:00+00:00 | 1,702.63 | 1,708.16 | 1,667.56 | 1,677.73 | $136.9M | 682216 |
| 2026-11-24T16:00+00:00 | 1,677.73 | 1,689.43 | 1,664.18 | 1,673.70 | $84.2M | 493171 |
| 2026-11-24T20:00+00:00 | 1,673.71 | 1,688.55 | 1,667.01 | 1,680.11 | $44.6M | 248646 |
| 2026-11-25T00:00+00:00 | 1,680.10 | 1,680.11 | 1,649.10 | 1,664.44 | $61.2M | 388451 |
| 2026-11-25T04:00+00:00 | 1,664.43 | 1,667.19 | 1,633.11 | 1,640.95 | $86.6M | 387518 |
| 2026-11-25T08:00+00:00 | 1,640.95 | 1,656.80 | 1,634.81 | 1,638.83 | $59.3M | 326440 |

### 5. BNB `BNBUSDT`

![BNBUSDT evidence chart](charts/f0072b799082_BNBUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -2.17%，7d -8.56%，4h RSI 30.83，24h 成交额 $46.3M。
- 交易失效条件：跌破 527.59606 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | BNBUSDT | 538.94 | -2.17% | $46.3M | 0.00% | 0.00 pts | 2026-11-25T12:09:14+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | binancecoin | 538.11 | -2.12% | $444.9M | 0.15% | 0.05 pts | 2026-11-25T12:08:46.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-25T12:09:14+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 538.94 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -2.17% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -8.56% | 判断短线趋势是否延续 |
| 4h EMA20 | 550.30 | 判断短期趋势支撑 |
| 4h EMA50 | 566.06 | 判断中期趋势支撑 |
| 1d EMA20 | 608.91 | 判断日线趋势 |
| 1d EMA50 | 661.65 | 判断日线趋势 |
| 4h RSI14 | 30.83 | 判断是否过热/过弱 |
| 4h ATR14 | 10.3650 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 537.40 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 594.00 | TP/压力参考 |
| 支撑位 | 537.40 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `537.40`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `538.47 - 540.56`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `527.60`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `591.03`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `614.67`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-23T20:00+00:00 | 559.55 | 560.77 | 554.70 | 556.65 | $6.3M | 55258 |
| 2026-11-24T00:00+00:00 | 556.65 | 562.19 | 544.65 | 552.67 | $12.3M | 102897 |
| 2026-11-24T04:00+00:00 | 552.66 | 555.92 | 551.29 | 552.00 | $6.0M | 62245 |
| 2026-11-24T08:00+00:00 | 552.00 | 553.00 | 543.26 | 551.51 | $8.8M | 128521 |
| 2026-11-24T12:00+00:00 | 551.51 | 554.53 | 544.60 | 546.00 | $10.7M | 100267 |
| 2026-11-24T16:00+00:00 | 545.98 | 551.76 | 543.61 | 547.90 | $8.0M | 61031 |
| 2026-11-24T20:00+00:00 | 547.90 | 550.89 | 546.40 | 548.62 | $3.8M | 31390 |
| 2026-11-25T00:00+00:00 | 548.63 | 548.77 | 539.72 | 543.55 | $8.0M | 78004 |
| 2026-11-25T04:00+00:00 | 543.56 | 544.92 | 537.40 | 539.22 | $7.3M | 62871 |
| 2026-11-25T08:00+00:00 | 539.21 | 544.55 | 537.81 | 538.94 | $8.4M | 85598 |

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
    "symbol": "XRPUSDT",
    "base_asset": "XRP",
    "price": 0.909,
    "score": -0.5365479299122811,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 0.9066096,
    "entry_high": 0.911727,
    "stop_loss": 0.8800486571428571,
    "take_profit_1": 1.02087,
    "take_profit_2": 1.0617048,
    "risk_reward_1": 3.8359570736493533,
    "risk_reward_2": 5.238268228368188,
    "pct_24h": -2.684,
    "pct_3d": -1.5167930660888396,
    "pct_7d": -7.527975584944047,
    "quote_volume_24h": 83443137.35734,
    "trades_24h": 402382,
    "high_low_range_24h": 3.105658709106973,
    "rsi_1h": 37.36462093862823,
    "rsi_4h": 43.471074380165305,
    "ema20_4h": 0.9293120838015547,
    "ema50_4h": 0.9481178221817335,
    "ema20_1d": 1.0191283486207001,
    "ema50_1d": 1.1496250974525044,
    "atr_4h": 0.025321428571428575,
    "macd_hist_4h": -0.0023578822019070496,
    "volume_ratio_24h": 0.6714238162934197,
    "support_level": 0.9048,
    "recent_low_4h_18": 0.9048,
    "recent_high_4h_36": 1.026,
    "distance_to_support_pct": 0.46419098143235527,
    "binance_trade_url": "https://www.binance.com/en/trade/XRP_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AXRPUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=XRP",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=XRP",
    "invalidation": "跌破 0.88004866 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-19T12:00+00:00",
        "open": 0.9893,
        "high": 0.9978,
        "low": 0.9648,
        "close": 0.9696,
        "quote_volume": 38670206.18893,
        "trades": 112521
      },
      {
        "open_time_utc": "2026-11-19T16:00+00:00",
        "open": 0.9696,
        "high": 0.9805,
        "low": 0.9607,
        "close": 0.9674,
        "quote_volume": 18482646.92289,
        "trades": 79729
      },
      {
        "open_time_utc": "2026-11-19T20:00+00:00",
        "open": 0.9673,
        "high": 0.9681,
        "low": 0.9527,
        "close": 0.9604,
        "quote_volume": 17071067.00302,
        "trades": 63768
      },
      {
        "open_time_utc": "2026-11-20T00:00+00:00",
        "open": 0.9604,
        "high": 0.9693,
        "low": 0.9477,
        "close": 0.9634,
        "quote_volume": 17456242.5742,
        "trades": 66152
      },
      {
        "open_time_utc": "2026-11-20T04:00+00:00",
        "open": 0.9634,
        "high": 0.9732,
        "low": 0.9555,
        "close": 0.9654,
        "quote_volume": 15873823.52251,
        "trades": 57280
      },
      {
        "open_time_utc": "2026-11-20T08:00+00:00",
        "open": 0.9653,
        "high": 0.9685,
        "low": 0.9515,
        "close": 0.9526,
        "quote_volume": 10715469.69719,
        "trades": 38113
      },
      {
        "open_time_utc": "2026-11-20T12:00+00:00",
        "open": 0.9525,
        "high": 0.9535,
        "low": 0.904,
        "close": 0.9105,
        "quote_volume": 39998199.88733,
        "trades": 153693
      },
      {
        "open_time_utc": "2026-11-20T16:00+00:00",
        "open": 0.9105,
        "high": 0.9217,
        "low": 0.8916,
        "close": 0.8949,
        "quote_volume": 42832532.8141,
        "trades": 160216
      },
      {
        "open_time_utc": "2026-11-20T20:00+00:00",
        "open": 0.8948,
        "high": 0.918,
        "low": 0.8842,
        "close": 0.9107,
        "quote_volume": 25205495.67864,
        "trades": 91848
      },
      {
        "open_time_utc": "2026-11-21T00:00+00:00",
        "open": 0.9107,
        "high": 0.9144,
        "low": 0.8723,
        "close": 0.8815,
        "quote_volume": 32132894.49601,
        "trades": 111162
      },
      {
        "open_time_utc": "2026-11-21T04:00+00:00",
        "open": 0.8814,
        "high": 0.9039,
        "low": 0.86,
        "close": 0.8916,
        "quote_volume": 40996111.35272,
        "trades": 175629
      },
      {
        "open_time_utc": "2026-11-21T08:00+00:00",
        "open": 0.8916,
        "high": 0.9127,
        "low": 0.8803,
        "close": 0.9036,
        "quote_volume": 15655600.6883,
        "trades": 80909
      },
      {
        "open_time_utc": "2026-11-21T12:00+00:00",
        "open": 0.9036,
        "high": 0.9348,
        "low": 0.9011,
        "close": 0.924,
        "quote_volume": 23205714.93136,
        "trades": 101825
      },
      {
        "open_time_utc": "2026-11-21T16:00+00:00",
        "open": 0.9239,
        "high": 0.9389,
        "low": 0.9228,
        "close": 0.9374,
        "quote_volume": 11658495.5233,
        "trades": 44672
      },
      {
        "open_time_utc": "2026-11-21T20:00+00:00",
        "open": 0.9373,
        "high": 0.9379,
        "low": 0.9258,
        "close": 0.9321,
        "quote_volume": 11781562.10155,
        "trades": 37404
      },
      {
        "open_time_utc": "2026-11-22T00:00+00:00",
        "open": 0.932,
        "high": 0.9345,
        "low": 0.9154,
        "close": 0.9191,
        "quote_volume": 13875972.4081,
        "trades": 53671
      },
      {
        "open_time_utc": "2026-11-22T04:00+00:00",
        "open": 0.9192,
        "high": 0.9232,
        "low": 0.9118,
        "close": 0.9157,
        "quote_volume": 9534837.74435,
        "trades": 45882
      },
      {
        "open_time_utc": "2026-11-22T08:00+00:00",
        "open": 0.9157,
        "high": 0.9388,
        "low": 0.9154,
        "close": 0.9286,
        "quote_volume": 17215303.98326,
        "trades": 72932
      },
      {
        "open_time_utc": "2026-11-22T12:00+00:00",
        "open": 0.9285,
        "high": 0.9375,
        "low": 0.9183,
        "close": 0.9248,
        "quote_volume": 12381189.88038,
        "trades": 62034
      },
      {
        "open_time_utc": "2026-11-22T16:00+00:00",
        "open": 0.9248,
        "high": 0.9313,
        "low": 0.9244,
        "close": 0.9293,
        "quote_volume": 7491712.03598,
        "trades": 35458
      },
      {
        "open_time_utc": "2026-11-22T20:00+00:00",
        "open": 0.9293,
        "high": 0.9303,
        "low": 0.9201,
        "close": 0.929,
        "quote_volume": 11345860.16628,
        "trades": 45006
      },
      {
        "open_time_utc": "2026-11-23T00:00+00:00",
        "open": 0.9291,
        "high": 0.9378,
        "low": 0.913,
        "close": 0.9327,
        "quote_volume": 16911820.16309,
        "trades": 69192
      },
      {
        "open_time_utc": "2026-11-23T04:00+00:00",
        "open": 0.9327,
        "high": 0.9468,
        "low": 0.9312,
        "close": 0.937,
        "quote_volume": 17750614.06838,
        "trades": 66359
      },
      {
        "open_time_utc": "2026-11-23T08:00+00:00",
        "open": 0.9371,
        "high": 0.9432,
        "low": 0.9349,
        "close": 0.9419,
        "quote_volume": 10046772.32661,
        "trades": 41609
      },
      {
        "open_time_utc": "2026-11-23T12:00+00:00",
        "open": 0.942,
        "high": 1.026,
        "low": 0.9359,
        "close": 0.9926,
        "quote_volume": 72800917.23034,
        "trades": 254514
      },
      {
        "open_time_utc": "2026-11-23T16:00+00:00",
        "open": 0.9925,
        "high": 0.9939,
        "low": 0.9397,
        "close": 0.944,
        "quote_volume": 33212302.23351,
        "trades": 135003
      },
      {
        "open_time_utc": "2026-11-23T20:00+00:00",
        "open": 0.944,
        "high": 0.9477,
        "low": 0.9339,
        "close": 0.9407,
        "quote_volume": 19098580.14373,
        "trades": 90507
      },
      {
        "open_time_utc": "2026-11-24T00:00+00:00",
        "open": 0.9406,
        "high": 0.9549,
        "low": 0.9323,
        "close": 0.9487,
        "quote_volume": 19122460.1508,
        "trades": 107752
      },
      {
        "open_time_utc": "2026-11-24T04:00+00:00",
        "open": 0.9486,
        "high": 0.9615,
        "low": 0.9425,
        "close": 0.9439,
        "quote_volume": 18203884.78944,
        "trades": 64746
      },
      {
        "open_time_utc": "2026-11-24T08:00+00:00",
        "open": 0.9438,
        "high": 0.9485,
        "low": 0.9245,
        "close": 0.934,
        "quote_volume": 19152755.25527,
        "trades": 84854
      },
      {
        "open_time_utc": "2026-11-24T12:00+00:00",
        "open": 0.934,
        "high": 0.9351,
        "low": 0.9096,
        "close": 0.9141,
        "quote_volume": 25136542.51768,
        "trades": 100545
      },
      {
        "open_time_utc": "2026-11-24T16:00+00:00",
        "open": 0.914,
        "high": 0.9283,
        "low": 0.9093,
        "close": 0.9176,
        "quote_volume": 9247012.62684,
        "trades": 70641
      },
      {
        "open_time_utc": "2026-11-24T20:00+00:00",
        "open": 0.9176,
        "high": 0.9277,
        "low": 0.916,
        "close": 0.9251,
        "quote_volume": 11804849.70755,
        "trades": 50839
      },
      {
        "open_time_utc": "2026-11-25T00:00+00:00",
        "open": 0.925,
        "high": 0.9255,
        "low": 0.9111,
        "close": 0.921,
        "quote_volume": 12971537.83668,
        "trades": 60137
      },
      {
        "open_time_utc": "2026-11-25T04:00+00:00",
        "open": 0.9209,
        "high": 0.9237,
        "low": 0.91,
        "close": 0.9147,
        "quote_volume": 13375393.92478,
        "trades": 56916
      },
      {
        "open_time_utc": "2026-11-25T08:00+00:00",
        "open": 0.9148,
        "high": 0.9274,
        "low": 0.9048,
        "close": 0.909,
        "quote_volume": 11067195.30313,
        "trades": 62792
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
        "price_usd": 0.909,
        "pct_24h": -2.684,
        "volume_24h": 83443137.35734,
        "last_updated": null,
        "fetched_at_utc": "2026-11-25T12:09:14+00:00",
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
        "price_usd": 0.906024,
        "pct_24h": -2.74794,
        "volume_24h": 1354187208.0,
        "last_updated": "2026-11-25T12:08:46.000Z",
        "fetched_at_utc": "2026-11-25T12:09:14+00:00",
        "price_diff_pct": 0.32739273927392504,
        "pct_24h_diff": 0.06393999999999966,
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
        "fetched_at_utc": "2026-11-25T12:09:14+00:00",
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
    "symbol": "SOLUSDT",
    "base_asset": "SOL",
    "price": 67.55,
    "score": -0.67183543287398,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 67.42458,
    "entry_high": 67.75264999999999,
    "stop_loss": 65.25329357142857,
    "take_profit_1": 78.08760000000001,
    "take_profit_2": 81.211104,
    "risk_reward_1": 4.49573445074859,
    "risk_reward_2": 5.833239413356976,
    "pct_24h": -4.593,
    "pct_3d": -3.8160330343158244,
    "pct_7d": -9.07255350652848,
    "quote_volume_24h": 190286311.14008,
    "trades_24h": 696788,
    "high_low_range_24h": 5.483727151136875,
    "rsi_1h": 31.43418467583514,
    "rsi_4h": 36.226685796269685,
    "ema20_4h": 70.21204085542365,
    "ema50_4h": 71.88267096741015,
    "ema20_1d": 77.85151845731927,
    "ema50_1d": 88.28372863013286,
    "atr_4h": 2.030714285714286,
    "macd_hist_4h": -0.3873133550136521,
    "volume_ratio_24h": 0.8749050192112987,
    "support_level": 67.29,
    "recent_low_4h_18": 67.29,
    "recent_high_4h_36": 78.48,
    "distance_to_support_pct": 0.38638727894186875,
    "binance_trade_url": "https://www.binance.com/en/trade/SOL_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ASOLUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=SOL",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=SOL",
    "invalidation": "跌破 65.253294 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-19T12:00+00:00",
        "open": 74.85,
        "high": 75.65,
        "low": 73.51,
        "close": 73.57,
        "quote_volume": 39312770.51254,
        "trades": 142908
      },
      {
        "open_time_utc": "2026-11-19T16:00+00:00",
        "open": 73.56,
        "high": 74.69,
        "low": 72.67,
        "close": 73.58,
        "quote_volume": 37700744.94442,
        "trades": 148946
      },
      {
        "open_time_utc": "2026-11-19T20:00+00:00",
        "open": 73.57,
        "high": 73.6,
        "low": 72.1,
        "close": 73.15,
        "quote_volume": 30349681.20337,
        "trades": 111829
      },
      {
        "open_time_utc": "2026-11-20T00:00+00:00",
        "open": 73.15,
        "high": 73.56,
        "low": 71.59,
        "close": 72.9,
        "quote_volume": 41956519.44619,
        "trades": 149739
      },
      {
        "open_time_utc": "2026-11-20T04:00+00:00",
        "open": 72.91,
        "high": 72.93,
        "low": 71.89,
        "close": 72.67,
        "quote_volume": 21098256.22771,
        "trades": 85796
      },
      {
        "open_time_utc": "2026-11-20T08:00+00:00",
        "open": 72.66,
        "high": 72.85,
        "low": 71.66,
        "close": 71.8,
        "quote_volume": 15824968.25663,
        "trades": 66993
      },
      {
        "open_time_utc": "2026-11-20T12:00+00:00",
        "open": 71.79,
        "high": 71.83,
        "low": 67.91,
        "close": 68.36,
        "quote_volume": 77622749.29045,
        "trades": 259976
      },
      {
        "open_time_utc": "2026-11-20T16:00+00:00",
        "open": 68.36,
        "high": 69.77,
        "low": 67.46,
        "close": 68.22,
        "quote_volume": 73115697.20032,
        "trades": 273391
      },
      {
        "open_time_utc": "2026-11-20T20:00+00:00",
        "open": 68.21,
        "high": 69.64,
        "low": 67.15,
        "close": 68.88,
        "quote_volume": 38464183.52251,
        "trades": 219332
      },
      {
        "open_time_utc": "2026-11-21T00:00+00:00",
        "open": 68.87,
        "high": 69.2,
        "low": 65.77,
        "close": 66.28,
        "quote_volume": 61148595.58942,
        "trades": 188292
      },
      {
        "open_time_utc": "2026-11-21T04:00+00:00",
        "open": 66.28,
        "high": 68.54,
        "low": 64.87,
        "close": 67.42,
        "quote_volume": 95826563.61592,
        "trades": 357766
      },
      {
        "open_time_utc": "2026-11-21T08:00+00:00",
        "open": 67.41,
        "high": 69.44,
        "low": 66.7,
        "close": 68.86,
        "quote_volume": 26740610.48638,
        "trades": 128534
      },
      {
        "open_time_utc": "2026-11-21T12:00+00:00",
        "open": 68.86,
        "high": 71.12,
        "low": 68.73,
        "close": 70.42,
        "quote_volume": 57547912.77489,
        "trades": 206254
      },
      {
        "open_time_utc": "2026-11-21T16:00+00:00",
        "open": 70.42,
        "high": 70.99,
        "low": 70.12,
        "close": 70.64,
        "quote_volume": 20794642.01839,
        "trades": 72169
      },
      {
        "open_time_utc": "2026-11-21T20:00+00:00",
        "open": 70.63,
        "high": 70.72,
        "low": 70.03,
        "close": 70.31,
        "quote_volume": 10196682.98333,
        "trades": 53893
      },
      {
        "open_time_utc": "2026-11-22T00:00+00:00",
        "open": 70.31,
        "high": 70.52,
        "low": 69.2,
        "close": 69.48,
        "quote_volume": 25877868.58003,
        "trades": 86260
      },
      {
        "open_time_utc": "2026-11-22T04:00+00:00",
        "open": 69.49,
        "high": 69.86,
        "low": 68.74,
        "close": 69.19,
        "quote_volume": 23927195.59861,
        "trades": 78654
      },
      {
        "open_time_utc": "2026-11-22T08:00+00:00",
        "open": 69.2,
        "high": 70.95,
        "low": 69.17,
        "close": 70.65,
        "quote_volume": 32152918.77077,
        "trades": 113139
      },
      {
        "open_time_utc": "2026-11-22T12:00+00:00",
        "open": 70.65,
        "high": 71.43,
        "low": 69.78,
        "close": 70.32,
        "quote_volume": 23890115.26624,
        "trades": 98815
      },
      {
        "open_time_utc": "2026-11-22T16:00+00:00",
        "open": 70.32,
        "high": 70.75,
        "low": 70.15,
        "close": 70.32,
        "quote_volume": 13277305.26443,
        "trades": 54888
      },
      {
        "open_time_utc": "2026-11-22T20:00+00:00",
        "open": 70.32,
        "high": 70.8,
        "low": 69.91,
        "close": 70.73,
        "quote_volume": 17510322.03319,
        "trades": 74272
      },
      {
        "open_time_utc": "2026-11-23T00:00+00:00",
        "open": 70.74,
        "high": 71.79,
        "low": 69.89,
        "close": 71.39,
        "quote_volume": 28782994.7058,
        "trades": 90071
      },
      {
        "open_time_utc": "2026-11-23T04:00+00:00",
        "open": 71.39,
        "high": 72.38,
        "low": 71.17,
        "close": 72.05,
        "quote_volume": 29020385.01425,
        "trades": 84058
      },
      {
        "open_time_utc": "2026-11-23T08:00+00:00",
        "open": 72.05,
        "high": 72.85,
        "low": 71.94,
        "close": 72.53,
        "quote_volume": 23707284.20662,
        "trades": 67278
      },
      {
        "open_time_utc": "2026-11-23T12:00+00:00",
        "open": 72.54,
        "high": 78.48,
        "low": 71.83,
        "close": 75.66,
        "quote_volume": 129075719.9233,
        "trades": 404968
      },
      {
        "open_time_utc": "2026-11-23T16:00+00:00",
        "open": 75.67,
        "high": 75.92,
        "low": 72.39,
        "close": 73.1,
        "quote_volume": 49220130.99226,
        "trades": 186875
      },
      {
        "open_time_utc": "2026-11-23T20:00+00:00",
        "open": 73.09,
        "high": 73.43,
        "low": 71.6,
        "close": 72.03,
        "quote_volume": 34424435.16267,
        "trades": 109308
      },
      {
        "open_time_utc": "2026-11-24T00:00+00:00",
        "open": 72.02,
        "high": 72.69,
        "low": 70.11,
        "close": 71.4,
        "quote_volume": 31382724.47765,
        "trades": 141496
      },
      {
        "open_time_utc": "2026-11-24T04:00+00:00",
        "open": 71.39,
        "high": 72.1,
        "low": 71.36,
        "close": 71.5,
        "quote_volume": 19546079.96428,
        "trades": 90415
      },
      {
        "open_time_utc": "2026-11-24T08:00+00:00",
        "open": 71.49,
        "high": 71.69,
        "low": 69.94,
        "close": 70.9,
        "quote_volume": 30373847.27383,
        "trades": 124111
      },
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
        "provider_asset_id": "SOLUSDT",
        "provider_symbol": "SOLUSDT",
        "price_usd": 67.55,
        "pct_24h": -4.593,
        "volume_24h": 190286311.14008,
        "last_updated": null,
        "fetched_at_utc": "2026-11-25T12:09:14+00:00",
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
        "price_usd": 67.52,
        "pct_24h": -4.49166,
        "volume_24h": 2559743107.0,
        "last_updated": "2026-11-25T12:08:46.000Z",
        "fetched_at_utc": "2026-11-25T12:09:14+00:00",
        "price_diff_pct": 0.04441154700222226,
        "pct_24h_diff": 0.10133999999999954,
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
        "fetched_at_utc": "2026-11-25T12:09:14+00:00",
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
    "price": 58640.34,
    "score": -2.972983003023465,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 58573.1625,
    "entry_high": 58816.26101999999,
    "stop_loss": 57284.81915285713,
    "take_profit_1": 64280.104400000004,
    "take_profit_2": 66851.30857600001,
    "risk_reward_1": 3.961573109684425,
    "risk_reward_2": 5.785261072138915,
    "pct_24h": -2.991,
    "pct_3d": -3.6349494817697114,
    "pct_7d": -8.500923333299525,
    "quote_volume_24h": 1244124578.4629827,
    "trades_24h": 4575370,
    "high_low_range_24h": 3.8170084464877574,
    "rsi_1h": 31.2804703183251,
    "rsi_4h": 29.534670361207972,
    "ema20_4h": 60173.643065626464,
    "ema50_4h": 61846.156042730276,
    "ema20_1d": 66549.20587258709,
    "ema50_1d": 72478.66406861343,
    "atr_4h": 1225.99357142857,
    "macd_hist_4h": -158.00051663574936,
    "volume_ratio_24h": 0.6969014066916337,
    "support_level": 58456.25,
    "recent_low_4h_18": 58456.25,
    "recent_high_4h_36": 64603.12,
    "distance_to_support_pct": 0.31491927723723556,
    "binance_trade_url": "https://www.binance.com/en/trade/BTC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BTC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BTC",
    "invalidation": "跌破 57284.819 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-19T12:00+00:00",
        "open": 63947.59,
        "high": 64080.0,
        "low": 62780.07,
        "close": 63103.3,
        "quote_volume": 226193958.018091,
        "trades": 597190
      },
      {
        "open_time_utc": "2026-11-19T16:00+00:00",
        "open": 63103.3,
        "high": 63408.62,
        "low": 62227.8,
        "close": 62372.01,
        "quote_volume": 260770520.6118596,
        "trades": 623914
      },
      {
        "open_time_utc": "2026-11-19T20:00+00:00",
        "open": 62372.01,
        "high": 62467.25,
        "low": 61428.26,
        "close": 61986.73,
        "quote_volume": 312714219.1648462,
        "trades": 643391
      },
      {
        "open_time_utc": "2026-11-20T00:00+00:00",
        "open": 61986.73,
        "high": 62639.52,
        "low": 61290.58,
        "close": 62156.32,
        "quote_volume": 280342794.8386852,
        "trades": 747579
      },
      {
        "open_time_utc": "2026-11-20T04:00+00:00",
        "open": 62156.32,
        "high": 62156.32,
        "low": 61389.05,
        "close": 61858.96,
        "quote_volume": 220190418.670139,
        "trades": 623483
      },
      {
        "open_time_utc": "2026-11-20T08:00+00:00",
        "open": 61858.95,
        "high": 62341.94,
        "low": 61552.0,
        "close": 61808.0,
        "quote_volume": 158653740.7787025,
        "trades": 429338
      },
      {
        "open_time_utc": "2026-11-20T12:00+00:00",
        "open": 61808.0,
        "high": 62179.45,
        "low": 59388.0,
        "close": 59475.47,
        "quote_volume": 528508275.9235579,
        "trades": 1607600
      },
      {
        "open_time_utc": "2026-11-20T16:00+00:00",
        "open": 59475.47,
        "high": 60025.24,
        "low": 57778.35,
        "close": 58558.66,
        "quote_volume": 748426062.6277984,
        "trades": 1586219
      },
      {
        "open_time_utc": "2026-11-20T20:00+00:00",
        "open": 58558.66,
        "high": 59410.63,
        "low": 58200.0,
        "close": 58951.51,
        "quote_volume": 354800812.0746104,
        "trades": 692678
      },
      {
        "open_time_utc": "2026-11-21T00:00+00:00",
        "open": 58951.51,
        "high": 59248.06,
        "low": 56400.0,
        "close": 56740.43,
        "quote_volume": 557851603.6296854,
        "trades": 863676
      },
      {
        "open_time_utc": "2026-11-21T04:00+00:00",
        "open": 56740.43,
        "high": 58672.05,
        "low": 55130.0,
        "close": 57997.0,
        "quote_volume": 1024825528.9822097,
        "trades": 1806519
      },
      {
        "open_time_utc": "2026-11-21T08:00+00:00",
        "open": 57997.0,
        "high": 58637.49,
        "low": 57381.45,
        "close": 58206.1,
        "quote_volume": 376944754.4198949,
        "trades": 1097749
      },
      {
        "open_time_utc": "2026-11-21T12:00+00:00",
        "open": 58206.1,
        "high": 60996.0,
        "low": 58140.0,
        "close": 59943.7,
        "quote_volume": 580810670.4648398,
        "trades": 881647
      },
      {
        "open_time_utc": "2026-11-21T16:00+00:00",
        "open": 59940.17,
        "high": 60477.98,
        "low": 59783.45,
        "close": 60364.02,
        "quote_volume": 151431052.9871116,
        "trades": 385001
      },
      {
        "open_time_utc": "2026-11-21T20:00+00:00",
        "open": 60364.02,
        "high": 60568.01,
        "low": 59988.0,
        "close": 60215.77,
        "quote_volume": 128770056.9243773,
        "trades": 199064
      },
      {
        "open_time_utc": "2026-11-22T00:00+00:00",
        "open": 60215.78,
        "high": 60352.16,
        "low": 59129.99,
        "close": 59359.98,
        "quote_volume": 165622846.1632806,
        "trades": 577320
      },
      {
        "open_time_utc": "2026-11-22T04:00+00:00",
        "open": 59359.99,
        "high": 59668.02,
        "low": 58768.51,
        "close": 59170.02,
        "quote_volume": 168292836.5704705,
        "trades": 784472
      },
      {
        "open_time_utc": "2026-11-22T08:00+00:00",
        "open": 59170.03,
        "high": 61365.24,
        "low": 59086.0,
        "close": 61062.74,
        "quote_volume": 352815972.9630141,
        "trades": 1138425
      },
      {
        "open_time_utc": "2026-11-22T12:00+00:00",
        "open": 61062.73,
        "high": 61669.99,
        "low": 60464.01,
        "close": 60894.91,
        "quote_volume": 233655019.5802944,
        "trades": 959874
      },
      {
        "open_time_utc": "2026-11-22T16:00+00:00",
        "open": 60894.9,
        "high": 61411.34,
        "low": 60537.43,
        "close": 60737.12,
        "quote_volume": 157475565.0634918,
        "trades": 596796
      },
      {
        "open_time_utc": "2026-11-22T20:00+00:00",
        "open": 60737.12,
        "high": 61407.99,
        "low": 60581.04,
        "close": 61271.08,
        "quote_volume": 137924661.9818667,
        "trades": 637597
      },
      {
        "open_time_utc": "2026-11-23T00:00+00:00",
        "open": 61271.09,
        "high": 61959.93,
        "low": 60386.0,
        "close": 61285.93,
        "quote_volume": 227707270.2912192,
        "trades": 1196116
      },
      {
        "open_time_utc": "2026-11-23T04:00+00:00",
        "open": 61285.93,
        "high": 61830.0,
        "low": 61060.0,
        "close": 61459.5,
        "quote_volume": 160166983.0518869,
        "trades": 891206
      },
      {
        "open_time_utc": "2026-11-23T08:00+00:00",
        "open": 61460.01,
        "high": 61941.38,
        "low": 61139.36,
        "close": 61426.01,
        "quote_volume": 153006612.108275,
        "trades": 749945
      },
      {
        "open_time_utc": "2026-11-23T12:00+00:00",
        "open": 61426.01,
        "high": 64603.12,
        "low": 61070.0,
        "close": 62897.79,
        "quote_volume": 766783816.5586749,
        "trades": 1740598
      },
      {
        "open_time_utc": "2026-11-23T16:00+00:00",
        "open": 62897.79,
        "high": 62943.45,
        "low": 60763.39,
        "close": 61257.77,
        "quote_volume": 276984622.2940873,
        "trades": 823013
      },
      {
        "open_time_utc": "2026-11-23T20:00+00:00",
        "open": 61257.76,
        "high": 61608.48,
        "low": 61060.6,
        "close": 61270.93,
        "quote_volume": 124605696.9507579,
        "trades": 371313
      },
      {
        "open_time_utc": "2026-11-24T00:00+00:00",
        "open": 61270.92,
        "high": 61682.01,
        "low": 59455.31,
        "close": 60338.34,
        "quote_volume": 302501224.5517797,
        "trades": 1114281
      },
      {
        "open_time_utc": "2026-11-24T04:00+00:00",
        "open": 60338.34,
        "high": 60768.56,
        "low": 60279.91,
        "close": 60436.01,
        "quote_volume": 133538377.4787048,
        "trades": 796307
      },
      {
        "open_time_utc": "2026-11-24T08:00+00:00",
        "open": 60436.01,
        "high": 60564.0,
        "low": 59390.86,
        "close": 60424.37,
        "quote_volume": 229166087.4169673,
        "trades": 1178498
      },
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
        "price_usd": 58640.34,
        "pct_24h": -2.991,
        "volume_24h": 1244124578.4629827,
        "last_updated": null,
        "fetched_at_utc": "2026-11-25T12:09:14+00:00",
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
        "price_usd": 58454.0,
        "pct_24h": -2.97243,
        "volume_24h": 29194095048.0,
        "last_updated": "2026-11-25T12:08:46.000Z",
        "fetched_at_utc": "2026-11-25T12:09:14+00:00",
        "price_diff_pct": 0.31776759820969064,
        "pct_24h_diff": 0.018569999999999975,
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
        "fetched_at_utc": "2026-11-25T12:09:14+00:00",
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
    "price": 1638.83,
    "score": -4.6784797180302125,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 1636.3762199999999,
    "entry_high": 1643.7464899999998,
    "stop_loss": 1595.645069285714,
    "take_profit_1": 1835.84465,
    "take_profit_2": 1909.278436,
    "risk_reward_1": 4.4079168676868825,
    "risk_reward_2": 6.061224541191452,
    "pct_24h": -3.645,
    "pct_3d": -4.011550265913833,
    "pct_7d": -8.717568817048582,
    "quote_volume_24h": 473760975.680876,
    "trades_24h": 2524990,
    "high_low_range_24h": 4.595526327069233,
    "rsi_1h": 30.19190575717269,
    "rsi_4h": 28.857362309673306,
    "ema20_4h": 1688.8230580589554,
    "ema50_4h": 1739.3133565702183,
    "ema20_1d": 1886.89832313343,
    "ema50_1d": 2112.1658784735914,
    "atr_4h": 38.622857142857164,
    "macd_hist_4h": -5.655311537251933,
    "volume_ratio_24h": 0.6413685108429219,
    "support_level": 1633.11,
    "recent_low_4h_18": 1633.11,
    "recent_high_4h_36": 1845.07,
    "distance_to_support_pct": 0.3502519732289988,
    "binance_trade_url": "https://www.binance.com/en/trade/ETH_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ETH",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ETH",
    "invalidation": "跌破 1595.6451 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-19T12:00+00:00",
        "open": 1807.34,
        "high": 1817.57,
        "low": 1768.23,
        "close": 1781.89,
        "quote_volume": 130494978.337946,
        "trades": 470921
      },
      {
        "open_time_utc": "2026-11-19T16:00+00:00",
        "open": 1781.88,
        "high": 1791.57,
        "low": 1750.63,
        "close": 1770.82,
        "quote_volume": 116280969.089394,
        "trades": 524198
      },
      {
        "open_time_utc": "2026-11-19T20:00+00:00",
        "open": 1770.82,
        "high": 1770.82,
        "low": 1736.28,
        "close": 1757.32,
        "quote_volume": 109923257.133209,
        "trades": 443054
      },
      {
        "open_time_utc": "2026-11-20T00:00+00:00",
        "open": 1757.31,
        "high": 1770.55,
        "low": 1723.52,
        "close": 1746.17,
        "quote_volume": 124283753.804469,
        "trades": 390906
      },
      {
        "open_time_utc": "2026-11-20T04:00+00:00",
        "open": 1746.18,
        "high": 1755.14,
        "low": 1717.82,
        "close": 1752.78,
        "quote_volume": 103298944.942954,
        "trades": 310106
      },
      {
        "open_time_utc": "2026-11-20T08:00+00:00",
        "open": 1752.77,
        "high": 1763.33,
        "low": 1743.1,
        "close": 1749.02,
        "quote_volume": 58760315.10249,
        "trades": 284882
      },
      {
        "open_time_utc": "2026-11-20T12:00+00:00",
        "open": 1749.01,
        "high": 1759.63,
        "low": 1650.0,
        "close": 1655.57,
        "quote_volume": 286023503.970809,
        "trades": 1145622
      },
      {
        "open_time_utc": "2026-11-20T16:00+00:00",
        "open": 1655.56,
        "high": 1661.85,
        "low": 1581.47,
        "close": 1607.97,
        "quote_volume": 362673403.347851,
        "trades": 1455112
      },
      {
        "open_time_utc": "2026-11-20T20:00+00:00",
        "open": 1607.98,
        "high": 1632.69,
        "low": 1586.5,
        "close": 1623.09,
        "quote_volume": 178967867.89217,
        "trades": 779963
      },
      {
        "open_time_utc": "2026-11-21T00:00+00:00",
        "open": 1623.1,
        "high": 1629.46,
        "low": 1555.55,
        "close": 1572.29,
        "quote_volume": 186916098.766954,
        "trades": 652759
      },
      {
        "open_time_utc": "2026-11-21T04:00+00:00",
        "open": 1572.28,
        "high": 1657.19,
        "low": 1538.0,
        "close": 1630.93,
        "quote_volume": 355874162.845668,
        "trades": 1332570
      },
      {
        "open_time_utc": "2026-11-21T08:00+00:00",
        "open": 1630.94,
        "high": 1672.05,
        "low": 1618.0,
        "close": 1652.66,
        "quote_volume": 169740527.015645,
        "trades": 611372
      },
      {
        "open_time_utc": "2026-11-21T12:00+00:00",
        "open": 1652.67,
        "high": 1716.58,
        "low": 1650.12,
        "close": 1684.62,
        "quote_volume": 190975636.121006,
        "trades": 750340
      },
      {
        "open_time_utc": "2026-11-21T16:00+00:00",
        "open": 1684.61,
        "high": 1691.11,
        "low": 1677.09,
        "close": 1687.34,
        "quote_volume": 59322867.970033,
        "trades": 235663
      },
      {
        "open_time_utc": "2026-11-21T20:00+00:00",
        "open": 1687.33,
        "high": 1689.83,
        "low": 1675.4,
        "close": 1685.63,
        "quote_volume": 45546447.302241,
        "trades": 163308
      },
      {
        "open_time_utc": "2026-11-22T00:00+00:00",
        "open": 1685.62,
        "high": 1690.01,
        "low": 1654.38,
        "close": 1661.48,
        "quote_volume": 59374372.943025,
        "trades": 290022
      },
      {
        "open_time_utc": "2026-11-22T04:00+00:00",
        "open": 1661.48,
        "high": 1671.51,
        "low": 1648.35,
        "close": 1666.35,
        "quote_volume": 54050805.916775,
        "trades": 317380
      },
      {
        "open_time_utc": "2026-11-22T08:00+00:00",
        "open": 1666.35,
        "high": 1723.88,
        "low": 1665.93,
        "close": 1708.46,
        "quote_volume": 93252514.09064,
        "trades": 498351
      },
      {
        "open_time_utc": "2026-11-22T12:00+00:00",
        "open": 1708.46,
        "high": 1732.52,
        "low": 1695.76,
        "close": 1718.4,
        "quote_volume": 86577203.34269,
        "trades": 410192
      },
      {
        "open_time_utc": "2026-11-22T16:00+00:00",
        "open": 1718.4,
        "high": 1724.46,
        "low": 1710.02,
        "close": 1715.72,
        "quote_volume": 51592111.35671,
        "trades": 213361
      },
      {
        "open_time_utc": "2026-11-22T20:00+00:00",
        "open": 1715.72,
        "high": 1729.77,
        "low": 1711.51,
        "close": 1724.33,
        "quote_volume": 52706740.75046,
        "trades": 235927
      },
      {
        "open_time_utc": "2026-11-23T00:00+00:00",
        "open": 1724.34,
        "high": 1752.38,
        "low": 1696.5,
        "close": 1732.42,
        "quote_volume": 85978352.543059,
        "trades": 457561
      },
      {
        "open_time_utc": "2026-11-23T04:00+00:00",
        "open": 1732.41,
        "high": 1737.65,
        "low": 1719.9,
        "close": 1722.58,
        "quote_volume": 58767285.831861,
        "trades": 298326
      },
      {
        "open_time_utc": "2026-11-23T08:00+00:00",
        "open": 1722.59,
        "high": 1734.64,
        "low": 1715.24,
        "close": 1725.58,
        "quote_volume": 51276069.51892,
        "trades": 224382
      },
      {
        "open_time_utc": "2026-11-23T12:00+00:00",
        "open": 1725.58,
        "high": 1845.07,
        "low": 1713.33,
        "close": 1773.85,
        "quote_volume": 337731037.503733,
        "trades": 876214
      },
      {
        "open_time_utc": "2026-11-23T16:00+00:00",
        "open": 1773.82,
        "high": 1779.12,
        "low": 1715.37,
        "close": 1731.84,
        "quote_volume": 137767867.986662,
        "trades": 583452
      },
      {
        "open_time_utc": "2026-11-23T20:00+00:00",
        "open": 1731.84,
        "high": 1736.11,
        "low": 1703.52,
        "close": 1710.65,
        "quote_volume": 108364832.850064,
        "trades": 379820
      },
      {
        "open_time_utc": "2026-11-24T00:00+00:00",
        "open": 1710.61,
        "high": 1721.88,
        "low": 1669.0,
        "close": 1696.44,
        "quote_volume": 106116406.495295,
        "trades": 545420
      },
      {
        "open_time_utc": "2026-11-24T04:00+00:00",
        "open": 1696.44,
        "high": 1709.99,
        "low": 1693.15,
        "close": 1697.98,
        "quote_volume": 58877197.995118,
        "trades": 315590
      },
      {
        "open_time_utc": "2026-11-24T08:00+00:00",
        "open": 1697.97,
        "high": 1704.0,
        "low": 1672.7,
        "close": 1702.63,
        "quote_volume": 73793106.382695,
        "trades": 417716
      },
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
        "price_usd": 1638.83,
        "pct_24h": -3.645,
        "volume_24h": 473760975.680876,
        "last_updated": null,
        "fetched_at_utc": "2026-11-25T12:09:14+00:00",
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
        "price_usd": 1637.41,
        "pct_24h": -3.57214,
        "volume_24h": 10064745729.0,
        "last_updated": "2026-11-25T12:08:46.000Z",
        "fetched_at_utc": "2026-11-25T12:09:14+00:00",
        "price_diff_pct": 0.08664718122073951,
        "pct_24h_diff": 0.07285999999999992,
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
        "fetched_at_utc": "2026-11-25T12:09:14+00:00",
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
    "symbol": "BNBUSDT",
    "base_asset": "BNB",
    "price": 538.94,
    "score": -5.815142103505627,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 538.4748,
    "entry_high": 540.55682,
    "stop_loss": 527.59606,
    "take_profit_1": 591.03,
    "take_profit_2": 614.6712,
    "risk_reward_1": 4.321750875647551,
    "risk_reward_2": 6.305114620692538,
    "pct_24h": -2.17,
    "pct_3d": -2.869192228670292,
    "pct_7d": -8.558145848179432,
    "quote_volume_24h": 46263481.57343,
    "trades_24h": 420217,
    "high_low_range_24h": 3.187569780424271,
    "rsi_1h": 31.805458362491166,
    "rsi_4h": 30.827974276527314,
    "ema20_4h": 550.3026784977621,
    "ema50_4h": 566.0599463331899,
    "ema20_1d": 608.9069560004097,
    "ema50_1d": 661.6499266789768,
    "atr_4h": 10.365,
    "macd_hist_4h": -0.7653030372202112,
    "volume_ratio_24h": 0.5339870427947858,
    "support_level": 537.4,
    "recent_low_4h_18": 537.4,
    "recent_high_4h_36": 594.0,
    "distance_to_support_pct": 0.28656494231487084,
    "binance_trade_url": "https://www.binance.com/en/trade/BNB_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABNBUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BNB",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BNB",
    "invalidation": "跌破 527.59606 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-19T12:00+00:00",
        "open": 592.48,
        "high": 594.0,
        "low": 584.5,
        "close": 586.52,
        "quote_volume": 13079816.47063,
        "trades": 117296
      },
      {
        "open_time_utc": "2026-11-19T16:00+00:00",
        "open": 586.49,
        "high": 590.0,
        "low": 580.68,
        "close": 582.86,
        "quote_volume": 9444676.75311,
        "trades": 96729
      },
      {
        "open_time_utc": "2026-11-19T20:00+00:00",
        "open": 582.87,
        "high": 583.63,
        "low": 575.71,
        "close": 580.25,
        "quote_volume": 8559503.4434,
        "trades": 63333
      },
      {
        "open_time_utc": "2026-11-20T00:00+00:00",
        "open": 580.24,
        "high": 582.71,
        "low": 569.57,
        "close": 574.96,
        "quote_volume": 15192194.09142,
        "trades": 92127
      },
      {
        "open_time_utc": "2026-11-20T04:00+00:00",
        "open": 574.96,
        "high": 574.96,
        "low": 566.44,
        "close": 572.02,
        "quote_volume": 12456978.72993,
        "trades": 79762
      },
      {
        "open_time_utc": "2026-11-20T08:00+00:00",
        "open": 572.01,
        "high": 576.19,
        "low": 569.69,
        "close": 570.24,
        "quote_volume": 10630774.46662,
        "trades": 97749
      },
      {
        "open_time_utc": "2026-11-20T12:00+00:00",
        "open": 570.24,
        "high": 572.1,
        "low": 545.79,
        "close": 546.75,
        "quote_volume": 34779770.60385,
        "trades": 222603
      },
      {
        "open_time_utc": "2026-11-20T16:00+00:00",
        "open": 546.75,
        "high": 552.23,
        "low": 530.0,
        "close": 535.64,
        "quote_volume": 45263225.91943,
        "trades": 287366
      },
      {
        "open_time_utc": "2026-11-20T20:00+00:00",
        "open": 535.64,
        "high": 542.65,
        "low": 531.45,
        "close": 540.84,
        "quote_volume": 15910218.80688,
        "trades": 124347
      },
      {
        "open_time_utc": "2026-11-21T00:00+00:00",
        "open": 540.84,
        "high": 542.13,
        "low": 515.27,
        "close": 518.32,
        "quote_volume": 29323296.75719,
        "trades": 189645
      },
      {
        "open_time_utc": "2026-11-21T04:00+00:00",
        "open": 518.31,
        "high": 530.0,
        "low": 503.75,
        "close": 524.86,
        "quote_volume": 40497720.2989,
        "trades": 324605
      },
      {
        "open_time_utc": "2026-11-21T08:00+00:00",
        "open": 524.87,
        "high": 533.42,
        "low": 519.11,
        "close": 530.19,
        "quote_volume": 12858822.39117,
        "trades": 135452
      },
      {
        "open_time_utc": "2026-11-21T12:00+00:00",
        "open": 530.2,
        "high": 551.03,
        "low": 529.87,
        "close": 546.6,
        "quote_volume": 22209503.77677,
        "trades": 172233
      },
      {
        "open_time_utc": "2026-11-21T16:00+00:00",
        "open": 546.61,
        "high": 551.05,
        "low": 545.18,
        "close": 549.92,
        "quote_volume": 7183682.26941,
        "trades": 65597
      },
      {
        "open_time_utc": "2026-11-21T20:00+00:00",
        "open": 549.92,
        "high": 550.61,
        "low": 547.06,
        "close": 548.61,
        "quote_volume": 3601010.18869,
        "trades": 32493
      },
      {
        "open_time_utc": "2026-11-22T00:00+00:00",
        "open": 548.61,
        "high": 551.13,
        "low": 539.54,
        "close": 541.55,
        "quote_volume": 8742865.78194,
        "trades": 79050
      },
      {
        "open_time_utc": "2026-11-22T04:00+00:00",
        "open": 541.56,
        "high": 543.96,
        "low": 536.85,
        "close": 540.72,
        "quote_volume": 7722455.37901,
        "trades": 77538
      },
      {
        "open_time_utc": "2026-11-22T08:00+00:00",
        "open": 540.73,
        "high": 556.78,
        "low": 540.24,
        "close": 552.94,
        "quote_volume": 12666170.35797,
        "trades": 134408
      },
      {
        "open_time_utc": "2026-11-22T12:00+00:00",
        "open": 552.95,
        "high": 559.4,
        "low": 551.94,
        "close": 556.88,
        "quote_volume": 9702060.90373,
        "trades": 98579
      },
      {
        "open_time_utc": "2026-11-22T16:00+00:00",
        "open": 556.89,
        "high": 560.57,
        "low": 555.8,
        "close": 556.34,
        "quote_volume": 7242396.0005,
        "trades": 60383
      },
      {
        "open_time_utc": "2026-11-22T20:00+00:00",
        "open": 556.34,
        "high": 560.14,
        "low": 554.88,
        "close": 559.59,
        "quote_volume": 5640138.74141,
        "trades": 50463
      },
      {
        "open_time_utc": "2026-11-23T00:00+00:00",
        "open": 559.59,
        "high": 563.9,
        "low": 550.82,
        "close": 558.02,
        "quote_volume": 14515658.1117,
        "trades": 125619
      },
      {
        "open_time_utc": "2026-11-23T04:00+00:00",
        "open": 558.03,
        "high": 562.54,
        "low": 556.43,
        "close": 557.04,
        "quote_volume": 10252057.7576,
        "trades": 106089
      },
      {
        "open_time_utc": "2026-11-23T08:00+00:00",
        "open": 557.04,
        "high": 562.34,
        "low": 555.25,
        "close": 556.69,
        "quote_volume": 12836771.25208,
        "trades": 134227
      },
      {
        "open_time_utc": "2026-11-23T12:00+00:00",
        "open": 556.69,
        "high": 587.36,
        "low": 553.76,
        "close": 569.41,
        "quote_volume": 38862094.4342,
        "trades": 285944
      },
      {
        "open_time_utc": "2026-11-23T16:00+00:00",
        "open": 569.41,
        "high": 570.0,
        "low": 555.55,
        "close": 559.55,
        "quote_volume": 13656830.87019,
        "trades": 116974
      },
      {
        "open_time_utc": "2026-11-23T20:00+00:00",
        "open": 559.55,
        "high": 560.77,
        "low": 554.7,
        "close": 556.65,
        "quote_volume": 6336244.23334,
        "trades": 55258
      },
      {
        "open_time_utc": "2026-11-24T00:00+00:00",
        "open": 556.65,
        "high": 562.19,
        "low": 544.65,
        "close": 552.67,
        "quote_volume": 12316860.60697,
        "trades": 102897
      },
      {
        "open_time_utc": "2026-11-24T04:00+00:00",
        "open": 552.66,
        "high": 555.92,
        "low": 551.29,
        "close": 552.0,
        "quote_volume": 6043720.94901,
        "trades": 62245
      },
      {
        "open_time_utc": "2026-11-24T08:00+00:00",
        "open": 552.0,
        "high": 553.0,
        "low": 543.26,
        "close": 551.51,
        "quote_volume": 8838820.77541,
        "trades": 128521
      },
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
        "price_usd": 538.94,
        "pct_24h": -2.17,
        "volume_24h": 46263481.57343,
        "last_updated": null,
        "fetched_at_utc": "2026-11-25T12:09:14+00:00",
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
        "price_usd": 538.11,
        "pct_24h": -2.12433,
        "volume_24h": 444875320.0,
        "last_updated": "2026-11-25T12:08:46.000Z",
        "fetched_at_utc": "2026-11-25T12:09:14+00:00",
        "price_diff_pct": 0.15400601180095017,
        "pct_24h_diff": 0.04566999999999988,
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
        "fetched_at_utc": "2026-11-25T12:09:14+00:00",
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
