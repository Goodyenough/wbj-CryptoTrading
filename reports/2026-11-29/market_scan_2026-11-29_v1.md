---
created: 2026-11-29 20:06:07 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: 8ad9020406c6
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-11-29 20:06:07 CST
- Run ID：`20261129_120502_ceffda32`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：8ad9020406c6
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-11-29T12:05:14.453000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-1.3990188948841853; ETH 7d=-2.2679947556699886.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=zcash&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- WLFIUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=world-liberty-financial&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `SOL` | `REJECT` | 回踩支撑/4h EMA 附近 | 69.2582 - 69.9290 | 68.0832 | 78.0876 | 81.2111 或跌破 4h 关键支撑 | 5.62-7.69 | 只观察 |
| 2 | `XRP` | `REJECT` | 回踩支撑/4h EMA 附近 | 0.91663 - 0.92475 | 0.90108 | 1.0209 | 1.0617 或跌破 4h 关键支撑 | 5.11-7.19 | 只观察 |
| 3 | `BTC` | `REJECT` | 回踩支撑/4h EMA 附近 | 58,353.47 - 58,798.18 | 57,363.44 | 64,280.10 | 66,851.31 或跌破 4h 关键支撑 | 4.71-6.83 | 只观察 |
| 4 | `BNB` | `REJECT` | 回踩支撑/4h EMA 附近 | 541.56 - 545.13 | 532.37 | 584.42 | 607.80 或跌破 4h 关键支撑 | 3.74-5.87 | 只观察 |
| 5 | `ETH` | `REJECT` | 回踩支撑/4h EMA 附近 | 1,606.44 - 1,622.00 | 1,579.18 | 1,835.84 | 1,909.28 或跌破 4h 关键支撑 | 6.33-8.42 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `SOL` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.17% | 0.06 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `XRP` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.21% | 0.05 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `BTC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.15% | 0.07 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `BNB` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.15% | 0.03 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `ETH` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.15% | 0.01 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. SOL `SOLUSDT`

![SOLUSDT evidence chart](charts/8ad9020406c6_SOLUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -0.89%，7d +0.38%，4h RSI 23.28，24h 成交额 $101.8M。
- 交易失效条件：跌破 68.0832 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | SOLUSDT | 70.5000 | -0.89% | $101.8M | 0.00% | 0.00 pts | 2026-11-29T12:05:44+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | solana | 70.3800 | -0.83% | $1.45B | 0.17% | 0.06 pts | 2026-11-29T12:04:50.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-29T12:05:44+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 70.5000 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -0.89% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +0.38% | 判断短线趋势是否延续 |
| 4h EMA20 | 70.9900 | 判断短期趋势支撑 |
| 4h EMA50 | 71.4490 | 判断中期趋势支撑 |
| 1d EMA20 | 75.5682 | 判断日线趋势 |
| 1d EMA50 | 85.7120 | 判断日线趋势 |
| 4h RSI14 | 23.28 | 判断是否过热/过弱 |
| 4h ATR14 | 1.1557 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 69.1200 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 78.4800 | TP/压力参考 |
| 支撑位 | 69.1200 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `69.1200`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `69.2582 - 69.9290`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `68.0832`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `78.0876`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `81.2111`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-27T20:00+00:00 | 72.0500 | 72.1500 | 71.2600 | 71.6600 | $11.2M | 40148 |
| 2026-11-28T00:00+00:00 | 71.6500 | 72.2800 | 71.5300 | 71.7200 | $16.8M | 43141 |
| 2026-11-28T04:00+00:00 | 71.7200 | 71.8100 | 70.7600 | 71.2700 | $17.3M | 61251 |
| 2026-11-28T08:00+00:00 | 71.2600 | 71.2900 | 70.4800 | 70.9500 | $16.9M | 48521 |
| 2026-11-28T12:00+00:00 | 70.9600 | 71.2000 | 70.1300 | 70.7000 | $12.2M | 52569 |
| 2026-11-28T16:00+00:00 | 70.6900 | 70.8400 | 70.0700 | 70.5500 | $11.9M | 39781 |
| 2026-11-28T20:00+00:00 | 70.5600 | 70.7500 | 70.0700 | 70.5300 | $12.3M | 35449 |
| 2026-11-29T00:00+00:00 | 70.5300 | 70.7600 | 70.1200 | 70.3600 | $13.4M | 37863 |
| 2026-11-29T04:00+00:00 | 70.3700 | 71.2200 | 70.2500 | 70.7400 | $17.5M | 43372 |
| 2026-11-29T08:00+00:00 | 70.7300 | 70.9000 | 69.1200 | 70.5000 | $34.7M | 108918 |

### 2. XRP `XRPUSDT`

![XRPUSDT evidence chart](charts/8ad9020406c6_XRPUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -1.65%，7d +0.43%，4h RSI 28.21，24h 成交额 $45.0M。
- 交易失效条件：跌破 0.901078 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/XRP_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AXRPUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=XRP)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=XRP)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | XRPUSDT | 0.92700 | -1.65% | $45.0M | 0.00% | 0.00 pts | 2026-11-29T12:05:44+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ripple | 0.92509 | -1.60% | $870.0M | 0.21% | 0.05 pts | 2026-11-29T12:04:50.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-29T12:05:44+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.92700 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -1.65% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +0.43% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.94171 | 判断短期趋势支撑 |
| 4h EMA50 | 0.94586 | 判断中期趋势支撑 |
| 1d EMA20 | 0.99394 | 判断日线趋势 |
| 1d EMA50 | 1.1190 | 判断日线趋势 |
| 4h RSI14 | 28.21 | 判断是否过热/过弱 |
| 4h ATR14 | 0.01421 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.91480 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1.0260 | TP/压力参考 |
| 支撑位 | 0.91480 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.91480`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.91663 - 0.92475`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.90108`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1.0209`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1.0617`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-27T20:00+00:00 | 0.95110 | 0.95130 | 0.94170 | 0.94890 | $8.3M | 33564 |
| 2026-11-28T00:00+00:00 | 0.94890 | 0.95580 | 0.94670 | 0.95020 | $9.6M | 26222 |
| 2026-11-28T04:00+00:00 | 0.95030 | 0.95260 | 0.93910 | 0.94510 | $9.9M | 46459 |
| 2026-11-28T08:00+00:00 | 0.94500 | 0.94550 | 0.93560 | 0.93980 | $6.0M | 29063 |
| 2026-11-28T12:00+00:00 | 0.93980 | 0.94370 | 0.93280 | 0.94210 | $6.8M | 35003 |
| 2026-11-28T16:00+00:00 | 0.94200 | 0.94270 | 0.93480 | 0.93820 | $3.8M | 21348 |
| 2026-11-28T20:00+00:00 | 0.93820 | 0.94370 | 0.93330 | 0.94000 | $6.6M | 25953 |
| 2026-11-29T00:00+00:00 | 0.94000 | 0.94140 | 0.93460 | 0.93520 | $4.5M | 18227 |
| 2026-11-29T04:00+00:00 | 0.93520 | 0.93680 | 0.93020 | 0.93140 | $7.0M | 25771 |
| 2026-11-29T08:00+00:00 | 0.93140 | 0.93140 | 0.91480 | 0.92700 | $16.4M | 61051 |

### 3. BTC `BTCUSDT`

![BTCUSDT evidence chart](charts/8ad9020406c6_BTCUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -0.47%，7d -2.89%，4h RSI 19.77，24h 成交额 $639.7M。
- 交易失效条件：跌破 57363.445 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | BTCUSDT | 59,092.23 | -0.47% | $639.7M | 0.00% | 0.00 pts | 2026-11-29T12:05:44+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | bitcoin | 59,002.00 | -0.40% | $14.13B | 0.15% | 0.07 pts | 2026-11-29T12:04:50.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-29T12:05:44+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 59,092.23 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -0.47% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -2.89% | 判断短线趋势是否延续 |
| 4h EMA20 | 59,834.61 | 判断短期趋势支撑 |
| 4h EMA50 | 60,739.71 | 判断中期趋势支撑 |
| 1d EMA20 | 64,399.59 | 判断日线趋势 |
| 1d EMA50 | 70,638.01 | 判断日线趋势 |
| 4h RSI14 | 19.77 | 判断是否过热/过弱 |
| 4h ATR14 | 801.68 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 58,237.00 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 64,603.12 | TP/压力参考 |
| 支撑位 | 58,237.00 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `58,237.00`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `58,353.47 - 58,798.18`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `57,363.44`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `64,280.10`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `66,851.31`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-27T20:00+00:00 | 59,910.33 | 59,925.98 | 59,580.00 | 59,923.10 | $89.5M | 314377 |
| 2026-11-28T00:00+00:00 | 59,923.10 | 60,266.01 | 59,834.38 | 60,029.20 | $78.5M | 295475 |
| 2026-11-28T04:00+00:00 | 60,029.20 | 60,088.05 | 59,188.34 | 59,832.00 | $133.0M | 632174 |
| 2026-11-28T08:00+00:00 | 59,832.00 | 59,861.78 | 59,047.96 | 59,238.30 | $114.0M | 380083 |
| 2026-11-28T12:00+00:00 | 59,238.30 | 59,574.00 | 58,934.56 | 59,496.72 | $97.4M | 502993 |
| 2026-11-28T16:00+00:00 | 59,496.71 | 59,711.08 | 59,230.94 | 59,342.67 | $60.3M | 349392 |
| 2026-11-28T20:00+00:00 | 59,342.66 | 59,458.01 | 59,162.85 | 59,373.34 | $80.5M | 270683 |
| 2026-11-29T00:00+00:00 | 59,373.34 | 59,433.56 | 59,126.73 | 59,293.03 | $40.4M | 220693 |
| 2026-11-29T04:00+00:00 | 59,293.03 | 59,647.05 | 59,263.24 | 59,381.12 | $112.5M | 234540 |
| 2026-11-29T08:00+00:00 | 59,381.11 | 59,381.11 | 58,237.00 | 59,092.23 | $249.9M | 811679 |

### 4. BNB `BNBUSDT`

![BNBUSDT evidence chart](charts/8ad9020406c6_BNBUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -0.52%，7d -1.29%，4h RSI 27.04，24h 成交额 $41.3M。
- 交易失效条件：跌破 532.3728 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | BNBUSDT | 547.70 | -0.52% | $41.3M | 0.00% | 0.00 pts | 2026-11-29T12:05:44+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | binancecoin | 546.87 | -0.50% | $370.8M | 0.15% | 0.03 pts | 2026-11-29T12:04:50.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-29T12:05:44+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 547.70 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -0.52% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -1.29% | 判断短线趋势是否延续 |
| 4h EMA20 | 552.50 | 判断短期趋势支撑 |
| 4h EMA50 | 558.63 | 判断中期趋势支撑 |
| 1d EMA20 | 590.71 | 判断日线趋势 |
| 1d EMA50 | 645.66 | 判断日线趋势 |
| 4h RSI14 | 27.04 | 判断是否过热/过弱 |
| 4h ATR14 | 6.6457 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 540.48 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 587.36 | TP/压力参考 |
| 支撑位 | 540.48 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `540.48`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `541.56 - 545.13`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `532.37`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `584.42`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `607.80`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-27T20:00+00:00 | 554.05 | 554.96 | 550.65 | 554.72 | $3.6M | 37369 |
| 2026-11-28T00:00+00:00 | 554.72 | 557.15 | 553.50 | 555.36 | $3.7M | 34884 |
| 2026-11-28T04:00+00:00 | 555.37 | 556.09 | 547.92 | 552.14 | $11.4M | 95358 |
| 2026-11-28T08:00+00:00 | 552.15 | 552.50 | 548.01 | 549.54 | $6.4M | 69521 |
| 2026-11-28T12:00+00:00 | 549.53 | 553.42 | 548.28 | 552.49 | $8.1M | 65522 |
| 2026-11-28T16:00+00:00 | 552.49 | 554.30 | 550.42 | 550.47 | $5.0M | 49439 |
| 2026-11-28T20:00+00:00 | 550.48 | 552.90 | 549.51 | 552.27 | $4.9M | 32414 |
| 2026-11-29T00:00+00:00 | 552.28 | 553.10 | 549.77 | 550.88 | $6.4M | 31296 |
| 2026-11-29T04:00+00:00 | 550.89 | 553.35 | 550.29 | 551.08 | $4.5M | 29320 |
| 2026-11-29T08:00+00:00 | 551.08 | 551.28 | 540.48 | 547.70 | $12.3M | 108172 |

### 5. ETH `ETHUSDT`

![ETHUSDT evidence chart](charts/8ad9020406c6_ETHUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -0.83%，7d -4.04%，4h RSI 14.38，24h 成交额 $275.0M。
- 交易失效条件：跌破 1579.1816 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | ETHUSDT | 1,638.34 | -0.83% | $275.0M | 0.00% | 0.00 pts | 2026-11-29T12:05:44+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ethereum | 1,635.85 | -0.83% | $6.16B | 0.15% | 0.01 pts | 2026-11-29T12:04:50.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-29T12:05:44+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1,638.34 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -0.83% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -4.04% | 判断短线趋势是否延续 |
| 4h EMA20 | 1,666.01 | 判断短期趋势支撑 |
| 4h EMA50 | 1,697.60 | 判断中期趋势支撑 |
| 1d EMA20 | 1,815.69 | 判断日线趋势 |
| 1d EMA50 | 2,046.94 | 判断日线趋势 |
| 4h RSI14 | 14.38 | 判断是否过热/过弱 |
| 4h ATR14 | 26.8079 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 1,603.23 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1,845.07 | TP/压力参考 |
| 支撑位 | 1,603.23 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `1,603.23`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `1,606.44 - 1,622.00`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1,579.18`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1,835.84`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1,909.28`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-27T20:00+00:00 | 1,671.26 | 1,671.40 | 1,653.96 | 1,662.48 | $59.4M | 153755 |
| 2026-11-28T00:00+00:00 | 1,662.48 | 1,672.80 | 1,659.76 | 1,665.99 | $41.8M | 145250 |
| 2026-11-28T04:00+00:00 | 1,665.98 | 1,667.84 | 1,640.00 | 1,657.87 | $64.2M | 287539 |
| 2026-11-28T08:00+00:00 | 1,657.92 | 1,659.19 | 1,640.91 | 1,648.54 | $71.0M | 273282 |
| 2026-11-28T12:00+00:00 | 1,648.53 | 1,654.52 | 1,634.62 | 1,650.94 | $53.3M | 286481 |
| 2026-11-28T16:00+00:00 | 1,650.92 | 1,657.25 | 1,642.79 | 1,647.01 | $47.6M | 204013 |
| 2026-11-28T20:00+00:00 | 1,647.00 | 1,649.96 | 1,637.82 | 1,647.40 | $27.3M | 128570 |
| 2026-11-29T00:00+00:00 | 1,647.39 | 1,648.69 | 1,637.80 | 1,643.49 | $17.6M | 92138 |
| 2026-11-29T04:00+00:00 | 1,643.49 | 1,656.09 | 1,641.48 | 1,648.62 | $27.6M | 130657 |
| 2026-11-29T08:00+00:00 | 1,648.61 | 1,648.61 | 1,603.23 | 1,638.34 | $103.8M | 458921 |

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
    "symbol": "SOLUSDT",
    "base_asset": "SOL",
    "price": 70.5,
    "score": 7.455647022492176,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 69.25824,
    "entry_high": 69.929,
    "stop_loss": 68.0832,
    "take_profit_1": 78.08760000000001,
    "take_profit_2": 81.211104,
    "risk_reward_1": 5.62358814104688,
    "risk_reward_2": 7.691558639318886,
    "pct_24h": -0.887,
    "pct_3d": -0.6622516556291425,
    "pct_7d": 0.3844510892780706,
    "quote_volume_24h": 101805154.66318,
    "trades_24h": 317054,
    "high_low_range_24h": 3.038194444444442,
    "rsi_1h": 52.20588235294127,
    "rsi_4h": 23.277909738717383,
    "ema20_4h": 70.98996416199803,
    "ema50_4h": 71.44900203265455,
    "ema20_1d": 75.56824033426699,
    "ema50_1d": 85.71200409317294,
    "atr_4h": 1.1557142857142881,
    "macd_hist_4h": -0.15480350400349688,
    "volume_ratio_24h": 0.5460758599172025,
    "support_level": 69.12,
    "recent_low_4h_18": 69.12,
    "recent_high_4h_36": 78.48,
    "distance_to_support_pct": 1.996527777777768,
    "binance_trade_url": "https://www.binance.com/en/trade/SOL_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ASOLUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=SOL",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=SOL",
    "invalidation": "跌破 68.0832 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
        "price_usd": 70.5,
        "pct_24h": -0.887,
        "volume_24h": 101805154.66318,
        "last_updated": null,
        "fetched_at_utc": "2026-11-29T12:05:44+00:00",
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
        "price_usd": 70.38,
        "pct_24h": -0.8275,
        "volume_24h": 1449267291.0,
        "last_updated": "2026-11-29T12:04:50.000Z",
        "fetched_at_utc": "2026-11-29T12:05:44+00:00",
        "price_diff_pct": 0.17021276595745327,
        "pct_24h_diff": 0.0595,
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
        "fetched_at_utc": "2026-11-29T12:05:44+00:00",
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
    "price": 0.927,
    "score": 5.537277197173953,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 0.9166295999999999,
    "entry_high": 0.92475,
    "stop_loss": 0.9010779999999999,
    "take_profit_1": 1.02087,
    "take_profit_2": 1.0617048,
    "risk_reward_1": 5.108159373438454,
    "risk_reward_2": 7.190313994635904,
    "pct_24h": -1.647,
    "pct_3d": -2.544154751892347,
    "pct_7d": 0.43336944745395733,
    "quote_volume_24h": 44987117.86673,
    "trades_24h": 186749,
    "high_low_range_24h": 3.159160472234368,
    "rsi_1h": 36.778846153846374,
    "rsi_4h": 28.211586901763283,
    "ema20_4h": 0.9417058203888772,
    "ema50_4h": 0.9458598206639486,
    "ema20_1d": 0.993938632124981,
    "ema50_1d": 1.1189522444204947,
    "atr_4h": 0.01421428571428572,
    "macd_hist_4h": -0.0031835629998064182,
    "volume_ratio_24h": 0.4415389404946709,
    "support_level": 0.9148,
    "recent_low_4h_18": 0.9148,
    "recent_high_4h_36": 1.026,
    "distance_to_support_pct": 1.3336248360297454,
    "binance_trade_url": "https://www.binance.com/en/trade/XRP_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AXRPUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=XRP",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=XRP",
    "invalidation": "跌破 0.901078 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-25T12:00+00:00",
        "open": 0.9089,
        "high": 0.9137,
        "low": 0.8889,
        "close": 0.9027,
        "quote_volume": 27082356.61081,
        "trades": 125280
      },
      {
        "open_time_utc": "2026-11-25T16:00+00:00",
        "open": 0.9026,
        "high": 0.9474,
        "low": 0.8982,
        "close": 0.9392,
        "quote_volume": 21854751.21951,
        "trades": 121563
      },
      {
        "open_time_utc": "2026-11-25T20:00+00:00",
        "open": 0.9392,
        "high": 0.9489,
        "low": 0.9325,
        "close": 0.9379,
        "quote_volume": 14978857.23754,
        "trades": 58823
      },
      {
        "open_time_utc": "2026-11-26T00:00+00:00",
        "open": 0.9378,
        "high": 0.9609,
        "low": 0.9365,
        "close": 0.9576,
        "quote_volume": 20974415.72537,
        "trades": 72235
      },
      {
        "open_time_utc": "2026-11-26T04:00+00:00",
        "open": 0.9576,
        "high": 0.9638,
        "low": 0.9491,
        "close": 0.9532,
        "quote_volume": 12825371.89759,
        "trades": 53378
      },
      {
        "open_time_utc": "2026-11-26T08:00+00:00",
        "open": 0.9532,
        "high": 0.96,
        "low": 0.9476,
        "close": 0.9524,
        "quote_volume": 8035424.56184,
        "trades": 46710
      },
      {
        "open_time_utc": "2026-11-26T12:00+00:00",
        "open": 0.9523,
        "high": 0.9565,
        "low": 0.9338,
        "close": 0.9477,
        "quote_volume": 17746365.87052,
        "trades": 82122
      },
      {
        "open_time_utc": "2026-11-26T16:00+00:00",
        "open": 0.9478,
        "high": 0.9578,
        "low": 0.9462,
        "close": 0.9529,
        "quote_volume": 7070392.09613,
        "trades": 45757
      },
      {
        "open_time_utc": "2026-11-26T20:00+00:00",
        "open": 0.9529,
        "high": 0.9559,
        "low": 0.9417,
        "close": 0.9438,
        "quote_volume": 9381133.13592,
        "trades": 41553
      },
      {
        "open_time_utc": "2026-11-27T00:00+00:00",
        "open": 0.9439,
        "high": 0.9671,
        "low": 0.942,
        "close": 0.9616,
        "quote_volume": 16517534.7993,
        "trades": 66427
      },
      {
        "open_time_utc": "2026-11-27T04:00+00:00",
        "open": 0.9615,
        "high": 0.9812,
        "low": 0.9579,
        "close": 0.9786,
        "quote_volume": 16455402.55585,
        "trades": 56687
      },
      {
        "open_time_utc": "2026-11-27T08:00+00:00",
        "open": 0.9785,
        "high": 0.9874,
        "low": 0.9735,
        "close": 0.9761,
        "quote_volume": 15851341.80682,
        "trades": 61196
      },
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
        "provider_asset_id": "XRPUSDT",
        "provider_symbol": "XRPUSDT",
        "price_usd": 0.927,
        "pct_24h": -1.647,
        "volume_24h": 44987117.86673,
        "last_updated": null,
        "fetched_at_utc": "2026-11-29T12:05:44+00:00",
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
        "price_usd": 0.925089,
        "pct_24h": -1.60036,
        "volume_24h": 870045006.0,
        "last_updated": "2026-11-29T12:04:50.000Z",
        "fetched_at_utc": "2026-11-29T12:05:44+00:00",
        "price_diff_pct": 0.2061488673139154,
        "pct_24h_diff": 0.046640000000000015,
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
        "fetched_at_utc": "2026-11-29T12:05:44+00:00",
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
    "price": 59092.23,
    "score": 1.2651965295049727,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 58353.474,
    "entry_high": 58798.1765,
    "stop_loss": 57363.445,
    "take_profit_1": 64280.104400000004,
    "take_profit_2": 66851.30857600001,
    "risk_reward_1": 4.705024805542645,
    "risk_reward_2": 6.825815024617891,
    "pct_24h": -0.468,
    "pct_3d": -2.849370254550032,
    "pct_7d": -2.8923480118825395,
    "quote_volume_24h": 639734253.574823,
    "trades_24h": 2379680,
    "high_low_range_24h": 2.5311743393375385,
    "rsi_1h": 45.654559926270416,
    "rsi_4h": 19.77438688972478,
    "ema20_4h": 59834.6140301799,
    "ema50_4h": 60739.708788680626,
    "ema20_1d": 64399.59445728338,
    "ema50_1d": 70638.01309951444,
    "atr_4h": 801.6807142857158,
    "macd_hist_4h": -100.45741660605333,
    "volume_ratio_24h": 0.5045216529573973,
    "support_level": 58237.0,
    "recent_low_4h_18": 58237.0,
    "recent_high_4h_36": 64603.12,
    "distance_to_support_pct": 1.4685337500214724,
    "binance_trade_url": "https://www.binance.com/en/trade/BTC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BTC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BTC",
    "invalidation": "跌破 57363.445 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
        "price_usd": 59092.23,
        "pct_24h": -0.468,
        "volume_24h": 639734253.574823,
        "last_updated": null,
        "fetched_at_utc": "2026-11-29T12:05:44+00:00",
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
        "price_usd": 59002.0,
        "pct_24h": -0.39594,
        "volume_24h": 14131701952.0,
        "last_updated": "2026-11-29T12:04:50.000Z",
        "fetched_at_utc": "2026-11-29T12:05:44+00:00",
        "price_diff_pct": 0.15269350978970195,
        "pct_24h_diff": 0.07206000000000001,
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
        "fetched_at_utc": "2026-11-29T12:05:44+00:00",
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
    "symbol": "BNBUSDT",
    "base_asset": "BNB",
    "price": 547.7,
    "score": -0.26212270826451345,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 541.56096,
    "entry_high": 545.1320000000001,
    "stop_loss": 532.3728,
    "take_profit_1": 584.4232000000001,
    "take_profit_2": 607.8001280000001,
    "risk_reward_1": 3.7432037383994983,
    "risk_reward_2": 5.873476172077161,
    "pct_24h": -0.522,
    "pct_3d": -0.8454477976718389,
    "pct_7d": -1.290415600331607,
    "quote_volume_24h": 41325306.61163,
    "trades_24h": 315563,
    "high_low_range_24h": 2.556986382474835,
    "rsi_1h": 42.84351145038169,
    "rsi_4h": 27.04286154794957,
    "ema20_4h": 552.5010917495695,
    "ema50_4h": 558.6294973472332,
    "ema20_1d": 590.7087143664215,
    "ema50_1d": 645.6626707354693,
    "atr_4h": 6.645714285714291,
    "macd_hist_4h": -0.6255130884581223,
    "volume_ratio_24h": 0.6757689476061874,
    "support_level": 540.48,
    "recent_low_4h_18": 540.48,
    "recent_high_4h_36": 587.36,
    "distance_to_support_pct": 1.3358496151568922,
    "binance_trade_url": "https://www.binance.com/en/trade/BNB_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABNBUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BNB",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BNB",
    "invalidation": "跌破 532.3728 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
        "price_usd": 547.7,
        "pct_24h": -0.522,
        "volume_24h": 41325306.61163,
        "last_updated": null,
        "fetched_at_utc": "2026-11-29T12:05:44+00:00",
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
        "price_usd": 546.87,
        "pct_24h": -0.49646,
        "volume_24h": 370831842.0,
        "last_updated": "2026-11-29T12:04:50.000Z",
        "fetched_at_utc": "2026-11-29T12:05:44+00:00",
        "price_diff_pct": 0.1515428154099034,
        "pct_24h_diff": 0.025540000000000007,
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
        "fetched_at_utc": "2026-11-29T12:05:44+00:00",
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
    "price": 1638.34,
    "score": -0.8629926616340278,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 1606.4364600000001,
    "entry_high": 1621.9955,
    "stop_loss": 1579.18155,
    "take_profit_1": 1835.84465,
    "take_profit_2": 1909.278436,
    "risk_reward_1": 6.326024713403372,
    "risk_reward_2": 8.422070974181704,
    "pct_24h": -0.832,
    "pct_3d": -3.9941400527395254,
    "pct_7d": -4.040250216713915,
    "quote_volume_24h": 274963336.697508,
    "trades_24h": 1289661,
    "high_low_range_24h": 3.369447926997382,
    "rsi_1h": 46.4518509408437,
    "rsi_4h": 14.381508362259368,
    "ema20_4h": 1666.0079964672416,
    "ema50_4h": 1697.5967487437224,
    "ema20_1d": 1815.6875812967323,
    "ema50_1d": 2046.9413208115554,
    "atr_4h": 26.807857142857138,
    "macd_hist_4h": -3.2875213697818584,
    "volume_ratio_24h": 0.5058374797342082,
    "support_level": 1603.23,
    "recent_low_4h_18": 1603.23,
    "recent_high_4h_36": 1845.07,
    "distance_to_support_pct": 2.189954030301333,
    "binance_trade_url": "https://www.binance.com/en/trade/ETH_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ETH",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ETH",
    "invalidation": "跌破 1579.1816 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
        "price_usd": 1638.34,
        "pct_24h": -0.832,
        "volume_24h": 274963336.697508,
        "last_updated": null,
        "fetched_at_utc": "2026-11-29T12:05:44+00:00",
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
        "price_usd": 1635.85,
        "pct_24h": -0.82647,
        "volume_24h": 6164144979.0,
        "last_updated": "2026-11-29T12:04:50.000Z",
        "fetched_at_utc": "2026-11-29T12:05:44+00:00",
        "price_diff_pct": 0.1519831048500317,
        "pct_24h_diff": 0.005529999999999924,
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
        "fetched_at_utc": "2026-11-29T12:05:44+00:00",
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
