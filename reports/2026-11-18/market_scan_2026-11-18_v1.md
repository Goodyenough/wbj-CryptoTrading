---
created: 2026-11-18 20:08:29 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: dd5acedbf654
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-11-18 20:08:29 CST
- Run ID：`20261118_120503_77c6be58`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：dd5acedbf654
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-11-18T12:05:36.425000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-11.99076210843777; ETH 7d=-11.12063549271628.
- ZECUSDT 数据获取或分析失败：<urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)>
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- BREVUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- MMTUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ASTERUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=aster-2&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `BREV` | `WATCH_ONLY` | 涨幅较远，只等深回调 | 0.07905 - 0.07967 | 0.05447 | 0.13761 | 0.15403 或跌破 4h 关键支撑 | 2.34-3.00 | 只观察 |
| 2 | `MMT` | `WATCH_ONLY` | 涨幅较远，只等深回调 | 0.21623 - 0.23717 | 0.09840 | 0.48329 | 0.61159 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 3 | `XRP` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 0.97838 - 0.99096 | 0.92826 | 1.0975 | 1.1539 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 4 | `NEAR` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 3.2876 - 3.3591 | 3.0505 | 3.8690 | 4.1418 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 5 | `SOL` | `REJECT` | 回踩支撑/4h EMA 附近 | 73.9534 - 74.6733 | 68.8811 | 85.1781 | 90.6104 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `BREV` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 0.62% | 2.37 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `MMT` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 0.88% | 2.84 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `XRP` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.34% | 0.08 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `NEAR` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.30% | 0.05 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `SOL` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.09% | 0.02 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. BREV `BREVUSDT`

![BREVUSDT evidence chart](charts/dd5acedbf654_BREVUSDT.svg)

- 入选原因：涨幅较远，只等深回调；24h +53.47%，7d +34.48%，4h RSI 66.74，24h 成交额 $36.3M。
- 交易失效条件：跌破 0.0544705 或 4h 收盘重新失守关键支撑。
- 主要风险：距离支撑偏远，不能追市价；24h 振幅较大，回撤风险高；成交量突增，可能是事件驱动；日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/BREV_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ABREVUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=BREV)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=BREV)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | BREVUSDT | 0.09010 | +53.47% | $36.3M | 0.00% | 0.00 pts | 2026-11-18T12:07:43+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_OK | CONFIRMED | no | brevis | 0.09066 | +55.84% | $111.8M | 0.62% | 2.37 pts | 2026-11-18T12:06:48.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-18T12:07:43+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.09010 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +53.47% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +34.48% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.07951 | 判断短期趋势支撑 |
| 4h EMA50 | 0.07235 | 判断中期趋势支撑 |
| 1d EMA20 | 0.07372 | 判断日线趋势 |
| 1d EMA50 | 0.07668 | 判断日线趋势 |
| 4h RSI14 | 66.74 | 判断是否过热/过弱 |
| 4h ATR14 | 0.01473 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.05530 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 0.13830 | TP/压力参考 |
| 支撑位 | 0.07951 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.07951`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.07905 - 0.07967`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.05447`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `0.13761`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `0.15403`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-16T20:00+00:00 | 0.05680 | 0.05680 | 0.05580 | 0.05620 | $32,743 | 627 |
| 2026-11-17T00:00+00:00 | 0.05630 | 0.05770 | 0.05530 | 0.05750 | $235,192 | 2799 |
| 2026-11-17T04:00+00:00 | 0.05750 | 0.05780 | 0.05680 | 0.05750 | $22,287 | 195 |
| 2026-11-17T08:00+00:00 | 0.05750 | 0.05920 | 0.05730 | 0.05900 | $48,096 | 344 |
| 2026-11-17T12:00+00:00 | 0.05910 | 0.13500 | 0.05900 | 0.10910 | $13.1M | 176098 |
| 2026-11-17T16:00+00:00 | 0.10900 | 0.11560 | 0.09510 | 0.10190 | $5.3M | 86612 |
| 2026-11-17T20:00+00:00 | 0.10180 | 0.11700 | 0.10160 | 0.11180 | $4.2M | 61469 |
| 2026-11-18T00:00+00:00 | 0.11190 | 0.13830 | 0.09960 | 0.11020 | $8.0M | 103350 |
| 2026-11-18T04:00+00:00 | 0.11030 | 0.12570 | 0.10000 | 0.10510 | $3.5M | 48793 |
| 2026-11-18T08:00+00:00 | 0.10500 | 0.10540 | 0.08800 | 0.09010 | $2.1M | 24797 |

### 2. MMT `MMTUSDT`

![MMTUSDT evidence chart](charts/dd5acedbf654_MMTUSDT.svg)

- 入选原因：涨幅较远，只等深回调；24h +100.63%，7d +107.95%，4h RSI 90.78，24h 成交额 $36.1M。
- 交易失效条件：跌破 0.0984015 或 4h 收盘重新失守关键支撑。
- 主要风险：距离支撑偏远，不能追市价；4h RSI 偏热；24h 振幅较大，回撤风险高；成交量突增，可能是事件驱动；日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/MMT_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AMMTUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=MMT)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=MMT)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | MMTUSDT | 0.25370 | +100.63% | $36.1M | 0.00% | 0.00 pts | 2026-11-18T12:07:43+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_OK | CONFIRMED | no | momentum-3 | 0.25594 | +103.47% | $402.0M | 0.88% | 2.84 pts | 2026-11-18T12:06:48.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-18T12:07:43+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.25370 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +100.63% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +107.95% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.14388 | 判断短期趋势支撑 |
| 4h EMA50 | 0.12735 | 判断中期趋势支撑 |
| 1d EMA20 | 0.12316 | 判断日线趋势 |
| 1d EMA50 | 0.13707 | 判断日线趋势 |
| 4h RSI14 | 90.78 | 判断是否过热/过弱 |
| 4h ATR14 | 0.02204 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.09990 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 0.26660 | TP/压力参考 |
| 支撑位 | 0.14388 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.14388`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.21623 - 0.23717`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.09840`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `0.48329`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `0.61159`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-16T20:00+00:00 | 0.10960 | 0.11420 | 0.10850 | 0.11220 | $378,576 | 4041 |
| 2026-11-17T00:00+00:00 | 0.11220 | 0.11630 | 0.11020 | 0.11550 | $453,198 | 3903 |
| 2026-11-17T04:00+00:00 | 0.11550 | 0.11810 | 0.11250 | 0.11420 | $513,346 | 4293 |
| 2026-11-17T08:00+00:00 | 0.11380 | 0.14260 | 0.11250 | 0.13500 | $2.5M | 35708 |
| 2026-11-17T12:00+00:00 | 0.13520 | 0.13570 | 0.11290 | 0.12040 | $3.5M | 41133 |
| 2026-11-17T16:00+00:00 | 0.12040 | 0.15240 | 0.12020 | 0.14230 | $5.1M | 65066 |
| 2026-11-17T20:00+00:00 | 0.14220 | 0.14660 | 0.13670 | 0.14540 | $1.3M | 18077 |
| 2026-11-18T00:00+00:00 | 0.14530 | 0.15760 | 0.13310 | 0.15670 | $2.7M | 29297 |
| 2026-11-18T04:00+00:00 | 0.15640 | 0.24790 | 0.14160 | 0.23460 | $14.6M | 229143 |
| 2026-11-18T08:00+00:00 | 0.23450 | 0.26660 | 0.22830 | 0.25370 | $9.3M | 139920 |

### 3. XRP `XRPUSDT`

![XRPUSDT evidence chart](charts/dd5acedbf654_XRPUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +1.72%，7d -6.63%，4h RSI 59.44，24h 成交额 $111.3M。
- 交易失效条件：跌破 0.928264 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/XRP_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AXRPUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=XRP)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=XRP)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | XRPUSDT | 0.98800 | +1.72% | $111.3M | 0.00% | 0.00 pts | 2026-11-18T12:07:43+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ripple | 0.98463 | +1.80% | $1.81B | 0.34% | 0.08 pts | 2026-11-18T12:06:48.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-18T12:07:43+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.98800 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +1.72% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -6.63% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.97643 | 判断短期趋势支撑 |
| 4h EMA50 | 1.0127 | 判断中期趋势支撑 |
| 1d EMA20 | 1.1035 | 判断日线趋势 |
| 1d EMA50 | 1.2184 | 判断日线趋势 |
| 4h RSI14 | 59.44 | 判断是否过热/过弱 |
| 4h ATR14 | 0.02164 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.94240 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1.0440 | TP/压力参考 |
| 支撑位 | 0.97643 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.97643`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.97838 - 0.99096`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.92826`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1.0975`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1.1539`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-16T20:00+00:00 | 0.96020 | 0.96480 | 0.95010 | 0.95530 | $14.1M | 53652 |
| 2026-11-17T00:00+00:00 | 0.95530 | 0.96830 | 0.95050 | 0.96760 | $12.5M | 59713 |
| 2026-11-17T04:00+00:00 | 0.96760 | 0.96850 | 0.95390 | 0.96250 | $12.1M | 40889 |
| 2026-11-17T08:00+00:00 | 0.96250 | 0.97150 | 0.95270 | 0.97120 | $12.4M | 58834 |
| 2026-11-17T12:00+00:00 | 0.97110 | 0.97930 | 0.94560 | 0.96080 | $25.5M | 119332 |
| 2026-11-17T16:00+00:00 | 0.96070 | 0.96830 | 0.95240 | 0.96560 | $14.3M | 91409 |
| 2026-11-17T20:00+00:00 | 0.96550 | 0.99180 | 0.96160 | 0.98370 | $18.5M | 86388 |
| 2026-11-18T00:00+00:00 | 0.98370 | 0.98530 | 0.97020 | 0.97720 | $12.7M | 62250 |
| 2026-11-18T04:00+00:00 | 0.97730 | 1.0070 | 0.97540 | 1.0021 | $18.6M | 60787 |
| 2026-11-18T08:00+00:00 | 1.0020 | 1.0078 | 0.98580 | 0.98800 | $21.4M | 78117 |

### 4. NEAR `NEARUSDT`

![NEARUSDT evidence chart](charts/dd5acedbf654_NEARUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +1.95%，7d -10.55%，4h RSI 60.64，24h 成交额 $81.9M。
- 交易失效条件：跌破 3.050545 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | NEARUSDT | 3.3500 | +1.95% | $81.9M | 0.00% | 0.00 pts | 2026-11-18T12:07:43+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | near | 3.3400 | +2.00% | $527.2M | 0.30% | 0.05 pts | 2026-11-18T12:06:48.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-18T12:07:43+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 3.3500 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +1.95% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -10.55% | 判断短线趋势是否延续 |
| 4h EMA20 | 3.2811 | 判断短期趋势支撑 |
| 4h EMA50 | 3.3817 | 判断中期趋势支撑 |
| 1d EMA20 | 3.6902 | 判断日线趋势 |
| 1d EMA50 | 3.9388 | 判断日线趋势 |
| 4h RSI14 | 60.64 | 判断是否过热/过弱 |
| 4h ATR14 | 0.11143 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 3.0970 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 3.6390 | TP/压力参考 |
| 支撑位 | 3.2811 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `3.2811`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `3.2876 - 3.3591`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `3.0505`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `3.8690`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `4.1418`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-16T20:00+00:00 | 3.1830 | 3.2030 | 3.1400 | 3.1600 | $4.4M | 24520 |
| 2026-11-17T00:00+00:00 | 3.1610 | 3.2860 | 3.1180 | 3.2800 | $9.9M | 35842 |
| 2026-11-17T04:00+00:00 | 3.2800 | 3.2900 | 3.1920 | 3.2610 | $11.2M | 41474 |
| 2026-11-17T08:00+00:00 | 3.2610 | 3.2920 | 3.1840 | 3.2870 | $13.8M | 51045 |
| 2026-11-17T12:00+00:00 | 3.2870 | 3.3130 | 3.0970 | 3.1730 | $20.9M | 79221 |
| 2026-11-17T16:00+00:00 | 3.1730 | 3.2020 | 3.1270 | 3.1950 | $11.4M | 42599 |
| 2026-11-17T20:00+00:00 | 3.1950 | 3.4060 | 3.1870 | 3.3960 | $20.8M | 80820 |
| 2026-11-18T00:00+00:00 | 3.3950 | 3.4130 | 3.3430 | 3.3870 | $11.6M | 45031 |
| 2026-11-18T04:00+00:00 | 3.3860 | 3.4300 | 3.3570 | 3.3710 | $8.0M | 33855 |
| 2026-11-18T08:00+00:00 | 3.3700 | 3.3770 | 3.3120 | 3.3500 | $9.4M | 45215 |

### 5. SOL `SOLUSDT`

![SOLUSDT evidence chart](charts/dd5acedbf654_SOLUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +1.57%，7d -11.30%，4h RSI 62.18，24h 成交额 $203.0M。
- 交易失效条件：跌破 68.88105 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | SOLUSDT | 74.4500 | +1.57% | $203.0M | 0.00% | 0.00 pts | 2026-11-18T12:07:43+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | solana | 74.3800 | +1.58% | $2.76B | 0.09% | 0.02 pts | 2026-11-18T12:06:48.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-18T12:07:43+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 74.4500 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +1.57% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -11.30% | 判断短线趋势是否延续 |
| 4h EMA20 | 73.8058 | 判断短期趋势支撑 |
| 4h EMA50 | 77.1775 | 判断中期趋势支撑 |
| 1d EMA20 | 84.7629 | 判断日线趋势 |
| 1d EMA50 | 93.8361 | 判断日线趋势 |
| 4h RSI14 | 62.18 | 判断是否过热/过弱 |
| 4h ATR14 | 1.7400 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 69.9300 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 82.8000 | TP/压力参考 |
| 支撑位 | 73.8058 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `73.8058`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `73.9534 - 74.6733`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `68.8811`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `85.1781`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `90.6104`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-16T20:00+00:00 | 71.5400 | 72.2700 | 70.9800 | 71.5800 | $23.5M | 78737 |
| 2026-11-17T00:00+00:00 | 71.5800 | 72.8400 | 71.3200 | 72.8300 | $35.8M | 123866 |
| 2026-11-17T04:00+00:00 | 72.8400 | 73.3000 | 72.1000 | 72.9600 | $28.7M | 94841 |
| 2026-11-17T08:00+00:00 | 72.9600 | 73.5400 | 72.0400 | 73.5000 | $34.8M | 128409 |
| 2026-11-17T12:00+00:00 | 73.5000 | 74.3400 | 71.0700 | 72.4700 | $70.6M | 218417 |
| 2026-11-17T16:00+00:00 | 72.4700 | 73.0400 | 71.7100 | 72.8300 | $31.5M | 149891 |
| 2026-11-17T20:00+00:00 | 72.8300 | 75.7800 | 72.7000 | 75.1900 | $35.4M | 138819 |
| 2026-11-18T00:00+00:00 | 75.1800 | 75.4300 | 74.0600 | 74.8000 | $21.7M | 92367 |
| 2026-11-18T04:00+00:00 | 74.8000 | 75.6600 | 74.6000 | 75.1900 | $23.3M | 106920 |
| 2026-11-18T08:00+00:00 | 75.1800 | 75.2400 | 74.3500 | 74.4500 | $21.3M | 72935 |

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
    "symbol": "BREVUSDT",
    "base_asset": "BREV",
    "price": 0.0901,
    "score": 44.06324001528574,
    "setup": "涨幅较远，只等深回调",
    "verdict": "只观察",
    "entry_low": 0.07905357142857143,
    "entry_high": 0.07966730061687667,
    "stop_loss": 0.0544705,
    "take_profit_1": 0.1376085,
    "take_profit_2": 0.15403024409089622,
    "risk_reward_1": 2.3402255403186465,
    "risk_reward_2": 3.0000000000000004,
    "pct_24h": 53.469,
    "pct_3d": 50.668896321070235,
    "pct_7d": 34.4776119402985,
    "quote_volume_24h": 36326317.90116,
    "trades_24h": 501835,
    "high_low_range_24h": 134.01015228426397,
    "rsi_1h": 27.716186252771593,
    "rsi_4h": 66.7375132837407,
    "ema20_4h": 0.07950828404877912,
    "ema50_4h": 0.0723540656596549,
    "ema20_1d": 0.07372003127871808,
    "ema50_1d": 0.07667993763456836,
    "atr_4h": 0.01472857142857143,
    "macd_hist_4h": 0.00451422947196653,
    "volume_ratio_24h": 137.75788981957754,
    "support_level": 0.07950828404877912,
    "recent_low_4h_18": 0.0553,
    "recent_high_4h_36": 0.1383,
    "distance_to_support_pct": 13.32152501835251,
    "binance_trade_url": "https://www.binance.com/en/trade/BREV_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABREVUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BREV",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BREV",
    "invalidation": "跌破 0.0544705 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-12T12:00+00:00",
        "open": 0.0642,
        "high": 0.0642,
        "low": 0.0625,
        "close": 0.0636,
        "quote_volume": 42324.20764,
        "trades": 896
      },
      {
        "open_time_utc": "2026-11-12T16:00+00:00",
        "open": 0.0638,
        "high": 0.0648,
        "low": 0.0636,
        "close": 0.0642,
        "quote_volume": 17481.75098,
        "trades": 377
      },
      {
        "open_time_utc": "2026-11-12T20:00+00:00",
        "open": 0.0641,
        "high": 0.0654,
        "low": 0.064,
        "close": 0.0652,
        "quote_volume": 6521.18153,
        "trades": 172
      },
      {
        "open_time_utc": "2026-11-13T00:00+00:00",
        "open": 0.0653,
        "high": 0.0661,
        "low": 0.0624,
        "close": 0.0636,
        "quote_volume": 107182.86371,
        "trades": 2536
      },
      {
        "open_time_utc": "2026-11-13T04:00+00:00",
        "open": 0.0633,
        "high": 0.0657,
        "low": 0.0632,
        "close": 0.0655,
        "quote_volume": 36458.50319,
        "trades": 384
      },
      {
        "open_time_utc": "2026-11-13T08:00+00:00",
        "open": 0.0654,
        "high": 0.0654,
        "low": 0.0649,
        "close": 0.0652,
        "quote_volume": 19161.28611,
        "trades": 105
      },
      {
        "open_time_utc": "2026-11-13T12:00+00:00",
        "open": 0.0655,
        "high": 0.0668,
        "low": 0.065,
        "close": 0.066,
        "quote_volume": 20285.65488,
        "trades": 169
      },
      {
        "open_time_utc": "2026-11-13T16:00+00:00",
        "open": 0.0659,
        "high": 0.0663,
        "low": 0.0652,
        "close": 0.0662,
        "quote_volume": 39766.91128,
        "trades": 114
      },
      {
        "open_time_utc": "2026-11-13T20:00+00:00",
        "open": 0.0662,
        "high": 0.0662,
        "low": 0.0651,
        "close": 0.0657,
        "quote_volume": 12802.73422,
        "trades": 99
      },
      {
        "open_time_utc": "2026-11-14T00:00+00:00",
        "open": 0.0659,
        "high": 0.0661,
        "low": 0.0632,
        "close": 0.0647,
        "quote_volume": 37512.937,
        "trades": 371
      },
      {
        "open_time_utc": "2026-11-14T04:00+00:00",
        "open": 0.0643,
        "high": 0.0649,
        "low": 0.0635,
        "close": 0.0636,
        "quote_volume": 14063.86281,
        "trades": 139
      },
      {
        "open_time_utc": "2026-11-14T08:00+00:00",
        "open": 0.0635,
        "high": 0.064,
        "low": 0.0632,
        "close": 0.0637,
        "quote_volume": 23076.75418,
        "trades": 133
      },
      {
        "open_time_utc": "2026-11-14T12:00+00:00",
        "open": 0.0638,
        "high": 0.0642,
        "low": 0.0613,
        "close": 0.0619,
        "quote_volume": 37974.46929,
        "trades": 364
      },
      {
        "open_time_utc": "2026-11-14T16:00+00:00",
        "open": 0.0621,
        "high": 0.0623,
        "low": 0.0597,
        "close": 0.0601,
        "quote_volume": 57840.70948,
        "trades": 361
      },
      {
        "open_time_utc": "2026-11-14T20:00+00:00",
        "open": 0.0598,
        "high": 0.0598,
        "low": 0.0569,
        "close": 0.059,
        "quote_volume": 38029.94278,
        "trades": 522
      },
      {
        "open_time_utc": "2026-11-15T00:00+00:00",
        "open": 0.0589,
        "high": 0.0603,
        "low": 0.0574,
        "close": 0.06,
        "quote_volume": 24088.36977,
        "trades": 225
      },
      {
        "open_time_utc": "2026-11-15T04:00+00:00",
        "open": 0.0599,
        "high": 0.0599,
        "low": 0.0585,
        "close": 0.0585,
        "quote_volume": 8911.77326,
        "trades": 95
      },
      {
        "open_time_utc": "2026-11-15T08:00+00:00",
        "open": 0.0584,
        "high": 0.0598,
        "low": 0.0584,
        "close": 0.0593,
        "quote_volume": 15699.69061,
        "trades": 154
      },
      {
        "open_time_utc": "2026-11-15T12:00+00:00",
        "open": 0.0592,
        "high": 0.06,
        "low": 0.0586,
        "close": 0.0586,
        "quote_volume": 5828.8801,
        "trades": 75
      },
      {
        "open_time_utc": "2026-11-15T16:00+00:00",
        "open": 0.0586,
        "high": 0.0595,
        "low": 0.0583,
        "close": 0.0588,
        "quote_volume": 19011.91958,
        "trades": 147
      },
      {
        "open_time_utc": "2026-11-15T20:00+00:00",
        "open": 0.0588,
        "high": 0.0596,
        "low": 0.0585,
        "close": 0.0596,
        "quote_volume": 28026.29923,
        "trades": 177
      },
      {
        "open_time_utc": "2026-11-16T00:00+00:00",
        "open": 0.0594,
        "high": 0.0594,
        "low": 0.0579,
        "close": 0.0586,
        "quote_volume": 19178.62073,
        "trades": 151
      },
      {
        "open_time_utc": "2026-11-16T04:00+00:00",
        "open": 0.0584,
        "high": 0.0585,
        "low": 0.0577,
        "close": 0.058,
        "quote_volume": 9894.60392,
        "trades": 117
      },
      {
        "open_time_utc": "2026-11-16T08:00+00:00",
        "open": 0.0578,
        "high": 0.0583,
        "low": 0.0572,
        "close": 0.0579,
        "quote_volume": 12144.78683,
        "trades": 157
      },
      {
        "open_time_utc": "2026-11-16T12:00+00:00",
        "open": 0.0579,
        "high": 0.0586,
        "low": 0.0567,
        "close": 0.0575,
        "quote_volume": 196461.25184,
        "trades": 2461
      },
      {
        "open_time_utc": "2026-11-16T16:00+00:00",
        "open": 0.0575,
        "high": 0.058,
        "low": 0.0558,
        "close": 0.0569,
        "quote_volume": 131792.99055,
        "trades": 1637
      },
      {
        "open_time_utc": "2026-11-16T20:00+00:00",
        "open": 0.0568,
        "high": 0.0568,
        "low": 0.0558,
        "close": 0.0562,
        "quote_volume": 32742.53556,
        "trades": 627
      },
      {
        "open_time_utc": "2026-11-17T00:00+00:00",
        "open": 0.0563,
        "high": 0.0577,
        "low": 0.0553,
        "close": 0.0575,
        "quote_volume": 235192.47567,
        "trades": 2799
      },
      {
        "open_time_utc": "2026-11-17T04:00+00:00",
        "open": 0.0575,
        "high": 0.0578,
        "low": 0.0568,
        "close": 0.0575,
        "quote_volume": 22287.0284,
        "trades": 195
      },
      {
        "open_time_utc": "2026-11-17T08:00+00:00",
        "open": 0.0575,
        "high": 0.0592,
        "low": 0.0573,
        "close": 0.059,
        "quote_volume": 48095.75191,
        "trades": 344
      },
      {
        "open_time_utc": "2026-11-17T12:00+00:00",
        "open": 0.0591,
        "high": 0.135,
        "low": 0.059,
        "close": 0.1091,
        "quote_volume": 13106084.84324,
        "trades": 176098
      },
      {
        "open_time_utc": "2026-11-17T16:00+00:00",
        "open": 0.109,
        "high": 0.1156,
        "low": 0.0951,
        "close": 0.1019,
        "quote_volume": 5341491.77002,
        "trades": 86612
      },
      {
        "open_time_utc": "2026-11-17T20:00+00:00",
        "open": 0.1018,
        "high": 0.117,
        "low": 0.1016,
        "close": 0.1118,
        "quote_volume": 4202816.10621,
        "trades": 61469
      },
      {
        "open_time_utc": "2026-11-18T00:00+00:00",
        "open": 0.1119,
        "high": 0.1383,
        "low": 0.0996,
        "close": 0.1102,
        "quote_volume": 8020466.99247,
        "trades": 103350
      },
      {
        "open_time_utc": "2026-11-18T04:00+00:00",
        "open": 0.1103,
        "high": 0.1257,
        "low": 0.1,
        "close": 0.1051,
        "quote_volume": 3467784.52908,
        "trades": 48793
      },
      {
        "open_time_utc": "2026-11-18T08:00+00:00",
        "open": 0.105,
        "high": 0.1054,
        "low": 0.088,
        "close": 0.0901,
        "quote_volume": 2128993.58509,
        "trades": 24797
      }
    ],
    "risks": [
      "距离支撑偏远，不能追市价",
      "24h 振幅较大，回撤风险高",
      "成交量突增，可能是事件驱动",
      "日线趋势未完全确认",
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "Blocking data-quality issue detected; paper plan creation is not allowed."
    ],
    "data_quality_status": "DATA_ERROR",
    "data_quality_message": "BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_ERROR",
        "provider_asset_id": "BREVUSDT",
        "provider_symbol": "BREVUSDT",
        "price_usd": 0.0901,
        "pct_24h": 53.469,
        "volume_24h": 36326317.90116,
        "last_updated": null,
        "fetched_at_utc": "2026-11-18T12:07:43+00:00",
        "price_diff_pct": 0.0,
        "pct_24h_diff": 0.0,
        "volume_note": "Binance USDT spot 24h quoteVolume.",
        "message": "[BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.",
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
              "symbol": "BREVUSDT",
              "interval": "1h",
              "row_index": 145,
              "open_time": 1794920400000,
              "range_pct": 54.8435171385991
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "BREVUSDT",
              "interval": "4h",
              "row_index": 114,
              "open_time": 1794916800000,
              "range_pct": 128.8135593220339
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "BREVUSDT",
              "interval": "1d",
              "row_index": 41,
              "open_time": 1782950400000,
              "range_pct": 79.18424753867794
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "BREVUSDT",
              "interval": "1d",
              "row_index": 179,
              "open_time": 1794873600000,
              "range_pct": 144.12296564195296
            }
          }
        ]
      },
      {
        "provider": "CoinGecko",
        "status": "DATA_OK",
        "provider_asset_id": "brevis",
        "provider_symbol": "BREV",
        "price_usd": 0.090657,
        "pct_24h": 55.83973,
        "volume_24h": 111843690.0,
        "last_updated": "2026-11-18T12:06:48.000Z",
        "fetched_at_utc": "2026-11-18T12:07:43+00:00",
        "price_diff_pct": 0.6182019977802463,
        "pct_24h_diff": 2.370730000000002,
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
        "provider_symbol": "BREV",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-11-18T12:07:43+00:00",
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
          "symbol": "BREVUSDT",
          "interval": "1h",
          "row_index": 145,
          "open_time": 1794920400000,
          "range_pct": 54.8435171385991
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "BREVUSDT",
          "interval": "4h",
          "row_index": 114,
          "open_time": 1794916800000,
          "range_pct": 128.8135593220339
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "BREVUSDT",
          "interval": "1d",
          "row_index": 41,
          "open_time": 1782950400000,
          "range_pct": 79.18424753867794
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "BREVUSDT",
          "interval": "1d",
          "row_index": 179,
          "open_time": 1794873600000,
          "range_pct": 144.12296564195296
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
    "rank": 2,
    "symbol": "MMTUSDT",
    "base_asset": "MMT",
    "price": 0.2537,
    "score": 28.342941713705045,
    "setup": "涨幅较远，只等深回调",
    "verdict": "只观察",
    "entry_low": 0.21622714285714284,
    "entry_high": 0.23716785714285712,
    "stop_loss": 0.0984015,
    "take_profit_1": 0.4832895,
    "take_profit_2": 0.6115855,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 100.629,
    "pct_3d": 146.3106796116505,
    "pct_7d": 107.95081967213113,
    "quote_volume_24h": 36072536.82858,
    "trades_24h": 511872,
    "high_low_range_24h": 136.13817537643934,
    "rsi_1h": 89.7598870056497,
    "rsi_4h": 90.77590884427562,
    "ema20_4h": 0.1438799693122489,
    "ema50_4h": 0.12734694962376028,
    "ema20_1d": 0.12316466955540085,
    "ema50_1d": 0.1370675236794991,
    "atr_4h": 0.022042857142857142,
    "macd_hist_4h": 0.01470373100203911,
    "volume_ratio_24h": 27.3608235627298,
    "support_level": 0.1438799693122489,
    "recent_low_4h_18": 0.0999,
    "recent_high_4h_36": 0.2666,
    "distance_to_support_pct": 76.32753274322654,
    "binance_trade_url": "https://www.binance.com/en/trade/MMT_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AMMTUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=MMT",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=MMT",
    "invalidation": "跌破 0.0984015 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-12T12:00+00:00",
        "open": 0.118,
        "high": 0.118,
        "low": 0.1146,
        "close": 0.1158,
        "quote_volume": 160660.44804,
        "trades": 1357
      },
      {
        "open_time_utc": "2026-11-12T16:00+00:00",
        "open": 0.1158,
        "high": 0.1168,
        "low": 0.115,
        "close": 0.1159,
        "quote_volume": 68367.44584,
        "trades": 365
      },
      {
        "open_time_utc": "2026-11-12T20:00+00:00",
        "open": 0.1157,
        "high": 0.1175,
        "low": 0.1148,
        "close": 0.1172,
        "quote_volume": 34402.49663,
        "trades": 185
      },
      {
        "open_time_utc": "2026-11-13T00:00+00:00",
        "open": 0.1175,
        "high": 0.1178,
        "low": 0.1117,
        "close": 0.1134,
        "quote_volume": 104057.60521,
        "trades": 1212
      },
      {
        "open_time_utc": "2026-11-13T04:00+00:00",
        "open": 0.1132,
        "high": 0.1181,
        "low": 0.1127,
        "close": 0.1169,
        "quote_volume": 88753.28797,
        "trades": 676
      },
      {
        "open_time_utc": "2026-11-13T08:00+00:00",
        "open": 0.117,
        "high": 0.1176,
        "low": 0.1161,
        "close": 0.117,
        "quote_volume": 20953.17468,
        "trades": 173
      },
      {
        "open_time_utc": "2026-11-13T12:00+00:00",
        "open": 0.1171,
        "high": 0.1196,
        "low": 0.116,
        "close": 0.1174,
        "quote_volume": 99906.69819,
        "trades": 892
      },
      {
        "open_time_utc": "2026-11-13T16:00+00:00",
        "open": 0.1174,
        "high": 0.118,
        "low": 0.1161,
        "close": 0.1175,
        "quote_volume": 28490.75067,
        "trades": 243
      },
      {
        "open_time_utc": "2026-11-13T20:00+00:00",
        "open": 0.1174,
        "high": 0.118,
        "low": 0.1151,
        "close": 0.116,
        "quote_volume": 31862.38389,
        "trades": 251
      },
      {
        "open_time_utc": "2026-11-14T00:00+00:00",
        "open": 0.1162,
        "high": 0.1164,
        "low": 0.1111,
        "close": 0.1131,
        "quote_volume": 85350.6308,
        "trades": 942
      },
      {
        "open_time_utc": "2026-11-14T04:00+00:00",
        "open": 0.1131,
        "high": 0.1138,
        "low": 0.1109,
        "close": 0.1117,
        "quote_volume": 32931.16639,
        "trades": 318
      },
      {
        "open_time_utc": "2026-11-14T08:00+00:00",
        "open": 0.1117,
        "high": 0.1121,
        "low": 0.1102,
        "close": 0.1109,
        "quote_volume": 25782.14349,
        "trades": 238
      },
      {
        "open_time_utc": "2026-11-14T12:00+00:00",
        "open": 0.111,
        "high": 0.1111,
        "low": 0.1048,
        "close": 0.1064,
        "quote_volume": 99205.73783,
        "trades": 1089
      },
      {
        "open_time_utc": "2026-11-14T16:00+00:00",
        "open": 0.1065,
        "high": 0.1068,
        "low": 0.1002,
        "close": 0.1013,
        "quote_volume": 151752.44996,
        "trades": 1146
      },
      {
        "open_time_utc": "2026-11-14T20:00+00:00",
        "open": 0.1016,
        "high": 0.1018,
        "low": 0.0945,
        "close": 0.0983,
        "quote_volume": 202044.94028,
        "trades": 1906
      },
      {
        "open_time_utc": "2026-11-15T00:00+00:00",
        "open": 0.0981,
        "high": 0.1048,
        "low": 0.0963,
        "close": 0.1021,
        "quote_volume": 106138.00335,
        "trades": 1166
      },
      {
        "open_time_utc": "2026-11-15T04:00+00:00",
        "open": 0.1022,
        "high": 0.103,
        "low": 0.1007,
        "close": 0.1011,
        "quote_volume": 36605.83453,
        "trades": 375
      },
      {
        "open_time_utc": "2026-11-15T08:00+00:00",
        "open": 0.101,
        "high": 0.1031,
        "low": 0.0998,
        "close": 0.1017,
        "quote_volume": 44618.19295,
        "trades": 377
      },
      {
        "open_time_utc": "2026-11-15T12:00+00:00",
        "open": 0.1016,
        "high": 0.103,
        "low": 0.1001,
        "close": 0.1005,
        "quote_volume": 21539.27999,
        "trades": 267
      },
      {
        "open_time_utc": "2026-11-15T16:00+00:00",
        "open": 0.1003,
        "high": 0.1063,
        "low": 0.0999,
        "close": 0.1034,
        "quote_volume": 450351.78587,
        "trades": 3838
      },
      {
        "open_time_utc": "2026-11-15T20:00+00:00",
        "open": 0.1033,
        "high": 0.1053,
        "low": 0.102,
        "close": 0.1047,
        "quote_volume": 77397.87316,
        "trades": 842
      },
      {
        "open_time_utc": "2026-11-16T00:00+00:00",
        "open": 0.1048,
        "high": 0.1048,
        "low": 0.1009,
        "close": 0.1034,
        "quote_volume": 100135.79538,
        "trades": 985
      },
      {
        "open_time_utc": "2026-11-16T04:00+00:00",
        "open": 0.1035,
        "high": 0.1039,
        "low": 0.102,
        "close": 0.1025,
        "quote_volume": 35717.51492,
        "trades": 349
      },
      {
        "open_time_utc": "2026-11-16T08:00+00:00",
        "open": 0.1025,
        "high": 0.103,
        "low": 0.1013,
        "close": 0.1023,
        "quote_volume": 32135.91554,
        "trades": 232
      },
      {
        "open_time_utc": "2026-11-16T12:00+00:00",
        "open": 0.102,
        "high": 0.116,
        "low": 0.101,
        "close": 0.1058,
        "quote_volume": 1218678.57282,
        "trades": 21399
      },
      {
        "open_time_utc": "2026-11-16T16:00+00:00",
        "open": 0.1058,
        "high": 0.1123,
        "low": 0.1038,
        "close": 0.1095,
        "quote_volume": 549780.92932,
        "trades": 6367
      },
      {
        "open_time_utc": "2026-11-16T20:00+00:00",
        "open": 0.1096,
        "high": 0.1142,
        "low": 0.1085,
        "close": 0.1122,
        "quote_volume": 378575.97587,
        "trades": 4041
      },
      {
        "open_time_utc": "2026-11-17T00:00+00:00",
        "open": 0.1122,
        "high": 0.1163,
        "low": 0.1102,
        "close": 0.1155,
        "quote_volume": 453197.54333,
        "trades": 3903
      },
      {
        "open_time_utc": "2026-11-17T04:00+00:00",
        "open": 0.1155,
        "high": 0.1181,
        "low": 0.1125,
        "close": 0.1142,
        "quote_volume": 513345.86867,
        "trades": 4293
      },
      {
        "open_time_utc": "2026-11-17T08:00+00:00",
        "open": 0.1138,
        "high": 0.1426,
        "low": 0.1125,
        "close": 0.135,
        "quote_volume": 2501443.44232,
        "trades": 35708
      },
      {
        "open_time_utc": "2026-11-17T12:00+00:00",
        "open": 0.1352,
        "high": 0.1357,
        "low": 0.1129,
        "close": 0.1204,
        "quote_volume": 3507978.86438,
        "trades": 41133
      },
      {
        "open_time_utc": "2026-11-17T16:00+00:00",
        "open": 0.1204,
        "high": 0.1524,
        "low": 0.1202,
        "close": 0.1423,
        "quote_volume": 5076858.60815,
        "trades": 65066
      },
      {
        "open_time_utc": "2026-11-17T20:00+00:00",
        "open": 0.1422,
        "high": 0.1466,
        "low": 0.1367,
        "close": 0.1454,
        "quote_volume": 1311204.28464,
        "trades": 18077
      },
      {
        "open_time_utc": "2026-11-18T00:00+00:00",
        "open": 0.1453,
        "high": 0.1576,
        "low": 0.1331,
        "close": 0.1567,
        "quote_volume": 2745463.43569,
        "trades": 29297
      },
      {
        "open_time_utc": "2026-11-18T04:00+00:00",
        "open": 0.1564,
        "high": 0.2479,
        "low": 0.1416,
        "close": 0.2346,
        "quote_volume": 14585755.35682,
        "trades": 229143
      },
      {
        "open_time_utc": "2026-11-18T08:00+00:00",
        "open": 0.2345,
        "high": 0.2666,
        "low": 0.2283,
        "close": 0.2537,
        "quote_volume": 9278529.40481,
        "trades": 139920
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
    "data_quality_message": "BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_ERROR",
        "provider_asset_id": "MMTUSDT",
        "provider_symbol": "MMTUSDT",
        "price_usd": 0.2537,
        "pct_24h": 100.629,
        "volume_24h": 36072536.82858,
        "last_updated": null,
        "fetched_at_utc": "2026-11-18T12:07:43+00:00",
        "price_diff_pct": 0.0,
        "pct_24h_diff": 0.0,
        "volume_note": "Binance USDT spot 24h quoteVolume.",
        "message": "[BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.",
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
              "symbol": "MMTUSDT",
              "interval": "1h",
              "row_index": 161,
              "open_time": 1794978000000,
              "range_pct": 48.13581890812251
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "MMTUSDT",
              "interval": "4h",
              "row_index": 118,
              "open_time": 1794974400000,
              "range_pct": 75.07062146892656
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "MMTUSDT",
              "interval": "1d",
              "row_index": 69,
              "open_time": 1785369600000,
              "range_pct": 46.86663095875736
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "MMTUSDT",
              "interval": "1d",
              "row_index": 70,
              "open_time": 1785456000000,
              "range_pct": 148.24468085106383
            }
          }
        ]
      },
      {
        "provider": "CoinGecko",
        "status": "DATA_OK",
        "provider_asset_id": "momentum-3",
        "provider_symbol": "MMT",
        "price_usd": 0.25594,
        "pct_24h": 103.46527,
        "volume_24h": 401991099.0,
        "last_updated": "2026-11-18T12:06:48.000Z",
        "fetched_at_utc": "2026-11-18T12:07:43+00:00",
        "price_diff_pct": 0.8829325975561766,
        "pct_24h_diff": 2.836269999999999,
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
        "provider_symbol": "MMT",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-11-18T12:07:43+00:00",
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
          "symbol": "MMTUSDT",
          "interval": "1h",
          "row_index": 161,
          "open_time": 1794978000000,
          "range_pct": 48.13581890812251
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "MMTUSDT",
          "interval": "4h",
          "row_index": 118,
          "open_time": 1794974400000,
          "range_pct": 75.07062146892656
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "MMTUSDT",
          "interval": "1d",
          "row_index": 69,
          "open_time": 1785369600000,
          "range_pct": 46.86663095875736
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "MMTUSDT",
          "interval": "1d",
          "row_index": 70,
          "open_time": 1785456000000,
          "range_pct": 148.24468085106383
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
    "symbol": "XRPUSDT",
    "base_asset": "XRP",
    "price": 0.988,
    "score": 21.82683299117741,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 0.9783795185077767,
    "entry_high": 0.9909639999999998,
    "stop_loss": 0.928264,
    "take_profit_1": 1.0974872777616649,
    "take_profit_2": 1.1538950370155532,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 1.724,
    "pct_3d": 2.0555727714079097,
    "pct_7d": -6.625082695397411,
    "quote_volume_24h": 111320007.38402,
    "trades_24h": 498794,
    "high_low_range_24h": 6.577834179357023,
    "rsi_1h": 63.11111111111111,
    "rsi_4h": 59.440559440559426,
    "ema20_4h": 0.9764266651774218,
    "ema50_4h": 1.0127273967805916,
    "ema20_1d": 1.1035050381751956,
    "ema50_1d": 1.2184080185840633,
    "atr_4h": 0.021635714285714282,
    "macd_hist_4h": 0.007492586071128507,
    "volume_ratio_24h": 0.8084617880250594,
    "support_level": 0.9764266651774218,
    "recent_low_4h_18": 0.9424,
    "recent_high_4h_36": 1.044,
    "distance_to_support_pct": 1.1852743513999897,
    "binance_trade_url": "https://www.binance.com/en/trade/XRP_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AXRPUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=XRP",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=XRP",
    "invalidation": "跌破 0.928264 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
        "provider_asset_id": "XRPUSDT",
        "provider_symbol": "XRPUSDT",
        "price_usd": 0.988,
        "pct_24h": 1.724,
        "volume_24h": 111320007.38402,
        "last_updated": null,
        "fetched_at_utc": "2026-11-18T12:07:43+00:00",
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
        "price_usd": 0.984629,
        "pct_24h": 1.80296,
        "volume_24h": 1813334632.0,
        "last_updated": "2026-11-18T12:06:48.000Z",
        "fetched_at_utc": "2026-11-18T12:07:43+00:00",
        "price_diff_pct": 0.341194331983807,
        "pct_24h_diff": 0.07895999999999992,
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
        "fetched_at_utc": "2026-11-18T12:07:43+00:00",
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
    "symbol": "NEARUSDT",
    "base_asset": "NEAR",
    "price": 3.35,
    "score": 20.733199846058795,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 3.2876382880976562,
    "entry_high": 3.359076135826004,
    "stop_loss": 3.050545,
    "take_profit_1": 3.86898163588549,
    "take_profit_2": 4.141793847847319,
    "risk_reward_1": 2.0,
    "risk_reward_2": 2.9999999999999982,
    "pct_24h": 1.95,
    "pct_3d": 4.917005950516762,
    "pct_7d": -10.547396528704944,
    "quote_volume_24h": 81907408.048,
    "trades_24h": 325941,
    "high_low_range_24h": 10.752340975137242,
    "rsi_1h": 60.526315789473685,
    "rsi_4h": 60.64139941690963,
    "ema20_4h": 3.2810761358260043,
    "ema50_4h": 3.3817111247944207,
    "ema20_1d": 3.690188970255967,
    "ema50_1d": 3.9388281887048344,
    "atr_4h": 0.11142857142857143,
    "macd_hist_4h": 0.03312557652248428,
    "volume_ratio_24h": 1.0041790971667135,
    "support_level": 3.2810761358260043,
    "recent_low_4h_18": 3.097,
    "recent_high_4h_36": 3.639,
    "distance_to_support_pct": 2.100648120335191,
    "binance_trade_url": "https://www.binance.com/en/trade/NEAR_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ANEARUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=NEAR",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=NEAR",
    "invalidation": "跌破 3.050545 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
        "price_usd": 3.35,
        "pct_24h": 1.95,
        "volume_24h": 81907408.048,
        "last_updated": null,
        "fetched_at_utc": "2026-11-18T12:07:43+00:00",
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
        "price_usd": 3.34,
        "pct_24h": 2.00085,
        "volume_24h": 527169962.0,
        "last_updated": "2026-11-18T12:06:48.000Z",
        "fetched_at_utc": "2026-11-18T12:07:43+00:00",
        "price_diff_pct": 0.2985074626865741,
        "pct_24h_diff": 0.05084999999999984,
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
        "fetched_at_utc": "2026-11-18T12:07:43+00:00",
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
    "price": 74.45,
    "score": 19.84085900872249,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 73.9534443192723,
    "entry_high": 74.67335,
    "stop_loss": 68.88105,
    "take_profit_1": 85.17809147890841,
    "take_profit_2": 90.61043863854455,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 1.568,
    "pct_3d": 2.1542261251372263,
    "pct_7d": -11.295126891457175,
    "quote_volume_24h": 203027933.44549,
    "trades_24h": 778572,
    "high_low_range_24h": 6.627268889826943,
    "rsi_1h": 57.65472312703582,
    "rsi_4h": 62.179487179487204,
    "ema20_4h": 73.80583265396436,
    "ema50_4h": 77.17749043524252,
    "ema20_1d": 84.76294117611455,
    "ema50_1d": 93.83607989496562,
    "atr_4h": 1.740000000000002,
    "macd_hist_4h": 0.7483770403385044,
    "volume_ratio_24h": 0.8094107381118261,
    "support_level": 73.80583265396436,
    "recent_low_4h_18": 69.93,
    "recent_high_4h_36": 82.8,
    "distance_to_support_pct": 0.872786503277867,
    "binance_trade_url": "https://www.binance.com/en/trade/SOL_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ASOLUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=SOL",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=SOL",
    "invalidation": "跌破 68.88105 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
        "price_usd": 74.45,
        "pct_24h": 1.568,
        "volume_24h": 203027933.44549,
        "last_updated": null,
        "fetched_at_utc": "2026-11-18T12:07:43+00:00",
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
        "price_usd": 74.38,
        "pct_24h": 1.58307,
        "volume_24h": 2759091474.0,
        "last_updated": "2026-11-18T12:06:48.000Z",
        "fetched_at_utc": "2026-11-18T12:07:43+00:00",
        "price_diff_pct": 0.09402283411686688,
        "pct_24h_diff": 0.015069999999999917,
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
        "fetched_at_utc": "2026-11-18T12:07:43+00:00",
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
