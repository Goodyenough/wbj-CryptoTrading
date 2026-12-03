---
created: 2026-11-13 20:07:07 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: 03f6ee65d5c6
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-11-13 20:07:07 CST
- Run ID：`20261113_120503_7ee63ef3`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：03f6ee65d5c6
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-11-13T12:05:18.030000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-6.082443212800537; ETH 7d=-9.752860800443264.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XAUTUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SUIUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- DOGEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=dogecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- PEPEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=pepe&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `NEAR` | `REJECT` | 回踩支撑/4h EMA 附近 | 3.5499 - 3.5647 | 3.2160 | 4.2398 | 4.5810 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 2 | `XRP` | `REJECT` | 回踩支撑/4h EMA 附近 | 0.99950 - 1.0130 | 0.98081 | 1.1674 | 1.2141 或跌破 4h 关键支撑 | 6.34-8.17 | 只观察 |
| 3 | `SOL` | `REJECT` | 回踩支撑/4h EMA 附近 | 78.0758 - 79.1170 | 76.6299 | 89.6993 | 93.2872 或跌破 4h 关键支撑 | 5.65-7.47 | 只观察 |
| 4 | `XAUT` | `REJECT` | 回踩支撑/4h EMA 附近 | 3,858.18 - 3,872.23 | 3,792.72 | 4,109.16 | 4,273.53 或跌破 4h 关键支撑 | 3.37-5.63 | 只观察 |
| 5 | `SUI` | `REJECT` | 趋势中，等回调入场 | 0.78098 - 0.79738 | 0.75402 | 0.86545 | 0.90007 或跌破 4h 关键支撑 | 2.17-3.15 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `NEAR` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.17% | 0.01 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `XRP` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.15% | 0.09 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `SOL` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.01% | 0.06 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `XAUT` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.04% | 0.04 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `SUI` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.20% | 0.04 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. NEAR `NEARUSDT`

![NEARUSDT evidence chart](charts/03f6ee65d5c6_NEARUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +3.64%，7d -4.23%，4h RSI 42.69，24h 成交额 $91.7M。
- 交易失效条件：跌破 3.216025 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | NEARUSDT | 3.5540 | +3.64% | $91.7M | 0.00% | 0.00 pts | 2026-11-13T12:06:25+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | near | 3.5600 | +3.65% | $612.3M | 0.17% | 0.01 pts | 2026-11-13T12:05:54.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-13T12:06:25+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 3.5540 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +3.64% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -4.23% | 判断短线趋势是否延续 |
| 4h EMA20 | 3.5428 | 判断短期趋势支撑 |
| 4h EMA50 | 3.6744 | 判断中期趋势支撑 |
| 1d EMA20 | 3.9753 | 判断日线趋势 |
| 1d EMA50 | 4.0910 | 判断日线趋势 |
| 4h RSI14 | 42.69 | 判断是否过热/过弱 |
| 4h ATR14 | 0.13671 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 3.2650 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 3.8150 | TP/压力参考 |
| 支撑位 | 3.5428 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `3.5428`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `3.5499 - 3.5647`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `3.2160`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `4.2398`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `4.5810`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-11T20:00+00:00 | 3.7230 | 3.7380 | 3.5300 | 3.5860 | $14.1M | 54664 |
| 2026-11-12T00:00+00:00 | 3.5860 | 3.6300 | 3.5410 | 3.5610 | $10.3M | 36970 |
| 2026-11-12T04:00+00:00 | 3.5610 | 3.5660 | 3.4930 | 3.5060 | $5.8M | 21805 |
| 2026-11-12T08:00+00:00 | 3.5050 | 3.5230 | 3.4220 | 3.4490 | $9.3M | 27773 |
| 2026-11-12T12:00+00:00 | 3.4480 | 3.4750 | 3.3410 | 3.4030 | $21.0M | 71279 |
| 2026-11-12T16:00+00:00 | 3.4020 | 3.4510 | 3.3710 | 3.4270 | $8.5M | 36503 |
| 2026-11-12T20:00+00:00 | 3.4280 | 3.4570 | 3.3810 | 3.4230 | $7.8M | 23809 |
| 2026-11-13T00:00+00:00 | 3.4220 | 3.4620 | 3.3000 | 3.3390 | $14.9M | 68000 |
| 2026-11-13T04:00+00:00 | 3.3390 | 3.5640 | 3.2650 | 3.5090 | $25.2M | 89368 |
| 2026-11-13T08:00+00:00 | 3.5090 | 3.5700 | 3.4720 | 3.5540 | $14.2M | 50890 |

### 2. XRP `XRPUSDT`

![XRPUSDT evidence chart](charts/03f6ee65d5c6_XRPUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -1.17%，7d -13.96%，4h RSI 36.84，24h 成交额 $138.9M。
- 交易失效条件：跌破 0.98080607 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | XRPUSDT | 1.0235 | -1.17% | $138.9M | 0.00% | 0.00 pts | 2026-11-13T12:06:25+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ripple | 1.0250 | -1.07% | $2.11B | 0.15% | 0.09 pts | 2026-11-13T12:05:54.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-13T12:06:25+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1.0235 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -1.17% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -13.96% | 判断短线趋势是否延续 |
| 4h EMA20 | 1.0531 | 判断短期趋势支撑 |
| 4h EMA50 | 1.1103 | 判断中期趋势支撑 |
| 1d EMA20 | 1.1918 | 判断日线趋势 |
| 1d EMA50 | 1.2740 | 判断日线趋势 |
| 4h RSI14 | 36.84 | 判断是否过热/过弱 |
| 4h ATR14 | 0.02211 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.99750 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1.1733 | TP/压力参考 |
| 支撑位 | 0.99750 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.99750`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.99950 - 1.0130`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.98081`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1.1674`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1.2141`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-11T20:00+00:00 | 1.0598 | 1.0685 | 1.0410 | 1.0524 | $20.5M | 89388 |
| 2026-11-12T00:00+00:00 | 1.0523 | 1.0611 | 1.0423 | 1.0482 | $15.8M | 80186 |
| 2026-11-12T04:00+00:00 | 1.0483 | 1.0500 | 1.0372 | 1.0440 | $10.2M | 50837 |
| 2026-11-12T08:00+00:00 | 1.0440 | 1.0568 | 1.0353 | 1.0386 | $11.0M | 67289 |
| 2026-11-12T12:00+00:00 | 1.0385 | 1.0403 | 1.0164 | 1.0269 | $32.2M | 170839 |
| 2026-11-12T16:00+00:00 | 1.0269 | 1.0350 | 1.0201 | 1.0332 | $11.6M | 76515 |
| 2026-11-12T20:00+00:00 | 1.0332 | 1.0440 | 1.0301 | 1.0413 | $12.8M | 57515 |
| 2026-11-13T00:00+00:00 | 1.0412 | 1.0439 | 0.99750 | 1.0062 | $30.5M | 144485 |
| 2026-11-13T04:00+00:00 | 1.0062 | 1.0330 | 1.0012 | 1.0256 | $35.2M | 159027 |
| 2026-11-13T08:00+00:00 | 1.0257 | 1.0338 | 1.0169 | 1.0235 | $16.6M | 83653 |

### 3. SOL `SOLUSDT`

![SOLUSDT evidence chart](charts/03f6ee65d5c6_SOLUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -1.99%，7d -10.58%，4h RSI 37.14，24h 成交额 $266.9M。
- 交易失效条件：跌破 76.62992 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | SOLUSDT | 80.6700 | -1.99% | $266.9M | 0.00% | 0.00 pts | 2026-11-13T12:06:25+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | solana | 80.6800 | -1.93% | $3.46B | 0.01% | 0.06 pts | 2026-11-13T12:05:54.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-13T12:06:25+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 80.6700 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -1.99% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -10.58% | 判断短线趋势是否延续 |
| 4h EMA20 | 82.8419 | 判断短期趋势支撑 |
| 4h EMA50 | 86.3187 | 判断中期趋势支撑 |
| 1d EMA20 | 92.0594 | 判断日线趋势 |
| 1d EMA50 | 98.3332 | 判断日线趋势 |
| 4h RSI14 | 37.14 | 判断是否过热/过弱 |
| 4h ATR14 | 1.7100 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 77.9200 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 90.1500 | TP/压力参考 |
| 支撑位 | 77.9200 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `77.9200`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `78.0758 - 79.1170`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `76.6299`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `89.6993`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `93.2872`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-11T20:00+00:00 | 84.8500 | 85.1600 | 82.1900 | 83.2800 | $32.0M | 98223 |
| 2026-11-12T00:00+00:00 | 83.2800 | 83.9200 | 82.9400 | 83.3700 | $19.1M | 83326 |
| 2026-11-12T04:00+00:00 | 83.3800 | 83.4500 | 82.5000 | 83.0200 | $13.2M | 46311 |
| 2026-11-12T08:00+00:00 | 83.0100 | 83.5000 | 82.1000 | 82.4900 | $15.7M | 51351 |
| 2026-11-12T12:00+00:00 | 82.4800 | 82.8000 | 80.4600 | 81.7100 | $56.9M | 189158 |
| 2026-11-12T16:00+00:00 | 81.7000 | 82.2600 | 81.1100 | 81.6400 | $24.9M | 81300 |
| 2026-11-12T20:00+00:00 | 81.6400 | 81.8200 | 81.1300 | 81.7200 | $17.8M | 45830 |
| 2026-11-13T00:00+00:00 | 81.7200 | 81.8100 | 77.9200 | 78.4700 | $79.1M | 190316 |
| 2026-11-13T04:00+00:00 | 78.4600 | 80.7200 | 78.0300 | 79.7200 | $59.9M | 174476 |
| 2026-11-13T08:00+00:00 | 79.7300 | 80.8200 | 79.5700 | 80.6700 | $28.5M | 70720 |

### 4. XAUT `XAUTUSDT`

![XAUTUSDT evidence chart](charts/03f6ee65d5c6_XAUTUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -1.43%，7d -4.07%，4h RSI 22.28，24h 成交额 $55.2M。
- 交易失效条件：跌破 3792.7228 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | XAUTUSDT | 3,883.68 | -1.43% | $55.2M | 0.00% | 0.00 pts | 2026-11-13T12:06:25+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | tether-gold | 3,882.03 | -1.39% | $322.6M | 0.04% | 0.04 pts | 2026-11-13T12:05:54.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-13T12:06:25+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 3,883.68 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -1.43% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -4.07% | 判断短线趋势是否延续 |
| 4h EMA20 | 3,958.46 | 判断短期趋势支撑 |
| 4h EMA50 | 3,998.46 | 判断中期趋势支撑 |
| 1d EMA20 | 4,018.87 | 判断日线趋势 |
| 1d EMA50 | 4,092.63 | 判断日线趋势 |
| 4h RSI14 | 22.28 | 判断是否过热/过弱 |
| 4h ATR14 | 31.0743 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 3,850.48 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 4,129.81 | TP/压力参考 |
| 支撑位 | 3,850.48 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `3,850.48`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `3,858.18 - 3,872.23`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `3,792.72`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `4,109.16`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `4,273.53`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-11T20:00+00:00 | 3,980.14 | 3,987.62 | 3,971.52 | 3,972.09 | $3.5M | 8266 |
| 2026-11-12T00:00+00:00 | 3,972.35 | 3,994.82 | 3,963.54 | 3,976.68 | $3.7M | 12000 |
| 2026-11-12T04:00+00:00 | 3,977.30 | 3,977.43 | 3,950.00 | 3,959.04 | $3.2M | 10435 |
| 2026-11-12T08:00+00:00 | 3,959.04 | 3,959.04 | 3,921.74 | 3,938.91 | $3.9M | 9809 |
| 2026-11-12T12:00+00:00 | 3,938.41 | 3,943.69 | 3,850.48 | 3,867.35 | $23.4M | 55458 |
| 2026-11-12T16:00+00:00 | 3,867.43 | 3,884.24 | 3,862.72 | 3,881.29 | $13.1M | 33437 |
| 2026-11-12T20:00+00:00 | 3,881.72 | 3,883.45 | 3,870.39 | 3,879.49 | $4.4M | 9397 |
| 2026-11-13T00:00+00:00 | 3,879.48 | 3,915.26 | 3,876.90 | 3,913.35 | $8.4M | 18764 |
| 2026-11-13T04:00+00:00 | 3,913.35 | 3,913.71 | 3,877.99 | 3,888.09 | $3.9M | 10572 |
| 2026-11-13T08:00+00:00 | 3,887.32 | 3,895.24 | 3,876.85 | 3,883.68 | $2.1M | 6733 |

### 5. SUI `SUIUSDT`

![SUIUSDT evidence chart](charts/03f6ee65d5c6_SUIUSDT.svg)

- 入选原因：趋势中，等回调入场；24h +0.19%，7d -7.29%，4h RSI 39.70，24h 成交额 $36.5M。
- 交易失效条件：跌破 0.7540175 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/SUI_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ASUIUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=SUI)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=SUI)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | SUIUSDT | 0.80250 | +0.19% | $36.5M | 0.00% | 0.00 pts | 2026-11-13T12:06:25+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | sui | 0.80410 | +0.23% | $398.7M | 0.20% | 0.04 pts | 2026-11-13T12:05:54.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-13T12:06:25+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.80250 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +0.19% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -7.29% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.81527 | 判断短期趋势支撑 |
| 4h EMA50 | 0.83895 | 判断中期趋势支撑 |
| 1d EMA20 | 0.88242 | 判断日线趋势 |
| 1d EMA50 | 0.92244 | 判断日线趋势 |
| 4h RSI14 | 39.70 | 判断是否过热/过弱 |
| 4h ATR14 | 0.02049 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.76550 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 0.86980 | TP/压力参考 |
| 支撑位 | 0.76550 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.76550`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.78098 - 0.79738`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.75402`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `0.86545`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `0.90007`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-11T20:00+00:00 | 0.83770 | 0.84070 | 0.80960 | 0.82230 | $3.6M | 34394 |
| 2026-11-12T00:00+00:00 | 0.82220 | 0.82720 | 0.81640 | 0.82000 | $2.1M | 23345 |
| 2026-11-12T04:00+00:00 | 0.82010 | 0.82150 | 0.80970 | 0.81420 | $2.5M | 15549 |
| 2026-11-12T08:00+00:00 | 0.81410 | 0.81940 | 0.79930 | 0.80510 | $3.7M | 24960 |
| 2026-11-12T12:00+00:00 | 0.80500 | 0.80750 | 0.78240 | 0.79490 | $10.8M | 80569 |
| 2026-11-12T16:00+00:00 | 0.79480 | 0.80620 | 0.79280 | 0.80460 | $3.6M | 34489 |
| 2026-11-12T20:00+00:00 | 0.80470 | 0.80810 | 0.79920 | 0.80570 | $2.9M | 22256 |
| 2026-11-13T00:00+00:00 | 0.80560 | 0.80830 | 0.76560 | 0.77470 | $6.7M | 64578 |
| 2026-11-13T04:00+00:00 | 0.77470 | 0.80430 | 0.76550 | 0.79670 | $9.4M | 63488 |
| 2026-11-13T08:00+00:00 | 0.79680 | 0.80650 | 0.79450 | 0.80250 | $3.2M | 29409 |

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
    "price": 3.554,
    "score": 12.064678483288343,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 3.549888502462644,
    "entry_high": 3.5646619999999993,
    "stop_loss": 3.216025,
    "take_profit_1": 4.239775753693965,
    "take_profit_2": 4.581026004925286,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 3.636,
    "pct_3d": -2.282100632389339,
    "pct_7d": -4.2306655887900835,
    "quote_volume_24h": 91702343.2518,
    "trades_24h": 340045,
    "high_low_range_24h": 9.341500765696775,
    "rsi_1h": 63.39754816112084,
    "rsi_4h": 42.688172043010745,
    "ema20_4h": 3.5428028966693055,
    "ema50_4h": 3.6743815925706222,
    "ema20_1d": 3.97534981166551,
    "ema50_1d": 4.0910045434552975,
    "atr_4h": 0.1367142857142857,
    "macd_hist_4h": -0.0034487314642389216,
    "volume_ratio_24h": 1.4034118318540698,
    "support_level": 3.5428028966693055,
    "recent_low_4h_18": 3.265,
    "recent_high_4h_36": 3.815,
    "distance_to_support_pct": 0.3160521106387648,
    "binance_trade_url": "https://www.binance.com/en/trade/NEAR_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ANEARUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=NEAR",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=NEAR",
    "invalidation": "跌破 3.216025 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-07T12:00+00:00",
        "open": 3.705,
        "high": 3.729,
        "low": 3.656,
        "close": 3.682,
        "quote_volume": 8069237.9703,
        "trades": 35265
      },
      {
        "open_time_utc": "2026-11-07T16:00+00:00",
        "open": 3.681,
        "high": 3.686,
        "low": 3.633,
        "close": 3.648,
        "quote_volume": 6337158.7078,
        "trades": 23558
      },
      {
        "open_time_utc": "2026-11-07T20:00+00:00",
        "open": 3.647,
        "high": 3.743,
        "low": 3.621,
        "close": 3.736,
        "quote_volume": 6359612.3808,
        "trades": 30751
      },
      {
        "open_time_utc": "2026-11-08T00:00+00:00",
        "open": 3.736,
        "high": 3.738,
        "low": 3.681,
        "close": 3.706,
        "quote_volume": 3277756.1004,
        "trades": 18578
      },
      {
        "open_time_utc": "2026-11-08T04:00+00:00",
        "open": 3.706,
        "high": 3.724,
        "low": 3.66,
        "close": 3.709,
        "quote_volume": 2388954.7047,
        "trades": 13786
      },
      {
        "open_time_utc": "2026-11-08T08:00+00:00",
        "open": 3.709,
        "high": 3.746,
        "low": 3.684,
        "close": 3.718,
        "quote_volume": 3696936.5551,
        "trades": 19741
      },
      {
        "open_time_utc": "2026-11-08T12:00+00:00",
        "open": 3.719,
        "high": 3.735,
        "low": 3.674,
        "close": 3.701,
        "quote_volume": 4142018.8882,
        "trades": 22477
      },
      {
        "open_time_utc": "2026-11-08T16:00+00:00",
        "open": 3.702,
        "high": 3.713,
        "low": 3.585,
        "close": 3.64,
        "quote_volume": 27858073.1942,
        "trades": 90545
      },
      {
        "open_time_utc": "2026-11-08T20:00+00:00",
        "open": 3.64,
        "high": 3.689,
        "low": 3.446,
        "close": 3.586,
        "quote_volume": 24027796.2602,
        "trades": 108695
      },
      {
        "open_time_utc": "2026-11-09T00:00+00:00",
        "open": 3.586,
        "high": 3.659,
        "low": 3.558,
        "close": 3.614,
        "quote_volume": 8257231.3571,
        "trades": 50506
      },
      {
        "open_time_utc": "2026-11-09T04:00+00:00",
        "open": 3.614,
        "high": 3.638,
        "low": 3.461,
        "close": 3.478,
        "quote_volume": 10426664.3956,
        "trades": 44137
      },
      {
        "open_time_utc": "2026-11-09T08:00+00:00",
        "open": 3.478,
        "high": 3.579,
        "low": 3.458,
        "close": 3.511,
        "quote_volume": 9945826.7444,
        "trades": 49832
      },
      {
        "open_time_utc": "2026-11-09T12:00+00:00",
        "open": 3.512,
        "high": 3.678,
        "low": 3.508,
        "close": 3.675,
        "quote_volume": 15952056.9704,
        "trades": 77212
      },
      {
        "open_time_utc": "2026-11-09T16:00+00:00",
        "open": 3.676,
        "high": 3.68,
        "low": 3.565,
        "close": 3.614,
        "quote_volume": 8878800.1286,
        "trades": 58686
      },
      {
        "open_time_utc": "2026-11-09T20:00+00:00",
        "open": 3.615,
        "high": 3.669,
        "low": 3.6,
        "close": 3.63,
        "quote_volume": 6941832.859,
        "trades": 47677
      },
      {
        "open_time_utc": "2026-11-10T00:00+00:00",
        "open": 3.63,
        "high": 3.653,
        "low": 3.549,
        "close": 3.599,
        "quote_volume": 8046991.7532,
        "trades": 37854
      },
      {
        "open_time_utc": "2026-11-10T04:00+00:00",
        "open": 3.599,
        "high": 3.657,
        "low": 3.591,
        "close": 3.638,
        "quote_volume": 6229508.9608,
        "trades": 32224
      },
      {
        "open_time_utc": "2026-11-10T08:00+00:00",
        "open": 3.637,
        "high": 3.646,
        "low": 3.559,
        "close": 3.611,
        "quote_volume": 7687853.8756,
        "trades": 38519
      },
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
        "price_usd": 3.554,
        "pct_24h": 3.636,
        "volume_24h": 91702343.2518,
        "last_updated": null,
        "fetched_at_utc": "2026-11-13T12:06:25+00:00",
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
        "price_usd": 3.56,
        "pct_24h": 3.64741,
        "volume_24h": 612295691.0,
        "last_updated": "2026-11-13T12:05:54.000Z",
        "fetched_at_utc": "2026-11-13T12:06:25+00:00",
        "price_diff_pct": 0.16882386043894845,
        "pct_24h_diff": 0.011409999999999698,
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
        "fetched_at_utc": "2026-11-13T12:06:25+00:00",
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
    "price": 1.0235,
    "score": 2.684849048751694,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 0.999495,
    "entry_high": 1.01298,
    "stop_loss": 0.9808060714285716,
    "take_profit_1": 1.1674335,
    "take_profit_2": 1.2141308400000002,
    "risk_reward_1": 6.338456353218741,
    "risk_reward_2": 8.17466228513651,
    "pct_24h": -1.166,
    "pct_3d": -5.178803038725199,
    "pct_7d": -13.955443463640183,
    "quote_volume_24h": 138896381.45739,
    "trades_24h": 690992,
    "high_low_range_24h": 4.6616541353383445,
    "rsi_1h": 41.456582633053195,
    "rsi_4h": 36.84210526315795,
    "ema20_4h": 1.0530918734267594,
    "ema50_4h": 1.110288044214531,
    "ema20_1d": 1.191754460278762,
    "ema50_1d": 1.2740102211965827,
    "atr_4h": 0.022114285714285704,
    "macd_hist_4h": 0.0015528779580466154,
    "volume_ratio_24h": 1.157578268184272,
    "support_level": 0.9975,
    "recent_low_4h_18": 0.9975,
    "recent_high_4h_36": 1.1733,
    "distance_to_support_pct": 2.6065162907268125,
    "binance_trade_url": "https://www.binance.com/en/trade/XRP_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AXRPUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=XRP",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=XRP",
    "invalidation": "跌破 0.98080607 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-07T12:00+00:00",
        "open": 1.173,
        "high": 1.1733,
        "low": 1.1528,
        "close": 1.1588,
        "quote_volume": 12011912.86924,
        "trades": 46353
      },
      {
        "open_time_utc": "2026-11-07T16:00+00:00",
        "open": 1.1589,
        "high": 1.1647,
        "low": 1.1568,
        "close": 1.1622,
        "quote_volume": 4746802.54153,
        "trades": 28759
      },
      {
        "open_time_utc": "2026-11-07T20:00+00:00",
        "open": 1.1623,
        "high": 1.1647,
        "low": 1.15,
        "close": 1.164,
        "quote_volume": 11417357.36437,
        "trades": 41006
      },
      {
        "open_time_utc": "2026-11-08T00:00+00:00",
        "open": 1.164,
        "high": 1.1654,
        "low": 1.152,
        "close": 1.1622,
        "quote_volume": 11690743.06436,
        "trades": 30794
      },
      {
        "open_time_utc": "2026-11-08T04:00+00:00",
        "open": 1.1621,
        "high": 1.1674,
        "low": 1.1599,
        "close": 1.1648,
        "quote_volume": 7109447.74031,
        "trades": 24049
      },
      {
        "open_time_utc": "2026-11-08T08:00+00:00",
        "open": 1.1649,
        "high": 1.168,
        "low": 1.1588,
        "close": 1.1662,
        "quote_volume": 5866333.42887,
        "trades": 23574
      },
      {
        "open_time_utc": "2026-11-08T12:00+00:00",
        "open": 1.1663,
        "high": 1.1699,
        "low": 1.1539,
        "close": 1.1563,
        "quote_volume": 9421706.41354,
        "trades": 46897
      },
      {
        "open_time_utc": "2026-11-08T16:00+00:00",
        "open": 1.1564,
        "high": 1.1623,
        "low": 1.1517,
        "close": 1.152,
        "quote_volume": 9053309.75379,
        "trades": 45366
      },
      {
        "open_time_utc": "2026-11-08T20:00+00:00",
        "open": 1.152,
        "high": 1.1543,
        "low": 1.093,
        "close": 1.1132,
        "quote_volume": 66105009.95936,
        "trades": 212798
      },
      {
        "open_time_utc": "2026-11-09T00:00+00:00",
        "open": 1.1132,
        "high": 1.1264,
        "low": 1.1037,
        "close": 1.1113,
        "quote_volume": 22037172.54191,
        "trades": 149657
      },
      {
        "open_time_utc": "2026-11-09T04:00+00:00",
        "open": 1.1113,
        "high": 1.1152,
        "low": 1.0817,
        "close": 1.0842,
        "quote_volume": 33524132.7608,
        "trades": 134390
      },
      {
        "open_time_utc": "2026-11-09T08:00+00:00",
        "open": 1.0843,
        "high": 1.1019,
        "low": 1.0764,
        "close": 1.081,
        "quote_volume": 35695750.99079,
        "trades": 158252
      },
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
        "price_usd": 1.0235,
        "pct_24h": -1.166,
        "volume_24h": 138896381.45739,
        "last_updated": null,
        "fetched_at_utc": "2026-11-13T12:06:25+00:00",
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
        "price_usd": 1.025,
        "pct_24h": -1.0732,
        "volume_24h": 2110990924.0,
        "last_updated": "2026-11-13T12:05:54.000Z",
        "fetched_at_utc": "2026-11-13T12:06:25+00:00",
        "price_diff_pct": 0.14655593551537222,
        "pct_24h_diff": 0.0928,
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
        "fetched_at_utc": "2026-11-13T12:06:25+00:00",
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
    "symbol": "SOLUSDT",
    "base_asset": "SOL",
    "price": 80.67,
    "score": 2.212671234404109,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 78.07584,
    "entry_high": 79.117,
    "stop_loss": 76.62992,
    "take_profit_1": 89.69925,
    "take_profit_2": 93.28722,
    "risk_reward_1": 5.645985252987558,
    "risk_reward_2": 7.470531400966203,
    "pct_24h": -1.99,
    "pct_3d": -5.049435028248583,
    "pct_7d": -10.575324243431982,
    "quote_volume_24h": 266902035.76062,
    "trades_24h": 750765,
    "high_low_range_24h": 6.262833675564683,
    "rsi_1h": 44.721407624633436,
    "rsi_4h": 37.14011516314783,
    "ema20_4h": 82.84194397629736,
    "ema50_4h": 86.31872214050487,
    "ema20_1d": 92.05941914059046,
    "ema50_1d": 98.3332162515851,
    "atr_4h": 1.7099999999999997,
    "macd_hist_4h": -0.13479114498884393,
    "volume_ratio_24h": 1.8857751804770022,
    "support_level": 77.92,
    "recent_low_4h_18": 77.92,
    "recent_high_4h_36": 90.15,
    "distance_to_support_pct": 3.52926078028748,
    "binance_trade_url": "https://www.binance.com/en/trade/SOL_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ASOLUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=SOL",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=SOL",
    "invalidation": "跌破 76.62992 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-07T12:00+00:00",
        "open": 89.98,
        "high": 90.15,
        "low": 89.2,
        "close": 89.56,
        "quote_volume": 12970617.36985,
        "trades": 33875
      },
      {
        "open_time_utc": "2026-11-07T16:00+00:00",
        "open": 89.57,
        "high": 89.95,
        "low": 89.44,
        "close": 89.64,
        "quote_volume": 7264643.43716,
        "trades": 22548
      },
      {
        "open_time_utc": "2026-11-07T20:00+00:00",
        "open": 89.65,
        "high": 89.85,
        "low": 88.73,
        "close": 89.81,
        "quote_volume": 10018314.1232,
        "trades": 36088
      },
      {
        "open_time_utc": "2026-11-08T00:00+00:00",
        "open": 89.82,
        "high": 89.82,
        "low": 88.83,
        "close": 89.32,
        "quote_volume": 8307321.93612,
        "trades": 25366
      },
      {
        "open_time_utc": "2026-11-08T04:00+00:00",
        "open": 89.32,
        "high": 89.45,
        "low": 88.92,
        "close": 89.35,
        "quote_volume": 8429600.70229,
        "trades": 22772
      },
      {
        "open_time_utc": "2026-11-08T08:00+00:00",
        "open": 89.35,
        "high": 89.87,
        "low": 89.03,
        "close": 89.7,
        "quote_volume": 7926827.23718,
        "trades": 25909
      },
      {
        "open_time_utc": "2026-11-08T12:00+00:00",
        "open": 89.7,
        "high": 89.93,
        "low": 89.09,
        "close": 89.71,
        "quote_volume": 10207594.10693,
        "trades": 34108
      },
      {
        "open_time_utc": "2026-11-08T16:00+00:00",
        "open": 89.72,
        "high": 90.01,
        "low": 88.9,
        "close": 89.6,
        "quote_volume": 14693529.02173,
        "trades": 42623
      },
      {
        "open_time_utc": "2026-11-08T20:00+00:00",
        "open": 89.59,
        "high": 89.6,
        "low": 85.02,
        "close": 86.54,
        "quote_volume": 72615401.45259,
        "trades": 231205
      },
      {
        "open_time_utc": "2026-11-09T00:00+00:00",
        "open": 86.54,
        "high": 88.46,
        "low": 86.23,
        "close": 87.47,
        "quote_volume": 36976995.31207,
        "trades": 122421
      },
      {
        "open_time_utc": "2026-11-09T04:00+00:00",
        "open": 87.48,
        "high": 87.87,
        "low": 85.14,
        "close": 85.57,
        "quote_volume": 30817806.35032,
        "trades": 110210
      },
      {
        "open_time_utc": "2026-11-09T08:00+00:00",
        "open": 85.58,
        "high": 87.29,
        "low": 85.44,
        "close": 86.11,
        "quote_volume": 29423711.68624,
        "trades": 109486
      },
      {
        "open_time_utc": "2026-11-09T12:00+00:00",
        "open": 86.11,
        "high": 88.07,
        "low": 86.07,
        "close": 87.94,
        "quote_volume": 38048879.09248,
        "trades": 123519
      },
      {
        "open_time_utc": "2026-11-09T16:00+00:00",
        "open": 87.94,
        "high": 87.96,
        "low": 86.15,
        "close": 86.55,
        "quote_volume": 29268127.74979,
        "trades": 89483
      },
      {
        "open_time_utc": "2026-11-09T20:00+00:00",
        "open": 86.55,
        "high": 87.06,
        "low": 86.26,
        "close": 86.74,
        "quote_volume": 17569860.43585,
        "trades": 63007
      },
      {
        "open_time_utc": "2026-11-10T00:00+00:00",
        "open": 86.73,
        "high": 86.82,
        "low": 85.51,
        "close": 85.81,
        "quote_volume": 16574737.83367,
        "trades": 50835
      },
      {
        "open_time_utc": "2026-11-10T04:00+00:00",
        "open": 85.81,
        "high": 86.61,
        "low": 85.76,
        "close": 86.1,
        "quote_volume": 12750762.44961,
        "trades": 43809
      },
      {
        "open_time_utc": "2026-11-10T08:00+00:00",
        "open": 86.09,
        "high": 86.18,
        "low": 84.2,
        "close": 84.7,
        "quote_volume": 35353667.49425,
        "trades": 95008
      },
      {
        "open_time_utc": "2026-11-10T12:00+00:00",
        "open": 84.71,
        "high": 85.24,
        "low": 81.34,
        "close": 82.3,
        "quote_volume": 82273126.74377,
        "trades": 266543
      },
      {
        "open_time_utc": "2026-11-10T16:00+00:00",
        "open": 82.29,
        "high": 83.3,
        "low": 81.52,
        "close": 82.95,
        "quote_volume": 42235283.28233,
        "trades": 156649
      },
      {
        "open_time_utc": "2026-11-10T20:00+00:00",
        "open": 82.95,
        "high": 83.68,
        "low": 82.61,
        "close": 83.35,
        "quote_volume": 17145693.77993,
        "trades": 55454
      },
      {
        "open_time_utc": "2026-11-11T00:00+00:00",
        "open": 83.35,
        "high": 84.07,
        "low": 82.86,
        "close": 83.35,
        "quote_volume": 21333725.57754,
        "trades": 62476
      },
      {
        "open_time_utc": "2026-11-11T04:00+00:00",
        "open": 83.34,
        "high": 83.47,
        "low": 82.29,
        "close": 83.37,
        "quote_volume": 22216035.98785,
        "trades": 64954
      },
      {
        "open_time_utc": "2026-11-11T08:00+00:00",
        "open": 83.37,
        "high": 84.15,
        "low": 82.87,
        "close": 83.96,
        "quote_volume": 20049015.63886,
        "trades": 66491
      },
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
        "price_usd": 80.67,
        "pct_24h": -1.99,
        "volume_24h": 266902035.76062,
        "last_updated": null,
        "fetched_at_utc": "2026-11-13T12:06:25+00:00",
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
        "price_usd": 80.68,
        "pct_24h": -1.93038,
        "volume_24h": 3464294071.0,
        "last_updated": "2026-11-13T12:05:54.000Z",
        "fetched_at_utc": "2026-11-13T12:06:25+00:00",
        "price_diff_pct": 0.012396181975957748,
        "pct_24h_diff": 0.059620000000000006,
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
        "fetched_at_utc": "2026-11-13T12:06:25+00:00",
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
    "symbol": "XAUTUSDT",
    "base_asset": "XAUT",
    "price": 3883.68,
    "score": 1.7634329718045976,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 3858.18096,
    "entry_high": 3872.232,
    "stop_loss": 3792.7228,
    "take_profit_1": 4109.16095,
    "take_profit_2": 4273.527388,
    "risk_reward_1": 3.3656468600932126,
    "risk_reward_2": 5.633280595024999,
    "pct_24h": -1.429,
    "pct_3d": -4.523463005939499,
    "pct_7d": -4.073269953242987,
    "quote_volume_24h": 55237355.560414,
    "trades_24h": 134345,
    "high_low_range_24h": 2.4207371548482293,
    "rsi_1h": 54.75742760436235,
    "rsi_4h": 22.279069767441854,
    "ema20_4h": 3958.4624456223064,
    "ema50_4h": 3998.459677116988,
    "ema20_1d": 4018.8683457352204,
    "ema50_1d": 4092.6278009862513,
    "atr_4h": 31.074285714285743,
    "macd_hist_4h": -10.285601946714301,
    "volume_ratio_24h": 2.4670190752603998,
    "support_level": 3850.48,
    "recent_low_4h_18": 3850.48,
    "recent_high_4h_36": 4129.81,
    "distance_to_support_pct": 0.8622301635120788,
    "binance_trade_url": "https://www.binance.com/en/trade/XAUT_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AXAUTUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=XAUT",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=XAUT",
    "invalidation": "跌破 3792.7228 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-07T12:00+00:00",
        "open": 4063.98,
        "high": 4065.2,
        "low": 4058.74,
        "close": 4059.36,
        "quote_volume": 3830803.858952,
        "trades": 12827
      },
      {
        "open_time_utc": "2026-11-07T16:00+00:00",
        "open": 4059.36,
        "high": 4064.72,
        "low": 4059.35,
        "close": 4064.72,
        "quote_volume": 3603435.686638,
        "trades": 4728
      },
      {
        "open_time_utc": "2026-11-07T20:00+00:00",
        "open": 4064.72,
        "high": 4065.44,
        "low": 4061.9,
        "close": 4063.5,
        "quote_volume": 3845226.086421,
        "trades": 4502
      },
      {
        "open_time_utc": "2026-11-08T00:00+00:00",
        "open": 4063.49,
        "high": 4064.8,
        "low": 4059.55,
        "close": 4059.89,
        "quote_volume": 4392549.147241,
        "trades": 6286
      },
      {
        "open_time_utc": "2026-11-08T04:00+00:00",
        "open": 4059.89,
        "high": 4061.37,
        "low": 4057.53,
        "close": 4057.72,
        "quote_volume": 3774391.445779,
        "trades": 5572
      },
      {
        "open_time_utc": "2026-11-08T08:00+00:00",
        "open": 4057.71,
        "high": 4061.16,
        "low": 4057.71,
        "close": 4058.96,
        "quote_volume": 3264417.982487,
        "trades": 4061
      },
      {
        "open_time_utc": "2026-11-08T12:00+00:00",
        "open": 4058.96,
        "high": 4059.29,
        "low": 4052.87,
        "close": 4055.34,
        "quote_volume": 3617719.077884,
        "trades": 5650
      },
      {
        "open_time_utc": "2026-11-08T16:00+00:00",
        "open": 4055.34,
        "high": 4061.95,
        "low": 4050.83,
        "close": 4061.24,
        "quote_volume": 3467419.327963,
        "trades": 5254
      },
      {
        "open_time_utc": "2026-11-08T20:00+00:00",
        "open": 4061.24,
        "high": 4066.33,
        "low": 4035.14,
        "close": 4049.42,
        "quote_volume": 7172729.681498,
        "trades": 16281
      },
      {
        "open_time_utc": "2026-11-09T00:00+00:00",
        "open": 4049.41,
        "high": 4120.72,
        "low": 4049.41,
        "close": 4104.82,
        "quote_volume": 8687512.088065,
        "trades": 24680
      },
      {
        "open_time_utc": "2026-11-09T04:00+00:00",
        "open": 4104.82,
        "high": 4120.18,
        "low": 4072.45,
        "close": 4073.71,
        "quote_volume": 3811941.872391,
        "trades": 12591
      },
      {
        "open_time_utc": "2026-11-09T08:00+00:00",
        "open": 4073.83,
        "high": 4100.47,
        "low": 4073.83,
        "close": 4096.57,
        "quote_volume": 2947383.373334,
        "trades": 10881
      },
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
        "price_usd": 3883.68,
        "pct_24h": -1.429,
        "volume_24h": 55237355.560414,
        "last_updated": null,
        "fetched_at_utc": "2026-11-13T12:06:25+00:00",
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
        "price_usd": 3882.03,
        "pct_24h": -1.38899,
        "volume_24h": 322608626.0,
        "last_updated": "2026-11-13T12:05:54.000Z",
        "fetched_at_utc": "2026-11-13T12:06:25+00:00",
        "price_diff_pct": 0.042485477691252535,
        "pct_24h_diff": 0.0400100000000001,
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
        "fetched_at_utc": "2026-11-13T12:06:25+00:00",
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
    "symbol": "SUIUSDT",
    "base_asset": "SUI",
    "price": 0.8025,
    "score": 1.3387962639797273,
    "setup": "趋势中，等回调入场",
    "verdict": "只观察",
    "entry_low": 0.7809824999999999,
    "entry_high": 0.7973767857142857,
    "stop_loss": 0.7540174999999999,
    "take_profit_1": 0.865451,
    "take_profit_2": 0.90006904,
    "risk_reward_1": 2.169132792979459,
    "risk_reward_2": 3.153658683242931,
    "pct_24h": 0.187,
    "pct_3d": -3.603603603603611,
    "pct_7d": -7.289741219963042,
    "quote_volume_24h": 36520003.61599,
    "trades_24h": 293838,
    "high_low_range_24h": 5.5911169170477,
    "rsi_1h": 49.297573435504475,
    "rsi_4h": 39.69849246231153,
    "ema20_4h": 0.8152727789683912,
    "ema50_4h": 0.8389544000676219,
    "ema20_1d": 0.8824190635366599,
    "ema50_1d": 0.9224445644019134,
    "atr_4h": 0.020492857142857163,
    "macd_hist_4h": -0.0014493107288406637,
    "volume_ratio_24h": 1.7006789931908946,
    "support_level": 0.7655,
    "recent_low_4h_18": 0.7655,
    "recent_high_4h_36": 0.8698,
    "distance_to_support_pct": 4.833442194644033,
    "binance_trade_url": "https://www.binance.com/en/trade/SUI_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ASUIUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=SUI",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=SUI",
    "invalidation": "跌破 0.7540175 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-07T12:00+00:00",
        "open": 0.8616,
        "high": 0.8653,
        "low": 0.8551,
        "close": 0.8578,
        "quote_volume": 2627673.18637,
        "trades": 17256
      },
      {
        "open_time_utc": "2026-11-07T16:00+00:00",
        "open": 0.8577,
        "high": 0.8631,
        "low": 0.8563,
        "close": 0.8597,
        "quote_volume": 1278322.42361,
        "trades": 11437
      },
      {
        "open_time_utc": "2026-11-07T20:00+00:00",
        "open": 0.8596,
        "high": 0.8603,
        "low": 0.8471,
        "close": 0.8569,
        "quote_volume": 1981876.82703,
        "trades": 17021
      },
      {
        "open_time_utc": "2026-11-08T00:00+00:00",
        "open": 0.8568,
        "high": 0.8568,
        "low": 0.8482,
        "close": 0.8521,
        "quote_volume": 1312303.02517,
        "trades": 11695
      },
      {
        "open_time_utc": "2026-11-08T04:00+00:00",
        "open": 0.8521,
        "high": 0.8561,
        "low": 0.8497,
        "close": 0.8545,
        "quote_volume": 2311756.12026,
        "trades": 10440
      },
      {
        "open_time_utc": "2026-11-08T08:00+00:00",
        "open": 0.8544,
        "high": 0.8546,
        "low": 0.847,
        "close": 0.8536,
        "quote_volume": 2642844.09818,
        "trades": 15550
      },
      {
        "open_time_utc": "2026-11-08T12:00+00:00",
        "open": 0.8537,
        "high": 0.8593,
        "low": 0.8457,
        "close": 0.852,
        "quote_volume": 2719953.69288,
        "trades": 19588
      },
      {
        "open_time_utc": "2026-11-08T16:00+00:00",
        "open": 0.8521,
        "high": 0.854,
        "low": 0.8406,
        "close": 0.849,
        "quote_volume": 2282952.68414,
        "trades": 16331
      },
      {
        "open_time_utc": "2026-11-08T20:00+00:00",
        "open": 0.8489,
        "high": 0.8489,
        "low": 0.8,
        "close": 0.8211,
        "quote_volume": 10138169.48161,
        "trades": 76558
      },
      {
        "open_time_utc": "2026-11-09T00:00+00:00",
        "open": 0.8212,
        "high": 0.8439,
        "low": 0.8185,
        "close": 0.8341,
        "quote_volume": 3947760.11479,
        "trades": 38555
      },
      {
        "open_time_utc": "2026-11-09T04:00+00:00",
        "open": 0.8342,
        "high": 0.8383,
        "low": 0.8061,
        "close": 0.8096,
        "quote_volume": 6739275.31741,
        "trades": 39979
      },
      {
        "open_time_utc": "2026-11-09T08:00+00:00",
        "open": 0.8097,
        "high": 0.8345,
        "low": 0.8087,
        "close": 0.825,
        "quote_volume": 3746878.68643,
        "trades": 34955
      },
      {
        "open_time_utc": "2026-11-09T12:00+00:00",
        "open": 0.825,
        "high": 0.8698,
        "low": 0.8244,
        "close": 0.8676,
        "quote_volume": 6941857.53496,
        "trades": 54339
      },
      {
        "open_time_utc": "2026-11-09T16:00+00:00",
        "open": 0.8676,
        "high": 0.869,
        "low": 0.8432,
        "close": 0.8503,
        "quote_volume": 4256177.85381,
        "trades": 36287
      },
      {
        "open_time_utc": "2026-11-09T20:00+00:00",
        "open": 0.8502,
        "high": 0.8547,
        "low": 0.8412,
        "close": 0.8455,
        "quote_volume": 2249928.22127,
        "trades": 20746
      },
      {
        "open_time_utc": "2026-11-10T00:00+00:00",
        "open": 0.8454,
        "high": 0.8468,
        "low": 0.8372,
        "close": 0.842,
        "quote_volume": 2291464.2609,
        "trades": 19724
      },
      {
        "open_time_utc": "2026-11-10T04:00+00:00",
        "open": 0.842,
        "high": 0.8516,
        "low": 0.8408,
        "close": 0.8495,
        "quote_volume": 2983747.54345,
        "trades": 20777
      },
      {
        "open_time_utc": "2026-11-10T08:00+00:00",
        "open": 0.8494,
        "high": 0.8513,
        "low": 0.8283,
        "close": 0.8323,
        "quote_volume": 3916579.57514,
        "trades": 33047
      },
      {
        "open_time_utc": "2026-11-10T12:00+00:00",
        "open": 0.8324,
        "high": 0.8465,
        "low": 0.8013,
        "close": 0.8137,
        "quote_volume": 9629765.08379,
        "trades": 77602
      },
      {
        "open_time_utc": "2026-11-10T16:00+00:00",
        "open": 0.8136,
        "high": 0.8198,
        "low": 0.8033,
        "close": 0.818,
        "quote_volume": 5762804.85661,
        "trades": 54151
      },
      {
        "open_time_utc": "2026-11-10T20:00+00:00",
        "open": 0.818,
        "high": 0.8259,
        "low": 0.8149,
        "close": 0.8239,
        "quote_volume": 2414442.57848,
        "trades": 22671
      },
      {
        "open_time_utc": "2026-11-11T00:00+00:00",
        "open": 0.8238,
        "high": 0.8375,
        "low": 0.8205,
        "close": 0.8312,
        "quote_volume": 2918801.26327,
        "trades": 22086
      },
      {
        "open_time_utc": "2026-11-11T04:00+00:00",
        "open": 0.8312,
        "high": 0.8331,
        "low": 0.8165,
        "close": 0.827,
        "quote_volume": 2965116.68438,
        "trades": 22217
      },
      {
        "open_time_utc": "2026-11-11T08:00+00:00",
        "open": 0.827,
        "high": 0.8355,
        "low": 0.8219,
        "close": 0.8339,
        "quote_volume": 2473346.45846,
        "trades": 26724
      },
      {
        "open_time_utc": "2026-11-11T12:00+00:00",
        "open": 0.834,
        "high": 0.8492,
        "low": 0.8276,
        "close": 0.8437,
        "quote_volume": 5069441.789,
        "trades": 41812
      },
      {
        "open_time_utc": "2026-11-11T16:00+00:00",
        "open": 0.8436,
        "high": 0.8541,
        "low": 0.8337,
        "close": 0.8376,
        "quote_volume": 3392899.38034,
        "trades": 28749
      },
      {
        "open_time_utc": "2026-11-11T20:00+00:00",
        "open": 0.8377,
        "high": 0.8407,
        "low": 0.8096,
        "close": 0.8223,
        "quote_volume": 3591787.21964,
        "trades": 34394
      },
      {
        "open_time_utc": "2026-11-12T00:00+00:00",
        "open": 0.8222,
        "high": 0.8272,
        "low": 0.8164,
        "close": 0.82,
        "quote_volume": 2057251.27186,
        "trades": 23345
      },
      {
        "open_time_utc": "2026-11-12T04:00+00:00",
        "open": 0.8201,
        "high": 0.8215,
        "low": 0.8097,
        "close": 0.8142,
        "quote_volume": 2465419.20614,
        "trades": 15549
      },
      {
        "open_time_utc": "2026-11-12T08:00+00:00",
        "open": 0.8141,
        "high": 0.8194,
        "low": 0.7993,
        "close": 0.8051,
        "quote_volume": 3704499.25112,
        "trades": 24960
      },
      {
        "open_time_utc": "2026-11-12T12:00+00:00",
        "open": 0.805,
        "high": 0.8075,
        "low": 0.7824,
        "close": 0.7949,
        "quote_volume": 10758894.58514,
        "trades": 80569
      },
      {
        "open_time_utc": "2026-11-12T16:00+00:00",
        "open": 0.7948,
        "high": 0.8062,
        "low": 0.7928,
        "close": 0.8046,
        "quote_volume": 3572413.57029,
        "trades": 34489
      },
      {
        "open_time_utc": "2026-11-12T20:00+00:00",
        "open": 0.8047,
        "high": 0.8081,
        "low": 0.7992,
        "close": 0.8057,
        "quote_volume": 2872987.74363,
        "trades": 22256
      },
      {
        "open_time_utc": "2026-11-13T00:00+00:00",
        "open": 0.8056,
        "high": 0.8083,
        "low": 0.7656,
        "close": 0.7747,
        "quote_volume": 6731849.43524,
        "trades": 64578
      },
      {
        "open_time_utc": "2026-11-13T04:00+00:00",
        "open": 0.7747,
        "high": 0.8043,
        "low": 0.7655,
        "close": 0.7967,
        "quote_volume": 9426710.91457,
        "trades": 63488
      },
      {
        "open_time_utc": "2026-11-13T08:00+00:00",
        "open": 0.7968,
        "high": 0.8065,
        "low": 0.7945,
        "close": 0.8025,
        "quote_volume": 3208363.79552,
        "trades": 29409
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
        "provider_asset_id": "SUIUSDT",
        "provider_symbol": "SUIUSDT",
        "price_usd": 0.8025,
        "pct_24h": 0.187,
        "volume_24h": 36520003.61599,
        "last_updated": null,
        "fetched_at_utc": "2026-11-13T12:06:25+00:00",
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
        "provider_asset_id": "sui",
        "provider_symbol": "SUI",
        "price_usd": 0.804097,
        "pct_24h": 0.23028,
        "volume_24h": 398749150.0,
        "last_updated": "2026-11-13T12:05:54.000Z",
        "fetched_at_utc": "2026-11-13T12:06:25+00:00",
        "price_diff_pct": 0.19900311526479247,
        "pct_24h_diff": 0.04328000000000001,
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
        "provider_symbol": "SUI",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-11-13T12:06:25+00:00",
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
