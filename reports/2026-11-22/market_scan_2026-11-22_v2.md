---
created: 2026-11-22 20:05:58 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: 09aea264cfa3
report_version: v2
---

# Crypto 市场扫描报告 v2

- 报告时间：2026-11-22 20:05:58 CST
- Run ID：`20261122_120504_051f2b24`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v2
- 扫描 ID：09aea264cfa3
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-11-22T12:05:07.808000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-6.132860483242409; ETH 7d=-4.723603888763284.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ripple&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=zcash&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `BTC` | `REJECT` | 回踩支撑/4h EMA 附近 | 60,712.23 - 61,245.93 | 54,303.05 | 74,331.14 | 81,007.17 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 2 | `NEAR` | `REJECT` | 回踩支撑/4h EMA 附近 | 2.9689 - 2.9930 | 2.5117 | 3.9193 | 4.3885 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 3 | `SOL` | `REJECT` | 回踩支撑/4h EMA 附近 | 70.7221 - 70.8619 | 63.8970 | 84.5821 | 91.4772 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 4 | `ETH` | `REJECT` | 回踩支撑/4h EMA 附近 | 1,702.82 - 1,713.59 | 1,514.93 | 2,094.75 | 2,288.02 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 5 | `XRP` | `REJECT` | 趋势中，等回调入场 | 0.89993 - 0.92177 | 0.84710 | 1.0384 | 1.1021 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `BTC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.04% | 0.03 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `NEAR` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.20% | 0.30 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `SOL` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.07% | 0.01 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `ETH` | DEGRADED (DATA_WARNING) | UNCONFIRMED | n/a | n/a | EXTERNAL_PROVIDER_RATE_LIMITED, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `XRP` | DEGRADED (DATA_WARNING) | UNCONFIRMED | n/a | n/a | EXTERNAL_PROVIDER_RATE_LIMITED, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ripple&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. BTC `BTCUSDT`

![BTCUSDT evidence chart](charts/09aea264cfa3_BTCUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +5.08%，7d -6.79%，4h RSI 45.77，24h 成交额 $1.55B。
- 交易失效条件：跌破 54303.05 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | BTCUSDT | 61,062.74 | +5.08% | $1.55B | 0.00% | 0.00 pts | 2026-11-22T12:05:31+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | bitcoin | 61,037.00 | +5.06% | $36.80B | 0.04% | 0.03 pts | 2026-11-22T12:04:57.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-22T12:05:31+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 61,062.74 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +5.08% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -6.79% | 判断短线趋势是否延续 |
| 4h EMA20 | 60,591.05 | 判断短期趋势支撑 |
| 4h EMA50 | 63,383.59 | 判断中期趋势支撑 |
| 1d EMA20 | 68,582.66 | 判断日线趋势 |
| 1d EMA50 | 73,975.18 | 判断日线趋势 |
| 4h RSI14 | 45.77 | 判断是否过热/过弱 |
| 4h ATR14 | 1,713.13 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 55,130.00 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 65,696.16 | TP/压力参考 |
| 支撑位 | 60,591.05 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `60,591.05`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `60,712.23 - 61,245.93`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `54,303.05`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `74,331.14`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `81,007.17`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-20T20:00+00:00 | 58,558.66 | 59,410.63 | 58,200.00 | 58,951.51 | $354.8M | 692678 |
| 2026-11-21T00:00+00:00 | 58,951.51 | 59,248.06 | 56,400.00 | 56,740.43 | $557.9M | 863676 |
| 2026-11-21T04:00+00:00 | 56,740.43 | 58,672.05 | 55,130.00 | 57,997.00 | $1.02B | 1806519 |
| 2026-11-21T08:00+00:00 | 57,997.00 | 58,637.49 | 57,381.45 | 58,206.10 | $376.9M | 1097749 |
| 2026-11-21T12:00+00:00 | 58,206.10 | 60,996.00 | 58,140.00 | 59,943.70 | $580.8M | 881647 |
| 2026-11-21T16:00+00:00 | 59,940.17 | 60,477.98 | 59,783.45 | 60,364.02 | $151.4M | 385001 |
| 2026-11-21T20:00+00:00 | 60,364.02 | 60,568.01 | 59,988.00 | 60,215.77 | $128.8M | 199064 |
| 2026-11-22T00:00+00:00 | 60,215.78 | 60,352.16 | 59,129.99 | 59,359.98 | $165.6M | 577320 |
| 2026-11-22T04:00+00:00 | 59,359.99 | 59,668.02 | 58,768.51 | 59,170.02 | $168.3M | 784472 |
| 2026-11-22T08:00+00:00 | 59,170.03 | 61,365.24 | 59,086.00 | 61,062.74 | $352.8M | 1138425 |

### 2. NEAR `NEARUSDT`

![NEARUSDT evidence chart](charts/09aea264cfa3_NEARUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +8.10%，7d -6.55%，4h RSI 45.89，24h 成交额 $85.5M。
- 交易失效条件：跌破 2.51175 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | NEARUSDT | 2.9840 | +8.10% | $85.5M | 0.00% | 0.00 pts | 2026-11-22T12:05:31+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | near | 2.9900 | +7.80% | $491.5M | 0.20% | 0.30 pts | 2026-11-22T12:04:57.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-22T12:05:31+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 2.9840 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +8.10% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -6.55% | 判断短线趋势是否延续 |
| 4h EMA20 | 2.9630 | 判断短期趋势支撑 |
| 4h EMA50 | 3.1346 | 判断中期趋势支撑 |
| 1d EMA20 | 3.4771 | 判断日线趋势 |
| 1d EMA50 | 3.8082 | 判断日线趋势 |
| 4h RSI14 | 45.89 | 判断是否过热/过弱 |
| 4h ATR14 | 0.12464 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 2.5500 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 3.4770 | TP/压力参考 |
| 支撑位 | 2.9630 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `2.9630`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `2.9689 - 2.9930`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `2.5117`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `3.9193`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `4.3885`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-20T20:00+00:00 | 2.8350 | 2.8940 | 2.7640 | 2.8510 | $15.5M | 59949 |
| 2026-11-21T00:00+00:00 | 2.8510 | 2.8530 | 2.6100 | 2.6600 | $24.7M | 79306 |
| 2026-11-21T04:00+00:00 | 2.6600 | 2.7410 | 2.5500 | 2.6810 | $41.6M | 133283 |
| 2026-11-21T08:00+00:00 | 2.6800 | 2.8240 | 2.6420 | 2.7930 | $16.8M | 57831 |
| 2026-11-21T12:00+00:00 | 2.7930 | 2.9330 | 2.7680 | 2.8550 | $24.2M | 68405 |
| 2026-11-21T16:00+00:00 | 2.8550 | 2.8920 | 2.8320 | 2.8760 | $19.6M | 58003 |
| 2026-11-21T20:00+00:00 | 2.8750 | 2.9190 | 2.8710 | 2.8930 | $6.2M | 24273 |
| 2026-11-22T00:00+00:00 | 2.8920 | 2.9200 | 2.8500 | 2.8680 | $9.6M | 35472 |
| 2026-11-22T04:00+00:00 | 2.8670 | 2.8910 | 2.8460 | 2.8640 | $6.8M | 28449 |
| 2026-11-22T08:00+00:00 | 2.8630 | 3.0200 | 2.8600 | 2.9840 | $18.9M | 55325 |

### 3. SOL `SOLUSDT`

![SOLUSDT evidence chart](charts/09aea264cfa3_SOLUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +2.78%，7d -3.06%，4h RSI 42.60，24h 成交额 $170.4M。
- 交易失效条件：跌破 63.89695 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | SOLUSDT | 70.6500 | +2.78% | $170.4M | 0.00% | 0.00 pts | 2026-11-22T12:05:31+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | solana | 70.6000 | +2.79% | $2.31B | 0.07% | 0.01 pts | 2026-11-22T12:04:57.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-22T12:05:31+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 70.6500 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +2.78% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -3.06% | 判断短线趋势是否延续 |
| 4h EMA20 | 70.5809 | 判断短期趋势支撑 |
| 4h EMA50 | 73.2661 | 判断中期趋势支撑 |
| 1d EMA20 | 80.3279 | 判断日线趋势 |
| 1d EMA50 | 90.5167 | 判断日线趋势 |
| 4h RSI14 | 42.60 | 判断是否过热/过弱 |
| 4h ATR14 | 2.0686 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 64.8700 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 75.7800 | TP/压力参考 |
| 支撑位 | 70.5809 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `70.5809`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `70.7221 - 70.8619`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `63.8970`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `84.5821`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `91.4772`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-20T20:00+00:00 | 68.2100 | 69.6400 | 67.1500 | 68.8800 | $38.5M | 219332 |
| 2026-11-21T00:00+00:00 | 68.8700 | 69.2000 | 65.7700 | 66.2800 | $61.1M | 188292 |
| 2026-11-21T04:00+00:00 | 66.2800 | 68.5400 | 64.8700 | 67.4200 | $95.8M | 357766 |
| 2026-11-21T08:00+00:00 | 67.4100 | 69.4400 | 66.7000 | 68.8600 | $26.7M | 128534 |
| 2026-11-21T12:00+00:00 | 68.8600 | 71.1200 | 68.7300 | 70.4200 | $57.5M | 206254 |
| 2026-11-21T16:00+00:00 | 70.4200 | 70.9900 | 70.1200 | 70.6400 | $20.8M | 72169 |
| 2026-11-21T20:00+00:00 | 70.6300 | 70.7200 | 70.0300 | 70.3100 | $10.2M | 53893 |
| 2026-11-22T00:00+00:00 | 70.3100 | 70.5200 | 69.2000 | 69.4800 | $25.9M | 86260 |
| 2026-11-22T04:00+00:00 | 69.4900 | 69.8600 | 68.7400 | 69.1900 | $23.9M | 78654 |
| 2026-11-22T08:00+00:00 | 69.2000 | 70.9500 | 69.1700 | 70.6500 | $32.2M | 113139 |

### 4. ETH `ETHUSDT`

![ETHUSDT evidence chart](charts/09aea264cfa3_ETHUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +3.52%，7d -6.94%，4h RSI 45.35，24h 成交额 $502.9M。
- 交易失效条件：跌破 1514.93 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/ETH_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=ETH)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=ETH)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | ETHUSDT | 1,708.46 | +3.52% | $502.9M | 0.00% | 0.00 pts | 2026-11-22T12:05:31+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-22T12:05:31+00:00 | EXTERNAL_PROVIDER_RATE_LIMITED | Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429 |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-22T12:05:31+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1,708.46 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +3.52% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -6.94% | 判断短线趋势是否延续 |
| 4h EMA20 | 1,699.42 | 判断短期趋势支撑 |
| 4h EMA50 | 1,784.31 | 判断中期趋势支撑 |
| 1d EMA20 | 1,951.11 | 判断日线趋势 |
| 1d EMA50 | 2,164.30 | 判断日线趋势 |
| 4h RSI14 | 45.35 | 判断是否过热/过弱 |
| 4h ATR14 | 53.7536 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 1,538.00 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1,866.89 | TP/压力参考 |
| 支撑位 | 1,699.42 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `1,699.42`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `1,702.82 - 1,713.59`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1,514.93`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `2,094.75`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `2,288.02`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-20T20:00+00:00 | 1,607.98 | 1,632.69 | 1,586.50 | 1,623.09 | $179.0M | 779963 |
| 2026-11-21T00:00+00:00 | 1,623.10 | 1,629.46 | 1,555.55 | 1,572.29 | $186.9M | 652759 |
| 2026-11-21T04:00+00:00 | 1,572.28 | 1,657.19 | 1,538.00 | 1,630.93 | $355.9M | 1332570 |
| 2026-11-21T08:00+00:00 | 1,630.94 | 1,672.05 | 1,618.00 | 1,652.66 | $169.7M | 611372 |
| 2026-11-21T12:00+00:00 | 1,652.67 | 1,716.58 | 1,650.12 | 1,684.62 | $191.0M | 750340 |
| 2026-11-21T16:00+00:00 | 1,684.61 | 1,691.11 | 1,677.09 | 1,687.34 | $59.3M | 235663 |
| 2026-11-21T20:00+00:00 | 1,687.33 | 1,689.83 | 1,675.40 | 1,685.63 | $45.5M | 163308 |
| 2026-11-22T00:00+00:00 | 1,685.62 | 1,690.01 | 1,654.38 | 1,661.48 | $59.4M | 290022 |
| 2026-11-22T04:00+00:00 | 1,661.48 | 1,671.51 | 1,648.35 | 1,666.35 | $54.1M | 317380 |
| 2026-11-22T08:00+00:00 | 1,666.35 | 1,723.88 | 1,665.93 | 1,708.46 | $93.3M | 498351 |

### 5. XRP `XRPUSDT`

![XRPUSDT evidence chart](charts/09aea264cfa3_XRPUSDT.svg)

- 入选原因：趋势中，等回调入场；24h +2.97%，7d -4.08%，4h RSI 41.63，24h 成交额 $87.5M。
- 交易失效条件：跌破 0.8471 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ripple&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/XRP_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AXRPUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=XRP)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=XRP)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | XRPUSDT | 0.92860 | +2.97% | $87.5M | 0.00% | 0.00 pts | 2026-11-22T12:05:31+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-22T12:05:31+00:00 | EXTERNAL_PROVIDER_RATE_LIMITED | Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ripple&price_change_percentage=24h&per_page=1&page=1: HTTP 429 |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-22T12:05:31+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.92860 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +2.97% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -4.08% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.93227 | 判断短期趋势支撑 |
| 4h EMA50 | 0.96614 | 判断中期趋势支撑 |
| 1d EMA20 | 1.0498 | 判断日线趋势 |
| 1d EMA50 | 1.1775 | 判断日线趋势 |
| 4h RSI14 | 41.63 | 判断是否过热/过弱 |
| 4h ATR14 | 0.02731 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.86000 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1.0078 | TP/压力参考 |
| 支撑位 | 0.86000 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.86000`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.89993 - 0.92177`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.84710`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1.0384`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1.1021`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-20T20:00+00:00 | 0.89480 | 0.91800 | 0.88420 | 0.91070 | $25.2M | 91848 |
| 2026-11-21T00:00+00:00 | 0.91070 | 0.91440 | 0.87230 | 0.88150 | $32.1M | 111162 |
| 2026-11-21T04:00+00:00 | 0.88140 | 0.90390 | 0.86000 | 0.89160 | $41.0M | 175629 |
| 2026-11-21T08:00+00:00 | 0.89160 | 0.91270 | 0.88030 | 0.90360 | $15.7M | 80909 |
| 2026-11-21T12:00+00:00 | 0.90360 | 0.93480 | 0.90110 | 0.92400 | $23.2M | 101825 |
| 2026-11-21T16:00+00:00 | 0.92390 | 0.93890 | 0.92280 | 0.93740 | $11.7M | 44672 |
| 2026-11-21T20:00+00:00 | 0.93730 | 0.93790 | 0.92580 | 0.93210 | $11.8M | 37404 |
| 2026-11-22T00:00+00:00 | 0.93200 | 0.93450 | 0.91540 | 0.91910 | $13.9M | 53671 |
| 2026-11-22T04:00+00:00 | 0.91920 | 0.92320 | 0.91180 | 0.91570 | $9.5M | 45882 |
| 2026-11-22T08:00+00:00 | 0.91570 | 0.93880 | 0.91540 | 0.92860 | $17.2M | 72932 |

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
    "price": 61062.74,
    "score": 16.98466480122864,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 60712.23128854642,
    "entry_high": 61245.928219999994,
    "stop_loss": 54303.049999999996,
    "take_profit_1": 74331.13926281962,
    "take_profit_2": 81007.16901709282,
    "risk_reward_1": 2.0,
    "risk_reward_2": 2.999999999999999,
    "pct_24h": 5.082,
    "pct_3d": -4.407559322654786,
    "pct_7d": -6.787592101511175,
    "quote_volume_24h": 1547467147.0868974,
    "trades_24h": 3970956,
    "high_low_range_24h": 5.545153679265757,
    "rsi_1h": 56.765911472582076,
    "rsi_4h": 45.76522432794553,
    "ema20_4h": 60591.049190166086,
    "ema50_4h": 63383.58544908091,
    "ema20_1d": 68582.65792112988,
    "ema50_1d": 73975.17962211456,
    "atr_4h": 1713.1278571428572,
    "macd_hist_4h": 278.5671577289618,
    "volume_ratio_24h": 0.8813773298454908,
    "support_level": 60591.049190166086,
    "recent_low_4h_18": 55130.0,
    "recent_high_4h_36": 65696.16,
    "distance_to_support_pct": 0.7784826573203896,
    "binance_trade_url": "https://www.binance.com/en/trade/BTC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BTC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BTC",
    "invalidation": "跌破 54303.05 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-17T12:00+00:00",
        "open": 64995.54,
        "high": 65447.0,
        "low": 63336.0,
        "close": 64115.09,
        "quote_volume": 393048427.0919581,
        "trades": 1291319
      },
      {
        "open_time_utc": "2026-11-17T16:00+00:00",
        "open": 64115.08,
        "high": 64483.33,
        "low": 63455.71,
        "close": 63753.75,
        "quote_volume": 237471631.4567198,
        "trades": 888411
      },
      {
        "open_time_utc": "2026-11-17T20:00+00:00",
        "open": 63753.74,
        "high": 65268.0,
        "low": 63685.96,
        "close": 64947.35,
        "quote_volume": 252473028.8785906,
        "trades": 433224
      },
      {
        "open_time_utc": "2026-11-18T00:00+00:00",
        "open": 64947.36,
        "high": 65002.0,
        "low": 64136.0,
        "close": 64457.96,
        "quote_volume": 158661186.8133269,
        "trades": 590407
      },
      {
        "open_time_utc": "2026-11-18T04:00+00:00",
        "open": 64457.68,
        "high": 64952.92,
        "low": 64312.72,
        "close": 64884.01,
        "quote_volume": 133067328.8045551,
        "trades": 418114
      },
      {
        "open_time_utc": "2026-11-18T08:00+00:00",
        "open": 64884.0,
        "high": 64884.0,
        "low": 64120.0,
        "close": 64231.52,
        "quote_volume": 122764154.6675711,
        "trades": 414501
      },
      {
        "open_time_utc": "2026-11-18T12:00+00:00",
        "open": 64231.53,
        "high": 64392.01,
        "low": 63000.07,
        "close": 63122.53,
        "quote_volume": 284665488.5468348,
        "trades": 787770
      },
      {
        "open_time_utc": "2026-11-18T16:00+00:00",
        "open": 63122.53,
        "high": 63537.89,
        "low": 62279.36,
        "close": 62747.22,
        "quote_volume": 295579200.4522876,
        "trades": 700796
      },
      {
        "open_time_utc": "2026-11-18T20:00+00:00",
        "open": 62747.22,
        "high": 63300.0,
        "low": 62062.97,
        "close": 63068.22,
        "quote_volume": 194118005.8612901,
        "trades": 429728
      },
      {
        "open_time_utc": "2026-11-19T00:00+00:00",
        "open": 63068.21,
        "high": 63299.99,
        "low": 62388.72,
        "close": 63205.64,
        "quote_volume": 181640667.0886526,
        "trades": 1009527
      },
      {
        "open_time_utc": "2026-11-19T04:00+00:00",
        "open": 63205.65,
        "high": 63879.0,
        "low": 63204.0,
        "close": 63737.63,
        "quote_volume": 135298826.3574636,
        "trades": 482093
      },
      {
        "open_time_utc": "2026-11-19T08:00+00:00",
        "open": 63737.62,
        "high": 64080.8,
        "low": 63565.52,
        "close": 63947.59,
        "quote_volume": 134589924.5354316,
        "trades": 267834
      },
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
        "price_usd": 61062.74,
        "pct_24h": 5.082,
        "volume_24h": 1547467147.0868974,
        "last_updated": null,
        "fetched_at_utc": "2026-11-22T12:05:31+00:00",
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
        "price_usd": 61037.0,
        "pct_24h": 5.05648,
        "volume_24h": 36803070776.0,
        "last_updated": "2026-11-22T12:04:57.000Z",
        "fetched_at_utc": "2026-11-22T12:05:31+00:00",
        "price_diff_pct": 0.0421533655384576,
        "pct_24h_diff": 0.02552000000000021,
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
        "fetched_at_utc": "2026-11-22T12:05:31+00:00",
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
    "price": 2.984,
    "score": 13.788810161017327,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 2.968924358376745,
    "entry_high": 2.992952,
    "stop_loss": 2.5117499999999997,
    "take_profit_1": 3.9193145375651186,
    "take_profit_2": 4.388502716753491,
    "risk_reward_1": 2.0,
    "risk_reward_2": 2.999999999999999,
    "pct_24h": 8.099,
    "pct_3d": -12.33842538190364,
    "pct_7d": -6.545568430942694,
    "quote_volume_24h": 85470216.798,
    "trades_24h": 269768,
    "high_low_range_24h": 9.104046242774565,
    "rsi_1h": 66.16541353383452,
    "rsi_4h": 45.8852867830424,
    "ema20_4h": 2.962998361653438,
    "ema50_4h": 3.1345603084327283,
    "ema20_1d": 3.4771300688471922,
    "ema50_1d": 3.8082471943407765,
    "atr_4h": 0.12464285714285721,
    "macd_hist_4h": 0.014228960398080373,
    "volume_ratio_24h": 0.9982566993500844,
    "support_level": 2.962998361653438,
    "recent_low_4h_18": 2.55,
    "recent_high_4h_36": 3.477,
    "distance_to_support_pct": 0.7087968261596522,
    "binance_trade_url": "https://www.binance.com/en/trade/NEAR_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ANEARUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=NEAR",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=NEAR",
    "invalidation": "跌破 2.51175 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-17T12:00+00:00",
        "open": 3.287,
        "high": 3.313,
        "low": 3.097,
        "close": 3.173,
        "quote_volume": 20904304.729,
        "trades": 79221
      },
      {
        "open_time_utc": "2026-11-17T16:00+00:00",
        "open": 3.173,
        "high": 3.202,
        "low": 3.127,
        "close": 3.195,
        "quote_volume": 11418285.108,
        "trades": 42599
      },
      {
        "open_time_utc": "2026-11-17T20:00+00:00",
        "open": 3.195,
        "high": 3.406,
        "low": 3.187,
        "close": 3.396,
        "quote_volume": 20754861.9666,
        "trades": 80820
      },
      {
        "open_time_utc": "2026-11-18T00:00+00:00",
        "open": 3.395,
        "high": 3.413,
        "low": 3.343,
        "close": 3.387,
        "quote_volume": 11566165.4903,
        "trades": 45031
      },
      {
        "open_time_utc": "2026-11-18T04:00+00:00",
        "open": 3.386,
        "high": 3.43,
        "low": 3.357,
        "close": 3.371,
        "quote_volume": 8049828.3862,
        "trades": 33855
      },
      {
        "open_time_utc": "2026-11-18T08:00+00:00",
        "open": 3.37,
        "high": 3.377,
        "low": 3.312,
        "close": 3.35,
        "quote_volume": 9416777.1654,
        "trades": 45215
      },
      {
        "open_time_utc": "2026-11-18T12:00+00:00",
        "open": 3.35,
        "high": 3.376,
        "low": 3.196,
        "close": 3.211,
        "quote_volume": 17704698.3744,
        "trades": 50613
      },
      {
        "open_time_utc": "2026-11-18T16:00+00:00",
        "open": 3.21,
        "high": 3.297,
        "low": 3.167,
        "close": 3.237,
        "quote_volume": 10188523.0165,
        "trades": 35426
      },
      {
        "open_time_utc": "2026-11-18T20:00+00:00",
        "open": 3.236,
        "high": 3.342,
        "low": 3.211,
        "close": 3.303,
        "quote_volume": 8302097.3871,
        "trades": 28487
      },
      {
        "open_time_utc": "2026-11-19T00:00+00:00",
        "open": 3.302,
        "high": 3.402,
        "low": 3.264,
        "close": 3.386,
        "quote_volume": 11564538.6547,
        "trades": 42585
      },
      {
        "open_time_utc": "2026-11-19T04:00+00:00",
        "open": 3.386,
        "high": 3.446,
        "low": 3.371,
        "close": 3.43,
        "quote_volume": 13988560.049,
        "trades": 43923
      },
      {
        "open_time_utc": "2026-11-19T08:00+00:00",
        "open": 3.429,
        "high": 3.477,
        "low": 3.381,
        "close": 3.406,
        "quote_volume": 12832007.2505,
        "trades": 35774
      },
      {
        "open_time_utc": "2026-11-19T12:00+00:00",
        "open": 3.407,
        "high": 3.419,
        "low": 3.254,
        "close": 3.274,
        "quote_volume": 15209972.0781,
        "trades": 47782
      },
      {
        "open_time_utc": "2026-11-19T16:00+00:00",
        "open": 3.275,
        "high": 3.317,
        "low": 3.234,
        "close": 3.283,
        "quote_volume": 14586900.8823,
        "trades": 54120
      },
      {
        "open_time_utc": "2026-11-19T20:00+00:00",
        "open": 3.282,
        "high": 3.284,
        "low": 3.154,
        "close": 3.209,
        "quote_volume": 15114681.5323,
        "trades": 45914
      },
      {
        "open_time_utc": "2026-11-20T00:00+00:00",
        "open": 3.209,
        "high": 3.226,
        "low": 3.02,
        "close": 3.05,
        "quote_volume": 20966026.2656,
        "trades": 64854
      },
      {
        "open_time_utc": "2026-11-20T04:00+00:00",
        "open": 3.051,
        "high": 3.063,
        "low": 3.006,
        "close": 3.043,
        "quote_volume": 9940531.1629,
        "trades": 36315
      },
      {
        "open_time_utc": "2026-11-20T08:00+00:00",
        "open": 3.043,
        "high": 3.049,
        "low": 2.966,
        "close": 2.974,
        "quote_volume": 11291347.1333,
        "trades": 32258
      },
      {
        "open_time_utc": "2026-11-20T12:00+00:00",
        "open": 2.974,
        "high": 3.024,
        "low": 2.815,
        "close": 2.848,
        "quote_volume": 29579046.9706,
        "trades": 87946
      },
      {
        "open_time_utc": "2026-11-20T16:00+00:00",
        "open": 2.848,
        "high": 2.895,
        "low": 2.793,
        "close": 2.836,
        "quote_volume": 24751084.8194,
        "trades": 91674
      },
      {
        "open_time_utc": "2026-11-20T20:00+00:00",
        "open": 2.835,
        "high": 2.894,
        "low": 2.764,
        "close": 2.851,
        "quote_volume": 15505831.5428,
        "trades": 59949
      },
      {
        "open_time_utc": "2026-11-21T00:00+00:00",
        "open": 2.851,
        "high": 2.853,
        "low": 2.61,
        "close": 2.66,
        "quote_volume": 24681358.851,
        "trades": 79306
      },
      {
        "open_time_utc": "2026-11-21T04:00+00:00",
        "open": 2.66,
        "high": 2.741,
        "low": 2.55,
        "close": 2.681,
        "quote_volume": 41624400.6948,
        "trades": 133283
      },
      {
        "open_time_utc": "2026-11-21T08:00+00:00",
        "open": 2.68,
        "high": 2.824,
        "low": 2.642,
        "close": 2.793,
        "quote_volume": 16819407.6074,
        "trades": 57831
      },
      {
        "open_time_utc": "2026-11-21T12:00+00:00",
        "open": 2.793,
        "high": 2.933,
        "low": 2.768,
        "close": 2.855,
        "quote_volume": 24167968.2401,
        "trades": 68405
      },
      {
        "open_time_utc": "2026-11-21T16:00+00:00",
        "open": 2.855,
        "high": 2.892,
        "low": 2.832,
        "close": 2.876,
        "quote_volume": 19626224.1631,
        "trades": 58003
      },
      {
        "open_time_utc": "2026-11-21T20:00+00:00",
        "open": 2.875,
        "high": 2.919,
        "low": 2.871,
        "close": 2.893,
        "quote_volume": 6170060.4742,
        "trades": 24273
      },
      {
        "open_time_utc": "2026-11-22T00:00+00:00",
        "open": 2.892,
        "high": 2.92,
        "low": 2.85,
        "close": 2.868,
        "quote_volume": 9645256.1171,
        "trades": 35472
      },
      {
        "open_time_utc": "2026-11-22T04:00+00:00",
        "open": 2.867,
        "high": 2.891,
        "low": 2.846,
        "close": 2.864,
        "quote_volume": 6836964.2722,
        "trades": 28449
      },
      {
        "open_time_utc": "2026-11-22T08:00+00:00",
        "open": 2.863,
        "high": 3.02,
        "low": 2.86,
        "close": 2.984,
        "quote_volume": 18914331.0748,
        "trades": 55325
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
        "price_usd": 2.984,
        "pct_24h": 8.099,
        "volume_24h": 85470216.798,
        "last_updated": null,
        "fetched_at_utc": "2026-11-22T12:05:31+00:00",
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
        "price_usd": 2.99,
        "pct_24h": 7.79627,
        "volume_24h": 491514964.0,
        "last_updated": "2026-11-22T12:04:57.000Z",
        "fetched_at_utc": "2026-11-22T12:05:31+00:00",
        "price_diff_pct": 0.20107238605898886,
        "pct_24h_diff": 0.3027300000000004,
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
        "fetched_at_utc": "2026-11-22T12:05:31+00:00",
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
    "price": 70.65,
    "score": 13.013731973889655,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 70.72207465095804,
    "entry_high": 70.86195,
    "stop_loss": 63.896950000000004,
    "take_profit_1": 84.58213697643706,
    "take_profit_2": 91.47719930191607,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 2.777,
    "pct_3d": -5.6238311514827615,
    "pct_7d": -3.059824368825448,
    "quote_volume_24h": 170409534.01662,
    "trades_24h": 609495,
    "high_low_range_24h": 3.462321792260714,
    "rsi_1h": 52.76243093922655,
    "rsi_4h": 42.60355029585799,
    "ema20_4h": 70.58091282530742,
    "ema50_4h": 73.266106663848,
    "ema20_1d": 80.32793906372987,
    "ema50_1d": 90.5166504674449,
    "atr_4h": 2.068571428571428,
    "macd_hist_4h": 0.17255420477803907,
    "volume_ratio_24h": 0.7689049502443346,
    "support_level": 70.58091282530742,
    "recent_low_4h_18": 64.87,
    "recent_high_4h_36": 75.78,
    "distance_to_support_pct": 0.09788365143927891,
    "binance_trade_url": "https://www.binance.com/en/trade/SOL_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ASOLUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=SOL",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=SOL",
    "invalidation": "跌破 63.89695 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-17T12:00+00:00",
        "open": 73.5,
        "high": 74.34,
        "low": 71.07,
        "close": 72.47,
        "quote_volume": 70616421.32183,
        "trades": 218417
      },
      {
        "open_time_utc": "2026-11-17T16:00+00:00",
        "open": 72.47,
        "high": 73.04,
        "low": 71.71,
        "close": 72.83,
        "quote_volume": 31473201.87811,
        "trades": 149891
      },
      {
        "open_time_utc": "2026-11-17T20:00+00:00",
        "open": 72.83,
        "high": 75.78,
        "low": 72.7,
        "close": 75.19,
        "quote_volume": 35351550.78544,
        "trades": 138819
      },
      {
        "open_time_utc": "2026-11-18T00:00+00:00",
        "open": 75.18,
        "high": 75.43,
        "low": 74.06,
        "close": 74.8,
        "quote_volume": 21729355.87076,
        "trades": 92367
      },
      {
        "open_time_utc": "2026-11-18T04:00+00:00",
        "open": 74.8,
        "high": 75.66,
        "low": 74.6,
        "close": 75.19,
        "quote_volume": 23337574.10189,
        "trades": 106920
      },
      {
        "open_time_utc": "2026-11-18T08:00+00:00",
        "open": 75.18,
        "high": 75.24,
        "low": 74.35,
        "close": 74.45,
        "quote_volume": 21285735.69493,
        "trades": 72935
      },
      {
        "open_time_utc": "2026-11-18T12:00+00:00",
        "open": 74.45,
        "high": 75.06,
        "low": 73.15,
        "close": 73.49,
        "quote_volume": 37743875.86689,
        "trades": 165494
      },
      {
        "open_time_utc": "2026-11-18T16:00+00:00",
        "open": 73.49,
        "high": 74.27,
        "low": 72.22,
        "close": 73.12,
        "quote_volume": 37466573.66205,
        "trades": 148847
      },
      {
        "open_time_utc": "2026-11-18T20:00+00:00",
        "open": 73.11,
        "high": 73.98,
        "low": 72.32,
        "close": 73.64,
        "quote_volume": 21017526.08249,
        "trades": 83669
      },
      {
        "open_time_utc": "2026-11-19T00:00+00:00",
        "open": 73.63,
        "high": 74.29,
        "low": 72.89,
        "close": 74.24,
        "quote_volume": 22478223.19323,
        "trades": 108970
      },
      {
        "open_time_utc": "2026-11-19T04:00+00:00",
        "open": 74.24,
        "high": 75.33,
        "low": 74.23,
        "close": 74.94,
        "quote_volume": 16656747.69463,
        "trades": 80080
      },
      {
        "open_time_utc": "2026-11-19T08:00+00:00",
        "open": 74.94,
        "high": 75.08,
        "low": 74.27,
        "close": 74.85,
        "quote_volume": 12836823.34917,
        "trades": 55680
      },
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
        "price_usd": 70.65,
        "pct_24h": 2.777,
        "volume_24h": 170409534.01662,
        "last_updated": null,
        "fetched_at_utc": "2026-11-22T12:05:31+00:00",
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
        "price_usd": 70.6,
        "pct_24h": 2.78623,
        "volume_24h": 2311312778.0,
        "last_updated": "2026-11-22T12:04:57.000Z",
        "fetched_at_utc": "2026-11-22T12:05:31+00:00",
        "price_diff_pct": 0.07077140835104227,
        "pct_24h_diff": 0.009230000000000071,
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
        "fetched_at_utc": "2026-11-22T12:05:31+00:00",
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
    "price": 1708.46,
    "score": 12.598630426531958,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 1702.8218960445834,
    "entry_high": 1713.5853799999998,
    "stop_loss": 1514.93,
    "take_profit_1": 2094.750914066875,
    "take_profit_2": 2288.0245520891667,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0000000000000013,
    "pct_24h": 3.52,
    "pct_3d": -5.414502895485695,
    "pct_7d": -6.943075171711344,
    "quote_volume_24h": 502885433.210264,
    "trades_24h": 2251986,
    "high_low_range_24h": 4.582157915491258,
    "rsi_1h": 58.30323393532127,
    "rsi_4h": 45.34708683957258,
    "ema20_4h": 1699.423049944694,
    "ema50_4h": 1784.3087582126614,
    "ema20_1d": 1951.1070742627649,
    "ema50_1d": 2164.3028784554176,
    "atr_4h": 53.75357142857144,
    "macd_hist_4h": 8.061010855628261,
    "volume_ratio_24h": 0.686595158539013,
    "support_level": 1699.423049944694,
    "recent_low_4h_18": 1538.0,
    "recent_high_4h_36": 1866.89,
    "distance_to_support_pct": 0.5317657693062472,
    "binance_trade_url": "https://www.binance.com/en/trade/ETH_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ETH",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ETH",
    "invalidation": "跌破 1514.93 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-17T12:00+00:00",
        "open": 1822.3,
        "high": 1833.08,
        "low": 1751.39,
        "close": 1785.45,
        "quote_volume": 168143100.376923,
        "trades": 805368
      },
      {
        "open_time_utc": "2026-11-17T16:00+00:00",
        "open": 1785.44,
        "high": 1805.6,
        "low": 1767.3,
        "close": 1791.14,
        "quote_volume": 123890290.406545,
        "trades": 703405
      },
      {
        "open_time_utc": "2026-11-17T20:00+00:00",
        "open": 1791.13,
        "high": 1836.0,
        "low": 1788.81,
        "close": 1824.88,
        "quote_volume": 108859677.93707,
        "trades": 405979
      },
      {
        "open_time_utc": "2026-11-18T00:00+00:00",
        "open": 1824.87,
        "high": 1826.58,
        "low": 1796.83,
        "close": 1805.16,
        "quote_volume": 55540683.134251,
        "trades": 362261
      },
      {
        "open_time_utc": "2026-11-18T04:00+00:00",
        "open": 1805.16,
        "high": 1819.65,
        "low": 1798.05,
        "close": 1817.24,
        "quote_volume": 61975710.17983,
        "trades": 280746
      },
      {
        "open_time_utc": "2026-11-18T08:00+00:00",
        "open": 1817.23,
        "high": 1817.5,
        "low": 1795.48,
        "close": 1801.22,
        "quote_volume": 58720071.573866,
        "trades": 257443
      },
      {
        "open_time_utc": "2026-11-18T12:00+00:00",
        "open": 1801.22,
        "high": 1805.89,
        "low": 1756.0,
        "close": 1768.59,
        "quote_volume": 122976883.726536,
        "trades": 535940
      },
      {
        "open_time_utc": "2026-11-18T16:00+00:00",
        "open": 1768.59,
        "high": 1787.42,
        "low": 1732.83,
        "close": 1756.02,
        "quote_volume": 142415151.780263,
        "trades": 600022
      },
      {
        "open_time_utc": "2026-11-18T20:00+00:00",
        "open": 1756.01,
        "high": 1784.0,
        "low": 1748.51,
        "close": 1777.19,
        "quote_volume": 80475519.535636,
        "trades": 314927
      },
      {
        "open_time_utc": "2026-11-19T00:00+00:00",
        "open": 1777.19,
        "high": 1794.46,
        "low": 1764.11,
        "close": 1793.88,
        "quote_volume": 64747497.040627,
        "trades": 448430
      },
      {
        "open_time_utc": "2026-11-19T04:00+00:00",
        "open": 1793.88,
        "high": 1811.44,
        "low": 1793.88,
        "close": 1804.28,
        "quote_volume": 62564951.404795,
        "trades": 283760
      },
      {
        "open_time_utc": "2026-11-19T08:00+00:00",
        "open": 1804.28,
        "high": 1813.59,
        "low": 1798.0,
        "close": 1807.34,
        "quote_volume": 55120775.181697,
        "trades": 160939
      },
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
    "data_quality_message": "DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_OK",
        "provider_asset_id": "ETHUSDT",
        "provider_symbol": "ETHUSDT",
        "price_usd": 1708.46,
        "pct_24h": 3.52,
        "volume_24h": 502885433.210264,
        "last_updated": null,
        "fetched_at_utc": "2026-11-22T12:05:31+00:00",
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
        "fetched_at_utc": "2026-11-22T12:05:31+00:00",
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
        "fetched_at_utc": "2026-11-22T12:05:31+00:00",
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
  },
  {
    "rank": 5,
    "symbol": "XRPUSDT",
    "base_asset": "XRP",
    "price": 0.9286,
    "score": 5.690335871465571,
    "setup": "趋势中，等回调入场",
    "verdict": "只观察",
    "entry_low": 0.8999275,
    "entry_high": 0.9217732142857142,
    "stop_loss": 0.8471,
    "take_profit_1": 1.0383510714285715,
    "take_profit_2": 1.1021014285714286,
    "risk_reward_1": 2.0000000000000018,
    "risk_reward_2": 3.0,
    "pct_24h": 2.971,
    "pct_3d": -6.173587955946247,
    "pct_7d": -4.080157008573493,
    "quote_volume_24h": 87526476.39817,
    "trades_24h": 357039,
    "high_low_range_24h": 4.1948729330817836,
    "rsi_1h": 47.90996784565914,
    "rsi_4h": 41.63461538461537,
    "ema20_4h": 0.9322660874920269,
    "ema50_4h": 0.9661423608999834,
    "ema20_1d": 1.0498312951158046,
    "ema50_1d": 1.1774781172220223,
    "atr_4h": 0.027307142857142856,
    "macd_hist_4h": 0.0019596472507471246,
    "volume_ratio_24h": 0.7323288329253359,
    "support_level": 0.86,
    "recent_low_4h_18": 0.86,
    "recent_high_4h_36": 1.0078,
    "distance_to_support_pct": 7.976744186046503,
    "binance_trade_url": "https://www.binance.com/en/trade/XRP_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AXRPUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=XRP",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=XRP",
    "invalidation": "跌破 0.8471 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-17T12:00+00:00",
        "open": 0.9711,
        "high": 0.9793,
        "low": 0.9456,
        "close": 0.9608,
        "quote_volume": 25517323.82346,
        "trades": 119332
      },
      {
        "open_time_utc": "2026-11-17T16:00+00:00",
        "open": 0.9607,
        "high": 0.9683,
        "low": 0.9524,
        "close": 0.9656,
        "quote_volume": 14257075.3388,
        "trades": 91409
      },
      {
        "open_time_utc": "2026-11-17T20:00+00:00",
        "open": 0.9655,
        "high": 0.9918,
        "low": 0.9616,
        "close": 0.9837,
        "quote_volume": 18538670.2194,
        "trades": 86388
      },
      {
        "open_time_utc": "2026-11-18T00:00+00:00",
        "open": 0.9837,
        "high": 0.9853,
        "low": 0.9702,
        "close": 0.9772,
        "quote_volume": 12707619.10692,
        "trades": 62250
      },
      {
        "open_time_utc": "2026-11-18T04:00+00:00",
        "open": 0.9773,
        "high": 1.007,
        "low": 0.9754,
        "close": 1.0021,
        "quote_volume": 18559897.5139,
        "trades": 60787
      },
      {
        "open_time_utc": "2026-11-18T08:00+00:00",
        "open": 1.002,
        "high": 1.0078,
        "low": 0.9858,
        "close": 0.988,
        "quote_volume": 21396933.05168,
        "trades": 78117
      },
      {
        "open_time_utc": "2026-11-18T12:00+00:00",
        "open": 0.988,
        "high": 0.9949,
        "low": 0.9734,
        "close": 0.9767,
        "quote_volume": 20318833.70468,
        "trades": 110868
      },
      {
        "open_time_utc": "2026-11-18T16:00+00:00",
        "open": 0.9766,
        "high": 0.987,
        "low": 0.9633,
        "close": 0.967,
        "quote_volume": 14400235.33891,
        "trades": 73831
      },
      {
        "open_time_utc": "2026-11-18T20:00+00:00",
        "open": 0.967,
        "high": 0.9737,
        "low": 0.9557,
        "close": 0.9677,
        "quote_volume": 13102575.25664,
        "trades": 58072
      },
      {
        "open_time_utc": "2026-11-19T00:00+00:00",
        "open": 0.9677,
        "high": 0.9704,
        "low": 0.9548,
        "close": 0.9692,
        "quote_volume": 18373774.44973,
        "trades": 66439
      },
      {
        "open_time_utc": "2026-11-19T04:00+00:00",
        "open": 0.9693,
        "high": 0.9857,
        "low": 0.9689,
        "close": 0.9832,
        "quote_volume": 12196444.31539,
        "trades": 50507
      },
      {
        "open_time_utc": "2026-11-19T08:00+00:00",
        "open": 0.9832,
        "high": 0.9941,
        "low": 0.9801,
        "close": 0.9892,
        "quote_volume": 8818837.3891,
        "trades": 46427
      },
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
    "data_quality_message": "DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ripple&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_OK",
        "provider_asset_id": "XRPUSDT",
        "provider_symbol": "XRPUSDT",
        "price_usd": 0.9286,
        "pct_24h": 2.971,
        "volume_24h": 87526476.39817,
        "last_updated": null,
        "fetched_at_utc": "2026-11-22T12:05:31+00:00",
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
        "provider_symbol": "XRP",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-11-22T12:05:31+00:00",
        "price_diff_pct": null,
        "pct_24h_diff": null,
        "volume_note": "External provider data unavailable.",
        "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ripple&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
        "blocking": false,
        "identity_status": "UNCONFIRMED",
        "issues": [
          {
            "provider": "CoinGecko",
            "code": "EXTERNAL_PROVIDER_RATE_LIMITED",
            "severity": "WARNING",
            "blocking": false,
            "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ripple&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
            "context": {}
          }
        ]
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
        "fetched_at_utc": "2026-11-22T12:05:31+00:00",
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
        "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ripple&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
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
