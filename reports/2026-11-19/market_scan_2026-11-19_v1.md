---
created: 2026-11-19 20:06:32 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: 4c9fa0b343ac
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-11-19 20:06:32 CST
- Run ID：`20261119_120503_ff169e02`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：4c9fa0b343ac
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-11-19T12:05:12.988000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-14.790166721182507; ETH 7d=-13.57593028458053.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- MMTUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `MMT` | `WATCH_ONLY` | 涨幅较远，只等深回调 | 0.17562 - 0.17800 | 0.09949 | 0.33145 | 0.40878 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 2 | `NEAR` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 3.3789 - 3.4162 | 3.0505 | 4.0915 | 4.4385 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 3 | `ZEC` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 932.59 - 953.52 | 833.92 | 1,161.32 | 1,270.45 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 4 | `XRP` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 0.97841 - 0.99104 | 0.92836 | 1.0975 | 1.1538 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 5 | `SOL` | `REJECT` | 回踩支撑/4h EMA 附近 | 74.1111 - 75.0745 | 68.8811 | 86.0163 | 91.7281 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `MMT` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 0.20% | 0.45 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `NEAR` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.18% | 0.00 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `ZEC` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 0.25% | 0.07 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `XRP` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.34% | 0.07 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `SOL` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.27% | 0.04 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. MMT `MMTUSDT`

![MMTUSDT evidence chart](charts/4c9fa0b343ac_MMTUSDT.svg)

- 入选原因：涨幅较远，只等深回调；24h -20.70%，7d +73.39%，4h RSI 67.92，24h 成交额 $32.3M。
- 交易失效条件：跌破 0.099485 或 4h 收盘重新失守关键支撑。
- 主要风险：距离支撑偏远，不能追市价；24h 振幅较大，回撤风险高；成交量突增，可能是事件驱动；日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/MMT_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AMMTUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=MMT)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=MMT)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | MMTUSDT | 0.20200 | -20.70% | $32.3M | 0.00% | 0.00 pts | 2026-11-19T12:05:55+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_OK | CONFIRMED | no | momentum-3 | 0.20241 | -20.24% | $117.4M | 0.20% | 0.45 pts | 2026-11-19T12:05:53.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-19T12:05:55+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.20200 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -20.70% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +73.39% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.17764 | 判断短期趋势支撑 |
| 4h EMA50 | 0.14719 | 判断中期趋势支撑 |
| 1d EMA20 | 0.13323 | 判断日线趋势 |
| 1d EMA50 | 0.14066 | 判断日线趋势 |
| 4h RSI14 | 67.92 | 判断是否过热/过弱 |
| 4h ATR14 | 0.03518 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.10100 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 0.28330 | TP/压力参考 |
| 支撑位 | 0.17764 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.17764`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.17562 - 0.17800`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.09949`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `0.33145`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `0.40878`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-17T20:00+00:00 | 0.14220 | 0.14660 | 0.13670 | 0.14540 | $1.3M | 18077 |
| 2026-11-18T00:00+00:00 | 0.14530 | 0.15760 | 0.13310 | 0.15670 | $2.7M | 29297 |
| 2026-11-18T04:00+00:00 | 0.15640 | 0.24790 | 0.14160 | 0.23460 | $14.6M | 229143 |
| 2026-11-18T08:00+00:00 | 0.23450 | 0.26660 | 0.22830 | 0.25370 | $9.3M | 139920 |
| 2026-11-18T12:00+00:00 | 0.25380 | 0.26460 | 0.23140 | 0.24270 | $5.7M | 114720 |
| 2026-11-18T16:00+00:00 | 0.24290 | 0.28330 | 0.22420 | 0.24740 | $6.5M | 120306 |
| 2026-11-18T20:00+00:00 | 0.24750 | 0.25200 | 0.22140 | 0.22880 | $3.0M | 40745 |
| 2026-11-19T00:00+00:00 | 0.22900 | 0.25520 | 0.21120 | 0.21260 | $8.9M | 86737 |
| 2026-11-19T04:00+00:00 | 0.21270 | 0.23470 | 0.19260 | 0.19690 | $5.8M | 66727 |
| 2026-11-19T08:00+00:00 | 0.19690 | 0.20640 | 0.19260 | 0.20200 | $2.4M | 24550 |

### 2. NEAR `NEARUSDT`

![NEARUSDT evidence chart](charts/4c9fa0b343ac_NEARUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +1.73%，7d -0.03%，4h RSI 57.78，24h 成交额 $74.9M。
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
| Binance | DATA_OK | CONFIRMED | no | NEARUSDT | 3.4060 | +1.73% | $74.9M | 0.00% | 0.00 pts | 2026-11-19T12:05:55+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | near | 3.4000 | +1.73% | $507.8M | 0.18% | 0.00 pts | 2026-11-19T12:05:53.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-19T12:05:55+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 3.4060 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +1.73% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -0.03% | 判断短线趋势是否延续 |
| 4h EMA20 | 3.3087 | 判断短期趋势支撑 |
| 4h EMA50 | 3.3721 | 判断中期趋势支撑 |
| 1d EMA20 | 3.6533 | 判断日线趋势 |
| 1d EMA50 | 3.9139 | 判断日线趋势 |
| 4h RSI14 | 57.78 | 判断是否过热/过弱 |
| 4h ATR14 | 0.11957 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 3.0970 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 3.6390 | TP/压力参考 |
| 支撑位 | 3.3721 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `3.3721`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `3.3789 - 3.4162`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `3.0505`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `4.0915`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `4.4385`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-17T20:00+00:00 | 3.1950 | 3.4060 | 3.1870 | 3.3960 | $20.8M | 80820 |
| 2026-11-18T00:00+00:00 | 3.3950 | 3.4130 | 3.3430 | 3.3870 | $11.6M | 45031 |
| 2026-11-18T04:00+00:00 | 3.3860 | 3.4300 | 3.3570 | 3.3710 | $8.0M | 33855 |
| 2026-11-18T08:00+00:00 | 3.3700 | 3.3770 | 3.3120 | 3.3500 | $9.4M | 45215 |
| 2026-11-18T12:00+00:00 | 3.3500 | 3.3760 | 3.1960 | 3.2110 | $17.7M | 50613 |
| 2026-11-18T16:00+00:00 | 3.2100 | 3.2970 | 3.1670 | 3.2370 | $10.2M | 35426 |
| 2026-11-18T20:00+00:00 | 3.2360 | 3.3420 | 3.2110 | 3.3030 | $8.3M | 28487 |
| 2026-11-19T00:00+00:00 | 3.3020 | 3.4020 | 3.2640 | 3.3860 | $11.6M | 42585 |
| 2026-11-19T04:00+00:00 | 3.3860 | 3.4460 | 3.3710 | 3.4300 | $14.0M | 43923 |
| 2026-11-19T08:00+00:00 | 3.4290 | 3.4770 | 3.3810 | 3.4060 | $12.8M | 35774 |

### 3. ZEC `ZECUSDT`

![ZECUSDT evidence chart](charts/4c9fa0b343ac_ZECUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +1.66%，7d -1.92%，4h RSI 57.56，24h 成交额 $119.5M。
- 交易失效条件：跌破 833.9207 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/ZEC_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=ZEC)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=ZEC)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | ZECUSDT | 954.88 | +1.66% | $119.5M | 0.00% | 0.00 pts | 2026-11-19T12:05:55+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_OK | CONFIRMED | no | zcash | 952.52 | +1.59% | $656.7M | 0.25% | 0.07 pts | 2026-11-19T12:05:53.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-19T12:05:55+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 954.88 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +1.66% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -1.92% | 判断短线趋势是否延续 |
| 4h EMA20 | 930.73 | 判断短期趋势支撑 |
| 4h EMA50 | 965.09 | 判断中期趋势支撑 |
| 1d EMA20 | 1,058.79 | 判断日线趋势 |
| 1d EMA50 | 1,132.63 | 判断日线趋势 |
| 4h RSI14 | 57.56 | 判断是否过热/过弱 |
| 4h ATR14 | 32.5536 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 846.62 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 992.98 | TP/压力参考 |
| 支撑位 | 930.73 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `930.73`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `932.59 - 953.52`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `833.92`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1,161.32`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1,270.45`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-17T20:00+00:00 | 921.65 | 973.87 | 915.28 | 968.54 | $26.0M | 90542 |
| 2026-11-18T00:00+00:00 | 968.48 | 971.32 | 944.40 | 950.53 | $16.2M | 78001 |
| 2026-11-18T04:00+00:00 | 950.63 | 969.94 | 945.04 | 954.58 | $16.7M | 50515 |
| 2026-11-18T08:00+00:00 | 954.53 | 954.53 | 931.69 | 939.69 | $17.1M | 44809 |
| 2026-11-18T12:00+00:00 | 939.68 | 941.88 | 919.63 | 927.93 | $22.1M | 69548 |
| 2026-11-18T16:00+00:00 | 927.92 | 947.03 | 902.61 | 911.65 | $26.5M | 96989 |
| 2026-11-18T20:00+00:00 | 911.62 | 923.01 | 891.50 | 913.66 | $17.4M | 82832 |
| 2026-11-19T00:00+00:00 | 913.65 | 921.82 | 894.06 | 920.19 | $19.2M | 95983 |
| 2026-11-19T04:00+00:00 | 920.18 | 946.59 | 919.45 | 941.94 | $22.9M | 138123 |
| 2026-11-19T08:00+00:00 | 942.04 | 960.00 | 938.50 | 954.88 | $11.1M | 38058 |

### 4. XRP `XRPUSDT`

![XRPUSDT evidence chart](charts/4c9fa0b343ac_XRPUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +0.15%，7d -4.64%，4h RSI 57.95，24h 成交额 $87.1M。
- 交易失效条件：跌破 0.9283625 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | XRPUSDT | 0.98920 | +0.15% | $87.1M | 0.00% | 0.00 pts | 2026-11-19T12:05:55+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ripple | 0.98580 | +0.08% | $1.48B | 0.34% | 0.07 pts | 2026-11-19T12:05:53.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-19T12:05:55+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.98920 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +0.15% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -4.64% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.97646 | 判断短期趋势支撑 |
| 4h EMA50 | 1.0053 | 判断中期趋势支撑 |
| 1d EMA20 | 1.0906 | 判断日线趋势 |
| 1d EMA50 | 1.2086 | 判断日线趋势 |
| 4h RSI14 | 57.95 | 判断是否过热/过弱 |
| 4h ATR14 | 0.02082 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.94250 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1.0437 | TP/压力参考 |
| 支撑位 | 0.97646 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.97646`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.97841 - 0.99104`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.92836`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1.0975`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1.1538`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-17T20:00+00:00 | 0.96550 | 0.99180 | 0.96160 | 0.98370 | $18.5M | 86388 |
| 2026-11-18T00:00+00:00 | 0.98370 | 0.98530 | 0.97020 | 0.97720 | $12.7M | 62250 |
| 2026-11-18T04:00+00:00 | 0.97730 | 1.0070 | 0.97540 | 1.0021 | $18.6M | 60787 |
| 2026-11-18T08:00+00:00 | 1.0020 | 1.0078 | 0.98580 | 0.98800 | $21.4M | 78117 |
| 2026-11-18T12:00+00:00 | 0.98800 | 0.99490 | 0.97340 | 0.97670 | $20.3M | 110868 |
| 2026-11-18T16:00+00:00 | 0.97660 | 0.98700 | 0.96330 | 0.96700 | $14.4M | 73831 |
| 2026-11-18T20:00+00:00 | 0.96700 | 0.97370 | 0.95570 | 0.96770 | $13.1M | 58072 |
| 2026-11-19T00:00+00:00 | 0.96770 | 0.97040 | 0.95480 | 0.96920 | $18.4M | 66439 |
| 2026-11-19T04:00+00:00 | 0.96930 | 0.98570 | 0.96890 | 0.98320 | $12.2M | 50507 |
| 2026-11-19T08:00+00:00 | 0.98320 | 0.99410 | 0.98010 | 0.98920 | $8.8M | 46427 |

### 5. SOL `SOLUSDT`

![SOLUSDT evidence chart](charts/4c9fa0b343ac_SOLUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +0.39%，7d -8.94%，4h RSI 61.00，24h 成交额 $149.2M。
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
| Binance | DATA_OK | CONFIRMED | no | SOLUSDT | 74.8500 | +0.39% | $149.2M | 0.00% | 0.00 pts | 2026-11-19T12:05:55+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | solana | 74.6500 | +0.43% | $2.08B | 0.27% | 0.04 pts | 2026-11-19T12:05:53.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-19T12:05:55+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 74.8500 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +0.39% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -8.94% | 判断短线趋势是否延续 |
| 4h EMA20 | 73.9631 | 判断短期趋势支撑 |
| 4h EMA50 | 76.5142 | 判断中期趋势支撑 |
| 1d EMA20 | 83.7036 | 判断日线趋势 |
| 1d EMA50 | 93.0428 | 判断日线趋势 |
| 4h RSI14 | 61.00 | 判断是否过热/过弱 |
| 4h ATR14 | 1.6164 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 69.9300 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 82.3800 | TP/压力参考 |
| 支撑位 | 73.9631 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `73.9631`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `74.1111 - 75.0745`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `68.8811`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `86.0163`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `91.7281`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-17T20:00+00:00 | 72.8300 | 75.7800 | 72.7000 | 75.1900 | $35.4M | 138819 |
| 2026-11-18T00:00+00:00 | 75.1800 | 75.4300 | 74.0600 | 74.8000 | $21.7M | 92367 |
| 2026-11-18T04:00+00:00 | 74.8000 | 75.6600 | 74.6000 | 75.1900 | $23.3M | 106920 |
| 2026-11-18T08:00+00:00 | 75.1800 | 75.2400 | 74.3500 | 74.4500 | $21.3M | 72935 |
| 2026-11-18T12:00+00:00 | 74.4500 | 75.0600 | 73.1500 | 73.4900 | $37.7M | 165494 |
| 2026-11-18T16:00+00:00 | 73.4900 | 74.2700 | 72.2200 | 73.1200 | $37.5M | 148847 |
| 2026-11-18T20:00+00:00 | 73.1100 | 73.9800 | 72.3200 | 73.6400 | $21.0M | 83669 |
| 2026-11-19T00:00+00:00 | 73.6300 | 74.2900 | 72.8900 | 74.2400 | $22.5M | 108970 |
| 2026-11-19T04:00+00:00 | 74.2400 | 75.3300 | 74.2300 | 74.9400 | $16.7M | 80080 |
| 2026-11-19T08:00+00:00 | 74.9400 | 75.0800 | 74.2700 | 74.8500 | $12.8M | 55680 |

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
    "symbol": "MMTUSDT",
    "base_asset": "MMT",
    "price": 0.202,
    "score": 33.02260788318477,
    "setup": "涨幅较远，只等深回调",
    "verdict": "只观察",
    "entry_low": 0.17561607142857144,
    "entry_high": 0.1779990638186123,
    "stop_loss": 0.099485,
    "take_profit_1": 0.3314527028707756,
    "take_profit_2": 0.40877527049436746,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": -20.696,
    "pct_3d": 99.60474308300398,
    "pct_7d": 73.39055793991416,
    "quote_volume_24h": 32288149.34016,
    "trades_24h": 451690,
    "high_low_range_24h": 47.092419522326054,
    "rsi_1h": 33.74777975133216,
    "rsi_4h": 67.92374637380854,
    "ema20_4h": 0.17764377626608013,
    "ema50_4h": 0.14718920248708423,
    "ema20_1d": 0.1332251772542813,
    "ema50_1d": 0.1406627559894871,
    "atr_4h": 0.03517857142857143,
    "macd_hist_4h": 0.003580439901125599,
    "volume_ratio_24h": 4.387417860886787,
    "support_level": 0.17764377626608013,
    "recent_low_4h_18": 0.101,
    "recent_high_4h_36": 0.2833,
    "distance_to_support_pct": 13.710710414891425,
    "binance_trade_url": "https://www.binance.com/en/trade/MMT_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AMMTUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=MMT",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=MMT",
    "invalidation": "跌破 0.099485 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-18T12:00+00:00",
        "open": 0.2538,
        "high": 0.2646,
        "low": 0.2314,
        "close": 0.2427,
        "quote_volume": 5725939.0531,
        "trades": 114720
      },
      {
        "open_time_utc": "2026-11-18T16:00+00:00",
        "open": 0.2429,
        "high": 0.2833,
        "low": 0.2242,
        "close": 0.2474,
        "quote_volume": 6500373.25193,
        "trades": 120306
      },
      {
        "open_time_utc": "2026-11-18T20:00+00:00",
        "open": 0.2475,
        "high": 0.252,
        "low": 0.2214,
        "close": 0.2288,
        "quote_volume": 2991034.29626,
        "trades": 40745
      },
      {
        "open_time_utc": "2026-11-19T00:00+00:00",
        "open": 0.229,
        "high": 0.2552,
        "low": 0.2112,
        "close": 0.2126,
        "quote_volume": 8899162.03415,
        "trades": 86737
      },
      {
        "open_time_utc": "2026-11-19T04:00+00:00",
        "open": 0.2127,
        "high": 0.2347,
        "low": 0.1926,
        "close": 0.1969,
        "quote_volume": 5843269.43384,
        "trades": 66727
      },
      {
        "open_time_utc": "2026-11-19T08:00+00:00",
        "open": 0.1969,
        "high": 0.2064,
        "low": 0.1926,
        "close": 0.202,
        "quote_volume": 2404721.89046,
        "trades": 24550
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
    "data_quality_message": "BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_ERROR",
        "provider_asset_id": "MMTUSDT",
        "provider_symbol": "MMTUSDT",
        "price_usd": 0.202,
        "pct_24h": -20.696,
        "volume_24h": 32288149.34016,
        "last_updated": null,
        "fetched_at_utc": "2026-11-19T12:05:55+00:00",
        "price_diff_pct": 0.0,
        "pct_24h_diff": 0.0,
        "volume_note": "Binance USDT spot 24h quoteVolume.",
        "message": "[BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.",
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
              "row_index": 137,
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
              "row_index": 112,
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
              "row_index": 68,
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
              "row_index": 69,
              "open_time": 1785456000000,
              "range_pct": 148.24468085106383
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
              "row_index": 179,
              "open_time": 1794960000000,
              "range_pct": 112.84748309541696
            }
          }
        ]
      },
      {
        "provider": "CoinGecko",
        "status": "DATA_OK",
        "provider_asset_id": "momentum-3",
        "provider_symbol": "MMT",
        "price_usd": 0.202414,
        "pct_24h": -20.24356,
        "volume_24h": 117360862.0,
        "last_updated": "2026-11-19T12:05:53.000Z",
        "fetched_at_utc": "2026-11-19T12:05:55+00:00",
        "price_diff_pct": 0.2049504950495038,
        "pct_24h_diff": 0.45244000000000284,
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
        "fetched_at_utc": "2026-11-19T12:05:55+00:00",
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
          "row_index": 137,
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
          "row_index": 112,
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
          "row_index": 68,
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
          "row_index": 69,
          "open_time": 1785456000000,
          "range_pct": 148.24468085106383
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
          "row_index": 179,
          "open_time": 1794960000000,
          "range_pct": 112.84748309541696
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
    "symbol": "NEARUSDT",
    "base_asset": "NEAR",
    "price": 3.406,
    "score": 27.200560480822475,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 3.378864335924371,
    "entry_high": 3.4162179999999998,
    "stop_loss": 3.050545,
    "take_profit_1": 4.091533503886556,
    "take_profit_2": 4.438529671848741,
    "risk_reward_1": 1.9999999999999987,
    "risk_reward_2": 2.9999999999999987,
    "pct_24h": 1.733,
    "pct_3d": 8.713692946058105,
    "pct_7d": -0.029351335485761076,
    "quote_volume_24h": 74903555.4856,
    "trades_24h": 237274,
    "high_low_range_24h": 9.788443321755613,
    "rsi_1h": 68.07511737089207,
    "rsi_4h": 57.77777777777781,
    "ema20_4h": 3.308675886435079,
    "ema50_4h": 3.3721200957329054,
    "ema20_1d": 3.6533138327993138,
    "ema50_1d": 3.913927217668609,
    "atr_4h": 0.11957142857142863,
    "macd_hist_4h": 0.023818720469635627,
    "volume_ratio_24h": 0.8949448744256899,
    "support_level": 3.3721200957329054,
    "recent_low_4h_18": 3.097,
    "recent_high_4h_36": 3.639,
    "distance_to_support_pct": 1.004706336229444,
    "binance_trade_url": "https://www.binance.com/en/trade/NEAR_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ANEARUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=NEAR",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=NEAR",
    "invalidation": "跌破 3.050545 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
        "price_usd": 3.406,
        "pct_24h": 1.733,
        "volume_24h": 74903555.4856,
        "last_updated": null,
        "fetched_at_utc": "2026-11-19T12:05:55+00:00",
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
        "price_usd": 3.4,
        "pct_24h": 1.72996,
        "volume_24h": 507775427.0,
        "last_updated": "2026-11-19T12:05:53.000Z",
        "fetched_at_utc": "2026-11-19T12:05:55+00:00",
        "price_diff_pct": 0.17615971814445763,
        "pct_24h_diff": 0.0030400000000001537,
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
        "fetched_at_utc": "2026-11-19T12:05:55+00:00",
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
    "rank": 3,
    "symbol": "ZECUSDT",
    "base_asset": "ZEC",
    "price": 954.88,
    "score": 25.4653245477015,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 932.591096258362,
    "entry_high": 953.5171369843932,
    "stop_loss": 833.9207,
    "take_profit_1": 1161.3209498641327,
    "take_profit_2": 1270.4543664855105,
    "risk_reward_1": 1.999999999999999,
    "risk_reward_2": 3.000000000000001,
    "pct_24h": 1.655,
    "pct_3d": 10.839233894370292,
    "pct_7d": -1.9187312543654134,
    "quote_volume_24h": 119465533.73132,
    "trades_24h": 521264,
    "high_low_range_24h": 7.683679192372406,
    "rsi_1h": 69.33225632740982,
    "rsi_4h": 57.559731797147975,
    "ema20_4h": 930.7296369843932,
    "ema50_4h": 965.0915393209827,
    "ema20_1d": 1058.7867540931113,
    "ema50_1d": 1132.630527116055,
    "atr_4h": 32.553571428571445,
    "macd_hist_4h": 3.9710803197643143,
    "volume_ratio_24h": 0.6830700980441627,
    "support_level": 930.7296369843932,
    "recent_low_4h_18": 846.62,
    "recent_high_4h_36": 992.98,
    "distance_to_support_pct": 2.5947774795111345,
    "binance_trade_url": "https://www.binance.com/en/trade/ZEC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ZEC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ZEC",
    "invalidation": "跌破 833.9207 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-13T12:00+00:00",
        "open": 957.52,
        "high": 992.98,
        "low": 919.91,
        "close": 948.66,
        "quote_volume": 52281272.75231,
        "trades": 136107
      },
      {
        "open_time_utc": "2026-11-13T16:00+00:00",
        "open": 948.62,
        "high": 965.63,
        "low": 937.75,
        "close": 963.45,
        "quote_volume": 21143403.76022,
        "trades": 88377
      },
      {
        "open_time_utc": "2026-11-13T20:00+00:00",
        "open": 963.49,
        "high": 963.81,
        "low": 914.49,
        "close": 934.44,
        "quote_volume": 23987294.68414,
        "trades": 73668
      },
      {
        "open_time_utc": "2026-11-14T00:00+00:00",
        "open": 934.42,
        "high": 940.3,
        "low": 901.0,
        "close": 904.06,
        "quote_volume": 19884656.2613,
        "trades": 82264
      },
      {
        "open_time_utc": "2026-11-14T04:00+00:00",
        "open": 904.11,
        "high": 926.27,
        "low": 891.22,
        "close": 909.31,
        "quote_volume": 22069960.54237,
        "trades": 108073
      },
      {
        "open_time_utc": "2026-11-14T08:00+00:00",
        "open": 909.33,
        "high": 917.2,
        "low": 894.83,
        "close": 903.4,
        "quote_volume": 14420526.13897,
        "trades": 61955
      },
      {
        "open_time_utc": "2026-11-14T12:00+00:00",
        "open": 903.37,
        "high": 906.7,
        "low": 861.54,
        "close": 883.45,
        "quote_volume": 40087503.14435,
        "trades": 163040
      },
      {
        "open_time_utc": "2026-11-14T16:00+00:00",
        "open": 883.33,
        "high": 887.99,
        "low": 845.57,
        "close": 852.84,
        "quote_volume": 41975442.38477,
        "trades": 159628
      },
      {
        "open_time_utc": "2026-11-14T20:00+00:00",
        "open": 852.9,
        "high": 865.57,
        "low": 801.52,
        "close": 863.91,
        "quote_volume": 52617158.27728,
        "trades": 197409
      },
      {
        "open_time_utc": "2026-11-15T00:00+00:00",
        "open": 863.9,
        "high": 930.49,
        "low": 840.25,
        "close": 912.06,
        "quote_volume": 56947595.65003,
        "trades": 193109
      },
      {
        "open_time_utc": "2026-11-15T04:00+00:00",
        "open": 912.3,
        "high": 918.64,
        "low": 885.36,
        "close": 893.83,
        "quote_volume": 21491501.66238,
        "trades": 80403
      },
      {
        "open_time_utc": "2026-11-15T08:00+00:00",
        "open": 893.76,
        "high": 928.56,
        "low": 887.7,
        "close": 919.39,
        "quote_volume": 28650651.74603,
        "trades": 99520
      },
      {
        "open_time_utc": "2026-11-15T12:00+00:00",
        "open": 919.31,
        "high": 925.27,
        "low": 877.3,
        "close": 894.89,
        "quote_volume": 26143708.58141,
        "trades": 110497
      },
      {
        "open_time_utc": "2026-11-15T16:00+00:00",
        "open": 894.89,
        "high": 914.51,
        "low": 890.08,
        "close": 901.87,
        "quote_volume": 14417307.31251,
        "trades": 58562
      },
      {
        "open_time_utc": "2026-11-15T20:00+00:00",
        "open": 901.99,
        "high": 918.98,
        "low": 896.74,
        "close": 916.03,
        "quote_volume": 14027863.5607,
        "trades": 55962
      },
      {
        "open_time_utc": "2026-11-16T00:00+00:00",
        "open": 916.0,
        "high": 916.96,
        "low": 880.36,
        "close": 898.27,
        "quote_volume": 19943366.14951,
        "trades": 74131
      },
      {
        "open_time_utc": "2026-11-16T04:00+00:00",
        "open": 898.17,
        "high": 902.12,
        "low": 872.47,
        "close": 899.7,
        "quote_volume": 25434354.82942,
        "trades": 88045
      },
      {
        "open_time_utc": "2026-11-16T08:00+00:00",
        "open": 899.7,
        "high": 900.23,
        "low": 878.56,
        "close": 888.2,
        "quote_volume": 13581184.97163,
        "trades": 62961
      },
      {
        "open_time_utc": "2026-11-16T12:00+00:00",
        "open": 888.18,
        "high": 896.91,
        "low": 846.62,
        "close": 873.76,
        "quote_volume": 36852623.4215,
        "trades": 134695
      },
      {
        "open_time_utc": "2026-11-16T16:00+00:00",
        "open": 873.89,
        "high": 904.74,
        "low": 864.86,
        "close": 904.2,
        "quote_volume": 24660681.35192,
        "trades": 80589
      },
      {
        "open_time_utc": "2026-11-16T20:00+00:00",
        "open": 904.01,
        "high": 916.14,
        "low": 891.12,
        "close": 904.64,
        "quote_volume": 16729674.9562,
        "trades": 65141
      },
      {
        "open_time_utc": "2026-11-17T00:00+00:00",
        "open": 904.72,
        "high": 926.32,
        "low": 896.84,
        "close": 922.86,
        "quote_volume": 21789202.6154,
        "trades": 116578
      },
      {
        "open_time_utc": "2026-11-17T04:00+00:00",
        "open": 922.86,
        "high": 934.11,
        "low": 909.03,
        "close": 925.69,
        "quote_volume": 23734876.40246,
        "trades": 107389
      },
      {
        "open_time_utc": "2026-11-17T08:00+00:00",
        "open": 926.16,
        "high": 952.3,
        "low": 907.53,
        "close": 950.6,
        "quote_volume": 29203501.57778,
        "trades": 112893
      },
      {
        "open_time_utc": "2026-11-17T12:00+00:00",
        "open": 950.54,
        "high": 959.95,
        "low": 914.28,
        "close": 939.63,
        "quote_volume": 47885387.11809,
        "trades": 195515
      },
      {
        "open_time_utc": "2026-11-17T16:00+00:00",
        "open": 939.74,
        "high": 948.06,
        "low": 915.71,
        "close": 921.66,
        "quote_volume": 22370219.89153,
        "trades": 124862
      },
      {
        "open_time_utc": "2026-11-17T20:00+00:00",
        "open": 921.65,
        "high": 973.87,
        "low": 915.28,
        "close": 968.54,
        "quote_volume": 26023901.70033,
        "trades": 90542
      },
      {
        "open_time_utc": "2026-11-18T00:00+00:00",
        "open": 968.48,
        "high": 971.32,
        "low": 944.4,
        "close": 950.53,
        "quote_volume": 16244081.13385,
        "trades": 78001
      },
      {
        "open_time_utc": "2026-11-18T04:00+00:00",
        "open": 950.63,
        "high": 969.94,
        "low": 945.04,
        "close": 954.58,
        "quote_volume": 16667352.84129,
        "trades": 50515
      },
      {
        "open_time_utc": "2026-11-18T08:00+00:00",
        "open": 954.53,
        "high": 954.53,
        "low": 931.69,
        "close": 939.69,
        "quote_volume": 17110287.41912,
        "trades": 44809
      },
      {
        "open_time_utc": "2026-11-18T12:00+00:00",
        "open": 939.68,
        "high": 941.88,
        "low": 919.63,
        "close": 927.93,
        "quote_volume": 22134723.89301,
        "trades": 69548
      },
      {
        "open_time_utc": "2026-11-18T16:00+00:00",
        "open": 927.92,
        "high": 947.03,
        "low": 902.61,
        "close": 911.65,
        "quote_volume": 26510034.83501,
        "trades": 96989
      },
      {
        "open_time_utc": "2026-11-18T20:00+00:00",
        "open": 911.62,
        "high": 923.01,
        "low": 891.5,
        "close": 913.66,
        "quote_volume": 17355182.08543,
        "trades": 82832
      },
      {
        "open_time_utc": "2026-11-19T00:00+00:00",
        "open": 913.65,
        "high": 921.82,
        "low": 894.06,
        "close": 920.19,
        "quote_volume": 19205793.50183,
        "trades": 95983
      },
      {
        "open_time_utc": "2026-11-19T04:00+00:00",
        "open": 920.18,
        "high": 946.59,
        "low": 919.45,
        "close": 941.94,
        "quote_volume": 22862419.9976,
        "trades": 138123
      },
      {
        "open_time_utc": "2026-11-19T08:00+00:00",
        "open": 942.04,
        "high": 960.0,
        "low": 938.5,
        "close": 954.88,
        "quote_volume": 11121115.64478,
        "trades": 38058
      }
    ],
    "risks": [
      "日线趋势未完全确认",
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "7d 趋势未确认",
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
        "price_usd": 954.88,
        "pct_24h": 1.655,
        "volume_24h": 119465533.73132,
        "last_updated": null,
        "fetched_at_utc": "2026-11-19T12:05:55+00:00",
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
              "row_index": 12,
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
              "row_index": 13,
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
        "price_usd": 952.52,
        "pct_24h": 1.58871,
        "volume_24h": 656683491.0,
        "last_updated": "2026-11-19T12:05:53.000Z",
        "fetched_at_utc": "2026-11-19T12:05:55+00:00",
        "price_diff_pct": 0.24715147453083253,
        "pct_24h_diff": 0.06628999999999996,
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
        "fetched_at_utc": "2026-11-19T12:05:55+00:00",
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
          "row_index": 12,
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
          "row_index": 13,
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
    "rank": 4,
    "symbol": "XRPUSDT",
    "base_asset": "XRP",
    "price": 0.9892,
    "score": 20.64587819401136,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 0.9784148975622364,
    "entry_high": 0.9910369736150064,
    "stop_loss": 0.9283625,
    "take_profit_1": 1.0974528067658644,
    "take_profit_2": 1.1538162423544858,
    "risk_reward_1": 2.0000000000000018,
    "risk_reward_2": 3.0,
    "pct_24h": 0.152,
    "pct_3d": 4.159208171001372,
    "pct_7d": -4.637038465246324,
    "quote_volume_24h": 87071246.02573,
    "trades_24h": 405349,
    "high_low_range_24h": 4.199832425638883,
    "rsi_1h": 66.66666666666666,
    "rsi_4h": 57.95287187039763,
    "ema20_4h": 0.9764619736150064,
    "ema50_4h": 1.0053217033428994,
    "ema20_1d": 1.0905712250737918,
    "ema50_1d": 1.2085660778843463,
    "atr_4h": 0.02082142857142857,
    "macd_hist_4h": 0.0037998190930920526,
    "volume_ratio_24h": 0.6247984303650721,
    "support_level": 0.9764619736150064,
    "recent_low_4h_18": 0.9425,
    "recent_high_4h_36": 1.0437,
    "distance_to_support_pct": 1.3045081866153385,
    "binance_trade_url": "https://www.binance.com/en/trade/XRP_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AXRPUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=XRP",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=XRP",
    "invalidation": "跌破 0.9283625 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
        "price_usd": 0.9892,
        "pct_24h": 0.152,
        "volume_24h": 87071246.02573,
        "last_updated": null,
        "fetched_at_utc": "2026-11-19T12:05:55+00:00",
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
        "price_usd": 0.985798,
        "pct_24h": 0.08454,
        "volume_24h": 1476765646.0,
        "last_updated": "2026-11-19T12:05:53.000Z",
        "fetched_at_utc": "2026-11-19T12:05:55+00:00",
        "price_diff_pct": 0.3439142741609398,
        "pct_24h_diff": 0.06745999999999999,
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
        "fetched_at_utc": "2026-11-19T12:05:55+00:00",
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
    "price": 74.85,
    "score": 19.526474360073117,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 74.11107117418996,
    "entry_high": 75.07454999999999,
    "stop_loss": 68.88105,
    "take_profit_1": 86.01633176128492,
    "take_profit_2": 91.72809234837989,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 0.39,
    "pct_3d": 5.854900296987697,
    "pct_7d": -8.941605839416066,
    "quote_volume_24h": 149195248.81312,
    "trades_24h": 642737,
    "high_low_range_24h": 4.306286347272215,
    "rsi_1h": 68.28793774319067,
    "rsi_4h": 61.00217864923746,
    "ema20_4h": 73.96314488442111,
    "ema50_4h": 76.51415451113982,
    "ema20_1d": 83.70361344359397,
    "ema50_1d": 93.04280085436818,
    "atr_4h": 1.6164285714285742,
    "macd_hist_4h": 0.4358302914172988,
    "volume_ratio_24h": 0.5637655457989571,
    "support_level": 73.96314488442111,
    "recent_low_4h_18": 69.93,
    "recent_high_4h_36": 82.38,
    "distance_to_support_pct": 1.1990500362913492,
    "binance_trade_url": "https://www.binance.com/en/trade/SOL_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ASOLUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=SOL",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=SOL",
    "invalidation": "跌破 68.88105 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
        "price_usd": 74.85,
        "pct_24h": 0.39,
        "volume_24h": 149195248.81312,
        "last_updated": null,
        "fetched_at_utc": "2026-11-19T12:05:55+00:00",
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
        "price_usd": 74.65,
        "pct_24h": 0.42815,
        "volume_24h": 2084006542.0,
        "last_updated": "2026-11-19T12:05:53.000Z",
        "fetched_at_utc": "2026-11-19T12:05:55+00:00",
        "price_diff_pct": 0.26720106880426003,
        "pct_24h_diff": 0.03814999999999996,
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
        "fetched_at_utc": "2026-11-19T12:05:55+00:00",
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
