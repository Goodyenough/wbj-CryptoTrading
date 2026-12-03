---
created: 2026-10-30 20:06:20 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: 61abe625af0b
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-10-30 20:06:20 CST
- Run ID：`20261030_120502_978a4f21`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：61abe625af0b
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-10-30T12:05:05.582000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-4.205802563105154; ETH 7d=-5.692843449944318.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- PEPEUSDT validation state BLOCKED: BLOCKED: [EXTERNAL_PRICE_DIFF_WARNING] price diff 1.32% exceeds warning threshold; [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- PARTIUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- TRXUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=zcash&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ripple&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XAUTUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=tether-gold&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=solana&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- DOGEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=dogecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `PEPE` | `WAIT_PULLBACK` | 趋势中，等回调入场 | 4.8850333e-06 - 5.1916071e-06 | 4.1961e-06 | 6.7227607e-06 | 7.5649809e-06 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 2 | `PARTI` | `WATCH_ONLY` | 涨幅较远，只等深回调 | 0.04481 - 0.04879 | 0.03083 | 0.07874 | 0.09471 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 3 | `TRX` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 0.33552 - 0.33969 | 0.32269 | 0.36744 | 0.38236 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 4 | `ZEC` | `REJECT` | 趋势中，等回调入场 | 1,182.36 - 1,224.92 | 1,135.72 | 1,391.15 | 1,446.80 或跌破 4h 关键支撑 | 2.76-3.58 | 只观察 |
| 5 | `BTC` | `REJECT` | 回踩支撑/4h EMA 附近 | 76,653.11 - 77,344.58 | 75,352.61 | 81,561.15 | 84,823.59 或跌破 4h 关键支撑 | 2.77-4.75 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `PEPE` | BLOCKED (DATA_WARNING) | UNCONFIRMED | 1.32% | 1.24 pts | EXTERNAL_IDENTITY_AMBIGUOUS, EXTERNAL_PRICE_DIFF_WARNING, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [EXTERNAL_PRICE_DIFF_WARNING] price diff 1.32% exceeds warning threshold; [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `PARTI` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 0.83% | 1.25 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `TRX` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.31% | 0.44 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `ZEC` | BLOCKED (DATA_ERROR) | UNCONFIRMED | n/a | n/a | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_PROVIDER_RATE_LIMITED, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=zcash&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `BTC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | n/a | n/a | EXTERNAL_PROVIDER_RATE_LIMITED, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. PEPE `PEPEUSDT`

![PEPEUSDT evidence chart](charts/61abe625af0b_PEPEUSDT.svg)

- 入选原因：趋势中，等回调入场；24h +8.18%，7d +4.34%，4h RSI 56.12，24h 成交额 $287.5M。
- 交易失效条件：跌破 4.1961e-06 或 4h 收盘重新失守关键支撑。
- 主要风险：距离支撑偏远，不能追市价；24h 振幅较大，回撤风险高；成交量突增，可能是事件驱动；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_WARNING；身份=UNCONFIRMED；BLOCKED: [EXTERNAL_PRICE_DIFF_WARNING] price diff 1.32% exceeds warning threshold; [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/PEPE_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=PEPE)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=PEPE)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | PEPEUSDT | 5.29e-06 | +8.18% | $287.5M | 0.00% | 0.00 pts | 2026-10-30T12:05:38+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | yes | pepe | 5.22e-06 | +6.94% | $2.03B | 1.32% | 1.24 pts | 2026-10-30T12:04:51.000Z | EXTERNAL_IDENTITY_AMBIGUOUS, EXTERNAL_PRICE_DIFF_WARNING | [EXTERNAL_PRICE_DIFF_WARNING] price diff 1.32% exceeds warning threshold; [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-30T12:05:38+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 5.29e-06 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +8.18% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +4.34% | 判断短线趋势是否延续 |
| 4h EMA20 | 4.8752827e-06 | 判断短期趋势支撑 |
| 4h EMA50 | 4.6630172e-06 | 判断中期趋势支撑 |
| 1d EMA20 | 4.389486e-06 | 判断日线趋势 |
| 1d EMA50 | 4.141425e-06 | 判断日线趋势 |
| 4h RSI14 | 56.12 | 判断是否过热/过弱 |
| 4h ATR14 | 3.9357143e-07 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 4.26e-06 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 5.68e-06 | TP/压力参考 |
| 支撑位 | 4.8752827e-06 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `4.8752827e-06`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `4.8850333e-06 - 5.1916071e-06`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `4.1961e-06`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `6.7227607e-06`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `7.5649809e-06`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-28T20:00+00:00 | 4.98e-06 | 5.23e-06 | 4.94e-06 | 5.03e-06 | $24.2M | 64743 |
| 2026-10-29T00:00+00:00 | 5.02e-06 | 5.15e-06 | 4.86e-06 | 4.96e-06 | $20.2M | 49564 |
| 2026-10-29T04:00+00:00 | 4.96e-06 | 5.18e-06 | 4.9e-06 | 4.91e-06 | $18.3M | 44170 |
| 2026-10-29T08:00+00:00 | 4.91e-06 | 5.07e-06 | 4.78e-06 | 4.92e-06 | $14.3M | 41712 |
| 2026-10-29T12:00+00:00 | 4.91e-06 | 5.52e-06 | 4.83e-06 | 5.5e-06 | $49.0M | 101542 |
| 2026-10-29T16:00+00:00 | 5.5e-06 | 5.68e-06 | 5.22e-06 | 5.25e-06 | $53.1M | 130329 |
| 2026-10-29T20:00+00:00 | 5.25e-06 | 5.26e-06 | 4.4e-06 | 4.56e-06 | $72.9M | 301746 |
| 2026-10-30T00:00+00:00 | 4.55e-06 | 4.94e-06 | 4.31e-06 | 4.92e-06 | $36.4M | 167062 |
| 2026-10-30T04:00+00:00 | 4.93e-06 | 5.08e-06 | 4.83e-06 | 4.9e-06 | $25.3M | 66700 |
| 2026-10-30T08:00+00:00 | 4.9e-06 | 5.5e-06 | 4.84e-06 | 5.29e-06 | $49.9M | 119230 |

### 2. PARTI `PARTIUSDT`

![PARTIUSDT evidence chart](charts/61abe625af0b_PARTIUSDT.svg)

- 入选原因：涨幅较远，只等深回调；24h +34.96%，7d +60.73%，4h RSI 66.37，24h 成交额 $45.6M。
- 交易失效条件：跌破 0.0308305 或 4h 收盘重新失守关键支撑。
- 主要风险：距离支撑偏远，不能追市价；24h 振幅较大，回撤风险高；成交量突增，可能是事件驱动；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/PARTI_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3APARTIUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=PARTI)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=PARTI)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | PARTIUSDT | 0.05320 | +34.96% | $45.6M | 0.00% | 0.00 pts | 2026-10-30T12:05:38+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_OK | CONFIRMED | no | particle-network | 0.05276 | +36.21% | $161.1M | 0.83% | 1.25 pts | 2026-10-30T12:04:51.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-30T12:05:38+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.05320 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +34.96% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +60.73% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.04472 | 判断短期趋势支撑 |
| 4h EMA50 | 0.03957 | 判断中期趋势支撑 |
| 1d EMA20 | 0.03618 | 判断日线趋势 |
| 1d EMA50 | 0.03208 | 判断日线趋势 |
| 4h RSI14 | 66.37 | 判断是否过热/过弱 |
| 4h ATR14 | 0.0058857143 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.03130 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 0.06590 | TP/压力参考 |
| 支撑位 | 0.04472 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.04472`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.04481 - 0.04879`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.03083`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `0.07874`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `0.09471`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-28T20:00+00:00 | 0.03930 | 0.03970 | 0.03870 | 0.03880 | $116,141 | 2014 |
| 2026-10-29T00:00+00:00 | 0.03890 | 0.03940 | 0.03860 | 0.03900 | $128,953 | 2538 |
| 2026-10-29T04:00+00:00 | 0.03900 | 0.03940 | 0.03840 | 0.03870 | $133,312 | 2908 |
| 2026-10-29T08:00+00:00 | 0.03870 | 0.04040 | 0.03860 | 0.03880 | $412,296 | 7787 |
| 2026-10-29T12:00+00:00 | 0.03880 | 0.04000 | 0.03130 | 0.03470 | $5.6M | 66756 |
| 2026-10-29T16:00+00:00 | 0.03470 | 0.06590 | 0.03460 | 0.06020 | $24.9M | 225966 |
| 2026-10-29T20:00+00:00 | 0.06010 | 0.06300 | 0.05590 | 0.05980 | $6.0M | 47857 |
| 2026-10-30T00:00+00:00 | 0.05970 | 0.06120 | 0.05460 | 0.05750 | $4.0M | 27071 |
| 2026-10-30T04:00+00:00 | 0.05750 | 0.05860 | 0.04970 | 0.05060 | $1.9M | 22656 |
| 2026-10-30T08:00+00:00 | 0.05060 | 0.05810 | 0.04710 | 0.05320 | $3.2M | 34416 |

### 3. TRX `TRXUSDT`

![TRXUSDT evidence chart](charts/61abe625af0b_TRXUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +2.14%，7d +2.54%，4h RSI 58.54，24h 成交额 $212.0M。
- 交易失效条件：跌破 0.322686 或 4h 收盘重新失守关键支撑。
- 主要风险：成交量突增，可能是事件驱动；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/TRX_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ATRXUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=TRX)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=TRX)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | TRXUSDT | 0.33880 | +2.14% | $212.0M | 0.00% | 0.00 pts | 2026-10-30T12:05:38+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | tron | 0.33985 | +2.58% | $2.15B | 0.31% | 0.44 pts | 2026-10-30T12:04:51.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-30T12:05:38+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.33880 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +2.14% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +2.54% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.33485 | 判断短期趋势支撑 |
| 4h EMA50 | 0.33251 | 判断中期趋势支撑 |
| 1d EMA20 | 0.33345 | 判断日线趋势 |
| 1d EMA50 | 0.33387 | 判断日线趋势 |
| 4h RSI14 | 58.54 | 判断是否过热/过弱 |
| 4h ATR14 | 0.0069142857 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.32760 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 0.36540 | TP/压力参考 |
| 支撑位 | 0.33485 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.33485`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.33552 - 0.33969`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.32269`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `0.36744`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `0.38236`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-28T20:00+00:00 | 0.32970 | 0.33000 | 0.32930 | 0.32980 | $2.3M | 5382 |
| 2026-10-29T00:00+00:00 | 0.32980 | 0.33110 | 0.32930 | 0.33080 | $5.2M | 9233 |
| 2026-10-29T04:00+00:00 | 0.33080 | 0.33170 | 0.33080 | 0.33120 | $4.4M | 8466 |
| 2026-10-29T08:00+00:00 | 0.33130 | 0.33170 | 0.33120 | 0.33160 | $3.1M | 8791 |
| 2026-10-29T12:00+00:00 | 0.33150 | 0.33190 | 0.33080 | 0.33150 | $6.4M | 12431 |
| 2026-10-29T16:00+00:00 | 0.33150 | 0.33170 | 0.33120 | 0.33160 | $2.4M | 7325 |
| 2026-10-29T20:00+00:00 | 0.33150 | 0.36540 | 0.32860 | 0.35240 | $89.8M | 418323 |
| 2026-10-30T00:00+00:00 | 0.35240 | 0.36360 | 0.34560 | 0.34780 | $41.1M | 218914 |
| 2026-10-30T04:00+00:00 | 0.34780 | 0.35000 | 0.32960 | 0.33670 | $47.3M | 195468 |
| 2026-10-30T08:00+00:00 | 0.33680 | 0.34090 | 0.32970 | 0.33880 | $24.7M | 145704 |

### 4. ZEC `ZECUSDT`

![ZECUSDT evidence chart](charts/61abe625af0b_ZECUSDT.svg)

- 入选原因：趋势中，等回调入场；24h -2.37%，7d +0.69%，4h RSI 41.76，24h 成交额 $318.1M。
- 交易失效条件：跌破 1135.7249 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=zcash&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/ZEC_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=ZEC)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=ZEC)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | ZECUSDT | 1,239.68 | -2.37% | $318.1M | 0.00% | 0.00 pts | 2026-10-30T12:05:38+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-30T12:05:38+00:00 | EXTERNAL_PROVIDER_RATE_LIMITED | Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=zcash&price_change_percentage=24h&per_page=1&page=1: HTTP 429 |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-30T12:05:38+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1,239.68 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -2.37% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +0.69% | 判断短线趋势是否延续 |
| 4h EMA20 | 1,268.95 | 判断短期趋势支撑 |
| 4h EMA50 | 1,249.99 | 判断中期趋势支撑 |
| 1d EMA20 | 1,243.01 | 判断日线趋势 |
| 1d EMA50 | 1,204.10 | 判断日线趋势 |
| 4h RSI14 | 41.76 | 判断是否过热/过弱 |
| 4h ATR14 | 59.0550 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 1,180.00 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1,398.14 | TP/压力参考 |
| 支撑位 | 1,180.00 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `1,180.00`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `1,182.36 - 1,224.92`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1,135.72`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1,391.15`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1,446.80`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-28T20:00+00:00 | 1,299.22 | 1,319.32 | 1,283.00 | 1,311.01 | $35.6M | 150104 |
| 2026-10-29T00:00+00:00 | 1,311.08 | 1,317.14 | 1,230.40 | 1,239.90 | $45.1M | 193229 |
| 2026-10-29T04:00+00:00 | 1,239.89 | 1,256.72 | 1,234.18 | 1,240.52 | $17.5M | 67873 |
| 2026-10-29T08:00+00:00 | 1,240.57 | 1,276.07 | 1,237.68 | 1,274.31 | $19.6M | 62532 |
| 2026-10-29T12:00+00:00 | 1,274.40 | 1,363.00 | 1,261.63 | 1,358.27 | $55.0M | 135898 |
| 2026-10-29T16:00+00:00 | 1,358.28 | 1,398.14 | 1,308.35 | 1,327.72 | $59.7M | 146356 |
| 2026-10-29T20:00+00:00 | 1,327.80 | 1,328.98 | 1,207.00 | 1,223.00 | $96.4M | 274764 |
| 2026-10-30T00:00+00:00 | 1,222.99 | 1,287.85 | 1,180.00 | 1,279.90 | $65.6M | 252574 |
| 2026-10-30T04:00+00:00 | 1,279.84 | 1,290.50 | 1,245.11 | 1,250.88 | $23.0M | 86898 |
| 2026-10-30T08:00+00:00 | 1,250.73 | 1,277.12 | 1,232.30 | 1,239.68 | $18.1M | 75851 |

### 5. BTC `BTCUSDT`

![BTCUSDT evidence chart](charts/61abe625af0b_BTCUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -3.25%，7d -5.34%，4h RSI 32.37，24h 成交额 $2.71B。
- 交易失效条件：跌破 75352.608 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/BTC_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=BTC)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=BTC)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | BTCUSDT | 77,382.01 | -3.25% | $2.71B | 0.00% | 0.00 pts | 2026-10-30T12:05:38+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-30T12:05:38+00:00 | EXTERNAL_PROVIDER_RATE_LIMITED | Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429 |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-30T12:05:38+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 77,382.01 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -3.25% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -5.34% | 判断短线趋势是否延续 |
| 4h EMA20 | 79,798.65 | 判断短期趋势支撑 |
| 4h EMA50 | 80,561.41 | 判断中期趋势支撑 |
| 1d EMA20 | 81,433.49 | 判断日线趋势 |
| 1d EMA50 | 80,730.24 | 判断日线趋势 |
| 4h RSI14 | 32.37 | 判断是否过热/过弱 |
| 4h ATR14 | 1,206.39 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 76,500.11 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 81,971.00 | TP/压力参考 |
| 支撑位 | 76,500.11 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `76,500.11`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `76,653.11 - 77,344.58`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `75,352.61`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `81,561.15`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `84,823.59`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-28T20:00+00:00 | 81,585.39 | 81,788.56 | 80,986.29 | 81,343.50 | $172.7M | 397808 |
| 2026-10-29T00:00+00:00 | 81,343.51 | 81,380.01 | 79,710.00 | 79,858.01 | $189.0M | 571368 |
| 2026-10-29T04:00+00:00 | 79,858.01 | 80,527.02 | 79,782.00 | 79,861.89 | $138.1M | 319002 |
| 2026-10-29T08:00+00:00 | 79,861.89 | 80,374.42 | 79,852.35 | 80,170.02 | $153.7M | 381840 |
| 2026-10-29T12:00+00:00 | 80,170.03 | 81,900.00 | 79,916.00 | 81,777.74 | $327.6M | 857209 |
| 2026-10-29T16:00+00:00 | 81,778.01 | 81,971.00 | 80,592.00 | 80,848.64 | $267.0M | 563330 |
| 2026-10-29T20:00+00:00 | 80,848.64 | 80,849.95 | 77,910.00 | 77,991.89 | $830.3M | 1507752 |
| 2026-10-30T00:00+00:00 | 77,991.89 | 78,274.09 | 76,500.11 | 78,235.15 | $700.9M | 1461805 |
| 2026-10-30T04:00+00:00 | 78,235.15 | 78,804.01 | 77,927.00 | 78,185.38 | $276.1M | 552505 |
| 2026-10-30T08:00+00:00 | 78,186.00 | 78,241.30 | 77,239.14 | 77,382.01 | $308.1M | 655196 |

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
    "symbol": "PEPEUSDT",
    "base_asset": "PEPE",
    "price": 5.29e-06,
    "score": 57.33275778507442,
    "setup": "趋势中，等回调入场",
    "verdict": "只观察",
    "entry_low": 4.885033296798356e-06,
    "entry_high": 5.191607142857143e-06,
    "stop_loss": 4.1960999999999995e-06,
    "take_profit_1": 6.72276065948325e-06,
    "take_profit_2": 7.564980879311e-06,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 8.18,
    "pct_3d": 21.609195402298866,
    "pct_7d": 4.339250493096647,
    "quote_volume_24h": 287451485.4506367,
    "trades_24h": 889169,
    "high_low_range_24h": 31.786542923433856,
    "rsi_1h": 72.99270072992701,
    "rsi_4h": 56.12244897959183,
    "ema20_4h": 4.875282731335685e-06,
    "ema50_4h": 4.6630171883909635e-06,
    "ema20_1d": 4.389485992383372e-06,
    "ema50_1d": 4.141425018721066e-06,
    "atr_4h": 3.935714285714284e-07,
    "macd_hist_4h": 8.359405432212288e-09,
    "volume_ratio_24h": 4.913731385492132,
    "support_level": 4.875282731335685e-06,
    "recent_low_4h_18": 4.26e-06,
    "recent_high_4h_36": 5.68e-06,
    "distance_to_support_pct": 8.50652754964829,
    "binance_trade_url": "https://www.binance.com/en/trade/PEPE_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=PEPE",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=PEPE",
    "invalidation": "跌破 4.1961e-06 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-24T12:00+00:00",
        "open": 4.39e-06,
        "high": 4.44e-06,
        "low": 4.23e-06,
        "close": 4.29e-06,
        "quote_volume": 16284636.44459442,
        "trades": 49016
      },
      {
        "open_time_utc": "2026-10-24T16:00+00:00",
        "open": 4.29e-06,
        "high": 4.5e-06,
        "low": 4.23e-06,
        "close": 4.47e-06,
        "quote_volume": 7514814.60806992,
        "trades": 34467
      },
      {
        "open_time_utc": "2026-10-24T20:00+00:00",
        "open": 4.48e-06,
        "high": 4.56e-06,
        "low": 4.47e-06,
        "close": 4.51e-06,
        "quote_volume": 4835019.47739686,
        "trades": 18613
      },
      {
        "open_time_utc": "2026-10-25T00:00+00:00",
        "open": 4.52e-06,
        "high": 4.54e-06,
        "low": 4.45e-06,
        "close": 4.49e-06,
        "quote_volume": 3555152.5373517,
        "trades": 14128
      },
      {
        "open_time_utc": "2026-10-25T04:00+00:00",
        "open": 4.49e-06,
        "high": 4.51e-06,
        "low": 4.35e-06,
        "close": 4.39e-06,
        "quote_volume": 5497081.22077954,
        "trades": 16322
      },
      {
        "open_time_utc": "2026-10-25T08:00+00:00",
        "open": 4.39e-06,
        "high": 4.49e-06,
        "low": 4.33e-06,
        "close": 4.47e-06,
        "quote_volume": 4128386.57986284,
        "trades": 17387
      },
      {
        "open_time_utc": "2026-10-25T12:00+00:00",
        "open": 4.46e-06,
        "high": 4.49e-06,
        "low": 4.37e-06,
        "close": 4.39e-06,
        "quote_volume": 4606122.0707958,
        "trades": 20642
      },
      {
        "open_time_utc": "2026-10-25T16:00+00:00",
        "open": 4.39e-06,
        "high": 4.43e-06,
        "low": 4.35e-06,
        "close": 4.36e-06,
        "quote_volume": 1913441.19345842,
        "trades": 10992
      },
      {
        "open_time_utc": "2026-10-25T20:00+00:00",
        "open": 4.36e-06,
        "high": 4.38e-06,
        "low": 4.23e-06,
        "close": 4.28e-06,
        "quote_volume": 3601456.44542797,
        "trades": 14480
      },
      {
        "open_time_utc": "2026-10-26T00:00+00:00",
        "open": 4.29e-06,
        "high": 4.3e-06,
        "low": 4.21e-06,
        "close": 4.29e-06,
        "quote_volume": 4268703.51414186,
        "trades": 19041
      },
      {
        "open_time_utc": "2026-10-26T04:00+00:00",
        "open": 4.29e-06,
        "high": 4.47e-06,
        "low": 4.27e-06,
        "close": 4.41e-06,
        "quote_volume": 7221806.11099785,
        "trades": 29841
      },
      {
        "open_time_utc": "2026-10-26T08:00+00:00",
        "open": 4.42e-06,
        "high": 4.45e-06,
        "low": 4.35e-06,
        "close": 4.37e-06,
        "quote_volume": 3795937.04566375,
        "trades": 13585
      },
      {
        "open_time_utc": "2026-10-26T12:00+00:00",
        "open": 4.37e-06,
        "high": 4.41e-06,
        "low": 4.32e-06,
        "close": 4.37e-06,
        "quote_volume": 4173505.71333849,
        "trades": 16453
      },
      {
        "open_time_utc": "2026-10-26T16:00+00:00",
        "open": 4.37e-06,
        "high": 4.43e-06,
        "low": 4.28e-06,
        "close": 4.32e-06,
        "quote_volume": 4533641.7817416,
        "trades": 16494
      },
      {
        "open_time_utc": "2026-10-26T20:00+00:00",
        "open": 4.32e-06,
        "high": 4.33e-06,
        "low": 4.25e-06,
        "close": 4.32e-06,
        "quote_volume": 2203092.93774117,
        "trades": 9419
      },
      {
        "open_time_utc": "2026-10-27T00:00+00:00",
        "open": 4.32e-06,
        "high": 4.36e-06,
        "low": 4.28e-06,
        "close": 4.32e-06,
        "quote_volume": 2228769.00638479,
        "trades": 11525
      },
      {
        "open_time_utc": "2026-10-27T04:00+00:00",
        "open": 4.31e-06,
        "high": 4.36e-06,
        "low": 4.28e-06,
        "close": 4.3e-06,
        "quote_volume": 2826480.66585017,
        "trades": 9090
      },
      {
        "open_time_utc": "2026-10-27T08:00+00:00",
        "open": 4.3e-06,
        "high": 4.32e-06,
        "low": 4.26e-06,
        "close": 4.28e-06,
        "quote_volume": 2560293.3748724,
        "trades": 8912
      },
      {
        "open_time_utc": "2026-10-27T12:00+00:00",
        "open": 4.28e-06,
        "high": 4.43e-06,
        "low": 4.26e-06,
        "close": 4.4e-06,
        "quote_volume": 7773729.73196409,
        "trades": 21231
      },
      {
        "open_time_utc": "2026-10-27T16:00+00:00",
        "open": 4.41e-06,
        "high": 4.59e-06,
        "low": 4.38e-06,
        "close": 4.53e-06,
        "quote_volume": 8004438.54042742,
        "trades": 24948
      },
      {
        "open_time_utc": "2026-10-27T20:00+00:00",
        "open": 4.52e-06,
        "high": 4.62e-06,
        "low": 4.47e-06,
        "close": 4.6e-06,
        "quote_volume": 5448109.05498665,
        "trades": 15426
      },
      {
        "open_time_utc": "2026-10-28T00:00+00:00",
        "open": 4.6e-06,
        "high": 5.02e-06,
        "low": 4.56e-06,
        "close": 4.93e-06,
        "quote_volume": 27095681.59455922,
        "trades": 71293
      },
      {
        "open_time_utc": "2026-10-28T04:00+00:00",
        "open": 4.92e-06,
        "high": 4.93e-06,
        "low": 4.71e-06,
        "close": 4.86e-06,
        "quote_volume": 11986729.57757683,
        "trades": 36175
      },
      {
        "open_time_utc": "2026-10-28T08:00+00:00",
        "open": 4.86e-06,
        "high": 5.05e-06,
        "low": 4.85e-06,
        "close": 4.99e-06,
        "quote_volume": 19213964.43655842,
        "trades": 41770
      },
      {
        "open_time_utc": "2026-10-28T12:00+00:00",
        "open": 4.99e-06,
        "high": 5e-06,
        "low": 4.8e-06,
        "close": 4.85e-06,
        "quote_volume": 15644318.79756891,
        "trades": 37967
      },
      {
        "open_time_utc": "2026-10-28T16:00+00:00",
        "open": 4.84e-06,
        "high": 4.98e-06,
        "low": 4.79e-06,
        "close": 4.97e-06,
        "quote_volume": 14065951.26580793,
        "trades": 40052
      },
      {
        "open_time_utc": "2026-10-28T20:00+00:00",
        "open": 4.98e-06,
        "high": 5.23e-06,
        "low": 4.94e-06,
        "close": 5.03e-06,
        "quote_volume": 24223821.22043128,
        "trades": 64743
      },
      {
        "open_time_utc": "2026-10-29T00:00+00:00",
        "open": 5.02e-06,
        "high": 5.15e-06,
        "low": 4.86e-06,
        "close": 4.96e-06,
        "quote_volume": 20167241.17246963,
        "trades": 49564
      },
      {
        "open_time_utc": "2026-10-29T04:00+00:00",
        "open": 4.96e-06,
        "high": 5.18e-06,
        "low": 4.9e-06,
        "close": 4.91e-06,
        "quote_volume": 18301482.21996021,
        "trades": 44170
      },
      {
        "open_time_utc": "2026-10-29T08:00+00:00",
        "open": 4.91e-06,
        "high": 5.07e-06,
        "low": 4.78e-06,
        "close": 4.92e-06,
        "quote_volume": 14250938.07924188,
        "trades": 41712
      },
      {
        "open_time_utc": "2026-10-29T12:00+00:00",
        "open": 4.91e-06,
        "high": 5.52e-06,
        "low": 4.83e-06,
        "close": 5.5e-06,
        "quote_volume": 48995557.37821481,
        "trades": 101542
      },
      {
        "open_time_utc": "2026-10-29T16:00+00:00",
        "open": 5.5e-06,
        "high": 5.68e-06,
        "low": 5.22e-06,
        "close": 5.25e-06,
        "quote_volume": 53139319.41644094,
        "trades": 130329
      },
      {
        "open_time_utc": "2026-10-29T20:00+00:00",
        "open": 5.25e-06,
        "high": 5.26e-06,
        "low": 4.4e-06,
        "close": 4.56e-06,
        "quote_volume": 72943731.04718402,
        "trades": 301746
      },
      {
        "open_time_utc": "2026-10-30T00:00+00:00",
        "open": 4.55e-06,
        "high": 4.94e-06,
        "low": 4.31e-06,
        "close": 4.92e-06,
        "quote_volume": 36382869.51250887,
        "trades": 167062
      },
      {
        "open_time_utc": "2026-10-30T04:00+00:00",
        "open": 4.93e-06,
        "high": 5.08e-06,
        "low": 4.83e-06,
        "close": 4.9e-06,
        "quote_volume": 25295297.38322185,
        "trades": 66700
      },
      {
        "open_time_utc": "2026-10-30T08:00+00:00",
        "open": 4.9e-06,
        "high": 5.5e-06,
        "low": 4.84e-06,
        "close": 5.29e-06,
        "quote_volume": 49920899.56911683,
        "trades": 119230
      }
    ],
    "risks": [
      "距离支撑偏远，不能追市价",
      "24h 振幅较大，回撤风险高",
      "成交量突增，可能是事件驱动",
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "Blocking data-quality issue detected; paper plan creation is not allowed."
    ],
    "data_quality_status": "DATA_WARNING",
    "data_quality_message": "BLOCKED: [EXTERNAL_PRICE_DIFF_WARNING] price diff 1.32% exceeds warning threshold; [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_OK",
        "provider_asset_id": "PEPEUSDT",
        "provider_symbol": "PEPEUSDT",
        "price_usd": 5.29e-06,
        "pct_24h": 8.18,
        "volume_24h": 287451485.4506367,
        "last_updated": null,
        "fetched_at_utc": "2026-10-30T12:05:38+00:00",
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
        "price_usd": 5.22e-06,
        "pct_24h": 6.93975,
        "volume_24h": 2027052367.0,
        "last_updated": "2026-10-30T12:04:51.000Z",
        "fetched_at_utc": "2026-10-30T12:05:38+00:00",
        "price_diff_pct": 1.3232514177693795,
        "pct_24h_diff": 1.2402499999999996,
        "volume_note": "CoinGecko total market volume; not the same venue scope as Binance quoteVolume.",
        "message": "[EXTERNAL_PRICE_DIFF_WARNING] price diff 1.32% exceeds warning threshold; [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank",
        "blocking": true,
        "identity_status": "UNCONFIRMED",
        "issues": [
          {
            "provider": "CoinGecko",
            "code": "EXTERNAL_PRICE_DIFF_WARNING",
            "severity": "WARNING",
            "blocking": true,
            "message": "price diff 1.32% exceeds warning threshold",
            "context": {
              "price_diff_pct": 1.3232514177693795
            }
          },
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
        "fetched_at_utc": "2026-10-30T12:05:38+00:00",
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
    "action": "WAIT_PULLBACK",
    "data_quality_state": "BLOCKED",
    "data_quality_issues": [
      {
        "provider": "CoinGecko",
        "code": "EXTERNAL_PRICE_DIFF_WARNING",
        "severity": "WARNING",
        "blocking": true,
        "message": "price diff 1.32% exceeds warning threshold",
        "context": {
          "price_diff_pct": 1.3232514177693795
        }
      },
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
    "rank": 2,
    "symbol": "PARTIUSDT",
    "base_asset": "PARTI",
    "price": 0.0532,
    "score": 52.597774804543306,
    "setup": "涨幅较远，只等深回调",
    "verdict": "只观察",
    "entry_low": 0.04481325141361779,
    "entry_high": 0.048785714285714286,
    "stop_loss": 0.0308305,
    "take_profit_1": 0.07873744854899811,
    "take_profit_2": 0.09470643139866414,
    "risk_reward_1": 2.0000000000000004,
    "risk_reward_2": 3.0,
    "pct_24h": 34.961,
    "pct_3d": 44.565217391304344,
    "pct_7d": 60.7250755287009,
    "quote_volume_24h": 45615235.54815,
    "trades_24h": 424984,
    "high_low_range_24h": 110.54313099041534,
    "rsi_1h": 37.198067632850226,
    "rsi_4h": 66.36568848758466,
    "ema20_4h": 0.04472380380600578,
    "ema50_4h": 0.03956624706477956,
    "ema20_1d": 0.03618413635314989,
    "ema50_1d": 0.032076121467308545,
    "atr_4h": 0.005885714285714285,
    "macd_hist_4h": 0.00149524753401106,
    "volume_ratio_24h": 30.39434636243204,
    "support_level": 0.04472380380600578,
    "recent_low_4h_18": 0.0313,
    "recent_high_4h_36": 0.0659,
    "distance_to_support_pct": 18.952315037335854,
    "binance_trade_url": "https://www.binance.com/en/trade/PARTI_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3APARTIUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=PARTI",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=PARTI",
    "invalidation": "跌破 0.0308305 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-24T12:00+00:00",
        "open": 0.0353,
        "high": 0.0356,
        "low": 0.0342,
        "close": 0.0343,
        "quote_volume": 378102.33568,
        "trades": 6374
      },
      {
        "open_time_utc": "2026-10-24T16:00+00:00",
        "open": 0.0344,
        "high": 0.0344,
        "low": 0.0338,
        "close": 0.034,
        "quote_volume": 95868.82768,
        "trades": 1352
      },
      {
        "open_time_utc": "2026-10-24T20:00+00:00",
        "open": 0.034,
        "high": 0.0343,
        "low": 0.0336,
        "close": 0.0341,
        "quote_volume": 96969.22696,
        "trades": 1722
      },
      {
        "open_time_utc": "2026-10-25T00:00+00:00",
        "open": 0.0341,
        "high": 0.0344,
        "low": 0.0336,
        "close": 0.034,
        "quote_volume": 146716.84901,
        "trades": 1492
      },
      {
        "open_time_utc": "2026-10-25T04:00+00:00",
        "open": 0.0341,
        "high": 0.0347,
        "low": 0.0336,
        "close": 0.0338,
        "quote_volume": 137867.06206,
        "trades": 1566
      },
      {
        "open_time_utc": "2026-10-25T08:00+00:00",
        "open": 0.0338,
        "high": 0.0343,
        "low": 0.0334,
        "close": 0.0339,
        "quote_volume": 204738.05534,
        "trades": 2757
      },
      {
        "open_time_utc": "2026-10-25T12:00+00:00",
        "open": 0.0339,
        "high": 0.0339,
        "low": 0.0329,
        "close": 0.0335,
        "quote_volume": 212369.09624,
        "trades": 1447
      },
      {
        "open_time_utc": "2026-10-25T16:00+00:00",
        "open": 0.0335,
        "high": 0.0338,
        "low": 0.0331,
        "close": 0.0332,
        "quote_volume": 72236.94199,
        "trades": 1191
      },
      {
        "open_time_utc": "2026-10-25T20:00+00:00",
        "open": 0.0332,
        "high": 0.0333,
        "low": 0.0328,
        "close": 0.0332,
        "quote_volume": 64182.77888,
        "trades": 895
      },
      {
        "open_time_utc": "2026-10-26T00:00+00:00",
        "open": 0.0333,
        "high": 0.0336,
        "low": 0.0325,
        "close": 0.0326,
        "quote_volume": 119410.70237,
        "trades": 1196
      },
      {
        "open_time_utc": "2026-10-26T04:00+00:00",
        "open": 0.0326,
        "high": 0.0335,
        "low": 0.0324,
        "close": 0.0334,
        "quote_volume": 120805.71549,
        "trades": 1933
      },
      {
        "open_time_utc": "2026-10-26T08:00+00:00",
        "open": 0.0335,
        "high": 0.0343,
        "low": 0.0332,
        "close": 0.0333,
        "quote_volume": 229311.58693,
        "trades": 3059
      },
      {
        "open_time_utc": "2026-10-26T12:00+00:00",
        "open": 0.0333,
        "high": 0.0389,
        "low": 0.0333,
        "close": 0.0382,
        "quote_volume": 1324220.90133,
        "trades": 20097
      },
      {
        "open_time_utc": "2026-10-26T16:00+00:00",
        "open": 0.0382,
        "high": 0.0386,
        "low": 0.0371,
        "close": 0.0378,
        "quote_volume": 327079.99934,
        "trades": 5616
      },
      {
        "open_time_utc": "2026-10-26T20:00+00:00",
        "open": 0.0377,
        "high": 0.039,
        "low": 0.0377,
        "close": 0.0386,
        "quote_volume": 245542.09676,
        "trades": 3684
      },
      {
        "open_time_utc": "2026-10-27T00:00+00:00",
        "open": 0.0386,
        "high": 0.0386,
        "low": 0.0379,
        "close": 0.0382,
        "quote_volume": 126455.50755,
        "trades": 1860
      },
      {
        "open_time_utc": "2026-10-27T04:00+00:00",
        "open": 0.0382,
        "high": 0.0387,
        "low": 0.0379,
        "close": 0.0383,
        "quote_volume": 215389.72203,
        "trades": 2890
      },
      {
        "open_time_utc": "2026-10-27T08:00+00:00",
        "open": 0.0384,
        "high": 0.039,
        "low": 0.0375,
        "close": 0.038,
        "quote_volume": 336931.83988,
        "trades": 4304
      },
      {
        "open_time_utc": "2026-10-27T12:00+00:00",
        "open": 0.0379,
        "high": 0.0389,
        "low": 0.0363,
        "close": 0.0383,
        "quote_volume": 481933.83081,
        "trades": 8043
      },
      {
        "open_time_utc": "2026-10-27T16:00+00:00",
        "open": 0.0383,
        "high": 0.0403,
        "low": 0.0376,
        "close": 0.0386,
        "quote_volume": 299430.95001,
        "trades": 4843
      },
      {
        "open_time_utc": "2026-10-27T20:00+00:00",
        "open": 0.0386,
        "high": 0.039,
        "low": 0.0383,
        "close": 0.0389,
        "quote_volume": 47879.44384,
        "trades": 1075
      },
      {
        "open_time_utc": "2026-10-28T00:00+00:00",
        "open": 0.0389,
        "high": 0.039,
        "low": 0.0385,
        "close": 0.0387,
        "quote_volume": 51187.89946,
        "trades": 1201
      },
      {
        "open_time_utc": "2026-10-28T04:00+00:00",
        "open": 0.0387,
        "high": 0.0392,
        "low": 0.0382,
        "close": 0.0391,
        "quote_volume": 69044.95149,
        "trades": 1606
      },
      {
        "open_time_utc": "2026-10-28T08:00+00:00",
        "open": 0.0392,
        "high": 0.0392,
        "low": 0.038,
        "close": 0.0387,
        "quote_volume": 301684.19708,
        "trades": 4894
      },
      {
        "open_time_utc": "2026-10-28T12:00+00:00",
        "open": 0.0386,
        "high": 0.039,
        "low": 0.0383,
        "close": 0.0386,
        "quote_volume": 117618.62185,
        "trades": 1891
      },
      {
        "open_time_utc": "2026-10-28T16:00+00:00",
        "open": 0.0386,
        "high": 0.0395,
        "low": 0.0382,
        "close": 0.0392,
        "quote_volume": 86484.48754,
        "trades": 1622
      },
      {
        "open_time_utc": "2026-10-28T20:00+00:00",
        "open": 0.0393,
        "high": 0.0397,
        "low": 0.0387,
        "close": 0.0388,
        "quote_volume": 116140.70113,
        "trades": 2014
      },
      {
        "open_time_utc": "2026-10-29T00:00+00:00",
        "open": 0.0389,
        "high": 0.0394,
        "low": 0.0386,
        "close": 0.039,
        "quote_volume": 128952.84769,
        "trades": 2538
      },
      {
        "open_time_utc": "2026-10-29T04:00+00:00",
        "open": 0.039,
        "high": 0.0394,
        "low": 0.0384,
        "close": 0.0387,
        "quote_volume": 133312.36618,
        "trades": 2908
      },
      {
        "open_time_utc": "2026-10-29T08:00+00:00",
        "open": 0.0387,
        "high": 0.0404,
        "low": 0.0386,
        "close": 0.0388,
        "quote_volume": 412296.14461,
        "trades": 7787
      },
      {
        "open_time_utc": "2026-10-29T12:00+00:00",
        "open": 0.0388,
        "high": 0.04,
        "low": 0.0313,
        "close": 0.0347,
        "quote_volume": 5641280.97075,
        "trades": 66756
      },
      {
        "open_time_utc": "2026-10-29T16:00+00:00",
        "open": 0.0347,
        "high": 0.0659,
        "low": 0.0346,
        "close": 0.0602,
        "quote_volume": 24862184.91999,
        "trades": 225966
      },
      {
        "open_time_utc": "2026-10-29T20:00+00:00",
        "open": 0.0601,
        "high": 0.063,
        "low": 0.0559,
        "close": 0.0598,
        "quote_volume": 6010319.5603,
        "trades": 47857
      },
      {
        "open_time_utc": "2026-10-30T00:00+00:00",
        "open": 0.0597,
        "high": 0.0612,
        "low": 0.0546,
        "close": 0.0575,
        "quote_volume": 4000342.1635,
        "trades": 27071
      },
      {
        "open_time_utc": "2026-10-30T04:00+00:00",
        "open": 0.0575,
        "high": 0.0586,
        "low": 0.0497,
        "close": 0.0506,
        "quote_volume": 1891736.65847,
        "trades": 22656
      },
      {
        "open_time_utc": "2026-10-30T08:00+00:00",
        "open": 0.0506,
        "high": 0.0581,
        "low": 0.0471,
        "close": 0.0532,
        "quote_volume": 3180759.47835,
        "trades": 34416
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
    "data_quality_message": "BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_ERROR",
        "provider_asset_id": "PARTIUSDT",
        "provider_symbol": "PARTIUSDT",
        "price_usd": 0.0532,
        "pct_24h": 34.961,
        "volume_24h": 45615235.54815,
        "last_updated": null,
        "fetched_at_utc": "2026-10-30T12:05:38+00:00",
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
              "symbol": "PARTIUSDT",
              "interval": "1h",
              "row_index": 148,
              "open_time": 1793289600000,
              "range_pct": 40.17341040462428
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "PARTIUSDT",
              "interval": "4h",
              "row_index": 115,
              "open_time": 1793289600000,
              "range_pct": 90.46242774566475
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "PARTIUSDT",
              "interval": "1d",
              "row_index": 171,
              "open_time": 1792540800000,
              "range_pct": 40.41095890410959
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "PARTIUSDT",
              "interval": "1d",
              "row_index": 179,
              "open_time": 1793232000000,
              "range_pct": 110.54313099041534
            }
          }
        ]
      },
      {
        "provider": "CoinGecko",
        "status": "DATA_OK",
        "provider_asset_id": "particle-network",
        "provider_symbol": "PARTI",
        "price_usd": 0.05276,
        "pct_24h": 36.21163,
        "volume_24h": 161115960.0,
        "last_updated": "2026-10-30T12:04:51.000Z",
        "fetched_at_utc": "2026-10-30T12:05:38+00:00",
        "price_diff_pct": 0.8270676691729248,
        "pct_24h_diff": 1.250630000000001,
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
        "provider_symbol": "PARTI",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-10-30T12:05:38+00:00",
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
          "symbol": "PARTIUSDT",
          "interval": "1h",
          "row_index": 148,
          "open_time": 1793289600000,
          "range_pct": 40.17341040462428
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "PARTIUSDT",
          "interval": "4h",
          "row_index": 115,
          "open_time": 1793289600000,
          "range_pct": 90.46242774566475
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "PARTIUSDT",
          "interval": "1d",
          "row_index": 171,
          "open_time": 1792540800000,
          "range_pct": 40.41095890410959
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "PARTIUSDT",
          "interval": "1d",
          "row_index": 179,
          "open_time": 1793232000000,
          "range_pct": 110.54313099041534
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
    "symbol": "TRXUSDT",
    "base_asset": "TRX",
    "price": 0.3388,
    "score": 49.53685225719592,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 0.33551887577540607,
    "entry_high": 0.3396891774205649,
    "stop_loss": 0.322686,
    "take_profit_1": 0.36744007979395654,
    "take_profit_2": 0.38235810639194207,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 2.141,
    "pct_3d": 3.1040779062690094,
    "pct_7d": 2.5423728813559254,
    "quote_volume_24h": 211967618.39016,
    "trades_24h": 999581,
    "high_low_range_24h": 11.19902617163724,
    "rsi_1h": 34.15697674418604,
    "rsi_4h": 58.542141230068346,
    "ema20_4h": 0.3348491774205649,
    "ema50_4h": 0.33250772632317344,
    "ema20_1d": 0.3334497871645667,
    "ema50_1d": 0.33386605977207506,
    "atr_4h": 0.0069142857142857105,
    "macd_hist_4h": 0.0010943824093592454,
    "volume_ratio_24h": 9.656278388841923,
    "support_level": 0.3348491774205649,
    "recent_low_4h_18": 0.3276,
    "recent_high_4h_36": 0.3654,
    "distance_to_support_pct": 1.179881225890811,
    "binance_trade_url": "https://www.binance.com/en/trade/TRX_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ATRXUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=TRX",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=TRX",
    "invalidation": "跌破 0.322686 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-24T12:00+00:00",
        "open": 0.3306,
        "high": 0.3306,
        "low": 0.3287,
        "close": 0.3291,
        "quote_volume": 4659729.50286,
        "trades": 9288
      },
      {
        "open_time_utc": "2026-10-24T16:00+00:00",
        "open": 0.3292,
        "high": 0.3297,
        "low": 0.329,
        "close": 0.3293,
        "quote_volume": 2783579.37775,
        "trades": 8096
      },
      {
        "open_time_utc": "2026-10-24T20:00+00:00",
        "open": 0.3292,
        "high": 0.3296,
        "low": 0.3291,
        "close": 0.3293,
        "quote_volume": 1275952.85587,
        "trades": 3618
      },
      {
        "open_time_utc": "2026-10-25T00:00+00:00",
        "open": 0.3293,
        "high": 0.3295,
        "low": 0.3288,
        "close": 0.3292,
        "quote_volume": 1544791.87055,
        "trades": 3658
      },
      {
        "open_time_utc": "2026-10-25T04:00+00:00",
        "open": 0.3292,
        "high": 0.3294,
        "low": 0.3287,
        "close": 0.3293,
        "quote_volume": 1677507.30559,
        "trades": 5069
      },
      {
        "open_time_utc": "2026-10-25T08:00+00:00",
        "open": 0.3293,
        "high": 0.3295,
        "low": 0.329,
        "close": 0.3293,
        "quote_volume": 1773697.56721,
        "trades": 7042
      },
      {
        "open_time_utc": "2026-10-25T12:00+00:00",
        "open": 0.3292,
        "high": 0.3295,
        "low": 0.3288,
        "close": 0.3294,
        "quote_volume": 2452254.28565,
        "trades": 7075
      },
      {
        "open_time_utc": "2026-10-25T16:00+00:00",
        "open": 0.3294,
        "high": 0.3311,
        "low": 0.3293,
        "close": 0.3311,
        "quote_volume": 3353745.94604,
        "trades": 8114
      },
      {
        "open_time_utc": "2026-10-25T20:00+00:00",
        "open": 0.3311,
        "high": 0.3317,
        "low": 0.3301,
        "close": 0.3304,
        "quote_volume": 4048607.03897,
        "trades": 8432
      },
      {
        "open_time_utc": "2026-10-26T00:00+00:00",
        "open": 0.3305,
        "high": 0.331,
        "low": 0.3299,
        "close": 0.3302,
        "quote_volume": 3720353.65686,
        "trades": 8270
      },
      {
        "open_time_utc": "2026-10-26T04:00+00:00",
        "open": 0.3303,
        "high": 0.3308,
        "low": 0.33,
        "close": 0.3304,
        "quote_volume": 2965224.34707,
        "trades": 6948
      },
      {
        "open_time_utc": "2026-10-26T08:00+00:00",
        "open": 0.3303,
        "high": 0.3316,
        "low": 0.3299,
        "close": 0.3309,
        "quote_volume": 5448303.73605,
        "trades": 10911
      },
      {
        "open_time_utc": "2026-10-26T12:00+00:00",
        "open": 0.3309,
        "high": 0.3317,
        "low": 0.3305,
        "close": 0.331,
        "quote_volume": 4364013.7413,
        "trades": 10197
      },
      {
        "open_time_utc": "2026-10-26T16:00+00:00",
        "open": 0.3309,
        "high": 0.3311,
        "low": 0.3303,
        "close": 0.3303,
        "quote_volume": 2698699.81934,
        "trades": 8421
      },
      {
        "open_time_utc": "2026-10-26T20:00+00:00",
        "open": 0.3303,
        "high": 0.3305,
        "low": 0.3294,
        "close": 0.3295,
        "quote_volume": 2532633.6713,
        "trades": 7824
      },
      {
        "open_time_utc": "2026-10-27T00:00+00:00",
        "open": 0.3294,
        "high": 0.33,
        "low": 0.3291,
        "close": 0.3291,
        "quote_volume": 2895683.44898,
        "trades": 6381
      },
      {
        "open_time_utc": "2026-10-27T04:00+00:00",
        "open": 0.3291,
        "high": 0.3293,
        "low": 0.3281,
        "close": 0.3281,
        "quote_volume": 4037833.36859,
        "trades": 10608
      },
      {
        "open_time_utc": "2026-10-27T08:00+00:00",
        "open": 0.3281,
        "high": 0.3284,
        "low": 0.3274,
        "close": 0.3283,
        "quote_volume": 4365360.84224,
        "trades": 13449
      },
      {
        "open_time_utc": "2026-10-27T12:00+00:00",
        "open": 0.3283,
        "high": 0.3287,
        "low": 0.3278,
        "close": 0.3283,
        "quote_volume": 5594108.47281,
        "trades": 11117
      },
      {
        "open_time_utc": "2026-10-27T16:00+00:00",
        "open": 0.3283,
        "high": 0.3302,
        "low": 0.3276,
        "close": 0.3302,
        "quote_volume": 5261852.11322,
        "trades": 8260
      },
      {
        "open_time_utc": "2026-10-27T20:00+00:00",
        "open": 0.3302,
        "high": 0.3319,
        "low": 0.3301,
        "close": 0.3315,
        "quote_volume": 7896342.2186,
        "trades": 26175
      },
      {
        "open_time_utc": "2026-10-28T00:00+00:00",
        "open": 0.3316,
        "high": 0.3323,
        "low": 0.331,
        "close": 0.3313,
        "quote_volume": 3393944.2833,
        "trades": 8621
      },
      {
        "open_time_utc": "2026-10-28T04:00+00:00",
        "open": 0.3313,
        "high": 0.3316,
        "low": 0.3309,
        "close": 0.3314,
        "quote_volume": 2788656.67436,
        "trades": 6700
      },
      {
        "open_time_utc": "2026-10-28T08:00+00:00",
        "open": 0.3315,
        "high": 0.3326,
        "low": 0.3312,
        "close": 0.3321,
        "quote_volume": 6067378.72723,
        "trades": 12583
      },
      {
        "open_time_utc": "2026-10-28T12:00+00:00",
        "open": 0.332,
        "high": 0.3322,
        "low": 0.3311,
        "close": 0.3311,
        "quote_volume": 4444364.1828,
        "trades": 11358
      },
      {
        "open_time_utc": "2026-10-28T16:00+00:00",
        "open": 0.3311,
        "high": 0.3312,
        "low": 0.3295,
        "close": 0.3297,
        "quote_volume": 6540057.39276,
        "trades": 9122
      },
      {
        "open_time_utc": "2026-10-28T20:00+00:00",
        "open": 0.3297,
        "high": 0.33,
        "low": 0.3293,
        "close": 0.3298,
        "quote_volume": 2344936.41736,
        "trades": 5382
      },
      {
        "open_time_utc": "2026-10-29T00:00+00:00",
        "open": 0.3298,
        "high": 0.3311,
        "low": 0.3293,
        "close": 0.3308,
        "quote_volume": 5183657.22733,
        "trades": 9233
      },
      {
        "open_time_utc": "2026-10-29T04:00+00:00",
        "open": 0.3308,
        "high": 0.3317,
        "low": 0.3308,
        "close": 0.3312,
        "quote_volume": 4358678.32107,
        "trades": 8466
      },
      {
        "open_time_utc": "2026-10-29T08:00+00:00",
        "open": 0.3313,
        "high": 0.3317,
        "low": 0.3312,
        "close": 0.3316,
        "quote_volume": 3107134.71638,
        "trades": 8791
      },
      {
        "open_time_utc": "2026-10-29T12:00+00:00",
        "open": 0.3315,
        "high": 0.3319,
        "low": 0.3308,
        "close": 0.3315,
        "quote_volume": 6409714.75956,
        "trades": 12431
      },
      {
        "open_time_utc": "2026-10-29T16:00+00:00",
        "open": 0.3315,
        "high": 0.3317,
        "low": 0.3312,
        "close": 0.3316,
        "quote_volume": 2429158.33835,
        "trades": 7325
      },
      {
        "open_time_utc": "2026-10-29T20:00+00:00",
        "open": 0.3315,
        "high": 0.3654,
        "low": 0.3286,
        "close": 0.3524,
        "quote_volume": 89775530.23692,
        "trades": 418323
      },
      {
        "open_time_utc": "2026-10-30T00:00+00:00",
        "open": 0.3524,
        "high": 0.3636,
        "low": 0.3456,
        "close": 0.3478,
        "quote_volume": 41098818.26641,
        "trades": 218914
      },
      {
        "open_time_utc": "2026-10-30T04:00+00:00",
        "open": 0.3478,
        "high": 0.35,
        "low": 0.3296,
        "close": 0.3367,
        "quote_volume": 47265841.1966,
        "trades": 195468
      },
      {
        "open_time_utc": "2026-10-30T08:00+00:00",
        "open": 0.3368,
        "high": 0.3409,
        "low": 0.3297,
        "close": 0.3388,
        "quote_volume": 24735371.37324,
        "trades": 145704
      }
    ],
    "risks": [
      "成交量突增，可能是事件驱动",
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "External validation is degraded; this candidate is not a clean data sample.",
      "Paper mode allows degraded validation; candidate is excluded from clean-data samples."
    ],
    "data_quality_status": "DATA_WARNING",
    "data_quality_message": "DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_OK",
        "provider_asset_id": "TRXUSDT",
        "provider_symbol": "TRXUSDT",
        "price_usd": 0.3388,
        "pct_24h": 2.141,
        "volume_24h": 211967618.39016,
        "last_updated": null,
        "fetched_at_utc": "2026-10-30T12:05:38+00:00",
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
        "provider_asset_id": "tron",
        "provider_symbol": "TRX",
        "price_usd": 0.339854,
        "pct_24h": 2.57918,
        "volume_24h": 2154634763.0,
        "last_updated": "2026-10-30T12:04:51.000Z",
        "fetched_at_utc": "2026-10-30T12:05:38+00:00",
        "price_diff_pct": 0.31109799291617457,
        "pct_24h_diff": 0.43818,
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
        "provider_symbol": "TRX",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-10-30T12:05:38+00:00",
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
    "symbol": "ZECUSDT",
    "base_asset": "ZEC",
    "price": 1239.68,
    "score": 9.433748681384223,
    "setup": "趋势中，等回调入场",
    "verdict": "只观察",
    "entry_low": 1182.36,
    "entry_high": 1224.91625,
    "stop_loss": 1135.7248749999999,
    "take_profit_1": 1391.1493,
    "take_profit_2": 1446.795272,
    "risk_reward_1": 2.7610396351227475,
    "risk_reward_2": 3.5804080499755186,
    "pct_24h": -2.374,
    "pct_3d": -2.2372934821182078,
    "pct_7d": 0.6928481501035533,
    "quote_volume_24h": 318097928.87029,
    "trades_24h": 974331,
    "high_low_range_24h": 18.486440677966122,
    "rsi_1h": 44.91918482080117,
    "rsi_4h": 41.75950749677291,
    "ema20_4h": 1268.9475277035954,
    "ema50_4h": 1249.9870275724656,
    "ema20_1d": 1243.0129090865246,
    "ema50_1d": 1204.1031182990996,
    "atr_4h": 59.054999999999986,
    "macd_hist_4h": -7.693963027158603,
    "volume_ratio_24h": 2.005284069939793,
    "support_level": 1180.0,
    "recent_low_4h_18": 1180.0,
    "recent_high_4h_36": 1398.14,
    "distance_to_support_pct": 5.057627118644081,
    "binance_trade_url": "https://www.binance.com/en/trade/ZEC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ZEC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ZEC",
    "invalidation": "跌破 1135.7249 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-24T12:00+00:00",
        "open": 1155.96,
        "high": 1165.5,
        "low": 1118.55,
        "close": 1146.0,
        "quote_volume": 39566997.64525,
        "trades": 166926
      },
      {
        "open_time_utc": "2026-10-24T16:00+00:00",
        "open": 1145.99,
        "high": 1197.12,
        "low": 1136.74,
        "close": 1190.45,
        "quote_volume": 23720714.8165,
        "trades": 85644
      },
      {
        "open_time_utc": "2026-10-24T20:00+00:00",
        "open": 1190.45,
        "high": 1213.59,
        "low": 1190.35,
        "close": 1208.0,
        "quote_volume": 16020204.82613,
        "trades": 46994
      },
      {
        "open_time_utc": "2026-10-25T00:00+00:00",
        "open": 1208.01,
        "high": 1225.9,
        "low": 1203.71,
        "close": 1213.0,
        "quote_volume": 19004961.17147,
        "trades": 44400
      },
      {
        "open_time_utc": "2026-10-25T04:00+00:00",
        "open": 1213.05,
        "high": 1225.95,
        "low": 1185.92,
        "close": 1197.51,
        "quote_volume": 16919680.11961,
        "trades": 46245
      },
      {
        "open_time_utc": "2026-10-25T08:00+00:00",
        "open": 1197.51,
        "high": 1222.23,
        "low": 1176.48,
        "close": 1218.82,
        "quote_volume": 16176232.66972,
        "trades": 54209
      },
      {
        "open_time_utc": "2026-10-25T12:00+00:00",
        "open": 1218.86,
        "high": 1223.55,
        "low": 1196.11,
        "close": 1210.5,
        "quote_volume": 21807313.76881,
        "trades": 63673
      },
      {
        "open_time_utc": "2026-10-25T16:00+00:00",
        "open": 1210.55,
        "high": 1238.96,
        "low": 1205.19,
        "close": 1218.55,
        "quote_volume": 23546843.09621,
        "trades": 59503
      },
      {
        "open_time_utc": "2026-10-25T20:00+00:00",
        "open": 1218.55,
        "high": 1225.34,
        "low": 1184.24,
        "close": 1213.76,
        "quote_volume": 31517882.27503,
        "trades": 83750
      },
      {
        "open_time_utc": "2026-10-26T00:00+00:00",
        "open": 1213.71,
        "high": 1219.79,
        "low": 1178.0,
        "close": 1187.05,
        "quote_volume": 31746679.20075,
        "trades": 132393
      },
      {
        "open_time_utc": "2026-10-26T04:00+00:00",
        "open": 1187.05,
        "high": 1220.4,
        "low": 1185.99,
        "close": 1200.36,
        "quote_volume": 19307390.12606,
        "trades": 70172
      },
      {
        "open_time_utc": "2026-10-26T08:00+00:00",
        "open": 1200.33,
        "high": 1242.14,
        "low": 1191.91,
        "close": 1226.8,
        "quote_volume": 24901998.3649,
        "trades": 87035
      },
      {
        "open_time_utc": "2026-10-26T12:00+00:00",
        "open": 1226.73,
        "high": 1268.34,
        "low": 1215.68,
        "close": 1248.29,
        "quote_volume": 51007700.0017,
        "trades": 137036
      },
      {
        "open_time_utc": "2026-10-26T16:00+00:00",
        "open": 1248.3,
        "high": 1256.0,
        "low": 1220.81,
        "close": 1228.3,
        "quote_volume": 32361168.0398,
        "trades": 82126
      },
      {
        "open_time_utc": "2026-10-26T20:00+00:00",
        "open": 1228.49,
        "high": 1238.89,
        "low": 1210.49,
        "close": 1233.26,
        "quote_volume": 23545702.23048,
        "trades": 60302
      },
      {
        "open_time_utc": "2026-10-27T00:00+00:00",
        "open": 1233.34,
        "high": 1242.59,
        "low": 1217.0,
        "close": 1222.25,
        "quote_volume": 13783943.32151,
        "trades": 65884
      },
      {
        "open_time_utc": "2026-10-27T04:00+00:00",
        "open": 1222.35,
        "high": 1241.99,
        "low": 1212.49,
        "close": 1236.89,
        "quote_volume": 13935520.56624,
        "trades": 45597
      },
      {
        "open_time_utc": "2026-10-27T08:00+00:00",
        "open": 1236.89,
        "high": 1264.97,
        "low": 1234.34,
        "close": 1249.48,
        "quote_volume": 28621330.78513,
        "trades": 70328
      },
      {
        "open_time_utc": "2026-10-27T12:00+00:00",
        "open": 1249.47,
        "high": 1298.9,
        "low": 1245.75,
        "close": 1293.51,
        "quote_volume": 36231995.07036,
        "trades": 96127
      },
      {
        "open_time_utc": "2026-10-27T16:00+00:00",
        "open": 1293.5,
        "high": 1318.31,
        "low": 1286.0,
        "close": 1299.07,
        "quote_volume": 43768139.30058,
        "trades": 261223
      },
      {
        "open_time_utc": "2026-10-27T20:00+00:00",
        "open": 1299.07,
        "high": 1326.68,
        "low": 1291.16,
        "close": 1309.6,
        "quote_volume": 18442424.89036,
        "trades": 63488
      },
      {
        "open_time_utc": "2026-10-28T00:00+00:00",
        "open": 1309.5,
        "high": 1327.45,
        "low": 1291.77,
        "close": 1322.67,
        "quote_volume": 22526071.7837,
        "trades": 72233
      },
      {
        "open_time_utc": "2026-10-28T04:00+00:00",
        "open": 1322.63,
        "high": 1330.95,
        "low": 1302.32,
        "close": 1311.32,
        "quote_volume": 18692858.60942,
        "trades": 70497
      },
      {
        "open_time_utc": "2026-10-28T08:00+00:00",
        "open": 1311.18,
        "high": 1327.04,
        "low": 1298.11,
        "close": 1302.06,
        "quote_volume": 15751353.62367,
        "trades": 46521
      },
      {
        "open_time_utc": "2026-10-28T12:00+00:00",
        "open": 1302.06,
        "high": 1302.6,
        "low": 1265.02,
        "close": 1276.0,
        "quote_volume": 30460464.65255,
        "trades": 99474
      },
      {
        "open_time_utc": "2026-10-28T16:00+00:00",
        "open": 1276.0,
        "high": 1300.33,
        "low": 1263.89,
        "close": 1299.25,
        "quote_volume": 29603087.27888,
        "trades": 106979
      },
      {
        "open_time_utc": "2026-10-28T20:00+00:00",
        "open": 1299.22,
        "high": 1319.32,
        "low": 1283.0,
        "close": 1311.01,
        "quote_volume": 35640989.74357,
        "trades": 150104
      },
      {
        "open_time_utc": "2026-10-29T00:00+00:00",
        "open": 1311.08,
        "high": 1317.14,
        "low": 1230.4,
        "close": 1239.9,
        "quote_volume": 45107063.01137,
        "trades": 193229
      },
      {
        "open_time_utc": "2026-10-29T04:00+00:00",
        "open": 1239.89,
        "high": 1256.72,
        "low": 1234.18,
        "close": 1240.52,
        "quote_volume": 17485744.41312,
        "trades": 67873
      },
      {
        "open_time_utc": "2026-10-29T08:00+00:00",
        "open": 1240.57,
        "high": 1276.07,
        "low": 1237.68,
        "close": 1274.31,
        "quote_volume": 19588305.05245,
        "trades": 62532
      },
      {
        "open_time_utc": "2026-10-29T12:00+00:00",
        "open": 1274.4,
        "high": 1363.0,
        "low": 1261.63,
        "close": 1358.27,
        "quote_volume": 54952242.20986,
        "trades": 135898
      },
      {
        "open_time_utc": "2026-10-29T16:00+00:00",
        "open": 1358.28,
        "high": 1398.14,
        "low": 1308.35,
        "close": 1327.72,
        "quote_volume": 59744739.2726,
        "trades": 146356
      },
      {
        "open_time_utc": "2026-10-29T20:00+00:00",
        "open": 1327.8,
        "high": 1328.98,
        "low": 1207.0,
        "close": 1223.0,
        "quote_volume": 96425038.82746,
        "trades": 274764
      },
      {
        "open_time_utc": "2026-10-30T00:00+00:00",
        "open": 1222.99,
        "high": 1287.85,
        "low": 1180.0,
        "close": 1279.9,
        "quote_volume": 65623608.93834,
        "trades": 252574
      },
      {
        "open_time_utc": "2026-10-30T04:00+00:00",
        "open": 1279.84,
        "high": 1290.5,
        "low": 1245.11,
        "close": 1250.88,
        "quote_volume": 22974697.17639,
        "trades": 86898
      },
      {
        "open_time_utc": "2026-10-30T08:00+00:00",
        "open": 1250.73,
        "high": 1277.12,
        "low": 1232.3,
        "close": 1239.68,
        "quote_volume": 18107490.89293,
        "trades": 75851
      }
    ],
    "risks": [
      "日线趋势未完全确认",
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "24h 动量未确认",
      "Blocking data-quality issue detected; paper plan creation is not allowed."
    ],
    "data_quality_status": "DATA_ERROR",
    "data_quality_message": "BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=zcash&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_ERROR",
        "provider_asset_id": "ZECUSDT",
        "provider_symbol": "ZECUSDT",
        "price_usd": 1239.68,
        "pct_24h": -2.374,
        "volume_24h": 318097928.87029,
        "last_updated": null,
        "fetched_at_utc": "2026-10-30T12:05:38+00:00",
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
              "row_index": 32,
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
              "row_index": 33,
              "open_time": 1780617600000,
              "range_pct": 83.68383176075484
            }
          }
        ]
      },
      {
        "provider": "CoinGecko",
        "status": "DATA_WARNING",
        "provider_asset_id": null,
        "provider_symbol": "ZEC",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-10-30T12:05:38+00:00",
        "price_diff_pct": null,
        "pct_24h_diff": null,
        "volume_note": "External provider data unavailable.",
        "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=zcash&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
        "blocking": false,
        "identity_status": "UNCONFIRMED",
        "issues": [
          {
            "provider": "CoinGecko",
            "code": "EXTERNAL_PROVIDER_RATE_LIMITED",
            "severity": "WARNING",
            "blocking": false,
            "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=zcash&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
            "context": {}
          }
        ]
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
        "fetched_at_utc": "2026-10-30T12:05:38+00:00",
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
          "row_index": 32,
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
          "row_index": 33,
          "open_time": 1780617600000,
          "range_pct": 83.68383176075484
        }
      },
      {
        "provider": "CoinGecko",
        "code": "EXTERNAL_PROVIDER_RATE_LIMITED",
        "severity": "WARNING",
        "blocking": false,
        "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=zcash&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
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
    "symbol": "BTCUSDT",
    "base_asset": "BTC",
    "price": 77382.01,
    "score": 4.421109455241783,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 76653.11022,
    "entry_high": 77344.5845,
    "stop_loss": 75352.60835,
    "take_profit_1": 81561.145,
    "take_profit_2": 84823.5908,
    "risk_reward_1": 2.7713458448539567,
    "risk_reward_2": 4.753102916690076,
    "pct_24h": -3.248,
    "pct_3d": -3.712593164792033,
    "pct_7d": -5.340988061261809,
    "quote_volume_24h": 2713015877.124973,
    "trades_24h": 5616386,
    "high_low_range_24h": 7.151479912904701,
    "rsi_1h": 35.10520267503266,
    "rsi_4h": 32.371794871794876,
    "ema20_4h": 79798.6458145175,
    "ema50_4h": 80561.40694242697,
    "ema20_1d": 81433.4854957107,
    "ema50_1d": 80730.2358375403,
    "atr_4h": 1206.3921428571423,
    "macd_hist_4h": -338.2729557083553,
    "volume_ratio_24h": 2.790151738148146,
    "support_level": 76500.11,
    "recent_low_4h_18": 76500.11,
    "recent_high_4h_36": 81971.0,
    "distance_to_support_pct": 1.152808799882754,
    "binance_trade_url": "https://www.binance.com/en/trade/BTC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BTC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BTC",
    "invalidation": "跌破 75352.608 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-24T12:00+00:00",
        "open": 80599.41,
        "high": 80846.01,
        "low": 79220.74,
        "close": 79803.75,
        "quote_volume": 345975714.7455993,
        "trades": 570930
      },
      {
        "open_time_utc": "2026-10-24T16:00+00:00",
        "open": 79803.74,
        "high": 80638.67,
        "low": 79580.0,
        "close": 80489.11,
        "quote_volume": 135035582.2766424,
        "trades": 306212
      },
      {
        "open_time_utc": "2026-10-24T20:00+00:00",
        "open": 80489.11,
        "high": 80933.56,
        "low": 80304.71,
        "close": 80888.16,
        "quote_volume": 82414754.0430945,
        "trades": 156284
      },
      {
        "open_time_utc": "2026-10-25T00:00+00:00",
        "open": 80888.15,
        "high": 81033.69,
        "low": 80771.72,
        "close": 80862.98,
        "quote_volume": 75760317.4888983,
        "trades": 161792
      },
      {
        "open_time_utc": "2026-10-25T04:00+00:00",
        "open": 80862.98,
        "high": 80959.97,
        "low": 80430.45,
        "close": 80672.83,
        "quote_volume": 61190744.00688,
        "trades": 148799
      },
      {
        "open_time_utc": "2026-10-25T08:00+00:00",
        "open": 80672.84,
        "high": 80697.04,
        "low": 80087.7,
        "close": 80580.97,
        "quote_volume": 76832813.6134103,
        "trades": 208971
      },
      {
        "open_time_utc": "2026-10-25T12:00+00:00",
        "open": 80580.97,
        "high": 80800.0,
        "low": 80245.0,
        "close": 80636.11,
        "quote_volume": 76669293.1660061,
        "trades": 242139
      },
      {
        "open_time_utc": "2026-10-25T16:00+00:00",
        "open": 80636.11,
        "high": 80951.57,
        "low": 80534.0,
        "close": 80567.47,
        "quote_volume": 88488455.8404299,
        "trades": 196765
      },
      {
        "open_time_utc": "2026-10-25T20:00+00:00",
        "open": 80567.47,
        "high": 80732.01,
        "low": 79845.86,
        "close": 80154.09,
        "quote_volume": 124833973.1197638,
        "trades": 432330
      },
      {
        "open_time_utc": "2026-10-26T00:00+00:00",
        "open": 80154.09,
        "high": 80386.01,
        "low": 79368.67,
        "close": 79598.02,
        "quote_volume": 213437687.8616765,
        "trades": 790080
      },
      {
        "open_time_utc": "2026-10-26T04:00+00:00",
        "open": 79598.02,
        "high": 80300.0,
        "low": 79580.01,
        "close": 80046.71,
        "quote_volume": 130014935.6562199,
        "trades": 430463
      },
      {
        "open_time_utc": "2026-10-26T08:00+00:00",
        "open": 80046.72,
        "high": 80575.45,
        "low": 79673.8,
        "close": 80416.01,
        "quote_volume": 160458038.9960861,
        "trades": 441426
      },
      {
        "open_time_utc": "2026-10-26T12:00+00:00",
        "open": 80416.0,
        "high": 80844.7,
        "low": 79451.35,
        "close": 80427.69,
        "quote_volume": 416580615.3299538,
        "trades": 908413
      },
      {
        "open_time_utc": "2026-10-26T16:00+00:00",
        "open": 80427.69,
        "high": 80553.6,
        "low": 79795.21,
        "close": 80020.01,
        "quote_volume": 189255909.8841025,
        "trades": 486397
      },
      {
        "open_time_utc": "2026-10-26T20:00+00:00",
        "open": 80020.01,
        "high": 80211.47,
        "low": 79728.57,
        "close": 80150.56,
        "quote_volume": 121246891.1318005,
        "trades": 235544
      },
      {
        "open_time_utc": "2026-10-27T00:00+00:00",
        "open": 80150.56,
        "high": 80388.37,
        "low": 79648.0,
        "close": 79819.56,
        "quote_volume": 189672325.6194487,
        "trades": 328631
      },
      {
        "open_time_utc": "2026-10-27T04:00+00:00",
        "open": 79819.56,
        "high": 80048.01,
        "low": 79558.49,
        "close": 79806.72,
        "quote_volume": 149480288.0184956,
        "trades": 246696
      },
      {
        "open_time_utc": "2026-10-27T08:00+00:00",
        "open": 79806.71,
        "high": 80162.44,
        "low": 79506.0,
        "close": 79910.01,
        "quote_volume": 117137433.9188796,
        "trades": 422001
      },
      {
        "open_time_utc": "2026-10-27T12:00+00:00",
        "open": 79910.0,
        "high": 80704.86,
        "low": 79843.11,
        "close": 80562.27,
        "quote_volume": 250266594.5275774,
        "trades": 656098
      },
      {
        "open_time_utc": "2026-10-27T16:00+00:00",
        "open": 80562.27,
        "high": 80836.01,
        "low": 80443.85,
        "close": 80817.76,
        "quote_volume": 200780676.0703286,
        "trades": 456945
      },
      {
        "open_time_utc": "2026-10-27T20:00+00:00",
        "open": 80817.75,
        "high": 81300.0,
        "low": 80638.0,
        "close": 80909.77,
        "quote_volume": 154919281.974151,
        "trades": 340574
      },
      {
        "open_time_utc": "2026-10-28T00:00+00:00",
        "open": 80909.77,
        "high": 81226.01,
        "low": 80621.22,
        "close": 81145.11,
        "quote_volume": 149503312.262131,
        "trades": 293915
      },
      {
        "open_time_utc": "2026-10-28T04:00+00:00",
        "open": 81145.11,
        "high": 81145.11,
        "low": 80858.08,
        "close": 81082.0,
        "quote_volume": 78259571.9057563,
        "trades": 152270
      },
      {
        "open_time_utc": "2026-10-28T08:00+00:00",
        "open": 81082.0,
        "high": 81823.0,
        "low": 81082.0,
        "close": 81341.96,
        "quote_volume": 170515403.4963305,
        "trades": 399270
      },
      {
        "open_time_utc": "2026-10-28T12:00+00:00",
        "open": 81341.95,
        "high": 81341.96,
        "low": 80397.14,
        "close": 80553.13,
        "quote_volume": 201453989.3095331,
        "trades": 585816
      },
      {
        "open_time_utc": "2026-10-28T16:00+00:00",
        "open": 80553.13,
        "high": 81621.17,
        "low": 80400.0,
        "close": 81585.39,
        "quote_volume": 290051800.9707129,
        "trades": 715634
      },
      {
        "open_time_utc": "2026-10-28T20:00+00:00",
        "open": 81585.39,
        "high": 81788.56,
        "low": 80986.29,
        "close": 81343.5,
        "quote_volume": 172669381.8101315,
        "trades": 397808
      },
      {
        "open_time_utc": "2026-10-29T00:00+00:00",
        "open": 81343.51,
        "high": 81380.01,
        "low": 79710.0,
        "close": 79858.01,
        "quote_volume": 188957922.6000976,
        "trades": 571368
      },
      {
        "open_time_utc": "2026-10-29T04:00+00:00",
        "open": 79858.01,
        "high": 80527.02,
        "low": 79782.0,
        "close": 79861.89,
        "quote_volume": 138082619.370991,
        "trades": 319002
      },
      {
        "open_time_utc": "2026-10-29T08:00+00:00",
        "open": 79861.89,
        "high": 80374.42,
        "low": 79852.35,
        "close": 80170.02,
        "quote_volume": 153700099.0288776,
        "trades": 381840
      },
      {
        "open_time_utc": "2026-10-29T12:00+00:00",
        "open": 80170.03,
        "high": 81900.0,
        "low": 79916.0,
        "close": 81777.74,
        "quote_volume": 327598384.9057038,
        "trades": 857209
      },
      {
        "open_time_utc": "2026-10-29T16:00+00:00",
        "open": 81778.01,
        "high": 81971.0,
        "low": 80592.0,
        "close": 80848.64,
        "quote_volume": 267025588.2618236,
        "trades": 563330
      },
      {
        "open_time_utc": "2026-10-29T20:00+00:00",
        "open": 80848.64,
        "high": 80849.95,
        "low": 77910.0,
        "close": 77991.89,
        "quote_volume": 830330137.1211771,
        "trades": 1507752
      },
      {
        "open_time_utc": "2026-10-30T00:00+00:00",
        "open": 77991.89,
        "high": 78274.09,
        "low": 76500.11,
        "close": 78235.15,
        "quote_volume": 700861225.389539,
        "trades": 1461805
      },
      {
        "open_time_utc": "2026-10-30T04:00+00:00",
        "open": 78235.15,
        "high": 78804.01,
        "low": 77927.0,
        "close": 78185.38,
        "quote_volume": 276113586.5437197,
        "trades": 552505
      },
      {
        "open_time_utc": "2026-10-30T08:00+00:00",
        "open": 78186.0,
        "high": 78241.3,
        "low": 77239.14,
        "close": 77382.01,
        "quote_volume": 308099288.9110254,
        "trades": 655196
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
    "data_quality_message": "DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_OK",
        "provider_asset_id": "BTCUSDT",
        "provider_symbol": "BTCUSDT",
        "price_usd": 77382.01,
        "pct_24h": -3.248,
        "volume_24h": 2713015877.124973,
        "last_updated": null,
        "fetched_at_utc": "2026-10-30T12:05:38+00:00",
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
        "provider_symbol": "BTC",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-10-30T12:05:38+00:00",
        "price_diff_pct": null,
        "pct_24h_diff": null,
        "volume_note": "External provider data unavailable.",
        "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
        "blocking": false,
        "identity_status": "UNCONFIRMED",
        "issues": [
          {
            "provider": "CoinGecko",
            "code": "EXTERNAL_PROVIDER_RATE_LIMITED",
            "severity": "WARNING",
            "blocking": false,
            "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
            "context": {}
          }
        ]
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
        "fetched_at_utc": "2026-10-30T12:05:38+00:00",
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
        "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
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
