---
created: 2026-11-07 20:05:45 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: 6740f5463234
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-11-07 20:05:45 CST
- Run ID：`20261107_120503_e2162463`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：6740f5463234
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-11-07T12:05:05.993000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-1.9707822678323605; ETH 7d=-0.3059397739519132.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- ONEUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PRICE_DIFF_ERROR] price diff 5205.86% exceeds error threshold; [EXTERNAL_24H_DIFF_WARNING] 24h change diff 41.22 points exceeds warning threshold; [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 2 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- PEPEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=solana&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ripple&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=near&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `ONE` | `WATCH_ONLY` | 涨幅较远，只等深回调 | 0.0016588214 - 0.0018193036 | 0.001011595 | 0.0031939975 | 0.003921465 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 2 | `ZEC` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 1,271.04 - 1,294.47 | 1,195.13 | 1,458.01 | 1,545.64 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 3 | `PEPE` | `REJECT` | 回踩支撑/4h EMA 附近 | 4.9003376e-06 - 4.9147e-06 | 4.56055e-06 | 5.6014565e-06 | 5.9484253e-06 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 4 | `ETH` | `REJECT` | 回踩支撑/4h EMA 附近 | 2,210.69 - 2,232.23 | 2,173.19 | 2,437.75 | 2,535.26 或跌破 4h 关键支撑 | 4.48-6.50 | 只观察 |
| 5 | `BTC` | `REJECT` | 回踩支撑/4h EMA 附近 | 75,037.78 - 75,586.66 | 73,764.68 | 80,790.03 | 84,021.63 或跌破 4h 关键支撑 | 3.54-5.63 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `ONE` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 5205.86% | 41.22 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_24H_DIFF_WARNING, EXTERNAL_IDENTITY_AMBIGUOUS, EXTERNAL_PRICE_DIFF_ERROR, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PRICE_DIFF_ERROR] price diff 5205.86% exceeds error threshold; [EXTERNAL_24H_DIFF_WARNING] 24h change diff 41.22 points exceeds warning threshold; [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 2 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `ZEC` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 0.15% | 0.03 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `PEPE` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.00% | 0.20 pts | EXTERNAL_IDENTITY_AMBIGUOUS, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `ETH` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.11% | 0.05 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `BTC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.09% | 0.00 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. ONE `ONEUSDT`

![ONEUSDT evidence chart](charts/6740f5463234_ONEUSDT.svg)

- 入选原因：涨幅较远，只等深回调；24h +40.75%，7d +67.47%，4h RSI 85.56，24h 成交额 $32.4M。
- 交易失效条件：跌破 0.001011595 或 4h 收盘重新失守关键支撑。
- 主要风险：距离支撑偏远，不能追市价；4h RSI 偏热；24h 振幅较大，回撤风险高；成交量突增，可能是事件驱动；日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PRICE_DIFF_ERROR] price diff 5205.86% exceeds error threshold; [EXTERNAL_24H_DIFF_WARNING] 24h change diff 41.22 points exceeds warning threshold; [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 2 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/ONE_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AONEUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=ONE)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=ONE)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | ONEUSDT | 0.001946 | +40.75% | $32.4M | 0.00% | 0.00 pts | 2026-11-07T12:05:20+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_ERROR | UNCONFIRMED | yes | cross-2 | 0.10325 | -0.47% | $1.6M | 5205.86% | 41.22 pts | 2026-11-07T12:04:59.000Z | EXTERNAL_24H_DIFF_WARNING, EXTERNAL_IDENTITY_AMBIGUOUS, EXTERNAL_PRICE_DIFF_ERROR | [EXTERNAL_PRICE_DIFF_ERROR] price diff 5205.86% exceeds error threshold; [EXTERNAL_24H_DIFF_WARNING] 24h change diff 41.22 points exceeds warning threshold; [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 2 exact matches; selected highest market-cap rank |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-07T12:05:20+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.001946 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +40.75% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +67.47% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.0014336259 | 判断短期趋势支撑 |
| 4h EMA50 | 0.0012965792 | 判断中期趋势支撑 |
| 1d EMA20 | 0.001360114 | 判断日线趋势 |
| 1d EMA50 | 0.0015216411 | 判断日线趋势 |
| 4h RSI14 | 85.56 | 判断是否过热/过弱 |
| 4h ATR14 | 0.00016892857 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.001027 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 0.00209 | TP/压力参考 |
| 支撑位 | 0.0014336259 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.0014336259`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.0016588214 - 0.0018193036`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.001011595`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `0.0031939975`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `0.003921465`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-05T20:00+00:00 | 0.001086 | 0.001086 | 0.001045 | 0.00106 | $36,028 | 709 |
| 2026-11-06T00:00+00:00 | 0.001062 | 0.001099 | 0.001061 | 0.001093 | $44,050 | 1116 |
| 2026-11-06T04:00+00:00 | 0.001093 | 0.001198 | 0.00109 | 0.001192 | $773,000 | 15454 |
| 2026-11-06T08:00+00:00 | 0.001192 | 0.001445 | 0.001173 | 0.001425 | $3.6M | 86543 |
| 2026-11-06T12:00+00:00 | 0.001424 | 0.001647 | 0.001341 | 0.001557 | $6.3M | 94267 |
| 2026-11-06T16:00+00:00 | 0.001556 | 0.001681 | 0.00147 | 0.001595 | $4.0M | 61019 |
| 2026-11-06T20:00+00:00 | 0.001595 | 0.00197 | 0.001561 | 0.001804 | $5.5M | 83271 |
| 2026-11-07T00:00+00:00 | 0.001806 | 0.001939 | 0.001673 | 0.001752 | $4.5M | 61397 |
| 2026-11-07T04:00+00:00 | 0.001752 | 0.001985 | 0.001746 | 0.001929 | $5.1M | 63092 |
| 2026-11-07T08:00+00:00 | 0.001928 | 0.00209 | 0.001829 | 0.001946 | $6.9M | 79266 |

### 2. ZEC `ZECUSDT`

![ZECUSDT evidence chart](charts/6740f5463234_ZECUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -0.09%，7d +0.48%，4h RSI 46.29，24h 成交额 $229.8M。
- 交易失效条件：跌破 1195.13 或 4h 收盘重新失守关键支撑。
- 主要风险：BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/ZEC_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=ZEC)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=ZEC)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | ZECUSDT | 1,290.60 | -0.09% | $229.8M | 0.00% | 0.00 pts | 2026-11-07T12:05:20+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_OK | CONFIRMED | no | zcash | 1,288.69 | -0.12% | $1.12B | 0.15% | 0.03 pts | 2026-11-07T12:04:59.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-07T12:05:20+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1,290.60 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -0.09% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +0.48% | 判断短线趋势是否延续 |
| 4h EMA20 | 1,292.19 | 判断短期趋势支撑 |
| 4h EMA50 | 1,268.51 | 判断中期趋势支撑 |
| 1d EMA20 | 1,250.72 | 判断日线趋势 |
| 1d EMA50 | 1,217.67 | 判断日线趋势 |
| 4h RSI14 | 46.29 | 判断是否过热/过弱 |
| 4h ATR14 | 51.7543 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 1,213.33 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1,388.00 | TP/压力参考 |
| 支撑位 | 1,268.51 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `1,268.51`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `1,271.04 - 1,294.47`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1,195.13`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1,458.01`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1,545.64`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-05T20:00+00:00 | 1,248.53 | 1,288.00 | 1,233.41 | 1,281.11 | $50.7M | 147675 |
| 2026-11-06T00:00+00:00 | 1,281.11 | 1,333.34 | 1,276.38 | 1,282.18 | $49.3M | 174274 |
| 2026-11-06T04:00+00:00 | 1,282.19 | 1,288.32 | 1,247.83 | 1,265.11 | $27.4M | 87126 |
| 2026-11-06T08:00+00:00 | 1,265.22 | 1,297.86 | 1,256.65 | 1,291.30 | $23.8M | 94845 |
| 2026-11-06T12:00+00:00 | 1,291.20 | 1,388.00 | 1,286.37 | 1,350.70 | $94.6M | 233701 |
| 2026-11-06T16:00+00:00 | 1,350.55 | 1,378.00 | 1,326.69 | 1,347.88 | $51.2M | 167283 |
| 2026-11-06T20:00+00:00 | 1,347.88 | 1,354.64 | 1,317.61 | 1,323.01 | $19.9M | 71883 |
| 2026-11-07T00:00+00:00 | 1,322.89 | 1,364.21 | 1,320.36 | 1,329.13 | $19.8M | 72777 |
| 2026-11-07T04:00+00:00 | 1,329.04 | 1,334.17 | 1,306.06 | 1,323.20 | $19.0M | 56297 |
| 2026-11-07T08:00+00:00 | 1,323.12 | 1,330.08 | 1,285.40 | 1,290.60 | $24.9M | 73151 |

### 3. PEPE `PEPEUSDT`

![PEPEUSDT evidence chart](charts/6740f5463234_PEPEUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -3.73%，7d -2.97%，4h RSI 45.36，24h 成交额 $41.1M。
- 交易失效条件：跌破 4.56055e-06 或 4h 收盘重新失守关键支撑。
- 主要风险：BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/PEPE_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=PEPE)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=PEPE)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | PEPEUSDT | 4.9e-06 | -3.73% | $41.1M | 0.00% | 0.00 pts | 2026-11-07T12:05:20+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | pepe | 4.9e-06 | -3.53% | $307.7M | 0.00% | 0.20 pts | 2026-11-07T12:04:59.000Z | EXTERNAL_IDENTITY_AMBIGUOUS | [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-07T12:05:20+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 4.9e-06 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -3.73% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -2.97% | 判断短线趋势是否延续 |
| 4h EMA20 | 4.9439272e-06 | 判断短期趋势支撑 |
| 4h EMA50 | 4.8905565e-06 | 判断中期趋势支撑 |
| 1d EMA20 | 4.672362e-06 | 判断日线趋势 |
| 1d EMA50 | 4.3500284e-06 | 判断日线趋势 |
| 4h RSI14 | 45.36 | 判断是否过热/过弱 |
| 4h ATR14 | 1.5857143e-07 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 4.63e-06 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 5.33e-06 | TP/压力参考 |
| 支撑位 | 4.8905565e-06 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `4.8905565e-06`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `4.9003376e-06 - 4.9147e-06`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `4.56055e-06`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `5.6014565e-06`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `5.9484253e-06`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-05T20:00+00:00 | 4.83e-06 | 4.86e-06 | 4.71e-06 | 4.8e-06 | $7.0M | 23973 |
| 2026-11-06T00:00+00:00 | 4.79e-06 | 4.93e-06 | 4.79e-06 | 4.9e-06 | $7.2M | 24798 |
| 2026-11-06T04:00+00:00 | 4.89e-06 | 4.98e-06 | 4.87e-06 | 4.96e-06 | $5.3M | 20911 |
| 2026-11-06T08:00+00:00 | 4.97e-06 | 5.15e-06 | 4.94e-06 | 5.07e-06 | $13.9M | 46511 |
| 2026-11-06T12:00+00:00 | 5.08e-06 | 5.2e-06 | 5.01e-06 | 5.09e-06 | $19.2M | 68172 |
| 2026-11-06T16:00+00:00 | 5.09e-06 | 5.15e-06 | 5.01e-06 | 5.07e-06 | $5.9M | 29378 |
| 2026-11-06T20:00+00:00 | 5.07e-06 | 5.1e-06 | 4.94e-06 | 4.99e-06 | $5.9M | 16052 |
| 2026-11-07T00:00+00:00 | 4.99e-06 | 5.05e-06 | 4.95e-06 | 4.97e-06 | $3.2M | 10197 |
| 2026-11-07T04:00+00:00 | 4.97e-06 | 5e-06 | 4.88e-06 | 4.94e-06 | $3.9M | 10038 |
| 2026-11-07T08:00+00:00 | 4.95e-06 | 5e-06 | 4.9e-06 | 4.9e-06 | $3.0M | 9609 |

### 4. ETH `ETHUSDT`

![ETHUSDT evidence chart](charts/6740f5463234_ETHUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +0.07%，7d -0.34%，4h RSI 16.60，24h 成交额 $291.4M。
- 交易失效条件：跌破 2173.1858 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | ETHUSDT | 2,245.30 | +0.07% | $291.4M | 0.00% | 0.00 pts | 2026-11-07T12:05:20+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ethereum | 2,242.82 | +0.11% | $7.70B | 0.11% | 0.05 pts | 2026-11-07T12:04:59.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-07T12:05:20+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 2,245.30 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +0.07% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -0.34% | 判断短线趋势是否延续 |
| 4h EMA20 | 2,272.05 | 判断短期趋势支撑 |
| 4h EMA50 | 2,290.89 | 判断中期趋势支撑 |
| 1d EMA20 | 2,336.38 | 判断日线趋势 |
| 1d EMA50 | 2,397.81 | 判断日线趋势 |
| 4h RSI14 | 16.60 | 判断是否过热/过弱 |
| 4h ATR14 | 37.0686 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 2,206.28 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 2,450.00 | TP/压力参考 |
| 支撑位 | 2,206.28 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `2,206.28`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `2,210.69 - 2,232.23`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `2,173.19`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `2,437.75`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `2,535.26`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-05T20:00+00:00 | 2,262.04 | 2,262.04 | 2,206.28 | 2,238.01 | $141.5M | 396438 |
| 2026-11-06T00:00+00:00 | 2,238.01 | 2,250.03 | 2,227.64 | 2,236.26 | $52.1M | 420503 |
| 2026-11-06T04:00+00:00 | 2,236.26 | 2,236.43 | 2,213.47 | 2,228.85 | $85.1M | 340207 |
| 2026-11-06T08:00+00:00 | 2,228.86 | 2,249.41 | 2,223.17 | 2,243.87 | $112.7M | 330540 |
| 2026-11-06T12:00+00:00 | 2,243.87 | 2,251.00 | 2,210.00 | 2,230.71 | $122.1M | 515861 |
| 2026-11-06T16:00+00:00 | 2,230.70 | 2,238.34 | 2,216.78 | 2,235.79 | $53.4M | 288422 |
| 2026-11-06T20:00+00:00 | 2,235.79 | 2,254.26 | 2,225.36 | 2,238.67 | $44.4M | 137740 |
| 2026-11-07T00:00+00:00 | 2,238.66 | 2,250.74 | 2,238.66 | 2,245.11 | $28.8M | 128423 |
| 2026-11-07T04:00+00:00 | 2,245.12 | 2,249.88 | 2,240.43 | 2,245.99 | $20.7M | 71500 |
| 2026-11-07T08:00+00:00 | 2,245.98 | 2,251.54 | 2,242.16 | 2,245.30 | $21.3M | 83186 |

### 5. BTC `BTCUSDT`

![BTCUSDT evidence chart](charts/6740f5463234_BTCUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -0.22%，7d -2.03%，4h RSI 17.00，24h 成交额 $960.9M。
- 交易失效条件：跌破 73764.68 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | BTCUSDT | 75,984.50 | -0.22% | $960.9M | 0.00% | 0.00 pts | 2026-11-07T12:05:20+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | bitcoin | 75,914.00 | -0.22% | $21.86B | 0.09% | 0.00 pts | 2026-11-07T12:03:49.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-07T12:05:20+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 75,984.50 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -0.22% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -2.03% | 判断短线趋势是否延续 |
| 4h EMA20 | 76,845.93 | 判断短期趋势支撑 |
| 4h EMA50 | 77,786.89 | 判断中期趋势支撑 |
| 1d EMA20 | 79,221.55 | 判断日线趋势 |
| 1d EMA50 | 79,837.59 | 判断日线趋势 |
| 4h RSI14 | 17.00 | 判断是否过热/过弱 |
| 4h ATR14 | 998.08 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 74,888.00 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 81,196.01 | TP/压力参考 |
| 支撑位 | 74,888.00 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `74,888.00`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `75,037.78 - 75,586.66`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `73,764.68`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `80,790.03`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `84,021.63`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-05T20:00+00:00 | 76,368.26 | 76,400.00 | 75,208.42 | 76,088.01 | $290.8M | 860351 |
| 2026-11-06T00:00+00:00 | 76,088.01 | 76,416.24 | 75,778.00 | 75,912.71 | $184.6M | 720848 |
| 2026-11-06T04:00+00:00 | 75,912.71 | 75,920.01 | 75,304.11 | 75,615.55 | $213.1M | 440489 |
| 2026-11-06T08:00+00:00 | 75,615.55 | 76,300.00 | 75,483.76 | 76,147.73 | $176.0M | 468264 |
| 2026-11-06T12:00+00:00 | 76,147.72 | 76,378.00 | 74,888.00 | 75,866.01 | $377.0M | 1172264 |
| 2026-11-06T16:00+00:00 | 75,866.01 | 76,150.00 | 75,410.00 | 75,888.01 | $161.3M | 610209 |
| 2026-11-06T20:00+00:00 | 75,888.00 | 76,208.25 | 75,732.00 | 75,844.00 | $192.3M | 211274 |
| 2026-11-07T00:00+00:00 | 75,844.00 | 76,102.52 | 75,790.00 | 75,893.66 | $84.7M | 128846 |
| 2026-11-07T04:00+00:00 | 75,893.66 | 76,120.32 | 75,847.30 | 76,094.95 | $90.4M | 105257 |
| 2026-11-07T08:00+00:00 | 76,094.95 | 76,249.99 | 75,931.25 | 75,984.50 | $56.2M | 112729 |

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
    "symbol": "ONEUSDT",
    "base_asset": "ONE",
    "price": 0.001946,
    "score": 28.22527054487942,
    "setup": "涨幅较远，只等深回调",
    "verdict": "只观察",
    "entry_low": 0.0016588214285714286,
    "entry_high": 0.0018193035714285715,
    "stop_loss": 0.001011595,
    "take_profit_1": 0.0031939975000000007,
    "take_profit_2": 0.003921465000000001,
    "risk_reward_1": 2.0,
    "risk_reward_2": 2.9999999999999996,
    "pct_24h": 40.754,
    "pct_3d": 76.10859728506787,
    "pct_7d": 67.46987951807229,
    "quote_volume_24h": 32367430.0381413,
    "trades_24h": 442369,
    "high_low_range_24h": 55.853840417598796,
    "rsi_1h": 63.23851203501095,
    "rsi_4h": 85.55555555555557,
    "ema20_4h": 0.0014336259121399675,
    "ema50_4h": 0.0012965792150353083,
    "ema20_1d": 0.0013601139502497916,
    "ema50_1d": 0.0015216411193313076,
    "atr_4h": 0.00016892857142857142,
    "macd_hist_4h": 8.942460028086327e-05,
    "volume_ratio_24h": 27.06684695215958,
    "support_level": 0.0014336259121399675,
    "recent_low_4h_18": 0.001027,
    "recent_high_4h_36": 0.00209,
    "distance_to_support_pct": 35.73973402135386,
    "binance_trade_url": "https://www.binance.com/en/trade/ONE_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AONEUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ONE",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ONE",
    "invalidation": "跌破 0.001011595 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-01T12:00+00:00",
        "open": 0.001157,
        "high": 0.001189,
        "low": 0.001147,
        "close": 0.001166,
        "quote_volume": 142292.0425361,
        "trades": 2000
      },
      {
        "open_time_utc": "2026-11-01T16:00+00:00",
        "open": 0.001167,
        "high": 0.00117,
        "low": 0.001136,
        "close": 0.001146,
        "quote_volume": 32701.8249533,
        "trades": 548
      },
      {
        "open_time_utc": "2026-11-01T20:00+00:00",
        "open": 0.001145,
        "high": 0.001165,
        "low": 0.001141,
        "close": 0.00116,
        "quote_volume": 33092.0969298,
        "trades": 895
      },
      {
        "open_time_utc": "2026-11-02T00:00+00:00",
        "open": 0.001161,
        "high": 0.001175,
        "low": 0.001143,
        "close": 0.001162,
        "quote_volume": 47912.903384,
        "trades": 645
      },
      {
        "open_time_utc": "2026-11-02T04:00+00:00",
        "open": 0.001162,
        "high": 0.001166,
        "low": 0.001132,
        "close": 0.001132,
        "quote_volume": 73515.5443101,
        "trades": 1042
      },
      {
        "open_time_utc": "2026-11-02T08:00+00:00",
        "open": 0.001134,
        "high": 0.001135,
        "low": 0.0011,
        "close": 0.001104,
        "quote_volume": 256606.3053197,
        "trades": 6316
      },
      {
        "open_time_utc": "2026-11-02T12:00+00:00",
        "open": 0.001103,
        "high": 0.001132,
        "low": 0.001102,
        "close": 0.001119,
        "quote_volume": 96684.6747327,
        "trades": 2161
      },
      {
        "open_time_utc": "2026-11-02T16:00+00:00",
        "open": 0.001119,
        "high": 0.001121,
        "low": 0.001078,
        "close": 0.001088,
        "quote_volume": 98698.8086458,
        "trades": 1620
      },
      {
        "open_time_utc": "2026-11-02T20:00+00:00",
        "open": 0.001087,
        "high": 0.001107,
        "low": 0.001082,
        "close": 0.001094,
        "quote_volume": 48037.5682749,
        "trades": 853
      },
      {
        "open_time_utc": "2026-11-03T00:00+00:00",
        "open": 0.001097,
        "high": 0.001104,
        "low": 0.001077,
        "close": 0.001089,
        "quote_volume": 35696.0783245,
        "trades": 709
      },
      {
        "open_time_utc": "2026-11-03T04:00+00:00",
        "open": 0.001088,
        "high": 0.001104,
        "low": 0.00108,
        "close": 0.001096,
        "quote_volume": 33405.6299698,
        "trades": 511
      },
      {
        "open_time_utc": "2026-11-03T08:00+00:00",
        "open": 0.001093,
        "high": 0.001124,
        "low": 0.001081,
        "close": 0.001114,
        "quote_volume": 50911.9996909,
        "trades": 1066
      },
      {
        "open_time_utc": "2026-11-03T12:00+00:00",
        "open": 0.001114,
        "high": 0.001162,
        "low": 0.001106,
        "close": 0.001118,
        "quote_volume": 184398.1278628,
        "trades": 3444
      },
      {
        "open_time_utc": "2026-11-03T16:00+00:00",
        "open": 0.001117,
        "high": 0.001117,
        "low": 0.001101,
        "close": 0.001102,
        "quote_volume": 19332.4577536,
        "trades": 281
      },
      {
        "open_time_utc": "2026-11-03T20:00+00:00",
        "open": 0.001106,
        "high": 0.001112,
        "low": 0.001098,
        "close": 0.001098,
        "quote_volume": 28102.724247,
        "trades": 491
      },
      {
        "open_time_utc": "2026-11-04T00:00+00:00",
        "open": 0.0011,
        "high": 0.001104,
        "low": 0.00106,
        "close": 0.001083,
        "quote_volume": 80093.0835707,
        "trades": 1380
      },
      {
        "open_time_utc": "2026-11-04T04:00+00:00",
        "open": 0.001082,
        "high": 0.001121,
        "low": 0.001081,
        "close": 0.001112,
        "quote_volume": 46972.4094832,
        "trades": 797
      },
      {
        "open_time_utc": "2026-11-04T08:00+00:00",
        "open": 0.001111,
        "high": 0.001116,
        "low": 0.001105,
        "close": 0.001112,
        "quote_volume": 25935.8544295,
        "trades": 437
      },
      {
        "open_time_utc": "2026-11-04T12:00+00:00",
        "open": 0.001111,
        "high": 0.001164,
        "low": 0.001097,
        "close": 0.001147,
        "quote_volume": 112761.7384932,
        "trades": 1605
      },
      {
        "open_time_utc": "2026-11-04T16:00+00:00",
        "open": 0.001148,
        "high": 0.001153,
        "low": 0.001085,
        "close": 0.001092,
        "quote_volume": 289527.6917913,
        "trades": 5686
      },
      {
        "open_time_utc": "2026-11-04T20:00+00:00",
        "open": 0.001093,
        "high": 0.00113,
        "low": 0.001091,
        "close": 0.001114,
        "quote_volume": 161708.9325473,
        "trades": 2904
      },
      {
        "open_time_utc": "2026-11-05T00:00+00:00",
        "open": 0.001115,
        "high": 0.001122,
        "low": 0.001098,
        "close": 0.001114,
        "quote_volume": 59252.8437325,
        "trades": 811
      },
      {
        "open_time_utc": "2026-11-05T04:00+00:00",
        "open": 0.001111,
        "high": 0.001117,
        "low": 0.001102,
        "close": 0.001105,
        "quote_volume": 52111.6806376,
        "trades": 994
      },
      {
        "open_time_utc": "2026-11-05T08:00+00:00",
        "open": 0.001108,
        "high": 0.001146,
        "low": 0.001108,
        "close": 0.00112,
        "quote_volume": 65139.105629,
        "trades": 1019
      },
      {
        "open_time_utc": "2026-11-05T12:00+00:00",
        "open": 0.001119,
        "high": 0.001123,
        "low": 0.001027,
        "close": 0.001043,
        "quote_volume": 140464.2886754,
        "trades": 2571
      },
      {
        "open_time_utc": "2026-11-05T16:00+00:00",
        "open": 0.001043,
        "high": 0.001097,
        "low": 0.001041,
        "close": 0.001091,
        "quote_volume": 148023.4569011,
        "trades": 2420
      },
      {
        "open_time_utc": "2026-11-05T20:00+00:00",
        "open": 0.001086,
        "high": 0.001086,
        "low": 0.001045,
        "close": 0.00106,
        "quote_volume": 36028.2240227,
        "trades": 709
      },
      {
        "open_time_utc": "2026-11-06T00:00+00:00",
        "open": 0.001062,
        "high": 0.001099,
        "low": 0.001061,
        "close": 0.001093,
        "quote_volume": 44050.1631714,
        "trades": 1116
      },
      {
        "open_time_utc": "2026-11-06T04:00+00:00",
        "open": 0.001093,
        "high": 0.001198,
        "low": 0.00109,
        "close": 0.001192,
        "quote_volume": 772999.8078413,
        "trades": 15454
      },
      {
        "open_time_utc": "2026-11-06T08:00+00:00",
        "open": 0.001192,
        "high": 0.001445,
        "low": 0.001173,
        "close": 0.001425,
        "quote_volume": 3636248.2925589,
        "trades": 86543
      },
      {
        "open_time_utc": "2026-11-06T12:00+00:00",
        "open": 0.001424,
        "high": 0.001647,
        "low": 0.001341,
        "close": 0.001557,
        "quote_volume": 6333936.9623571,
        "trades": 94267
      },
      {
        "open_time_utc": "2026-11-06T16:00+00:00",
        "open": 0.001556,
        "high": 0.001681,
        "low": 0.00147,
        "close": 0.001595,
        "quote_volume": 3986753.6789917,
        "trades": 61019
      },
      {
        "open_time_utc": "2026-11-06T20:00+00:00",
        "open": 0.001595,
        "high": 0.00197,
        "low": 0.001561,
        "close": 0.001804,
        "quote_volume": 5516895.1335044,
        "trades": 83271
      },
      {
        "open_time_utc": "2026-11-07T00:00+00:00",
        "open": 0.001806,
        "high": 0.001939,
        "low": 0.001673,
        "close": 0.001752,
        "quote_volume": 4500861.4259669,
        "trades": 61397
      },
      {
        "open_time_utc": "2026-11-07T04:00+00:00",
        "open": 0.001752,
        "high": 0.001985,
        "low": 0.001746,
        "close": 0.001929,
        "quote_volume": 5063475.3067327,
        "trades": 63092
      },
      {
        "open_time_utc": "2026-11-07T08:00+00:00",
        "open": 0.001928,
        "high": 0.00209,
        "low": 0.001829,
        "close": 0.001946,
        "quote_volume": 6949353.791009,
        "trades": 79266
      }
    ],
    "risks": [
      "距离支撑偏远，不能追市价",
      "4h RSI 偏热",
      "24h 振幅较大，回撤风险高",
      "成交量突增，可能是事件驱动",
      "日线趋势未完全确认",
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "Blocking data-quality issue detected; paper plan creation is not allowed."
    ],
    "data_quality_status": "DATA_ERROR",
    "data_quality_message": "BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PRICE_DIFF_ERROR] price diff 5205.86% exceeds error threshold; [EXTERNAL_24H_DIFF_WARNING] 24h change diff 41.22 points exceeds warning threshold; [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 2 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_ERROR",
        "provider_asset_id": "ONEUSDT",
        "provider_symbol": "ONEUSDT",
        "price_usd": 0.001946,
        "pct_24h": 40.754,
        "volume_24h": 32367430.0381413,
        "last_updated": null,
        "fetched_at_utc": "2026-11-07T12:05:20+00:00",
        "price_diff_pct": 0.0,
        "pct_24h_diff": 0.0,
        "volume_note": "Binance USDT spot 24h quoteVolume.",
        "message": "[BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.",
        "blocking": true,
        "identity_status": "CONFIRMED",
        "issues": [
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "ONEUSDT",
              "interval": "1d",
              "row_index": 71,
              "open_time": 1784592000000,
              "range_pct": 69.64285714285717
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "ONEUSDT",
              "interval": "1d",
              "row_index": 93,
              "open_time": 1786492800000,
              "range_pct": 123.21428571428572
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "ONEUSDT",
              "interval": "1d",
              "row_index": 128,
              "open_time": 1789516800000,
              "range_pct": 71.99391171993909
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "ONEUSDT",
              "interval": "1d",
              "row_index": 129,
              "open_time": 1789603200000,
              "range_pct": 157.82092772384036
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "ONEUSDT",
              "interval": "1d",
              "row_index": 130,
              "open_time": 1789689600000,
              "range_pct": 51.712089447938524
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "ONEUSDT",
              "interval": "1d",
              "row_index": 131,
              "open_time": 1789776000000,
              "range_pct": 172.71293375394322
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "ONEUSDT",
              "interval": "1d",
              "row_index": 133,
              "open_time": 1789948800000,
              "range_pct": 81.82136602451841
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "ONEUSDT",
              "interval": "1d",
              "row_index": 134,
              "open_time": 1790035200000,
              "range_pct": 49.983969220904136
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "ONEUSDT",
              "interval": "1d",
              "row_index": 179,
              "open_time": 1793923200000,
              "range_pct": 85.67389255419413
            }
          }
        ]
      },
      {
        "provider": "CoinGecko",
        "status": "DATA_ERROR",
        "provider_asset_id": "cross-2",
        "provider_symbol": "ONE",
        "price_usd": 0.103252,
        "pct_24h": -0.46628,
        "volume_24h": 1615670.0,
        "last_updated": "2026-11-07T12:04:59.000Z",
        "fetched_at_utc": "2026-11-07T12:05:20+00:00",
        "price_diff_pct": 5205.858170606372,
        "pct_24h_diff": 41.220279999999995,
        "volume_note": "CoinGecko total market volume; not the same venue scope as Binance quoteVolume.",
        "message": "[EXTERNAL_PRICE_DIFF_ERROR] price diff 5205.86% exceeds error threshold; [EXTERNAL_24H_DIFF_WARNING] 24h change diff 41.22 points exceeds warning threshold; [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 2 exact matches; selected highest market-cap rank",
        "blocking": true,
        "identity_status": "UNCONFIRMED",
        "issues": [
          {
            "provider": "CoinGecko",
            "code": "EXTERNAL_PRICE_DIFF_ERROR",
            "severity": "ERROR",
            "blocking": true,
            "message": "price diff 5205.86% exceeds error threshold",
            "context": {
              "price_diff_pct": 5205.858170606372
            }
          },
          {
            "provider": "CoinGecko",
            "code": "EXTERNAL_24H_DIFF_WARNING",
            "severity": "WARNING",
            "blocking": true,
            "message": "24h change diff 41.22 points exceeds warning threshold",
            "context": {
              "pct_24h_diff": 41.220279999999995
            }
          },
          {
            "provider": "CoinGecko",
            "code": "EXTERNAL_IDENTITY_AMBIGUOUS",
            "severity": "WARNING",
            "blocking": false,
            "message": "CoinGecko symbol mapping has 2 exact matches; selected highest market-cap rank",
            "context": {}
          }
        ]
      },
      {
        "provider": "CoinMarketCap",
        "status": "DATA_SKIPPED",
        "provider_asset_id": null,
        "provider_symbol": "ONE",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-11-07T12:05:20+00:00",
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
    "data_quality_state": "BLOCKED",
    "data_quality_issues": [
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "ONEUSDT",
          "interval": "1d",
          "row_index": 71,
          "open_time": 1784592000000,
          "range_pct": 69.64285714285717
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "ONEUSDT",
          "interval": "1d",
          "row_index": 93,
          "open_time": 1786492800000,
          "range_pct": 123.21428571428572
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "ONEUSDT",
          "interval": "1d",
          "row_index": 128,
          "open_time": 1789516800000,
          "range_pct": 71.99391171993909
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "ONEUSDT",
          "interval": "1d",
          "row_index": 129,
          "open_time": 1789603200000,
          "range_pct": 157.82092772384036
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "ONEUSDT",
          "interval": "1d",
          "row_index": 130,
          "open_time": 1789689600000,
          "range_pct": 51.712089447938524
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "ONEUSDT",
          "interval": "1d",
          "row_index": 131,
          "open_time": 1789776000000,
          "range_pct": 172.71293375394322
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "ONEUSDT",
          "interval": "1d",
          "row_index": 133,
          "open_time": 1789948800000,
          "range_pct": 81.82136602451841
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "ONEUSDT",
          "interval": "1d",
          "row_index": 134,
          "open_time": 1790035200000,
          "range_pct": 49.983969220904136
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "ONEUSDT",
          "interval": "1d",
          "row_index": 179,
          "open_time": 1793923200000,
          "range_pct": 85.67389255419413
        }
      },
      {
        "provider": "CoinGecko",
        "code": "EXTERNAL_PRICE_DIFF_ERROR",
        "severity": "ERROR",
        "blocking": true,
        "message": "price diff 5205.86% exceeds error threshold",
        "context": {
          "price_diff_pct": 5205.858170606372
        }
      },
      {
        "provider": "CoinGecko",
        "code": "EXTERNAL_24H_DIFF_WARNING",
        "severity": "WARNING",
        "blocking": true,
        "message": "24h change diff 41.22 points exceeds warning threshold",
        "context": {
          "pct_24h_diff": 41.220279999999995
        }
      },
      {
        "provider": "CoinGecko",
        "code": "EXTERNAL_IDENTITY_AMBIGUOUS",
        "severity": "WARNING",
        "blocking": false,
        "message": "CoinGecko symbol mapping has 2 exact matches; selected highest market-cap rank",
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
    "symbol": "ZECUSDT",
    "base_asset": "ZEC",
    "price": 1290.6,
    "score": 27.866272091111497,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 1271.0439394370326,
    "entry_high": 1294.4717999999998,
    "stop_loss": 1195.13005,
    "take_profit_1": 1458.013509155549,
    "take_profit_2": 1545.6413288740653,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": -0.09,
    "pct_3d": 0.6645451141894299,
    "pct_7d": 0.4834980029430058,
    "quote_volume_24h": 229817849.1778,
    "trades_24h": 674482,
    "high_low_range_24h": 7.9819511436128865,
    "rsi_1h": 32.12726138490322,
    "rsi_4h": 46.289291769923054,
    "ema20_4h": 1292.193919194394,
    "ema50_4h": 1268.506925585861,
    "ema20_1d": 1250.7171170821,
    "ema50_1d": 1217.6674619014996,
    "atr_4h": 51.75428571428569,
    "macd_hist_4h": 0.9451094718844537,
    "volume_ratio_24h": 1.2780126328043637,
    "support_level": 1268.506925585861,
    "recent_low_4h_18": 1213.33,
    "recent_high_4h_36": 1388.0,
    "distance_to_support_pct": 1.7416597393770772,
    "binance_trade_url": "https://www.binance.com/en/trade/ZEC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ZEC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ZEC",
    "invalidation": "跌破 1195.13 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-01T12:00+00:00",
        "open": 1242.24,
        "high": 1247.78,
        "low": 1219.45,
        "close": 1238.3,
        "quote_volume": 24408452.69749,
        "trades": 66621
      },
      {
        "open_time_utc": "2026-11-01T16:00+00:00",
        "open": 1238.28,
        "high": 1240.09,
        "low": 1214.72,
        "close": 1217.83,
        "quote_volume": 8801165.08268,
        "trades": 26127
      },
      {
        "open_time_utc": "2026-11-01T20:00+00:00",
        "open": 1217.87,
        "high": 1242.91,
        "low": 1210.62,
        "close": 1234.56,
        "quote_volume": 10647921.10771,
        "trades": 36435
      },
      {
        "open_time_utc": "2026-11-02T00:00+00:00",
        "open": 1234.68,
        "high": 1281.2,
        "low": 1220.0,
        "close": 1278.17,
        "quote_volume": 25944722.39452,
        "trades": 77940
      },
      {
        "open_time_utc": "2026-11-02T04:00+00:00",
        "open": 1278.17,
        "high": 1284.96,
        "low": 1258.02,
        "close": 1263.0,
        "quote_volume": 27315822.93672,
        "trades": 90975
      },
      {
        "open_time_utc": "2026-11-02T08:00+00:00",
        "open": 1262.9,
        "high": 1269.08,
        "low": 1242.9,
        "close": 1250.31,
        "quote_volume": 11744321.13205,
        "trades": 45270
      },
      {
        "open_time_utc": "2026-11-02T12:00+00:00",
        "open": 1250.36,
        "high": 1278.0,
        "low": 1237.73,
        "close": 1254.67,
        "quote_volume": 24022747.19773,
        "trades": 86528
      },
      {
        "open_time_utc": "2026-11-02T16:00+00:00",
        "open": 1254.65,
        "high": 1259.45,
        "low": 1127.25,
        "close": 1152.19,
        "quote_volume": 79572380.73823,
        "trades": 199355
      },
      {
        "open_time_utc": "2026-11-02T20:00+00:00",
        "open": 1152.11,
        "high": 1167.03,
        "low": 1126.25,
        "close": 1134.55,
        "quote_volume": 32762877.53768,
        "trades": 99893
      },
      {
        "open_time_utc": "2026-11-03T00:00+00:00",
        "open": 1134.57,
        "high": 1161.51,
        "low": 1128.55,
        "close": 1136.58,
        "quote_volume": 17843472.58007,
        "trades": 70266
      },
      {
        "open_time_utc": "2026-11-03T04:00+00:00",
        "open": 1136.58,
        "high": 1145.4,
        "low": 1120.03,
        "close": 1139.15,
        "quote_volume": 12738394.34393,
        "trades": 46574
      },
      {
        "open_time_utc": "2026-11-03T08:00+00:00",
        "open": 1139.09,
        "high": 1186.66,
        "low": 1124.69,
        "close": 1182.07,
        "quote_volume": 40186174.0299,
        "trades": 87260
      },
      {
        "open_time_utc": "2026-11-03T12:00+00:00",
        "open": 1182.02,
        "high": 1216.46,
        "low": 1175.05,
        "close": 1204.13,
        "quote_volume": 40158239.4088,
        "trades": 107895
      },
      {
        "open_time_utc": "2026-11-03T16:00+00:00",
        "open": 1204.24,
        "high": 1229.63,
        "low": 1190.0,
        "close": 1207.26,
        "quote_volume": 19112417.02356,
        "trades": 59863
      },
      {
        "open_time_utc": "2026-11-03T20:00+00:00",
        "open": 1207.28,
        "high": 1245.13,
        "low": 1201.71,
        "close": 1219.04,
        "quote_volume": 20983206.21246,
        "trades": 46674
      },
      {
        "open_time_utc": "2026-11-04T00:00+00:00",
        "open": 1219.02,
        "high": 1225.1,
        "low": 1158.88,
        "close": 1187.5,
        "quote_volume": 37147737.90903,
        "trades": 119441
      },
      {
        "open_time_utc": "2026-11-04T04:00+00:00",
        "open": 1187.4,
        "high": 1287.89,
        "low": 1183.49,
        "close": 1281.72,
        "quote_volume": 50074774.41761,
        "trades": 125009
      },
      {
        "open_time_utc": "2026-11-04T08:00+00:00",
        "open": 1281.78,
        "high": 1325.27,
        "low": 1278.4,
        "close": 1298.68,
        "quote_volume": 48717482.20429,
        "trades": 124867
      },
      {
        "open_time_utc": "2026-11-04T12:00+00:00",
        "open": 1298.67,
        "high": 1351.55,
        "low": 1270.92,
        "close": 1306.1,
        "quote_volume": 72178057.53687,
        "trades": 151583
      },
      {
        "open_time_utc": "2026-11-04T16:00+00:00",
        "open": 1306.25,
        "high": 1326.47,
        "low": 1275.84,
        "close": 1276.5,
        "quote_volume": 37563100.82993,
        "trades": 94411
      },
      {
        "open_time_utc": "2026-11-04T20:00+00:00",
        "open": 1276.58,
        "high": 1322.66,
        "low": 1272.81,
        "close": 1296.78,
        "quote_volume": 21458759.10301,
        "trades": 63777
      },
      {
        "open_time_utc": "2026-11-05T00:00+00:00",
        "open": 1296.78,
        "high": 1329.21,
        "low": 1284.0,
        "close": 1313.36,
        "quote_volume": 18675517.3622,
        "trades": 61226
      },
      {
        "open_time_utc": "2026-11-05T04:00+00:00",
        "open": 1313.54,
        "high": 1335.22,
        "low": 1310.4,
        "close": 1318.14,
        "quote_volume": 15323137.96998,
        "trades": 54071
      },
      {
        "open_time_utc": "2026-11-05T08:00+00:00",
        "open": 1318.22,
        "high": 1332.51,
        "low": 1313.64,
        "close": 1319.53,
        "quote_volume": 11804805.13078,
        "trades": 46734
      },
      {
        "open_time_utc": "2026-11-05T12:00+00:00",
        "open": 1319.52,
        "high": 1325.0,
        "low": 1213.33,
        "close": 1238.1,
        "quote_volume": 69040565.39228,
        "trades": 177590
      },
      {
        "open_time_utc": "2026-11-05T16:00+00:00",
        "open": 1238.1,
        "high": 1289.79,
        "low": 1220.45,
        "close": 1248.52,
        "quote_volume": 70045481.80537,
        "trades": 279157
      },
      {
        "open_time_utc": "2026-11-05T20:00+00:00",
        "open": 1248.53,
        "high": 1288.0,
        "low": 1233.41,
        "close": 1281.11,
        "quote_volume": 50686602.44669,
        "trades": 147675
      },
      {
        "open_time_utc": "2026-11-06T00:00+00:00",
        "open": 1281.11,
        "high": 1333.34,
        "low": 1276.38,
        "close": 1282.18,
        "quote_volume": 49270913.25846,
        "trades": 174274
      },
      {
        "open_time_utc": "2026-11-06T04:00+00:00",
        "open": 1282.19,
        "high": 1288.32,
        "low": 1247.83,
        "close": 1265.11,
        "quote_volume": 27403764.43354,
        "trades": 87126
      },
      {
        "open_time_utc": "2026-11-06T08:00+00:00",
        "open": 1265.22,
        "high": 1297.86,
        "low": 1256.65,
        "close": 1291.3,
        "quote_volume": 23812602.87218,
        "trades": 94845
      },
      {
        "open_time_utc": "2026-11-06T12:00+00:00",
        "open": 1291.2,
        "high": 1388.0,
        "low": 1286.37,
        "close": 1350.7,
        "quote_volume": 94570190.63688,
        "trades": 233701
      },
      {
        "open_time_utc": "2026-11-06T16:00+00:00",
        "open": 1350.55,
        "high": 1378.0,
        "low": 1326.69,
        "close": 1347.88,
        "quote_volume": 51242171.78601,
        "trades": 167283
      },
      {
        "open_time_utc": "2026-11-06T20:00+00:00",
        "open": 1347.88,
        "high": 1354.64,
        "low": 1317.61,
        "close": 1323.01,
        "quote_volume": 19949770.75237,
        "trades": 71883
      },
      {
        "open_time_utc": "2026-11-07T00:00+00:00",
        "open": 1322.89,
        "high": 1364.21,
        "low": 1320.36,
        "close": 1329.13,
        "quote_volume": 19840950.38339,
        "trades": 72777
      },
      {
        "open_time_utc": "2026-11-07T04:00+00:00",
        "open": 1329.04,
        "high": 1334.17,
        "low": 1306.06,
        "close": 1323.2,
        "quote_volume": 19005883.73203,
        "trades": 56297
      },
      {
        "open_time_utc": "2026-11-07T08:00+00:00",
        "open": 1323.12,
        "high": 1330.08,
        "low": 1285.4,
        "close": 1290.6,
        "quote_volume": 24908942.62684,
        "trades": 73151
      }
    ],
    "risks": [
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "24h 动量未确认",
      "Blocking data-quality issue detected; paper plan creation is not allowed."
    ],
    "data_quality_status": "DATA_ERROR",
    "data_quality_message": "BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_ERROR",
        "provider_asset_id": "ZECUSDT",
        "provider_symbol": "ZECUSDT",
        "price_usd": 1290.6,
        "pct_24h": -0.09,
        "volume_24h": 229817849.1778,
        "last_updated": null,
        "fetched_at_utc": "2026-11-07T12:05:20+00:00",
        "price_diff_pct": 0.0,
        "pct_24h_diff": 0.0,
        "volume_note": "Binance USDT spot 24h quoteVolume.",
        "message": "[BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.",
        "blocking": true,
        "identity_status": "CONFIRMED",
        "issues": [
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "ZECUSDT",
              "interval": "1d",
              "row_index": 24,
              "open_time": 1780531200000,
              "range_pct": 42.369663962396345
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "ZECUSDT",
              "interval": "1d",
              "row_index": 25,
              "open_time": 1780617600000,
              "range_pct": 83.68383176075484
            }
          }
        ]
      },
      {
        "provider": "CoinGecko",
        "status": "DATA_OK",
        "provider_asset_id": "zcash",
        "provider_symbol": "ZEC",
        "price_usd": 1288.69,
        "pct_24h": -0.12315,
        "volume_24h": 1121739798.0,
        "last_updated": "2026-11-07T12:04:59.000Z",
        "fetched_at_utc": "2026-11-07T12:05:20+00:00",
        "price_diff_pct": 0.14799318146597357,
        "pct_24h_diff": 0.03315,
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
        "fetched_at_utc": "2026-11-07T12:05:20+00:00",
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
    "data_quality_state": "BLOCKED",
    "data_quality_issues": [
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "ZECUSDT",
          "interval": "1d",
          "row_index": 24,
          "open_time": 1780531200000,
          "range_pct": 42.369663962396345
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "ZECUSDT",
          "interval": "1d",
          "row_index": 25,
          "open_time": 1780617600000,
          "range_pct": 83.68383176075484
        }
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
    "rank": 3,
    "symbol": "PEPEUSDT",
    "base_asset": "PEPE",
    "price": 4.9e-06,
    "score": 8.432246189861868,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 4.900337646824195e-06,
    "entry_high": 4.914699999999999e-06,
    "stop_loss": 4.56055e-06,
    "take_profit_1": 5.601456470236291e-06,
    "take_profit_2": 5.948425293648388e-06,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": -3.733,
    "pct_3d": -1.8036072144288595,
    "pct_7d": -2.970297029702973,
    "quote_volume_24h": 41056005.05913465,
    "trades_24h": 142810,
    "high_low_range_24h": 6.557377049180335,
    "rsi_1h": 36.36363636363634,
    "rsi_4h": 45.36082474226805,
    "ema20_4h": 4.9439272467709365e-06,
    "ema50_4h": 4.890556533756682e-06,
    "ema20_1d": 4.6723619763426965e-06,
    "ema50_1d": 4.3500284324971e-06,
    "atr_4h": 1.5857142857142856e-07,
    "macd_hist_4h": -3.045568172913846e-09,
    "volume_ratio_24h": 0.7956406931893008,
    "support_level": 4.890556533756682e-06,
    "recent_low_4h_18": 4.63e-06,
    "recent_high_4h_36": 5.33e-06,
    "distance_to_support_pct": 0.1930959427242085,
    "binance_trade_url": "https://www.binance.com/en/trade/PEPE_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=PEPE",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=PEPE",
    "invalidation": "跌破 4.56055e-06 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-01T12:00+00:00",
        "open": 4.92e-06,
        "high": 4.95e-06,
        "low": 4.8e-06,
        "close": 4.82e-06,
        "quote_volume": 9568936.31375322,
        "trades": 41446
      },
      {
        "open_time_utc": "2026-11-01T16:00+00:00",
        "open": 4.81e-06,
        "high": 4.92e-06,
        "low": 4.81e-06,
        "close": 4.9e-06,
        "quote_volume": 3037646.66152763,
        "trades": 16271
      },
      {
        "open_time_utc": "2026-11-01T20:00+00:00",
        "open": 4.9e-06,
        "high": 4.94e-06,
        "low": 4.82e-06,
        "close": 4.88e-06,
        "quote_volume": 2706908.59224081,
        "trades": 15480
      },
      {
        "open_time_utc": "2026-11-02T00:00+00:00",
        "open": 4.89e-06,
        "high": 5e-06,
        "low": 4.86e-06,
        "close": 4.92e-06,
        "quote_volume": 6007929.58499202,
        "trades": 25602
      },
      {
        "open_time_utc": "2026-11-02T04:00+00:00",
        "open": 4.92e-06,
        "high": 4.95e-06,
        "low": 4.77e-06,
        "close": 4.82e-06,
        "quote_volume": 7123569.14970179,
        "trades": 24512
      },
      {
        "open_time_utc": "2026-11-02T08:00+00:00",
        "open": 4.81e-06,
        "high": 4.91e-06,
        "low": 4.81e-06,
        "close": 4.85e-06,
        "quote_volume": 5649922.30173465,
        "trades": 20644
      },
      {
        "open_time_utc": "2026-11-02T12:00+00:00",
        "open": 4.85e-06,
        "high": 4.89e-06,
        "low": 4.65e-06,
        "close": 4.68e-06,
        "quote_volume": 11155641.87142435,
        "trades": 39696
      },
      {
        "open_time_utc": "2026-11-02T16:00+00:00",
        "open": 4.68e-06,
        "high": 4.74e-06,
        "low": 4.59e-06,
        "close": 4.73e-06,
        "quote_volume": 11381273.80002227,
        "trades": 33289
      },
      {
        "open_time_utc": "2026-11-02T20:00+00:00",
        "open": 4.73e-06,
        "high": 4.81e-06,
        "low": 4.69e-06,
        "close": 4.78e-06,
        "quote_volume": 6056135.39376708,
        "trades": 17857
      },
      {
        "open_time_utc": "2026-11-03T00:00+00:00",
        "open": 4.78e-06,
        "high": 4.86e-06,
        "low": 4.66e-06,
        "close": 4.7e-06,
        "quote_volume": 6673947.13223787,
        "trades": 23326
      },
      {
        "open_time_utc": "2026-11-03T04:00+00:00",
        "open": 4.69e-06,
        "high": 4.76e-06,
        "low": 4.67e-06,
        "close": 4.69e-06,
        "quote_volume": 4685724.474886,
        "trades": 19712
      },
      {
        "open_time_utc": "2026-11-03T08:00+00:00",
        "open": 4.69e-06,
        "high": 4.84e-06,
        "low": 4.66e-06,
        "close": 4.79e-06,
        "quote_volume": 5094372.68563309,
        "trades": 17036
      },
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
      }
    ],
    "risks": [
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "24h 动量未确认",
      "7d 趋势未确认",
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
        "price_usd": 4.9e-06,
        "pct_24h": -3.733,
        "volume_24h": 41056005.05913465,
        "last_updated": null,
        "fetched_at_utc": "2026-11-07T12:05:20+00:00",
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
        "price_usd": 4.9e-06,
        "pct_24h": -3.53484,
        "volume_24h": 307682591.0,
        "last_updated": "2026-11-07T12:04:59.000Z",
        "fetched_at_utc": "2026-11-07T12:05:20+00:00",
        "price_diff_pct": 0.0,
        "pct_24h_diff": 0.1981600000000001,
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
        "fetched_at_utc": "2026-11-07T12:05:20+00:00",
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
    "rank": 4,
    "symbol": "ETHUSDT",
    "base_asset": "ETH",
    "price": 2245.3,
    "score": 6.1253691266749435,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 2210.6925600000004,
    "entry_high": 2232.228,
    "stop_loss": 2173.1858,
    "take_profit_1": 2437.75,
    "take_profit_2": 2535.26,
    "risk_reward_1": 4.480415325033011,
    "risk_reward_2": 6.50032315210852,
    "pct_24h": 0.067,
    "pct_3d": -2.9718202128716897,
    "pct_7d": -0.3417665335108677,
    "quote_volume_24h": 291430306.858463,
    "trades_24h": 1218312,
    "high_low_range_24h": 2.0027149321267146,
    "rsi_1h": 55.76596947428,
    "rsi_4h": 16.602647771769554,
    "ema20_4h": 2272.049059032189,
    "ema50_4h": 2290.8854611100173,
    "ema20_1d": 2336.379469925112,
    "ema50_1d": 2397.8078910239565,
    "atr_4h": 37.06857142857143,
    "macd_hist_4h": -7.111758769220414,
    "volume_ratio_24h": 0.5644658622686246,
    "support_level": 2206.28,
    "recent_low_4h_18": 2206.28,
    "recent_high_4h_36": 2450.0,
    "distance_to_support_pct": 1.7685878492303742,
    "binance_trade_url": "https://www.binance.com/en/trade/ETH_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ETH",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ETH",
    "invalidation": "跌破 2173.1858 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-01T12:00+00:00",
        "open": 2270.32,
        "high": 2273.22,
        "low": 2255.31,
        "close": 2266.97,
        "quote_volume": 40633725.394654,
        "trades": 170917
      },
      {
        "open_time_utc": "2026-11-01T16:00+00:00",
        "open": 2266.97,
        "high": 2271.77,
        "low": 2254.65,
        "close": 2259.3,
        "quote_volume": 29145463.569102,
        "trades": 98013
      },
      {
        "open_time_utc": "2026-11-01T20:00+00:00",
        "open": 2259.31,
        "high": 2277.81,
        "low": 2247.84,
        "close": 2275.31,
        "quote_volume": 41289446.675676,
        "trades": 157018
      },
      {
        "open_time_utc": "2026-11-02T00:00+00:00",
        "open": 2275.3,
        "high": 2317.84,
        "low": 2268.47,
        "close": 2309.25,
        "quote_volume": 142911978.706252,
        "trades": 441288
      },
      {
        "open_time_utc": "2026-11-02T04:00+00:00",
        "open": 2309.26,
        "high": 2311.0,
        "low": 2278.5,
        "close": 2284.62,
        "quote_volume": 92782421.221225,
        "trades": 187648
      },
      {
        "open_time_utc": "2026-11-02T08:00+00:00",
        "open": 2284.61,
        "high": 2304.43,
        "low": 2282.63,
        "close": 2286.62,
        "quote_volume": 110720781.549245,
        "trades": 249466
      },
      {
        "open_time_utc": "2026-11-02T12:00+00:00",
        "open": 2286.62,
        "high": 2304.72,
        "low": 2264.4,
        "close": 2273.41,
        "quote_volume": 112795485.146162,
        "trades": 446294
      },
      {
        "open_time_utc": "2026-11-02T16:00+00:00",
        "open": 2273.4,
        "high": 2278.08,
        "low": 2237.38,
        "close": 2254.18,
        "quote_volume": 78573233.41041,
        "trades": 418374
      },
      {
        "open_time_utc": "2026-11-02T20:00+00:00",
        "open": 2254.17,
        "high": 2261.67,
        "low": 2245.24,
        "close": 2253.29,
        "quote_volume": 38459760.500092,
        "trades": 208068
      },
      {
        "open_time_utc": "2026-11-03T00:00+00:00",
        "open": 2253.3,
        "high": 2264.66,
        "low": 2244.7,
        "close": 2253.49,
        "quote_volume": 35240293.136721,
        "trades": 194008
      },
      {
        "open_time_utc": "2026-11-03T04:00+00:00",
        "open": 2253.49,
        "high": 2265.44,
        "low": 2241.15,
        "close": 2258.64,
        "quote_volume": 73612315.005438,
        "trades": 222347
      },
      {
        "open_time_utc": "2026-11-03T08:00+00:00",
        "open": 2258.65,
        "high": 2275.0,
        "low": 2250.68,
        "close": 2267.14,
        "quote_volume": 43811308.346587,
        "trades": 202424
      },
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
        "price_usd": 2245.3,
        "pct_24h": 0.067,
        "volume_24h": 291430306.858463,
        "last_updated": null,
        "fetched_at_utc": "2026-11-07T12:05:20+00:00",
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
        "price_usd": 2242.82,
        "pct_24h": 0.1135,
        "volume_24h": 7699302509.0,
        "last_updated": "2026-11-07T12:04:59.000Z",
        "fetched_at_utc": "2026-11-07T12:05:20+00:00",
        "price_diff_pct": 0.11045294615418956,
        "pct_24h_diff": 0.0465,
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
        "fetched_at_utc": "2026-11-07T12:05:20+00:00",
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
    "symbol": "BTCUSDT",
    "base_asset": "BTC",
    "price": 75984.5,
    "score": 3.9507882452952714,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 75037.776,
    "entry_high": 75586.6575,
    "stop_loss": 73764.68,
    "take_profit_1": 80790.02995,
    "take_profit_2": 84021.631148,
    "risk_reward_1": 3.5396982979564178,
    "risk_reward_2": 5.6279208865314585,
    "pct_24h": -0.218,
    "pct_3d": -2.9547370303200537,
    "pct_7d": -2.0281094852912185,
    "quote_volume_24h": 960917629.0675398,
    "trades_24h": 2335594,
    "high_low_range_24h": 1.989637859203075,
    "rsi_1h": 52.99963898150311,
    "rsi_4h": 17.00441957118717,
    "ema20_4h": 76845.93247009494,
    "ema50_4h": 77786.89181158227,
    "ema20_1d": 79221.54977987551,
    "ema50_1d": 79837.58905644616,
    "atr_4h": 998.0821428571425,
    "macd_hist_4h": -137.8243663717368,
    "volume_ratio_24h": 0.8188270843307268,
    "support_level": 74888.0,
    "recent_low_4h_18": 74888.0,
    "recent_high_4h_36": 81196.01,
    "distance_to_support_pct": 1.4641865185343494,
    "binance_trade_url": "https://www.binance.com/en/trade/BTC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BTC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BTC",
    "invalidation": "跌破 73764.68 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-01T12:00+00:00",
        "open": 77962.63,
        "high": 78138.01,
        "low": 77749.09,
        "close": 77988.03,
        "quote_volume": 92332237.2264473,
        "trades": 240891
      },
      {
        "open_time_utc": "2026-11-01T16:00+00:00",
        "open": 77988.03,
        "high": 78172.7,
        "low": 77622.81,
        "close": 77799.29,
        "quote_volume": 69120273.3657755,
        "trades": 158809
      },
      {
        "open_time_utc": "2026-11-01T20:00+00:00",
        "open": 77799.29,
        "high": 78422.23,
        "low": 77620.0,
        "close": 78354.0,
        "quote_volume": 81560601.3410691,
        "trades": 232257
      },
      {
        "open_time_utc": "2026-11-02T00:00+00:00",
        "open": 78354.01,
        "high": 78878.01,
        "low": 78044.11,
        "close": 78634.01,
        "quote_volume": 142873615.9907846,
        "trades": 398878
      },
      {
        "open_time_utc": "2026-11-02T04:00+00:00",
        "open": 78634.01,
        "high": 78723.76,
        "low": 77926.7,
        "close": 78113.85,
        "quote_volume": 103748975.798375,
        "trades": 268258
      },
      {
        "open_time_utc": "2026-11-02T08:00+00:00",
        "open": 78113.85,
        "high": 78405.66,
        "low": 77788.07,
        "close": 77894.16,
        "quote_volume": 150690222.8763747,
        "trades": 285376
      },
      {
        "open_time_utc": "2026-11-02T12:00+00:00",
        "open": 77894.17,
        "high": 78254.17,
        "low": 77298.28,
        "close": 77519.24,
        "quote_volume": 272425761.7698484,
        "trades": 947059
      },
      {
        "open_time_utc": "2026-11-02T16:00+00:00",
        "open": 77519.25,
        "high": 77685.74,
        "low": 76705.0,
        "close": 77096.29,
        "quote_volume": 195389616.4140518,
        "trades": 743665
      },
      {
        "open_time_utc": "2026-11-02T20:00+00:00",
        "open": 77096.28,
        "high": 77220.0,
        "low": 76714.76,
        "close": 76816.0,
        "quote_volume": 118115117.8948305,
        "trades": 426195
      },
      {
        "open_time_utc": "2026-11-03T00:00+00:00",
        "open": 76816.01,
        "high": 77314.01,
        "low": 76541.6,
        "close": 76937.05,
        "quote_volume": 241974287.6938082,
        "trades": 517956
      },
      {
        "open_time_utc": "2026-11-03T04:00+00:00",
        "open": 76937.06,
        "high": 77156.01,
        "low": 76388.88,
        "close": 76829.55,
        "quote_volume": 159875496.9199355,
        "trades": 350761
      },
      {
        "open_time_utc": "2026-11-03T08:00+00:00",
        "open": 76829.56,
        "high": 77279.07,
        "low": 76512.0,
        "close": 77108.37,
        "quote_volume": 129527865.5052424,
        "trades": 335434
      },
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
        "price_usd": 75984.5,
        "pct_24h": -0.218,
        "volume_24h": 960917629.0675398,
        "last_updated": null,
        "fetched_at_utc": "2026-11-07T12:05:20+00:00",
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
        "price_usd": 75914.0,
        "pct_24h": -0.21845,
        "volume_24h": 21858923035.0,
        "last_updated": "2026-11-07T12:03:49.000Z",
        "fetched_at_utc": "2026-11-07T12:05:20+00:00",
        "price_diff_pct": 0.09278208055590284,
        "pct_24h_diff": 0.00045000000000000595,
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
        "fetched_at_utc": "2026-11-07T12:05:20+00:00",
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
