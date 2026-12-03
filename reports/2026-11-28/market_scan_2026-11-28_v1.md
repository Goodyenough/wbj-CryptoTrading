---
created: 2026-11-28 20:06:54 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: b563def6a5b7
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-11-28 20:06:54 CST
- Run ID：`20261128_120502_345aaa3f`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：b563def6a5b7
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-11-28T12:05:17.738000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=1.648117240762792; ETH 7d=2.426852485074771.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- PORTALUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- UNIUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ripple&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- USD1USDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/search?query=USD1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=zcash&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `PORTAL` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 0.01535 - 0.01543 | 0.0079687515 | 0.05591 | 0.05815 或跌破 4h 关键支撑 | 5.46-5.76 | 只观察 |
| 2 | `SOL` | `REJECT` | 趋势中，等回调入场 | 69.5820 - 70.6243 | 64.8524 | 80.6046 | 85.8554 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 3 | `UNI` | `REJECT` | 趋势中，等回调入场 | 4.5710 - 4.6792 | 4.2995 | 5.2854 | 5.6019 或跌破 4h 关键支撑 | 2.03-3.00 | 只观察 |
| 4 | `BTC` | `REJECT` | 回踩支撑/4h EMA 附近 | 57,414.98 - 57,947.14 | 56,440.87 | 64,280.10 | 66,851.31 或跌破 4h 关键支撑 | 5.32-7.39 | 只观察 |
| 5 | `NEAR` | `REJECT` | 涨幅较远，只等深回调 | 2.8406 - 2.9224 | 2.6733 | 3.2978 | 3.5060 或跌破 4h 关键支撑 | 2.00-3.00 | 只等回调 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `PORTAL` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 0.50% | 0.21 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `SOL` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.01% | 0.02 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `UNI` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.15% | 0.14 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `BTC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.02% | 0.01 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `NEAR` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.10% | 0.05 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. PORTAL `PORTALUSDT`

![PORTALUSDT evidence chart](charts/b563def6a5b7_PORTALUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -36.31%，7d +29.90%，4h RSI 52.65，24h 成交额 $92.8M。
- 交易失效条件：跌破 0.0079687515 或 4h 收盘重新失守关键支撑。
- 主要风险：24h 振幅较大，回撤风险高；成交量突增，可能是事件驱动；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/PORTAL_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3APORTALUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=PORTAL)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=PORTAL)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | PORTALUSDT | 0.01538 | -36.31% | $92.8M | 0.00% | 0.00 pts | 2026-11-28T12:06:12+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_OK | CONFIRMED | no | portal-2 | 0.01546 | -36.10% | $150.6M | 0.50% | 0.21 pts | 2026-11-28T12:05:54.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-28T12:06:12+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.01538 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -36.31% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +29.90% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.01846 | 判断短期趋势支撑 |
| 4h EMA50 | 0.01532 | 判断中期趋势支撑 |
| 1d EMA20 | 0.01503 | 判断日线趋势 |
| 1d EMA50 | 0.01436 | 判断日线趋势 |
| 4h RSI14 | 52.65 | 判断是否过热/过弱 |
| 4h ATR14 | 0.0064535714 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.01192 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 0.05619 | TP/压力参考 |
| 支撑位 | 0.01532 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.01532`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.01535 - 0.01543`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.0079687515`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `0.05591`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `0.05815`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-26T20:00+00:00 | 0.01243 | 0.01258 | 0.01241 | 0.01248 | $34,350 | 923 |
| 2026-11-27T00:00+00:00 | 0.01248 | 0.01266 | 0.01200 | 0.01255 | $76,578 | 1829 |
| 2026-11-27T04:00+00:00 | 0.01251 | 0.01254 | 0.01228 | 0.01241 | $71,470 | 1866 |
| 2026-11-27T08:00+00:00 | 0.01240 | 0.02490 | 0.01229 | 0.02426 | $12.7M | 267040 |
| 2026-11-27T12:00+00:00 | 0.02427 | 0.02795 | 0.02099 | 0.02734 | $14.7M | 240455 |
| 2026-11-27T16:00+00:00 | 0.02737 | 0.04372 | 0.02620 | 0.03833 | $28.9M | 453575 |
| 2026-11-27T20:00+00:00 | 0.03838 | 0.04271 | 0.03751 | 0.04128 | $6.8M | 96180 |
| 2026-11-28T00:00+00:00 | 0.04131 | 0.05619 | 0.01433 | 0.01630 | $34.1M | 556424 |
| 2026-11-28T04:00+00:00 | 0.01633 | 0.01768 | 0.01534 | 0.01638 | $6.0M | 86576 |
| 2026-11-28T08:00+00:00 | 0.01638 | 0.01672 | 0.01518 | 0.01538 | $2.6M | 30350 |

### 2. SOL `SOLUSDT`

![SOLUSDT evidence chart](charts/b563def6a5b7_SOLUSDT.svg)

- 入选原因：趋势中，等回调入场；24h -2.84%，7d +2.45%，4h RSI 49.29，24h 成交额 $155.1M。
- 交易失效条件：跌破 64.8524 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | SOLUSDT | 70.9500 | -2.84% | $155.1M | 0.00% | 0.00 pts | 2026-11-28T12:06:12+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | solana | 70.9600 | -2.83% | $2.27B | 0.01% | 0.02 pts | 2026-11-28T12:05:54.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-28T12:06:12+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 70.9500 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -2.84% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +2.45% | 判断短线趋势是否延续 |
| 4h EMA20 | 71.3447 | 判断短期趋势支撑 |
| 4h EMA50 | 71.7083 | 判断中期趋势支撑 |
| 1d EMA20 | 76.0986 | 判断日线趋势 |
| 1d EMA50 | 86.3331 | 判断日线趋势 |
| 4h RSI14 | 49.29 | 判断是否过热/过弱 |
| 4h ATR14 | 1.3029 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 65.8400 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 78.4800 | TP/压力参考 |
| 支撑位 | 65.8400 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `65.8400`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `69.5820 - 70.6243`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `64.8524`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `80.6046`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `85.8554`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-26T20:00+00:00 | 71.2800 | 71.8400 | 70.8400 | 71.0300 | $10.5M | 43773 |
| 2026-11-27T00:00+00:00 | 71.0300 | 73.2100 | 70.9200 | 72.7500 | $33.2M | 85429 |
| 2026-11-27T04:00+00:00 | 72.7400 | 73.5100 | 72.5100 | 73.2900 | $23.1M | 61389 |
| 2026-11-27T08:00+00:00 | 73.2900 | 73.9300 | 72.8900 | 73.1600 | $28.0M | 62221 |
| 2026-11-27T12:00+00:00 | 73.1500 | 73.5300 | 70.1200 | 72.1500 | $67.7M | 207746 |
| 2026-11-27T16:00+00:00 | 72.1400 | 72.6500 | 71.3300 | 72.0400 | $25.3M | 91706 |
| 2026-11-27T20:00+00:00 | 72.0500 | 72.1500 | 71.2600 | 71.6600 | $11.2M | 40148 |
| 2026-11-28T00:00+00:00 | 71.6500 | 72.2800 | 71.5300 | 71.7200 | $16.8M | 43141 |
| 2026-11-28T04:00+00:00 | 71.7200 | 71.8100 | 70.7600 | 71.2700 | $17.3M | 61251 |
| 2026-11-28T08:00+00:00 | 71.2600 | 71.2900 | 70.4800 | 70.9500 | $16.9M | 48521 |

### 3. UNI `UNIUSDT`

![UNIUSDT evidence chart](charts/b563def6a5b7_UNIUSDT.svg)

- 入选原因：趋势中，等回调入场；24h -3.70%，7d +5.34%，4h RSI 46.91，24h 成交额 $30.1M。
- 交易失效条件：跌破 4.299525 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/UNI_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AUNIUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=UNI)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=UNI)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | UNIUSDT | 4.7130 | -3.70% | $30.1M | 0.00% | 0.00 pts | 2026-11-28T12:06:12+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | uniswap | 4.7200 | -3.56% | $334.7M | 0.15% | 0.14 pts | 2026-11-28T12:05:54.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-28T12:06:12+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 4.7130 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -3.70% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +5.34% | 判断短线趋势是否延续 |
| 4h EMA20 | 4.7525 | 判断短期趋势支撑 |
| 4h EMA50 | 4.8389 | 判断中期趋势支撑 |
| 1d EMA20 | 5.3180 | 判断日线趋势 |
| 1d EMA50 | 6.0977 | 判断日线趋势 |
| 4h RSI14 | 46.91 | 判断是否过热/过弱 |
| 4h ATR14 | 0.13521 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 4.3650 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 5.3120 | TP/压力参考 |
| 支撑位 | 4.3650 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `4.3650`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `4.5710 - 4.6792`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `4.2995`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `5.2854`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `5.6019`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-26T20:00+00:00 | 4.6830 | 4.7350 | 4.6220 | 4.6580 | $1.4M | 7697 |
| 2026-11-27T00:00+00:00 | 4.6570 | 4.9310 | 4.6480 | 4.8420 | $8.0M | 27562 |
| 2026-11-27T04:00+00:00 | 4.8400 | 4.9180 | 4.8270 | 4.8850 | $4.0M | 15657 |
| 2026-11-27T08:00+00:00 | 4.8850 | 4.9320 | 4.8750 | 4.9050 | $3.4M | 12421 |
| 2026-11-27T12:00+00:00 | 4.9050 | 4.9310 | 4.6520 | 4.7650 | $12.9M | 42481 |
| 2026-11-27T16:00+00:00 | 4.7640 | 4.8600 | 4.7390 | 4.8460 | $4.6M | 20178 |
| 2026-11-27T20:00+00:00 | 4.8450 | 4.8570 | 4.7940 | 4.8270 | $1.8M | 7995 |
| 2026-11-28T00:00+00:00 | 4.8270 | 4.9040 | 4.7410 | 4.7670 | $3.6M | 13563 |
| 2026-11-28T04:00+00:00 | 4.7660 | 4.7760 | 4.6230 | 4.7030 | $5.6M | 26622 |
| 2026-11-28T08:00+00:00 | 4.7020 | 4.7180 | 4.6700 | 4.7130 | $1.6M | 8944 |

### 4. BTC `BTCUSDT`

![BTCUSDT evidence chart](charts/b563def6a5b7_BTCUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -3.79%，7d +0.63%，4h RSI 33.08，24h 成交额 $990.3M。
- 交易失效条件：跌破 56440.874 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/BTC_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=BTC)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=BTC)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | BTCUSDT | 59,238.30 | -3.79% | $990.3M | 0.00% | 0.00 pts | 2026-11-28T12:06:12+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | bitcoin | 59,248.00 | -3.81% | $24.82B | 0.02% | 0.01 pts | 2026-11-28T12:04:50.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-28T12:06:12+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 59,238.30 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -3.79% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +0.63% | 判断短线趋势是否延续 |
| 4h EMA20 | 60,263.82 | 判断短期趋势支撑 |
| 4h EMA50 | 61,123.24 | 判断中期趋势支撑 |
| 1d EMA20 | 64,928.67 | 判断日线趋势 |
| 1d EMA50 | 71,099.10 | 判断日线趋势 |
| 4h RSI14 | 33.08 | 判断是否过热/过弱 |
| 4h ATR14 | 923.94 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 57,300.38 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 64,603.12 | TP/压力参考 |
| 支撑位 | 57,300.38 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `57,300.38`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `57,414.98 - 57,947.14`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `56,440.87`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `64,280.10`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `66,851.31`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-26T20:00+00:00 | 60,718.59 | 61,006.00 | 60,390.65 | 60,577.18 | $65.1M | 307303 |
| 2026-11-27T00:00+00:00 | 60,577.18 | 61,881.03 | 60,472.00 | 61,411.00 | $226.7M | 1042591 |
| 2026-11-27T04:00+00:00 | 61,411.00 | 62,025.00 | 61,336.73 | 61,673.45 | $182.2M | 765586 |
| 2026-11-27T08:00+00:00 | 61,672.09 | 62,248.91 | 61,415.65 | 61,662.57 | $200.9M | 541980 |
| 2026-11-27T12:00+00:00 | 61,662.57 | 61,707.41 | 58,792.37 | 60,116.98 | $412.1M | 1512835 |
| 2026-11-27T16:00+00:00 | 60,116.97 | 60,559.62 | 59,513.30 | 59,910.33 | $165.0M | 829834 |
| 2026-11-27T20:00+00:00 | 59,910.33 | 59,925.98 | 59,580.00 | 59,923.10 | $89.5M | 314377 |
| 2026-11-28T00:00+00:00 | 59,923.10 | 60,266.01 | 59,834.38 | 60,029.20 | $78.5M | 295475 |
| 2026-11-28T04:00+00:00 | 60,029.20 | 60,088.05 | 59,188.34 | 59,832.00 | $133.0M | 632174 |
| 2026-11-28T08:00+00:00 | 59,832.00 | 59,861.78 | 59,047.96 | 59,238.30 | $114.0M | 380083 |

### 5. NEAR `NEARUSDT`

![NEARUSDT evidence chart](charts/b563def6a5b7_NEARUSDT.svg)

- 入选原因：涨幅较远，只等深回调；24h -3.92%，7d +6.75%，4h RSI 43.43，24h 成交额 $50.7M。
- 交易失效条件：跌破 2.67329 或 4h 收盘重新失守关键支撑。
- 主要风险：距离支撑偏远，不能追市价；日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/NEAR_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ANEARUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=NEAR)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=NEAR)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | NEARUSDT | 2.9870 | -3.92% | $50.7M | 0.00% | 0.00 pts | 2026-11-28T12:06:12+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | near | 2.9900 | -3.87% | $348.2M | 0.10% | 0.05 pts | 2026-11-28T12:05:54.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-28T12:06:12+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 2.9870 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -3.92% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +6.75% | 判断短线趋势是否延续 |
| 4h EMA20 | 3.0207 | 判断短期趋势支撑 |
| 4h EMA50 | 3.0370 | 判断中期趋势支撑 |
| 1d EMA20 | 3.2630 | 判断日线趋势 |
| 1d EMA50 | 3.6357 | 判断日线趋势 |
| 4h RSI14 | 43.43 | 判断是否过热/过弱 |
| 4h ATR14 | 0.08614 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 2.7140 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 3.2800 | TP/压力参考 |
| 支撑位 | 2.7140 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `2.7140`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `2.8406 - 2.9224`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `2.6733`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `3.2978`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `3.5060`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-26T20:00+00:00 | 3.0800 | 3.1090 | 3.0290 | 3.0500 | $4.2M | 24644 |
| 2026-11-27T00:00+00:00 | 3.0510 | 3.1660 | 3.0480 | 3.1060 | $7.7M | 44198 |
| 2026-11-27T04:00+00:00 | 3.1060 | 3.1410 | 3.0750 | 3.0850 | $5.9M | 28877 |
| 2026-11-27T08:00+00:00 | 3.0850 | 3.1460 | 3.0840 | 3.1200 | $7.5M | 34282 |
| 2026-11-27T12:00+00:00 | 3.1200 | 3.1340 | 2.9310 | 3.0070 | $26.5M | 109655 |
| 2026-11-27T16:00+00:00 | 3.0060 | 3.0680 | 2.9890 | 3.0560 | $6.5M | 35330 |
| 2026-11-27T20:00+00:00 | 3.0550 | 3.0670 | 3.0120 | 3.0210 | $4.3M | 24773 |
| 2026-11-28T00:00+00:00 | 3.0210 | 3.0680 | 3.0080 | 3.0590 | $4.7M | 21661 |
| 2026-11-28T04:00+00:00 | 3.0580 | 3.0720 | 2.9970 | 3.0320 | $5.5M | 31981 |
| 2026-11-28T08:00+00:00 | 3.0310 | 3.0360 | 2.9740 | 2.9870 | $3.5M | 16452 |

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
    "symbol": "PORTALUSDT",
    "base_asset": "PORTAL",
    "price": 0.01538,
    "score": 40.363205661459574,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 0.015354577267979454,
    "entry_high": 0.015426139999999998,
    "stop_loss": 0.007968751491132584,
    "take_profit_1": 0.055909049999999995,
    "take_profit_2": 0.058145411999999994,
    "risk_reward_1": 5.459557557557749,
    "risk_reward_2": 5.760888786353974,
    "pct_24h": -36.311,
    "pct_3d": 26.584362139917705,
    "pct_7d": 29.89864864864864,
    "quote_volume_24h": 92806749.466485,
    "trades_24h": 1457621,
    "high_low_range_24h": 292.1144452198185,
    "rsi_1h": 15.696698377168445,
    "rsi_4h": 52.65328074578703,
    "ema20_4h": 0.018459187802550323,
    "ema50_4h": 0.015323929409161132,
    "ema20_1d": 0.015032668681756185,
    "ema50_1d": 0.014360070048088105,
    "atr_4h": 0.0064535714285714274,
    "macd_hist_4h": 5.209594817319561e-05,
    "volume_ratio_24h": 39.40492541162614,
    "support_level": 0.015323929409161132,
    "recent_low_4h_18": 0.01192,
    "recent_high_4h_36": 0.05619,
    "distance_to_support_pct": 0.3659021739250923,
    "binance_trade_url": "https://www.binance.com/en/trade/PORTAL_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3APORTALUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=PORTAL",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=PORTAL",
    "invalidation": "跌破 0.0079687515 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-22T12:00+00:00",
        "open": 0.01142,
        "high": 0.01161,
        "low": 0.01139,
        "close": 0.01157,
        "quote_volume": 19782.883824,
        "trades": 366
      },
      {
        "open_time_utc": "2026-11-22T16:00+00:00",
        "open": 0.01158,
        "high": 0.01168,
        "low": 0.01143,
        "close": 0.01148,
        "quote_volume": 17742.15595,
        "trades": 389
      },
      {
        "open_time_utc": "2026-11-22T20:00+00:00",
        "open": 0.01148,
        "high": 0.01154,
        "low": 0.01142,
        "close": 0.0115,
        "quote_volume": 12615.22673,
        "trades": 371
      },
      {
        "open_time_utc": "2026-11-23T00:00+00:00",
        "open": 0.0115,
        "high": 0.01153,
        "low": 0.01125,
        "close": 0.01145,
        "quote_volume": 19252.511548,
        "trades": 535
      },
      {
        "open_time_utc": "2026-11-23T04:00+00:00",
        "open": 0.01145,
        "high": 0.0118,
        "low": 0.0114,
        "close": 0.01171,
        "quote_volume": 47000.295365,
        "trades": 710
      },
      {
        "open_time_utc": "2026-11-23T08:00+00:00",
        "open": 0.01171,
        "high": 0.01192,
        "low": 0.0117,
        "close": 0.01178,
        "quote_volume": 24538.527589,
        "trades": 486
      },
      {
        "open_time_utc": "2026-11-23T12:00+00:00",
        "open": 0.01177,
        "high": 0.01244,
        "low": 0.01174,
        "close": 0.01221,
        "quote_volume": 62572.115647,
        "trades": 1334
      },
      {
        "open_time_utc": "2026-11-23T16:00+00:00",
        "open": 0.01224,
        "high": 0.01227,
        "low": 0.01185,
        "close": 0.01195,
        "quote_volume": 28872.447845,
        "trades": 494
      },
      {
        "open_time_utc": "2026-11-23T20:00+00:00",
        "open": 0.01194,
        "high": 0.01194,
        "low": 0.01175,
        "close": 0.01187,
        "quote_volume": 11482.717443,
        "trades": 391
      },
      {
        "open_time_utc": "2026-11-24T00:00+00:00",
        "open": 0.01188,
        "high": 0.01195,
        "low": 0.01163,
        "close": 0.01179,
        "quote_volume": 12641.594135,
        "trades": 503
      },
      {
        "open_time_utc": "2026-11-24T04:00+00:00",
        "open": 0.01182,
        "high": 0.01229,
        "low": 0.01181,
        "close": 0.01226,
        "quote_volume": 33535.014215,
        "trades": 690
      },
      {
        "open_time_utc": "2026-11-24T08:00+00:00",
        "open": 0.01225,
        "high": 0.01227,
        "low": 0.01185,
        "close": 0.01191,
        "quote_volume": 40272.507778,
        "trades": 994
      },
      {
        "open_time_utc": "2026-11-24T12:00+00:00",
        "open": 0.01188,
        "high": 0.01206,
        "low": 0.01174,
        "close": 0.01195,
        "quote_volume": 45110.496503,
        "trades": 1259
      },
      {
        "open_time_utc": "2026-11-24T16:00+00:00",
        "open": 0.01194,
        "high": 0.01215,
        "low": 0.01174,
        "close": 0.01184,
        "quote_volume": 35095.350324,
        "trades": 895
      },
      {
        "open_time_utc": "2026-11-24T20:00+00:00",
        "open": 0.01181,
        "high": 0.01188,
        "low": 0.01175,
        "close": 0.0118,
        "quote_volume": 8929.169288,
        "trades": 317
      },
      {
        "open_time_utc": "2026-11-25T00:00+00:00",
        "open": 0.01178,
        "high": 0.01195,
        "low": 0.01174,
        "close": 0.01192,
        "quote_volume": 11213.206117,
        "trades": 386
      },
      {
        "open_time_utc": "2026-11-25T04:00+00:00",
        "open": 0.01193,
        "high": 0.01252,
        "low": 0.01189,
        "close": 0.01249,
        "quote_volume": 60524.599509,
        "trades": 1621
      },
      {
        "open_time_utc": "2026-11-25T08:00+00:00",
        "open": 0.01247,
        "high": 0.01274,
        "low": 0.01219,
        "close": 0.01223,
        "quote_volume": 327351.598721,
        "trades": 8611
      },
      {
        "open_time_utc": "2026-11-25T12:00+00:00",
        "open": 0.01225,
        "high": 0.01234,
        "low": 0.01192,
        "close": 0.0122,
        "quote_volume": 122490.336039,
        "trades": 2956
      },
      {
        "open_time_utc": "2026-11-25T16:00+00:00",
        "open": 0.01218,
        "high": 0.01246,
        "low": 0.01205,
        "close": 0.01238,
        "quote_volume": 85021.062123,
        "trades": 1469
      },
      {
        "open_time_utc": "2026-11-25T20:00+00:00",
        "open": 0.01233,
        "high": 0.01257,
        "low": 0.01233,
        "close": 0.01256,
        "quote_volume": 14052.211622,
        "trades": 426
      },
      {
        "open_time_utc": "2026-11-26T00:00+00:00",
        "open": 0.01256,
        "high": 0.01269,
        "low": 0.01237,
        "close": 0.01242,
        "quote_volume": 33948.429765,
        "trades": 748
      },
      {
        "open_time_utc": "2026-11-26T04:00+00:00",
        "open": 0.01245,
        "high": 0.0127,
        "low": 0.01244,
        "close": 0.01257,
        "quote_volume": 27829.239545,
        "trades": 813
      },
      {
        "open_time_utc": "2026-11-26T08:00+00:00",
        "open": 0.01257,
        "high": 0.0128,
        "low": 0.01251,
        "close": 0.01273,
        "quote_volume": 46367.327853,
        "trades": 1175
      },
      {
        "open_time_utc": "2026-11-26T12:00+00:00",
        "open": 0.01274,
        "high": 0.01284,
        "low": 0.01239,
        "close": 0.01251,
        "quote_volume": 51936.068192,
        "trades": 1051
      },
      {
        "open_time_utc": "2026-11-26T16:00+00:00",
        "open": 0.01252,
        "high": 0.01253,
        "low": 0.01233,
        "close": 0.01244,
        "quote_volume": 15752.038342,
        "trades": 464
      },
      {
        "open_time_utc": "2026-11-26T20:00+00:00",
        "open": 0.01243,
        "high": 0.01258,
        "low": 0.01241,
        "close": 0.01248,
        "quote_volume": 34349.841722,
        "trades": 923
      },
      {
        "open_time_utc": "2026-11-27T00:00+00:00",
        "open": 0.01248,
        "high": 0.01266,
        "low": 0.012,
        "close": 0.01255,
        "quote_volume": 76577.541047,
        "trades": 1829
      },
      {
        "open_time_utc": "2026-11-27T04:00+00:00",
        "open": 0.01251,
        "high": 0.01254,
        "low": 0.01228,
        "close": 0.01241,
        "quote_volume": 71469.982854,
        "trades": 1866
      },
      {
        "open_time_utc": "2026-11-27T08:00+00:00",
        "open": 0.0124,
        "high": 0.0249,
        "low": 0.01229,
        "close": 0.02426,
        "quote_volume": 12668105.486617,
        "trades": 267040
      },
      {
        "open_time_utc": "2026-11-27T12:00+00:00",
        "open": 0.02427,
        "high": 0.02795,
        "low": 0.02099,
        "close": 0.02734,
        "quote_volume": 14709605.113165,
        "trades": 240455
      },
      {
        "open_time_utc": "2026-11-27T16:00+00:00",
        "open": 0.02737,
        "high": 0.04372,
        "low": 0.0262,
        "close": 0.03833,
        "quote_volume": 28934155.284758,
        "trades": 453575
      },
      {
        "open_time_utc": "2026-11-27T20:00+00:00",
        "open": 0.03838,
        "high": 0.04271,
        "low": 0.03751,
        "close": 0.04128,
        "quote_volume": 6810130.254098,
        "trades": 96180
      },
      {
        "open_time_utc": "2026-11-28T00:00+00:00",
        "open": 0.04131,
        "high": 0.05619,
        "low": 0.01433,
        "close": 0.0163,
        "quote_volume": 34092312.606819,
        "trades": 556424
      },
      {
        "open_time_utc": "2026-11-28T04:00+00:00",
        "open": 0.01633,
        "high": 0.01768,
        "low": 0.01534,
        "close": 0.01638,
        "quote_volume": 5987017.103866,
        "trades": 86576
      },
      {
        "open_time_utc": "2026-11-28T08:00+00:00",
        "open": 0.01638,
        "high": 0.01672,
        "low": 0.01518,
        "close": 0.01538,
        "quote_volume": 2599467.686201,
        "trades": 30350
      }
    ],
    "risks": [
      "24h 振幅较大，回撤风险高",
      "成交量突增，可能是事件驱动",
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "24h 动量未确认",
      "Blocking data-quality issue detected; paper plan creation is not allowed."
    ],
    "data_quality_status": "DATA_ERROR",
    "data_quality_message": "BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_ERROR",
        "provider_asset_id": "PORTALUSDT",
        "provider_symbol": "PORTALUSDT",
        "price_usd": 0.01538,
        "pct_24h": -36.311,
        "volume_24h": 92806749.466485,
        "last_updated": null,
        "fetched_at_utc": "2026-11-28T12:06:12+00:00",
        "price_diff_pct": 0.0,
        "pct_24h_diff": 0.0,
        "volume_note": "Binance USDT spot 24h quoteVolume.",
        "message": "[BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.",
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
              "symbol": "PORTALUSDT",
              "interval": "1h",
              "row_index": 141,
              "open_time": 1795770000000,
              "range_pct": 45.34412955465588
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "PORTALUSDT",
              "interval": "1h",
              "row_index": 148,
              "open_time": 1795795200000,
              "range_pct": 51.793893129770986
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "PORTALUSDT",
              "interval": "1h",
              "row_index": 158,
              "open_time": 1795831200000,
              "range_pct": 204.22306442880344
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "PORTALUSDT",
              "interval": "1h",
              "row_index": 159,
              "open_time": 1795834800000,
              "range_pct": 50.24424284717375
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "PORTALUSDT",
              "interval": "4h",
              "row_index": 113,
              "open_time": 1795766400000,
              "range_pct": 102.60374288039054
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "PORTALUSDT",
              "interval": "4h",
              "row_index": 115,
              "open_time": 1795795200000,
              "range_pct": 66.8702290076336
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "PORTALUSDT",
              "interval": "4h",
              "row_index": 117,
              "open_time": 1795824000000,
              "range_pct": 292.1144452198185
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "PORTALUSDT",
              "interval": "1d",
              "row_index": 0,
              "open_time": 1780272000000,
              "range_pct": 169.37772925764193
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "PORTALUSDT",
              "interval": "1d",
              "row_index": 1,
              "open_time": 1780358400000,
              "range_pct": 58.50081477457905
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "PORTALUSDT",
              "interval": "1d",
              "row_index": 5,
              "open_time": 1780704000000,
              "range_pct": 70.9912536443149
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "PORTALUSDT",
              "interval": "1d",
              "row_index": 15,
              "open_time": 1781568000000,
              "range_pct": 59.896283491789106
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "PORTALUSDT",
              "interval": "1d",
              "row_index": 26,
              "open_time": 1782518400000,
              "range_pct": 41.80118946474087
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "PORTALUSDT",
              "interval": "1d",
              "row_index": 76,
              "open_time": 1786838400000,
              "range_pct": 83.94833948339482
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "PORTALUSDT",
              "interval": "1d",
              "row_index": 77,
              "open_time": 1786924800000,
              "range_pct": 41.7434443656981
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "PORTALUSDT",
              "interval": "1d",
              "row_index": 79,
              "open_time": 1787097600000,
              "range_pct": 42.28121927236972
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "PORTALUSDT",
              "interval": "1d",
              "row_index": 82,
              "open_time": 1787356800000,
              "range_pct": 51.39318885448916
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "PORTALUSDT",
              "interval": "1d",
              "row_index": 86,
              "open_time": 1787702400000,
              "range_pct": 54.381084840055635
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "PORTALUSDT",
              "interval": "1d",
              "row_index": 179,
              "open_time": 1795737600000,
              "range_pct": 264.33333333333337
            }
          }
        ]
      },
      {
        "provider": "CoinGecko",
        "status": "DATA_OK",
        "provider_asset_id": "portal-2",
        "provider_symbol": "PORTAL",
        "price_usd": 0.0154562,
        "pct_24h": -36.10288,
        "volume_24h": 150605795.0,
        "last_updated": "2026-11-28T12:05:54.000Z",
        "fetched_at_utc": "2026-11-28T12:06:12+00:00",
        "price_diff_pct": 0.4954486345903786,
        "pct_24h_diff": 0.20812000000000097,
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
        "provider_symbol": "PORTAL",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-11-28T12:06:12+00:00",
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
          "symbol": "PORTALUSDT",
          "interval": "1h",
          "row_index": 141,
          "open_time": 1795770000000,
          "range_pct": 45.34412955465588
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "PORTALUSDT",
          "interval": "1h",
          "row_index": 148,
          "open_time": 1795795200000,
          "range_pct": 51.793893129770986
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "PORTALUSDT",
          "interval": "1h",
          "row_index": 158,
          "open_time": 1795831200000,
          "range_pct": 204.22306442880344
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "PORTALUSDT",
          "interval": "1h",
          "row_index": 159,
          "open_time": 1795834800000,
          "range_pct": 50.24424284717375
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "PORTALUSDT",
          "interval": "4h",
          "row_index": 113,
          "open_time": 1795766400000,
          "range_pct": 102.60374288039054
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "PORTALUSDT",
          "interval": "4h",
          "row_index": 115,
          "open_time": 1795795200000,
          "range_pct": 66.8702290076336
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "PORTALUSDT",
          "interval": "4h",
          "row_index": 117,
          "open_time": 1795824000000,
          "range_pct": 292.1144452198185
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "PORTALUSDT",
          "interval": "1d",
          "row_index": 0,
          "open_time": 1780272000000,
          "range_pct": 169.37772925764193
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "PORTALUSDT",
          "interval": "1d",
          "row_index": 1,
          "open_time": 1780358400000,
          "range_pct": 58.50081477457905
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "PORTALUSDT",
          "interval": "1d",
          "row_index": 5,
          "open_time": 1780704000000,
          "range_pct": 70.9912536443149
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "PORTALUSDT",
          "interval": "1d",
          "row_index": 15,
          "open_time": 1781568000000,
          "range_pct": 59.896283491789106
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "PORTALUSDT",
          "interval": "1d",
          "row_index": 26,
          "open_time": 1782518400000,
          "range_pct": 41.80118946474087
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "PORTALUSDT",
          "interval": "1d",
          "row_index": 76,
          "open_time": 1786838400000,
          "range_pct": 83.94833948339482
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "PORTALUSDT",
          "interval": "1d",
          "row_index": 77,
          "open_time": 1786924800000,
          "range_pct": 41.7434443656981
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "PORTALUSDT",
          "interval": "1d",
          "row_index": 79,
          "open_time": 1787097600000,
          "range_pct": 42.28121927236972
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "PORTALUSDT",
          "interval": "1d",
          "row_index": 82,
          "open_time": 1787356800000,
          "range_pct": 51.39318885448916
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "PORTALUSDT",
          "interval": "1d",
          "row_index": 86,
          "open_time": 1787702400000,
          "range_pct": 54.381084840055635
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "PORTALUSDT",
          "interval": "1d",
          "row_index": 179,
          "open_time": 1795737600000,
          "range_pct": 264.33333333333337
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
    "symbol": "SOLUSDT",
    "base_asset": "SOL",
    "price": 70.95,
    "score": 16.96479106054938,
    "setup": "趋势中，等回调入场",
    "verdict": "只观察",
    "entry_low": 69.58200000000001,
    "entry_high": 70.62428571428572,
    "stop_loss": 64.8524,
    "take_profit_1": 80.6046285714286,
    "take_profit_2": 85.85537142857147,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": -2.844,
    "pct_3d": 4.491899852724601,
    "pct_7d": 2.454873646209399,
    "quote_volume_24h": 155059308.84274,
    "trades_24h": 492524,
    "high_low_range_24h": 4.863091842555622,
    "rsi_1h": 34.87654320987646,
    "rsi_4h": 49.285714285714306,
    "ema20_4h": 71.3446947966211,
    "ema50_4h": 71.70830483167845,
    "ema20_1d": 76.09858151109968,
    "ema50_1d": 86.33311819734334,
    "atr_4h": 1.3028571428571436,
    "macd_hist_4h": -0.018402850868508902,
    "volume_ratio_24h": 0.8196979948770741,
    "support_level": 65.84,
    "recent_low_4h_18": 65.84,
    "recent_high_4h_36": 78.48,
    "distance_to_support_pct": 7.76123936816524,
    "binance_trade_url": "https://www.binance.com/en/trade/SOL_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ASOLUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=SOL",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=SOL",
    "invalidation": "跌破 64.8524 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-22T12:00+00:00",
        "open": 70.65,
        "high": 71.43,
        "low": 69.78,
        "close": 70.32,
        "quote_volume": 23890115.26624,
        "trades": 98815
      },
      {
        "open_time_utc": "2026-11-22T16:00+00:00",
        "open": 70.32,
        "high": 70.75,
        "low": 70.15,
        "close": 70.32,
        "quote_volume": 13277305.26443,
        "trades": 54888
      },
      {
        "open_time_utc": "2026-11-22T20:00+00:00",
        "open": 70.32,
        "high": 70.8,
        "low": 69.91,
        "close": 70.73,
        "quote_volume": 17510322.03319,
        "trades": 74272
      },
      {
        "open_time_utc": "2026-11-23T00:00+00:00",
        "open": 70.74,
        "high": 71.79,
        "low": 69.89,
        "close": 71.39,
        "quote_volume": 28782994.7058,
        "trades": 90071
      },
      {
        "open_time_utc": "2026-11-23T04:00+00:00",
        "open": 71.39,
        "high": 72.38,
        "low": 71.17,
        "close": 72.05,
        "quote_volume": 29020385.01425,
        "trades": 84058
      },
      {
        "open_time_utc": "2026-11-23T08:00+00:00",
        "open": 72.05,
        "high": 72.85,
        "low": 71.94,
        "close": 72.53,
        "quote_volume": 23707284.20662,
        "trades": 67278
      },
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
        "price_usd": 70.95,
        "pct_24h": -2.844,
        "volume_24h": 155059308.84274,
        "last_updated": null,
        "fetched_at_utc": "2026-11-28T12:06:12+00:00",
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
        "price_usd": 70.96,
        "pct_24h": -2.82895,
        "volume_24h": 2268201456.0,
        "last_updated": "2026-11-28T12:05:54.000Z",
        "fetched_at_utc": "2026-11-28T12:06:12+00:00",
        "price_diff_pct": 0.014094432699071041,
        "pct_24h_diff": 0.015050000000000008,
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
        "fetched_at_utc": "2026-11-28T12:06:12+00:00",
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
    "symbol": "UNIUSDT",
    "base_asset": "UNI",
    "price": 4.713,
    "score": 13.037475298986138,
    "setup": "趋势中，等回调入场",
    "verdict": "只观察",
    "entry_low": 4.571025,
    "entry_high": 4.679196428571428,
    "stop_loss": 4.299525,
    "take_profit_1": 5.28544,
    "take_profit_2": 5.6018678571428575,
    "risk_reward_1": 2.028127330963977,
    "risk_reward_2": 3.0,
    "pct_24h": -3.697,
    "pct_3d": 4.663557628247839,
    "pct_7d": 5.3419758605274925,
    "quote_volume_24h": 30075535.35395,
    "trades_24h": 119902,
    "high_low_range_24h": 6.6623404715552725,
    "rsi_1h": 31.30193905817181,
    "rsi_4h": 46.91075514874141,
    "ema20_4h": 4.752495331285788,
    "ema50_4h": 4.838944814090436,
    "ema20_1d": 5.318041936000482,
    "ema50_1d": 6.097745528642544,
    "atr_4h": 0.13521428571428581,
    "macd_hist_4h": 0.0006106431305740786,
    "volume_ratio_24h": 1.2039189352877082,
    "support_level": 4.365,
    "recent_low_4h_18": 4.365,
    "recent_high_4h_36": 5.312,
    "distance_to_support_pct": 7.972508591065286,
    "binance_trade_url": "https://www.binance.com/en/trade/UNI_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AUNIUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=UNI",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=UNI",
    "invalidation": "跌破 4.299525 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-22T12:00+00:00",
        "open": 4.722,
        "high": 4.769,
        "low": 4.661,
        "close": 4.704,
        "quote_volume": 2997490.5077,
        "trades": 13345
      },
      {
        "open_time_utc": "2026-11-22T16:00+00:00",
        "open": 4.703,
        "high": 4.743,
        "low": 4.68,
        "close": 4.688,
        "quote_volume": 1322651.82136,
        "trades": 7404
      },
      {
        "open_time_utc": "2026-11-22T20:00+00:00",
        "open": 4.687,
        "high": 4.743,
        "low": 4.651,
        "close": 4.687,
        "quote_volume": 1939078.2168,
        "trades": 11162
      },
      {
        "open_time_utc": "2026-11-23T00:00+00:00",
        "open": 4.688,
        "high": 4.799,
        "low": 4.632,
        "close": 4.772,
        "quote_volume": 3061971.61165,
        "trades": 17040
      },
      {
        "open_time_utc": "2026-11-23T04:00+00:00",
        "open": 4.771,
        "high": 4.829,
        "low": 4.751,
        "close": 4.759,
        "quote_volume": 3069336.75561,
        "trades": 13031
      },
      {
        "open_time_utc": "2026-11-23T08:00+00:00",
        "open": 4.758,
        "high": 4.796,
        "low": 4.732,
        "close": 4.774,
        "quote_volume": 1798488.11225,
        "trades": 8343
      },
      {
        "open_time_utc": "2026-11-23T12:00+00:00",
        "open": 4.774,
        "high": 5.312,
        "low": 4.714,
        "close": 5.096,
        "quote_volume": 17987800.48761,
        "trades": 63391
      },
      {
        "open_time_utc": "2026-11-23T16:00+00:00",
        "open": 5.098,
        "high": 5.106,
        "low": 4.851,
        "close": 4.904,
        "quote_volume": 4968131.61226,
        "trades": 24604
      },
      {
        "open_time_utc": "2026-11-23T20:00+00:00",
        "open": 4.904,
        "high": 4.918,
        "low": 4.773,
        "close": 4.846,
        "quote_volume": 2837369.63512,
        "trades": 14599
      },
      {
        "open_time_utc": "2026-11-24T00:00+00:00",
        "open": 4.845,
        "high": 4.937,
        "low": 4.74,
        "close": 4.84,
        "quote_volume": 5285984.58326,
        "trades": 21985
      },
      {
        "open_time_utc": "2026-11-24T04:00+00:00",
        "open": 4.839,
        "high": 4.936,
        "low": 4.81,
        "close": 4.814,
        "quote_volume": 2538865.15875,
        "trades": 10971
      },
      {
        "open_time_utc": "2026-11-24T08:00+00:00",
        "open": 4.814,
        "high": 4.853,
        "low": 4.699,
        "close": 4.772,
        "quote_volume": 5047523.42287,
        "trades": 18699
      },
      {
        "open_time_utc": "2026-11-24T12:00+00:00",
        "open": 4.774,
        "high": 4.781,
        "low": 4.631,
        "close": 4.672,
        "quote_volume": 5757249.98894,
        "trades": 27204
      },
      {
        "open_time_utc": "2026-11-24T16:00+00:00",
        "open": 4.671,
        "high": 4.767,
        "low": 4.638,
        "close": 4.697,
        "quote_volume": 2084111.15227,
        "trades": 15028
      },
      {
        "open_time_utc": "2026-11-24T20:00+00:00",
        "open": 4.697,
        "high": 4.749,
        "low": 4.682,
        "close": 4.722,
        "quote_volume": 1120491.54138,
        "trades": 7114
      },
      {
        "open_time_utc": "2026-11-25T00:00+00:00",
        "open": 4.721,
        "high": 4.735,
        "low": 4.573,
        "close": 4.61,
        "quote_volume": 3949849.77369,
        "trades": 18881
      },
      {
        "open_time_utc": "2026-11-25T04:00+00:00",
        "open": 4.608,
        "high": 4.633,
        "low": 4.512,
        "close": 4.555,
        "quote_volume": 3067436.3448,
        "trades": 17928
      },
      {
        "open_time_utc": "2026-11-25T08:00+00:00",
        "open": 4.556,
        "high": 4.585,
        "low": 4.491,
        "close": 4.505,
        "quote_volume": 2390466.55516,
        "trades": 12977
      },
      {
        "open_time_utc": "2026-11-25T12:00+00:00",
        "open": 4.505,
        "high": 4.536,
        "low": 4.365,
        "close": 4.479,
        "quote_volume": 8187347.83858,
        "trades": 34746
      },
      {
        "open_time_utc": "2026-11-25T16:00+00:00",
        "open": 4.478,
        "high": 4.767,
        "low": 4.455,
        "close": 4.723,
        "quote_volume": 4917208.06062,
        "trades": 28231
      },
      {
        "open_time_utc": "2026-11-25T20:00+00:00",
        "open": 4.724,
        "high": 4.773,
        "low": 4.689,
        "close": 4.749,
        "quote_volume": 3132460.14137,
        "trades": 13278
      },
      {
        "open_time_utc": "2026-11-26T00:00+00:00",
        "open": 4.748,
        "high": 4.855,
        "low": 4.719,
        "close": 4.767,
        "quote_volume": 3450567.09614,
        "trades": 15248
      },
      {
        "open_time_utc": "2026-11-26T04:00+00:00",
        "open": 4.767,
        "high": 4.784,
        "low": 4.668,
        "close": 4.72,
        "quote_volume": 3209155.83744,
        "trades": 9586
      },
      {
        "open_time_utc": "2026-11-26T08:00+00:00",
        "open": 4.721,
        "high": 4.77,
        "low": 4.712,
        "close": 4.731,
        "quote_volume": 1328403.72687,
        "trades": 5790
      },
      {
        "open_time_utc": "2026-11-26T12:00+00:00",
        "open": 4.731,
        "high": 4.755,
        "low": 4.541,
        "close": 4.623,
        "quote_volume": 3993119.84419,
        "trades": 15736
      },
      {
        "open_time_utc": "2026-11-26T16:00+00:00",
        "open": 4.624,
        "high": 4.694,
        "low": 4.56,
        "close": 4.684,
        "quote_volume": 5486874.75867,
        "trades": 21303
      },
      {
        "open_time_utc": "2026-11-26T20:00+00:00",
        "open": 4.683,
        "high": 4.735,
        "low": 4.622,
        "close": 4.658,
        "quote_volume": 1402294.51244,
        "trades": 7697
      },
      {
        "open_time_utc": "2026-11-27T00:00+00:00",
        "open": 4.657,
        "high": 4.931,
        "low": 4.648,
        "close": 4.842,
        "quote_volume": 7997201.38451,
        "trades": 27562
      },
      {
        "open_time_utc": "2026-11-27T04:00+00:00",
        "open": 4.84,
        "high": 4.918,
        "low": 4.827,
        "close": 4.885,
        "quote_volume": 3983422.46497,
        "trades": 15657
      },
      {
        "open_time_utc": "2026-11-27T08:00+00:00",
        "open": 4.885,
        "high": 4.932,
        "low": 4.875,
        "close": 4.905,
        "quote_volume": 3376000.61685,
        "trades": 12421
      },
      {
        "open_time_utc": "2026-11-27T12:00+00:00",
        "open": 4.905,
        "high": 4.931,
        "low": 4.652,
        "close": 4.765,
        "quote_volume": 12949676.90984,
        "trades": 42481
      },
      {
        "open_time_utc": "2026-11-27T16:00+00:00",
        "open": 4.764,
        "high": 4.86,
        "low": 4.739,
        "close": 4.846,
        "quote_volume": 4573859.37117,
        "trades": 20178
      },
      {
        "open_time_utc": "2026-11-27T20:00+00:00",
        "open": 4.845,
        "high": 4.857,
        "low": 4.794,
        "close": 4.827,
        "quote_volume": 1776787.714,
        "trades": 7995
      },
      {
        "open_time_utc": "2026-11-28T00:00+00:00",
        "open": 4.827,
        "high": 4.904,
        "low": 4.741,
        "close": 4.767,
        "quote_volume": 3625446.06889,
        "trades": 13563
      },
      {
        "open_time_utc": "2026-11-28T04:00+00:00",
        "open": 4.766,
        "high": 4.776,
        "low": 4.623,
        "close": 4.703,
        "quote_volume": 5582610.44376,
        "trades": 26622
      },
      {
        "open_time_utc": "2026-11-28T08:00+00:00",
        "open": 4.702,
        "high": 4.718,
        "low": 4.67,
        "close": 4.713,
        "quote_volume": 1552481.99518,
        "trades": 8944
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
        "provider_asset_id": "UNIUSDT",
        "provider_symbol": "UNIUSDT",
        "price_usd": 4.713,
        "pct_24h": -3.697,
        "volume_24h": 30075535.35395,
        "last_updated": null,
        "fetched_at_utc": "2026-11-28T12:06:12+00:00",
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
        "provider_asset_id": "uniswap",
        "provider_symbol": "UNI",
        "price_usd": 4.72,
        "pct_24h": -3.55961,
        "volume_24h": 334734974.0,
        "last_updated": "2026-11-28T12:05:54.000Z",
        "fetched_at_utc": "2026-11-28T12:06:12+00:00",
        "price_diff_pct": 0.14852535539995063,
        "pct_24h_diff": 0.1373899999999999,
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
        "provider_symbol": "UNI",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-11-28T12:06:12+00:00",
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
    "price": 59238.3,
    "score": 8.62266652834355,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 57414.98076,
    "entry_high": 57947.136,
    "stop_loss": 56440.874299999996,
    "take_profit_1": 64280.104400000004,
    "take_profit_2": 66851.30857600001,
    "risk_reward_1": 5.321021392243615,
    "risk_reward_2": 7.394265370669781,
    "pct_24h": -3.792,
    "pct_3d": 0.832487648346647,
    "pct_7d": 0.6332739437280299,
    "quote_volume_24h": 990302387.1183691,
    "trades_24h": 3960015,
    "high_low_range_24h": 4.945709791933872,
    "rsi_1h": 34.87570813689105,
    "rsi_4h": 33.0808468795132,
    "ema20_4h": 60263.82365031622,
    "ema50_4h": 61123.23833215987,
    "ema20_1d": 64928.673914010746,
    "ema50_1d": 71099.09689360665,
    "atr_4h": 923.9371428571436,
    "macd_hist_4h": -105.7689337985635,
    "volume_ratio_24h": 0.7279007148283705,
    "support_level": 57300.38,
    "recent_low_4h_18": 57300.38,
    "recent_high_4h_36": 64603.12,
    "distance_to_support_pct": 3.382036907957686,
    "binance_trade_url": "https://www.binance.com/en/trade/BTC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BTC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BTC",
    "invalidation": "跌破 56440.874 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-22T12:00+00:00",
        "open": 61062.73,
        "high": 61669.99,
        "low": 60464.01,
        "close": 60894.91,
        "quote_volume": 233655019.5802944,
        "trades": 959874
      },
      {
        "open_time_utc": "2026-11-22T16:00+00:00",
        "open": 60894.9,
        "high": 61411.34,
        "low": 60537.43,
        "close": 60737.12,
        "quote_volume": 157475565.0634918,
        "trades": 596796
      },
      {
        "open_time_utc": "2026-11-22T20:00+00:00",
        "open": 60737.12,
        "high": 61407.99,
        "low": 60581.04,
        "close": 61271.08,
        "quote_volume": 137924661.9818667,
        "trades": 637597
      },
      {
        "open_time_utc": "2026-11-23T00:00+00:00",
        "open": 61271.09,
        "high": 61959.93,
        "low": 60386.0,
        "close": 61285.93,
        "quote_volume": 227707270.2912192,
        "trades": 1196116
      },
      {
        "open_time_utc": "2026-11-23T04:00+00:00",
        "open": 61285.93,
        "high": 61830.0,
        "low": 61060.0,
        "close": 61459.5,
        "quote_volume": 160166983.0518869,
        "trades": 891206
      },
      {
        "open_time_utc": "2026-11-23T08:00+00:00",
        "open": 61460.01,
        "high": 61941.38,
        "low": 61139.36,
        "close": 61426.01,
        "quote_volume": 153006612.108275,
        "trades": 749945
      },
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
        "provider_asset_id": "BTCUSDT",
        "provider_symbol": "BTCUSDT",
        "price_usd": 59238.3,
        "pct_24h": -3.792,
        "volume_24h": 990302387.1183691,
        "last_updated": null,
        "fetched_at_utc": "2026-11-28T12:06:12+00:00",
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
        "price_usd": 59248.0,
        "pct_24h": -3.80515,
        "volume_24h": 24823077749.0,
        "last_updated": "2026-11-28T12:04:50.000Z",
        "fetched_at_utc": "2026-11-28T12:06:12+00:00",
        "price_diff_pct": 0.01637454147063148,
        "pct_24h_diff": 0.013149999999999995,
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
        "fetched_at_utc": "2026-11-28T12:06:12+00:00",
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
    "symbol": "NEARUSDT",
    "base_asset": "NEAR",
    "price": 2.987,
    "score": 8.353780593158323,
    "setup": "涨幅较远，只等深回调",
    "verdict": "只等回调",
    "entry_low": 2.840557142857143,
    "entry_high": 2.9223928571428575,
    "stop_loss": 2.6732899999999997,
    "take_profit_1": 3.2978450000000006,
    "take_profit_2": 3.506030000000001,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": -3.92,
    "pct_3d": 6.412540078375506,
    "pct_7d": 6.754824874910659,
    "quote_volume_24h": 50716112.3648,
    "trades_24h": 238849,
    "high_low_range_24h": 6.925963834868631,
    "rsi_1h": 37.22943722943735,
    "rsi_4h": 43.43434343434345,
    "ema20_4h": 3.020717140870038,
    "ema50_4h": 3.036951792993074,
    "ema20_1d": 3.2629864981513674,
    "ema50_1d": 3.635665986793888,
    "atr_4h": 0.0861428571428571,
    "macd_hist_4h": -0.004094063112670278,
    "volume_ratio_24h": 0.6706792623292619,
    "support_level": 2.714,
    "recent_low_4h_18": 2.714,
    "recent_high_4h_36": 3.28,
    "distance_to_support_pct": 10.058953574060435,
    "binance_trade_url": "https://www.binance.com/en/trade/NEAR_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ANEARUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=NEAR",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=NEAR",
    "invalidation": "跌破 2.67329 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-22T12:00+00:00",
        "open": 2.984,
        "high": 3.06,
        "low": 2.969,
        "close": 2.998,
        "quote_volume": 16711182.2546,
        "trades": 50035
      },
      {
        "open_time_utc": "2026-11-22T16:00+00:00",
        "open": 2.997,
        "high": 3.024,
        "low": 2.982,
        "close": 2.984,
        "quote_volume": 8510509.8161,
        "trades": 23459
      },
      {
        "open_time_utc": "2026-11-22T20:00+00:00",
        "open": 2.985,
        "high": 3.011,
        "low": 2.946,
        "close": 2.986,
        "quote_volume": 8505607.3221,
        "trades": 29568
      },
      {
        "open_time_utc": "2026-11-23T00:00+00:00",
        "open": 2.987,
        "high": 3.045,
        "low": 2.938,
        "close": 3.015,
        "quote_volume": 9821403.2126,
        "trades": 30095
      },
      {
        "open_time_utc": "2026-11-23T04:00+00:00",
        "open": 3.014,
        "high": 3.05,
        "low": 2.988,
        "close": 3.017,
        "quote_volume": 11396108.3468,
        "trades": 25490
      },
      {
        "open_time_utc": "2026-11-23T08:00+00:00",
        "open": 3.017,
        "high": 3.026,
        "low": 2.976,
        "close": 3.007,
        "quote_volume": 10177244.3711,
        "trades": 27636
      },
      {
        "open_time_utc": "2026-11-23T12:00+00:00",
        "open": 3.007,
        "high": 3.28,
        "low": 2.969,
        "close": 3.142,
        "quote_volume": 44616965.4485,
        "trades": 157347
      },
      {
        "open_time_utc": "2026-11-23T16:00+00:00",
        "open": 3.142,
        "high": 3.15,
        "low": 3.011,
        "close": 3.033,
        "quote_volume": 13843578.0837,
        "trades": 51635
      },
      {
        "open_time_utc": "2026-11-23T20:00+00:00",
        "open": 3.033,
        "high": 3.044,
        "low": 2.934,
        "close": 2.988,
        "quote_volume": 7574591.4871,
        "trades": 30884
      },
      {
        "open_time_utc": "2026-11-24T00:00+00:00",
        "open": 2.987,
        "high": 3.025,
        "low": 2.882,
        "close": 2.969,
        "quote_volume": 13243739.6026,
        "trades": 51019
      },
      {
        "open_time_utc": "2026-11-24T04:00+00:00",
        "open": 2.968,
        "high": 3.059,
        "low": 2.966,
        "close": 3.006,
        "quote_volume": 8822765.3775,
        "trades": 32394
      },
      {
        "open_time_utc": "2026-11-24T08:00+00:00",
        "open": 3.006,
        "high": 3.02,
        "low": 2.891,
        "close": 2.94,
        "quote_volume": 11420260.825,
        "trades": 41685
      },
      {
        "open_time_utc": "2026-11-24T12:00+00:00",
        "open": 2.94,
        "high": 2.942,
        "low": 2.789,
        "close": 2.819,
        "quote_volume": 24843066.6325,
        "trades": 90739
      },
      {
        "open_time_utc": "2026-11-24T16:00+00:00",
        "open": 2.819,
        "high": 2.899,
        "low": 2.794,
        "close": 2.845,
        "quote_volume": 11079222.9511,
        "trades": 50122
      },
      {
        "open_time_utc": "2026-11-24T20:00+00:00",
        "open": 2.845,
        "high": 2.906,
        "low": 2.829,
        "close": 2.89,
        "quote_volume": 4574465.8987,
        "trades": 20365
      },
      {
        "open_time_utc": "2026-11-25T00:00+00:00",
        "open": 2.89,
        "high": 2.89,
        "low": 2.821,
        "close": 2.861,
        "quote_volume": 6245754.964,
        "trades": 27224
      },
      {
        "open_time_utc": "2026-11-25T04:00+00:00",
        "open": 2.86,
        "high": 2.903,
        "low": 2.808,
        "close": 2.849,
        "quote_volume": 7174282.5306,
        "trades": 31538
      },
      {
        "open_time_utc": "2026-11-25T08:00+00:00",
        "open": 2.849,
        "high": 2.882,
        "low": 2.81,
        "close": 2.815,
        "quote_volume": 6157237.6554,
        "trades": 30376
      },
      {
        "open_time_utc": "2026-11-25T12:00+00:00",
        "open": 2.815,
        "high": 2.83,
        "low": 2.715,
        "close": 2.741,
        "quote_volume": 17409884.9796,
        "trades": 75508
      },
      {
        "open_time_utc": "2026-11-25T16:00+00:00",
        "open": 2.74,
        "high": 2.951,
        "low": 2.714,
        "close": 2.92,
        "quote_volume": 13969157.2369,
        "trades": 70178
      },
      {
        "open_time_utc": "2026-11-25T20:00+00:00",
        "open": 2.92,
        "high": 3.055,
        "low": 2.917,
        "close": 3.055,
        "quote_volume": 20832294.712,
        "trades": 82555
      },
      {
        "open_time_utc": "2026-11-26T00:00+00:00",
        "open": 3.054,
        "high": 3.138,
        "low": 3.041,
        "close": 3.052,
        "quote_volume": 13776138.7193,
        "trades": 48621
      },
      {
        "open_time_utc": "2026-11-26T04:00+00:00",
        "open": 3.052,
        "high": 3.094,
        "low": 3.039,
        "close": 3.053,
        "quote_volume": 13868620.4207,
        "trades": 56391
      },
      {
        "open_time_utc": "2026-11-26T08:00+00:00",
        "open": 3.054,
        "high": 3.093,
        "low": 3.034,
        "close": 3.072,
        "quote_volume": 10809662.186,
        "trades": 26574
      },
      {
        "open_time_utc": "2026-11-26T12:00+00:00",
        "open": 3.071,
        "high": 3.116,
        "low": 2.962,
        "close": 3.064,
        "quote_volume": 18040945.2741,
        "trades": 63397
      },
      {
        "open_time_utc": "2026-11-26T16:00+00:00",
        "open": 3.063,
        "high": 3.113,
        "low": 3.035,
        "close": 3.081,
        "quote_volume": 11887190.5767,
        "trades": 53721
      },
      {
        "open_time_utc": "2026-11-26T20:00+00:00",
        "open": 3.08,
        "high": 3.109,
        "low": 3.029,
        "close": 3.05,
        "quote_volume": 4179717.8381,
        "trades": 24644
      },
      {
        "open_time_utc": "2026-11-27T00:00+00:00",
        "open": 3.051,
        "high": 3.166,
        "low": 3.048,
        "close": 3.106,
        "quote_volume": 7681168.4688,
        "trades": 44198
      },
      {
        "open_time_utc": "2026-11-27T04:00+00:00",
        "open": 3.106,
        "high": 3.141,
        "low": 3.075,
        "close": 3.085,
        "quote_volume": 5920335.0333,
        "trades": 28877
      },
      {
        "open_time_utc": "2026-11-27T08:00+00:00",
        "open": 3.085,
        "high": 3.146,
        "low": 3.084,
        "close": 3.12,
        "quote_volume": 7535644.1012,
        "trades": 34282
      },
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
      }
    ],
    "risks": [
      "距离支撑偏远，不能追市价",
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
        "price_usd": 2.987,
        "pct_24h": -3.92,
        "volume_24h": 50716112.3648,
        "last_updated": null,
        "fetched_at_utc": "2026-11-28T12:06:12+00:00",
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
        "pct_24h": -3.86575,
        "volume_24h": 348240943.0,
        "last_updated": "2026-11-28T12:05:54.000Z",
        "fetched_at_utc": "2026-11-28T12:06:12+00:00",
        "price_diff_pct": 0.10043521928356591,
        "pct_24h_diff": 0.05425000000000013,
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
        "fetched_at_utc": "2026-11-28T12:06:12+00:00",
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
