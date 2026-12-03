---
created: 2026-10-22 20:06:22 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: 5c3dde5d97a3
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-10-22 20:06:22 CST
- Run ID：`20261022_120503_a93f60e9`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：5c3dde5d97a3
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-10-22T12:05:07.367000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：NEUTRAL; BTC/ETH 大盘未完全确认强势，山寨币买入候选降级为观察。 BTC 7d=2.9521922881182716; ETH 7d=2.153947803105405.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- PEPEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 4 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- AIUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PRICE_DIFF_ERROR] price diff 290.50% exceeds error threshold; [EXTERNAL_24H_DIFF_WARNING] 24h change diff 18.52 points exceeds warning threshold; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- WLDUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ripple&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ENAUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethena&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- IOSTUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=iostoken&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `ZEC` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 1,244.82 - 1,254.61 | 1,094.13 | 1,560.89 | 1,716.47 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 2 | `PEPE` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 4.4269612e-06 - 4.50347e-06 | 3.98925e-06 | 5.4171467e-06 | 5.8931123e-06 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 3 | `AI` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 0.01959 - 0.01994 | 0.01832 | 0.02265 | 0.02409 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 4 | `NEAR` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 4.9483 - 4.9879 | 4.5645 | 5.7753 | 6.1789 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 5 | `WLD` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 0.53726 - 0.54794 | 0.49053 | 0.64673 | 0.69880 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `ZEC` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 0.04% | 0.05 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `PEPE` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.00% | 0.13 pts | EXTERNAL_IDENTITY_AMBIGUOUS, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 4 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `AI` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 290.50% | 18.52 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_24H_DIFF_WARNING, EXTERNAL_PRICE_DIFF_ERROR, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PRICE_DIFF_ERROR] price diff 290.50% exceeds error threshold; [EXTERNAL_24H_DIFF_WARNING] 24h change diff 18.52 points exceeds warning threshold; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `NEAR` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.14% | 0.15 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `WLD` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 0.53% | 0.10 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. ZEC `ZECUSDT`

![ZECUSDT evidence chart](charts/5c3dde5d97a3_ZECUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -2.77%，7d +15.18%，4h RSI 64.77，24h 成交额 $324.1M。
- 交易失效条件：跌破 1094.1282 或 4h 收盘重新失守关键支撑。
- 主要风险：24h 动量未确认；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/ZEC_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=ZEC)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=ZEC)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | ZECUSDT | 1,250.86 | -2.77% | $324.1M | 0.00% | 0.00 pts | 2026-10-22T12:05:48+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_OK | CONFIRMED | no | zcash | 1,251.40 | -2.71% | $1.31B | 0.04% | 0.05 pts | 2026-10-22T12:04:48.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-22T12:05:48+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1,250.86 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -2.77% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +15.18% | 判断短线趋势是否延续 |
| 4h EMA20 | 1,241.09 | 判断短期趋势支撑 |
| 4h EMA50 | 1,213.74 | 判断中期趋势支撑 |
| 1d EMA20 | 1,242.33 | 判断日线趋势 |
| 1d EMA50 | 1,190.34 | 判断日线趋势 |
| 4h RSI14 | 64.77 | 判断是否过热/过弱 |
| 4h ATR14 | 49.4279 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 1,110.79 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1,368.40 | TP/压力参考 |
| 支撑位 | 1,242.33 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `1,242.33`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `1,244.82 - 1,254.61`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1,094.13`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1,560.89`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1,716.47`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-20T20:00+00:00 | 1,209.60 | 1,280.00 | 1,203.76 | 1,257.18 | $38.9M | 103318 |
| 2026-10-21T00:00+00:00 | 1,257.17 | 1,296.45 | 1,251.18 | 1,260.60 | $38.1M | 115657 |
| 2026-10-21T04:00+00:00 | 1,260.61 | 1,277.49 | 1,250.66 | 1,271.10 | $22.6M | 83146 |
| 2026-10-21T08:00+00:00 | 1,271.15 | 1,294.79 | 1,255.42 | 1,286.32 | $24.0M | 72319 |
| 2026-10-21T12:00+00:00 | 1,286.40 | 1,350.00 | 1,283.54 | 1,341.46 | $63.5M | 200439 |
| 2026-10-21T16:00+00:00 | 1,341.46 | 1,368.40 | 1,330.45 | 1,357.03 | $65.6M | 235051 |
| 2026-10-21T20:00+00:00 | 1,356.96 | 1,361.86 | 1,305.00 | 1,315.75 | $39.2M | 121767 |
| 2026-10-22T00:00+00:00 | 1,315.67 | 1,337.85 | 1,287.75 | 1,294.89 | $37.2M | 97920 |
| 2026-10-22T04:00+00:00 | 1,294.90 | 1,299.06 | 1,256.97 | 1,279.00 | $60.8M | 299670 |
| 2026-10-22T08:00+00:00 | 1,279.00 | 1,283.13 | 1,226.00 | 1,250.86 | $57.6M | 133671 |

### 2. PEPE `PEPEUSDT`

![PEPEUSDT evidence chart](charts/5c3dde5d97a3_PEPEUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -1.97%，7d +15.13%，4h RSI 63.37，24h 成交额 $44.5M。
- 交易失效条件：跌破 3.98925e-06 或 4h 收盘重新失守关键支撑。
- 主要风险：24h 动量未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 4 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/PEPE_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=PEPE)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=PEPE)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | PEPEUSDT | 4.49e-06 | -1.97% | $44.5M | 0.00% | 0.00 pts | 2026-10-22T12:05:48+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | pepe | 4.49e-06 | -1.84% | $349.8M | 0.00% | 0.13 pts | 2026-10-22T12:04:48.000Z | EXTERNAL_IDENTITY_AMBIGUOUS | [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 4 exact matches; selected highest market-cap rank |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-22T12:05:48+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 4.49e-06 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -1.97% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +15.13% | 判断短线趋势是否延续 |
| 4h EMA20 | 4.4181249e-06 | 判断短期趋势支撑 |
| 4h EMA50 | 4.2588269e-06 | 判断中期趋势支撑 |
| 1d EMA20 | 4.1827279e-06 | 判断日线趋势 |
| 1d EMA50 | 3.9895897e-06 | 判断日线趋势 |
| 4h RSI14 | 63.37 | 判断是否过热/过弱 |
| 4h ATR14 | 1.4714286e-07 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 4.05e-06 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 4.79e-06 | TP/压力参考 |
| 支撑位 | 4.4181249e-06 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `4.4181249e-06`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `4.4269612e-06 - 4.50347e-06`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `3.98925e-06`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `5.4171467e-06`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `5.8931123e-06`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-20T20:00+00:00 | 4.62e-06 | 4.63e-06 | 4.49e-06 | 4.56e-06 | $5.8M | 16311 |
| 2026-10-21T00:00+00:00 | 4.56e-06 | 4.59e-06 | 4.46e-06 | 4.5e-06 | $3.1M | 11827 |
| 2026-10-21T04:00+00:00 | 4.51e-06 | 4.57e-06 | 4.46e-06 | 4.57e-06 | $4.7M | 12387 |
| 2026-10-21T08:00+00:00 | 4.57e-06 | 4.6e-06 | 4.52e-06 | 4.59e-06 | $4.3M | 10979 |
| 2026-10-21T12:00+00:00 | 4.58e-06 | 4.79e-06 | 4.54e-06 | 4.69e-06 | $16.1M | 34304 |
| 2026-10-21T16:00+00:00 | 4.69e-06 | 4.72e-06 | 4.62e-06 | 4.66e-06 | $5.5M | 16137 |
| 2026-10-21T20:00+00:00 | 4.67e-06 | 4.7e-06 | 4.59e-06 | 4.63e-06 | $3.3M | 8196 |
| 2026-10-22T00:00+00:00 | 4.64e-06 | 4.64e-06 | 4.49e-06 | 4.53e-06 | $5.7M | 14760 |
| 2026-10-22T04:00+00:00 | 4.53e-06 | 4.56e-06 | 4.47e-06 | 4.5e-06 | $5.4M | 15172 |
| 2026-10-22T08:00+00:00 | 4.5e-06 | 4.52e-06 | 4.38e-06 | 4.49e-06 | $8.6M | 28100 |

### 3. AI `AIUSDT`

![AIUSDT evidence chart](charts/5c3dde5d97a3_AIUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +5.18%，7d +6.95%，4h RSI 64.52，24h 成交额 $76.5M。
- 交易失效条件：跌破 0.018321 或 4h 收盘重新失守关键支撑。
- 主要风险：成交量突增，可能是事件驱动；Blocking data-quality issue detected; paper plan creation is not allowed.；数据质量状态为 BLOCKED，买入候选降级为观察。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PRICE_DIFF_ERROR] price diff 290.50% exceeds error threshold; [EXTERNAL_24H_DIFF_WARNING] 24h change diff 18.52 points exceeds warning threshold; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/AI_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AAIUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=AI)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=AI)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | AIUSDT | 0.02000 | +5.18% | $76.5M | 0.00% | 0.00 pts | 2026-10-22T12:05:48+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_ERROR | CONFIRMED | yes | artificial-inu-3 | 0.07810 | -13.34% | $4.8M | 290.50% | 18.52 pts | 2026-10-22T12:04:48.000Z | EXTERNAL_24H_DIFF_WARNING, EXTERNAL_PRICE_DIFF_ERROR | [EXTERNAL_PRICE_DIFF_ERROR] price diff 290.50% exceeds error threshold; [EXTERNAL_24H_DIFF_WARNING] 24h change diff 18.52 points exceeds warning threshold |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-22T12:05:48+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.02000 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +5.18% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +6.95% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.01927 | 判断短期趋势支撑 |
| 4h EMA50 | 0.01942 | 判断中期趋势支撑 |
| 1d EMA20 | 0.01955 | 判断日线趋势 |
| 1d EMA50 | 0.01928 | 判断日线趋势 |
| 4h RSI14 | 64.52 | 判断是否过热/过弱 |
| 4h ATR14 | 0.00055714286 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.01860 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 0.02140 | TP/压力参考 |
| 支撑位 | 0.01955 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.01955`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.01959 - 0.01994`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.01832`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `0.02265`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `0.02409`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-20T20:00+00:00 | 0.01910 | 0.01930 | 0.01900 | 0.01920 | $18,768 | 242 |
| 2026-10-21T00:00+00:00 | 0.01900 | 0.01930 | 0.01900 | 0.01910 | $17,005 | 202 |
| 2026-10-21T04:00+00:00 | 0.01910 | 0.01950 | 0.01910 | 0.01940 | $21,861 | 224 |
| 2026-10-21T08:00+00:00 | 0.01940 | 0.01950 | 0.01900 | 0.01930 | $49,425 | 404 |
| 2026-10-21T12:00+00:00 | 0.01930 | 0.01950 | 0.01910 | 0.01930 | $56,919 | 676 |
| 2026-10-21T16:00+00:00 | 0.01930 | 0.01980 | 0.01930 | 0.01940 | $50,805 | 589 |
| 2026-10-21T20:00+00:00 | 0.01940 | 0.01960 | 0.01940 | 0.01940 | $11,374 | 136 |
| 2026-10-22T00:00+00:00 | 0.01950 | 0.01960 | 0.01910 | 0.01920 | $35,380 | 385 |
| 2026-10-22T04:00+00:00 | 0.01930 | 0.01930 | 0.01890 | 0.01890 | $40,539 | 318 |
| 2026-10-22T08:00+00:00 | 0.01900 | 0.02140 | 0.01880 | 0.02000 | $76.3M | 98719 |

### 4. NEAR `NEARUSDT`

![NEARUSDT evidence chart](charts/5c3dde5d97a3_NEARUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -3.69%，7d +8.68%，4h RSI 53.86，24h 成交额 $160.1M。
- 交易失效条件：跌破 4.56449 或 4h 收盘重新失守关键支撑。
- 主要风险：24h 动量未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/NEAR_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ANEARUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=NEAR)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=NEAR)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | NEARUSDT | 4.9730 | -3.69% | $160.1M | 0.00% | 0.00 pts | 2026-10-22T12:05:48+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | near | 4.9800 | -3.54% | $881.8M | 0.14% | 0.15 pts | 2026-10-22T12:04:48.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-22T12:05:48+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 4.9730 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -3.69% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +8.68% | 判断短线趋势是否延续 |
| 4h EMA20 | 5.0511 | 判断短期趋势支撑 |
| 4h EMA50 | 5.0364 | 判断中期趋势支撑 |
| 1d EMA20 | 4.9384 | 判断日线趋势 |
| 1d EMA50 | 4.2201 | 判断日线趋势 |
| 4h RSI14 | 53.86 | 判断是否过热/过弱 |
| 4h ATR14 | 0.20493 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 4.6340 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 5.4510 | TP/压力参考 |
| 支撑位 | 4.9384 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `4.9384`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `4.9483 - 4.9879`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `4.5645`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `5.7753`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `6.1789`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-20T20:00+00:00 | 4.8650 | 4.9990 | 4.8370 | 4.9330 | $19.2M | 100089 |
| 2026-10-21T00:00+00:00 | 4.9320 | 5.0980 | 4.9080 | 5.0330 | $25.9M | 100850 |
| 2026-10-21T04:00+00:00 | 5.0330 | 5.2540 | 4.9630 | 5.2060 | $27.1M | 125712 |
| 2026-10-21T08:00+00:00 | 5.2060 | 5.2800 | 5.1170 | 5.1720 | $23.5M | 99926 |
| 2026-10-21T12:00+00:00 | 5.1710 | 5.4050 | 5.1380 | 5.3860 | $52.0M | 201628 |
| 2026-10-21T16:00+00:00 | 5.3850 | 5.4510 | 5.2300 | 5.3090 | $26.6M | 105957 |
| 2026-10-21T20:00+00:00 | 5.3090 | 5.3790 | 5.2190 | 5.2620 | $14.8M | 60680 |
| 2026-10-22T00:00+00:00 | 5.2630 | 5.3370 | 5.1020 | 5.1250 | $24.6M | 102448 |
| 2026-10-22T04:00+00:00 | 5.1250 | 5.1430 | 4.9760 | 5.0160 | $19.2M | 57322 |
| 2026-10-22T08:00+00:00 | 5.0150 | 5.0310 | 4.9110 | 4.9730 | $22.9M | 65056 |

### 5. WLD `WLDUSDT`

![WLDUSDT evidence chart](charts/5c3dde5d97a3_WLDUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -8.36%，7d +17.41%，4h RSI 50.64，24h 成交额 $56.7M。
- 交易失效条件：跌破 0.49053 或 4h 收盘重新失守关键支撑。
- 主要风险：24h 动量未确认；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/WLD_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AWLDUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=WLD)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=WLD)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | WLDUSDT | 0.54630 | -8.36% | $56.7M | 0.00% | 0.00 pts | 2026-10-22T12:05:48+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_OK | CONFIRMED | no | worldcoin-wld | 0.54340 | -8.26% | $333.9M | 0.53% | 0.10 pts | 2026-10-22T12:04:48.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-22T12:05:48+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.54630 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -8.36% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +17.41% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.55313 | 判断短期趋势支撑 |
| 4h EMA50 | 0.53618 | 判断中期趋势支撑 |
| 1d EMA20 | 0.52392 | 判断日线趋势 |
| 1d EMA50 | 0.48431 | 判断日线趋势 |
| 4h RSI14 | 50.64 | 判断是否过热/过弱 |
| 4h ATR14 | 0.02258 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.49800 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 0.59830 | TP/压力参考 |
| 支撑位 | 0.53618 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.53618`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.53726 - 0.54794`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.49053`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `0.64673`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `0.69880`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-20T20:00+00:00 | 0.58250 | 0.59610 | 0.57980 | 0.58770 | $15.6M | 92500 |
| 2026-10-21T00:00+00:00 | 0.58760 | 0.59410 | 0.57920 | 0.59160 | $13.7M | 82203 |
| 2026-10-21T04:00+00:00 | 0.59160 | 0.59830 | 0.57900 | 0.58390 | $8.1M | 46617 |
| 2026-10-21T08:00+00:00 | 0.58400 | 0.59490 | 0.57580 | 0.59410 | $9.7M | 44030 |
| 2026-10-21T12:00+00:00 | 0.59410 | 0.59680 | 0.56550 | 0.57390 | $13.7M | 69502 |
| 2026-10-21T16:00+00:00 | 0.57390 | 0.57780 | 0.56590 | 0.56950 | $4.7M | 25759 |
| 2026-10-21T20:00+00:00 | 0.56960 | 0.58490 | 0.56880 | 0.58420 | $5.8M | 50782 |
| 2026-10-22T00:00+00:00 | 0.58430 | 0.58980 | 0.56680 | 0.57190 | $12.2M | 99468 |
| 2026-10-22T04:00+00:00 | 0.57190 | 0.57530 | 0.53810 | 0.54030 | $13.0M | 69098 |
| 2026-10-22T08:00+00:00 | 0.54010 | 0.55310 | 0.53570 | 0.54630 | $7.3M | 51955 |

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
    "symbol": "ZECUSDT",
    "base_asset": "ZEC",
    "price": 1250.86,
    "score": 68.2124002680115,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 1244.81684571143,
    "entry_high": 1254.6125799999998,
    "stop_loss": 1094.12815,
    "take_profit_1": 1560.8878385671446,
    "take_profit_2": 1716.4744014228595,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": -2.768,
    "pct_3d": 9.586136809643953,
    "pct_7d": 15.18260004788301,
    "quote_volume_24h": 324128957.45807,
    "trades_24h": 1089179,
    "high_low_range_24h": 11.615008156606855,
    "rsi_1h": 21.327868852459005,
    "rsi_4h": 64.76580184572524,
    "ema20_4h": 1241.091798676056,
    "ema50_4h": 1213.7385744146986,
    "ema20_1d": 1242.3321813487325,
    "ema50_1d": 1190.3387948030224,
    "atr_4h": 49.42785714285713,
    "macd_hist_4h": 5.088594347741541,
    "volume_ratio_24h": 1.7542673089716931,
    "support_level": 1242.3321813487325,
    "recent_low_4h_18": 1110.79,
    "recent_high_4h_36": 1368.4,
    "distance_to_support_pct": 0.6864362671511248,
    "binance_trade_url": "https://www.binance.com/en/trade/ZEC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ZEC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ZEC",
    "invalidation": "跌破 1094.1282 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-16T12:00+00:00",
        "open": 1235.4,
        "high": 1237.86,
        "low": 1181.19,
        "close": 1188.49,
        "quote_volume": 39815454.95977,
        "trades": 136842
      },
      {
        "open_time_utc": "2026-10-16T16:00+00:00",
        "open": 1188.42,
        "high": 1190.29,
        "low": 1133.0,
        "close": 1146.67,
        "quote_volume": 44269044.17213,
        "trades": 140972
      },
      {
        "open_time_utc": "2026-10-16T20:00+00:00",
        "open": 1146.73,
        "high": 1153.92,
        "low": 1135.17,
        "close": 1148.83,
        "quote_volume": 14386007.16136,
        "trades": 45232
      },
      {
        "open_time_utc": "2026-10-17T00:00+00:00",
        "open": 1148.75,
        "high": 1161.44,
        "low": 1141.01,
        "close": 1156.58,
        "quote_volume": 14671874.23042,
        "trades": 59329
      },
      {
        "open_time_utc": "2026-10-17T04:00+00:00",
        "open": 1156.52,
        "high": 1174.39,
        "low": 1151.33,
        "close": 1169.27,
        "quote_volume": 9953040.17884,
        "trades": 48669
      },
      {
        "open_time_utc": "2026-10-17T08:00+00:00",
        "open": 1169.07,
        "high": 1184.95,
        "low": 1165.92,
        "close": 1173.26,
        "quote_volume": 9959884.5523,
        "trades": 31237
      },
      {
        "open_time_utc": "2026-10-17T12:00+00:00",
        "open": 1173.22,
        "high": 1178.22,
        "low": 1140.0,
        "close": 1141.99,
        "quote_volume": 27338369.54832,
        "trades": 63857
      },
      {
        "open_time_utc": "2026-10-17T16:00+00:00",
        "open": 1141.98,
        "high": 1156.23,
        "low": 1108.02,
        "close": 1154.71,
        "quote_volume": 52770012.05491,
        "trades": 131254
      },
      {
        "open_time_utc": "2026-10-17T20:00+00:00",
        "open": 1154.71,
        "high": 1163.0,
        "low": 1099.05,
        "close": 1127.34,
        "quote_volume": 29445969.05136,
        "trades": 81358
      },
      {
        "open_time_utc": "2026-10-18T00:00+00:00",
        "open": 1127.34,
        "high": 1156.78,
        "low": 1120.81,
        "close": 1152.38,
        "quote_volume": 18443115.31593,
        "trades": 57882
      },
      {
        "open_time_utc": "2026-10-18T04:00+00:00",
        "open": 1152.39,
        "high": 1153.59,
        "low": 1122.32,
        "close": 1128.04,
        "quote_volume": 23383140.47285,
        "trades": 99343
      },
      {
        "open_time_utc": "2026-10-18T08:00+00:00",
        "open": 1128.06,
        "high": 1143.56,
        "low": 1119.54,
        "close": 1130.0,
        "quote_volume": 18319841.04671,
        "trades": 63138
      },
      {
        "open_time_utc": "2026-10-18T12:00+00:00",
        "open": 1130.0,
        "high": 1135.34,
        "low": 1076.02,
        "close": 1085.66,
        "quote_volume": 34495718.57363,
        "trades": 107800
      },
      {
        "open_time_utc": "2026-10-18T16:00+00:00",
        "open": 1085.78,
        "high": 1099.51,
        "low": 1049.01,
        "close": 1056.13,
        "quote_volume": 34611615.00869,
        "trades": 95605
      },
      {
        "open_time_utc": "2026-10-18T20:00+00:00",
        "open": 1056.13,
        "high": 1136.08,
        "low": 1055.07,
        "close": 1130.78,
        "quote_volume": 29369318.17037,
        "trades": 91115
      },
      {
        "open_time_utc": "2026-10-19T00:00+00:00",
        "open": 1130.85,
        "high": 1191.76,
        "low": 1125.47,
        "close": 1174.73,
        "quote_volume": 90910569.3855,
        "trades": 286366
      },
      {
        "open_time_utc": "2026-10-19T04:00+00:00",
        "open": 1174.73,
        "high": 1176.36,
        "low": 1157.13,
        "close": 1160.08,
        "quote_volume": 18684190.09614,
        "trades": 84796
      },
      {
        "open_time_utc": "2026-10-19T08:00+00:00",
        "open": 1159.99,
        "high": 1173.99,
        "low": 1127.39,
        "close": 1138.24,
        "quote_volume": 20076333.2005,
        "trades": 64456
      },
      {
        "open_time_utc": "2026-10-19T12:00+00:00",
        "open": 1138.21,
        "high": 1152.92,
        "low": 1110.79,
        "close": 1125.82,
        "quote_volume": 33072713.35717,
        "trades": 114494
      },
      {
        "open_time_utc": "2026-10-19T16:00+00:00",
        "open": 1125.82,
        "high": 1147.59,
        "low": 1114.41,
        "close": 1123.79,
        "quote_volume": 19604434.93011,
        "trades": 73972
      },
      {
        "open_time_utc": "2026-10-19T20:00+00:00",
        "open": 1123.61,
        "high": 1171.81,
        "low": 1116.13,
        "close": 1152.25,
        "quote_volume": 16118352.46132,
        "trades": 65022
      },
      {
        "open_time_utc": "2026-10-20T00:00+00:00",
        "open": 1152.25,
        "high": 1155.2,
        "low": 1118.76,
        "close": 1149.1,
        "quote_volume": 17903341.05876,
        "trades": 89403
      },
      {
        "open_time_utc": "2026-10-20T04:00+00:00",
        "open": 1148.98,
        "high": 1157.24,
        "low": 1129.19,
        "close": 1133.86,
        "quote_volume": 16602704.01913,
        "trades": 61651
      },
      {
        "open_time_utc": "2026-10-20T08:00+00:00",
        "open": 1133.77,
        "high": 1151.92,
        "low": 1123.0,
        "close": 1137.87,
        "quote_volume": 17809569.00278,
        "trades": 60878
      },
      {
        "open_time_utc": "2026-10-20T12:00+00:00",
        "open": 1137.99,
        "high": 1234.52,
        "low": 1137.08,
        "close": 1191.73,
        "quote_volume": 74390516.60678,
        "trades": 204356
      },
      {
        "open_time_utc": "2026-10-20T16:00+00:00",
        "open": 1191.61,
        "high": 1223.69,
        "low": 1184.41,
        "close": 1209.51,
        "quote_volume": 30577590.50929,
        "trades": 88735
      },
      {
        "open_time_utc": "2026-10-20T20:00+00:00",
        "open": 1209.6,
        "high": 1280.0,
        "low": 1203.76,
        "close": 1257.18,
        "quote_volume": 38852783.48201,
        "trades": 103318
      },
      {
        "open_time_utc": "2026-10-21T00:00+00:00",
        "open": 1257.17,
        "high": 1296.45,
        "low": 1251.18,
        "close": 1260.6,
        "quote_volume": 38077929.40863,
        "trades": 115657
      },
      {
        "open_time_utc": "2026-10-21T04:00+00:00",
        "open": 1260.61,
        "high": 1277.49,
        "low": 1250.66,
        "close": 1271.1,
        "quote_volume": 22587468.80716,
        "trades": 83146
      },
      {
        "open_time_utc": "2026-10-21T08:00+00:00",
        "open": 1271.15,
        "high": 1294.79,
        "low": 1255.42,
        "close": 1286.32,
        "quote_volume": 23955573.45873,
        "trades": 72319
      },
      {
        "open_time_utc": "2026-10-21T12:00+00:00",
        "open": 1286.4,
        "high": 1350.0,
        "low": 1283.54,
        "close": 1341.46,
        "quote_volume": 63541300.74266,
        "trades": 200439
      },
      {
        "open_time_utc": "2026-10-21T16:00+00:00",
        "open": 1341.46,
        "high": 1368.4,
        "low": 1330.45,
        "close": 1357.03,
        "quote_volume": 65626660.37455,
        "trades": 235051
      },
      {
        "open_time_utc": "2026-10-21T20:00+00:00",
        "open": 1356.96,
        "high": 1361.86,
        "low": 1305.0,
        "close": 1315.75,
        "quote_volume": 39171435.32933,
        "trades": 121767
      },
      {
        "open_time_utc": "2026-10-22T00:00+00:00",
        "open": 1315.67,
        "high": 1337.85,
        "low": 1287.75,
        "close": 1294.89,
        "quote_volume": 37191978.40901,
        "trades": 97920
      },
      {
        "open_time_utc": "2026-10-22T04:00+00:00",
        "open": 1294.9,
        "high": 1299.06,
        "low": 1256.97,
        "close": 1279.0,
        "quote_volume": 60808891.61648,
        "trades": 299670
      },
      {
        "open_time_utc": "2026-10-22T08:00+00:00",
        "open": 1279.0,
        "high": 1283.13,
        "low": 1226.0,
        "close": 1250.86,
        "quote_volume": 57641093.19116,
        "trades": 133671
      }
    ],
    "risks": [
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
        "price_usd": 1250.86,
        "pct_24h": -2.768,
        "volume_24h": 324128957.45807,
        "last_updated": null,
        "fetched_at_utc": "2026-10-22T12:05:48+00:00",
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
              "row_index": 40,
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
              "row_index": 41,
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
        "price_usd": 1251.4,
        "pct_24h": -2.71407,
        "volume_24h": 1307476180.0,
        "last_updated": "2026-10-22T12:04:48.000Z",
        "fetched_at_utc": "2026-10-22T12:05:48+00:00",
        "price_diff_pct": 0.043170298834417205,
        "pct_24h_diff": 0.05392999999999981,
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
        "fetched_at_utc": "2026-10-22T12:05:48+00:00",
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
          "row_index": 40,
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
          "row_index": 41,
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
    "rank": 2,
    "symbol": "PEPEUSDT",
    "base_asset": "PEPE",
    "price": 4.49e-06,
    "score": 61.75401389625543,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 4.42696115646265e-06,
    "entry_high": 4.50347e-06,
    "stop_loss": 3.98925e-06,
    "take_profit_1": 5.417146734693973e-06,
    "take_profit_2": 5.893112312925297e-06,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": -1.965,
    "pct_3d": 7.932692307692313,
    "pct_7d": 15.128205128205142,
    "quote_volume_24h": 44486732.4162814,
    "trades_24h": 116771,
    "high_low_range_24h": 9.360730593607292,
    "rsi_1h": 24.39024390243904,
    "rsi_4h": 63.366336633663366,
    "ema20_4h": 4.418124906649351e-06,
    "ema50_4h": 4.258826940577367e-06,
    "ema20_1d": 4.182727888462683e-06,
    "ema50_1d": 3.9895896711513845e-06,
    "atr_4h": 1.4714285714285713e-07,
    "macd_hist_4h": -3.59538432106767e-09,
    "volume_ratio_24h": 1.6051835571356057,
    "support_level": 4.418124906649351e-06,
    "recent_low_4h_18": 4.05e-06,
    "recent_high_4h_36": 4.79e-06,
    "distance_to_support_pct": 1.6268234798539893,
    "binance_trade_url": "https://www.binance.com/en/trade/PEPE_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=PEPE",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=PEPE",
    "invalidation": "跌破 3.98925e-06 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-16T12:00+00:00",
        "open": 4.11e-06,
        "high": 4.12e-06,
        "low": 3.96e-06,
        "close": 3.99e-06,
        "quote_volume": 4262110.5699849,
        "trades": 17930
      },
      {
        "open_time_utc": "2026-10-16T16:00+00:00",
        "open": 3.98e-06,
        "high": 4.02e-06,
        "low": 3.92e-06,
        "close": 4.01e-06,
        "quote_volume": 2784244.48357588,
        "trades": 13415
      },
      {
        "open_time_utc": "2026-10-16T20:00+00:00",
        "open": 4e-06,
        "high": 4.06e-06,
        "low": 3.99e-06,
        "close": 4.03e-06,
        "quote_volume": 1307414.94922459,
        "trades": 5057
      },
      {
        "open_time_utc": "2026-10-17T00:00+00:00",
        "open": 4.03e-06,
        "high": 4.04e-06,
        "low": 3.99e-06,
        "close": 4.04e-06,
        "quote_volume": 869766.04417024,
        "trades": 3672
      },
      {
        "open_time_utc": "2026-10-17T04:00+00:00",
        "open": 4.04e-06,
        "high": 4.06e-06,
        "low": 3.99e-06,
        "close": 4.01e-06,
        "quote_volume": 1868001.2389423,
        "trades": 3994
      },
      {
        "open_time_utc": "2026-10-17T08:00+00:00",
        "open": 4e-06,
        "high": 4.01e-06,
        "low": 3.97e-06,
        "close": 3.97e-06,
        "quote_volume": 645664.27609562,
        "trades": 2468
      },
      {
        "open_time_utc": "2026-10-17T12:00+00:00",
        "open": 3.98e-06,
        "high": 3.98e-06,
        "low": 3.88e-06,
        "close": 3.89e-06,
        "quote_volume": 2382467.31876775,
        "trades": 8087
      },
      {
        "open_time_utc": "2026-10-17T16:00+00:00",
        "open": 3.89e-06,
        "high": 3.93e-06,
        "low": 3.85e-06,
        "close": 3.93e-06,
        "quote_volume": 2044998.44502655,
        "trades": 8090
      },
      {
        "open_time_utc": "2026-10-17T20:00+00:00",
        "open": 3.92e-06,
        "high": 3.94e-06,
        "low": 3.78e-06,
        "close": 3.88e-06,
        "quote_volume": 4255377.85909731,
        "trades": 21520
      },
      {
        "open_time_utc": "2026-10-18T00:00+00:00",
        "open": 3.88e-06,
        "high": 3.93e-06,
        "low": 3.85e-06,
        "close": 3.92e-06,
        "quote_volume": 1771348.78105228,
        "trades": 5700
      },
      {
        "open_time_utc": "2026-10-18T04:00+00:00",
        "open": 3.92e-06,
        "high": 3.92e-06,
        "low": 3.85e-06,
        "close": 3.87e-06,
        "quote_volume": 1028955.85398854,
        "trades": 4288
      },
      {
        "open_time_utc": "2026-10-18T08:00+00:00",
        "open": 3.87e-06,
        "high": 3.92e-06,
        "low": 3.85e-06,
        "close": 3.9e-06,
        "quote_volume": 2270445.69012082,
        "trades": 4959
      },
      {
        "open_time_utc": "2026-10-18T12:00+00:00",
        "open": 3.89e-06,
        "high": 3.93e-06,
        "low": 3.81e-06,
        "close": 3.85e-06,
        "quote_volume": 4474921.19311703,
        "trades": 15334
      },
      {
        "open_time_utc": "2026-10-18T16:00+00:00",
        "open": 3.84e-06,
        "high": 3.9e-06,
        "low": 3.78e-06,
        "close": 3.79e-06,
        "quote_volume": 2968753.53090555,
        "trades": 13575
      },
      {
        "open_time_utc": "2026-10-18T20:00+00:00",
        "open": 3.79e-06,
        "high": 4.05e-06,
        "low": 3.77e-06,
        "close": 4.01e-06,
        "quote_volume": 6121301.09347022,
        "trades": 18231
      },
      {
        "open_time_utc": "2026-10-19T00:00+00:00",
        "open": 4.02e-06,
        "high": 4.09e-06,
        "low": 3.98e-06,
        "close": 4.06e-06,
        "quote_volume": 4793923.11589789,
        "trades": 15686
      },
      {
        "open_time_utc": "2026-10-19T04:00+00:00",
        "open": 4.06e-06,
        "high": 4.12e-06,
        "low": 4.01e-06,
        "close": 4.11e-06,
        "quote_volume": 4223552.37024293,
        "trades": 14363
      },
      {
        "open_time_utc": "2026-10-19T08:00+00:00",
        "open": 4.11e-06,
        "high": 4.13e-06,
        "low": 4.05e-06,
        "close": 4.09e-06,
        "quote_volume": 3672436.69453695,
        "trades": 12688
      },
      {
        "open_time_utc": "2026-10-19T12:00+00:00",
        "open": 4.09e-06,
        "high": 4.18e-06,
        "low": 4.05e-06,
        "close": 4.12e-06,
        "quote_volume": 8406782.86381727,
        "trades": 26346
      },
      {
        "open_time_utc": "2026-10-19T16:00+00:00",
        "open": 4.12e-06,
        "high": 4.15e-06,
        "low": 4.07e-06,
        "close": 4.1e-06,
        "quote_volume": 2602335.59223827,
        "trades": 11185
      },
      {
        "open_time_utc": "2026-10-19T20:00+00:00",
        "open": 4.1e-06,
        "high": 4.18e-06,
        "low": 4.09e-06,
        "close": 4.16e-06,
        "quote_volume": 2205158.1510491,
        "trades": 8938
      },
      {
        "open_time_utc": "2026-10-20T00:00+00:00",
        "open": 4.16e-06,
        "high": 4.22e-06,
        "low": 4.1e-06,
        "close": 4.22e-06,
        "quote_volume": 4370897.19228926,
        "trades": 17277
      },
      {
        "open_time_utc": "2026-10-20T04:00+00:00",
        "open": 4.21e-06,
        "high": 4.23e-06,
        "low": 4.15e-06,
        "close": 4.17e-06,
        "quote_volume": 4539295.33230868,
        "trades": 14449
      },
      {
        "open_time_utc": "2026-10-20T08:00+00:00",
        "open": 4.18e-06,
        "high": 4.23e-06,
        "low": 4.15e-06,
        "close": 4.2e-06,
        "quote_volume": 4640766.93142298,
        "trades": 14681
      },
      {
        "open_time_utc": "2026-10-20T12:00+00:00",
        "open": 4.2e-06,
        "high": 4.59e-06,
        "low": 4.18e-06,
        "close": 4.53e-06,
        "quote_volume": 26894943.35255564,
        "trades": 80063
      },
      {
        "open_time_utc": "2026-10-20T16:00+00:00",
        "open": 4.53e-06,
        "high": 4.67e-06,
        "low": 4.48e-06,
        "close": 4.62e-06,
        "quote_volume": 15450954.5991209,
        "trades": 43953
      },
      {
        "open_time_utc": "2026-10-20T20:00+00:00",
        "open": 4.62e-06,
        "high": 4.63e-06,
        "low": 4.49e-06,
        "close": 4.56e-06,
        "quote_volume": 5832197.76050749,
        "trades": 16311
      },
      {
        "open_time_utc": "2026-10-21T00:00+00:00",
        "open": 4.56e-06,
        "high": 4.59e-06,
        "low": 4.46e-06,
        "close": 4.5e-06,
        "quote_volume": 3105465.12732309,
        "trades": 11827
      },
      {
        "open_time_utc": "2026-10-21T04:00+00:00",
        "open": 4.51e-06,
        "high": 4.57e-06,
        "low": 4.46e-06,
        "close": 4.57e-06,
        "quote_volume": 4728868.70868196,
        "trades": 12387
      },
      {
        "open_time_utc": "2026-10-21T08:00+00:00",
        "open": 4.57e-06,
        "high": 4.6e-06,
        "low": 4.52e-06,
        "close": 4.59e-06,
        "quote_volume": 4284486.43651211,
        "trades": 10979
      },
      {
        "open_time_utc": "2026-10-21T12:00+00:00",
        "open": 4.58e-06,
        "high": 4.79e-06,
        "low": 4.54e-06,
        "close": 4.69e-06,
        "quote_volume": 16098900.49257872,
        "trades": 34304
      },
      {
        "open_time_utc": "2026-10-21T16:00+00:00",
        "open": 4.69e-06,
        "high": 4.72e-06,
        "low": 4.62e-06,
        "close": 4.66e-06,
        "quote_volume": 5489583.38491199,
        "trades": 16137
      },
      {
        "open_time_utc": "2026-10-21T20:00+00:00",
        "open": 4.67e-06,
        "high": 4.7e-06,
        "low": 4.59e-06,
        "close": 4.63e-06,
        "quote_volume": 3265162.03900174,
        "trades": 8196
      },
      {
        "open_time_utc": "2026-10-22T00:00+00:00",
        "open": 4.64e-06,
        "high": 4.64e-06,
        "low": 4.49e-06,
        "close": 4.53e-06,
        "quote_volume": 5656507.95646526,
        "trades": 14760
      },
      {
        "open_time_utc": "2026-10-22T04:00+00:00",
        "open": 4.53e-06,
        "high": 4.56e-06,
        "low": 4.47e-06,
        "close": 4.5e-06,
        "quote_volume": 5396623.40623588,
        "trades": 15172
      },
      {
        "open_time_utc": "2026-10-22T08:00+00:00",
        "open": 4.5e-06,
        "high": 4.52e-06,
        "low": 4.38e-06,
        "close": 4.49e-06,
        "quote_volume": 8564476.86226125,
        "trades": 28100
      }
    ],
    "risks": [
      "24h 动量未确认",
      "External validation is degraded; this candidate is not a clean data sample.",
      "Paper mode allows degraded validation; candidate is excluded from clean-data samples."
    ],
    "data_quality_status": "DATA_WARNING",
    "data_quality_message": "DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 4 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_OK",
        "provider_asset_id": "PEPEUSDT",
        "provider_symbol": "PEPEUSDT",
        "price_usd": 4.49e-06,
        "pct_24h": -1.965,
        "volume_24h": 44486732.4162814,
        "last_updated": null,
        "fetched_at_utc": "2026-10-22T12:05:48+00:00",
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
        "price_usd": 4.49e-06,
        "pct_24h": -1.83513,
        "volume_24h": 349802118.0,
        "last_updated": "2026-10-22T12:04:48.000Z",
        "fetched_at_utc": "2026-10-22T12:05:48+00:00",
        "price_diff_pct": 0.0,
        "pct_24h_diff": 0.12987000000000015,
        "volume_note": "CoinGecko total market volume; not the same venue scope as Binance quoteVolume.",
        "message": "[EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 4 exact matches; selected highest market-cap rank",
        "blocking": false,
        "identity_status": "UNCONFIRMED",
        "issues": [
          {
            "provider": "CoinGecko",
            "code": "EXTERNAL_IDENTITY_AMBIGUOUS",
            "severity": "WARNING",
            "blocking": false,
            "message": "CoinGecko symbol mapping has 4 exact matches; selected highest market-cap rank",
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
        "fetched_at_utc": "2026-10-22T12:05:48+00:00",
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
        "provider": "CoinGecko",
        "code": "EXTERNAL_IDENTITY_AMBIGUOUS",
        "severity": "WARNING",
        "blocking": false,
        "message": "CoinGecko symbol mapping has 4 exact matches; selected highest market-cap rank",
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
    "rank": 3,
    "symbol": "AIUSDT",
    "base_asset": "AI",
    "price": 0.02,
    "score": 51.31422531382002,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 0.019587111055745773,
    "entry_high": 0.019938015025694387,
    "stop_loss": 0.018320999999999997,
    "take_profit_1": 0.022645689122160247,
    "take_profit_2": 0.02408725216288033,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 5.181,
    "pct_3d": 4.712041884816753,
    "pct_7d": 6.951871657754016,
    "quote_volume_24h": 76519713.3841,
    "trades_24h": 100967,
    "high_low_range_24h": 13.829787234042534,
    "rsi_1h": 56.75675675675677,
    "rsi_4h": 64.5161290322581,
    "ema20_4h": 0.019271702612933445,
    "ema50_4h": 0.01941657310232193,
    "ema20_1d": 0.019548015025694386,
    "ema50_1d": 0.019281013035221617,
    "atr_4h": 0.0005571428571428573,
    "macd_hist_4h": 7.090747781090707e-05,
    "volume_ratio_24h": 198.60779260871985,
    "support_level": 0.019548015025694386,
    "recent_low_4h_18": 0.0186,
    "recent_high_4h_36": 0.0214,
    "distance_to_support_pct": 2.312178365483719,
    "binance_trade_url": "https://www.binance.com/en/trade/AI_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AAIUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=AI",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=AI",
    "invalidation": "跌破 0.018321 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-16T12:00+00:00",
        "open": 0.0194,
        "high": 0.0196,
        "low": 0.0192,
        "close": 0.0193,
        "quote_volume": 42706.59835,
        "trades": 447
      },
      {
        "open_time_utc": "2026-10-16T16:00+00:00",
        "open": 0.0192,
        "high": 0.0209,
        "low": 0.0191,
        "close": 0.0194,
        "quote_volume": 500616.81962,
        "trades": 3569
      },
      {
        "open_time_utc": "2026-10-16T20:00+00:00",
        "open": 0.0194,
        "high": 0.0196,
        "low": 0.0193,
        "close": 0.0194,
        "quote_volume": 47143.30012,
        "trades": 285
      },
      {
        "open_time_utc": "2026-10-17T00:00+00:00",
        "open": 0.0194,
        "high": 0.02,
        "low": 0.0194,
        "close": 0.0199,
        "quote_volume": 62506.00795,
        "trades": 532
      },
      {
        "open_time_utc": "2026-10-17T04:00+00:00",
        "open": 0.0199,
        "high": 0.0204,
        "low": 0.0195,
        "close": 0.0196,
        "quote_volume": 64201.2618,
        "trades": 642
      },
      {
        "open_time_utc": "2026-10-17T08:00+00:00",
        "open": 0.0197,
        "high": 0.0202,
        "low": 0.0196,
        "close": 0.0197,
        "quote_volume": 61679.60152,
        "trades": 696
      },
      {
        "open_time_utc": "2026-10-17T12:00+00:00",
        "open": 0.0199,
        "high": 0.0207,
        "low": 0.0196,
        "close": 0.02,
        "quote_volume": 218318.74944,
        "trades": 1653
      },
      {
        "open_time_utc": "2026-10-17T16:00+00:00",
        "open": 0.0201,
        "high": 0.0201,
        "low": 0.0195,
        "close": 0.0198,
        "quote_volume": 76775.93357,
        "trades": 644
      },
      {
        "open_time_utc": "2026-10-17T20:00+00:00",
        "open": 0.0197,
        "high": 0.0199,
        "low": 0.0189,
        "close": 0.0193,
        "quote_volume": 71126.41366,
        "trades": 789
      },
      {
        "open_time_utc": "2026-10-18T00:00+00:00",
        "open": 0.0192,
        "high": 0.0199,
        "low": 0.0192,
        "close": 0.0196,
        "quote_volume": 41411.69756,
        "trades": 489
      },
      {
        "open_time_utc": "2026-10-18T04:00+00:00",
        "open": 0.0196,
        "high": 0.0196,
        "low": 0.0192,
        "close": 0.0195,
        "quote_volume": 22702.70088,
        "trades": 367
      },
      {
        "open_time_utc": "2026-10-18T08:00+00:00",
        "open": 0.0195,
        "high": 0.0195,
        "low": 0.0192,
        "close": 0.0194,
        "quote_volume": 28242.52553,
        "trades": 296
      },
      {
        "open_time_utc": "2026-10-18T12:00+00:00",
        "open": 0.0194,
        "high": 0.0195,
        "low": 0.0189,
        "close": 0.0191,
        "quote_volume": 90429.7539,
        "trades": 503
      },
      {
        "open_time_utc": "2026-10-18T16:00+00:00",
        "open": 0.0191,
        "high": 0.0196,
        "low": 0.0189,
        "close": 0.0189,
        "quote_volume": 100897.06237,
        "trades": 706
      },
      {
        "open_time_utc": "2026-10-18T20:00+00:00",
        "open": 0.0189,
        "high": 0.0194,
        "low": 0.0188,
        "close": 0.0194,
        "quote_volume": 42150.67788,
        "trades": 449
      },
      {
        "open_time_utc": "2026-10-19T00:00+00:00",
        "open": 0.0193,
        "high": 0.0196,
        "low": 0.0192,
        "close": 0.0192,
        "quote_volume": 28215.64732,
        "trades": 482
      },
      {
        "open_time_utc": "2026-10-19T04:00+00:00",
        "open": 0.0192,
        "high": 0.0194,
        "low": 0.0189,
        "close": 0.019,
        "quote_volume": 44844.00158,
        "trades": 650
      },
      {
        "open_time_utc": "2026-10-19T08:00+00:00",
        "open": 0.019,
        "high": 0.0193,
        "low": 0.0189,
        "close": 0.0191,
        "quote_volume": 28910.8849,
        "trades": 304
      },
      {
        "open_time_utc": "2026-10-19T12:00+00:00",
        "open": 0.0191,
        "high": 0.0192,
        "low": 0.0187,
        "close": 0.0188,
        "quote_volume": 47189.04882,
        "trades": 614
      },
      {
        "open_time_utc": "2026-10-19T16:00+00:00",
        "open": 0.0188,
        "high": 0.0193,
        "low": 0.0187,
        "close": 0.0188,
        "quote_volume": 41550.00826,
        "trades": 402
      },
      {
        "open_time_utc": "2026-10-19T20:00+00:00",
        "open": 0.0189,
        "high": 0.0191,
        "low": 0.0186,
        "close": 0.0191,
        "quote_volume": 44774.89497,
        "trades": 468
      },
      {
        "open_time_utc": "2026-10-20T00:00+00:00",
        "open": 0.019,
        "high": 0.0191,
        "low": 0.0188,
        "close": 0.0191,
        "quote_volume": 28120.72709,
        "trades": 263
      },
      {
        "open_time_utc": "2026-10-20T04:00+00:00",
        "open": 0.0191,
        "high": 0.0192,
        "low": 0.0189,
        "close": 0.0189,
        "quote_volume": 14788.91272,
        "trades": 211
      },
      {
        "open_time_utc": "2026-10-20T08:00+00:00",
        "open": 0.0189,
        "high": 0.0191,
        "low": 0.0187,
        "close": 0.0187,
        "quote_volume": 31929.40239,
        "trades": 289
      },
      {
        "open_time_utc": "2026-10-20T12:00+00:00",
        "open": 0.0187,
        "high": 0.0195,
        "low": 0.0187,
        "close": 0.0191,
        "quote_volume": 57760.221,
        "trades": 617
      },
      {
        "open_time_utc": "2026-10-20T16:00+00:00",
        "open": 0.0192,
        "high": 0.0193,
        "low": 0.0191,
        "close": 0.0191,
        "quote_volume": 22020.61816,
        "trades": 247
      },
      {
        "open_time_utc": "2026-10-20T20:00+00:00",
        "open": 0.0191,
        "high": 0.0193,
        "low": 0.019,
        "close": 0.0192,
        "quote_volume": 18768.3169,
        "trades": 242
      },
      {
        "open_time_utc": "2026-10-21T00:00+00:00",
        "open": 0.019,
        "high": 0.0193,
        "low": 0.019,
        "close": 0.0191,
        "quote_volume": 17004.93331,
        "trades": 202
      },
      {
        "open_time_utc": "2026-10-21T04:00+00:00",
        "open": 0.0191,
        "high": 0.0195,
        "low": 0.0191,
        "close": 0.0194,
        "quote_volume": 21860.81976,
        "trades": 224
      },
      {
        "open_time_utc": "2026-10-21T08:00+00:00",
        "open": 0.0194,
        "high": 0.0195,
        "low": 0.019,
        "close": 0.0193,
        "quote_volume": 49425.46139,
        "trades": 404
      },
      {
        "open_time_utc": "2026-10-21T12:00+00:00",
        "open": 0.0193,
        "high": 0.0195,
        "low": 0.0191,
        "close": 0.0193,
        "quote_volume": 56919.49419,
        "trades": 676
      },
      {
        "open_time_utc": "2026-10-21T16:00+00:00",
        "open": 0.0193,
        "high": 0.0198,
        "low": 0.0193,
        "close": 0.0194,
        "quote_volume": 50805.17049,
        "trades": 589
      },
      {
        "open_time_utc": "2026-10-21T20:00+00:00",
        "open": 0.0194,
        "high": 0.0196,
        "low": 0.0194,
        "close": 0.0194,
        "quote_volume": 11374.47997,
        "trades": 136
      },
      {
        "open_time_utc": "2026-10-22T00:00+00:00",
        "open": 0.0195,
        "high": 0.0196,
        "low": 0.0191,
        "close": 0.0192,
        "quote_volume": 35379.86219,
        "trades": 385
      },
      {
        "open_time_utc": "2026-10-22T04:00+00:00",
        "open": 0.0193,
        "high": 0.0193,
        "low": 0.0189,
        "close": 0.0189,
        "quote_volume": 40538.5749,
        "trades": 318
      },
      {
        "open_time_utc": "2026-10-22T08:00+00:00",
        "open": 0.019,
        "high": 0.0214,
        "low": 0.0188,
        "close": 0.02,
        "quote_volume": 76274647.92809,
        "trades": 98719
      }
    ],
    "risks": [
      "成交量突增，可能是事件驱动",
      "Blocking data-quality issue detected; paper plan creation is not allowed.",
      "数据质量状态为 BLOCKED，买入候选降级为观察"
    ],
    "data_quality_status": "DATA_ERROR",
    "data_quality_message": "BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PRICE_DIFF_ERROR] price diff 290.50% exceeds error threshold; [EXTERNAL_24H_DIFF_WARNING] 24h change diff 18.52 points exceeds warning threshold; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_ERROR",
        "provider_asset_id": "AIUSDT",
        "provider_symbol": "AIUSDT",
        "price_usd": 0.02,
        "pct_24h": 5.181,
        "volume_24h": 76519713.3841,
        "last_updated": null,
        "fetched_at_utc": "2026-10-22T12:05:48+00:00",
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
              "symbol": "AIUSDT",
              "interval": "1d",
              "row_index": 4,
              "open_time": 1777420800000,
              "range_pct": 81.60919540229887
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "AIUSDT",
              "interval": "1d",
              "row_index": 5,
              "open_time": 1777507200000,
              "range_pct": 46.632124352331594
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "AIUSDT",
              "interval": "1d",
              "row_index": 19,
              "open_time": 1778716800000,
              "range_pct": 54.999999999999986
            }
          }
        ]
      },
      {
        "provider": "CoinGecko",
        "status": "DATA_ERROR",
        "provider_asset_id": "artificial-inu-3",
        "provider_symbol": "AI",
        "price_usd": 0.078101,
        "pct_24h": -13.33507,
        "volume_24h": 4829259.0,
        "last_updated": "2026-10-22T12:04:48.000Z",
        "fetched_at_utc": "2026-10-22T12:05:48+00:00",
        "price_diff_pct": 290.505,
        "pct_24h_diff": 18.51607,
        "volume_note": "CoinGecko total market volume; not the same venue scope as Binance quoteVolume.",
        "message": "[EXTERNAL_PRICE_DIFF_ERROR] price diff 290.50% exceeds error threshold; [EXTERNAL_24H_DIFF_WARNING] 24h change diff 18.52 points exceeds warning threshold",
        "blocking": true,
        "identity_status": "CONFIRMED",
        "issues": [
          {
            "provider": "CoinGecko",
            "code": "EXTERNAL_PRICE_DIFF_ERROR",
            "severity": "ERROR",
            "blocking": true,
            "message": "price diff 290.50% exceeds error threshold",
            "context": {
              "price_diff_pct": 290.505
            }
          },
          {
            "provider": "CoinGecko",
            "code": "EXTERNAL_24H_DIFF_WARNING",
            "severity": "WARNING",
            "blocking": true,
            "message": "24h change diff 18.52 points exceeds warning threshold",
            "context": {
              "pct_24h_diff": 18.51607
            }
          }
        ]
      },
      {
        "provider": "CoinMarketCap",
        "status": "DATA_SKIPPED",
        "provider_asset_id": null,
        "provider_symbol": "AI",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-10-22T12:05:48+00:00",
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
          "symbol": "AIUSDT",
          "interval": "1d",
          "row_index": 4,
          "open_time": 1777420800000,
          "range_pct": 81.60919540229887
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "AIUSDT",
          "interval": "1d",
          "row_index": 5,
          "open_time": 1777507200000,
          "range_pct": 46.632124352331594
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "AIUSDT",
          "interval": "1d",
          "row_index": 19,
          "open_time": 1778716800000,
          "range_pct": 54.999999999999986
        }
      },
      {
        "provider": "CoinGecko",
        "code": "EXTERNAL_PRICE_DIFF_ERROR",
        "severity": "ERROR",
        "blocking": true,
        "message": "price diff 290.50% exceeds error threshold",
        "context": {
          "price_diff_pct": 290.505
        }
      },
      {
        "provider": "CoinGecko",
        "code": "EXTERNAL_24H_DIFF_WARNING",
        "severity": "WARNING",
        "blocking": true,
        "message": "24h change diff 18.52 points exceeds warning threshold",
        "context": {
          "pct_24h_diff": 18.51607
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
    "symbol": "NEARUSDT",
    "base_asset": "NEAR",
    "price": 4.973,
    "score": 46.913292056224634,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 4.948259969023466,
    "entry_high": 4.987919,
    "stop_loss": 4.56449,
    "take_profit_1": 5.7752884535351985,
    "take_profit_2": 6.178887938046931,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": -3.694,
    "pct_3d": -0.6393606393606421,
    "pct_7d": 8.675699300699314,
    "quote_volume_24h": 160061644.3463,
    "trades_24h": 592568,
    "high_low_range_24h": 10.995723885155773,
    "rsi_1h": 18.59296482412067,
    "rsi_4h": 53.857245854361935,
    "ema20_4h": 5.0511384109302195,
    "ema50_4h": 5.0364320575416555,
    "ema20_1d": 4.93838320261823,
    "ema50_1d": 4.220109167549832,
    "atr_4h": 0.20492857142857115,
    "macd_hist_4h": 0.007388795192431748,
    "volume_ratio_24h": 1.1119237236019974,
    "support_level": 4.93838320261823,
    "recent_low_4h_18": 4.634,
    "recent_high_4h_36": 5.451,
    "distance_to_support_pct": 0.7009743059918305,
    "binance_trade_url": "https://www.binance.com/en/trade/NEAR_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ANEARUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=NEAR",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=NEAR",
    "invalidation": "跌破 4.56449 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-16T12:00+00:00",
        "open": 5.315,
        "high": 5.323,
        "low": 5.045,
        "close": 5.049,
        "quote_volume": 35817791.4781,
        "trades": 144993
      },
      {
        "open_time_utc": "2026-10-16T16:00+00:00",
        "open": 5.049,
        "high": 5.151,
        "low": 4.921,
        "close": 5.031,
        "quote_volume": 40387620.0774,
        "trades": 162901
      },
      {
        "open_time_utc": "2026-10-16T20:00+00:00",
        "open": 5.031,
        "high": 5.131,
        "low": 4.952,
        "close": 5.068,
        "quote_volume": 16553834.0291,
        "trades": 62590
      },
      {
        "open_time_utc": "2026-10-17T00:00+00:00",
        "open": 5.069,
        "high": 5.145,
        "low": 4.995,
        "close": 5.075,
        "quote_volume": 10762184.591,
        "trades": 50957
      },
      {
        "open_time_utc": "2026-10-17T04:00+00:00",
        "open": 5.074,
        "high": 5.126,
        "low": 5.039,
        "close": 5.107,
        "quote_volume": 9438649.5013,
        "trades": 39991
      },
      {
        "open_time_utc": "2026-10-17T08:00+00:00",
        "open": 5.107,
        "high": 5.198,
        "low": 5.086,
        "close": 5.12,
        "quote_volume": 12028680.6454,
        "trades": 46944
      },
      {
        "open_time_utc": "2026-10-17T12:00+00:00",
        "open": 5.12,
        "high": 5.122,
        "low": 4.878,
        "close": 4.891,
        "quote_volume": 19713299.1761,
        "trades": 75190
      },
      {
        "open_time_utc": "2026-10-17T16:00+00:00",
        "open": 4.891,
        "high": 5.001,
        "low": 4.829,
        "close": 4.981,
        "quote_volume": 14766188.1683,
        "trades": 58967
      },
      {
        "open_time_utc": "2026-10-17T20:00+00:00",
        "open": 4.982,
        "high": 5.014,
        "low": 4.764,
        "close": 4.863,
        "quote_volume": 18732404.7425,
        "trades": 84152
      },
      {
        "open_time_utc": "2026-10-18T00:00+00:00",
        "open": 4.863,
        "high": 5.063,
        "low": 4.826,
        "close": 5.042,
        "quote_volume": 19875334.5434,
        "trades": 75372
      },
      {
        "open_time_utc": "2026-10-18T04:00+00:00",
        "open": 5.043,
        "high": 5.054,
        "low": 4.919,
        "close": 4.966,
        "quote_volume": 8519975.8409,
        "trades": 41857
      },
      {
        "open_time_utc": "2026-10-18T08:00+00:00",
        "open": 4.965,
        "high": 5.023,
        "low": 4.896,
        "close": 4.929,
        "quote_volume": 9690293.9421,
        "trades": 52358
      },
      {
        "open_time_utc": "2026-10-18T12:00+00:00",
        "open": 4.93,
        "high": 4.948,
        "low": 4.678,
        "close": 4.739,
        "quote_volume": 25759493.4025,
        "trades": 91804
      },
      {
        "open_time_utc": "2026-10-18T16:00+00:00",
        "open": 4.739,
        "high": 4.834,
        "low": 4.633,
        "close": 4.647,
        "quote_volume": 18430531.0098,
        "trades": 71185
      },
      {
        "open_time_utc": "2026-10-18T20:00+00:00",
        "open": 4.647,
        "high": 5.032,
        "low": 4.621,
        "close": 5.016,
        "quote_volume": 22682694.6225,
        "trades": 88448
      },
      {
        "open_time_utc": "2026-10-19T00:00+00:00",
        "open": 5.017,
        "high": 5.095,
        "low": 4.974,
        "close": 5.028,
        "quote_volume": 20473008.2827,
        "trades": 81371
      },
      {
        "open_time_utc": "2026-10-19T04:00+00:00",
        "open": 5.029,
        "high": 5.141,
        "low": 5.013,
        "close": 5.069,
        "quote_volume": 15930897.875,
        "trades": 52680
      },
      {
        "open_time_utc": "2026-10-19T08:00+00:00",
        "open": 5.069,
        "high": 5.103,
        "low": 4.919,
        "close": 4.953,
        "quote_volume": 19734897.4277,
        "trades": 77268
      },
      {
        "open_time_utc": "2026-10-19T12:00+00:00",
        "open": 4.952,
        "high": 5.043,
        "low": 4.865,
        "close": 4.908,
        "quote_volume": 29206075.4269,
        "trades": 118928
      },
      {
        "open_time_utc": "2026-10-19T16:00+00:00",
        "open": 4.907,
        "high": 4.997,
        "low": 4.89,
        "close": 4.92,
        "quote_volume": 12527808.9577,
        "trades": 64348
      },
      {
        "open_time_utc": "2026-10-19T20:00+00:00",
        "open": 4.921,
        "high": 4.988,
        "low": 4.878,
        "close": 4.904,
        "quote_volume": 15280462.063,
        "trades": 59057
      },
      {
        "open_time_utc": "2026-10-20T00:00+00:00",
        "open": 4.903,
        "high": 4.917,
        "low": 4.786,
        "close": 4.866,
        "quote_volume": 17467228.7652,
        "trades": 75587
      },
      {
        "open_time_utc": "2026-10-20T04:00+00:00",
        "open": 4.866,
        "high": 4.877,
        "low": 4.751,
        "close": 4.781,
        "quote_volume": 16494483.4469,
        "trades": 53069
      },
      {
        "open_time_utc": "2026-10-20T08:00+00:00",
        "open": 4.781,
        "high": 4.786,
        "low": 4.634,
        "close": 4.673,
        "quote_volume": 22106587.1692,
        "trades": 61432
      },
      {
        "open_time_utc": "2026-10-20T12:00+00:00",
        "open": 4.673,
        "high": 5.097,
        "low": 4.656,
        "close": 4.851,
        "quote_volume": 71123729.7761,
        "trades": 247787
      },
      {
        "open_time_utc": "2026-10-20T16:00+00:00",
        "open": 4.85,
        "high": 4.981,
        "low": 4.807,
        "close": 4.864,
        "quote_volume": 26914771.8548,
        "trades": 105662
      },
      {
        "open_time_utc": "2026-10-20T20:00+00:00",
        "open": 4.865,
        "high": 4.999,
        "low": 4.837,
        "close": 4.933,
        "quote_volume": 19166582.0248,
        "trades": 100089
      },
      {
        "open_time_utc": "2026-10-21T00:00+00:00",
        "open": 4.932,
        "high": 5.098,
        "low": 4.908,
        "close": 5.033,
        "quote_volume": 25915958.3838,
        "trades": 100850
      },
      {
        "open_time_utc": "2026-10-21T04:00+00:00",
        "open": 5.033,
        "high": 5.254,
        "low": 4.963,
        "close": 5.206,
        "quote_volume": 27126430.8159,
        "trades": 125712
      },
      {
        "open_time_utc": "2026-10-21T08:00+00:00",
        "open": 5.206,
        "high": 5.28,
        "low": 5.117,
        "close": 5.172,
        "quote_volume": 23474141.9135,
        "trades": 99926
      },
      {
        "open_time_utc": "2026-10-21T12:00+00:00",
        "open": 5.171,
        "high": 5.405,
        "low": 5.138,
        "close": 5.386,
        "quote_volume": 51954748.5583,
        "trades": 201628
      },
      {
        "open_time_utc": "2026-10-21T16:00+00:00",
        "open": 5.385,
        "high": 5.451,
        "low": 5.23,
        "close": 5.309,
        "quote_volume": 26646184.535,
        "trades": 105957
      },
      {
        "open_time_utc": "2026-10-21T20:00+00:00",
        "open": 5.309,
        "high": 5.379,
        "low": 5.219,
        "close": 5.262,
        "quote_volume": 14814993.2714,
        "trades": 60680
      },
      {
        "open_time_utc": "2026-10-22T00:00+00:00",
        "open": 5.263,
        "high": 5.337,
        "low": 5.102,
        "close": 5.125,
        "quote_volume": 24550221.2463,
        "trades": 102448
      },
      {
        "open_time_utc": "2026-10-22T04:00+00:00",
        "open": 5.125,
        "high": 5.143,
        "low": 4.976,
        "close": 5.016,
        "quote_volume": 19206591.0703,
        "trades": 57322
      },
      {
        "open_time_utc": "2026-10-22T08:00+00:00",
        "open": 5.015,
        "high": 5.031,
        "low": 4.911,
        "close": 4.973,
        "quote_volume": 22869854.7442,
        "trades": 65056
      }
    ],
    "risks": [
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
        "price_usd": 4.973,
        "pct_24h": -3.694,
        "volume_24h": 160061644.3463,
        "last_updated": null,
        "fetched_at_utc": "2026-10-22T12:05:48+00:00",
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
        "price_usd": 4.98,
        "pct_24h": -3.53977,
        "volume_24h": 881756623.0,
        "last_updated": "2026-10-22T12:04:48.000Z",
        "fetched_at_utc": "2026-10-22T12:05:48+00:00",
        "price_diff_pct": 0.1407601045646604,
        "pct_24h_diff": 0.1542300000000001,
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
        "fetched_at_utc": "2026-10-22T12:05:48+00:00",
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
    "symbol": "WLDUSDT",
    "base_asset": "WLD",
    "price": 0.5463,
    "score": 46.04071249590457,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 0.5372560539698484,
    "entry_high": 0.5479388999999999,
    "stop_loss": 0.49052999999999997,
    "take_profit_1": 0.6467324309547727,
    "take_profit_2": 0.6987999079396969,
    "risk_reward_1": 2.0,
    "risk_reward_2": 2.999999999999999,
    "pct_24h": -8.36,
    "pct_3d": 7.772736239889522,
    "pct_7d": 17.408123791102526,
    "quote_volume_24h": 56701376.61305,
    "trades_24h": 366246,
    "high_low_range_24h": 11.405637483666231,
    "rsi_1h": 29.189944134078246,
    "rsi_4h": 50.64377682403434,
    "ema20_4h": 0.5531275292150366,
    "ema50_4h": 0.5361836865966552,
    "ema20_1d": 0.5239192140414665,
    "ema50_1d": 0.48431334853691654,
    "atr_4h": 0.02257857142857144,
    "macd_hist_4h": -0.003407443126987965,
    "volume_ratio_24h": 1.092219765724709,
    "support_level": 0.5361836865966552,
    "recent_low_4h_18": 0.498,
    "recent_high_4h_36": 0.5983,
    "distance_to_support_pct": 1.8867253249640337,
    "binance_trade_url": "https://www.binance.com/en/trade/WLD_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AWLDUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=WLD",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=WLD",
    "invalidation": "跌破 0.49053 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-16T12:00+00:00",
        "open": 0.539,
        "high": 0.5473,
        "low": 0.5061,
        "close": 0.5093,
        "quote_volume": 11554675.6405,
        "trades": 103957
      },
      {
        "open_time_utc": "2026-10-16T16:00+00:00",
        "open": 0.5092,
        "high": 0.5166,
        "low": 0.4929,
        "close": 0.5018,
        "quote_volume": 7263062.6443,
        "trades": 68177
      },
      {
        "open_time_utc": "2026-10-16T20:00+00:00",
        "open": 0.5018,
        "high": 0.5172,
        "low": 0.5014,
        "close": 0.5169,
        "quote_volume": 3929675.4635,
        "trades": 38158
      },
      {
        "open_time_utc": "2026-10-17T00:00+00:00",
        "open": 0.517,
        "high": 0.5371,
        "low": 0.5098,
        "close": 0.5288,
        "quote_volume": 7482326.71422,
        "trades": 46205
      },
      {
        "open_time_utc": "2026-10-17T04:00+00:00",
        "open": 0.5288,
        "high": 0.5398,
        "low": 0.5237,
        "close": 0.5256,
        "quote_volume": 4747741.27308,
        "trades": 34951
      },
      {
        "open_time_utc": "2026-10-17T08:00+00:00",
        "open": 0.5255,
        "high": 0.5267,
        "low": 0.5127,
        "close": 0.5138,
        "quote_volume": 4968873.72931,
        "trades": 29643
      },
      {
        "open_time_utc": "2026-10-17T12:00+00:00",
        "open": 0.5137,
        "high": 0.5137,
        "low": 0.4941,
        "close": 0.4959,
        "quote_volume": 7686024.77157,
        "trades": 45865
      },
      {
        "open_time_utc": "2026-10-17T16:00+00:00",
        "open": 0.4958,
        "high": 0.5052,
        "low": 0.4866,
        "close": 0.5042,
        "quote_volume": 5857442.41918,
        "trades": 35258
      },
      {
        "open_time_utc": "2026-10-17T20:00+00:00",
        "open": 0.5042,
        "high": 0.507,
        "low": 0.478,
        "close": 0.4925,
        "quote_volume": 6316339.92647,
        "trades": 53964
      },
      {
        "open_time_utc": "2026-10-18T00:00+00:00",
        "open": 0.4925,
        "high": 0.499,
        "low": 0.4881,
        "close": 0.4967,
        "quote_volume": 4549501.14892,
        "trades": 39213
      },
      {
        "open_time_utc": "2026-10-18T04:00+00:00",
        "open": 0.4967,
        "high": 0.4971,
        "low": 0.4836,
        "close": 0.4892,
        "quote_volume": 2861073.1334,
        "trades": 21218
      },
      {
        "open_time_utc": "2026-10-18T08:00+00:00",
        "open": 0.4892,
        "high": 0.5126,
        "low": 0.4877,
        "close": 0.4989,
        "quote_volume": 7089706.96419,
        "trades": 50064
      },
      {
        "open_time_utc": "2026-10-18T12:00+00:00",
        "open": 0.4989,
        "high": 0.5022,
        "low": 0.4731,
        "close": 0.4767,
        "quote_volume": 7340543.47354,
        "trades": 76601
      },
      {
        "open_time_utc": "2026-10-18T16:00+00:00",
        "open": 0.4766,
        "high": 0.4804,
        "low": 0.4598,
        "close": 0.4627,
        "quote_volume": 4854830.02218,
        "trades": 40660
      },
      {
        "open_time_utc": "2026-10-18T20:00+00:00",
        "open": 0.4627,
        "high": 0.4907,
        "low": 0.4565,
        "close": 0.4892,
        "quote_volume": 6158901.12401,
        "trades": 59274
      },
      {
        "open_time_utc": "2026-10-19T00:00+00:00",
        "open": 0.4892,
        "high": 0.4955,
        "low": 0.4828,
        "close": 0.4918,
        "quote_volume": 3341155.05946,
        "trades": 31009
      },
      {
        "open_time_utc": "2026-10-19T04:00+00:00",
        "open": 0.4917,
        "high": 0.5105,
        "low": 0.4895,
        "close": 0.5079,
        "quote_volume": 4571305.0608,
        "trades": 31356
      },
      {
        "open_time_utc": "2026-10-19T08:00+00:00",
        "open": 0.5079,
        "high": 0.5118,
        "low": 0.4945,
        "close": 0.4984,
        "quote_volume": 7049488.39877,
        "trades": 58797
      },
      {
        "open_time_utc": "2026-10-19T12:00+00:00",
        "open": 0.4983,
        "high": 0.5164,
        "low": 0.498,
        "close": 0.5067,
        "quote_volume": 11555870.65109,
        "trades": 94125
      },
      {
        "open_time_utc": "2026-10-19T16:00+00:00",
        "open": 0.5066,
        "high": 0.518,
        "low": 0.5013,
        "close": 0.5068,
        "quote_volume": 4788432.52567,
        "trades": 36888
      },
      {
        "open_time_utc": "2026-10-19T20:00+00:00",
        "open": 0.5069,
        "high": 0.5375,
        "low": 0.5069,
        "close": 0.5335,
        "quote_volume": 8220185.25582,
        "trades": 84902
      },
      {
        "open_time_utc": "2026-10-20T00:00+00:00",
        "open": 0.5334,
        "high": 0.5495,
        "low": 0.5224,
        "close": 0.5442,
        "quote_volume": 15426005.03009,
        "trades": 172915
      },
      {
        "open_time_utc": "2026-10-20T04:00+00:00",
        "open": 0.5442,
        "high": 0.5543,
        "low": 0.5343,
        "close": 0.5399,
        "quote_volume": 13187240.30578,
        "trades": 111627
      },
      {
        "open_time_utc": "2026-10-20T08:00+00:00",
        "open": 0.5398,
        "high": 0.5451,
        "low": 0.528,
        "close": 0.5436,
        "quote_volume": 10708046.01475,
        "trades": 59926
      },
      {
        "open_time_utc": "2026-10-20T12:00+00:00",
        "open": 0.5435,
        "high": 0.5858,
        "low": 0.5426,
        "close": 0.5632,
        "quote_volume": 29789484.9646,
        "trades": 223929
      },
      {
        "open_time_utc": "2026-10-20T16:00+00:00",
        "open": 0.5631,
        "high": 0.5853,
        "low": 0.556,
        "close": 0.5824,
        "quote_volume": 15939743.47104,
        "trades": 89931
      },
      {
        "open_time_utc": "2026-10-20T20:00+00:00",
        "open": 0.5825,
        "high": 0.5961,
        "low": 0.5798,
        "close": 0.5877,
        "quote_volume": 15612652.94557,
        "trades": 92500
      },
      {
        "open_time_utc": "2026-10-21T00:00+00:00",
        "open": 0.5876,
        "high": 0.5941,
        "low": 0.5792,
        "close": 0.5916,
        "quote_volume": 13693281.52588,
        "trades": 82203
      },
      {
        "open_time_utc": "2026-10-21T04:00+00:00",
        "open": 0.5916,
        "high": 0.5983,
        "low": 0.579,
        "close": 0.5839,
        "quote_volume": 8071108.52808,
        "trades": 46617
      },
      {
        "open_time_utc": "2026-10-21T08:00+00:00",
        "open": 0.584,
        "high": 0.5949,
        "low": 0.5758,
        "close": 0.5941,
        "quote_volume": 9716532.30249,
        "trades": 44030
      },
      {
        "open_time_utc": "2026-10-21T12:00+00:00",
        "open": 0.5941,
        "high": 0.5968,
        "low": 0.5655,
        "close": 0.5739,
        "quote_volume": 13667471.01931,
        "trades": 69502
      },
      {
        "open_time_utc": "2026-10-21T16:00+00:00",
        "open": 0.5739,
        "high": 0.5778,
        "low": 0.5659,
        "close": 0.5695,
        "quote_volume": 4691575.97946,
        "trades": 25759
      },
      {
        "open_time_utc": "2026-10-21T20:00+00:00",
        "open": 0.5696,
        "high": 0.5849,
        "low": 0.5688,
        "close": 0.5842,
        "quote_volume": 5848095.83853,
        "trades": 50782
      },
      {
        "open_time_utc": "2026-10-22T00:00+00:00",
        "open": 0.5843,
        "high": 0.5898,
        "low": 0.5668,
        "close": 0.5719,
        "quote_volume": 12194467.23516,
        "trades": 99468
      },
      {
        "open_time_utc": "2026-10-22T04:00+00:00",
        "open": 0.5719,
        "high": 0.5753,
        "low": 0.5381,
        "close": 0.5403,
        "quote_volume": 12962708.41491,
        "trades": 69098
      },
      {
        "open_time_utc": "2026-10-22T08:00+00:00",
        "open": 0.5401,
        "high": 0.5531,
        "low": 0.5357,
        "close": 0.5463,
        "quote_volume": 7251506.64156,
        "trades": 51955
      }
    ],
    "risks": [
      "24h 动量未确认",
      "Blocking data-quality issue detected; paper plan creation is not allowed."
    ],
    "data_quality_status": "DATA_ERROR",
    "data_quality_message": "BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_ERROR",
        "provider_asset_id": "WLDUSDT",
        "provider_symbol": "WLDUSDT",
        "price_usd": 0.5463,
        "pct_24h": -8.36,
        "volume_24h": 56701376.61305,
        "last_updated": null,
        "fetched_at_utc": "2026-10-22T12:05:48+00:00",
        "price_diff_pct": 0.0,
        "pct_24h_diff": 0.0,
        "volume_note": "Binance USDT spot 24h quoteVolume.",
        "message": "[BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.",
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
              "symbol": "WLDUSDT",
              "interval": "1d",
              "row_index": 39,
              "open_time": 1780444800000,
              "range_pct": 48.543689320388374
            }
          }
        ]
      },
      {
        "provider": "CoinGecko",
        "status": "DATA_OK",
        "provider_asset_id": "worldcoin-wld",
        "provider_symbol": "WLD",
        "price_usd": 0.543399,
        "pct_24h": -8.26073,
        "volume_24h": 333863087.0,
        "last_updated": "2026-10-22T12:04:48.000Z",
        "fetched_at_utc": "2026-10-22T12:05:48+00:00",
        "price_diff_pct": 0.5310269082921549,
        "pct_24h_diff": 0.09926999999999886,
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
        "provider_symbol": "WLD",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-10-22T12:05:48+00:00",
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
          "symbol": "WLDUSDT",
          "interval": "1d",
          "row_index": 39,
          "open_time": 1780444800000,
          "range_pct": 48.543689320388374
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
  }
]
```
