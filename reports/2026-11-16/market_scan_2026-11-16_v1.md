---
created: 2026-11-16 20:07:04 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: 51573481e48b
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-11-16 20:07:04 CST
- Run ID：`20261116_120503_cf012bdf`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：51573481e48b
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-11-16T12:05:08.471000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-12.692327629234656; ETH 7d=-13.73045791695262.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- DOGEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=solana&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=zcash&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- PEPEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=pepe&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ASTERUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=aster-2&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `BTC` | `REJECT` | 回踩支撑/4h EMA 附近 | 62,130.01 - 63,034.12 | 60,893.01 | 74,469.60 | 77,448.38 或跌破 4h 关键支撑 | 7.04-8.80 | 只观察 |
| 2 | `NEAR` | `REJECT` | 涨幅较远，只等深回调 | 2.9924 - 3.1090 | 2.8270 | 3.7959 | 3.9478 或跌破 4h 关键支撑 | 3.33-4.01 | 只等回调 |
| 3 | `ETH` | `REJECT` | 趋势中，等回调入场 | 1,750.69 - 1,792.94 | 1,685.41 | 2,098.54 | 2,182.49 或跌破 4h 关键支撑 | 3.78-4.75 | 只观察 |
| 4 | `XRP` | `REJECT` | 趋势中，等回调入场 | 0.92535 - 0.94870 | 0.87960 | 1.0795 | 1.1227 或跌破 4h 关键支撑 | 2.48-3.23 | 只观察 |
| 5 | `DOGE` | `REJECT` | 趋势中，等回调入场 | 0.05683 - 0.05832 | 0.05460 | 0.06956 | 0.07234 或跌破 4h 关键支撑 | 4.03-4.96 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `BTC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.26% | 0.02 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `NEAR` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.34% | 0.01 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `ETH` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.24% | 0.05 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `XRP` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.31% | 0.02 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `DOGE` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.22% | 0.05 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. BTC `BTCUSDT`

![BTCUSDT evidence chart](charts/51573481e48b_BTCUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -1.52%，7d -13.98%，4h RSI 36.55，24h 成交额 $1.25B。
- 交易失效条件：跌破 60893.014 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | BTCUSDT | 64,448.32 | -1.52% | $1.25B | 0.00% | 0.00 pts | 2026-11-16T12:06:29+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | bitcoin | 64,280.00 | -1.50% | $28.73B | 0.26% | 0.02 pts | 2026-11-16T12:05:53.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-16T12:06:29+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 64,448.32 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -1.52% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -13.98% | 判断短线趋势是否延续 |
| 4h EMA20 | 66,536.79 | 判断短期趋势支撑 |
| 4h EMA50 | 69,884.61 | 判断中期趋势支撑 |
| 1d EMA20 | 74,007.21 | 判断日线趋势 |
| 1d EMA50 | 77,177.17 | 判断日线趋势 |
| 4h RSI14 | 36.55 | 判断是否过热/过弱 |
| 4h ATR14 | 1,468.74 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 62,006.00 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 74,843.82 | TP/压力参考 |
| 支撑位 | 62,006.00 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `62,006.00`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `62,130.01 - 63,034.12`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `60,893.01`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `74,469.60`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `77,448.38`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-14T20:00+00:00 | 65,727.61 | 65,884.01 | 63,320.00 | 64,150.00 | $574.7M | 1658069 |
| 2026-11-15T00:00+00:00 | 64,150.01 | 65,595.77 | 62,006.00 | 64,825.99 | $730.1M | 2646996 |
| 2026-11-15T04:00+00:00 | 64,826.00 | 65,169.23 | 63,777.00 | 64,012.60 | $212.9M | 1024711 |
| 2026-11-15T08:00+00:00 | 64,012.59 | 66,132.01 | 63,873.26 | 65,351.00 | $342.6M | 1271313 |
| 2026-11-15T12:00+00:00 | 65,351.00 | 65,800.75 | 64,456.01 | 64,748.30 | $209.2M | 1161818 |
| 2026-11-15T16:00+00:00 | 64,748.30 | 65,230.23 | 64,257.65 | 64,947.43 | $201.0M | 748221 |
| 2026-11-15T20:00+00:00 | 64,947.43 | 65,508.86 | 64,700.00 | 65,351.05 | $188.4M | 542426 |
| 2026-11-16T00:00+00:00 | 65,351.05 | 65,392.01 | 64,530.12 | 65,113.92 | $248.0M | 1008392 |
| 2026-11-16T04:00+00:00 | 65,113.93 | 65,190.00 | 64,294.11 | 64,995.12 | $197.6M | 665504 |
| 2026-11-16T08:00+00:00 | 64,995.13 | 64,995.28 | 64,128.00 | 64,448.32 | $204.4M | 682758 |

### 2. NEAR `NEARUSDT`

![NEARUSDT evidence chart](charts/51573481e48b_NEARUSDT.svg)

- 入选原因：涨幅较远，只等深回调；24h +0.60%，7d -10.29%，4h RSI 39.23，24h 成交额 $39.6M。
- 交易失效条件：跌破 2.82695 或 4h 收盘重新失守关键支撑。
- 主要风险：距离支撑偏远，不能追市价；日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/NEAR_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ANEARUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=NEAR)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=NEAR)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | NEARUSDT | 3.2010 | +0.60% | $39.6M | 0.00% | 0.00 pts | 2026-11-16T12:06:29+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | near | 3.1900 | +0.59% | $297.2M | 0.34% | 0.01 pts | 2026-11-16T12:05:53.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-16T12:06:29+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 3.2010 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +0.60% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -10.29% | 判断短线趋势是否延续 |
| 4h EMA20 | 3.2613 | 判断短期趋势支撑 |
| 4h EMA50 | 3.4479 | 判断中期趋势支撑 |
| 1d EMA20 | 3.7802 | 判断日线趋势 |
| 1d EMA50 | 3.9935 | 判断日线趋势 |
| 4h RSI14 | 39.23 | 判断是否过热/过弱 |
| 4h ATR14 | 0.12271 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 2.8700 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 3.8150 | TP/压力参考 |
| 支撑位 | 2.8700 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `2.8700`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `2.9924 - 3.1090`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `2.8270`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `3.7959`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `3.9478`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-14T20:00+00:00 | 3.0900 | 3.1050 | 2.8700 | 3.0300 | $36.1M | 179631 |
| 2026-11-15T00:00+00:00 | 3.0300 | 3.1690 | 2.9200 | 3.1350 | $26.3M | 122816 |
| 2026-11-15T04:00+00:00 | 3.1350 | 3.1580 | 3.0920 | 3.1190 | $9.4M | 45820 |
| 2026-11-15T08:00+00:00 | 3.1200 | 3.2110 | 3.0900 | 3.1710 | $13.2M | 49335 |
| 2026-11-15T12:00+00:00 | 3.1710 | 3.2130 | 3.1000 | 3.1350 | $8.0M | 44049 |
| 2026-11-15T16:00+00:00 | 3.1340 | 3.1900 | 3.1160 | 3.1720 | $4.4M | 25782 |
| 2026-11-15T20:00+00:00 | 3.1720 | 3.2420 | 3.1510 | 3.2160 | $6.5M | 33524 |
| 2026-11-16T00:00+00:00 | 3.2160 | 3.2270 | 3.1250 | 3.2040 | $6.5M | 34135 |
| 2026-11-16T04:00+00:00 | 3.2050 | 3.2140 | 3.1310 | 3.1900 | $6.6M | 30371 |
| 2026-11-16T08:00+00:00 | 3.1890 | 3.2250 | 3.1550 | 3.2010 | $7.7M | 29356 |

### 3. ETH `ETHUSDT`

![ETHUSDT evidence chart](charts/51573481e48b_ETHUSDT.svg)

- 入选原因：趋势中，等回调入场；24h -0.97%，7d -14.90%，4h RSI 39.16，24h 成交额 $502.7M。
- 交易失效条件：跌破 1685.4138 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | ETHUSDT | 1,806.14 | -0.97% | $502.7M | 0.00% | 0.00 pts | 2026-11-16T12:06:29+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ethereum | 1,801.79 | -0.92% | $10.23B | 0.24% | 0.05 pts | 2026-11-16T12:05:53.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-16T12:06:29+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1,806.14 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -0.97% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -14.90% | 判断短线趋势是否延续 |
| 4h EMA20 | 1,866.67 | 判断短期趋势支撑 |
| 4h EMA50 | 1,977.38 | 判断中期趋势支撑 |
| 1d EMA20 | 2,127.05 | 判断日线趋势 |
| 1d EMA50 | 2,278.66 | 判断日线趋势 |
| 4h RSI14 | 39.16 | 判断是否过热/过弱 |
| 4h ATR14 | 52.8107 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 1,711.08 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 2,109.09 | TP/压力参考 |
| 支撑位 | 1,711.08 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `1,711.08`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `1,750.69 - 1,792.94`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1,685.41`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `2,098.54`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `2,182.49`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-14T20:00+00:00 | 1,835.09 | 1,839.68 | 1,729.16 | 1,769.20 | $243.1M | 699778 |
| 2026-11-15T00:00+00:00 | 1,769.28 | 1,834.41 | 1,711.08 | 1,818.81 | $282.2M | 1362513 |
| 2026-11-15T04:00+00:00 | 1,818.86 | 1,823.56 | 1,773.13 | 1,782.25 | $99.7M | 504015 |
| 2026-11-15T08:00+00:00 | 1,782.23 | 1,845.18 | 1,777.45 | 1,823.69 | $131.3M | 666532 |
| 2026-11-15T12:00+00:00 | 1,823.70 | 1,841.28 | 1,794.43 | 1,810.73 | $104.0M | 444541 |
| 2026-11-15T16:00+00:00 | 1,810.73 | 1,830.75 | 1,803.05 | 1,824.37 | $107.2M | 398029 |
| 2026-11-15T20:00+00:00 | 1,824.37 | 1,842.85 | 1,814.00 | 1,835.35 | $84.7M | 336621 |
| 2026-11-16T00:00+00:00 | 1,835.35 | 1,838.77 | 1,803.63 | 1,827.77 | $75.8M | 511291 |
| 2026-11-16T04:00+00:00 | 1,827.78 | 1,831.00 | 1,804.89 | 1,821.50 | $63.2M | 329002 |
| 2026-11-16T08:00+00:00 | 1,821.51 | 1,821.62 | 1,791.41 | 1,806.14 | $70.8M | 388027 |

### 4. XRP `XRPUSDT`

![XRPUSDT evidence chart](charts/51573481e48b_XRPUSDT.svg)

- 入选原因：趋势中，等回调入场；24h -0.84%，7d -13.53%，4h RSI 42.40，24h 成交额 $101.5M。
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
| Binance | DATA_OK | CONFIRMED | no | XRPUSDT | 0.95600 | -0.84% | $101.5M | 0.00% | 0.00 pts | 2026-11-16T12:06:29+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ripple | 0.95307 | -0.86% | $1.55B | 0.31% | 0.02 pts | 2026-11-16T12:05:53.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-16T12:06:29+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.95600 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -0.84% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -13.53% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.98025 | 判断短期趋势支撑 |
| 4h EMA50 | 1.0380 | 判断中期趋势支撑 |
| 1d EMA20 | 1.1330 | 判断日线趋势 |
| 1d EMA50 | 1.2391 | 判断日线趋势 |
| 4h RSI14 | 42.40 | 判断是否过热/过弱 |
| 4h ATR14 | 0.02919 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.89300 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1.0849 | TP/压力参考 |
| 支撑位 | 0.89300 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.89300`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.92535 - 0.94870`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.87960`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1.0795`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1.1227`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-14T20:00+00:00 | 0.95350 | 0.95750 | 0.89300 | 0.91440 | $81.3M | 342179 |
| 2026-11-15T00:00+00:00 | 0.91440 | 0.96850 | 0.89920 | 0.96710 | $61.2M | 301930 |
| 2026-11-15T04:00+00:00 | 0.96720 | 0.97940 | 0.94310 | 0.94780 | $27.0M | 117173 |
| 2026-11-15T08:00+00:00 | 0.94770 | 0.97250 | 0.94570 | 0.96300 | $17.7M | 116828 |
| 2026-11-15T12:00+00:00 | 0.96310 | 0.97830 | 0.95250 | 0.95800 | $16.8M | 120196 |
| 2026-11-15T16:00+00:00 | 0.95790 | 0.96240 | 0.94520 | 0.96130 | $18.8M | 96952 |
| 2026-11-15T20:00+00:00 | 0.96130 | 0.97790 | 0.95500 | 0.97420 | $15.0M | 89329 |
| 2026-11-16T00:00+00:00 | 0.97410 | 0.97470 | 0.95570 | 0.96370 | $16.4M | 89133 |
| 2026-11-16T04:00+00:00 | 0.96360 | 0.96590 | 0.94960 | 0.96000 | $17.8M | 66771 |
| 2026-11-16T08:00+00:00 | 0.96000 | 0.96010 | 0.94240 | 0.95600 | $16.9M | 79547 |

### 5. DOGE `DOGEUSDT`

![DOGEUSDT evidence chart](charts/51573481e48b_DOGEUSDT.svg)

- 入选原因：趋势中，等回调入场；24h -0.39%，7d -15.79%，4h RSI 35.56，24h 成交额 $35.8M。
- 交易失效条件：跌破 0.05459855 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/DOGE_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ADOGEUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=DOGE)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=DOGE)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | DOGEUSDT | 0.05879 | -0.39% | $35.8M | 0.00% | 0.00 pts | 2026-11-16T12:06:29+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | dogecoin | 0.05866 | -0.44% | $479.0M | 0.22% | 0.05 pts | 2026-11-16T12:05:53.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-16T12:06:29+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.05879 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -0.39% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -15.79% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.06096 | 判断短期趋势支撑 |
| 4h EMA50 | 0.06477 | 判断中期趋势支撑 |
| 1d EMA20 | 0.06999 | 判断日线趋势 |
| 1d EMA50 | 0.07646 | 判断日线趋势 |
| 4h RSI14 | 35.56 | 判断是否过热/过弱 |
| 4h ATR14 | 0.0018692857 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.05543 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 0.06991 | TP/压力参考 |
| 支撑位 | 0.05543 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.05543`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.05683 - 0.05832`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.05460`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `0.06956`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `0.07234`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-14T20:00+00:00 | 0.05975 | 0.05999 | 0.05543 | 0.05737 | $33.4M | 238406 |
| 2026-11-15T00:00+00:00 | 0.05737 | 0.05917 | 0.05546 | 0.05886 | $16.6M | 200607 |
| 2026-11-15T04:00+00:00 | 0.05886 | 0.05903 | 0.05716 | 0.05757 | $7.2M | 66247 |
| 2026-11-15T08:00+00:00 | 0.05757 | 0.05943 | 0.05733 | 0.05905 | $9.9M | 96937 |
| 2026-11-15T12:00+00:00 | 0.05906 | 0.05965 | 0.05814 | 0.05855 | $6.7M | 83965 |
| 2026-11-15T16:00+00:00 | 0.05856 | 0.05911 | 0.05822 | 0.05904 | $4.1M | 71242 |
| 2026-11-15T20:00+00:00 | 0.05903 | 0.06012 | 0.05854 | 0.05987 | $10.4M | 59794 |
| 2026-11-16T00:00+00:00 | 0.05988 | 0.05990 | 0.05850 | 0.05910 | $5.7M | 73050 |
| 2026-11-16T04:00+00:00 | 0.05911 | 0.05926 | 0.05833 | 0.05900 | $4.8M | 50215 |
| 2026-11-16T08:00+00:00 | 0.05900 | 0.05912 | 0.05810 | 0.05879 | $4.4M | 48131 |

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
    "symbol": "BTCUSDT",
    "base_asset": "BTC",
    "price": 64448.32,
    "score": 1.9987273094508637,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 62130.012,
    "entry_high": 63034.118,
    "stop_loss": 60893.014,
    "take_profit_1": 74469.6009,
    "take_profit_2": 77448.384936,
    "risk_reward_1": 7.0379970172599915,
    "risk_reward_2": 8.8015814418866,
    "pct_24h": -1.525,
    "pct_3d": -6.872457168883583,
    "pct_7d": -13.977378597494393,
    "quote_volume_24h": 1246548198.7463694,
    "trades_24h": 4784927,
    "high_low_range_24h": 2.6084549650698508,
    "rsi_1h": 42.91692660893873,
    "rsi_4h": 36.547502996776956,
    "ema20_4h": 66536.78629793409,
    "ema50_4h": 69884.60710217414,
    "ema20_1d": 74007.20966107349,
    "ema50_1d": 77177.17022165329,
    "atr_4h": 1468.7399999999996,
    "macd_hist_4h": 165.9353194843286,
    "volume_ratio_24h": 0.7900213163454811,
    "support_level": 62006.0,
    "recent_low_4h_18": 62006.0,
    "recent_high_4h_36": 74843.82,
    "distance_to_support_pct": 3.938844627939231,
    "binance_trade_url": "https://www.binance.com/en/trade/BTC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BTC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BTC",
    "invalidation": "跌破 60893.014 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
        "price_usd": 64448.32,
        "pct_24h": -1.525,
        "volume_24h": 1246548198.7463694,
        "last_updated": null,
        "fetched_at_utc": "2026-11-16T12:06:29+00:00",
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
        "price_usd": 64280.0,
        "pct_24h": -1.50424,
        "volume_24h": 28730035108.0,
        "last_updated": "2026-11-16T12:05:53.000Z",
        "fetched_at_utc": "2026-11-16T12:06:29+00:00",
        "price_diff_pct": 0.26117050064299535,
        "pct_24h_diff": 0.02075999999999989,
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
        "fetched_at_utc": "2026-11-16T12:06:29+00:00",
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
    "symbol": "NEARUSDT",
    "base_asset": "NEAR",
    "price": 3.201,
    "score": -1.078074146063475,
    "setup": "涨幅较远，只等深回调",
    "verdict": "只等回调",
    "entry_low": 2.992385714285714,
    "entry_high": 3.108964285714286,
    "stop_loss": 2.82695,
    "take_profit_1": 3.795925,
    "take_profit_2": 3.947762,
    "risk_reward_1": 3.3310984467538276,
    "risk_reward_2": 4.00977539389876,
    "pct_24h": 0.599,
    "pct_3d": -9.345794392523366,
    "pct_7d": -10.285874439461884,
    "quote_volume_24h": 39574737.7277,
    "trades_24h": 196598,
    "high_low_range_24h": 4.580645161290309,
    "rsi_1h": 54.01234567901236,
    "rsi_4h": 39.22734026745915,
    "ema20_4h": 3.261276839548757,
    "ema50_4h": 3.447944174763543,
    "ema20_1d": 3.7802252977409347,
    "ema50_1d": 3.993548946840149,
    "atr_4h": 0.12271428571428578,
    "macd_hist_4h": 0.012364174272315911,
    "volume_ratio_24h": 0.44986994696961535,
    "support_level": 2.87,
    "recent_low_4h_18": 2.87,
    "recent_high_4h_36": 3.815,
    "distance_to_support_pct": 11.533101045296167,
    "binance_trade_url": "https://www.binance.com/en/trade/NEAR_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ANEARUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=NEAR",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=NEAR",
    "invalidation": "跌破 2.82695 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-10T12:00+00:00",
        "open": 3.612,
        "high": 3.765,
        "low": 3.498,
        "close": 3.561,
        "quote_volume": 33917002.1778,
        "trades": 125083
      },
      {
        "open_time_utc": "2026-11-10T16:00+00:00",
        "open": 3.561,
        "high": 3.618,
        "low": 3.471,
        "close": 3.577,
        "quote_volume": 21756300.2941,
        "trades": 79230
      },
      {
        "open_time_utc": "2026-11-10T20:00+00:00",
        "open": 3.578,
        "high": 3.612,
        "low": 3.53,
        "close": 3.587,
        "quote_volume": 6860248.6162,
        "trades": 33507
      },
      {
        "open_time_utc": "2026-11-11T00:00+00:00",
        "open": 3.586,
        "high": 3.724,
        "low": 3.584,
        "close": 3.69,
        "quote_volume": 14906475.5858,
        "trades": 51021
      },
      {
        "open_time_utc": "2026-11-11T04:00+00:00",
        "open": 3.69,
        "high": 3.698,
        "low": 3.577,
        "close": 3.629,
        "quote_volume": 7456950.5697,
        "trades": 34579
      },
      {
        "open_time_utc": "2026-11-11T08:00+00:00",
        "open": 3.63,
        "high": 3.792,
        "low": 3.563,
        "close": 3.787,
        "quote_volume": 16525851.7166,
        "trades": 61196
      },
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
        "provider_asset_id": "NEARUSDT",
        "provider_symbol": "NEARUSDT",
        "price_usd": 3.201,
        "pct_24h": 0.599,
        "volume_24h": 39574737.7277,
        "last_updated": null,
        "fetched_at_utc": "2026-11-16T12:06:29+00:00",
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
        "price_usd": 3.19,
        "pct_24h": 0.58682,
        "volume_24h": 297225919.0,
        "last_updated": "2026-11-16T12:05:53.000Z",
        "fetched_at_utc": "2026-11-16T12:06:29+00:00",
        "price_diff_pct": 0.3436426116838526,
        "pct_24h_diff": 0.012179999999999969,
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
        "fetched_at_utc": "2026-11-16T12:06:29+00:00",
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
    "symbol": "ETHUSDT",
    "base_asset": "ETH",
    "price": 1806.14,
    "score": -5.42095324685341,
    "setup": "趋势中，等回调入场",
    "verdict": "只观察",
    "entry_low": 1750.6887500000003,
    "entry_high": 1792.9373214285715,
    "stop_loss": 1685.4137999999998,
    "take_profit_1": 2098.54455,
    "take_profit_2": 2182.486332,
    "risk_reward_1": 3.7816482007570498,
    "risk_reward_2": 4.753205197830348,
    "pct_24h": -0.975,
    "pct_3d": -7.823663903972566,
    "pct_7d": -14.89704565801253,
    "quote_volume_24h": 502699455.125866,
    "trades_24h": 2401563,
    "high_low_range_24h": 2.8714811238074844,
    "rsi_1h": 44.80809983517786,
    "rsi_4h": 39.162173372044805,
    "ema20_4h": 1866.668759024128,
    "ema50_4h": 1977.3815961125306,
    "ema20_1d": 2127.0489609305314,
    "ema50_1d": 2278.6632990232224,
    "atr_4h": 52.81071428571425,
    "macd_hist_4h": 6.1646574841726505,
    "volume_ratio_24h": 0.7813025942139321,
    "support_level": 1711.08,
    "recent_low_4h_18": 1711.08,
    "recent_high_4h_36": 2109.09,
    "distance_to_support_pct": 5.555555555555558,
    "binance_trade_url": "https://www.binance.com/en/trade/ETH_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ETH",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ETH",
    "invalidation": "跌破 1685.4138 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-10T12:00+00:00",
        "open": 2094.57,
        "high": 2109.09,
        "low": 2006.0,
        "close": 2024.22,
        "quote_volume": 283199683.425678,
        "trades": 832883
      },
      {
        "open_time_utc": "2026-11-10T16:00+00:00",
        "open": 2024.21,
        "high": 2049.38,
        "low": 2009.58,
        "close": 2044.66,
        "quote_volume": 160567703.117647,
        "trades": 485666
      },
      {
        "open_time_utc": "2026-11-10T20:00+00:00",
        "open": 2044.67,
        "high": 2065.02,
        "low": 2039.7,
        "close": 2053.21,
        "quote_volume": 53857433.029378,
        "trades": 174332
      },
      {
        "open_time_utc": "2026-11-11T00:00+00:00",
        "open": 2053.22,
        "high": 2069.53,
        "low": 2043.57,
        "close": 2062.76,
        "quote_volume": 58549005.049903,
        "trades": 261327
      },
      {
        "open_time_utc": "2026-11-11T04:00+00:00",
        "open": 2062.77,
        "high": 2073.41,
        "low": 2052.14,
        "close": 2069.67,
        "quote_volume": 60777158.689143,
        "trades": 229917
      },
      {
        "open_time_utc": "2026-11-11T08:00+00:00",
        "open": 2069.67,
        "high": 2070.7,
        "low": 2047.79,
        "close": 2057.13,
        "quote_volume": 52600782.374698,
        "trades": 252305
      },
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
        "price_usd": 1806.14,
        "pct_24h": -0.975,
        "volume_24h": 502699455.125866,
        "last_updated": null,
        "fetched_at_utc": "2026-11-16T12:06:29+00:00",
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
        "price_usd": 1801.79,
        "pct_24h": -0.92462,
        "volume_24h": 10226583077.0,
        "last_updated": "2026-11-16T12:05:53.000Z",
        "fetched_at_utc": "2026-11-16T12:06:29+00:00",
        "price_diff_pct": 0.24084511721129792,
        "pct_24h_diff": 0.05037999999999998,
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
        "fetched_at_utc": "2026-11-16T12:06:29+00:00",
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
    "symbol": "XRPUSDT",
    "base_asset": "XRP",
    "price": 0.956,
    "score": -5.850293590161655,
    "setup": "趋势中，等回调入场",
    "verdict": "只观察",
    "entry_low": 0.9253549999999999,
    "entry_high": 0.9487035714285714,
    "stop_loss": 0.879605,
    "take_profit_1": 1.0794755,
    "take_profit_2": 1.12265452,
    "risk_reward_1": 2.4805918352115848,
    "risk_reward_2": 3.2325214319476587,
    "pct_24h": -0.843,
    "pct_3d": -6.256128652677006,
    "pct_7d": -13.531114327062221,
    "quote_volume_24h": 101541401.70072,
    "trades_24h": 539000,
    "high_low_range_24h": 3.8094227504244405,
    "rsi_1h": 45.172824791418364,
    "rsi_4h": 42.39753195240191,
    "ema20_4h": 0.9802529831481422,
    "ema50_4h": 1.0379993297080237,
    "ema20_1d": 1.1330441043540136,
    "ema50_1d": 1.2391451103743825,
    "atr_4h": 0.029185714285714277,
    "macd_hist_4h": 0.003662177896422713,
    "volume_ratio_24h": 0.6792916132688127,
    "support_level": 0.893,
    "recent_low_4h_18": 0.893,
    "recent_high_4h_36": 1.0849,
    "distance_to_support_pct": 7.054871220604686,
    "binance_trade_url": "https://www.binance.com/en/trade/XRP_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AXRPUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=XRP",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=XRP",
    "invalidation": "跌破 0.879605 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
        "price_usd": 0.956,
        "pct_24h": -0.843,
        "volume_24h": 101541401.70072,
        "last_updated": null,
        "fetched_at_utc": "2026-11-16T12:06:29+00:00",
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
        "price_usd": 0.953069,
        "pct_24h": -0.85827,
        "volume_24h": 1551256790.0,
        "last_updated": "2026-11-16T12:05:53.000Z",
        "fetched_at_utc": "2026-11-16T12:06:29+00:00",
        "price_diff_pct": 0.306589958158986,
        "pct_24h_diff": 0.015270000000000006,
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
        "fetched_at_utc": "2026-11-16T12:06:29+00:00",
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
    "symbol": "DOGEUSDT",
    "base_asset": "DOGE",
    "price": 0.05879,
    "score": -7.433469770146605,
    "setup": "趋势中，等回调入场",
    "verdict": "只观察",
    "entry_low": 0.05682725,
    "entry_high": 0.058322678571428574,
    "stop_loss": 0.05459855,
    "take_profit_1": 0.06956045,
    "take_profit_2": 0.072342868,
    "risk_reward_1": 4.026820383107182,
    "risk_reward_2": 4.961642532481551,
    "pct_24h": -0.39,
    "pct_3d": -10.03825554705433,
    "pct_7d": -15.785704053860472,
    "quote_volume_24h": 35809191.57189,
    "trades_24h": 384523,
    "high_low_range_24h": 3.4767641996557686,
    "rsi_1h": 47.93233082706769,
    "rsi_4h": 35.563909774436084,
    "ema20_4h": 0.06096296109388972,
    "ema50_4h": 0.06476724345813148,
    "ema20_1d": 0.06999096324389459,
    "ema50_1d": 0.07646461847369619,
    "atr_4h": 0.0018692857142857142,
    "macd_hist_4h": 0.0001264121947763099,
    "volume_ratio_24h": 0.8143289161805196,
    "support_level": 0.05543,
    "recent_low_4h_18": 0.05543,
    "recent_high_4h_36": 0.06991,
    "distance_to_support_pct": 6.061699440736068,
    "binance_trade_url": "https://www.binance.com/en/trade/DOGE_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ADOGEUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=DOGE",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=DOGE",
    "invalidation": "跌破 0.05459855 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-10T12:00+00:00",
        "open": 0.06944,
        "high": 0.06991,
        "low": 0.06671,
        "close": 0.06762,
        "quote_volume": 12984456.90561,
        "trades": 121697
      },
      {
        "open_time_utc": "2026-11-10T16:00+00:00",
        "open": 0.06762,
        "high": 0.06821,
        "low": 0.06659,
        "close": 0.06744,
        "quote_volume": 8905417.52583,
        "trades": 100455
      },
      {
        "open_time_utc": "2026-11-10T20:00+00:00",
        "open": 0.06744,
        "high": 0.06825,
        "low": 0.06722,
        "close": 0.06804,
        "quote_volume": 3153817.61932,
        "trades": 30537
      },
      {
        "open_time_utc": "2026-11-11T00:00+00:00",
        "open": 0.06805,
        "high": 0.06887,
        "low": 0.06794,
        "close": 0.06838,
        "quote_volume": 3458255.22369,
        "trades": 33283
      },
      {
        "open_time_utc": "2026-11-11T04:00+00:00",
        "open": 0.06838,
        "high": 0.0686,
        "low": 0.06742,
        "close": 0.06815,
        "quote_volume": 2812879.55364,
        "trades": 32062
      },
      {
        "open_time_utc": "2026-11-11T08:00+00:00",
        "open": 0.06816,
        "high": 0.06846,
        "low": 0.0676,
        "close": 0.06823,
        "quote_volume": 3086127.56638,
        "trades": 34927
      },
      {
        "open_time_utc": "2026-11-11T12:00+00:00",
        "open": 0.06824,
        "high": 0.06955,
        "low": 0.06782,
        "close": 0.06906,
        "quote_volume": 5351921.09437,
        "trades": 54009
      },
      {
        "open_time_utc": "2026-11-11T16:00+00:00",
        "open": 0.06906,
        "high": 0.06957,
        "low": 0.0683,
        "close": 0.06852,
        "quote_volume": 4241303.46766,
        "trades": 40121
      },
      {
        "open_time_utc": "2026-11-11T20:00+00:00",
        "open": 0.06853,
        "high": 0.06877,
        "low": 0.06638,
        "close": 0.06751,
        "quote_volume": 9723304.26873,
        "trades": 62480
      },
      {
        "open_time_utc": "2026-11-12T00:00+00:00",
        "open": 0.0675,
        "high": 0.06795,
        "low": 0.06702,
        "close": 0.06734,
        "quote_volume": 4232218.6027,
        "trades": 42271
      },
      {
        "open_time_utc": "2026-11-12T04:00+00:00",
        "open": 0.06735,
        "high": 0.06747,
        "low": 0.06658,
        "close": 0.06704,
        "quote_volume": 3327071.72684,
        "trades": 28803
      },
      {
        "open_time_utc": "2026-11-12T08:00+00:00",
        "open": 0.06704,
        "high": 0.06747,
        "low": 0.06612,
        "close": 0.06657,
        "quote_volume": 4345323.64643,
        "trades": 34418
      },
      {
        "open_time_utc": "2026-11-12T12:00+00:00",
        "open": 0.06657,
        "high": 0.06677,
        "low": 0.06452,
        "close": 0.06556,
        "quote_volume": 18879394.84127,
        "trades": 148198
      },
      {
        "open_time_utc": "2026-11-12T16:00+00:00",
        "open": 0.06555,
        "high": 0.06631,
        "low": 0.06544,
        "close": 0.06605,
        "quote_volume": 4710583.45807,
        "trades": 51352
      },
      {
        "open_time_utc": "2026-11-12T20:00+00:00",
        "open": 0.06605,
        "high": 0.06656,
        "low": 0.06575,
        "close": 0.06651,
        "quote_volume": 3623298.54836,
        "trades": 29783
      },
      {
        "open_time_utc": "2026-11-13T00:00+00:00",
        "open": 0.06651,
        "high": 0.0667,
        "low": 0.06301,
        "close": 0.06365,
        "quote_volume": 11431774.88023,
        "trades": 110693
      },
      {
        "open_time_utc": "2026-11-13T04:00+00:00",
        "open": 0.06364,
        "high": 0.06501,
        "low": 0.06309,
        "close": 0.06443,
        "quote_volume": 9848382.86551,
        "trades": 95357
      },
      {
        "open_time_utc": "2026-11-13T08:00+00:00",
        "open": 0.06443,
        "high": 0.06543,
        "low": 0.0642,
        "close": 0.06532,
        "quote_volume": 3933943.12433,
        "trades": 38611
      },
      {
        "open_time_utc": "2026-11-13T12:00+00:00",
        "open": 0.06532,
        "high": 0.06662,
        "low": 0.06429,
        "close": 0.06526,
        "quote_volume": 7499222.17192,
        "trades": 94535
      },
      {
        "open_time_utc": "2026-11-13T16:00+00:00",
        "open": 0.06525,
        "high": 0.06581,
        "low": 0.06461,
        "close": 0.06573,
        "quote_volume": 2766269.08994,
        "trades": 52232
      },
      {
        "open_time_utc": "2026-11-13T20:00+00:00",
        "open": 0.06573,
        "high": 0.06579,
        "low": 0.06382,
        "close": 0.06454,
        "quote_volume": 3281845.02981,
        "trades": 47663
      },
      {
        "open_time_utc": "2026-11-14T00:00+00:00",
        "open": 0.06454,
        "high": 0.06477,
        "low": 0.0621,
        "close": 0.06263,
        "quote_volume": 9212200.72561,
        "trades": 99636
      },
      {
        "open_time_utc": "2026-11-14T04:00+00:00",
        "open": 0.06264,
        "high": 0.06339,
        "low": 0.06228,
        "close": 0.06261,
        "quote_volume": 4652651.93498,
        "trades": 57737
      },
      {
        "open_time_utc": "2026-11-14T08:00+00:00",
        "open": 0.06261,
        "high": 0.06332,
        "low": 0.06243,
        "close": 0.06305,
        "quote_volume": 3248612.56371,
        "trades": 37120
      },
      {
        "open_time_utc": "2026-11-14T12:00+00:00",
        "open": 0.06305,
        "high": 0.06326,
        "low": 0.06036,
        "close": 0.06112,
        "quote_volume": 15677114.43367,
        "trades": 135574
      },
      {
        "open_time_utc": "2026-11-14T16:00+00:00",
        "open": 0.06112,
        "high": 0.06113,
        "low": 0.05943,
        "close": 0.05974,
        "quote_volume": 12411135.81983,
        "trades": 139557
      },
      {
        "open_time_utc": "2026-11-14T20:00+00:00",
        "open": 0.05975,
        "high": 0.05999,
        "low": 0.05543,
        "close": 0.05737,
        "quote_volume": 33402812.84196,
        "trades": 238406
      },
      {
        "open_time_utc": "2026-11-15T00:00+00:00",
        "open": 0.05737,
        "high": 0.05917,
        "low": 0.05546,
        "close": 0.05886,
        "quote_volume": 16572291.43777,
        "trades": 200607
      },
      {
        "open_time_utc": "2026-11-15T04:00+00:00",
        "open": 0.05886,
        "high": 0.05903,
        "low": 0.05716,
        "close": 0.05757,
        "quote_volume": 7208850.02407,
        "trades": 66247
      },
      {
        "open_time_utc": "2026-11-15T08:00+00:00",
        "open": 0.05757,
        "high": 0.05943,
        "low": 0.05733,
        "close": 0.05905,
        "quote_volume": 9910930.47621,
        "trades": 96937
      },
      {
        "open_time_utc": "2026-11-15T12:00+00:00",
        "open": 0.05906,
        "high": 0.05965,
        "low": 0.05814,
        "close": 0.05855,
        "quote_volume": 6685290.49887,
        "trades": 83965
      },
      {
        "open_time_utc": "2026-11-15T16:00+00:00",
        "open": 0.05856,
        "high": 0.05911,
        "low": 0.05822,
        "close": 0.05904,
        "quote_volume": 4088460.01013,
        "trades": 71242
      },
      {
        "open_time_utc": "2026-11-15T20:00+00:00",
        "open": 0.05903,
        "high": 0.06012,
        "low": 0.05854,
        "close": 0.05987,
        "quote_volume": 10364557.06464,
        "trades": 59794
      },
      {
        "open_time_utc": "2026-11-16T00:00+00:00",
        "open": 0.05988,
        "high": 0.0599,
        "low": 0.0585,
        "close": 0.0591,
        "quote_volume": 5743711.83726,
        "trades": 73050
      },
      {
        "open_time_utc": "2026-11-16T04:00+00:00",
        "open": 0.05911,
        "high": 0.05926,
        "low": 0.05833,
        "close": 0.059,
        "quote_volume": 4803804.04994,
        "trades": 50215
      },
      {
        "open_time_utc": "2026-11-16T08:00+00:00",
        "open": 0.059,
        "high": 0.05912,
        "low": 0.0581,
        "close": 0.05879,
        "quote_volume": 4374948.54106,
        "trades": 48131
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
        "provider_asset_id": "DOGEUSDT",
        "provider_symbol": "DOGEUSDT",
        "price_usd": 0.05879,
        "pct_24h": -0.39,
        "volume_24h": 35809191.57189,
        "last_updated": null,
        "fetched_at_utc": "2026-11-16T12:06:29+00:00",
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
        "price_usd": 0.058663,
        "pct_24h": -0.43716,
        "volume_24h": 479019265.0,
        "last_updated": "2026-11-16T12:05:53.000Z",
        "fetched_at_utc": "2026-11-16T12:06:29+00:00",
        "price_diff_pct": 0.21602313318591954,
        "pct_24h_diff": 0.04715999999999998,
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
        "fetched_at_utc": "2026-11-16T12:06:29+00:00",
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
