---
created: 2026-12-03 20:06:08 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: 75b20e6e0942
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-12-03 20:06:08 CST
- Run ID：`20261203_120502_f88b96ef`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：75b20e6e0942
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-12-03T12:05:06.333000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-2.5194014821195765; ETH 7d=-2.687501846217466.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- DOGEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=dogecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=solana&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ENAUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethena&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- UNIUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=uniswap&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- PEPEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=pepe&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `NEAR` | `REJECT` | 回踩支撑/4h EMA 附近 | 3.0895 - 3.1163 | 2.8565 | 3.5957 | 3.8421 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 2 | `XRP` | `REJECT` | 回踩支撑/4h EMA 附近 | 0.87134 - 0.87281 | 0.85282 | 0.97291 | 1.0118 或跌破 4h 关键支撑 | 5.24-7.26 | 只观察 |
| 3 | `ZEC` | `REJECT` | 回踩支撑/4h EMA 附近 | 695.79 - 704.15 | 661.70 | 879.06 | 914.23 或跌破 4h 关键支撑 | 4.68-5.60 | 只观察 |
| 4 | `DOGE` | `REJECT` | 回踩支撑/4h EMA 附近 | 0.05361 - 0.05415 | 0.05240 | 0.06053 | 0.06295 或跌破 4h 关键支撑 | 4.49-6.12 | 只观察 |
| 5 | `ETH` | `REJECT` | 回踩支撑/4h EMA 附近 | 1,508.88 - 1,526.43 | 1,474.69 | 1,719.95 | 1,788.74 或跌破 4h 关键支撑 | 4.71-6.31 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `NEAR` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.23% | 0.61 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `XRP` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.09% | 0.12 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `ZEC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.13% | 0.35 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `DOGE` | DEGRADED (DATA_WARNING) | UNCONFIRMED | n/a | n/a | EXTERNAL_PROVIDER_RATE_LIMITED, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=dogecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `ETH` | DEGRADED (DATA_WARNING) | UNCONFIRMED | n/a | n/a | EXTERNAL_PROVIDER_RATE_LIMITED, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. NEAR `NEARUSDT`

![NEARUSDT evidence chart](charts/75b20e6e0942_NEARUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -1.44%，7d +0.71%，4h RSI 31.50，24h 成交额 $170.2M。
- 交易失效条件：跌破 2.8565 或 4h 收盘重新失守关键支撑。
- 主要风险：成交量突增，可能是事件驱动；日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/NEAR_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ANEARUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=NEAR)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=NEAR)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | NEARUSDT | 3.1070 | -1.44% | $170.2M | 0.00% | 0.00 pts | 2026-12-03T12:05:25+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | near | 3.1000 | -0.83% | $1.08B | 0.23% | 0.61 pts | 2026-12-03T12:04:55.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-12-03T12:05:25+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 3.1070 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -1.44% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +0.71% | 判断短线趋势是否延续 |
| 4h EMA20 | 3.1259 | 判断短期趋势支撑 |
| 4h EMA50 | 3.0833 | 判断中期趋势支撑 |
| 1d EMA20 | 3.1926 | 判断日线趋势 |
| 1d EMA50 | 3.5344 | 判断日线趋势 |
| 4h RSI14 | 31.50 | 判断是否过热/过弱 |
| 4h ATR14 | 0.13479 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 2.9000 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 3.4330 | TP/压力参考 |
| 支撑位 | 3.0833 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `3.0833`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `3.0895 - 3.1163`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `2.8565`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `3.5957`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `3.8421`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-12-01T20:00+00:00 | 3.2700 | 3.2980 | 3.1440 | 3.1500 | $10.4M | 39457 |
| 2026-12-02T00:00+00:00 | 3.1500 | 3.1570 | 3.0780 | 3.1040 | $9.6M | 47576 |
| 2026-12-02T04:00+00:00 | 3.1040 | 3.1510 | 3.0870 | 3.1150 | $7.4M | 30720 |
| 2026-12-02T08:00+00:00 | 3.1160 | 3.1580 | 3.0580 | 3.1280 | $10.4M | 40416 |
| 2026-12-02T12:00+00:00 | 3.1270 | 3.1490 | 3.0750 | 3.1190 | $8.0M | 37207 |
| 2026-12-02T16:00+00:00 | 3.1190 | 3.1450 | 3.0810 | 3.1200 | $4.0M | 22252 |
| 2026-12-02T20:00+00:00 | 3.1200 | 3.4330 | 3.1200 | 3.1450 | $50.6M | 178214 |
| 2026-12-03T00:00+00:00 | 3.1460 | 3.2560 | 3.1250 | 3.2510 | $15.3M | 72159 |
| 2026-12-03T04:00+00:00 | 3.2520 | 3.3100 | 2.9970 | 3.1360 | $47.2M | 173653 |
| 2026-12-03T08:00+00:00 | 3.1360 | 3.1840 | 3.0090 | 3.1070 | $44.2M | 227806 |

### 2. XRP `XRPUSDT`

![XRPUSDT evidence chart](charts/75b20e6e0942_XRPUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -7.75%，7d -8.52%，4h RSI 10.47，24h 成交额 $153.0M。
- 交易失效条件：跌破 0.85282061 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | XRPUSDT | 0.87020 | -7.75% | $153.0M | 0.00% | 0.00 pts | 2026-12-03T12:05:25+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ripple | 0.86943 | -7.63% | $1.95B | 0.09% | 0.12 pts | 2026-12-03T12:04:55.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-12-03T12:05:25+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.87020 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -7.75% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -8.52% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.93139 | 判断短期趋势支撑 |
| 4h EMA50 | 0.93905 | 判断中期趋势支撑 |
| 1d EMA20 | 0.97577 | 判断日线趋势 |
| 1d EMA50 | 1.0923 | 判断日线趋势 |
| 4h RSI14 | 10.47 | 判断是否过热/过弱 |
| 4h ATR14 | 0.01674 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.86960 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 0.97780 | TP/压力参考 |
| 支撑位 | 0.86960 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.86960`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.87134 - 0.87281`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.85282`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `0.97291`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1.0118`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-12-01T20:00+00:00 | 0.95820 | 0.96210 | 0.94260 | 0.94740 | $8.3M | 35991 |
| 2026-12-02T00:00+00:00 | 0.94740 | 0.94970 | 0.94070 | 0.94610 | $8.0M | 34487 |
| 2026-12-02T04:00+00:00 | 0.94610 | 0.95130 | 0.94360 | 0.94630 | $4.6M | 26421 |
| 2026-12-02T08:00+00:00 | 0.94620 | 0.95740 | 0.93720 | 0.94250 | $11.2M | 49932 |
| 2026-12-02T12:00+00:00 | 0.94250 | 0.94440 | 0.93250 | 0.93610 | $12.2M | 58828 |
| 2026-12-02T16:00+00:00 | 0.93600 | 0.94370 | 0.93270 | 0.94100 | $7.0M | 34259 |
| 2026-12-02T20:00+00:00 | 0.94110 | 0.94370 | 0.92410 | 0.92730 | $12.6M | 49711 |
| 2026-12-03T00:00+00:00 | 0.92730 | 0.93490 | 0.92670 | 0.93090 | $12.3M | 52382 |
| 2026-12-03T04:00+00:00 | 0.93090 | 0.93260 | 0.89160 | 0.89950 | $41.9M | 167726 |
| 2026-12-03T08:00+00:00 | 0.89950 | 0.90610 | 0.86960 | 0.87020 | $65.4M | 217541 |

### 3. ZEC `ZECUSDT`

![ZECUSDT evidence chart](charts/75b20e6e0942_ZECUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -13.49%，7d -3.68%，4h RSI 18.54，24h 成交额 $208.6M。
- 交易失效条件：跌破 661.70121 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/ZEC_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=ZEC)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=ZEC)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | ZECUSDT | 702.04 | -13.49% | $208.6M | 0.00% | 0.00 pts | 2026-12-03T12:05:25+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | zcash | 701.11 | -13.14% | $927.2M | 0.13% | 0.35 pts | 2026-12-03T12:04:55.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-12-03T12:05:25+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 702.04 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -13.49% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -3.68% | 判断短线趋势是否延续 |
| 4h EMA20 | 778.36 | 判断短期趋势支撑 |
| 4h EMA50 | 778.89 | 判断中期趋势支撑 |
| 1d EMA20 | 844.11 | 判断日线趋势 |
| 1d EMA50 | 978.72 | 判断日线趋势 |
| 4h RSI14 | 18.54 | 判断是否过热/过弱 |
| 4h ATR14 | 33.2750 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 694.40 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 883.48 | TP/压力参考 |
| 支撑位 | 694.40 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `694.40`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `695.79 - 704.15`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `661.70`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `879.06`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `914.23`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-12-01T20:00+00:00 | 865.67 | 874.78 | 822.32 | 826.75 | $20.4M | 92872 |
| 2026-12-02T00:00+00:00 | 826.84 | 830.13 | 789.51 | 797.19 | $23.0M | 92467 |
| 2026-12-02T04:00+00:00 | 797.17 | 808.94 | 793.81 | 804.01 | $13.0M | 78492 |
| 2026-12-02T08:00+00:00 | 803.96 | 816.61 | 794.36 | 808.10 | $15.0M | 75215 |
| 2026-12-02T12:00+00:00 | 808.11 | 811.60 | 781.27 | 791.81 | $18.9M | 87277 |
| 2026-12-02T16:00+00:00 | 791.69 | 798.89 | 776.65 | 790.75 | $14.1M | 65167 |
| 2026-12-02T20:00+00:00 | 790.76 | 799.90 | 766.71 | 770.52 | $16.9M | 66805 |
| 2026-12-03T00:00+00:00 | 770.55 | 784.65 | 768.00 | 779.86 | $12.1M | 56367 |
| 2026-12-03T04:00+00:00 | 779.87 | 784.10 | 703.70 | 720.72 | $88.1M | 343910 |
| 2026-12-03T08:00+00:00 | 720.60 | 736.60 | 694.40 | 702.04 | $58.3M | 214688 |

### 4. DOGE `DOGEUSDT`

![DOGEUSDT evidence chart](charts/75b20e6e0942_DOGEUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -8.92%，7d -4.95%，4h RSI 12.75，24h 成交额 $40.7M。
- 交易失效条件：跌破 0.052398449 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=dogecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/DOGE_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ADOGEUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=DOGE)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=DOGE)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | DOGEUSDT | 0.05399 | -8.92% | $40.7M | 0.00% | 0.00 pts | 2026-12-03T12:05:25+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-12-03T12:05:25+00:00 | EXTERNAL_PROVIDER_RATE_LIMITED | Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=dogecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429 |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-12-03T12:05:25+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.05399 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -8.92% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -4.95% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.05781 | 判断短期趋势支撑 |
| 4h EMA50 | 0.05766 | 判断中期趋势支撑 |
| 1d EMA20 | 0.05966 | 判断日线趋势 |
| 1d EMA50 | 0.06698 | 判断日线趋势 |
| 4h RSI14 | 12.75 | 判断是否过热/过弱 |
| 4h ATR14 | 0.0012878571 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.05350 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 0.06083 | TP/压力参考 |
| 支撑位 | 0.05350 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.05350`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.05361 - 0.05415`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.05240`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `0.06053`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `0.06295`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-12-01T20:00+00:00 | 0.05927 | 0.05943 | 0.05810 | 0.05873 | $2.8M | 30735 |
| 2026-12-02T00:00+00:00 | 0.05874 | 0.05915 | 0.05839 | 0.05896 | $3.5M | 28471 |
| 2026-12-02T04:00+00:00 | 0.05895 | 0.05969 | 0.05895 | 0.05948 | $3.2M | 25231 |
| 2026-12-02T08:00+00:00 | 0.05949 | 0.06035 | 0.05880 | 0.05916 | $3.7M | 34138 |
| 2026-12-02T12:00+00:00 | 0.05916 | 0.05953 | 0.05840 | 0.05885 | $4.1M | 40253 |
| 2026-12-02T16:00+00:00 | 0.05886 | 0.05936 | 0.05846 | 0.05893 | $2.6M | 29022 |
| 2026-12-02T20:00+00:00 | 0.05892 | 0.05913 | 0.05747 | 0.05778 | $2.8M | 37306 |
| 2026-12-03T00:00+00:00 | 0.05779 | 0.05830 | 0.05768 | 0.05801 | $1.9M | 21052 |
| 2026-12-03T04:00+00:00 | 0.05801 | 0.05808 | 0.05538 | 0.05565 | $12.1M | 104070 |
| 2026-12-03T08:00+00:00 | 0.05565 | 0.05622 | 0.05350 | 0.05399 | $17.0M | 124052 |

### 5. ETH `ETHUSDT`

![ETHUSDT evidence chart](charts/75b20e6e0942_ETHUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -9.51%，7d -10.82%，4h RSI 17.54，24h 成交额 $992.0M。
- 交易失效条件：跌破 1474.6888 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | ETHUSDT | 1,521.86 | -9.51% | $992.0M | 0.00% | 0.00 pts | 2026-12-03T12:05:25+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-12-03T12:05:25+00:00 | EXTERNAL_PROVIDER_RATE_LIMITED | Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429 |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-12-03T12:05:25+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1,521.86 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -9.51% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -10.82% | 判断短线趋势是否延续 |
| 4h EMA20 | 1,648.69 | 判断短期趋势支撑 |
| 4h EMA50 | 1,671.19 | 判断中期趋势支撑 |
| 1d EMA20 | 1,763.57 | 判断日线趋势 |
| 1d EMA50 | 1,989.35 | 判断日线趋势 |
| 4h RSI14 | 17.54 | 判断是否过热/过弱 |
| 4h ATR14 | 37.3607 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 1,505.87 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1,728.59 | TP/压力参考 |
| 支撑位 | 1,505.87 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `1,505.87`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `1,508.88 - 1,526.43`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1,474.69`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1,719.95`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1,788.74`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-12-01T20:00+00:00 | 1,689.44 | 1,690.84 | 1,650.00 | 1,663.52 | $81.3M | 339360 |
| 2026-12-02T00:00+00:00 | 1,663.52 | 1,672.19 | 1,654.13 | 1,665.01 | $62.8M | 362991 |
| 2026-12-02T04:00+00:00 | 1,665.01 | 1,680.50 | 1,662.15 | 1,677.43 | $46.9M | 253813 |
| 2026-12-02T08:00+00:00 | 1,677.43 | 1,698.48 | 1,663.46 | 1,681.70 | $70.9M | 396711 |
| 2026-12-02T12:00+00:00 | 1,681.70 | 1,687.31 | 1,656.22 | 1,667.83 | $100.4M | 514351 |
| 2026-12-02T16:00+00:00 | 1,667.83 | 1,684.40 | 1,662.26 | 1,677.83 | $70.0M | 382185 |
| 2026-12-02T20:00+00:00 | 1,677.82 | 1,681.10 | 1,637.38 | 1,647.16 | $81.4M | 381860 |
| 2026-12-03T00:00+00:00 | 1,647.16 | 1,670.97 | 1,646.73 | 1,663.63 | $47.5M | 306136 |
| 2026-12-03T04:00+00:00 | 1,663.63 | 1,666.57 | 1,567.66 | 1,577.72 | $304.9M | 1339467 |
| 2026-12-03T08:00+00:00 | 1,577.71 | 1,586.14 | 1,505.87 | 1,521.86 | $384.1M | 1394012 |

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
    "price": 3.107,
    "score": 9.15757585163189,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 3.089469805688945,
    "entry_high": 3.1163209999999997,
    "stop_loss": 2.8565,
    "take_profit_1": 3.595686208533418,
    "take_profit_2": 3.8420816113778904,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": -1.437,
    "pct_3d": 3.739565943238743,
    "pct_7d": 0.7131280388978922,
    "quote_volume_24h": 170221439.5169,
    "trades_24h": 714468,
    "high_low_range_24h": 14.547881214547886,
    "rsi_1h": 37.84615384615385,
    "rsi_4h": 31.49741824440619,
    "ema20_4h": 3.1259051128470308,
    "ema50_4h": 3.0833031992903646,
    "ema20_1d": 3.192575120873821,
    "ema50_1d": 3.5344112645528036,
    "atr_4h": 0.1347857142857143,
    "macd_hist_4h": -0.007729711175441009,
    "volume_ratio_24h": 3.2901658318288987,
    "support_level": 3.0833031992903646,
    "recent_low_4h_18": 2.9,
    "recent_high_4h_36": 3.433,
    "distance_to_support_pct": 0.7685523990987875,
    "binance_trade_url": "https://www.binance.com/en/trade/NEAR_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ANEARUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=NEAR",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=NEAR",
    "invalidation": "跌破 2.8565 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-12-02T12:00+00:00",
        "open": 3.127,
        "high": 3.149,
        "low": 3.075,
        "close": 3.119,
        "quote_volume": 8034073.3484,
        "trades": 37207
      },
      {
        "open_time_utc": "2026-12-02T16:00+00:00",
        "open": 3.119,
        "high": 3.145,
        "low": 3.081,
        "close": 3.12,
        "quote_volume": 3970968.8943,
        "trades": 22252
      },
      {
        "open_time_utc": "2026-12-02T20:00+00:00",
        "open": 3.12,
        "high": 3.433,
        "low": 3.12,
        "close": 3.145,
        "quote_volume": 50555144.875,
        "trades": 178214
      },
      {
        "open_time_utc": "2026-12-03T00:00+00:00",
        "open": 3.146,
        "high": 3.256,
        "low": 3.125,
        "close": 3.251,
        "quote_volume": 15324049.4372,
        "trades": 72159
      },
      {
        "open_time_utc": "2026-12-03T04:00+00:00",
        "open": 3.252,
        "high": 3.31,
        "low": 2.997,
        "close": 3.136,
        "quote_volume": 47156168.5942,
        "trades": 173653
      },
      {
        "open_time_utc": "2026-12-03T08:00+00:00",
        "open": 3.136,
        "high": 3.184,
        "low": 3.009,
        "close": 3.107,
        "quote_volume": 44175647.6027,
        "trades": 227806
      }
    ],
    "risks": [
      "成交量突增，可能是事件驱动",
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
        "price_usd": 3.107,
        "pct_24h": -1.437,
        "volume_24h": 170221439.5169,
        "last_updated": null,
        "fetched_at_utc": "2026-12-03T12:05:25+00:00",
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
        "price_usd": 3.1,
        "pct_24h": -0.82972,
        "volume_24h": 1077070261.0,
        "last_updated": "2026-12-03T12:04:55.000Z",
        "fetched_at_utc": "2026-12-03T12:05:25+00:00",
        "price_diff_pct": 0.22529771483746755,
        "pct_24h_diff": 0.60728,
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
        "fetched_at_utc": "2026-12-03T12:05:25+00:00",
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
    "symbol": "XRPUSDT",
    "base_asset": "XRP",
    "price": 0.8702,
    "score": -5.1590938604384,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 0.8713392000000001,
    "entry_high": 0.8728105999999999,
    "stop_loss": 0.8528206142857143,
    "take_profit_1": 0.972911,
    "take_profit_2": 1.01182744,
    "risk_reward_1": 5.23707300786468,
    "risk_reward_2": 7.2582562694762025,
    "pct_24h": -7.746,
    "pct_3d": -7.6710875331565065,
    "pct_7d": -8.515559293523978,
    "quote_volume_24h": 152971493.63514,
    "trades_24h": 586791,
    "high_low_range_24h": 8.826918644849036,
    "rsi_1h": 11.13801452784503,
    "rsi_4h": 10.473588342440607,
    "ema20_4h": 0.9313936079055779,
    "ema50_4h": 0.9390478506162667,
    "ema20_1d": 0.9757708127733214,
    "ema50_1d": 1.0923438157709024,
    "atr_4h": 0.016742857142857146,
    "macd_hist_4h": -0.007126748487990024,
    "volume_ratio_24h": 2.1995818714482076,
    "support_level": 0.8696,
    "recent_low_4h_18": 0.8696,
    "recent_high_4h_36": 0.9778,
    "distance_to_support_pct": 0.06899724011038,
    "binance_trade_url": "https://www.binance.com/en/trade/XRP_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AXRPUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=XRP",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=XRP",
    "invalidation": "跌破 0.85282061 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-27T12:00+00:00",
        "open": 0.976,
        "high": 0.9778,
        "low": 0.9312,
        "close": 0.9525,
        "quote_volume": 34837787.66959,
        "trades": 180634
      },
      {
        "open_time_utc": "2026-11-27T16:00+00:00",
        "open": 0.9524,
        "high": 0.9543,
        "low": 0.9404,
        "close": 0.9511,
        "quote_volume": 13612277.5699,
        "trades": 59784
      },
      {
        "open_time_utc": "2026-11-27T20:00+00:00",
        "open": 0.9511,
        "high": 0.9513,
        "low": 0.9417,
        "close": 0.9489,
        "quote_volume": 8280000.8137,
        "trades": 33564
      },
      {
        "open_time_utc": "2026-11-28T00:00+00:00",
        "open": 0.9489,
        "high": 0.9558,
        "low": 0.9467,
        "close": 0.9502,
        "quote_volume": 9623925.04494,
        "trades": 26222
      },
      {
        "open_time_utc": "2026-11-28T04:00+00:00",
        "open": 0.9503,
        "high": 0.9526,
        "low": 0.9391,
        "close": 0.9451,
        "quote_volume": 9885089.46811,
        "trades": 46459
      },
      {
        "open_time_utc": "2026-11-28T08:00+00:00",
        "open": 0.945,
        "high": 0.9455,
        "low": 0.9356,
        "close": 0.9398,
        "quote_volume": 5986290.69707,
        "trades": 29063
      },
      {
        "open_time_utc": "2026-11-28T12:00+00:00",
        "open": 0.9398,
        "high": 0.9437,
        "low": 0.9328,
        "close": 0.9421,
        "quote_volume": 6776859.09753,
        "trades": 35003
      },
      {
        "open_time_utc": "2026-11-28T16:00+00:00",
        "open": 0.942,
        "high": 0.9427,
        "low": 0.9348,
        "close": 0.9382,
        "quote_volume": 3848361.66982,
        "trades": 21348
      },
      {
        "open_time_utc": "2026-11-28T20:00+00:00",
        "open": 0.9382,
        "high": 0.9437,
        "low": 0.9333,
        "close": 0.94,
        "quote_volume": 6575205.8684,
        "trades": 25953
      },
      {
        "open_time_utc": "2026-11-29T00:00+00:00",
        "open": 0.94,
        "high": 0.9414,
        "low": 0.9346,
        "close": 0.9352,
        "quote_volume": 4467602.73938,
        "trades": 18227
      },
      {
        "open_time_utc": "2026-11-29T04:00+00:00",
        "open": 0.9352,
        "high": 0.9368,
        "low": 0.9302,
        "close": 0.9314,
        "quote_volume": 7002115.82943,
        "trades": 25771
      },
      {
        "open_time_utc": "2026-11-29T08:00+00:00",
        "open": 0.9314,
        "high": 0.9314,
        "low": 0.9148,
        "close": 0.927,
        "quote_volume": 16375666.27227,
        "trades": 61051
      },
      {
        "open_time_utc": "2026-11-29T12:00+00:00",
        "open": 0.9269,
        "high": 0.949,
        "low": 0.9213,
        "close": 0.9456,
        "quote_volume": 14080033.22614,
        "trades": 67098
      },
      {
        "open_time_utc": "2026-11-29T16:00+00:00",
        "open": 0.9456,
        "high": 0.9558,
        "low": 0.9423,
        "close": 0.9485,
        "quote_volume": 9580938.76874,
        "trades": 45845
      },
      {
        "open_time_utc": "2026-11-29T20:00+00:00",
        "open": 0.9486,
        "high": 0.9494,
        "low": 0.9215,
        "close": 0.9395,
        "quote_volume": 13736744.80994,
        "trades": 70330
      },
      {
        "open_time_utc": "2026-11-30T00:00+00:00",
        "open": 0.9394,
        "high": 0.9502,
        "low": 0.9302,
        "close": 0.9442,
        "quote_volume": 12657319.55853,
        "trades": 56558
      },
      {
        "open_time_utc": "2026-11-30T04:00+00:00",
        "open": 0.9443,
        "high": 0.9489,
        "low": 0.9394,
        "close": 0.9441,
        "quote_volume": 11188637.34884,
        "trades": 35301
      },
      {
        "open_time_utc": "2026-11-30T08:00+00:00",
        "open": 0.944,
        "high": 0.9468,
        "low": 0.9333,
        "close": 0.9367,
        "quote_volume": 8798856.92491,
        "trades": 39326
      },
      {
        "open_time_utc": "2026-11-30T12:00+00:00",
        "open": 0.9366,
        "high": 0.9461,
        "low": 0.9239,
        "close": 0.9276,
        "quote_volume": 11356707.11024,
        "trades": 68677
      },
      {
        "open_time_utc": "2026-11-30T16:00+00:00",
        "open": 0.9275,
        "high": 0.9354,
        "low": 0.923,
        "close": 0.9242,
        "quote_volume": 11179863.53815,
        "trades": 61795
      },
      {
        "open_time_utc": "2026-11-30T20:00+00:00",
        "open": 0.9243,
        "high": 0.9475,
        "low": 0.9222,
        "close": 0.943,
        "quote_volume": 16627126.79682,
        "trades": 62190
      },
      {
        "open_time_utc": "2026-12-01T00:00+00:00",
        "open": 0.9431,
        "high": 0.9591,
        "low": 0.9351,
        "close": 0.957,
        "quote_volume": 16999269.19154,
        "trades": 93237
      },
      {
        "open_time_utc": "2026-12-01T04:00+00:00",
        "open": 0.957,
        "high": 0.9574,
        "low": 0.949,
        "close": 0.9553,
        "quote_volume": 10359483.87419,
        "trades": 66802
      },
      {
        "open_time_utc": "2026-12-01T08:00+00:00",
        "open": 0.9553,
        "high": 0.9642,
        "low": 0.9507,
        "close": 0.9562,
        "quote_volume": 11196430.60937,
        "trades": 47790
      },
      {
        "open_time_utc": "2026-12-01T12:00+00:00",
        "open": 0.9561,
        "high": 0.96,
        "low": 0.944,
        "close": 0.9568,
        "quote_volume": 14281626.47348,
        "trades": 79596
      },
      {
        "open_time_utc": "2026-12-01T16:00+00:00",
        "open": 0.9567,
        "high": 0.9617,
        "low": 0.9498,
        "close": 0.9581,
        "quote_volume": 8703625.14622,
        "trades": 43014
      },
      {
        "open_time_utc": "2026-12-01T20:00+00:00",
        "open": 0.9582,
        "high": 0.9621,
        "low": 0.9426,
        "close": 0.9474,
        "quote_volume": 8345839.19366,
        "trades": 35991
      },
      {
        "open_time_utc": "2026-12-02T00:00+00:00",
        "open": 0.9474,
        "high": 0.9497,
        "low": 0.9407,
        "close": 0.9461,
        "quote_volume": 7959349.1359,
        "trades": 34487
      },
      {
        "open_time_utc": "2026-12-02T04:00+00:00",
        "open": 0.9461,
        "high": 0.9513,
        "low": 0.9436,
        "close": 0.9463,
        "quote_volume": 4614903.05111,
        "trades": 26421
      },
      {
        "open_time_utc": "2026-12-02T08:00+00:00",
        "open": 0.9462,
        "high": 0.9574,
        "low": 0.9372,
        "close": 0.9425,
        "quote_volume": 11166336.561,
        "trades": 49932
      },
      {
        "open_time_utc": "2026-12-02T12:00+00:00",
        "open": 0.9425,
        "high": 0.9444,
        "low": 0.9325,
        "close": 0.9361,
        "quote_volume": 12246663.31653,
        "trades": 58828
      },
      {
        "open_time_utc": "2026-12-02T16:00+00:00",
        "open": 0.936,
        "high": 0.9437,
        "low": 0.9327,
        "close": 0.941,
        "quote_volume": 7015509.89214,
        "trades": 34259
      },
      {
        "open_time_utc": "2026-12-02T20:00+00:00",
        "open": 0.9411,
        "high": 0.9437,
        "low": 0.9241,
        "close": 0.9273,
        "quote_volume": 12568090.54181,
        "trades": 49711
      },
      {
        "open_time_utc": "2026-12-03T00:00+00:00",
        "open": 0.9273,
        "high": 0.9349,
        "low": 0.9267,
        "close": 0.9309,
        "quote_volume": 12279955.31888,
        "trades": 52382
      },
      {
        "open_time_utc": "2026-12-03T04:00+00:00",
        "open": 0.9309,
        "high": 0.9326,
        "low": 0.8916,
        "close": 0.8995,
        "quote_volume": 41928963.55865,
        "trades": 167726
      },
      {
        "open_time_utc": "2026-12-03T08:00+00:00",
        "open": 0.8995,
        "high": 0.9061,
        "low": 0.8696,
        "close": 0.8702,
        "quote_volume": 65411723.63028,
        "trades": 217541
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
        "price_usd": 0.8702,
        "pct_24h": -7.746,
        "volume_24h": 152971493.63514,
        "last_updated": null,
        "fetched_at_utc": "2026-12-03T12:05:25+00:00",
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
        "price_usd": 0.869432,
        "pct_24h": -7.62634,
        "volume_24h": 1948433357.0,
        "last_updated": "2026-12-03T12:04:55.000Z",
        "fetched_at_utc": "2026-12-03T12:05:25+00:00",
        "price_diff_pct": 0.08825557343139404,
        "pct_24h_diff": 0.11966000000000054,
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
        "fetched_at_utc": "2026-12-03T12:05:25+00:00",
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
    "symbol": "ZECUSDT",
    "base_asset": "ZEC",
    "price": 702.04,
    "score": -5.504899167299605,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 695.7887999999999,
    "entry_high": 704.1461199999999,
    "stop_loss": 661.7012099999998,
    "take_profit_1": 879.0626,
    "take_profit_2": 914.225104,
    "risk_reward_1": 4.68023754614053,
    "risk_reward_2": 5.599128318034824,
    "pct_24h": -13.492,
    "pct_3d": -8.68009937952834,
    "pct_7d": -3.6823619800241514,
    "quote_volume_24h": 208628481.46137,
    "trades_24h": 835853,
    "high_low_range_24h": 16.877880184331808,
    "rsi_1h": 10.604960049808042,
    "rsi_4h": 18.543243473084445,
    "ema20_4h": 778.3626967980811,
    "ema50_4h": 778.8900565843554,
    "ema20_1d": 844.1062994505724,
    "ema50_1d": 978.7187857655283,
    "atr_4h": 33.275,
    "macd_hist_4h": -14.359317176235317,
    "volume_ratio_24h": 1.4129978715586493,
    "support_level": 694.4,
    "recent_low_4h_18": 694.4,
    "recent_high_4h_36": 883.48,
    "distance_to_support_pct": 1.1002304147465392,
    "binance_trade_url": "https://www.binance.com/en/trade/ZEC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ZEC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ZEC",
    "invalidation": "跌破 661.70121 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-12-02T12:00+00:00",
        "open": 808.11,
        "high": 811.6,
        "low": 781.27,
        "close": 791.81,
        "quote_volume": 18883845.73277,
        "trades": 87277
      },
      {
        "open_time_utc": "2026-12-02T16:00+00:00",
        "open": 791.69,
        "high": 798.89,
        "low": 776.65,
        "close": 790.75,
        "quote_volume": 14085819.56574,
        "trades": 65167
      },
      {
        "open_time_utc": "2026-12-02T20:00+00:00",
        "open": 790.76,
        "high": 799.9,
        "low": 766.71,
        "close": 770.52,
        "quote_volume": 16877312.11569,
        "trades": 66805
      },
      {
        "open_time_utc": "2026-12-03T00:00+00:00",
        "open": 770.55,
        "high": 784.65,
        "low": 768.0,
        "close": 779.86,
        "quote_volume": 12113158.4033,
        "trades": 56367
      },
      {
        "open_time_utc": "2026-12-03T04:00+00:00",
        "open": 779.87,
        "high": 784.1,
        "low": 703.7,
        "close": 720.72,
        "quote_volume": 88125993.93323,
        "trades": 343910
      },
      {
        "open_time_utc": "2026-12-03T08:00+00:00",
        "open": 720.6,
        "high": 736.6,
        "low": 694.4,
        "close": 702.04,
        "quote_volume": 58268785.6396,
        "trades": 214688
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
        "provider_asset_id": "ZECUSDT",
        "provider_symbol": "ZECUSDT",
        "price_usd": 702.04,
        "pct_24h": -13.492,
        "volume_24h": 208628481.46137,
        "last_updated": null,
        "fetched_at_utc": "2026-12-03T12:05:25+00:00",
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
        "provider_asset_id": "zcash",
        "provider_symbol": "ZEC",
        "price_usd": 701.11,
        "pct_24h": -13.13959,
        "volume_24h": 927222604.0,
        "last_updated": "2026-12-03T12:04:55.000Z",
        "fetched_at_utc": "2026-12-03T12:05:25+00:00",
        "price_diff_pct": 0.13247108426869553,
        "pct_24h_diff": 0.3524100000000008,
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
        "fetched_at_utc": "2026-12-03T12:05:25+00:00",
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
    "symbol": "DOGEUSDT",
    "base_asset": "DOGE",
    "price": 0.05399,
    "score": -5.934352981181673,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 0.053607,
    "entry_high": 0.05415197,
    "stop_loss": 0.05239844928571429,
    "take_profit_1": 0.06052585,
    "take_profit_2": 0.062946884,
    "risk_reward_1": 4.48764667583014,
    "risk_reward_2": 6.1223364923195644,
    "pct_24h": -8.922,
    "pct_3d": -7.361015785861347,
    "pct_7d": -4.9471830985915455,
    "quote_volume_24h": 40728050.48029,
    "trades_24h": 358130,
    "high_low_range_24h": 11.271028037383179,
    "rsi_1h": 15.846153846153882,
    "rsi_4h": 12.746234067207453,
    "ema20_4h": 0.05780743062123695,
    "ema50_4h": 0.057663042533126894,
    "ema20_1d": 0.05966329447376443,
    "ema50_1d": 0.06698222783879494,
    "atr_4h": 0.001287857142857143,
    "macd_hist_4h": -0.0005556882046831978,
    "volume_ratio_24h": 1.8847342015073802,
    "support_level": 0.0535,
    "recent_low_4h_18": 0.0535,
    "recent_high_4h_36": 0.06083,
    "distance_to_support_pct": 0.9158878504673007,
    "binance_trade_url": "https://www.binance.com/en/trade/DOGE_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ADOGEUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=DOGE",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=DOGE",
    "invalidation": "跌破 0.052398449 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-12-01T12:00+00:00",
        "open": 0.05934,
        "high": 0.05965,
        "low": 0.0584,
        "close": 0.0593,
        "quote_volume": 5672923.33804,
        "trades": 50636
      },
      {
        "open_time_utc": "2026-12-01T16:00+00:00",
        "open": 0.05929,
        "high": 0.05957,
        "low": 0.05886,
        "close": 0.05928,
        "quote_volume": 2322189.00698,
        "trades": 31775
      },
      {
        "open_time_utc": "2026-12-01T20:00+00:00",
        "open": 0.05927,
        "high": 0.05943,
        "low": 0.0581,
        "close": 0.05873,
        "quote_volume": 2769345.84831,
        "trades": 30735
      },
      {
        "open_time_utc": "2026-12-02T00:00+00:00",
        "open": 0.05874,
        "high": 0.05915,
        "low": 0.05839,
        "close": 0.05896,
        "quote_volume": 3549412.9569,
        "trades": 28471
      },
      {
        "open_time_utc": "2026-12-02T04:00+00:00",
        "open": 0.05895,
        "high": 0.05969,
        "low": 0.05895,
        "close": 0.05948,
        "quote_volume": 3212197.42889,
        "trades": 25231
      },
      {
        "open_time_utc": "2026-12-02T08:00+00:00",
        "open": 0.05949,
        "high": 0.06035,
        "low": 0.0588,
        "close": 0.05916,
        "quote_volume": 3680188.80208,
        "trades": 34138
      },
      {
        "open_time_utc": "2026-12-02T12:00+00:00",
        "open": 0.05916,
        "high": 0.05953,
        "low": 0.0584,
        "close": 0.05885,
        "quote_volume": 4061511.98097,
        "trades": 40253
      },
      {
        "open_time_utc": "2026-12-02T16:00+00:00",
        "open": 0.05886,
        "high": 0.05936,
        "low": 0.05846,
        "close": 0.05893,
        "quote_volume": 2647591.13532,
        "trades": 29022
      },
      {
        "open_time_utc": "2026-12-02T20:00+00:00",
        "open": 0.05892,
        "high": 0.05913,
        "low": 0.05747,
        "close": 0.05778,
        "quote_volume": 2828671.65139,
        "trades": 37306
      },
      {
        "open_time_utc": "2026-12-03T00:00+00:00",
        "open": 0.05779,
        "high": 0.0583,
        "low": 0.05768,
        "close": 0.05801,
        "quote_volume": 1872039.97192,
        "trades": 21052
      },
      {
        "open_time_utc": "2026-12-03T04:00+00:00",
        "open": 0.05801,
        "high": 0.05808,
        "low": 0.05538,
        "close": 0.05565,
        "quote_volume": 12111302.73072,
        "trades": 104070
      },
      {
        "open_time_utc": "2026-12-03T08:00+00:00",
        "open": 0.05565,
        "high": 0.05622,
        "low": 0.0535,
        "close": 0.05399,
        "quote_volume": 16956865.72705,
        "trades": 124052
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
    "data_quality_message": "DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=dogecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_OK",
        "provider_asset_id": "DOGEUSDT",
        "provider_symbol": "DOGEUSDT",
        "price_usd": 0.05399,
        "pct_24h": -8.922,
        "volume_24h": 40728050.48029,
        "last_updated": null,
        "fetched_at_utc": "2026-12-03T12:05:25+00:00",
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
        "provider_symbol": "DOGE",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-12-03T12:05:25+00:00",
        "price_diff_pct": null,
        "pct_24h_diff": null,
        "volume_note": "External provider data unavailable.",
        "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=dogecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
        "blocking": false,
        "identity_status": "UNCONFIRMED",
        "issues": [
          {
            "provider": "CoinGecko",
            "code": "EXTERNAL_PROVIDER_RATE_LIMITED",
            "severity": "WARNING",
            "blocking": false,
            "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=dogecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
            "context": {}
          }
        ]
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
        "fetched_at_utc": "2026-12-03T12:05:25+00:00",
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
        "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=dogecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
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
    "symbol": "ETHUSDT",
    "base_asset": "ETH",
    "price": 1521.86,
    "score": -6.089306670106566,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 1508.8817399999998,
    "entry_high": 1526.4255799999996,
    "stop_loss": 1474.6888385714283,
    "take_profit_1": 1719.94705,
    "take_profit_2": 1788.744932,
    "risk_reward_1": 4.708349372202346,
    "risk_reward_2": 6.309610117912086,
    "pct_24h": -9.508,
    "pct_3d": -8.300142804634824,
    "pct_7d": -10.819806621740414,
    "quote_volume_24h": 991997339.444202,
    "trades_24h": 4334321,
    "high_low_range_24h": 12.048848838213132,
    "rsi_1h": 17.38818807339453,
    "rsi_4h": 17.53990345653787,
    "ema20_4h": 1648.6946429777954,
    "ema50_4h": 1671.1903844965425,
    "ema20_1d": 1763.5668016099908,
    "ema50_1d": 1989.3510380400319,
    "atr_4h": 37.36071428571425,
    "macd_hist_4h": -13.755170262961709,
    "volume_ratio_24h": 2.02027677240849,
    "support_level": 1505.87,
    "recent_low_4h_18": 1505.87,
    "recent_high_4h_36": 1728.59,
    "distance_to_support_pct": 1.0618446479443877,
    "binance_trade_url": "https://www.binance.com/en/trade/ETH_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ETH",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ETH",
    "invalidation": "跌破 1474.6888 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-12-02T12:00+00:00",
        "open": 1681.7,
        "high": 1687.31,
        "low": 1656.22,
        "close": 1667.83,
        "quote_volume": 100370461.846239,
        "trades": 514351
      },
      {
        "open_time_utc": "2026-12-02T16:00+00:00",
        "open": 1667.83,
        "high": 1684.4,
        "low": 1662.26,
        "close": 1677.83,
        "quote_volume": 69984050.270328,
        "trades": 382185
      },
      {
        "open_time_utc": "2026-12-02T20:00+00:00",
        "open": 1677.82,
        "high": 1681.1,
        "low": 1637.38,
        "close": 1647.16,
        "quote_volume": 81436945.307498,
        "trades": 381860
      },
      {
        "open_time_utc": "2026-12-03T00:00+00:00",
        "open": 1647.16,
        "high": 1670.97,
        "low": 1646.73,
        "close": 1663.63,
        "quote_volume": 47489694.532362,
        "trades": 306136
      },
      {
        "open_time_utc": "2026-12-03T04:00+00:00",
        "open": 1663.63,
        "high": 1666.57,
        "low": 1567.66,
        "close": 1577.72,
        "quote_volume": 304880311.816222,
        "trades": 1339467
      },
      {
        "open_time_utc": "2026-12-03T08:00+00:00",
        "open": 1577.71,
        "high": 1586.14,
        "low": 1505.87,
        "close": 1521.86,
        "quote_volume": 384120044.401269,
        "trades": 1394012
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
        "price_usd": 1521.86,
        "pct_24h": -9.508,
        "volume_24h": 991997339.444202,
        "last_updated": null,
        "fetched_at_utc": "2026-12-03T12:05:25+00:00",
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
        "fetched_at_utc": "2026-12-03T12:05:25+00:00",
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
        "fetched_at_utc": "2026-12-03T12:05:25+00:00",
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
