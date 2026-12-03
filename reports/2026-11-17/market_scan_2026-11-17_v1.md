---
created: 2026-11-17 20:09:42 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: 5cd4d6fe1a97
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-11-17 20:09:42 CST
- Run ID：`20261117_120512_19418736`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：5cd4d6fe1a97
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-11-17T12:05:54.455000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-13.912380531843516; ETH 7d=-14.732301755306187.
- ZECUSDT 数据获取或分析失败：<urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)>
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- UNIUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=uniswap&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `NEAR` | `REJECT` | 回踩支撑/4h EMA 附近 | 3.2530 - 3.2969 | 2.8270 | 4.1709 | 4.6189 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 2 | `SOL` | `REJECT` | 回踩支撑/4h EMA 附近 | 73.5583 - 73.7205 | 66.3988 | 88.1205 | 95.3610 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 3 | `BTC` | `REJECT` | 趋势中，等回调入场 | 63,838.11 - 64,719.96 | 61,075.91 | 74,437.39 | 77,414.89 或跌破 4h 关键支撑 | 3.17-4.10 | 只观察 |
| 4 | `ETH` | `REJECT` | 趋势中，等回调入场 | 1,781.37 - 1,812.55 | 1,685.41 | 2,093.26 | 2,176.99 或跌破 4h 关键支撑 | 2.66-3.41 | 只观察 |
| 5 | `XRP` | `REJECT` | 趋势中，等回调入场 | 0.94852 - 0.96580 | 0.87960 | 1.1123 | 1.1898 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `NEAR` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.21% | 0.19 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `SOL` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.35% | 0.14 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `BTC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.27% | 0.08 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `ETH` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.44% | 0.14 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `XRP` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.39% | 0.07 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. NEAR `NEARUSDT`

![NEARUSDT evidence chart](charts/5cd4d6fe1a97_NEARUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +2.82%，7d -9.62%，4h RSI 65.20，24h 成交额 $76.7M。
- 交易失效条件：跌破 2.82695 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/NEAR_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ANEARUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=NEAR)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=NEAR)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | NEARUSDT | 3.2870 | +2.82% | $76.7M | 0.00% | 0.00 pts | 2026-11-17T12:09:16+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | near | 3.2800 | +3.01% | $479.7M | 0.21% | 0.19 pts | 2026-11-17T12:08:51.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-17T12:09:16+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 3.2870 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +2.82% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -9.62% | 判断短线趋势是否延续 |
| 4h EMA20 | 3.2465 | 判断短期趋势支撑 |
| 4h EMA50 | 3.3994 | 判断中期趋势支撑 |
| 1d EMA20 | 3.7212 | 判断日线趋势 |
| 1d EMA50 | 3.9609 | 判断日线趋势 |
| 4h RSI14 | 65.20 | 判断是否过热/过弱 |
| 4h ATR14 | 0.10064 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 2.8700 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 3.8150 | TP/压力参考 |
| 支撑位 | 3.2465 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `3.2465`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `3.2530 - 3.2969`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `2.8270`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `4.1709`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `4.6189`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-15T20:00+00:00 | 3.1720 | 3.2420 | 3.1510 | 3.2160 | $6.5M | 33524 |
| 2026-11-16T00:00+00:00 | 3.2160 | 3.2270 | 3.1250 | 3.2040 | $6.5M | 34135 |
| 2026-11-16T04:00+00:00 | 3.2050 | 3.2140 | 3.1310 | 3.1900 | $6.6M | 30371 |
| 2026-11-16T08:00+00:00 | 3.1890 | 3.2250 | 3.1550 | 3.2010 | $7.7M | 29356 |
| 2026-11-16T12:00+00:00 | 3.2000 | 3.2640 | 3.1050 | 3.1480 | $26.4M | 85723 |
| 2026-11-16T16:00+00:00 | 3.1470 | 3.2040 | 3.1110 | 3.1840 | $11.0M | 36627 |
| 2026-11-16T20:00+00:00 | 3.1830 | 3.2030 | 3.1400 | 3.1600 | $4.4M | 24520 |
| 2026-11-17T00:00+00:00 | 3.1610 | 3.2860 | 3.1180 | 3.2800 | $9.9M | 35842 |
| 2026-11-17T04:00+00:00 | 3.2800 | 3.2900 | 3.1920 | 3.2610 | $11.2M | 41474 |
| 2026-11-17T08:00+00:00 | 3.2610 | 3.2920 | 3.1840 | 3.2870 | $13.8M | 51045 |

### 2. SOL `SOLUSDT`

![SOLUSDT evidence chart](charts/5cd4d6fe1a97_SOLUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +3.14%，7d -13.49%，4h RSI 59.62，24h 成交额 $207.1M。
- 交易失效条件：跌破 66.39885 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | SOLUSDT | 73.5000 | +3.14% | $207.1M | 0.00% | 0.00 pts | 2026-11-17T12:09:16+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | solana | 73.2400 | +3.28% | $2.91B | 0.35% | 0.14 pts | 2026-11-17T12:08:51.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-17T12:09:16+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 73.5000 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +3.14% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -13.49% | 判断短线趋势是否延续 |
| 4h EMA20 | 73.4114 | 判断短期趋势支撑 |
| 4h EMA50 | 77.9942 | 判断中期趋势支撑 |
| 1d EMA20 | 85.7706 | 判断日线趋势 |
| 1d EMA50 | 94.5989 | 判断日线趋势 |
| 4h RSI14 | 59.62 | 判断是否过热/过弱 |
| 4h ATR14 | 1.8071 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 67.4100 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 85.8500 | TP/压力参考 |
| 支撑位 | 73.4114 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `73.4114`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `73.5583 - 73.7205`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `66.3988`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `88.1205`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `95.3610`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-15T20:00+00:00 | 71.7000 | 72.9500 | 71.2000 | 72.7700 | $27.1M | 92373 |
| 2026-11-16T00:00+00:00 | 72.7700 | 72.7800 | 71.1700 | 72.1700 | $34.5M | 150087 |
| 2026-11-16T04:00+00:00 | 72.1800 | 72.3400 | 70.6200 | 71.3800 | $40.3M | 117678 |
| 2026-11-16T08:00+00:00 | 71.3900 | 71.9500 | 70.4500 | 71.3800 | $19.9M | 81280 |
| 2026-11-16T12:00+00:00 | 71.3800 | 72.9200 | 69.9300 | 70.7900 | $53.3M | 219721 |
| 2026-11-16T16:00+00:00 | 70.7800 | 71.8900 | 70.2500 | 71.5500 | $30.7M | 129317 |
| 2026-11-16T20:00+00:00 | 71.5400 | 72.2700 | 70.9800 | 71.5800 | $23.5M | 78737 |
| 2026-11-17T00:00+00:00 | 71.5800 | 72.8400 | 71.3200 | 72.8300 | $35.8M | 123866 |
| 2026-11-17T04:00+00:00 | 72.8400 | 73.3000 | 72.1000 | 72.9600 | $28.7M | 94841 |
| 2026-11-17T08:00+00:00 | 72.9600 | 73.5400 | 72.0400 | 73.5000 | $34.8M | 128409 |

### 3. BTC `BTCUSDT`

![BTCUSDT evidence chart](charts/5cd4d6fe1a97_BTCUSDT.svg)

- 入选原因：趋势中，等回调入场；24h +0.93%，7d -12.64%，4h RSI 51.46，24h 成交额 $1.71B。
- 交易失效条件：跌破 61075.91 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | BTCUSDT | 64,995.54 | +0.93% | $1.71B | 0.00% | 0.00 pts | 2026-11-17T12:09:16+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | bitcoin | 64,819.00 | +1.01% | $34.61B | 0.27% | 0.08 pts | 2026-11-17T12:08:51.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-17T12:09:16+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 64,995.54 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +0.93% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -12.64% | 判断短线趋势是否延续 |
| 4h EMA20 | 65,789.88 | 判断短期趋势支撑 |
| 4h EMA50 | 68,797.51 | 判断中期趋势支撑 |
| 1d EMA20 | 73,138.22 | 判断日线趋势 |
| 1d EMA50 | 76,694.06 | 判断日线趋势 |
| 4h RSI14 | 51.46 | 判断是否过热/过弱 |
| 4h ATR14 | 1,102.31 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 62,006.00 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 74,811.45 | TP/压力参考 |
| 支撑位 | 62,006.00 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `62,006.00`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `63,838.11 - 64,719.96`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `61,075.91`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `74,437.39`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `77,414.89`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-15T20:00+00:00 | 64,947.43 | 65,508.86 | 64,700.00 | 65,351.05 | $188.4M | 542426 |
| 2026-11-16T00:00+00:00 | 65,351.05 | 65,392.01 | 64,530.12 | 65,113.92 | $248.0M | 1008392 |
| 2026-11-16T04:00+00:00 | 65,113.93 | 65,190.00 | 64,294.11 | 64,995.12 | $197.6M | 665504 |
| 2026-11-16T08:00+00:00 | 64,995.13 | 64,995.28 | 64,128.00 | 64,448.32 | $204.4M | 682758 |
| 2026-11-16T12:00+00:00 | 64,448.32 | 65,696.16 | 63,905.01 | 64,467.00 | $314.0M | 1072615 |
| 2026-11-16T16:00+00:00 | 64,467.00 | 65,190.08 | 64,228.01 | 65,068.01 | $259.5M | 623336 |
| 2026-11-16T20:00+00:00 | 65,068.00 | 65,534.94 | 64,788.11 | 64,882.87 | $197.3M | 349020 |
| 2026-11-17T00:00+00:00 | 64,882.88 | 65,200.00 | 64,385.99 | 65,056.52 | $214.7M | 690060 |
| 2026-11-17T04:00+00:00 | 65,056.53 | 65,094.60 | 64,303.64 | 64,740.14 | $307.5M | 393719 |
| 2026-11-17T08:00+00:00 | 64,740.13 | 65,004.98 | 64,079.83 | 64,995.54 | $420.9M | 901264 |

### 4. ETH `ETHUSDT`

![ETHUSDT evidence chart](charts/5cd4d6fe1a97_ETHUSDT.svg)

- 入选原因：趋势中，等回调入场；24h +0.75%，7d -13.19%，4h RSI 50.92，24h 成交额 $598.0M。
- 交易失效条件：跌破 1685.4138 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | ETHUSDT | 1,822.29 | +0.75% | $598.0M | 0.00% | 0.00 pts | 2026-11-17T12:09:16+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ethereum | 1,814.19 | +0.89% | $11.49B | 0.44% | 0.14 pts | 2026-11-17T12:08:51.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-17T12:09:16+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1,822.29 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +0.75% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -13.19% | 判断短线趋势是否延续 |
| 4h EMA20 | 1,848.15 | 判断短期趋势支撑 |
| 4h EMA50 | 1,944.14 | 判断中期趋势支撑 |
| 1d EMA20 | 2,097.87 | 判断日线趋势 |
| 1d EMA50 | 2,260.67 | 判断日线趋势 |
| 4h RSI14 | 50.92 | 判断是否过热/过弱 |
| 4h ATR14 | 38.9679 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 1,711.08 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 2,103.78 | TP/压力参考 |
| 支撑位 | 1,711.08 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `1,711.08`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `1,781.37 - 1,812.55`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1,685.41`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `2,093.26`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `2,176.99`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-15T20:00+00:00 | 1,824.37 | 1,842.85 | 1,814.00 | 1,835.35 | $84.7M | 336621 |
| 2026-11-16T00:00+00:00 | 1,835.35 | 1,838.77 | 1,803.63 | 1,827.77 | $75.8M | 511291 |
| 2026-11-16T04:00+00:00 | 1,827.78 | 1,831.00 | 1,804.89 | 1,821.50 | $63.2M | 329002 |
| 2026-11-16T08:00+00:00 | 1,821.51 | 1,821.62 | 1,791.41 | 1,806.14 | $70.8M | 388027 |
| 2026-11-16T12:00+00:00 | 1,806.14 | 1,866.89 | 1,787.11 | 1,820.00 | $173.1M | 663900 |
| 2026-11-16T16:00+00:00 | 1,820.00 | 1,837.27 | 1,810.67 | 1,823.79 | $103.9M | 441581 |
| 2026-11-16T20:00+00:00 | 1,823.78 | 1,838.59 | 1,814.10 | 1,820.67 | $63.8M | 265304 |
| 2026-11-17T00:00+00:00 | 1,820.68 | 1,836.83 | 1,810.73 | 1,832.77 | $75.8M | 355316 |
| 2026-11-17T04:00+00:00 | 1,832.77 | 1,843.49 | 1,816.06 | 1,832.12 | $55.4M | 264666 |
| 2026-11-17T08:00+00:00 | 1,832.12 | 1,833.94 | 1,785.81 | 1,822.29 | $125.0M | 551479 |

### 5. XRP `XRPUSDT`

![XRPUSDT evidence chart](charts/5cd4d6fe1a97_XRPUSDT.svg)

- 入选原因：趋势中，等回调入场；24h +1.57%，7d -10.02%，4h RSI 51.77，24h 成交额 $100.0M。
- 交易失效条件：跌破 0.879605 或 4h 收盘重新失守关键支撑。
- 主要风险：距离支撑偏远，不能追市价；日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/XRP_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AXRPUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=XRP)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=XRP)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | XRPUSDT | 0.97120 | +1.57% | $100.0M | 0.00% | 0.00 pts | 2026-11-17T12:09:16+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ripple | 0.96737 | +1.65% | $1.58B | 0.39% | 0.07 pts | 2026-11-17T12:08:51.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-17T12:09:16+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.97120 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +1.57% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -10.02% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.97224 | 判断短期趋势支撑 |
| 4h EMA50 | 1.0213 | 判断中期趋势支撑 |
| 1d EMA20 | 1.1161 | 判断日线趋势 |
| 1d EMA50 | 1.2280 | 判断日线趋势 |
| 4h RSI14 | 51.77 | 判断是否过热/过弱 |
| 4h ATR14 | 0.02160 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.89300 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1.0808 | TP/压力参考 |
| 支撑位 | 0.89300 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.89300`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.94852 - 0.96580`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.87960`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1.1123`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1.1898`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-15T20:00+00:00 | 0.96130 | 0.97790 | 0.95500 | 0.97420 | $15.0M | 89329 |
| 2026-11-16T00:00+00:00 | 0.97410 | 0.97470 | 0.95570 | 0.96370 | $16.4M | 89133 |
| 2026-11-16T04:00+00:00 | 0.96360 | 0.96590 | 0.94960 | 0.96000 | $17.8M | 66771 |
| 2026-11-16T08:00+00:00 | 0.96000 | 0.96010 | 0.94240 | 0.95600 | $16.9M | 79547 |
| 2026-11-16T12:00+00:00 | 0.95610 | 0.97690 | 0.94250 | 0.95260 | $35.2M | 168576 |
| 2026-11-16T16:00+00:00 | 0.95260 | 0.96700 | 0.94690 | 0.96030 | $13.8M | 67128 |
| 2026-11-16T20:00+00:00 | 0.96020 | 0.96480 | 0.95010 | 0.95530 | $14.1M | 53652 |
| 2026-11-17T00:00+00:00 | 0.95530 | 0.96830 | 0.95050 | 0.96760 | $12.5M | 59713 |
| 2026-11-17T04:00+00:00 | 0.96760 | 0.96850 | 0.95390 | 0.96250 | $12.1M | 40889 |
| 2026-11-17T08:00+00:00 | 0.96250 | 0.97150 | 0.95270 | 0.97120 | $12.4M | 58834 |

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
    "price": 3.287,
    "score": 19.630022905368868,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 3.2530377441965888,
    "entry_high": 3.2968609999999994,
    "stop_loss": 2.82695,
    "take_profit_1": 4.170948116294881,
    "take_profit_2": 4.618947488393175,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 2.82,
    "pct_3d": -1.3505402160864377,
    "pct_7d": -9.623315919714049,
    "quote_volume_24h": 76678432.0173,
    "trades_24h": 275835,
    "high_low_range_24h": 6.022544283413844,
    "rsi_1h": 61.32478632478631,
    "rsi_4h": 65.20000000000005,
    "ema20_4h": 3.246544654886815,
    "ema50_4h": 3.3993572061811053,
    "ema20_1d": 3.721156225856993,
    "ema50_1d": 3.960932018522677,
    "atr_4h": 0.1006428571428571,
    "macd_hist_4h": 0.027750701298369748,
    "volume_ratio_24h": 0.8916628336545032,
    "support_level": 3.246544654886815,
    "recent_low_4h_18": 2.87,
    "recent_high_4h_36": 3.815,
    "distance_to_support_pct": 1.2461046870952508,
    "binance_trade_url": "https://www.binance.com/en/trade/NEAR_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ANEARUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=NEAR",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=NEAR",
    "invalidation": "跌破 2.82695 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-11T12:00+00:00",
        "open": 3.787,
        "high": 3.809,
        "low": 3.692,
        "close": 3.747,
        "quote_volume": 24668184.9381,
        "trades": 91140
      },
      {
        "open_time_utc": "2026-11-11T16:00+00:00",
        "open": 3.747,
        "high": 3.815,
        "low": 3.688,
        "close": 3.722,
        "quote_volume": 8578799.3372,
        "trades": 46605
      },
      {
        "open_time_utc": "2026-11-11T20:00+00:00",
        "open": 3.723,
        "high": 3.738,
        "low": 3.53,
        "close": 3.586,
        "quote_volume": 14123187.5299,
        "trades": 54664
      },
      {
        "open_time_utc": "2026-11-12T00:00+00:00",
        "open": 3.586,
        "high": 3.63,
        "low": 3.541,
        "close": 3.561,
        "quote_volume": 10295671.1339,
        "trades": 36970
      },
      {
        "open_time_utc": "2026-11-12T04:00+00:00",
        "open": 3.561,
        "high": 3.566,
        "low": 3.493,
        "close": 3.506,
        "quote_volume": 5761122.5437,
        "trades": 21805
      },
      {
        "open_time_utc": "2026-11-12T08:00+00:00",
        "open": 3.505,
        "high": 3.523,
        "low": 3.422,
        "close": 3.449,
        "quote_volume": 9282985.1832,
        "trades": 27773
      },
      {
        "open_time_utc": "2026-11-12T12:00+00:00",
        "open": 3.448,
        "high": 3.475,
        "low": 3.341,
        "close": 3.403,
        "quote_volume": 20961281.508,
        "trades": 71279
      },
      {
        "open_time_utc": "2026-11-12T16:00+00:00",
        "open": 3.402,
        "high": 3.451,
        "low": 3.371,
        "close": 3.427,
        "quote_volume": 8477637.2033,
        "trades": 36503
      },
      {
        "open_time_utc": "2026-11-12T20:00+00:00",
        "open": 3.428,
        "high": 3.457,
        "low": 3.381,
        "close": 3.423,
        "quote_volume": 7818138.8858,
        "trades": 23809
      },
      {
        "open_time_utc": "2026-11-13T00:00+00:00",
        "open": 3.422,
        "high": 3.462,
        "low": 3.3,
        "close": 3.339,
        "quote_volume": 14925543.4049,
        "trades": 68000
      },
      {
        "open_time_utc": "2026-11-13T04:00+00:00",
        "open": 3.339,
        "high": 3.564,
        "low": 3.265,
        "close": 3.509,
        "quote_volume": 25160281.1843,
        "trades": 89368
      },
      {
        "open_time_utc": "2026-11-13T08:00+00:00",
        "open": 3.509,
        "high": 3.57,
        "low": 3.472,
        "close": 3.554,
        "quote_volume": 14230091.1657,
        "trades": 50890
      },
      {
        "open_time_utc": "2026-11-13T12:00+00:00",
        "open": 3.553,
        "high": 3.639,
        "low": 3.446,
        "close": 3.51,
        "quote_volume": 19716728.4321,
        "trades": 80016
      },
      {
        "open_time_utc": "2026-11-13T16:00+00:00",
        "open": 3.51,
        "high": 3.555,
        "low": 3.479,
        "close": 3.547,
        "quote_volume": 9135259.8927,
        "trades": 37777
      },
      {
        "open_time_utc": "2026-11-13T20:00+00:00",
        "open": 3.546,
        "high": 3.557,
        "low": 3.394,
        "close": 3.445,
        "quote_volume": 13352524.0953,
        "trades": 43650
      },
      {
        "open_time_utc": "2026-11-14T00:00+00:00",
        "open": 3.446,
        "high": 3.478,
        "low": 3.34,
        "close": 3.346,
        "quote_volume": 12261044.9932,
        "trades": 50962
      },
      {
        "open_time_utc": "2026-11-14T04:00+00:00",
        "open": 3.346,
        "high": 3.403,
        "low": 3.29,
        "close": 3.318,
        "quote_volume": 16773896.1654,
        "trades": 46986
      },
      {
        "open_time_utc": "2026-11-14T08:00+00:00",
        "open": 3.318,
        "high": 3.361,
        "low": 3.299,
        "close": 3.333,
        "quote_volume": 7809652.6905,
        "trades": 27116
      },
      {
        "open_time_utc": "2026-11-14T12:00+00:00",
        "open": 3.332,
        "high": 3.353,
        "low": 3.174,
        "close": 3.219,
        "quote_volume": 20731930.1437,
        "trades": 76611
      },
      {
        "open_time_utc": "2026-11-14T16:00+00:00",
        "open": 3.219,
        "high": 3.224,
        "low": 3.064,
        "close": 3.089,
        "quote_volume": 25277493.5597,
        "trades": 94640
      },
      {
        "open_time_utc": "2026-11-14T20:00+00:00",
        "open": 3.09,
        "high": 3.105,
        "low": 2.87,
        "close": 3.03,
        "quote_volume": 36127110.7786,
        "trades": 179631
      },
      {
        "open_time_utc": "2026-11-15T00:00+00:00",
        "open": 3.03,
        "high": 3.169,
        "low": 2.92,
        "close": 3.135,
        "quote_volume": 26318956.2001,
        "trades": 122816
      },
      {
        "open_time_utc": "2026-11-15T04:00+00:00",
        "open": 3.135,
        "high": 3.158,
        "low": 3.092,
        "close": 3.119,
        "quote_volume": 9367209.6746,
        "trades": 45820
      },
      {
        "open_time_utc": "2026-11-15T08:00+00:00",
        "open": 3.12,
        "high": 3.211,
        "low": 3.09,
        "close": 3.171,
        "quote_volume": 13158289.8389,
        "trades": 49335
      },
      {
        "open_time_utc": "2026-11-15T12:00+00:00",
        "open": 3.171,
        "high": 3.213,
        "low": 3.1,
        "close": 3.135,
        "quote_volume": 7954217.3242,
        "trades": 44049
      },
      {
        "open_time_utc": "2026-11-15T16:00+00:00",
        "open": 3.134,
        "high": 3.19,
        "low": 3.116,
        "close": 3.172,
        "quote_volume": 4381414.2509,
        "trades": 25782
      },
      {
        "open_time_utc": "2026-11-15T20:00+00:00",
        "open": 3.172,
        "high": 3.242,
        "low": 3.151,
        "close": 3.216,
        "quote_volume": 6482501.4195,
        "trades": 33524
      },
      {
        "open_time_utc": "2026-11-16T00:00+00:00",
        "open": 3.216,
        "high": 3.227,
        "low": 3.125,
        "close": 3.204,
        "quote_volume": 6531905.098,
        "trades": 34135
      },
      {
        "open_time_utc": "2026-11-16T04:00+00:00",
        "open": 3.205,
        "high": 3.214,
        "low": 3.131,
        "close": 3.19,
        "quote_volume": 6610681.7133,
        "trades": 30371
      },
      {
        "open_time_utc": "2026-11-16T08:00+00:00",
        "open": 3.189,
        "high": 3.225,
        "low": 3.155,
        "close": 3.201,
        "quote_volume": 7738270.651,
        "trades": 29356
      },
      {
        "open_time_utc": "2026-11-16T12:00+00:00",
        "open": 3.2,
        "high": 3.264,
        "low": 3.105,
        "close": 3.148,
        "quote_volume": 26366154.3779,
        "trades": 85723
      },
      {
        "open_time_utc": "2026-11-16T16:00+00:00",
        "open": 3.147,
        "high": 3.204,
        "low": 3.111,
        "close": 3.184,
        "quote_volume": 10957763.9704,
        "trades": 36627
      },
      {
        "open_time_utc": "2026-11-16T20:00+00:00",
        "open": 3.183,
        "high": 3.203,
        "low": 3.14,
        "close": 3.16,
        "quote_volume": 4446823.1649,
        "trades": 24520
      },
      {
        "open_time_utc": "2026-11-17T00:00+00:00",
        "open": 3.161,
        "high": 3.286,
        "low": 3.118,
        "close": 3.28,
        "quote_volume": 9864764.0764,
        "trades": 35842
      },
      {
        "open_time_utc": "2026-11-17T04:00+00:00",
        "open": 3.28,
        "high": 3.29,
        "low": 3.192,
        "close": 3.261,
        "quote_volume": 11212785.0448,
        "trades": 41474
      },
      {
        "open_time_utc": "2026-11-17T08:00+00:00",
        "open": 3.261,
        "high": 3.292,
        "low": 3.184,
        "close": 3.287,
        "quote_volume": 13750724.3505,
        "trades": 51045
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
        "provider_asset_id": "NEARUSDT",
        "provider_symbol": "NEARUSDT",
        "price_usd": 3.287,
        "pct_24h": 2.82,
        "volume_24h": 76678432.0173,
        "last_updated": null,
        "fetched_at_utc": "2026-11-17T12:09:16+00:00",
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
        "price_usd": 3.28,
        "pct_24h": 3.01316,
        "volume_24h": 479700502.0,
        "last_updated": "2026-11-17T12:08:51.000Z",
        "fetched_at_utc": "2026-11-17T12:09:16+00:00",
        "price_diff_pct": 0.212960146029818,
        "pct_24h_diff": 0.19316000000000022,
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
        "fetched_at_utc": "2026-11-17T12:09:16+00:00",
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
    "price": 73.5,
    "score": 18.219834288250482,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 73.55827203699234,
    "entry_high": 73.72049999999999,
    "stop_loss": 66.39885,
    "take_profit_1": 88.12045805548851,
    "take_profit_2": 95.36099407398468,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 3.136,
    "pct_3d": -2.777777777777768,
    "pct_7d": -13.488700564971746,
    "quote_volume_24h": 207077530.55613,
    "trades_24h": 775801,
    "high_low_range_24h": 5.162305162305159,
    "rsi_1h": 64.20863309352512,
    "rsi_4h": 59.620596205962045,
    "ema20_4h": 73.4114491387149,
    "ema50_4h": 77.99420851888117,
    "ema20_1d": 85.77061917954241,
    "ema50_1d": 94.598918245204,
    "atr_4h": 1.8071428571428558,
    "macd_hist_4h": 0.6407409827564949,
    "volume_ratio_24h": 0.8216102445515634,
    "support_level": 73.4114491387149,
    "recent_low_4h_18": 67.41,
    "recent_high_4h_36": 85.85,
    "distance_to_support_pct": 0.12062268532224696,
    "binance_trade_url": "https://www.binance.com/en/trade/SOL_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ASOLUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=SOL",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=SOL",
    "invalidation": "跌破 66.39885 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-11T12:00+00:00",
        "open": 83.97,
        "high": 85.41,
        "low": 83.59,
        "close": 84.85,
        "quote_volume": 31197828.64491,
        "trades": 107096
      },
      {
        "open_time_utc": "2026-11-11T16:00+00:00",
        "open": 84.84,
        "high": 85.85,
        "low": 84.5,
        "close": 84.85,
        "quote_volume": 25974473.08778,
        "trades": 86270
      },
      {
        "open_time_utc": "2026-11-11T20:00+00:00",
        "open": 84.85,
        "high": 85.16,
        "low": 82.19,
        "close": 83.28,
        "quote_volume": 31965501.09395,
        "trades": 98223
      },
      {
        "open_time_utc": "2026-11-12T00:00+00:00",
        "open": 83.28,
        "high": 83.92,
        "low": 82.94,
        "close": 83.37,
        "quote_volume": 19149782.45883,
        "trades": 83326
      },
      {
        "open_time_utc": "2026-11-12T04:00+00:00",
        "open": 83.38,
        "high": 83.45,
        "low": 82.5,
        "close": 83.02,
        "quote_volume": 13214244.54621,
        "trades": 46311
      },
      {
        "open_time_utc": "2026-11-12T08:00+00:00",
        "open": 83.01,
        "high": 83.5,
        "low": 82.1,
        "close": 82.49,
        "quote_volume": 15726047.69866,
        "trades": 51351
      },
      {
        "open_time_utc": "2026-11-12T12:00+00:00",
        "open": 82.48,
        "high": 82.8,
        "low": 80.46,
        "close": 81.71,
        "quote_volume": 56914082.24296,
        "trades": 189158
      },
      {
        "open_time_utc": "2026-11-12T16:00+00:00",
        "open": 81.7,
        "high": 82.26,
        "low": 81.11,
        "close": 81.64,
        "quote_volume": 24875984.80536,
        "trades": 81300
      },
      {
        "open_time_utc": "2026-11-12T20:00+00:00",
        "open": 81.64,
        "high": 81.82,
        "low": 81.13,
        "close": 81.72,
        "quote_volume": 17805267.02851,
        "trades": 45830
      },
      {
        "open_time_utc": "2026-11-13T00:00+00:00",
        "open": 81.72,
        "high": 81.81,
        "low": 77.92,
        "close": 78.47,
        "quote_volume": 79133222.56594,
        "trades": 190316
      },
      {
        "open_time_utc": "2026-11-13T04:00+00:00",
        "open": 78.46,
        "high": 80.72,
        "low": 78.03,
        "close": 79.72,
        "quote_volume": 59947691.2787,
        "trades": 174476
      },
      {
        "open_time_utc": "2026-11-13T08:00+00:00",
        "open": 79.73,
        "high": 80.82,
        "low": 79.57,
        "close": 80.67,
        "quote_volume": 28450929.29296,
        "trades": 70720
      },
      {
        "open_time_utc": "2026-11-13T12:00+00:00",
        "open": 80.67,
        "high": 82.38,
        "low": 78.92,
        "close": 80.03,
        "quote_volume": 60966498.86876,
        "trades": 178217
      },
      {
        "open_time_utc": "2026-11-13T16:00+00:00",
        "open": 80.03,
        "high": 80.58,
        "low": 79.29,
        "close": 80.31,
        "quote_volume": 19873673.39911,
        "trades": 91699
      },
      {
        "open_time_utc": "2026-11-13T20:00+00:00",
        "open": 80.3,
        "high": 80.59,
        "low": 77.19,
        "close": 78.19,
        "quote_volume": 46412894.66266,
        "trades": 123808
      },
      {
        "open_time_utc": "2026-11-14T00:00+00:00",
        "open": 78.2,
        "high": 78.5,
        "low": 74.88,
        "close": 75.08,
        "quote_volume": 76069953.24777,
        "trades": 202810
      },
      {
        "open_time_utc": "2026-11-14T04:00+00:00",
        "open": 75.07,
        "high": 76.16,
        "low": 74.85,
        "close": 75.26,
        "quote_volume": 39616524.57433,
        "trades": 128143
      },
      {
        "open_time_utc": "2026-11-14T08:00+00:00",
        "open": 75.25,
        "high": 76.22,
        "low": 75.07,
        "close": 75.97,
        "quote_volume": 23837786.74307,
        "trades": 72454
      },
      {
        "open_time_utc": "2026-11-14T12:00+00:00",
        "open": 75.97,
        "high": 76.06,
        "low": 73.17,
        "close": 73.89,
        "quote_volume": 56988422.25749,
        "trades": 222834
      },
      {
        "open_time_utc": "2026-11-14T16:00+00:00",
        "open": 73.88,
        "high": 73.95,
        "low": 71.67,
        "close": 72.24,
        "quote_volume": 57886651.49783,
        "trades": 279462
      },
      {
        "open_time_utc": "2026-11-14T20:00+00:00",
        "open": 72.25,
        "high": 72.51,
        "low": 68.6,
        "close": 70.28,
        "quote_volume": 88281735.97406,
        "trades": 376312
      },
      {
        "open_time_utc": "2026-11-15T00:00+00:00",
        "open": 70.28,
        "high": 72.03,
        "low": 67.41,
        "close": 71.37,
        "quote_volume": 105495460.11091,
        "trades": 389096
      },
      {
        "open_time_utc": "2026-11-15T04:00+00:00",
        "open": 71.38,
        "high": 71.6,
        "low": 69.5,
        "close": 69.96,
        "quote_volume": 64581559.91553,
        "trades": 163663
      },
      {
        "open_time_utc": "2026-11-15T08:00+00:00",
        "open": 69.96,
        "high": 72.77,
        "low": 69.78,
        "close": 72.32,
        "quote_volume": 47029878.8125,
        "trades": 176362
      },
      {
        "open_time_utc": "2026-11-15T12:00+00:00",
        "open": 72.32,
        "high": 73.28,
        "low": 71.0,
        "close": 71.24,
        "quote_volume": 40893508.30259,
        "trades": 165550
      },
      {
        "open_time_utc": "2026-11-15T16:00+00:00",
        "open": 71.24,
        "high": 71.96,
        "low": 70.75,
        "close": 71.7,
        "quote_volume": 49950419.62023,
        "trades": 124443
      },
      {
        "open_time_utc": "2026-11-15T20:00+00:00",
        "open": 71.7,
        "high": 72.95,
        "low": 71.2,
        "close": 72.77,
        "quote_volume": 27090324.07747,
        "trades": 92373
      },
      {
        "open_time_utc": "2026-11-16T00:00+00:00",
        "open": 72.77,
        "high": 72.78,
        "low": 71.17,
        "close": 72.17,
        "quote_volume": 34514125.28578,
        "trades": 150087
      },
      {
        "open_time_utc": "2026-11-16T04:00+00:00",
        "open": 72.18,
        "high": 72.34,
        "low": 70.62,
        "close": 71.38,
        "quote_volume": 40251103.07695,
        "trades": 117678
      },
      {
        "open_time_utc": "2026-11-16T08:00+00:00",
        "open": 71.39,
        "high": 71.95,
        "low": 70.45,
        "close": 71.38,
        "quote_volume": 19916202.17461,
        "trades": 81280
      },
      {
        "open_time_utc": "2026-11-16T12:00+00:00",
        "open": 71.38,
        "high": 72.92,
        "low": 69.93,
        "close": 70.79,
        "quote_volume": 53346857.61332,
        "trades": 219721
      },
      {
        "open_time_utc": "2026-11-16T16:00+00:00",
        "open": 70.78,
        "high": 71.89,
        "low": 70.25,
        "close": 71.55,
        "quote_volume": 30682572.60193,
        "trades": 129317
      },
      {
        "open_time_utc": "2026-11-16T20:00+00:00",
        "open": 71.54,
        "high": 72.27,
        "low": 70.98,
        "close": 71.58,
        "quote_volume": 23454682.62732,
        "trades": 78737
      },
      {
        "open_time_utc": "2026-11-17T00:00+00:00",
        "open": 71.58,
        "high": 72.84,
        "low": 71.32,
        "close": 72.83,
        "quote_volume": 35751013.85321,
        "trades": 123866
      },
      {
        "open_time_utc": "2026-11-17T04:00+00:00",
        "open": 72.84,
        "high": 73.3,
        "low": 72.1,
        "close": 72.96,
        "quote_volume": 28657971.47491,
        "trades": 94841
      },
      {
        "open_time_utc": "2026-11-17T08:00+00:00",
        "open": 72.96,
        "high": 73.54,
        "low": 72.04,
        "close": 73.5,
        "quote_volume": 34778119.33689,
        "trades": 128409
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
        "price_usd": 73.5,
        "pct_24h": 3.136,
        "volume_24h": 207077530.55613,
        "last_updated": null,
        "fetched_at_utc": "2026-11-17T12:09:16+00:00",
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
        "price_usd": 73.24,
        "pct_24h": 3.27762,
        "volume_24h": 2914214056.0,
        "last_updated": "2026-11-17T12:08:51.000Z",
        "fetched_at_utc": "2026-11-17T12:09:16+00:00",
        "price_diff_pct": 0.3537414965986464,
        "pct_24h_diff": 0.14162000000000008,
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
        "fetched_at_utc": "2026-11-17T12:09:16+00:00",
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
    "price": 64995.54,
    "score": 13.931902787294174,
    "setup": "趋势中，等回调入场",
    "verdict": "只观察",
    "entry_low": 63838.11075,
    "entry_high": 64719.96160714286,
    "stop_loss": 61075.909999999996,
    "take_profit_1": 74437.39275,
    "take_profit_2": 77414.88846,
    "risk_reward_1": 3.171388201747048,
    "risk_reward_2": 4.100947496013731,
    "pct_24h": 0.93,
    "pct_3d": -2.9890961217155287,
    "pct_7d": -12.635717963906924,
    "quote_volume_24h": 1714970849.6698425,
    "trades_24h": 4031619,
    "high_low_range_24h": 2.8028318906451855,
    "rsi_1h": 46.01995985206476,
    "rsi_4h": 51.45906444323205,
    "ema20_4h": 65789.87848891191,
    "ema50_4h": 68797.51309340898,
    "ema20_1d": 73138.22494238605,
    "ema50_1d": 76694.0586767946,
    "atr_4h": 1102.3135714285713,
    "macd_hist_4h": 315.2215964878442,
    "volume_ratio_24h": 1.0440673238632954,
    "support_level": 62006.0,
    "recent_low_4h_18": 62006.0,
    "recent_high_4h_36": 74811.45,
    "distance_to_support_pct": 4.8213721252782005,
    "binance_trade_url": "https://www.binance.com/en/trade/BTC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BTC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BTC",
    "invalidation": "跌破 61075.91 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-15T12:00+00:00",
        "open": 65351.0,
        "high": 65800.75,
        "low": 64456.01,
        "close": 64748.3,
        "quote_volume": 209237190.8833078,
        "trades": 1161818
      },
      {
        "open_time_utc": "2026-11-15T16:00+00:00",
        "open": 64748.3,
        "high": 65230.23,
        "low": 64257.65,
        "close": 64947.43,
        "quote_volume": 201045764.6514118,
        "trades": 748221
      },
      {
        "open_time_utc": "2026-11-15T20:00+00:00",
        "open": 64947.43,
        "high": 65508.86,
        "low": 64700.0,
        "close": 65351.05,
        "quote_volume": 188435595.9282818,
        "trades": 542426
      },
      {
        "open_time_utc": "2026-11-16T00:00+00:00",
        "open": 65351.05,
        "high": 65392.01,
        "low": 64530.12,
        "close": 65113.92,
        "quote_volume": 247975243.6071937,
        "trades": 1008392
      },
      {
        "open_time_utc": "2026-11-16T04:00+00:00",
        "open": 65113.93,
        "high": 65190.0,
        "low": 64294.11,
        "close": 64995.12,
        "quote_volume": 197567416.5852506,
        "trades": 665504
      },
      {
        "open_time_utc": "2026-11-16T08:00+00:00",
        "open": 64995.13,
        "high": 64995.28,
        "low": 64128.0,
        "close": 64448.32,
        "quote_volume": 204421263.1103474,
        "trades": 682758
      },
      {
        "open_time_utc": "2026-11-16T12:00+00:00",
        "open": 64448.32,
        "high": 65696.16,
        "low": 63905.01,
        "close": 64467.0,
        "quote_volume": 313972761.6318023,
        "trades": 1072615
      },
      {
        "open_time_utc": "2026-11-16T16:00+00:00",
        "open": 64467.0,
        "high": 65190.08,
        "low": 64228.01,
        "close": 65068.01,
        "quote_volume": 259497763.8928265,
        "trades": 623336
      },
      {
        "open_time_utc": "2026-11-16T20:00+00:00",
        "open": 65068.0,
        "high": 65534.94,
        "low": 64788.11,
        "close": 64882.87,
        "quote_volume": 197334846.3917574,
        "trades": 349020
      },
      {
        "open_time_utc": "2026-11-17T00:00+00:00",
        "open": 64882.88,
        "high": 65200.0,
        "low": 64385.99,
        "close": 65056.52,
        "quote_volume": 214731195.2565551,
        "trades": 690060
      },
      {
        "open_time_utc": "2026-11-17T04:00+00:00",
        "open": 65056.53,
        "high": 65094.6,
        "low": 64303.64,
        "close": 64740.14,
        "quote_volume": 307536436.4791393,
        "trades": 393719
      },
      {
        "open_time_utc": "2026-11-17T08:00+00:00",
        "open": 64740.13,
        "high": 65004.98,
        "low": 64079.83,
        "close": 64995.54,
        "quote_volume": 420949243.9141791,
        "trades": 901264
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
        "price_usd": 64995.54,
        "pct_24h": 0.93,
        "volume_24h": 1714970849.6698425,
        "last_updated": null,
        "fetched_at_utc": "2026-11-17T12:09:16+00:00",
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
        "price_usd": 64819.0,
        "pct_24h": 1.00872,
        "volume_24h": 34605064348.0,
        "last_updated": "2026-11-17T12:08:51.000Z",
        "fetched_at_utc": "2026-11-17T12:09:16+00:00",
        "price_diff_pct": 0.2716186372172627,
        "pct_24h_diff": 0.07872000000000001,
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
        "fetched_at_utc": "2026-11-17T12:09:16+00:00",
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
    "price": 1822.29,
    "score": 11.742666064897492,
    "setup": "趋势中，等回调入场",
    "verdict": "只观察",
    "entry_low": 1781.37375,
    "entry_high": 1812.5480357142858,
    "stop_loss": 1685.4137999999998,
    "take_profit_1": 2093.2611,
    "take_profit_2": 2176.9915440000004,
    "risk_reward_1": 2.6562790616365515,
    "risk_reward_2": 3.4069077141217647,
    "pct_24h": 0.748,
    "pct_3d": -4.093028641200802,
    "pct_7d": -13.18625302513482,
    "quote_volume_24h": 598042250.727715,
    "trades_24h": 2543125,
    "high_low_range_24h": 4.540236643315931,
    "rsi_1h": 47.42297934034065,
    "rsi_4h": 50.92484320187095,
    "ema20_4h": 1848.1465702003081,
    "ema50_4h": 1944.1413203837606,
    "ema20_1d": 2097.8700127262887,
    "ema50_1d": 2260.669923681058,
    "atr_4h": 38.967857142857106,
    "macd_hist_4h": 10.666897386970888,
    "volume_ratio_24h": 0.8974920764381309,
    "support_level": 1711.08,
    "recent_low_4h_18": 1711.08,
    "recent_high_4h_36": 2103.78,
    "distance_to_support_pct": 6.499403885265442,
    "binance_trade_url": "https://www.binance.com/en/trade/ETH_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ETH",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ETH",
    "invalidation": "跌破 1685.4138 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-11T12:00+00:00",
        "open": 2057.13,
        "high": 2090.63,
        "low": 2044.4,
        "close": 2075.31,
        "quote_volume": 85910011.330208,
        "trades": 393260
      },
      {
        "open_time_utc": "2026-11-11T16:00+00:00",
        "open": 2075.31,
        "high": 2103.78,
        "low": 2068.22,
        "close": 2078.39,
        "quote_volume": 74500958.664531,
        "trades": 297860
      },
      {
        "open_time_utc": "2026-11-11T20:00+00:00",
        "open": 2078.44,
        "high": 2085.11,
        "low": 2035.83,
        "close": 2056.36,
        "quote_volume": 68877649.406674,
        "trades": 265254
      },
      {
        "open_time_utc": "2026-11-12T00:00+00:00",
        "open": 2056.35,
        "high": 2066.42,
        "low": 2047.05,
        "close": 2055.12,
        "quote_volume": 42958926.349761,
        "trades": 238256
      },
      {
        "open_time_utc": "2026-11-12T04:00+00:00",
        "open": 2055.12,
        "high": 2056.73,
        "low": 2040.2,
        "close": 2051.53,
        "quote_volume": 31687867.675767,
        "trades": 187953
      },
      {
        "open_time_utc": "2026-11-12T08:00+00:00",
        "open": 2051.52,
        "high": 2053.28,
        "low": 2013.38,
        "close": 2022.76,
        "quote_volume": 53481471.067264,
        "trades": 300233
      },
      {
        "open_time_utc": "2026-11-12T12:00+00:00",
        "open": 2022.72,
        "high": 2030.5,
        "low": 1983.82,
        "close": 2009.1,
        "quote_volume": 223215117.260804,
        "trades": 797163
      },
      {
        "open_time_utc": "2026-11-12T16:00+00:00",
        "open": 2009.09,
        "high": 2028.12,
        "low": 1999.2,
        "close": 2017.64,
        "quote_volume": 73212176.758156,
        "trades": 335355
      },
      {
        "open_time_utc": "2026-11-12T20:00+00:00",
        "open": 2017.64,
        "high": 2023.33,
        "low": 2008.92,
        "close": 2019.74,
        "quote_volume": 55328945.497452,
        "trades": 217607
      },
      {
        "open_time_utc": "2026-11-13T00:00+00:00",
        "open": 2019.73,
        "high": 2021.11,
        "low": 1917.01,
        "close": 1934.57,
        "quote_volume": 196241447.530907,
        "trades": 832455
      },
      {
        "open_time_utc": "2026-11-13T04:00+00:00",
        "open": 1934.56,
        "high": 1947.69,
        "low": 1895.95,
        "close": 1934.52,
        "quote_volume": 187245235.721526,
        "trades": 909091
      },
      {
        "open_time_utc": "2026-11-13T08:00+00:00",
        "open": 1934.51,
        "high": 1964.83,
        "low": 1927.97,
        "close": 1959.24,
        "quote_volume": 72793087.388307,
        "trades": 343300
      },
      {
        "open_time_utc": "2026-11-13T12:00+00:00",
        "open": 1959.24,
        "high": 1989.11,
        "low": 1912.0,
        "close": 1934.93,
        "quote_volume": 167278746.328664,
        "trades": 539494
      },
      {
        "open_time_utc": "2026-11-13T16:00+00:00",
        "open": 1934.92,
        "high": 1956.5,
        "low": 1918.53,
        "close": 1953.98,
        "quote_volume": 55860718.158991,
        "trades": 285048
      },
      {
        "open_time_utc": "2026-11-13T20:00+00:00",
        "open": 1953.97,
        "high": 1956.0,
        "low": 1915.43,
        "close": 1929.88,
        "quote_volume": 48156611.383622,
        "trades": 254576
      },
      {
        "open_time_utc": "2026-11-14T00:00+00:00",
        "open": 1929.88,
        "high": 1936.49,
        "low": 1878.0,
        "close": 1884.53,
        "quote_volume": 133989454.126563,
        "trades": 561642
      },
      {
        "open_time_utc": "2026-11-14T04:00+00:00",
        "open": 1884.51,
        "high": 1911.43,
        "low": 1878.75,
        "close": 1898.25,
        "quote_volume": 82911222.090503,
        "trades": 448049
      },
      {
        "open_time_utc": "2026-11-14T08:00+00:00",
        "open": 1898.2,
        "high": 1919.76,
        "low": 1894.46,
        "close": 1910.49,
        "quote_volume": 52923820.820919,
        "trades": 318087
      },
      {
        "open_time_utc": "2026-11-14T12:00+00:00",
        "open": 1910.48,
        "high": 1912.0,
        "low": 1824.46,
        "close": 1841.23,
        "quote_volume": 200985542.836221,
        "trades": 800201
      },
      {
        "open_time_utc": "2026-11-14T16:00+00:00",
        "open": 1841.22,
        "high": 1858.25,
        "low": 1811.29,
        "close": 1835.09,
        "quote_volume": 152339603.367459,
        "trades": 635093
      },
      {
        "open_time_utc": "2026-11-14T20:00+00:00",
        "open": 1835.09,
        "high": 1839.68,
        "low": 1729.16,
        "close": 1769.2,
        "quote_volume": 243063379.764447,
        "trades": 699778
      },
      {
        "open_time_utc": "2026-11-15T00:00+00:00",
        "open": 1769.28,
        "high": 1834.41,
        "low": 1711.08,
        "close": 1818.81,
        "quote_volume": 282229437.036459,
        "trades": 1362513
      },
      {
        "open_time_utc": "2026-11-15T04:00+00:00",
        "open": 1818.86,
        "high": 1823.56,
        "low": 1773.13,
        "close": 1782.25,
        "quote_volume": 99702218.907632,
        "trades": 504015
      },
      {
        "open_time_utc": "2026-11-15T08:00+00:00",
        "open": 1782.23,
        "high": 1845.18,
        "low": 1777.45,
        "close": 1823.69,
        "quote_volume": 131322773.963983,
        "trades": 666532
      },
      {
        "open_time_utc": "2026-11-15T12:00+00:00",
        "open": 1823.7,
        "high": 1841.28,
        "low": 1794.43,
        "close": 1810.73,
        "quote_volume": 103975107.750384,
        "trades": 444541
      },
      {
        "open_time_utc": "2026-11-15T16:00+00:00",
        "open": 1810.73,
        "high": 1830.75,
        "low": 1803.05,
        "close": 1824.37,
        "quote_volume": 107221392.177362,
        "trades": 398029
      },
      {
        "open_time_utc": "2026-11-15T20:00+00:00",
        "open": 1824.37,
        "high": 1842.85,
        "low": 1814.0,
        "close": 1835.35,
        "quote_volume": 84708000.757442,
        "trades": 336621
      },
      {
        "open_time_utc": "2026-11-16T00:00+00:00",
        "open": 1835.35,
        "high": 1838.77,
        "low": 1803.63,
        "close": 1827.77,
        "quote_volume": 75757729.049456,
        "trades": 511291
      },
      {
        "open_time_utc": "2026-11-16T04:00+00:00",
        "open": 1827.78,
        "high": 1831.0,
        "low": 1804.89,
        "close": 1821.5,
        "quote_volume": 63242796.9408,
        "trades": 329002
      },
      {
        "open_time_utc": "2026-11-16T08:00+00:00",
        "open": 1821.51,
        "high": 1821.62,
        "low": 1791.41,
        "close": 1806.14,
        "quote_volume": 70805357.390926,
        "trades": 388027
      },
      {
        "open_time_utc": "2026-11-16T12:00+00:00",
        "open": 1806.14,
        "high": 1866.89,
        "low": 1787.11,
        "close": 1820.0,
        "quote_volume": 173142618.807999,
        "trades": 663900
      },
      {
        "open_time_utc": "2026-11-16T16:00+00:00",
        "open": 1820.0,
        "high": 1837.27,
        "low": 1810.67,
        "close": 1823.79,
        "quote_volume": 103933366.832088,
        "trades": 441581
      },
      {
        "open_time_utc": "2026-11-16T20:00+00:00",
        "open": 1823.78,
        "high": 1838.59,
        "low": 1814.1,
        "close": 1820.67,
        "quote_volume": 63825128.846022,
        "trades": 265304
      },
      {
        "open_time_utc": "2026-11-17T00:00+00:00",
        "open": 1820.68,
        "high": 1836.83,
        "low": 1810.73,
        "close": 1832.77,
        "quote_volume": 75766773.889362,
        "trades": 355316
      },
      {
        "open_time_utc": "2026-11-17T04:00+00:00",
        "open": 1832.77,
        "high": 1843.49,
        "low": 1816.06,
        "close": 1832.12,
        "quote_volume": 55390769.945257,
        "trades": 264666
      },
      {
        "open_time_utc": "2026-11-17T08:00+00:00",
        "open": 1832.12,
        "high": 1833.94,
        "low": 1785.81,
        "close": 1822.29,
        "quote_volume": 124994740.464318,
        "trades": 551479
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
        "price_usd": 1822.29,
        "pct_24h": 0.748,
        "volume_24h": 598042250.727715,
        "last_updated": null,
        "fetched_at_utc": "2026-11-17T12:09:16+00:00",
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
        "price_usd": 1814.19,
        "pct_24h": 0.88955,
        "volume_24h": 11491413632.0,
        "last_updated": "2026-11-17T12:08:51.000Z",
        "fetched_at_utc": "2026-11-17T12:09:16+00:00",
        "price_diff_pct": 0.44449566205158947,
        "pct_24h_diff": 0.14154999999999995,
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
        "fetched_at_utc": "2026-11-17T12:09:16+00:00",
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
    "symbol": "XRPUSDT",
    "base_asset": "XRP",
    "price": 0.9712,
    "score": 10.879728837438115,
    "setup": "趋势中，等回调入场",
    "verdict": "只观察",
    "entry_low": 0.9485199999999999,
    "entry_high": 0.9658,
    "stop_loss": 0.879605,
    "take_profit_1": 1.11227,
    "take_profit_2": 1.1898250000000001,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 1.573,
    "pct_3d": -2.0967741935483897,
    "pct_7d": -10.024087455994069,
    "quote_volume_24h": 99959408.71929,
    "trades_24h": 449435,
    "high_low_range_24h": 3.6498673740053,
    "rsi_1h": 60.09771986970682,
    "rsi_4h": 51.76571920757967,
    "ema20_4h": 0.9722442893612226,
    "ema50_4h": 1.021314290341786,
    "ema20_1d": 1.1161160945866209,
    "ema50_1d": 1.228002790381591,
    "atr_4h": 0.021600000000000008,
    "macd_hist_4h": 0.005545736666477497,
    "volume_ratio_24h": 0.6827459095263657,
    "support_level": 0.893,
    "recent_low_4h_18": 0.893,
    "recent_high_4h_36": 1.0808,
    "distance_to_support_pct": 8.756998880179157,
    "binance_trade_url": "https://www.binance.com/en/trade/XRP_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AXRPUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=XRP",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=XRP",
    "invalidation": "跌破 0.879605 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-15T12:00+00:00",
        "open": 0.9631,
        "high": 0.9783,
        "low": 0.9525,
        "close": 0.958,
        "quote_volume": 16769041.55825,
        "trades": 120196
      },
      {
        "open_time_utc": "2026-11-15T16:00+00:00",
        "open": 0.9579,
        "high": 0.9624,
        "low": 0.9452,
        "close": 0.9613,
        "quote_volume": 18801322.0673,
        "trades": 96952
      },
      {
        "open_time_utc": "2026-11-15T20:00+00:00",
        "open": 0.9613,
        "high": 0.9779,
        "low": 0.955,
        "close": 0.9742,
        "quote_volume": 14958533.21026,
        "trades": 89329
      },
      {
        "open_time_utc": "2026-11-16T00:00+00:00",
        "open": 0.9741,
        "high": 0.9747,
        "low": 0.9557,
        "close": 0.9637,
        "quote_volume": 16424512.28873,
        "trades": 89133
      },
      {
        "open_time_utc": "2026-11-16T04:00+00:00",
        "open": 0.9636,
        "high": 0.9659,
        "low": 0.9496,
        "close": 0.96,
        "quote_volume": 17755464.27495,
        "trades": 66771
      },
      {
        "open_time_utc": "2026-11-16T08:00+00:00",
        "open": 0.96,
        "high": 0.9601,
        "low": 0.9424,
        "close": 0.956,
        "quote_volume": 16935920.22599,
        "trades": 79547
      },
      {
        "open_time_utc": "2026-11-16T12:00+00:00",
        "open": 0.9561,
        "high": 0.9769,
        "low": 0.9425,
        "close": 0.9526,
        "quote_volume": 35150385.85742,
        "trades": 168576
      },
      {
        "open_time_utc": "2026-11-16T16:00+00:00",
        "open": 0.9526,
        "high": 0.967,
        "low": 0.9469,
        "close": 0.9603,
        "quote_volume": 13819490.32421,
        "trades": 67128
      },
      {
        "open_time_utc": "2026-11-16T20:00+00:00",
        "open": 0.9602,
        "high": 0.9648,
        "low": 0.9501,
        "close": 0.9553,
        "quote_volume": 14083298.77112,
        "trades": 53652
      },
      {
        "open_time_utc": "2026-11-17T00:00+00:00",
        "open": 0.9553,
        "high": 0.9683,
        "low": 0.9505,
        "close": 0.9676,
        "quote_volume": 12528370.53844,
        "trades": 59713
      },
      {
        "open_time_utc": "2026-11-17T04:00+00:00",
        "open": 0.9676,
        "high": 0.9685,
        "low": 0.9539,
        "close": 0.9625,
        "quote_volume": 12087418.55708,
        "trades": 40889
      },
      {
        "open_time_utc": "2026-11-17T08:00+00:00",
        "open": 0.9625,
        "high": 0.9715,
        "low": 0.9527,
        "close": 0.9712,
        "quote_volume": 12429859.49679,
        "trades": 58834
      }
    ],
    "risks": [
      "距离支撑偏远，不能追市价",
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
        "provider_asset_id": "XRPUSDT",
        "provider_symbol": "XRPUSDT",
        "price_usd": 0.9712,
        "pct_24h": 1.573,
        "volume_24h": 99959408.71929,
        "last_updated": null,
        "fetched_at_utc": "2026-11-17T12:09:16+00:00",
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
        "price_usd": 0.967373,
        "pct_24h": 1.64745,
        "volume_24h": 1576083716.0,
        "last_updated": "2026-11-17T12:08:51.000Z",
        "fetched_at_utc": "2026-11-17T12:09:16+00:00",
        "price_diff_pct": 0.3940485996705019,
        "pct_24h_diff": 0.07445000000000013,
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
        "fetched_at_utc": "2026-11-17T12:09:16+00:00",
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
