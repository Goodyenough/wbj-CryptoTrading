---
created: 2026-11-20 20:06:22 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: 13f497e55d74
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-11-20 20:06:22 CST
- Run ID：`20261120_120503_d6950465`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：13f497e55d74
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-11-20T12:05:08.182000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-13.256745032185835; ETH 7d=-12.992761444542367.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- MMTUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XAUTUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=tether-gold&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- PEPEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=pepe&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=zcash&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=near&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `MMT` | `WATCH_ONLY` | 涨幅较远，只等深回调 | 0.21519 - 0.21854 | 0.11121 | 0.42817 | 0.53382 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 2 | `ETH` | `REJECT` | 回踩支撑/4h EMA 附近 | 1,721.26 - 1,741.64 | 1,692.05 | 1,902.44 | 1,978.54 或跌破 4h 关键支撑 | 4.34-6.27 | 只观察 |
| 3 | `XRP` | `REJECT` | 回踩支撑/4h EMA 附近 | 0.94749 - 0.95546 | 0.92784 | 1.0028 | 1.0429 或跌破 4h 关键支撑 | 2.17-3.87 | 只观察 |
| 4 | `BTC` | `REJECT` | 回踩支撑/4h EMA 附近 | 61,413.16 - 61,981.54 | 60,371.22 | 66,986.26 | 69,665.71 或跌破 4h 关键支撑 | 3.99-6.01 | 只观察 |
| 5 | `SOL` | `REJECT` | 回踩支撑/4h EMA 附近 | 71.2121 - 72.0154 | 69.9101 | 75.6797 | 78.7069 或跌破 4h 关键支撑 | 2.39-4.16 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `MMT` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 0.44% | 0.19 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `ETH` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.25% | 0.40 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `XRP` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.22% | 0.17 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `BTC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | n/a | n/a | EXTERNAL_PROVIDER_RATE_LIMITED, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `SOL` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.31% | 0.19 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. MMT `MMTUSDT`

![MMTUSDT evidence chart](charts/13f497e55d74_MMTUSDT.svg)

- 入选原因：涨幅较远，只等深回调；24h +23.79%，7d +115.26%，4h RSI 66.38，24h 成交额 $52.1M。
- 交易失效条件：跌破 0.1112065 或 4h 收盘重新失守关键支撑。
- 主要风险：距离支撑偏远，不能追市价；24h 振幅较大，回撤风险高；成交量突增，可能是事件驱动；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/MMT_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AMMTUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=MMT)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=MMT)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | MMTUSDT | 0.25250 | +23.79% | $52.1M | 0.00% | 0.00 pts | 2026-11-20T12:05:38+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_OK | CONFIRMED | no | momentum-3 | 0.25140 | +23.60% | $176.0M | 0.44% | 0.19 pts | 2026-11-20T12:04:56.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-20T12:05:38+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.25250 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +23.79% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +115.26% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.21476 | 判断短期趋势支撑 |
| 4h EMA50 | 0.17144 | 判断中期趋势支撑 |
| 1d EMA20 | 0.14604 | 判断日线趋势 |
| 1d EMA50 | 0.14565 | 判断日线趋势 |
| 4h RSI14 | 66.38 | 判断是否过热/过弱 |
| 4h ATR14 | 0.04529 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.11290 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 0.31770 | TP/压力参考 |
| 支撑位 | 0.21476 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.21476`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.21519 - 0.21854`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.11121`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `0.42817`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `0.53382`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-18T20:00+00:00 | 0.24750 | 0.25200 | 0.22140 | 0.22880 | $3.0M | 40745 |
| 2026-11-19T00:00+00:00 | 0.22900 | 0.25520 | 0.21120 | 0.21260 | $8.9M | 86737 |
| 2026-11-19T04:00+00:00 | 0.21270 | 0.23470 | 0.19260 | 0.19690 | $5.8M | 66727 |
| 2026-11-19T08:00+00:00 | 0.19690 | 0.20640 | 0.19260 | 0.20200 | $2.4M | 24550 |
| 2026-11-19T12:00+00:00 | 0.20200 | 0.30960 | 0.20090 | 0.27290 | $22.4M | 160549 |
| 2026-11-19T16:00+00:00 | 0.27270 | 0.31770 | 0.26900 | 0.27920 | $12.9M | 104842 |
| 2026-11-19T20:00+00:00 | 0.27880 | 0.28650 | 0.25620 | 0.26780 | $4.1M | 46278 |
| 2026-11-20T00:00+00:00 | 0.26790 | 0.27180 | 0.25260 | 0.25540 | $3.6M | 31758 |
| 2026-11-20T04:00+00:00 | 0.25510 | 0.26600 | 0.24190 | 0.24240 | $2.4M | 23729 |
| 2026-11-20T08:00+00:00 | 0.24250 | 0.27200 | 0.23640 | 0.25250 | $6.6M | 49746 |

### 2. ETH `ETHUSDT`

![ETHUSDT evidence chart](charts/13f497e55d74_ETHUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -3.62%，7d -10.74%，4h RSI 35.69，24h 成交额 $641.6M。
- 交易失效条件：跌破 1692.0527 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | ETHUSDT | 1,749.02 | -3.62% | $641.6M | 0.00% | 0.00 pts | 2026-11-20T12:05:38+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ethereum | 1,744.71 | -3.21% | $12.56B | 0.25% | 0.40 pts | 2026-11-20T12:04:56.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-20T12:05:38+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1,749.02 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -3.62% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -10.74% | 判断短线趋势是否延续 |
| 4h EMA20 | 1,786.52 | 判断短期趋势支撑 |
| 4h EMA50 | 1,860.32 | 判断中期趋势支撑 |
| 1d EMA20 | 2,016.52 | 判断日线趋势 |
| 1d EMA50 | 2,206.83 | 判断日线趋势 |
| 4h RSI14 | 35.69 | 判断是否过热/过弱 |
| 4h ATR14 | 34.0350 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 1,717.82 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1,912.00 | TP/压力参考 |
| 支撑位 | 1,717.82 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `1,717.82`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `1,721.26 - 1,741.64`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1,692.05`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1,902.44`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1,978.54`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-18T20:00+00:00 | 1,756.01 | 1,784.00 | 1,748.51 | 1,777.19 | $80.5M | 314927 |
| 2026-11-19T00:00+00:00 | 1,777.19 | 1,794.46 | 1,764.11 | 1,793.88 | $64.7M | 448430 |
| 2026-11-19T04:00+00:00 | 1,793.88 | 1,811.44 | 1,793.88 | 1,804.28 | $62.6M | 283760 |
| 2026-11-19T08:00+00:00 | 1,804.28 | 1,813.59 | 1,798.00 | 1,807.34 | $55.1M | 160939 |
| 2026-11-19T12:00+00:00 | 1,807.34 | 1,817.57 | 1,768.23 | 1,781.89 | $130.5M | 470921 |
| 2026-11-19T16:00+00:00 | 1,781.88 | 1,791.57 | 1,750.63 | 1,770.82 | $116.3M | 524198 |
| 2026-11-19T20:00+00:00 | 1,770.82 | 1,770.82 | 1,736.28 | 1,757.32 | $109.9M | 443054 |
| 2026-11-20T00:00+00:00 | 1,757.31 | 1,770.55 | 1,723.52 | 1,746.17 | $124.3M | 390906 |
| 2026-11-20T04:00+00:00 | 1,746.18 | 1,755.14 | 1,717.82 | 1,752.78 | $103.3M | 310106 |
| 2026-11-20T08:00+00:00 | 1,752.77 | 1,763.33 | 1,743.10 | 1,749.02 | $58.8M | 284882 |

### 3. XRP `XRPUSDT`

![XRPUSDT evidence chart](charts/13f497e55d74_XRPUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -3.78%，7d -6.59%，4h RSI 40.45，24h 成交额 $118.7M。
- 交易失效条件：跌破 0.927842 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/XRP_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AXRPUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=XRP)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=XRP)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | XRPUSDT | 0.95260 | -3.78% | $118.7M | 0.00% | 0.00 pts | 2026-11-20T12:05:38+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ripple | 0.95050 | -3.61% | $1.80B | 0.22% | 0.17 pts | 2026-11-20T12:04:56.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-20T12:05:38+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.95260 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -3.78% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -6.59% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.97011 | 判断短期趋势支撑 |
| 4h EMA50 | 0.99669 | 判断中期趋势支撑 |
| 1d EMA20 | 1.0782 | 判断日线趋势 |
| 1d EMA50 | 1.1988 | 判断日线趋势 |
| 4h RSI14 | 40.45 | 判断是否过热/过弱 |
| 4h ATR14 | 0.02055 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.94560 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1.0078 | TP/压力参考 |
| 支撑位 | 0.94560 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.94560`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.94749 - 0.95546`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.92784`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1.0028`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1.0429`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-18T20:00+00:00 | 0.96700 | 0.97370 | 0.95570 | 0.96770 | $13.1M | 58072 |
| 2026-11-19T00:00+00:00 | 0.96770 | 0.97040 | 0.95480 | 0.96920 | $18.4M | 66439 |
| 2026-11-19T04:00+00:00 | 0.96930 | 0.98570 | 0.96890 | 0.98320 | $12.2M | 50507 |
| 2026-11-19T08:00+00:00 | 0.98320 | 0.99410 | 0.98010 | 0.98920 | $8.8M | 46427 |
| 2026-11-19T12:00+00:00 | 0.98930 | 0.99780 | 0.96480 | 0.96960 | $38.7M | 112521 |
| 2026-11-19T16:00+00:00 | 0.96960 | 0.98050 | 0.96070 | 0.96740 | $18.5M | 79729 |
| 2026-11-19T20:00+00:00 | 0.96730 | 0.96810 | 0.95270 | 0.96040 | $17.1M | 63768 |
| 2026-11-20T00:00+00:00 | 0.96040 | 0.96930 | 0.94770 | 0.96340 | $17.5M | 66152 |
| 2026-11-20T04:00+00:00 | 0.96340 | 0.97320 | 0.95550 | 0.96540 | $15.9M | 57280 |
| 2026-11-20T08:00+00:00 | 0.96530 | 0.96850 | 0.95150 | 0.95260 | $10.7M | 38113 |

### 4. BTC `BTCUSDT`

![BTCUSDT evidence chart](charts/13f497e55d74_BTCUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -3.48%，7d -10.69%，4h RSI 28.77，24h 成交额 $1.46B。
- 交易失效条件：跌破 60371.221 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | BTCUSDT | 61,808.00 | -3.48% | $1.46B | 0.00% | 0.00 pts | 2026-11-20T12:05:38+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-20T12:05:38+00:00 | EXTERNAL_PROVIDER_RATE_LIMITED | Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429 |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-20T12:05:38+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 61,808.00 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -3.48% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -10.69% | 判断短线趋势是否延续 |
| 4h EMA20 | 63,361.61 | 判断短期趋势支撑 |
| 4h EMA50 | 65,899.78 | 判断中期趋势支撑 |
| 1d EMA20 | 70,569.90 | 判断日线趋势 |
| 1d EMA50 | 75,175.59 | 判断日线趋势 |
| 4h RSI14 | 28.77 | 判断是否过热/过弱 |
| 4h ATR14 | 987.08 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 61,290.58 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 67,322.87 | TP/压力参考 |
| 支撑位 | 61,290.58 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `61,290.58`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `61,413.16 - 61,981.54`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `60,371.22`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `66,986.26`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `69,665.71`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-18T20:00+00:00 | 62,747.22 | 63,300.00 | 62,062.97 | 63,068.22 | $194.1M | 429728 |
| 2026-11-19T00:00+00:00 | 63,068.21 | 63,299.99 | 62,388.72 | 63,205.64 | $181.6M | 1009527 |
| 2026-11-19T04:00+00:00 | 63,205.65 | 63,879.00 | 63,204.00 | 63,737.63 | $135.3M | 482093 |
| 2026-11-19T08:00+00:00 | 63,737.62 | 64,080.80 | 63,565.52 | 63,947.59 | $134.6M | 267834 |
| 2026-11-19T12:00+00:00 | 63,947.59 | 64,080.00 | 62,780.07 | 63,103.30 | $226.2M | 597190 |
| 2026-11-19T16:00+00:00 | 63,103.30 | 63,408.62 | 62,227.80 | 62,372.01 | $260.8M | 623914 |
| 2026-11-19T20:00+00:00 | 62,372.01 | 62,467.25 | 61,428.26 | 61,986.73 | $312.7M | 643391 |
| 2026-11-20T00:00+00:00 | 61,986.73 | 62,639.52 | 61,290.58 | 62,156.32 | $280.3M | 747579 |
| 2026-11-20T04:00+00:00 | 62,156.32 | 62,156.32 | 61,389.05 | 61,858.96 | $220.2M | 623483 |
| 2026-11-20T08:00+00:00 | 61,858.95 | 62,341.94 | 61,552.00 | 61,808.00 | $158.7M | 429338 |

### 5. SOL `SOLUSDT`

![SOLUSDT evidence chart](charts/13f497e55d74_SOLUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -4.33%，7d -11.03%，4h RSI 29.84，24h 成交额 $186.1M。
- 交易失效条件：跌破 69.910127 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | SOLUSDT | 71.8000 | -4.33% | $186.1M | 0.00% | 0.00 pts | 2026-11-20T12:05:38+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | solana | 71.5800 | -4.15% | $2.51B | 0.31% | 0.19 pts | 2026-11-20T12:04:56.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-20T12:05:38+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 71.8000 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -4.33% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -11.03% | 判断短线趋势是否延续 |
| 4h EMA20 | 73.4583 | 判断短期趋势支撑 |
| 4h EMA50 | 75.7473 | 判断中期趋势支撑 |
| 1d EMA20 | 82.6985 | 判断日线趋势 |
| 1d EMA50 | 92.2612 | 判断日线趋势 |
| 4h RSI14 | 29.84 | 判断是否过热/过弱 |
| 4h ATR14 | 1.4814 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 71.0700 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 76.0600 | TP/压力参考 |
| 支撑位 | 71.0700 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `71.0700`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `71.2121 - 72.0154`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `69.9101`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `75.6797`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `78.7069`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-18T20:00+00:00 | 73.1100 | 73.9800 | 72.3200 | 73.6400 | $21.0M | 83669 |
| 2026-11-19T00:00+00:00 | 73.6300 | 74.2900 | 72.8900 | 74.2400 | $22.5M | 108970 |
| 2026-11-19T04:00+00:00 | 74.2400 | 75.3300 | 74.2300 | 74.9400 | $16.7M | 80080 |
| 2026-11-19T08:00+00:00 | 74.9400 | 75.0800 | 74.2700 | 74.8500 | $12.8M | 55680 |
| 2026-11-19T12:00+00:00 | 74.8500 | 75.6500 | 73.5100 | 73.5700 | $39.3M | 142908 |
| 2026-11-19T16:00+00:00 | 73.5600 | 74.6900 | 72.6700 | 73.5800 | $37.7M | 148946 |
| 2026-11-19T20:00+00:00 | 73.5700 | 73.6000 | 72.1000 | 73.1500 | $30.3M | 111829 |
| 2026-11-20T00:00+00:00 | 73.1500 | 73.5600 | 71.5900 | 72.9000 | $42.0M | 149739 |
| 2026-11-20T04:00+00:00 | 72.9100 | 72.9300 | 71.8900 | 72.6700 | $21.1M | 85796 |
| 2026-11-20T08:00+00:00 | 72.6600 | 72.8500 | 71.6600 | 71.8000 | $15.8M | 66993 |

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
    "price": 0.2525,
    "score": 55.74284307973697,
    "setup": "涨幅较远，只等深回调",
    "verdict": "只观察",
    "entry_low": 0.21518500500627413,
    "entry_high": 0.21853571428571428,
    "stop_loss": 0.1112065,
    "take_profit_1": 0.4281680789379826,
    "take_profit_2": 0.5338219385839769,
    "risk_reward_1": 1.9999999999999998,
    "risk_reward_2": 3.0000000000000004,
    "pct_24h": 23.791,
    "pct_3d": 121.10332749562174,
    "pct_7d": 115.26001705029839,
    "quote_volume_24h": 52135942.84625,
    "trades_24h": 417608,
    "high_low_range_24h": 56.81145113524184,
    "rsi_1h": 37.304452466907335,
    "rsi_4h": 66.38166894664843,
    "ema20_4h": 0.21475549401823765,
    "ema50_4h": 0.1714406349672015,
    "ema20_1d": 0.1460418270083373,
    "ema50_1d": 0.1456472513087267,
    "atr_4h": 0.045285714285714276,
    "macd_hist_4h": 0.0013799841599301602,
    "volume_ratio_24h": 4.098745035608645,
    "support_level": 0.21475549401823765,
    "recent_low_4h_18": 0.1129,
    "recent_high_4h_36": 0.3177,
    "distance_to_support_pct": 17.57557177026492,
    "binance_trade_url": "https://www.binance.com/en/trade/MMT_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AMMTUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=MMT",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=MMT",
    "invalidation": "跌破 0.1112065 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-19T12:00+00:00",
        "open": 0.202,
        "high": 0.3096,
        "low": 0.2009,
        "close": 0.2729,
        "quote_volume": 22446102.48403,
        "trades": 160549
      },
      {
        "open_time_utc": "2026-11-19T16:00+00:00",
        "open": 0.2727,
        "high": 0.3177,
        "low": 0.269,
        "close": 0.2792,
        "quote_volume": 12886634.05049,
        "trades": 104842
      },
      {
        "open_time_utc": "2026-11-19T20:00+00:00",
        "open": 0.2788,
        "high": 0.2865,
        "low": 0.2562,
        "close": 0.2678,
        "quote_volume": 4116732.47872,
        "trades": 46278
      },
      {
        "open_time_utc": "2026-11-20T00:00+00:00",
        "open": 0.2679,
        "high": 0.2718,
        "low": 0.2526,
        "close": 0.2554,
        "quote_volume": 3605577.91395,
        "trades": 31758
      },
      {
        "open_time_utc": "2026-11-20T04:00+00:00",
        "open": 0.2551,
        "high": 0.266,
        "low": 0.2419,
        "close": 0.2424,
        "quote_volume": 2402276.27727,
        "trades": 23729
      },
      {
        "open_time_utc": "2026-11-20T08:00+00:00",
        "open": 0.2425,
        "high": 0.272,
        "low": 0.2364,
        "close": 0.2525,
        "quote_volume": 6560723.99309,
        "trades": 49746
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
    "data_quality_message": "BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_ERROR",
        "provider_asset_id": "MMTUSDT",
        "provider_symbol": "MMTUSDT",
        "price_usd": 0.2525,
        "pct_24h": 23.791,
        "volume_24h": 52135942.84625,
        "last_updated": null,
        "fetched_at_utc": "2026-11-20T12:05:38+00:00",
        "price_diff_pct": 0.0,
        "pct_24h_diff": 0.0,
        "volume_note": "Binance USDT spot 24h quoteVolume.",
        "message": "[BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.",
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
              "row_index": 113,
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
              "interval": "1h",
              "row_index": 147,
              "open_time": 1795100400000,
              "range_pct": 40.34451495920217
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
              "row_index": 106,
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
              "interval": "4h",
              "row_index": 114,
              "open_time": 1795089600000,
              "range_pct": 54.10652065704331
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
              "row_index": 67,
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
              "row_index": 68,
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
              "row_index": 178,
              "open_time": 1794960000000,
              "range_pct": 112.84748309541696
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
              "open_time": 1795046400000,
              "range_pct": 64.95327102803739
            }
          }
        ]
      },
      {
        "provider": "CoinGecko",
        "status": "DATA_OK",
        "provider_asset_id": "momentum-3",
        "provider_symbol": "MMT",
        "price_usd": 0.251401,
        "pct_24h": 23.60247,
        "volume_24h": 175991684.0,
        "last_updated": "2026-11-20T12:04:56.000Z",
        "fetched_at_utc": "2026-11-20T12:05:38+00:00",
        "price_diff_pct": 0.4352475247524818,
        "pct_24h_diff": 0.1885300000000001,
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
        "fetched_at_utc": "2026-11-20T12:05:38+00:00",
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
          "row_index": 113,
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
          "interval": "1h",
          "row_index": 147,
          "open_time": 1795100400000,
          "range_pct": 40.34451495920217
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
          "row_index": 106,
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
          "interval": "4h",
          "row_index": 114,
          "open_time": 1795089600000,
          "range_pct": 54.10652065704331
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
          "row_index": 67,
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
          "row_index": 68,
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
          "row_index": 178,
          "open_time": 1794960000000,
          "range_pct": 112.84748309541696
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
          "open_time": 1795046400000,
          "range_pct": 64.95327102803739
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
    "symbol": "ETHUSDT",
    "base_asset": "ETH",
    "price": 1749.02,
    "score": 4.534093070869314,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 1721.2556399999999,
    "entry_high": 1741.6444999999999,
    "stop_loss": 1692.0527,
    "take_profit_1": 1902.44,
    "take_profit_2": 1978.5376,
    "risk_reward_1": 4.340135648648642,
    "risk_reward_2": 6.271675748914225,
    "pct_24h": -3.619,
    "pct_3d": -4.083400969574658,
    "pct_7d": -10.73878250928837,
    "quote_volume_24h": 641598748.095058,
    "trades_24h": 2422876,
    "high_low_range_24h": 5.806778358617315,
    "rsi_1h": 52.82000608087567,
    "rsi_4h": 35.69025285481236,
    "ema20_4h": 1786.5224099353443,
    "ema50_4h": 1860.3226482813925,
    "ema20_1d": 2016.521718706132,
    "ema50_1d": 2206.826613136619,
    "atr_4h": 34.03500000000002,
    "macd_hist_4h": 0.3355276562120544,
    "volume_ratio_24h": 0.9998174860880096,
    "support_level": 1717.82,
    "recent_low_4h_18": 1717.82,
    "recent_high_4h_36": 1912.0,
    "distance_to_support_pct": 1.8162554866051117,
    "binance_trade_url": "https://www.binance.com/en/trade/ETH_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ETH",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ETH",
    "invalidation": "跌破 1692.0527 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-14T12:00+00:00",
        "open": 1910.48,
        "high": 1912.0,
        "low": 1824.46,
        "close": 1841.23,
        "quote_volume": 200985542.836221,
        "trades": 800201
      },
      {
        "open_time_utc": "2026-11-14T16:00+00:00",
        "open": 1841.22,
        "high": 1858.25,
        "low": 1811.29,
        "close": 1835.09,
        "quote_volume": 152339603.367459,
        "trades": 635093
      },
      {
        "open_time_utc": "2026-11-14T20:00+00:00",
        "open": 1835.09,
        "high": 1839.68,
        "low": 1729.16,
        "close": 1769.2,
        "quote_volume": 243063379.764447,
        "trades": 699778
      },
      {
        "open_time_utc": "2026-11-15T00:00+00:00",
        "open": 1769.28,
        "high": 1834.41,
        "low": 1711.08,
        "close": 1818.81,
        "quote_volume": 282229437.036459,
        "trades": 1362513
      },
      {
        "open_time_utc": "2026-11-15T04:00+00:00",
        "open": 1818.86,
        "high": 1823.56,
        "low": 1773.13,
        "close": 1782.25,
        "quote_volume": 99702218.907632,
        "trades": 504015
      },
      {
        "open_time_utc": "2026-11-15T08:00+00:00",
        "open": 1782.23,
        "high": 1845.18,
        "low": 1777.45,
        "close": 1823.69,
        "quote_volume": 131322773.963983,
        "trades": 666532
      },
      {
        "open_time_utc": "2026-11-15T12:00+00:00",
        "open": 1823.7,
        "high": 1841.28,
        "low": 1794.43,
        "close": 1810.73,
        "quote_volume": 103975107.750384,
        "trades": 444541
      },
      {
        "open_time_utc": "2026-11-15T16:00+00:00",
        "open": 1810.73,
        "high": 1830.75,
        "low": 1803.05,
        "close": 1824.37,
        "quote_volume": 107221392.177362,
        "trades": 398029
      },
      {
        "open_time_utc": "2026-11-15T20:00+00:00",
        "open": 1824.37,
        "high": 1842.85,
        "low": 1814.0,
        "close": 1835.35,
        "quote_volume": 84708000.757442,
        "trades": 336621
      },
      {
        "open_time_utc": "2026-11-16T00:00+00:00",
        "open": 1835.35,
        "high": 1838.77,
        "low": 1803.63,
        "close": 1827.77,
        "quote_volume": 75757729.049456,
        "trades": 511291
      },
      {
        "open_time_utc": "2026-11-16T04:00+00:00",
        "open": 1827.78,
        "high": 1831.0,
        "low": 1804.89,
        "close": 1821.5,
        "quote_volume": 63242796.9408,
        "trades": 329002
      },
      {
        "open_time_utc": "2026-11-16T08:00+00:00",
        "open": 1821.51,
        "high": 1821.62,
        "low": 1791.41,
        "close": 1806.14,
        "quote_volume": 70805357.390926,
        "trades": 388027
      },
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
        "price_usd": 1749.02,
        "pct_24h": -3.619,
        "volume_24h": 641598748.095058,
        "last_updated": null,
        "fetched_at_utc": "2026-11-20T12:05:38+00:00",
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
        "price_usd": 1744.71,
        "pct_24h": -3.2144,
        "volume_24h": 12555070426.0,
        "last_updated": "2026-11-20T12:04:56.000Z",
        "fetched_at_utc": "2026-11-20T12:05:38+00:00",
        "price_diff_pct": 0.24642371156418713,
        "pct_24h_diff": 0.4046000000000003,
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
        "fetched_at_utc": "2026-11-20T12:05:38+00:00",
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
    "symbol": "XRPUSDT",
    "base_asset": "XRP",
    "price": 0.9526,
    "score": 1.3125483430201115,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 0.9474912,
    "entry_high": 0.9554577999999999,
    "stop_loss": 0.9278420000000001,
    "take_profit_1": 1.002761,
    "take_profit_2": 1.04287144,
    "risk_reward_1": 2.170168200571253,
    "risk_reward_2": 3.867425790754271,
    "pct_24h": -3.779,
    "pct_3d": -1.9958847736625485,
    "pct_7d": -6.589527358305558,
    "quote_volume_24h": 118667889.20703,
    "trades_24h": 418568,
    "high_low_range_24h": 5.28648306426085,
    "rsi_1h": 49.214659685863886,
    "rsi_4h": 40.450310559006226,
    "ema20_4h": 0.9701102907617143,
    "ema50_4h": 0.996685548323458,
    "ema20_1d": 1.0781739654193272,
    "ema50_1d": 1.1988213235381344,
    "atr_4h": 0.020549999999999995,
    "macd_hist_4h": -0.0007253211343289838,
    "volume_ratio_24h": 0.903035389262217,
    "support_level": 0.9456,
    "recent_low_4h_18": 0.9456,
    "recent_high_4h_36": 1.0078,
    "distance_to_support_pct": 0.7402707275803833,
    "binance_trade_url": "https://www.binance.com/en/trade/XRP_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AXRPUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=XRP",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=XRP",
    "invalidation": "跌破 0.927842 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
        "provider_asset_id": "XRPUSDT",
        "provider_symbol": "XRPUSDT",
        "price_usd": 0.9526,
        "pct_24h": -3.779,
        "volume_24h": 118667889.20703,
        "last_updated": null,
        "fetched_at_utc": "2026-11-20T12:05:38+00:00",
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
        "price_usd": 0.950498,
        "pct_24h": -3.60701,
        "volume_24h": 1804942037.0,
        "last_updated": "2026-11-20T12:04:56.000Z",
        "fetched_at_utc": "2026-11-20T12:05:38+00:00",
        "price_diff_pct": 0.22065924837287929,
        "pct_24h_diff": 0.1719900000000001,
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
        "fetched_at_utc": "2026-11-20T12:05:38+00:00",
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
    "price": 61808.0,
    "score": -2.904051399370644,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 61413.16116,
    "entry_high": 61981.5375,
    "stop_loss": 60371.2213,
    "take_profit_1": 66986.25564999999,
    "take_profit_2": 69665.70587599999,
    "risk_reward_1": 3.988232056297004,
    "risk_reward_2": 6.008738497141936,
    "pct_24h": -3.481,
    "pct_3d": -5.004303455059633,
    "pct_7d": -10.68770811550024,
    "quote_volume_24h": 1459149700.0787396,
    "trades_24h": 3682057,
    "high_low_range_24h": 4.55113983258113,
    "rsi_1h": 52.892522439640764,
    "rsi_4h": 28.77308161833261,
    "ema20_4h": 63361.61391779036,
    "ema50_4h": 65899.77597370798,
    "ema20_1d": 70569.89599727165,
    "ema50_1d": 75175.58501534259,
    "atr_4h": 987.0821428571425,
    "macd_hist_4h": -23.823627364111417,
    "volume_ratio_24h": 0.9139397375744103,
    "support_level": 61290.58,
    "recent_low_4h_18": 61290.58,
    "recent_high_4h_36": 67322.87,
    "distance_to_support_pct": 0.8442080332736301,
    "binance_trade_url": "https://www.binance.com/en/trade/BTC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BTC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BTC",
    "invalidation": "跌破 60371.221 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-14T12:00+00:00",
        "open": 67272.79,
        "high": 67322.87,
        "low": 65066.66,
        "close": 65742.01,
        "quote_volume": 534265883.3019812,
        "trades": 1635734
      },
      {
        "open_time_utc": "2026-11-14T16:00+00:00",
        "open": 65742.0,
        "high": 66189.88,
        "low": 65000.0,
        "close": 65727.61,
        "quote_volume": 298453554.7141606,
        "trades": 1565037
      },
      {
        "open_time_utc": "2026-11-14T20:00+00:00",
        "open": 65727.61,
        "high": 65884.01,
        "low": 63320.0,
        "close": 64150.0,
        "quote_volume": 574696735.6349636,
        "trades": 1658069
      },
      {
        "open_time_utc": "2026-11-15T00:00+00:00",
        "open": 64150.01,
        "high": 65595.77,
        "low": 62006.0,
        "close": 64825.99,
        "quote_volume": 730142413.5849757,
        "trades": 2646996
      },
      {
        "open_time_utc": "2026-11-15T04:00+00:00",
        "open": 64826.0,
        "high": 65169.23,
        "low": 63777.0,
        "close": 64012.6,
        "quote_volume": 212869420.9514101,
        "trades": 1024711
      },
      {
        "open_time_utc": "2026-11-15T08:00+00:00",
        "open": 64012.59,
        "high": 66132.01,
        "low": 63873.26,
        "close": 65351.0,
        "quote_volume": 342627594.7562711,
        "trades": 1271313
      },
      {
        "open_time_utc": "2026-11-15T12:00+00:00",
        "open": 65351.0,
        "high": 65800.75,
        "low": 64456.01,
        "close": 64748.3,
        "quote_volume": 209237190.8833078,
        "trades": 1161818
      },
      {
        "open_time_utc": "2026-11-15T16:00+00:00",
        "open": 64748.3,
        "high": 65230.23,
        "low": 64257.65,
        "close": 64947.43,
        "quote_volume": 201045764.6514118,
        "trades": 748221
      },
      {
        "open_time_utc": "2026-11-15T20:00+00:00",
        "open": 64947.43,
        "high": 65508.86,
        "low": 64700.0,
        "close": 65351.05,
        "quote_volume": 188435595.9282818,
        "trades": 542426
      },
      {
        "open_time_utc": "2026-11-16T00:00+00:00",
        "open": 65351.05,
        "high": 65392.01,
        "low": 64530.12,
        "close": 65113.92,
        "quote_volume": 247975243.6071937,
        "trades": 1008392
      },
      {
        "open_time_utc": "2026-11-16T04:00+00:00",
        "open": 65113.93,
        "high": 65190.0,
        "low": 64294.11,
        "close": 64995.12,
        "quote_volume": 197567416.5852506,
        "trades": 665504
      },
      {
        "open_time_utc": "2026-11-16T08:00+00:00",
        "open": 64995.13,
        "high": 64995.28,
        "low": 64128.0,
        "close": 64448.32,
        "quote_volume": 204421263.1103474,
        "trades": 682758
      },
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
        "price_usd": 61808.0,
        "pct_24h": -3.481,
        "volume_24h": 1459149700.0787396,
        "last_updated": null,
        "fetched_at_utc": "2026-11-20T12:05:38+00:00",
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
        "fetched_at_utc": "2026-11-20T12:05:38+00:00",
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
        "fetched_at_utc": "2026-11-20T12:05:38+00:00",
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
  },
  {
    "rank": 5,
    "symbol": "SOLUSDT",
    "base_asset": "SOL",
    "price": 71.8,
    "score": -6.970781772408532,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 71.21213999999999,
    "entry_high": 72.01539999999999,
    "stop_loss": 69.91012714285714,
    "take_profit_1": 75.6797,
    "take_profit_2": 78.706888,
    "risk_reward_1": 2.3866093664835963,
    "risk_reward_2": 4.163500566014024,
    "pct_24h": -4.335,
    "pct_3d": -2.5383466811456534,
    "pct_7d": -11.028500619578697,
    "quote_volume_24h": 186062575.87,
    "trades_24h": 707501,
    "high_low_range_24h": 5.878236529041292,
    "rsi_1h": 46.63608562691133,
    "rsi_4h": 29.83870967741936,
    "ema20_4h": 73.45831659590218,
    "ema50_4h": 75.74732254949834,
    "ema20_1d": 82.69850738370441,
    "ema50_1d": 92.26121959096804,
    "atr_4h": 1.481428571428572,
    "macd_hist_4h": -0.05776909367434918,
    "volume_ratio_24h": 0.7662628614680379,
    "support_level": 71.07,
    "recent_low_4h_18": 71.07,
    "recent_high_4h_36": 76.06,
    "distance_to_support_pct": 1.0271563247502558,
    "binance_trade_url": "https://www.binance.com/en/trade/SOL_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ASOLUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=SOL",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=SOL",
    "invalidation": "跌破 69.910127 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
        "price_usd": 71.8,
        "pct_24h": -4.335,
        "volume_24h": 186062575.87,
        "last_updated": null,
        "fetched_at_utc": "2026-11-20T12:05:38+00:00",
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
        "price_usd": 71.58,
        "pct_24h": -4.14932,
        "volume_24h": 2510408143.0,
        "last_updated": "2026-11-20T12:04:56.000Z",
        "fetched_at_utc": "2026-11-20T12:05:38+00:00",
        "price_diff_pct": 0.30640668523676723,
        "pct_24h_diff": 0.18567999999999962,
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
        "fetched_at_utc": "2026-11-20T12:05:38+00:00",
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
