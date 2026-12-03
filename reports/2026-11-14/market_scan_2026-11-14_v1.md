---
created: 2026-11-14 20:06:35 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: 8cd901224743
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-11-14 20:06:35 CST
- Run ID：`20261114_120503_b2b33dca`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：8cd901224743
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-11-14T12:05:12.436000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-9.928273825220192; ETH 7d=-13.793457722665693.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- SHELLUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PRICE_DIFF_WARNING] price diff 1.38% exceeds warning threshold; [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 2 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ripple&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- DOGEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=dogecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=solana&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=zcash&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- PEPEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=pepe&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `SHELL` | `WATCH_ONLY` | 涨幅较远，只等深回调 | 0.02537 - 0.02640 | 0.01831 | 0.05137 | 0.05343 或跌破 4h 关键支撑 | 3.37-3.64 | 只观察 |
| 2 | `BTC` | `REJECT` | 回踩支撑/4h EMA 附近 | 66,588.91 - 67,354.72 | 65,459.16 | 75,819.00 | 78,851.76 或跌破 4h 关键支撑 | 5.85-7.85 | 只观察 |
| 3 | `NEAR` | `REJECT` | 回踩支撑/4h EMA 附近 | 3.2715 - 3.3430 | 3.1620 | 3.7959 | 3.9478 或跌破 4h 关键支撑 | 3.36-4.41 | 只观察 |
| 4 | `ETH` | `REJECT` | 回踩支撑/4h EMA 附近 | 1,881.76 - 1,908.56 | 1,844.95 | 2,234.77 | 2,324.16 或跌破 4h 关键支撑 | 6.76-8.54 | 只观察 |
| 5 | `BNB` | `REJECT` | 回踩支撑/4h EMA 附近 | 613.88 - 619.05 | 601.39 | 696.90 | 724.77 或跌破 4h 关键支撑 | 5.34-7.19 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `SHELL` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 1.38% | 0.38 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_IDENTITY_AMBIGUOUS, EXTERNAL_PRICE_DIFF_WARNING, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PRICE_DIFF_WARNING] price diff 1.38% exceeds warning threshold; [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 2 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `BTC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.08% | 0.03 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `NEAR` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.21% | 0.06 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `ETH` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.08% | 0.02 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `BNB` | DEGRADED (DATA_WARNING) | UNCONFIRMED | n/a | n/a | EXTERNAL_PROVIDER_RATE_LIMITED, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. SHELL `SHELLUSDT`

![SHELLUSDT evidence chart](charts/8cd901224743_SHELLUSDT.svg)

- 入选原因：涨幅较远，只等深回调；24h +50.00%，7d +42.81%，4h RSI 64.67，24h 成交额 $37.6M。
- 交易失效条件：跌破 0.01831115 或 4h 收盘重新失守关键支撑。
- 主要风险：距离支撑偏远，不能追市价；24h 振幅较大，回撤风险高；成交量突增，可能是事件驱动；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PRICE_DIFF_WARNING] price diff 1.38% exceeds warning threshold; [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 2 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/SHELL_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ASHELLUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=SHELL)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=SHELL)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | SHELLUSDT | 0.02969 | +50.00% | $37.6M | 0.00% | 0.00 pts | 2026-11-14T12:05:55+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | yes | myshell | 0.02928 | +49.62% | $108.4M | 1.38% | 0.38 pts | 2026-11-14T12:04:53.000Z | EXTERNAL_IDENTITY_AMBIGUOUS, EXTERNAL_PRICE_DIFF_WARNING | [EXTERNAL_PRICE_DIFF_WARNING] price diff 1.38% exceeds warning threshold; [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 2 exact matches; selected highest market-cap rank |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-14T12:05:55+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.02969 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +50.00% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +42.81% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.02532 | 判断短期趋势支撑 |
| 4h EMA50 | 0.02292 | 判断中期趋势支撑 |
| 1d EMA20 | 0.02291 | 判断日线趋势 |
| 1d EMA50 | 0.02290 | 判断日线趋势 |
| 4h RSI14 | 64.67 | 判断是否过热/过弱 |
| 4h ATR14 | 0.0043878571 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.01859 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 0.05163 | TP/压力参考 |
| 支撑位 | 0.02532 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.02532`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.02537 - 0.02640`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.01831`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `0.05137`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `0.05343`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-12T20:00+00:00 | 0.01936 | 0.01948 | 0.01931 | 0.01943 | $25,411 | 992 |
| 2026-11-13T00:00+00:00 | 0.01942 | 0.01949 | 0.01859 | 0.01882 | $28,134 | 1394 |
| 2026-11-13T04:00+00:00 | 0.01878 | 0.01968 | 0.01876 | 0.01950 | $25,663 | 904 |
| 2026-11-13T08:00+00:00 | 0.01949 | 0.01959 | 0.01936 | 0.01950 | $6,206 | 242 |
| 2026-11-13T12:00+00:00 | 0.01952 | 0.02244 | 0.01952 | 0.02183 | $539,076 | 16888 |
| 2026-11-13T16:00+00:00 | 0.02184 | 0.04118 | 0.02093 | 0.04004 | $11.3M | 292152 |
| 2026-11-13T20:00+00:00 | 0.04007 | 0.05163 | 0.03440 | 0.03636 | $14.3M | 305909 |
| 2026-11-14T00:00+00:00 | 0.03633 | 0.03672 | 0.03165 | 0.03188 | $3.1M | 49065 |
| 2026-11-14T04:00+00:00 | 0.03194 | 0.03476 | 0.02973 | 0.03300 | $4.1M | 68160 |
| 2026-11-14T08:00+00:00 | 0.03299 | 0.03648 | 0.02915 | 0.02969 | $4.2M | 64049 |

### 2. BTC `BTCUSDT`

![BTCUSDT evidence chart](charts/8cd901224743_BTCUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -3.09%，7d -11.37%，4h RSI 15.01，24h 成交额 $1.40B。
- 交易失效条件：跌破 65459.16 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | BTCUSDT | 67,272.79 | -3.09% | $1.40B | 0.00% | 0.00 pts | 2026-11-14T12:05:55+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | bitcoin | 67,217.00 | -3.07% | $32.33B | 0.08% | 0.03 pts | 2026-11-14T12:04:53.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-14T12:05:55+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 67,272.79 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -3.09% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -11.37% | 判断短线趋势是否延续 |
| 4h EMA20 | 70,296.42 | 判断短期趋势支撑 |
| 4h EMA50 | 72,941.71 | 判断中期趋势支撑 |
| 1d EMA20 | 76,051.90 | 判断日线趋势 |
| 1d EMA50 | 78,212.94 | 判断日线趋势 |
| 4h RSI14 | 15.01 | 判断是否过热/过弱 |
| 4h ATR14 | 1,283.89 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 66,456.00 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 76,200.00 | TP/压力参考 |
| 支撑位 | 66,456.00 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `66,456.00`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `66,588.91 - 67,354.72`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `65,459.16`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `75,819.00`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `78,851.76`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-12T20:00+00:00 | 71,686.75 | 71,701.22 | 71,113.06 | 71,460.00 | $101.2M | 286254 |
| 2026-11-13T00:00+00:00 | 71,460.00 | 71,514.01 | 68,527.89 | 68,965.01 | $595.7M | 1583550 |
| 2026-11-13T04:00+00:00 | 68,965.01 | 69,371.19 | 67,568.00 | 68,594.01 | $508.8M | 1514124 |
| 2026-11-13T08:00+00:00 | 68,594.01 | 69,571.37 | 68,516.29 | 69,318.23 | $293.6M | 850397 |
| 2026-11-13T12:00+00:00 | 69,318.23 | 70,214.31 | 68,103.00 | 68,899.65 | $390.2M | 1285015 |
| 2026-11-13T16:00+00:00 | 68,899.65 | 69,134.01 | 68,383.99 | 69,060.50 | $116.5M | 499893 |
| 2026-11-13T20:00+00:00 | 69,060.50 | 69,118.02 | 67,865.00 | 68,314.00 | $145.1M | 493848 |
| 2026-11-14T00:00+00:00 | 68,314.01 | 68,446.21 | 66,613.55 | 66,755.66 | $334.9M | 1052259 |
| 2026-11-14T04:00+00:00 | 66,755.91 | 67,460.01 | 66,456.00 | 67,165.42 | $228.8M | 984149 |
| 2026-11-14T08:00+00:00 | 67,165.42 | 67,523.05 | 66,966.79 | 67,272.79 | $182.8M | 587780 |

### 3. NEAR `NEARUSDT`

![NEARUSDT evidence chart](charts/8cd901224743_NEARUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -6.26%，7d -9.85%，4h RSI 35.93，24h 成交额 $78.9M。
- 交易失效条件：跌破 3.1620359 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/NEAR_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ANEARUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=NEAR)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=NEAR)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | NEARUSDT | 3.3330 | -6.26% | $78.9M | 0.00% | 0.00 pts | 2026-11-14T12:05:55+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | near | 3.3400 | -6.20% | $493.5M | 0.21% | 0.06 pts | 2026-11-14T12:04:53.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-14T12:05:55+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 3.3330 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -6.26% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -9.85% | 判断短线趋势是否延续 |
| 4h EMA20 | 3.4796 | 判断短期趋势支撑 |
| 4h EMA50 | 3.6202 | 判断中期趋势支撑 |
| 1d EMA20 | 3.9248 | 判断日线趋势 |
| 1d EMA50 | 4.0657 | 判断日线趋势 |
| 4h RSI14 | 35.93 | 判断是否过热/过弱 |
| 4h ATR14 | 0.12629 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 3.2650 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 3.8150 | TP/压力参考 |
| 支撑位 | 3.2650 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `3.2650`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `3.2715 - 3.3430`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `3.1620`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `3.7959`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `3.9478`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-12T20:00+00:00 | 3.4280 | 3.4570 | 3.3810 | 3.4230 | $7.8M | 23809 |
| 2026-11-13T00:00+00:00 | 3.4220 | 3.4620 | 3.3000 | 3.3390 | $14.9M | 68000 |
| 2026-11-13T04:00+00:00 | 3.3390 | 3.5640 | 3.2650 | 3.5090 | $25.2M | 89368 |
| 2026-11-13T08:00+00:00 | 3.5090 | 3.5700 | 3.4720 | 3.5540 | $14.2M | 50890 |
| 2026-11-13T12:00+00:00 | 3.5530 | 3.6390 | 3.4460 | 3.5100 | $19.7M | 80016 |
| 2026-11-13T16:00+00:00 | 3.5100 | 3.5550 | 3.4790 | 3.5470 | $9.1M | 37777 |
| 2026-11-13T20:00+00:00 | 3.5460 | 3.5570 | 3.3940 | 3.4450 | $13.4M | 43650 |
| 2026-11-14T00:00+00:00 | 3.4460 | 3.4780 | 3.3400 | 3.3460 | $12.3M | 50962 |
| 2026-11-14T04:00+00:00 | 3.3460 | 3.4030 | 3.2900 | 3.3180 | $16.8M | 46986 |
| 2026-11-14T08:00+00:00 | 3.3180 | 3.3610 | 3.2990 | 3.3330 | $7.8M | 27116 |

### 4. ETH `ETHUSDT`

![ETHUSDT evidence chart](charts/8cd901224743_ETHUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -2.71%，7d -14.78%，4h RSI 26.32，24h 成交额 $540.6M。
- 交易失效条件：跌破 1844.9489 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | ETHUSDT | 1,910.49 | -2.71% | $540.6M | 0.00% | 0.00 pts | 2026-11-14T12:05:55+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ethereum | 1,908.90 | -2.69% | $11.58B | 0.08% | 0.02 pts | 2026-11-14T12:04:53.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-14T12:05:55+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1,910.49 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -2.71% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -14.78% | 判断短线趋势是否延续 |
| 4h EMA20 | 1,982.30 | 判断短期趋势支撑 |
| 4h EMA50 | 2,077.37 | 判断中期趋势支撑 |
| 1d EMA20 | 2,198.65 | 判断日线趋势 |
| 1d EMA50 | 2,318.36 | 判断日线趋势 |
| 4h RSI14 | 26.32 | 判断是否过热/过弱 |
| 4h ATR14 | 43.6614 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 1,878.00 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 2,246.00 | TP/压力参考 |
| 支撑位 | 1,878.00 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `1,878.00`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `1,881.76 - 1,908.56`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1,844.95`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `2,234.77`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `2,324.16`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-12T20:00+00:00 | 2,017.64 | 2,023.33 | 2,008.92 | 2,019.74 | $55.3M | 217607 |
| 2026-11-13T00:00+00:00 | 2,019.73 | 2,021.11 | 1,917.01 | 1,934.57 | $196.2M | 832455 |
| 2026-11-13T04:00+00:00 | 1,934.56 | 1,947.69 | 1,895.95 | 1,934.52 | $187.2M | 909091 |
| 2026-11-13T08:00+00:00 | 1,934.51 | 1,964.83 | 1,927.97 | 1,959.24 | $72.8M | 343300 |
| 2026-11-13T12:00+00:00 | 1,959.24 | 1,989.11 | 1,912.00 | 1,934.93 | $167.3M | 539494 |
| 2026-11-13T16:00+00:00 | 1,934.92 | 1,956.50 | 1,918.53 | 1,953.98 | $55.9M | 285048 |
| 2026-11-13T20:00+00:00 | 1,953.97 | 1,956.00 | 1,915.43 | 1,929.88 | $48.2M | 254576 |
| 2026-11-14T00:00+00:00 | 1,929.88 | 1,936.49 | 1,878.00 | 1,884.53 | $134.0M | 561642 |
| 2026-11-14T04:00+00:00 | 1,884.51 | 1,911.43 | 1,878.75 | 1,898.25 | $82.9M | 448049 |
| 2026-11-14T08:00+00:00 | 1,898.20 | 1,919.76 | 1,894.46 | 1,910.49 | $52.9M | 318087 |

### 5. BNB `BNBUSDT`

![BNBUSDT evidence chart](charts/8cd901224743_BNBUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -3.65%，7d -11.12%，4h RSI 18.22，24h 成交额 $90.3M。
- 交易失效条件：跌破 601.38941 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/BNB_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ABNBUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=BNB)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=BNB)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | BNBUSDT | 617.20 | -3.65% | $90.3M | 0.00% | 0.00 pts | 2026-11-14T12:05:55+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-14T12:05:55+00:00 | EXTERNAL_PROVIDER_RATE_LIMITED | Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429 |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-14T12:05:55+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 617.20 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -3.65% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -11.12% | 判断短线趋势是否延续 |
| 4h EMA20 | 646.31 | 判断短期趋势支撑 |
| 4h EMA50 | 669.30 | 判断中期趋势支撑 |
| 1d EMA20 | 694.36 | 判断日线趋势 |
| 1d EMA50 | 712.74 | 判断日线趋势 |
| 4h RSI14 | 18.22 | 判断是否过热/过弱 |
| 4h ATR14 | 13.1079 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 612.65 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 700.40 | TP/压力参考 |
| 支撑位 | 612.65 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `612.65`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `613.88 - 619.05`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `601.39`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `696.90`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `724.77`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-12T20:00+00:00 | 655.89 | 658.01 | 652.65 | 656.97 | $7.1M | 45171 |
| 2026-11-13T00:00+00:00 | 656.97 | 658.65 | 630.13 | 633.45 | $34.3M | 212582 |
| 2026-11-13T04:00+00:00 | 633.45 | 637.08 | 622.41 | 630.00 | $40.7M | 214939 |
| 2026-11-13T08:00+00:00 | 630.01 | 641.90 | 627.39 | 639.30 | $13.5M | 90527 |
| 2026-11-13T12:00+00:00 | 639.30 | 649.80 | 628.69 | 634.04 | $25.2M | 156734 |
| 2026-11-13T16:00+00:00 | 634.05 | 639.20 | 629.22 | 638.62 | $7.9M | 113212 |
| 2026-11-13T20:00+00:00 | 638.62 | 639.29 | 627.01 | 630.31 | $9.9M | 69703 |
| 2026-11-14T00:00+00:00 | 630.31 | 632.47 | 615.00 | 615.90 | $25.4M | 181668 |
| 2026-11-14T04:00+00:00 | 615.91 | 622.19 | 612.65 | 615.95 | $13.0M | 151714 |
| 2026-11-14T08:00+00:00 | 615.96 | 620.84 | 613.72 | 617.20 | $9.1M | 109071 |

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
    "symbol": "SHELLUSDT",
    "base_asset": "SHELL",
    "price": 0.02969,
    "score": 52.3872290095608,
    "setup": "涨幅较远，只等深回调",
    "verdict": "只观察",
    "entry_low": 0.02536912671386005,
    "entry_high": 0.026399107142857144,
    "stop_loss": 0.018311149999999998,
    "take_profit_1": 0.051371850000000004,
    "take_profit_2": 0.05342672400000001,
    "risk_reward_1": 3.3656205438052456,
    "risk_reward_2": 3.636963865311786,
    "pct_24h": 50.0,
    "pct_3d": 48.15369261477047,
    "pct_7d": 42.80904280904281,
    "quote_volume_24h": 37574361.020326,
    "trades_24h": 797221,
    "high_low_range_24h": 163.95705521472394,
    "rsi_1h": 17.205613178767564,
    "rsi_4h": 64.66704936854191,
    "ema20_4h": 0.025318489734391266,
    "ema50_4h": 0.022921900558071313,
    "ema20_1d": 0.022912417200003483,
    "ema50_1d": 0.022897550300077212,
    "atr_4h": 0.004387857142857144,
    "macd_hist_4h": 0.0013616236752798398,
    "volume_ratio_24h": 393.9147971822743,
    "support_level": 0.025318489734391266,
    "recent_low_4h_18": 0.01859,
    "recent_high_4h_36": 0.05163,
    "distance_to_support_pct": 17.26607831457938,
    "binance_trade_url": "https://www.binance.com/en/trade/SHELL_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ASHELLUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=SHELL",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=SHELL",
    "invalidation": "跌破 0.01831115 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-08T12:00+00:00",
        "open": 0.02038,
        "high": 0.02042,
        "low": 0.02016,
        "close": 0.02027,
        "quote_volume": 7064.974841,
        "trades": 224
      },
      {
        "open_time_utc": "2026-11-08T16:00+00:00",
        "open": 0.02026,
        "high": 0.02029,
        "low": 0.01993,
        "close": 0.0201,
        "quote_volume": 9871.160865,
        "trades": 343
      },
      {
        "open_time_utc": "2026-11-08T20:00+00:00",
        "open": 0.02006,
        "high": 0.02009,
        "low": 0.01909,
        "close": 0.01944,
        "quote_volume": 24838.024857,
        "trades": 1041
      },
      {
        "open_time_utc": "2026-11-09T00:00+00:00",
        "open": 0.01948,
        "high": 0.02054,
        "low": 0.01944,
        "close": 0.01969,
        "quote_volume": 47960.456651,
        "trades": 1331
      },
      {
        "open_time_utc": "2026-11-09T04:00+00:00",
        "open": 0.01968,
        "high": 0.01997,
        "low": 0.01926,
        "close": 0.01928,
        "quote_volume": 9836.899799,
        "trades": 484
      },
      {
        "open_time_utc": "2026-11-09T08:00+00:00",
        "open": 0.01927,
        "high": 0.0199,
        "low": 0.01927,
        "close": 0.01975,
        "quote_volume": 9170.582784,
        "trades": 444
      },
      {
        "open_time_utc": "2026-11-09T12:00+00:00",
        "open": 0.01982,
        "high": 0.02054,
        "low": 0.0198,
        "close": 0.02038,
        "quote_volume": 16739.025892,
        "trades": 564
      },
      {
        "open_time_utc": "2026-11-09T16:00+00:00",
        "open": 0.02036,
        "high": 0.02036,
        "low": 0.01995,
        "close": 0.02012,
        "quote_volume": 7707.787756,
        "trades": 268
      },
      {
        "open_time_utc": "2026-11-09T20:00+00:00",
        "open": 0.02017,
        "high": 0.02017,
        "low": 0.01995,
        "close": 0.01995,
        "quote_volume": 5243.060909,
        "trades": 175
      },
      {
        "open_time_utc": "2026-11-10T00:00+00:00",
        "open": 0.01998,
        "high": 0.02018,
        "low": 0.01992,
        "close": 0.02013,
        "quote_volume": 7012.847071,
        "trades": 224
      },
      {
        "open_time_utc": "2026-11-10T04:00+00:00",
        "open": 0.02014,
        "high": 0.02049,
        "low": 0.02013,
        "close": 0.02026,
        "quote_volume": 8322.024544,
        "trades": 293
      },
      {
        "open_time_utc": "2026-11-10T08:00+00:00",
        "open": 0.02029,
        "high": 0.02029,
        "low": 0.01988,
        "close": 0.02002,
        "quote_volume": 13615.300599,
        "trades": 418
      },
      {
        "open_time_utc": "2026-11-10T12:00+00:00",
        "open": 0.02003,
        "high": 0.0203,
        "low": 0.01967,
        "close": 0.01991,
        "quote_volume": 28740.309751,
        "trades": 938
      },
      {
        "open_time_utc": "2026-11-10T16:00+00:00",
        "open": 0.01995,
        "high": 0.02005,
        "low": 0.01961,
        "close": 0.01985,
        "quote_volume": 14694.226746,
        "trades": 448
      },
      {
        "open_time_utc": "2026-11-10T20:00+00:00",
        "open": 0.01987,
        "high": 0.02016,
        "low": 0.01977,
        "close": 0.02014,
        "quote_volume": 8294.587732,
        "trades": 224
      },
      {
        "open_time_utc": "2026-11-11T00:00+00:00",
        "open": 0.02014,
        "high": 0.02022,
        "low": 0.01985,
        "close": 0.0202,
        "quote_volume": 9582.376403,
        "trades": 247
      },
      {
        "open_time_utc": "2026-11-11T04:00+00:00",
        "open": 0.0202,
        "high": 0.02021,
        "low": 0.01968,
        "close": 0.01994,
        "quote_volume": 4280.853368,
        "trades": 363
      },
      {
        "open_time_utc": "2026-11-11T08:00+00:00",
        "open": 0.01991,
        "high": 0.02013,
        "low": 0.01989,
        "close": 0.02006,
        "quote_volume": 10134.520158,
        "trades": 488
      },
      {
        "open_time_utc": "2026-11-11T12:00+00:00",
        "open": 0.02002,
        "high": 0.02019,
        "low": 0.01986,
        "close": 0.02011,
        "quote_volume": 17831.730745,
        "trades": 518
      },
      {
        "open_time_utc": "2026-11-11T16:00+00:00",
        "open": 0.02014,
        "high": 0.02016,
        "low": 0.0197,
        "close": 0.01978,
        "quote_volume": 23756.391834,
        "trades": 749
      },
      {
        "open_time_utc": "2026-11-11T20:00+00:00",
        "open": 0.01976,
        "high": 0.01982,
        "low": 0.01916,
        "close": 0.0195,
        "quote_volume": 11528.616289,
        "trades": 481
      },
      {
        "open_time_utc": "2026-11-12T00:00+00:00",
        "open": 0.0195,
        "high": 0.01969,
        "low": 0.01942,
        "close": 0.01947,
        "quote_volume": 6874.041424,
        "trades": 246
      },
      {
        "open_time_utc": "2026-11-12T04:00+00:00",
        "open": 0.01946,
        "high": 0.01957,
        "low": 0.01935,
        "close": 0.01941,
        "quote_volume": 6665.713871,
        "trades": 192
      },
      {
        "open_time_utc": "2026-11-12T08:00+00:00",
        "open": 0.0194,
        "high": 0.01974,
        "low": 0.01936,
        "close": 0.01948,
        "quote_volume": 9977.837177,
        "trades": 343
      },
      {
        "open_time_utc": "2026-11-12T12:00+00:00",
        "open": 0.0195,
        "high": 0.0195,
        "low": 0.01902,
        "close": 0.01931,
        "quote_volume": 17220.528435,
        "trades": 749
      },
      {
        "open_time_utc": "2026-11-12T16:00+00:00",
        "open": 0.01929,
        "high": 0.01953,
        "low": 0.01925,
        "close": 0.01937,
        "quote_volume": 8524.334749,
        "trades": 358
      },
      {
        "open_time_utc": "2026-11-12T20:00+00:00",
        "open": 0.01936,
        "high": 0.01948,
        "low": 0.01931,
        "close": 0.01943,
        "quote_volume": 25411.161918,
        "trades": 992
      },
      {
        "open_time_utc": "2026-11-13T00:00+00:00",
        "open": 0.01942,
        "high": 0.01949,
        "low": 0.01859,
        "close": 0.01882,
        "quote_volume": 28134.001976,
        "trades": 1394
      },
      {
        "open_time_utc": "2026-11-13T04:00+00:00",
        "open": 0.01878,
        "high": 0.01968,
        "low": 0.01876,
        "close": 0.0195,
        "quote_volume": 25662.603192,
        "trades": 904
      },
      {
        "open_time_utc": "2026-11-13T08:00+00:00",
        "open": 0.01949,
        "high": 0.01959,
        "low": 0.01936,
        "close": 0.0195,
        "quote_volume": 6205.979387,
        "trades": 242
      },
      {
        "open_time_utc": "2026-11-13T12:00+00:00",
        "open": 0.01952,
        "high": 0.02244,
        "low": 0.01952,
        "close": 0.02183,
        "quote_volume": 539075.740823,
        "trades": 16888
      },
      {
        "open_time_utc": "2026-11-13T16:00+00:00",
        "open": 0.02184,
        "high": 0.04118,
        "low": 0.02093,
        "close": 0.04004,
        "quote_volume": 11345516.612867,
        "trades": 292152
      },
      {
        "open_time_utc": "2026-11-13T20:00+00:00",
        "open": 0.04007,
        "high": 0.05163,
        "low": 0.0344,
        "close": 0.03636,
        "quote_volume": 14262367.192316,
        "trades": 305909
      },
      {
        "open_time_utc": "2026-11-14T00:00+00:00",
        "open": 0.03633,
        "high": 0.03672,
        "low": 0.03165,
        "close": 0.03188,
        "quote_volume": 3054132.04585,
        "trades": 49065
      },
      {
        "open_time_utc": "2026-11-14T04:00+00:00",
        "open": 0.03194,
        "high": 0.03476,
        "low": 0.02973,
        "close": 0.033,
        "quote_volume": 4129251.83508,
        "trades": 68160
      },
      {
        "open_time_utc": "2026-11-14T08:00+00:00",
        "open": 0.03299,
        "high": 0.03648,
        "low": 0.02915,
        "close": 0.02969,
        "quote_volume": 4154678.226504,
        "trades": 64049
      }
    ],
    "risks": [
      "距离支撑偏远，不能追市价",
      "24h 振幅较大，回撤风险高",
      "成交量突增，可能是事件驱动",
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "Blocking data-quality issue detected; paper plan creation is not allowed."
    ],
    "data_quality_status": "DATA_ERROR",
    "data_quality_message": "BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PRICE_DIFF_WARNING] price diff 1.38% exceeds warning threshold; [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 2 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_ERROR",
        "provider_asset_id": "SHELLUSDT",
        "provider_symbol": "SHELLUSDT",
        "price_usd": 0.02969,
        "pct_24h": 50.0,
        "volume_24h": 37574361.020326,
        "last_updated": null,
        "fetched_at_utc": "2026-11-14T12:05:55+00:00",
        "price_diff_pct": 0.0,
        "pct_24h_diff": 0.0,
        "volume_note": "Binance USDT spot 24h quoteVolume.",
        "message": "[BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.",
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
              "symbol": "SHELLUSDT",
              "interval": "4h",
              "row_index": 115,
              "open_time": 1794585600000,
              "range_pct": 96.75107501194458
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "SHELLUSDT",
              "interval": "4h",
              "row_index": 116,
              "open_time": 1794600000000,
              "range_pct": 50.0872093023256
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "SHELLUSDT",
              "interval": "1d",
              "row_index": 179,
              "open_time": 1794528000000,
              "range_pct": 177.729962345347
            }
          }
        ]
      },
      {
        "provider": "CoinGecko",
        "status": "DATA_WARNING",
        "provider_asset_id": "myshell",
        "provider_symbol": "SHELL",
        "price_usd": 0.02928099,
        "pct_24h": 49.62365,
        "volume_24h": 108385779.0,
        "last_updated": "2026-11-14T12:04:53.000Z",
        "fetched_at_utc": "2026-11-14T12:05:55+00:00",
        "price_diff_pct": 1.3776018861569597,
        "pct_24h_diff": 0.3763500000000022,
        "volume_note": "CoinGecko total market volume; not the same venue scope as Binance quoteVolume.",
        "message": "[EXTERNAL_PRICE_DIFF_WARNING] price diff 1.38% exceeds warning threshold; [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 2 exact matches; selected highest market-cap rank",
        "blocking": true,
        "identity_status": "UNCONFIRMED",
        "issues": [
          {
            "provider": "CoinGecko",
            "code": "EXTERNAL_PRICE_DIFF_WARNING",
            "severity": "WARNING",
            "blocking": true,
            "message": "price diff 1.38% exceeds warning threshold",
            "context": {
              "price_diff_pct": 1.3776018861569597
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
        "provider_symbol": "SHELL",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-11-14T12:05:55+00:00",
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
          "symbol": "SHELLUSDT",
          "interval": "4h",
          "row_index": 115,
          "open_time": 1794585600000,
          "range_pct": 96.75107501194458
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "SHELLUSDT",
          "interval": "4h",
          "row_index": 116,
          "open_time": 1794600000000,
          "range_pct": 50.0872093023256
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "SHELLUSDT",
          "interval": "1d",
          "row_index": 179,
          "open_time": 1794528000000,
          "range_pct": 177.729962345347
        }
      },
      {
        "provider": "CoinGecko",
        "code": "EXTERNAL_PRICE_DIFF_WARNING",
        "severity": "WARNING",
        "blocking": true,
        "message": "price diff 1.38% exceeds warning threshold",
        "context": {
          "price_diff_pct": 1.3776018861569597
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
    "symbol": "BTCUSDT",
    "base_asset": "BTC",
    "price": 67272.79,
    "score": -3.673230802722557,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 66588.912,
    "entry_high": 67354.723,
    "stop_loss": 65459.159999999996,
    "take_profit_1": 75819.0,
    "take_profit_2": 78851.76000000001,
    "risk_reward_1": 5.848767814260628,
    "risk_reward_2": 7.8536896157920335,
    "pct_24h": -3.093,
    "pct_3d": -8.953023495019497,
    "pct_7d": -11.366162725081686,
    "quote_volume_24h": 1398162579.7780447,
    "trades_24h": 4891669,
    "high_low_range_24h": 5.655335861321764,
    "rsi_1h": 33.3326420756688,
    "rsi_4h": 15.014359046841946,
    "ema20_4h": 70296.41845397968,
    "ema50_4h": 72941.71235843159,
    "ema20_1d": 76051.89846424447,
    "ema50_1d": 78212.9414316802,
    "atr_4h": 1283.8899999999994,
    "macd_hist_4h": -336.9950283964249,
    "volume_ratio_24h": 1.2053107790971682,
    "support_level": 66456.0,
    "recent_low_4h_18": 66456.0,
    "recent_high_4h_36": 76200.0,
    "distance_to_support_pct": 1.2290688575899766,
    "binance_trade_url": "https://www.binance.com/en/trade/BTC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BTC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BTC",
    "invalidation": "跌破 65459.16 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-08T12:00+00:00",
        "open": 75981.08,
        "high": 76200.0,
        "low": 75894.44,
        "close": 76073.74,
        "quote_volume": 48019923.6428821,
        "trades": 119312
      },
      {
        "open_time_utc": "2026-11-08T16:00+00:00",
        "open": 76073.75,
        "high": 76095.32,
        "low": 75668.0,
        "close": 75929.03,
        "quote_volume": 54931305.6765001,
        "trades": 124034
      },
      {
        "open_time_utc": "2026-11-08T20:00+00:00",
        "open": 75929.04,
        "high": 75943.13,
        "low": 73510.0,
        "close": 74851.44,
        "quote_volume": 386418289.7611732,
        "trades": 608835
      },
      {
        "open_time_utc": "2026-11-09T00:00+00:00",
        "open": 74851.44,
        "high": 75599.22,
        "low": 74485.6,
        "close": 74852.67,
        "quote_volume": 196437253.310983,
        "trades": 566117
      },
      {
        "open_time_utc": "2026-11-09T04:00+00:00",
        "open": 74852.68,
        "high": 75091.82,
        "low": 73772.03,
        "close": 73870.02,
        "quote_volume": 262638282.2344162,
        "trades": 498887
      },
      {
        "open_time_utc": "2026-11-09T08:00+00:00",
        "open": 73870.02,
        "high": 74818.26,
        "low": 73750.0,
        "close": 74372.01,
        "quote_volume": 233483962.4582451,
        "trades": 485372
      },
      {
        "open_time_utc": "2026-11-09T12:00+00:00",
        "open": 74372.0,
        "high": 75568.18,
        "low": 74356.01,
        "close": 75533.53,
        "quote_volume": 244713373.0312261,
        "trades": 524222
      },
      {
        "open_time_utc": "2026-11-09T16:00+00:00",
        "open": 75533.54,
        "high": 75545.71,
        "low": 74416.45,
        "close": 74878.01,
        "quote_volume": 134297446.7178645,
        "trades": 389414
      },
      {
        "open_time_utc": "2026-11-09T20:00+00:00",
        "open": 74878.01,
        "high": 75397.28,
        "low": 74675.88,
        "close": 75368.41,
        "quote_volume": 100050280.1179485,
        "trades": 231465
      },
      {
        "open_time_utc": "2026-11-10T00:00+00:00",
        "open": 75368.41,
        "high": 75442.01,
        "low": 74379.05,
        "close": 74562.23,
        "quote_volume": 137286177.9317963,
        "trades": 373991
      },
      {
        "open_time_utc": "2026-11-10T04:00+00:00",
        "open": 74562.23,
        "high": 74996.01,
        "low": 74543.62,
        "close": 74848.6,
        "quote_volume": 112794596.7971766,
        "trades": 339880
      },
      {
        "open_time_utc": "2026-11-10T08:00+00:00",
        "open": 74848.6,
        "high": 74890.01,
        "low": 74115.65,
        "close": 74420.01,
        "quote_volume": 152881701.1109175,
        "trades": 553183
      },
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
        "price_usd": 67272.79,
        "pct_24h": -3.093,
        "volume_24h": 1398162579.7780447,
        "last_updated": null,
        "fetched_at_utc": "2026-11-14T12:05:55+00:00",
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
        "price_usd": 67217.0,
        "pct_24h": -3.06531,
        "volume_24h": 32333619415.0,
        "last_updated": "2026-11-14T12:04:53.000Z",
        "fetched_at_utc": "2026-11-14T12:05:55+00:00",
        "price_diff_pct": 0.08293100375351402,
        "pct_24h_diff": 0.02768999999999977,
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
        "fetched_at_utc": "2026-11-14T12:05:55+00:00",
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
    "symbol": "NEARUSDT",
    "base_asset": "NEAR",
    "price": 3.333,
    "score": -4.856105102896917,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 3.2715300000000003,
    "entry_high": 3.342999,
    "stop_loss": 3.1620359285714286,
    "take_profit_1": 3.795925,
    "take_profit_2": 3.947762,
    "risk_reward_1": 3.364768345465275,
    "risk_reward_2": 4.4102719850481975,
    "pct_24h": -6.259,
    "pct_3d": -11.001335113484645,
    "pct_7d": -9.845820935893968,
    "quote_volume_24h": 78945278.1992,
    "trades_24h": 286103,
    "high_low_range_24h": 10.607902735562313,
    "rsi_1h": 28.918918918918962,
    "rsi_4h": 35.92592592592594,
    "ema20_4h": 3.479582328292091,
    "ema50_4h": 3.62021810679539,
    "ema20_1d": 3.9248403117447426,
    "ema50_1d": 4.065744580546425,
    "atr_4h": 0.1262857142857143,
    "macd_hist_4h": -0.011755171785375461,
    "volume_ratio_24h": 1.0922657735605525,
    "support_level": 3.265,
    "recent_low_4h_18": 3.265,
    "recent_high_4h_36": 3.815,
    "distance_to_support_pct": 2.0826952526799447,
    "binance_trade_url": "https://www.binance.com/en/trade/NEAR_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ANEARUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=NEAR",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=NEAR",
    "invalidation": "跌破 3.1620359 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
        "provider_asset_id": "NEARUSDT",
        "provider_symbol": "NEARUSDT",
        "price_usd": 3.333,
        "pct_24h": -6.259,
        "volume_24h": 78945278.1992,
        "last_updated": null,
        "fetched_at_utc": "2026-11-14T12:05:55+00:00",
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
        "pct_24h": -6.20183,
        "volume_24h": 493476193.0,
        "last_updated": "2026-11-14T12:04:53.000Z",
        "fetched_at_utc": "2026-11-14T12:05:55+00:00",
        "price_diff_pct": 0.21002100210020022,
        "pct_24h_diff": 0.057170000000000165,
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
        "fetched_at_utc": "2026-11-14T12:05:55+00:00",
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
    "price": 1910.49,
    "score": -6.095798172632758,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 1881.756,
    "entry_high": 1908.5629999999999,
    "stop_loss": 1844.9488571428572,
    "take_profit_1": 2234.77,
    "take_profit_2": 2324.1608,
    "risk_reward_1": 6.763715433125308,
    "risk_reward_2": 8.544031217058428,
    "pct_24h": -2.713,
    "pct_3d": -6.9555985214117655,
    "pct_7d": -14.779509505669509,
    "quote_volume_24h": 540562204.778596,
    "trades_24h": 2405685,
    "high_low_range_24h": 5.916400425985091,
    "rsi_1h": 42.243943901402446,
    "rsi_4h": 26.318891836133247,
    "ema20_4h": 1982.2960048235163,
    "ema50_4h": 2077.3719468964277,
    "ema20_1d": 2198.654546485353,
    "ema50_1d": 2318.3561703410064,
    "atr_4h": 43.66142857142854,
    "macd_hist_4h": -3.807833960066006,
    "volume_ratio_24h": 1.025473709370229,
    "support_level": 1878.0,
    "recent_low_4h_18": 1878.0,
    "recent_high_4h_36": 2246.0,
    "distance_to_support_pct": 1.730031948881794,
    "binance_trade_url": "https://www.binance.com/en/trade/ETH_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ETH",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ETH",
    "invalidation": "跌破 1844.9489 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-08T12:00+00:00",
        "open": 2240.44,
        "high": 2246.0,
        "low": 2235.66,
        "close": 2242.02,
        "quote_volume": 22022088.722326,
        "trades": 76836
      },
      {
        "open_time_utc": "2026-11-08T16:00+00:00",
        "open": 2242.03,
        "high": 2243.56,
        "low": 2225.0,
        "close": 2232.42,
        "quote_volume": 21809301.026761,
        "trades": 101105
      },
      {
        "open_time_utc": "2026-11-08T20:00+00:00",
        "open": 2232.42,
        "high": 2232.43,
        "low": 2060.0,
        "close": 2127.46,
        "quote_volume": 319716261.768781,
        "trades": 957069
      },
      {
        "open_time_utc": "2026-11-09T00:00+00:00",
        "open": 2127.46,
        "high": 2160.5,
        "low": 2117.67,
        "close": 2140.77,
        "quote_volume": 119448489.80761,
        "trades": 611575
      },
      {
        "open_time_utc": "2026-11-09T04:00+00:00",
        "open": 2140.78,
        "high": 2146.75,
        "low": 2083.1,
        "close": 2094.01,
        "quote_volume": 171924516.389144,
        "trades": 610640
      },
      {
        "open_time_utc": "2026-11-09T08:00+00:00",
        "open": 2094.02,
        "high": 2133.84,
        "low": 2089.42,
        "close": 2113.3,
        "quote_volume": 146697281.002352,
        "trades": 560474
      },
      {
        "open_time_utc": "2026-11-09T12:00+00:00",
        "open": 2113.3,
        "high": 2151.9,
        "low": 2113.2,
        "close": 2147.54,
        "quote_volume": 83219942.861717,
        "trades": 352462
      },
      {
        "open_time_utc": "2026-11-09T16:00+00:00",
        "open": 2147.55,
        "high": 2148.24,
        "low": 2117.01,
        "close": 2128.85,
        "quote_volume": 80790697.676349,
        "trades": 247058
      },
      {
        "open_time_utc": "2026-11-09T20:00+00:00",
        "open": 2128.84,
        "high": 2137.3,
        "low": 2122.02,
        "close": 2135.24,
        "quote_volume": 39160326.461936,
        "trades": 150642
      },
      {
        "open_time_utc": "2026-11-10T00:00+00:00",
        "open": 2135.23,
        "high": 2136.77,
        "low": 2108.14,
        "close": 2114.7,
        "quote_volume": 46320358.559043,
        "trades": 231750
      },
      {
        "open_time_utc": "2026-11-10T04:00+00:00",
        "open": 2114.71,
        "high": 2132.07,
        "low": 2113.35,
        "close": 2116.0,
        "quote_volume": 49956280.473978,
        "trades": 200920
      },
      {
        "open_time_utc": "2026-11-10T08:00+00:00",
        "open": 2115.99,
        "high": 2118.52,
        "low": 2084.0,
        "close": 2094.56,
        "quote_volume": 98378508.598696,
        "trades": 398668
      },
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
        "price_usd": 1910.49,
        "pct_24h": -2.713,
        "volume_24h": 540562204.778596,
        "last_updated": null,
        "fetched_at_utc": "2026-11-14T12:05:55+00:00",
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
        "price_usd": 1908.9,
        "pct_24h": -2.68953,
        "volume_24h": 11577883651.0,
        "last_updated": "2026-11-14T12:04:53.000Z",
        "fetched_at_utc": "2026-11-14T12:05:55+00:00",
        "price_diff_pct": 0.08322472245339772,
        "pct_24h_diff": 0.023470000000000102,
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
        "fetched_at_utc": "2026-11-14T12:05:55+00:00",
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
    "symbol": "BNBUSDT",
    "base_asset": "BNB",
    "price": 617.2,
    "score": -7.109713919151847,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 613.8752999999999,
    "entry_high": 619.0516,
    "stop_loss": 601.3894142857142,
    "take_profit_1": 696.898,
    "take_profit_2": 724.7739200000001,
    "risk_reward_1": 5.335966527117341,
    "risk_reward_2": 7.185233739187292,
    "pct_24h": -3.654,
    "pct_3d": -9.397845042717478,
    "pct_7d": -11.1200714265142,
    "quote_volume_24h": 90268865.34544,
    "trades_24h": 780920,
    "high_low_range_24h": 6.063821105035494,
    "rsi_1h": 30.83581282120639,
    "rsi_4h": 18.217616580310917,
    "ema20_4h": 646.3066213334685,
    "ema50_4h": 669.2964959452737,
    "ema20_1d": 694.3649993808798,
    "ema50_1d": 712.7424627966052,
    "atr_4h": 13.107857142857151,
    "macd_hist_4h": -3.22995401473613,
    "volume_ratio_24h": 1.155966959706774,
    "support_level": 612.65,
    "recent_low_4h_18": 612.65,
    "recent_high_4h_36": 700.4,
    "distance_to_support_pct": 0.7426752632008649,
    "binance_trade_url": "https://www.binance.com/en/trade/BNB_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABNBUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BNB",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BNB",
    "invalidation": "跌破 601.38941 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-08T12:00+00:00",
        "open": 699.13,
        "high": 700.4,
        "low": 696.21,
        "close": 698.69,
        "quote_volume": 5802421.86285,
        "trades": 50337
      },
      {
        "open_time_utc": "2026-11-08T16:00+00:00",
        "open": 698.7,
        "high": 699.0,
        "low": 695.51,
        "close": 697.96,
        "quote_volume": 5278832.81633,
        "trades": 40067
      },
      {
        "open_time_utc": "2026-11-08T20:00+00:00",
        "open": 697.97,
        "high": 698.32,
        "low": 678.37,
        "close": 685.21,
        "quote_volume": 40565258.28081,
        "trades": 165861
      },
      {
        "open_time_utc": "2026-11-09T00:00+00:00",
        "open": 685.21,
        "high": 691.81,
        "low": 683.33,
        "close": 687.86,
        "quote_volume": 11635172.29078,
        "trades": 130160
      },
      {
        "open_time_utc": "2026-11-09T04:00+00:00",
        "open": 687.87,
        "high": 689.6,
        "low": 673.31,
        "close": 676.0,
        "quote_volume": 21649066.68825,
        "trades": 137871
      },
      {
        "open_time_utc": "2026-11-09T08:00+00:00",
        "open": 676.0,
        "high": 687.0,
        "low": 675.01,
        "close": 683.47,
        "quote_volume": 11570089.41218,
        "trades": 102385
      },
      {
        "open_time_utc": "2026-11-09T12:00+00:00",
        "open": 683.48,
        "high": 691.8,
        "low": 683.3,
        "close": 690.96,
        "quote_volume": 12571276.14497,
        "trades": 100240
      },
      {
        "open_time_utc": "2026-11-09T16:00+00:00",
        "open": 690.97,
        "high": 690.98,
        "low": 684.8,
        "close": 688.17,
        "quote_volume": 8557884.85898,
        "trades": 72336
      },
      {
        "open_time_utc": "2026-11-09T20:00+00:00",
        "open": 688.17,
        "high": 691.5,
        "low": 687.38,
        "close": 691.44,
        "quote_volume": 15103229.00267,
        "trades": 40042
      },
      {
        "open_time_utc": "2026-11-10T00:00+00:00",
        "open": 691.43,
        "high": 692.64,
        "low": 687.5,
        "close": 689.16,
        "quote_volume": 9007564.26995,
        "trades": 132862
      },
      {
        "open_time_utc": "2026-11-10T04:00+00:00",
        "open": 689.17,
        "high": 692.5,
        "low": 688.9,
        "close": 691.09,
        "quote_volume": 10263401.20669,
        "trades": 60880
      },
      {
        "open_time_utc": "2026-11-10T08:00+00:00",
        "open": 691.1,
        "high": 691.37,
        "low": 687.0,
        "close": 688.7,
        "quote_volume": 12338014.69169,
        "trades": 87004
      },
      {
        "open_time_utc": "2026-11-10T12:00+00:00",
        "open": 688.7,
        "high": 691.4,
        "low": 674.74,
        "close": 677.01,
        "quote_volume": 24259566.14108,
        "trades": 172993
      },
      {
        "open_time_utc": "2026-11-10T16:00+00:00",
        "open": 677.01,
        "high": 679.74,
        "low": 670.06,
        "close": 675.21,
        "quote_volume": 15423774.0197,
        "trades": 107248
      },
      {
        "open_time_utc": "2026-11-10T20:00+00:00",
        "open": 675.22,
        "high": 681.01,
        "low": 673.41,
        "close": 680.58,
        "quote_volume": 7433906.70484,
        "trades": 49388
      },
      {
        "open_time_utc": "2026-11-11T00:00+00:00",
        "open": 680.59,
        "high": 684.64,
        "low": 678.0,
        "close": 683.11,
        "quote_volume": 7511497.47256,
        "trades": 76951
      },
      {
        "open_time_utc": "2026-11-11T04:00+00:00",
        "open": 683.11,
        "high": 684.31,
        "low": 676.77,
        "close": 681.77,
        "quote_volume": 10061006.74002,
        "trades": 84213
      },
      {
        "open_time_utc": "2026-11-11T08:00+00:00",
        "open": 681.77,
        "high": 683.51,
        "low": 678.51,
        "close": 681.46,
        "quote_volume": 7285687.71128,
        "trades": 88737
      },
      {
        "open_time_utc": "2026-11-11T12:00+00:00",
        "open": 681.46,
        "high": 686.92,
        "low": 678.7,
        "close": 684.35,
        "quote_volume": 9876049.67802,
        "trades": 113617
      },
      {
        "open_time_utc": "2026-11-11T16:00+00:00",
        "open": 684.36,
        "high": 689.3,
        "low": 683.49,
        "close": 686.27,
        "quote_volume": 10983556.28075,
        "trades": 89076
      },
      {
        "open_time_utc": "2026-11-11T20:00+00:00",
        "open": 686.28,
        "high": 688.0,
        "low": 676.88,
        "close": 679.76,
        "quote_volume": 8556201.55875,
        "trades": 76776
      },
      {
        "open_time_utc": "2026-11-12T00:00+00:00",
        "open": 679.76,
        "high": 682.76,
        "low": 677.21,
        "close": 678.54,
        "quote_volume": 6078009.30117,
        "trades": 71316
      },
      {
        "open_time_utc": "2026-11-12T04:00+00:00",
        "open": 678.54,
        "high": 679.03,
        "low": 670.97,
        "close": 674.19,
        "quote_volume": 7940808.57269,
        "trades": 80096
      },
      {
        "open_time_utc": "2026-11-12T08:00+00:00",
        "open": 674.2,
        "high": 674.71,
        "low": 662.3,
        "close": 664.41,
        "quote_volume": 17287935.29778,
        "trades": 150383
      },
      {
        "open_time_utc": "2026-11-12T12:00+00:00",
        "open": 664.4,
        "high": 665.24,
        "low": 650.01,
        "close": 654.57,
        "quote_volume": 31290499.35019,
        "trades": 203229
      },
      {
        "open_time_utc": "2026-11-12T16:00+00:00",
        "open": 654.56,
        "high": 660.19,
        "low": 652.94,
        "close": 655.9,
        "quote_volume": 8806882.22253,
        "trades": 83931
      },
      {
        "open_time_utc": "2026-11-12T20:00+00:00",
        "open": 655.89,
        "high": 658.01,
        "low": 652.65,
        "close": 656.97,
        "quote_volume": 7124960.36044,
        "trades": 45171
      },
      {
        "open_time_utc": "2026-11-13T00:00+00:00",
        "open": 656.97,
        "high": 658.65,
        "low": 630.13,
        "close": 633.45,
        "quote_volume": 34326909.28229,
        "trades": 212582
      },
      {
        "open_time_utc": "2026-11-13T04:00+00:00",
        "open": 633.45,
        "high": 637.08,
        "low": 622.41,
        "close": 630.0,
        "quote_volume": 40657406.63331,
        "trades": 214939
      },
      {
        "open_time_utc": "2026-11-13T08:00+00:00",
        "open": 630.01,
        "high": 641.9,
        "low": 627.39,
        "close": 639.3,
        "quote_volume": 13518016.47905,
        "trades": 90527
      },
      {
        "open_time_utc": "2026-11-13T12:00+00:00",
        "open": 639.3,
        "high": 649.8,
        "low": 628.69,
        "close": 634.04,
        "quote_volume": 25226918.26968,
        "trades": 156734
      },
      {
        "open_time_utc": "2026-11-13T16:00+00:00",
        "open": 634.05,
        "high": 639.2,
        "low": 629.22,
        "close": 638.62,
        "quote_volume": 7863812.89955,
        "trades": 113212
      },
      {
        "open_time_utc": "2026-11-13T20:00+00:00",
        "open": 638.62,
        "high": 639.29,
        "low": 627.01,
        "close": 630.31,
        "quote_volume": 9872150.7957,
        "trades": 69703
      },
      {
        "open_time_utc": "2026-11-14T00:00+00:00",
        "open": 630.31,
        "high": 632.47,
        "low": 615.0,
        "close": 615.9,
        "quote_volume": 25383640.60671,
        "trades": 181668
      },
      {
        "open_time_utc": "2026-11-14T04:00+00:00",
        "open": 615.91,
        "high": 622.19,
        "low": 612.65,
        "close": 615.95,
        "quote_volume": 13030405.9881,
        "trades": 151714
      },
      {
        "open_time_utc": "2026-11-14T08:00+00:00",
        "open": 615.96,
        "high": 620.84,
        "low": 613.72,
        "close": 617.2,
        "quote_volume": 9104669.87189,
        "trades": 109071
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
    "data_quality_message": "DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_OK",
        "provider_asset_id": "BNBUSDT",
        "provider_symbol": "BNBUSDT",
        "price_usd": 617.2,
        "pct_24h": -3.654,
        "volume_24h": 90268865.34544,
        "last_updated": null,
        "fetched_at_utc": "2026-11-14T12:05:55+00:00",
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
        "provider_symbol": "BNB",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-11-14T12:05:55+00:00",
        "price_diff_pct": null,
        "pct_24h_diff": null,
        "volume_note": "External provider data unavailable.",
        "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
        "blocking": false,
        "identity_status": "UNCONFIRMED",
        "issues": [
          {
            "provider": "CoinGecko",
            "code": "EXTERNAL_PROVIDER_RATE_LIMITED",
            "severity": "WARNING",
            "blocking": false,
            "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
            "context": {}
          }
        ]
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
        "fetched_at_utc": "2026-11-14T12:05:55+00:00",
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
        "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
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
