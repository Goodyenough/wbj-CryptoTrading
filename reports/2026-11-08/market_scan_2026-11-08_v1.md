---
created: 2026-11-08 20:05:27 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: 45d166c4416e
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-11-08 20:05:27 CST
- Run ID：`20261108_120503_1466ba09`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：45d166c4416e
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-11-08T12:05:06.404000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-2.209829029973709; ETH 7d=-0.6836136651800384.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- ONEUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PRICE_DIFF_ERROR] price diff 5237.76% exceeds error threshold; [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 2 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ripple&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `ONE` | `WATCH_ONLY` | 涨幅较远，只等深回调 | 0.0016750357 - 0.0017064277 | 0.001011595 | 0.0030490051 | 0.0037281419 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 2 | `ZEC` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 1,270.90 - 1,284.15 | 1,195.13 | 1,442.31 | 1,524.71 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 3 | `BNB` | `REJECT` | 回踩支撑/4h EMA 附近 | 699.26 - 701.01 | 673.68 | 753.04 | 783.16 或跌破 4h 关键支撑 | 2.00-3.14 | 只观察 |
| 4 | `BTC` | `REJECT` | 回踩支撑/4h EMA 附近 | 75,037.78 - 75,224.74 | 73,764.68 | 80,790.03 | 84,021.63 或跌破 4h 关键支撑 | 4.14-6.51 | 只观察 |
| 5 | `SOL` | `REJECT` | 回踩支撑/4h EMA 附近 | 88.4766 - 88.9640 | 86.9755 | 97.6493 | 101.56 或跌破 4h 关键支撑 | 5.12-7.36 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `ONE` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 5237.76% | 1.09 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_IDENTITY_AMBIGUOUS, EXTERNAL_PRICE_DIFF_ERROR, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PRICE_DIFF_ERROR] price diff 5237.76% exceeds error threshold; [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 2 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `ZEC` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 0.03% | 0.24 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `BNB` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.20% | 0.10 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `BTC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.11% | 0.03 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `SOL` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.06% | 0.03 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. ONE `ONEUSDT`

![ONEUSDT evidence chart](charts/45d166c4416e_ONEUSDT.svg)

- 入选原因：涨幅较远，只等深回调；24h -2.73%，7d +64.14%，4h RSI 68.54，24h 成交额 $44.0M。
- 交易失效条件：跌破 0.001011595 或 4h 收盘重新失守关键支撑。
- 主要风险：距离支撑偏远，不能追市价；24h 振幅较大，回撤风险高；成交量突增，可能是事件驱动；日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PRICE_DIFF_ERROR] price diff 5237.76% exceeds error threshold; [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 2 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/ONE_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AONEUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=ONE)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=ONE)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | ONEUSDT | 0.001904 | -2.73% | $44.0M | 0.00% | 0.00 pts | 2026-11-08T12:05:13+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_ERROR | UNCONFIRMED | yes | cross-2 | 0.10163 | -1.63% | $1.9M | 5237.76% | 1.09 pts | 2026-11-08T12:04:51.000Z | EXTERNAL_IDENTITY_AMBIGUOUS, EXTERNAL_PRICE_DIFF_ERROR | [EXTERNAL_PRICE_DIFF_ERROR] price diff 5237.76% exceeds error threshold; [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 2 exact matches; selected highest market-cap rank |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-08T12:05:13+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.001904 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -2.73% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +64.14% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.0017030217 | 判断短期趋势支撑 |
| 4h EMA50 | 0.0014558376 | 判断中期趋势支撑 |
| 1d EMA20 | 0.001430484 | 判断日线趋势 |
| 1d EMA50 | 0.0015442505 | 判断日线趋势 |
| 4h RSI14 | 68.54 | 判断是否过热/过弱 |
| 4h ATR14 | 0.00030528571 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.001027 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 0.002476 | TP/压力参考 |
| 支撑位 | 0.0017030217 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.0017030217`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.0016750357 - 0.0017064277`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.001011595`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `0.0030490051`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `0.0037281419`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-06T20:00+00:00 | 0.001595 | 0.00197 | 0.001561 | 0.001804 | $5.5M | 83271 |
| 2026-11-07T00:00+00:00 | 0.001806 | 0.001939 | 0.001673 | 0.001752 | $4.5M | 61397 |
| 2026-11-07T04:00+00:00 | 0.001752 | 0.001985 | 0.001746 | 0.001929 | $5.1M | 63092 |
| 2026-11-07T08:00+00:00 | 0.001928 | 0.00209 | 0.001829 | 0.001946 | $6.9M | 79266 |
| 2026-11-07T12:00+00:00 | 0.001944 | 0.002114 | 0.001856 | 0.002046 | $7.4M | 96570 |
| 2026-11-07T16:00+00:00 | 0.002043 | 0.002476 | 0.002018 | 0.002375 | $12.8M | 151769 |
| 2026-11-07T20:00+00:00 | 0.002376 | 0.00243 | 0.001938 | 0.002099 | $8.4M | 88504 |
| 2026-11-08T00:00+00:00 | 0.002099 | 0.00217 | 0.001814 | 0.001848 | $4.1M | 43137 |
| 2026-11-08T04:00+00:00 | 0.00185 | 0.002059 | 0.001807 | 0.002013 | $3.9M | 44688 |
| 2026-11-08T08:00+00:00 | 0.002013 | 0.002254 | 0.001868 | 0.001904 | $7.4M | 67487 |

### 2. ZEC `ZECUSDT`

![ZECUSDT evidence chart](charts/45d166c4416e_ZECUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -0.84%，7d +3.75%，4h RSI 49.61，24h 成交额 $108.4M。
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
| Binance | DATA_ERROR | CONFIRMED | yes | ZECUSDT | 1,280.31 | -0.84% | $108.4M | 0.00% | 0.00 pts | 2026-11-08T12:05:13+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_OK | CONFIRMED | no | zcash | 1,280.67 | -0.60% | $640.6M | 0.03% | 0.24 pts | 2026-11-08T12:04:51.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-08T12:05:13+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1,280.31 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -0.84% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +3.75% | 判断短线趋势是否延续 |
| 4h EMA20 | 1,280.84 | 判断短期趋势支撑 |
| 4h EMA50 | 1,268.36 | 判断中期趋势支撑 |
| 1d EMA20 | 1,251.75 | 判断日线趋势 |
| 1d EMA50 | 1,219.39 | 判断日线趋势 |
| 4h RSI14 | 49.61 | 判断是否过热/过弱 |
| 4h ATR14 | 40.4621 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 1,213.33 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1,388.00 | TP/压力参考 |
| 支撑位 | 1,268.36 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `1,268.36`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `1,270.90 - 1,284.15`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1,195.13`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1,442.31`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1,524.71`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-06T20:00+00:00 | 1,347.88 | 1,354.64 | 1,317.61 | 1,323.01 | $19.9M | 71883 |
| 2026-11-07T00:00+00:00 | 1,322.89 | 1,364.21 | 1,320.36 | 1,329.13 | $19.8M | 72777 |
| 2026-11-07T04:00+00:00 | 1,329.04 | 1,334.17 | 1,306.06 | 1,323.20 | $19.0M | 56297 |
| 2026-11-07T08:00+00:00 | 1,323.12 | 1,330.08 | 1,285.40 | 1,290.60 | $24.9M | 73151 |
| 2026-11-07T12:00+00:00 | 1,290.64 | 1,297.95 | 1,250.90 | 1,258.67 | $34.2M | 115674 |
| 2026-11-07T16:00+00:00 | 1,258.65 | 1,274.43 | 1,258.17 | 1,266.56 | $16.3M | 48700 |
| 2026-11-07T20:00+00:00 | 1,266.51 | 1,267.78 | 1,236.64 | 1,261.51 | $19.2M | 55382 |
| 2026-11-08T00:00+00:00 | 1,261.51 | 1,272.42 | 1,237.73 | 1,264.18 | $16.3M | 58020 |
| 2026-11-08T04:00+00:00 | 1,264.19 | 1,268.69 | 1,252.61 | 1,265.51 | $11.8M | 46435 |
| 2026-11-08T08:00+00:00 | 1,265.51 | 1,290.00 | 1,257.06 | 1,280.31 | $10.5M | 40928 |

### 3. BNB `BNBUSDT`

![BNBUSDT evidence chart](charts/45d166c4416e_BNBUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +0.64%，7d -1.98%，4h RSI 61.33，24h 成交额 $36.8M。
- 交易失效条件：跌破 673.6809 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/BNB_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ABNBUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=BNB)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=BNB)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | BNBUSDT | 699.13 | +0.64% | $36.8M | 0.00% | 0.00 pts | 2026-11-08T12:05:13+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | binancecoin | 697.73 | +0.54% | $585.9M | 0.20% | 0.10 pts | 2026-11-08T12:04:51.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-08T12:05:13+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 699.13 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +0.64% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -1.98% | 判断短线趋势是否延续 |
| 4h EMA20 | 697.86 | 判断短期趋势支撑 |
| 4h EMA50 | 704.05 | 判断中期趋势支撑 |
| 1d EMA20 | 716.51 | 判断日线趋势 |
| 1d EMA50 | 724.50 | 判断日线趋势 |
| 4h RSI14 | 61.33 | 判断是否过热/过弱 |
| 4h ATR14 | 4.5000 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 683.94 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 723.42 | TP/压力参考 |
| 支撑位 | 697.86 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `697.86`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `699.26 - 701.01`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `673.68`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `753.04`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `783.16`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-06T20:00+00:00 | 693.99 | 696.47 | 692.40 | 693.67 | $5.5M | 29648 |
| 2026-11-07T00:00+00:00 | 693.67 | 697.19 | 693.02 | 694.13 | $4.8M | 91017 |
| 2026-11-07T04:00+00:00 | 694.13 | 695.50 | 693.65 | 694.94 | $6.8M | 38389 |
| 2026-11-07T08:00+00:00 | 694.94 | 696.51 | 694.10 | 694.80 | $4.6M | 43438 |
| 2026-11-07T12:00+00:00 | 694.80 | 695.89 | 693.40 | 693.94 | $6.4M | 42083 |
| 2026-11-07T16:00+00:00 | 693.95 | 697.51 | 693.80 | 696.99 | $7.0M | 36889 |
| 2026-11-07T20:00+00:00 | 697.00 | 697.44 | 693.90 | 696.20 | $4.9M | 30057 |
| 2026-11-08T00:00+00:00 | 696.20 | 696.37 | 694.20 | 696.31 | $7.6M | 84250 |
| 2026-11-08T04:00+00:00 | 696.31 | 702.00 | 695.82 | 700.30 | $6.1M | 45149 |
| 2026-11-08T08:00+00:00 | 700.30 | 701.01 | 696.87 | 699.13 | $4.8M | 50255 |

### 4. BTC `BTCUSDT`

![BTCUSDT evidence chart](charts/45d166c4416e_BTCUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -0.00%，7d -2.45%，4h RSI 51.72，24h 成交额 $386.0M。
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
| Binance | DATA_OK | CONFIRMED | no | BTCUSDT | 75,981.09 | -0.00% | $386.0M | 0.00% | 0.00 pts | 2026-11-08T12:05:13+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | bitcoin | 75,900.00 | -0.03% | $10.58B | 0.11% | 0.03 pts | 2026-11-08T12:03:53.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-08T12:05:13+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 75,981.09 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -0.00% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -2.45% | 判断短线趋势是否延续 |
| 4h EMA20 | 76,418.00 | 判断短期趋势支撑 |
| 4h EMA50 | 77,387.72 | 判断中期趋势支撑 |
| 1d EMA20 | 78,902.13 | 判断日线趋势 |
| 1d EMA50 | 79,681.60 | 判断日线趋势 |
| 4h RSI14 | 51.72 | 判断是否过热/过弱 |
| 4h ATR14 | 481.06 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 74,888.00 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 81,196.01 | TP/压力参考 |
| 支撑位 | 74,888.00 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `74,888.00`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `75,037.78 - 75,224.74`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `73,764.68`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `80,790.03`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `84,021.63`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-06T20:00+00:00 | 75,888.00 | 76,208.25 | 75,732.00 | 75,844.00 | $192.3M | 211274 |
| 2026-11-07T00:00+00:00 | 75,844.00 | 76,102.52 | 75,790.00 | 75,893.66 | $84.7M | 128846 |
| 2026-11-07T04:00+00:00 | 75,893.66 | 76,120.32 | 75,847.30 | 76,094.95 | $90.4M | 105257 |
| 2026-11-07T08:00+00:00 | 76,094.95 | 76,249.99 | 75,931.25 | 75,984.50 | $56.2M | 112729 |
| 2026-11-07T12:00+00:00 | 75,984.51 | 76,017.83 | 75,600.82 | 75,758.01 | $61.6M | 123764 |
| 2026-11-07T16:00+00:00 | 75,758.01 | 75,891.52 | 75,695.89 | 75,805.19 | $32.3M | 88750 |
| 2026-11-07T20:00+00:00 | 75,805.19 | 75,924.00 | 75,571.08 | 75,867.59 | $70.8M | 126823 |
| 2026-11-08T00:00+00:00 | 75,867.58 | 75,928.95 | 75,655.76 | 75,918.01 | $77.7M | 97515 |
| 2026-11-08T04:00+00:00 | 75,918.01 | 76,000.01 | 75,779.89 | 75,975.64 | $80.6M | 88605 |
| 2026-11-08T08:00+00:00 | 75,975.64 | 76,037.07 | 75,803.75 | 75,981.09 | $63.6M | 94340 |

### 5. SOL `SOLUSDT`

![SOLUSDT evidence chart](charts/45d166c4416e_SOLUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -0.28%，7d -5.45%，4h RSI 48.95，24h 成交额 $54.7M。
- 交易失效条件：跌破 86.9755 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | SOLUSDT | 89.7000 | -0.28% | $54.7M | 0.00% | 0.00 pts | 2026-11-08T12:05:13+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | solana | 89.6500 | -0.31% | $876.0M | 0.06% | 0.03 pts | 2026-11-08T12:04:51.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-08T12:05:13+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 89.7000 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -0.28% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -5.45% | 判断短线趋势是否延续 |
| 4h EMA20 | 90.6127 | 判断短期趋势支撑 |
| 4h EMA50 | 92.9204 | 判断中期趋势支撑 |
| 1d EMA20 | 97.2512 | 判断日线趋势 |
| 1d EMA50 | 101.47 | 判断日线趋势 |
| 4h RSI14 | 48.95 | 判断是否过热/过弱 |
| 4h ATR14 | 0.94857 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 88.3000 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 98.1400 | TP/压力参考 |
| 支撑位 | 88.3000 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `88.3000`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `88.4766 - 88.9640`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `86.9755`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `97.6493`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `101.56`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-06T20:00+00:00 | 90.1800 | 90.7200 | 89.7200 | 90.1300 | $12.6M | 44110 |
| 2026-11-07T00:00+00:00 | 90.1400 | 90.6700 | 89.7600 | 90.0600 | $9.7M | 25715 |
| 2026-11-07T04:00+00:00 | 90.0600 | 90.3200 | 89.9200 | 90.2300 | $5.7M | 20776 |
| 2026-11-07T08:00+00:00 | 90.2200 | 90.3900 | 89.7000 | 89.9900 | $7.0M | 21665 |
| 2026-11-07T12:00+00:00 | 89.9800 | 90.1500 | 89.2000 | 89.5600 | $13.0M | 33875 |
| 2026-11-07T16:00+00:00 | 89.5700 | 89.9500 | 89.4400 | 89.6400 | $7.3M | 22548 |
| 2026-11-07T20:00+00:00 | 89.6500 | 89.8500 | 88.7300 | 89.8100 | $10.0M | 36088 |
| 2026-11-08T00:00+00:00 | 89.8200 | 89.8200 | 88.8300 | 89.3200 | $8.3M | 25366 |
| 2026-11-08T04:00+00:00 | 89.3200 | 89.4500 | 88.9200 | 89.3500 | $8.4M | 22772 |
| 2026-11-08T08:00+00:00 | 89.3500 | 89.8700 | 89.0300 | 89.7000 | $7.9M | 25909 |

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
    "price": 0.001904,
    "score": 45.086060817688846,
    "setup": "涨幅较远，只等深回调",
    "verdict": "只观察",
    "entry_low": 0.0016750357142857144,
    "entry_high": 0.0017064277186219108,
    "stop_loss": 0.001011595,
    "take_profit_1": 0.0030490051493614377,
    "take_profit_2": 0.0037281418658152506,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0000000000000004,
    "pct_24h": -2.727,
    "pct_3d": 71.68620378719568,
    "pct_7d": 64.13793103448278,
    "quote_volume_24h": 43999154.0980775,
    "trades_24h": 492211,
    "high_low_range_24h": 37.02268954067514,
    "rsi_1h": 34.566787003610116,
    "rsi_4h": 68.5413808870599,
    "ema20_4h": 0.001703021675271368,
    "ema50_4h": 0.0014558375683298007,
    "ema20_1d": 0.0014304840483012663,
    "ema50_1d": 0.001544250540459821,
    "atr_4h": 0.00030528571428571426,
    "macd_hist_4h": 2.6983005099518744e-05,
    "volume_ratio_24h": 6.736278133285942,
    "support_level": 0.001703021675271368,
    "recent_low_4h_18": 0.001027,
    "recent_high_4h_36": 0.002476,
    "distance_to_support_pct": 11.801278142664117,
    "binance_trade_url": "https://www.binance.com/en/trade/ONE_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AONEUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ONE",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ONE",
    "invalidation": "跌破 0.001011595 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-07T12:00+00:00",
        "open": 0.001944,
        "high": 0.002114,
        "low": 0.001856,
        "close": 0.002046,
        "quote_volume": 7401139.7063043,
        "trades": 96570
      },
      {
        "open_time_utc": "2026-11-07T16:00+00:00",
        "open": 0.002043,
        "high": 0.002476,
        "low": 0.002018,
        "close": 0.002375,
        "quote_volume": 12840855.1467463,
        "trades": 151769
      },
      {
        "open_time_utc": "2026-11-07T20:00+00:00",
        "open": 0.002376,
        "high": 0.00243,
        "low": 0.001938,
        "close": 0.002099,
        "quote_volume": 8363860.2882137,
        "trades": 88504
      },
      {
        "open_time_utc": "2026-11-08T00:00+00:00",
        "open": 0.002099,
        "high": 0.00217,
        "low": 0.001814,
        "close": 0.001848,
        "quote_volume": 4070962.3826022,
        "trades": 43137
      },
      {
        "open_time_utc": "2026-11-08T04:00+00:00",
        "open": 0.00185,
        "high": 0.002059,
        "low": 0.001807,
        "close": 0.002013,
        "quote_volume": 3917691.8534858,
        "trades": 44688
      },
      {
        "open_time_utc": "2026-11-08T08:00+00:00",
        "open": 0.002013,
        "high": 0.002254,
        "low": 0.001868,
        "close": 0.001904,
        "quote_volume": 7420312.4765512,
        "trades": 67487
      }
    ],
    "risks": [
      "距离支撑偏远，不能追市价",
      "24h 振幅较大，回撤风险高",
      "成交量突增，可能是事件驱动",
      "日线趋势未完全确认",
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "24h 动量未确认",
      "Blocking data-quality issue detected; paper plan creation is not allowed."
    ],
    "data_quality_status": "DATA_ERROR",
    "data_quality_message": "BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PRICE_DIFF_ERROR] price diff 5237.76% exceeds error threshold; [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 2 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_ERROR",
        "provider_asset_id": "ONEUSDT",
        "provider_symbol": "ONEUSDT",
        "price_usd": 0.001904,
        "pct_24h": -2.727,
        "volume_24h": 43999154.0980775,
        "last_updated": null,
        "fetched_at_utc": "2026-11-08T12:05:13+00:00",
        "price_diff_pct": 0.0,
        "pct_24h_diff": 0.0,
        "volume_note": "Binance USDT spot 24h quoteVolume.",
        "message": "[BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.",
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
              "row_index": 70,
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
              "row_index": 92,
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
              "row_index": 127,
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
              "row_index": 128,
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
              "row_index": 129,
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
              "row_index": 130,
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
              "row_index": 132,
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
              "row_index": 133,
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
              "row_index": 178,
              "open_time": 1793923200000,
              "range_pct": 85.67389255419413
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
              "open_time": 1794009600000,
              "range_pct": 47.99760908547519
            }
          }
        ]
      },
      {
        "provider": "CoinGecko",
        "status": "DATA_ERROR",
        "provider_asset_id": "cross-2",
        "provider_symbol": "ONE",
        "price_usd": 0.101631,
        "pct_24h": -1.63244,
        "volume_24h": 1927304.0,
        "last_updated": "2026-11-08T12:04:51.000Z",
        "fetched_at_utc": "2026-11-08T12:05:13+00:00",
        "price_diff_pct": 5237.762605042016,
        "pct_24h_diff": 1.09456,
        "volume_note": "CoinGecko total market volume; not the same venue scope as Binance quoteVolume.",
        "message": "[EXTERNAL_PRICE_DIFF_ERROR] price diff 5237.76% exceeds error threshold; [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 2 exact matches; selected highest market-cap rank",
        "blocking": true,
        "identity_status": "UNCONFIRMED",
        "issues": [
          {
            "provider": "CoinGecko",
            "code": "EXTERNAL_PRICE_DIFF_ERROR",
            "severity": "ERROR",
            "blocking": true,
            "message": "price diff 5237.76% exceeds error threshold",
            "context": {
              "price_diff_pct": 5237.762605042016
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
        "fetched_at_utc": "2026-11-08T12:05:13+00:00",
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
          "row_index": 70,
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
          "row_index": 92,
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
          "row_index": 127,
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
          "row_index": 128,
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
          "row_index": 129,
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
          "row_index": 130,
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
          "row_index": 132,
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
          "row_index": 133,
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
          "row_index": 178,
          "open_time": 1793923200000,
          "range_pct": 85.67389255419413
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
          "open_time": 1794009600000,
          "range_pct": 47.99760908547519
        }
      },
      {
        "provider": "CoinGecko",
        "code": "EXTERNAL_PRICE_DIFF_ERROR",
        "severity": "ERROR",
        "blocking": true,
        "message": "price diff 5237.76% exceeds error threshold",
        "context": {
          "price_diff_pct": 5237.762605042016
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
    "price": 1280.31,
    "score": 29.19240603642502,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 1270.8973106852375,
    "entry_high": 1284.1509299999998,
    "stop_loss": 1195.13005,
    "take_profit_1": 1442.3122610278556,
    "take_profit_2": 1524.7063313704741,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": -0.844,
    "pct_3d": -1.3659055190903269,
    "pct_7d": 3.75199552677854,
    "quote_volume_24h": 108360764.64739,
    "trades_24h": 365212,
    "high_low_range_24h": 4.957788847198863,
    "rsi_1h": 68.64427259545658,
    "rsi_4h": 49.60824569489251,
    "ema20_4h": 1280.8433007444926,
    "ema50_4h": 1268.360589506225,
    "ema20_1d": 1251.745010822711,
    "ema50_1d": 1219.3918219483353,
    "atr_4h": 40.46214285714287,
    "macd_hist_4h": -6.314869750504135,
    "volume_ratio_24h": 0.5290017130661684,
    "support_level": 1268.360589506225,
    "recent_low_4h_18": 1213.33,
    "recent_high_4h_36": 1388.0,
    "distance_to_support_pct": 0.9421146157203353,
    "binance_trade_url": "https://www.binance.com/en/trade/ZEC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ZEC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ZEC",
    "invalidation": "跌破 1195.13 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-07T12:00+00:00",
        "open": 1290.64,
        "high": 1297.95,
        "low": 1250.9,
        "close": 1258.67,
        "quote_volume": 34225863.5572,
        "trades": 115674
      },
      {
        "open_time_utc": "2026-11-07T16:00+00:00",
        "open": 1258.65,
        "high": 1274.43,
        "low": 1258.17,
        "close": 1266.56,
        "quote_volume": 16299583.61107,
        "trades": 48700
      },
      {
        "open_time_utc": "2026-11-07T20:00+00:00",
        "open": 1266.51,
        "high": 1267.78,
        "low": 1236.64,
        "close": 1261.51,
        "quote_volume": 19206961.64239,
        "trades": 55382
      },
      {
        "open_time_utc": "2026-11-08T00:00+00:00",
        "open": 1261.51,
        "high": 1272.42,
        "low": 1237.73,
        "close": 1264.18,
        "quote_volume": 16328158.44199,
        "trades": 58020
      },
      {
        "open_time_utc": "2026-11-08T04:00+00:00",
        "open": 1264.19,
        "high": 1268.69,
        "low": 1252.61,
        "close": 1265.51,
        "quote_volume": 11838924.32037,
        "trades": 46435
      },
      {
        "open_time_utc": "2026-11-08T08:00+00:00",
        "open": 1265.51,
        "high": 1290.0,
        "low": 1257.06,
        "close": 1280.31,
        "quote_volume": 10454476.94129,
        "trades": 40928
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
        "price_usd": 1280.31,
        "pct_24h": -0.844,
        "volume_24h": 108360764.64739,
        "last_updated": null,
        "fetched_at_utc": "2026-11-08T12:05:13+00:00",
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
              "row_index": 23,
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
              "row_index": 24,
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
        "price_usd": 1280.67,
        "pct_24h": -0.60099,
        "volume_24h": 640589290.0,
        "last_updated": "2026-11-08T12:04:51.000Z",
        "fetched_at_utc": "2026-11-08T12:05:13+00:00",
        "price_diff_pct": 0.028118190125838848,
        "pct_24h_diff": 0.24300999999999995,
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
        "fetched_at_utc": "2026-11-08T12:05:13+00:00",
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
          "row_index": 23,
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
          "row_index": 24,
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
    "symbol": "BNBUSDT",
    "base_asset": "BNB",
    "price": 699.13,
    "score": 19.752155853507382,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 699.255895776868,
    "entry_high": 701.010175426016,
    "stop_loss": 673.6809000000001,
    "take_profit_1": 753.0373068043258,
    "take_profit_2": 783.1587990764989,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.1387168403344785,
    "pct_24h": 0.642,
    "pct_3d": -1.6487303931912556,
    "pct_7d": -1.9755475168952152,
    "quote_volume_24h": 36847704.88107,
    "trades_24h": 288300,
    "high_low_range_24h": 1.24026535910009,
    "rsi_1h": 61.426380368098464,
    "rsi_4h": 61.3338961587168,
    "ema20_4h": 697.860175426016,
    "ema50_4h": 704.0540799273938,
    "ema20_1d": 716.5129654338848,
    "ema50_1d": 724.5008501204197,
    "atr_4h": 4.5,
    "macd_hist_4h": 0.9444313036697491,
    "volume_ratio_24h": 0.4262445222046901,
    "support_level": 697.860175426016,
    "recent_low_4h_18": 683.94,
    "recent_high_4h_36": 723.42,
    "distance_to_support_pct": 0.18195974189367803,
    "binance_trade_url": "https://www.binance.com/en/trade/BNB_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABNBUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BNB",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BNB",
    "invalidation": "跌破 673.6809 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-02T12:00+00:00",
        "open": 704.76,
        "high": 708.19,
        "low": 700.4,
        "close": 702.07,
        "quote_volume": 19344215.43673,
        "trades": 136988
      },
      {
        "open_time_utc": "2026-11-02T16:00+00:00",
        "open": 702.08,
        "high": 704.01,
        "low": 693.77,
        "close": 697.45,
        "quote_volume": 13967378.25458,
        "trades": 103947
      },
      {
        "open_time_utc": "2026-11-02T20:00+00:00",
        "open": 697.45,
        "high": 700.52,
        "low": 694.86,
        "close": 699.25,
        "quote_volume": 6709425.32041,
        "trades": 50870
      },
      {
        "open_time_utc": "2026-11-03T00:00+00:00",
        "open": 699.25,
        "high": 701.93,
        "low": 694.45,
        "close": 696.88,
        "quote_volume": 8752372.68976,
        "trades": 106352
      },
      {
        "open_time_utc": "2026-11-03T04:00+00:00",
        "open": 696.88,
        "high": 697.89,
        "low": 691.66,
        "close": 695.16,
        "quote_volume": 14169719.09536,
        "trades": 81282
      },
      {
        "open_time_utc": "2026-11-03T08:00+00:00",
        "open": 695.17,
        "high": 699.79,
        "low": 691.83,
        "close": 697.66,
        "quote_volume": 9986190.68996,
        "trades": 74427
      },
      {
        "open_time_utc": "2026-11-03T12:00+00:00",
        "open": 697.66,
        "high": 703.3,
        "low": 695.23,
        "close": 701.49,
        "quote_volume": 17029313.57134,
        "trades": 109045
      },
      {
        "open_time_utc": "2026-11-03T16:00+00:00",
        "open": 701.49,
        "high": 701.64,
        "low": 695.83,
        "close": 696.94,
        "quote_volume": 8602912.02046,
        "trades": 63407
      },
      {
        "open_time_utc": "2026-11-03T20:00+00:00",
        "open": 696.94,
        "high": 702.22,
        "low": 694.6,
        "close": 698.14,
        "quote_volume": 6738080.99455,
        "trades": 33437
      },
      {
        "open_time_utc": "2026-11-04T00:00+00:00",
        "open": 698.15,
        "high": 699.33,
        "low": 680.74,
        "close": 686.16,
        "quote_volume": 28130697.48236,
        "trades": 186708
      },
      {
        "open_time_utc": "2026-11-04T04:00+00:00",
        "open": 686.16,
        "high": 705.38,
        "low": 685.76,
        "close": 703.44,
        "quote_volume": 21156812.23908,
        "trades": 96397
      },
      {
        "open_time_utc": "2026-11-04T08:00+00:00",
        "open": 703.44,
        "high": 705.7,
        "low": 700.97,
        "close": 702.19,
        "quote_volume": 22710290.03293,
        "trades": 127281
      },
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
        "provider_asset_id": "BNBUSDT",
        "provider_symbol": "BNBUSDT",
        "price_usd": 699.13,
        "pct_24h": 0.642,
        "volume_24h": 36847704.88107,
        "last_updated": null,
        "fetched_at_utc": "2026-11-08T12:05:13+00:00",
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
        "price_usd": 697.73,
        "pct_24h": 0.54433,
        "volume_24h": 585895806.0,
        "last_updated": "2026-11-08T12:04:51.000Z",
        "fetched_at_utc": "2026-11-08T12:05:13+00:00",
        "price_diff_pct": 0.20024888075178826,
        "pct_24h_diff": 0.09767000000000003,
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
        "fetched_at_utc": "2026-11-08T12:05:13+00:00",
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
    "price": 75981.09,
    "score": 16.731001545446652,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 75037.776,
    "entry_high": 75224.743,
    "stop_loss": 73764.68,
    "take_profit_1": 80790.02995,
    "take_profit_2": 84021.631148,
    "risk_reward_1": 4.140827847922472,
    "risk_reward_2": 6.505564914445119,
    "pct_24h": -0.002,
    "pct_3d": -4.620671760604578,
    "pct_7d": -2.450801784362111,
    "quote_volume_24h": 385991394.1678021,
    "trades_24h": 616441,
    "high_low_range_24h": 0.6166247723335516,
    "rsi_1h": 64.46432781921331,
    "rsi_4h": 51.7197843101746,
    "ema20_4h": 76417.99859073138,
    "ema50_4h": 77387.7166547815,
    "ema20_1d": 78902.12503161732,
    "ema50_1d": 79681.6030821843,
    "atr_4h": 481.06142857142964,
    "macd_hist_4h": 32.40126313648591,
    "volume_ratio_24h": 0.30916751885929084,
    "support_level": 74888.0,
    "recent_low_4h_18": 74888.0,
    "recent_high_4h_36": 81196.01,
    "distance_to_support_pct": 1.459633052024345,
    "binance_trade_url": "https://www.binance.com/en/trade/BTC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BTC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BTC",
    "invalidation": "跌破 73764.68 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
        "price_usd": 75981.09,
        "pct_24h": -0.002,
        "volume_24h": 385991394.1678021,
        "last_updated": null,
        "fetched_at_utc": "2026-11-08T12:05:13+00:00",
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
        "price_usd": 75900.0,
        "pct_24h": -0.02866,
        "volume_24h": 10575854144.0,
        "last_updated": "2026-11-08T12:03:53.000Z",
        "fetched_at_utc": "2026-11-08T12:05:13+00:00",
        "price_diff_pct": 0.10672392301820954,
        "pct_24h_diff": 0.026660000000000003,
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
        "fetched_at_utc": "2026-11-08T12:05:13+00:00",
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
    "symbol": "SOLUSDT",
    "base_asset": "SOL",
    "price": 89.7,
    "score": 12.392460583850394,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 88.47659999999999,
    "entry_high": 88.964,
    "stop_loss": 86.9755,
    "take_profit_1": 97.6493,
    "take_profit_2": 101.555272,
    "risk_reward_1": 5.1174919761577335,
    "risk_reward_2": 7.356127922971127,
    "pct_24h": -0.278,
    "pct_3d": -5.915670232850845,
    "pct_7d": -5.449562559291666,
    "quote_volume_24h": 54707695.94456,
    "trades_24h": 166281,
    "high_low_range_24h": 1.600360644652321,
    "rsi_1h": 57.73195876288677,
    "rsi_4h": 48.95287958115186,
    "ema20_4h": 90.61271536381416,
    "ema50_4h": 92.92038497718694,
    "ema20_1d": 97.25120380092135,
    "ema50_1d": 101.47021380076852,
    "atr_4h": 0.9485714285714276,
    "macd_hist_4h": 0.06137208793825244,
    "volume_ratio_24h": 0.3142717012106614,
    "support_level": 88.3,
    "recent_low_4h_18": 88.3,
    "recent_high_4h_36": 98.14,
    "distance_to_support_pct": 1.5855039637599155,
    "binance_trade_url": "https://www.binance.com/en/trade/SOL_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ASOLUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=SOL",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=SOL",
    "invalidation": "跌破 86.9755 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-02T12:00+00:00",
        "open": 94.1,
        "high": 94.96,
        "low": 92.73,
        "close": 93.55,
        "quote_volume": 39946558.08895,
        "trades": 160889
      },
      {
        "open_time_utc": "2026-11-02T16:00+00:00",
        "open": 93.54,
        "high": 93.92,
        "low": 90.87,
        "close": 91.77,
        "quote_volume": 45211022.49491,
        "trades": 153617
      },
      {
        "open_time_utc": "2026-11-02T20:00+00:00",
        "open": 91.76,
        "high": 92.43,
        "low": 91.13,
        "close": 91.98,
        "quote_volume": 24862532.09808,
        "trades": 79372
      },
      {
        "open_time_utc": "2026-11-03T00:00+00:00",
        "open": 91.98,
        "high": 92.7,
        "low": 91.64,
        "close": 92.15,
        "quote_volume": 14605140.40906,
        "trades": 54379
      },
      {
        "open_time_utc": "2026-11-03T04:00+00:00",
        "open": 92.14,
        "high": 92.6,
        "low": 91.27,
        "close": 92.11,
        "quote_volume": 17606065.20182,
        "trades": 64217
      },
      {
        "open_time_utc": "2026-11-03T08:00+00:00",
        "open": 92.1,
        "high": 92.81,
        "low": 91.57,
        "close": 92.54,
        "quote_volume": 16357523.91349,
        "trades": 47402
      },
      {
        "open_time_utc": "2026-11-03T12:00+00:00",
        "open": 92.54,
        "high": 93.88,
        "low": 92.39,
        "close": 93.75,
        "quote_volume": 33767130.98319,
        "trades": 106213
      },
      {
        "open_time_utc": "2026-11-03T16:00+00:00",
        "open": 93.75,
        "high": 93.93,
        "low": 92.99,
        "close": 93.28,
        "quote_volume": 12258096.31834,
        "trades": 46317
      },
      {
        "open_time_utc": "2026-11-03T20:00+00:00",
        "open": 93.29,
        "high": 93.93,
        "low": 92.78,
        "close": 92.83,
        "quote_volume": 14312266.3684,
        "trades": 41236
      },
      {
        "open_time_utc": "2026-11-04T00:00+00:00",
        "open": 92.82,
        "high": 92.99,
        "low": 89.86,
        "close": 91.08,
        "quote_volume": 51142870.82855,
        "trades": 167445
      },
      {
        "open_time_utc": "2026-11-04T04:00+00:00",
        "open": 91.07,
        "high": 93.42,
        "low": 90.97,
        "close": 93.05,
        "quote_volume": 35252082.60318,
        "trades": 108036
      },
      {
        "open_time_utc": "2026-11-04T08:00+00:00",
        "open": 93.05,
        "high": 94.16,
        "low": 92.86,
        "close": 93.59,
        "quote_volume": 29061660.59131,
        "trades": 63864
      },
      {
        "open_time_utc": "2026-11-04T12:00+00:00",
        "open": 93.59,
        "high": 98.14,
        "low": 92.47,
        "close": 96.7,
        "quote_volume": 101149876.78993,
        "trades": 242037
      },
      {
        "open_time_utc": "2026-11-04T16:00+00:00",
        "open": 96.71,
        "high": 97.32,
        "low": 94.46,
        "close": 94.51,
        "quote_volume": 52838037.60802,
        "trades": 136341
      },
      {
        "open_time_utc": "2026-11-04T20:00+00:00",
        "open": 94.52,
        "high": 96.27,
        "low": 94.33,
        "close": 95.61,
        "quote_volume": 23634671.52549,
        "trades": 68151
      },
      {
        "open_time_utc": "2026-11-05T00:00+00:00",
        "open": 95.6,
        "high": 97.1,
        "low": 95.16,
        "close": 96.28,
        "quote_volume": 26121255.10333,
        "trades": 79729
      },
      {
        "open_time_utc": "2026-11-05T04:00+00:00",
        "open": 96.28,
        "high": 96.54,
        "low": 95.65,
        "close": 95.9,
        "quote_volume": 17007369.98654,
        "trades": 59810
      },
      {
        "open_time_utc": "2026-11-05T08:00+00:00",
        "open": 95.9,
        "high": 97.08,
        "low": 95.79,
        "close": 96.52,
        "quote_volume": 17821248.52021,
        "trades": 59557
      },
      {
        "open_time_utc": "2026-11-05T12:00+00:00",
        "open": 96.52,
        "high": 96.52,
        "low": 89.22,
        "close": 90.22,
        "quote_volume": 91301655.68585,
        "trades": 298001
      },
      {
        "open_time_utc": "2026-11-05T16:00+00:00",
        "open": 90.21,
        "high": 91.59,
        "low": 88.76,
        "close": 90.12,
        "quote_volume": 56963711.10245,
        "trades": 254750
      },
      {
        "open_time_utc": "2026-11-05T20:00+00:00",
        "open": 90.12,
        "high": 90.46,
        "low": 88.3,
        "close": 89.33,
        "quote_volume": 36405805.64496,
        "trades": 141519
      },
      {
        "open_time_utc": "2026-11-06T00:00+00:00",
        "open": 89.34,
        "high": 90.57,
        "low": 89.32,
        "close": 89.78,
        "quote_volume": 25141423.58235,
        "trades": 108533
      },
      {
        "open_time_utc": "2026-11-06T04:00+00:00",
        "open": 89.78,
        "high": 90.04,
        "low": 88.94,
        "close": 89.68,
        "quote_volume": 25622160.02668,
        "trades": 85301
      },
      {
        "open_time_utc": "2026-11-06T08:00+00:00",
        "open": 89.68,
        "high": 90.64,
        "low": 89.5,
        "close": 90.43,
        "quote_volume": 18233840.1886,
        "trades": 61670
      },
      {
        "open_time_utc": "2026-11-06T12:00+00:00",
        "open": 90.43,
        "high": 91.62,
        "low": 89.69,
        "close": 90.75,
        "quote_volume": 52038319.08038,
        "trades": 174014
      },
      {
        "open_time_utc": "2026-11-06T16:00+00:00",
        "open": 90.74,
        "high": 90.82,
        "low": 89.65,
        "close": 90.17,
        "quote_volume": 21183299.17881,
        "trades": 95313
      },
      {
        "open_time_utc": "2026-11-06T20:00+00:00",
        "open": 90.18,
        "high": 90.72,
        "low": 89.72,
        "close": 90.13,
        "quote_volume": 12618109.03468,
        "trades": 44110
      },
      {
        "open_time_utc": "2026-11-07T00:00+00:00",
        "open": 90.14,
        "high": 90.67,
        "low": 89.76,
        "close": 90.06,
        "quote_volume": 9688466.09057,
        "trades": 25715
      },
      {
        "open_time_utc": "2026-11-07T04:00+00:00",
        "open": 90.06,
        "high": 90.32,
        "low": 89.92,
        "close": 90.23,
        "quote_volume": 5733521.99527,
        "trades": 20776
      },
      {
        "open_time_utc": "2026-11-07T08:00+00:00",
        "open": 90.22,
        "high": 90.39,
        "low": 89.7,
        "close": 89.99,
        "quote_volume": 6961791.32878,
        "trades": 21665
      },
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
        "price_usd": 89.7,
        "pct_24h": -0.278,
        "volume_24h": 54707695.94456,
        "last_updated": null,
        "fetched_at_utc": "2026-11-08T12:05:13+00:00",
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
        "price_usd": 89.65,
        "pct_24h": -0.30936,
        "volume_24h": 876002435.0,
        "last_updated": "2026-11-08T12:04:51.000Z",
        "fetched_at_utc": "2026-11-08T12:05:13+00:00",
        "price_diff_pct": 0.05574136008918301,
        "pct_24h_diff": 0.03136,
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
        "fetched_at_utc": "2026-11-08T12:05:13+00:00",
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
