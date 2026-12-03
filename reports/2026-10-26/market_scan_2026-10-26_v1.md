---
created: 2026-10-26 20:06:09 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: 75e21e968639
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-10-26 20:06:09 CST
- Run ID：`20261026_120502_f9e885e4`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：75e21e968639
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-10-26T12:05:24+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-2.3891933362560347; ETH 7d=-3.337330052980736.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- ENAUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=near&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `ENA` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 0.20623 - 0.20662 | 0.18114 | 0.25699 | 0.28227 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 2 | `BNB` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 742.80 - 745.66 | 707.23 | 818.23 | 855.22 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 3 | `ZEC` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 1,210.00 - 1,230.48 | 1,101.77 | 1,457.18 | 1,575.65 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 4 | `XRP` | `REJECT` | 回踩支撑/4h EMA 附近 | 1.2571 - 1.2675 | 1.2358 | 1.3922 | 1.4479 或跌破 4h 关键支撑 | 4.89-6.99 | 只观察 |
| 5 | `SOL` | `REJECT` | 回踩支撑/4h EMA 附近 | 98.8172 - 99.6700 | 97.1407 | 108.65 | 113.00 或跌破 4h 关键支撑 | 4.47-6.54 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `ENA` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.52% | 0.10 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `BNB` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.27% | 0.05 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `ZEC` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 0.11% | 0.06 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `XRP` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.34% | 0.05 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `SOL` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.20% | 0.02 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. ENA `ENAUSDT`

![ENAUSDT evidence chart](charts/75e21e968639_ENAUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +4.58%，7d +9.40%，4h RSI 57.34，24h 成交额 $42.6M。
- 交易失效条件：跌破 0.1811415 或 4h 收盘重新失守关键支撑。
- 主要风险：BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/ENA_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AENAUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=ENA)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=ENA)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | ENAUSDT | 0.20600 | +4.58% | $42.6M | 0.00% | 0.00 pts | 2026-10-26T12:05:46+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ethena | 0.20493 | +4.48% | $483.8M | 0.52% | 0.10 pts | 2026-10-26T12:04:52.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-26T12:05:46+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.20600 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +4.58% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +9.40% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.20047 | 判断短期趋势支撑 |
| 4h EMA50 | 0.20002 | 判断中期趋势支撑 |
| 1d EMA20 | 0.20582 | 判断日线趋势 |
| 1d EMA50 | 0.19657 | 判断日线趋势 |
| 4h RSI14 | 57.34 | 判断是否过热/过弱 |
| 4h ATR14 | 0.0075642857 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.18390 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 0.22600 | TP/压力参考 |
| 支撑位 | 0.20582 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.20582`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.20623 - 0.20662`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.18114`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `0.25699`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `0.28227`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-24T20:00+00:00 | 0.18800 | 0.19670 | 0.18800 | 0.19540 | $4.0M | 25090 |
| 2026-10-25T00:00+00:00 | 0.19550 | 0.19670 | 0.19340 | 0.19610 | $3.9M | 22273 |
| 2026-10-25T04:00+00:00 | 0.19610 | 0.19730 | 0.19110 | 0.19450 | $2.7M | 19281 |
| 2026-10-25T08:00+00:00 | 0.19460 | 0.19680 | 0.18870 | 0.19620 | $2.4M | 16536 |
| 2026-10-25T12:00+00:00 | 0.19630 | 0.20540 | 0.19340 | 0.20320 | $10.0M | 40119 |
| 2026-10-25T16:00+00:00 | 0.20320 | 0.20900 | 0.20190 | 0.20740 | $5.9M | 37054 |
| 2026-10-25T20:00+00:00 | 0.20740 | 0.21160 | 0.20410 | 0.20690 | $5.5M | 43291 |
| 2026-10-26T00:00+00:00 | 0.20690 | 0.20920 | 0.20130 | 0.20310 | $6.3M | 42517 |
| 2026-10-26T04:00+00:00 | 0.20310 | 0.21140 | 0.20210 | 0.20490 | $4.4M | 30178 |
| 2026-10-26T08:00+00:00 | 0.20500 | 0.21260 | 0.20340 | 0.20600 | $10.5M | 55433 |

### 2. BNB `BNBUSDT`

![BNBUSDT evidence chart](charts/75e21e968639_BNBUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +0.00%，7d +2.06%，4h RSI 52.98，24h 成交额 $56.7M。
- 交易失效条件：跌破 707.23 或 4h 收盘重新失守关键支撑。
- 主要风险：BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/BNB_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ABNBUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=BNB)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=BNB)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | BNBUSDT | 743.43 | +0.00% | $56.7M | 0.00% | 0.00 pts | 2026-10-26T12:05:46+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | binancecoin | 741.40 | -0.05% | $676.5M | 0.27% | 0.05 pts | 2026-10-26T12:04:52.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-26T12:05:46+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 743.43 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +0.00% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +2.06% | 判断短线趋势是否延续 |
| 4h EMA20 | 739.33 | 判断短期趋势支撑 |
| 4h EMA50 | 737.68 | 判断中期趋势支撑 |
| 1d EMA20 | 741.31 | 判断日线趋势 |
| 1d EMA50 | 734.06 | 判断日线趋势 |
| 4h RSI14 | 52.98 | 判断是否过热/过弱 |
| 4h ATR14 | 8.3814 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 718.00 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 751.86 | TP/压力参考 |
| 支撑位 | 741.31 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `741.31`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `742.80 - 745.66`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `707.23`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `818.23`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `855.22`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-24T20:00+00:00 | 730.17 | 740.00 | 730.17 | 740.00 | $7.2M | 48420 |
| 2026-10-25T00:00+00:00 | 740.00 | 746.60 | 738.82 | 745.47 | $13.4M | 87440 |
| 2026-10-25T04:00+00:00 | 745.48 | 748.65 | 741.65 | 744.49 | $14.8M | 72772 |
| 2026-10-25T08:00+00:00 | 744.50 | 744.70 | 735.38 | 743.54 | $12.2M | 97073 |
| 2026-10-25T12:00+00:00 | 743.54 | 743.54 | 735.82 | 742.69 | $7.9M | 76128 |
| 2026-10-25T16:00+00:00 | 742.70 | 744.18 | 740.49 | 742.28 | $7.1M | 51947 |
| 2026-10-25T20:00+00:00 | 742.29 | 742.95 | 735.58 | 738.69 | $5.8M | 48835 |
| 2026-10-26T00:00+00:00 | 738.68 | 742.86 | 734.08 | 736.55 | $12.0M | 115867 |
| 2026-10-26T04:00+00:00 | 736.55 | 743.50 | 736.26 | 738.66 | $10.2M | 98737 |
| 2026-10-26T08:00+00:00 | 738.66 | 743.93 | 732.45 | 743.43 | $13.4M | 112591 |

### 3. ZEC `ZECUSDT`

![ZECUSDT evidence chart](charts/75e21e968639_ZECUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +0.67%，7d +7.48%，4h RSI 62.33，24h 成交额 $152.7M。
- 交易失效条件：跌破 1101.7717 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/ZEC_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=ZEC)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=ZEC)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | ZECUSDT | 1,226.80 | +0.67% | $152.7M | 0.00% | 0.00 pts | 2026-10-26T12:05:46+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_OK | CONFIRMED | no | zcash | 1,225.39 | +0.61% | $686.3M | 0.11% | 0.06 pts | 2026-10-26T12:04:52.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-26T12:05:46+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1,226.80 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +0.67% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +7.48% | 判断短线趋势是否延续 |
| 4h EMA20 | 1,207.59 | 判断短期趋势支撑 |
| 4h EMA50 | 1,207.41 | 判断中期趋势支撑 |
| 1d EMA20 | 1,230.39 | 判断日线趋势 |
| 1d EMA50 | 1,192.73 | 判断日线趋势 |
| 4h RSI14 | 62.33 | 判断是否过热/过弱 |
| 4h ATR14 | 36.5593 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 1,118.55 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1,368.40 | TP/压力参考 |
| 支撑位 | 1,207.59 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `1,207.59`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `1,210.00 - 1,230.48`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1,101.77`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1,457.18`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1,575.65`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-24T20:00+00:00 | 1,190.45 | 1,213.59 | 1,190.35 | 1,208.00 | $16.0M | 46994 |
| 2026-10-25T00:00+00:00 | 1,208.01 | 1,225.90 | 1,203.71 | 1,213.00 | $19.0M | 44400 |
| 2026-10-25T04:00+00:00 | 1,213.05 | 1,225.95 | 1,185.92 | 1,197.51 | $16.9M | 46245 |
| 2026-10-25T08:00+00:00 | 1,197.51 | 1,222.23 | 1,176.48 | 1,218.82 | $16.2M | 54209 |
| 2026-10-25T12:00+00:00 | 1,218.86 | 1,223.55 | 1,196.11 | 1,210.50 | $21.8M | 63673 |
| 2026-10-25T16:00+00:00 | 1,210.55 | 1,238.96 | 1,205.19 | 1,218.55 | $23.5M | 59503 |
| 2026-10-25T20:00+00:00 | 1,218.55 | 1,225.34 | 1,184.24 | 1,213.76 | $31.5M | 83750 |
| 2026-10-26T00:00+00:00 | 1,213.71 | 1,219.79 | 1,178.00 | 1,187.05 | $31.7M | 132393 |
| 2026-10-26T04:00+00:00 | 1,187.05 | 1,220.40 | 1,185.99 | 1,200.36 | $19.3M | 70172 |
| 2026-10-26T08:00+00:00 | 1,200.33 | 1,242.14 | 1,191.91 | 1,226.80 | $24.9M | 87035 |

### 4. XRP `XRPUSDT`

![XRPUSDT evidence chart](charts/75e21e968639_XRPUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -0.42%，7d -1.26%，4h RSI 51.33，24h 成交额 $87.9M。
- 交易失效条件：跌破 1.235781 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | XRPUSDT | 1.2944 | -0.42% | $87.9M | 0.00% | 0.00 pts | 2026-10-26T12:05:46+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ripple | 1.2900 | -0.46% | $1.15B | 0.34% | 0.05 pts | 2026-10-26T12:04:52.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-26T12:05:46+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1.2944 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -0.42% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -1.26% | 判断短线趋势是否延续 |
| 4h EMA20 | 1.2984 | 判断短期趋势支撑 |
| 4h EMA50 | 1.3123 | 判断中期趋势支撑 |
| 1d EMA20 | 1.3485 | 判断日线趋势 |
| 1d EMA50 | 1.3650 | 判断日线趋势 |
| 4h RSI14 | 51.33 | 判断是否过热/过弱 |
| 4h ATR14 | 0.01846 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 1.2546 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1.3992 | TP/压力参考 |
| 支撑位 | 1.2546 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `1.2546`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `1.2571 - 1.2675`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1.2358`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1.3922`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1.4479`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-24T20:00+00:00 | 1.2888 | 1.3016 | 1.2888 | 1.2996 | $11.8M | 53027 |
| 2026-10-25T00:00+00:00 | 1.2996 | 1.3133 | 1.2985 | 1.3112 | $15.1M | 62990 |
| 2026-10-25T04:00+00:00 | 1.3112 | 1.3159 | 1.2944 | 1.3019 | $13.6M | 54313 |
| 2026-10-25T08:00+00:00 | 1.3019 | 1.3035 | 1.2891 | 1.3001 | $12.5M | 67630 |
| 2026-10-25T12:00+00:00 | 1.3001 | 1.3026 | 1.2921 | 1.3002 | $9.9M | 53500 |
| 2026-10-25T16:00+00:00 | 1.3002 | 1.3109 | 1.2974 | 1.3002 | $10.4M | 46203 |
| 2026-10-25T20:00+00:00 | 1.3002 | 1.3032 | 1.2852 | 1.2962 | $13.4M | 70945 |
| 2026-10-26T00:00+00:00 | 1.2961 | 1.3006 | 1.2733 | 1.2776 | $24.5M | 120982 |
| 2026-10-26T04:00+00:00 | 1.2777 | 1.2940 | 1.2772 | 1.2788 | $13.3M | 72260 |
| 2026-10-26T08:00+00:00 | 1.2788 | 1.2968 | 1.2734 | 1.2944 | $16.4M | 84449 |

### 5. SOL `SOLUSDT`

![SOLUSDT evidence chart](charts/75e21e968639_SOLUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +0.41%，7d -3.40%，4h RSI 45.33，24h 成交额 $126.3M。
- 交易失效条件：跌破 97.1407 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | SOLUSDT | 101.71 | +0.41% | $126.3M | 0.00% | 0.00 pts | 2026-10-26T12:05:46+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | solana | 101.51 | +0.38% | $1.93B | 0.20% | 0.02 pts | 2026-10-26T12:04:52.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-26T12:05:46+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 101.71 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +0.41% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -3.40% | 判断短线趋势是否延续 |
| 4h EMA20 | 102.12 | 判断短期趋势支撑 |
| 4h EMA50 | 103.67 | 判断中期趋势支撑 |
| 1d EMA20 | 106.61 | 判断日线趋势 |
| 1d EMA50 | 106.19 | 判断日线趋势 |
| 4h RSI14 | 45.33 | 判断是否过热/过弱 |
| 4h ATR14 | 1.5000 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 98.6200 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 109.20 | TP/压力参考 |
| 支撑位 | 98.6200 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `98.6200`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `98.8172 - 99.6700`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `97.1407`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `108.65`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `113.00`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-24T20:00+00:00 | 101.17 | 102.60 | 101.12 | 102.38 | $13.5M | 40203 |
| 2026-10-25T00:00+00:00 | 102.37 | 102.73 | 102.18 | 102.43 | $12.5M | 32972 |
| 2026-10-25T04:00+00:00 | 102.43 | 102.77 | 101.22 | 101.64 | $11.1M | 36821 |
| 2026-10-25T08:00+00:00 | 101.64 | 101.66 | 100.37 | 101.33 | $15.6M | 53532 |
| 2026-10-25T12:00+00:00 | 101.33 | 101.88 | 100.62 | 101.63 | $21.3M | 55249 |
| 2026-10-25T16:00+00:00 | 101.63 | 102.27 | 101.29 | 101.79 | $13.1M | 39607 |
| 2026-10-25T20:00+00:00 | 101.79 | 102.08 | 100.67 | 101.40 | $19.3M | 71829 |
| 2026-10-26T00:00+00:00 | 101.39 | 101.67 | 99.8800 | 100.21 | $31.4M | 117565 |
| 2026-10-26T04:00+00:00 | 100.22 | 101.59 | 100.19 | 100.72 | $16.3M | 66354 |
| 2026-10-26T08:00+00:00 | 100.73 | 102.02 | 100.00 | 101.71 | $24.9M | 93259 |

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
    "symbol": "ENAUSDT",
    "base_asset": "ENA",
    "price": 0.206,
    "score": 58.08745877441419,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 0.2062296195286506,
    "entry_high": 0.20661799999999997,
    "stop_loss": 0.1811415,
    "take_profit_1": 0.25698842929297583,
    "take_profit_2": 0.2822707390573011,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 4.58,
    "pct_3d": 1.879327398615227,
    "pct_7d": 9.399893786510894,
    "quote_volume_24h": 42647542.563816,
    "trades_24h": 248611,
    "high_low_range_24h": 9.927611168562578,
    "rsi_1h": 50.0,
    "rsi_4h": 57.339449541284395,
    "ema20_4h": 0.20047420719535686,
    "ema50_4h": 0.2000241439079286,
    "ema20_1d": 0.20581798356152756,
    "ema50_1d": 0.19657300361459928,
    "atr_4h": 0.007564285714285718,
    "macd_hist_4h": 0.0011715289772490467,
    "volume_ratio_24h": 1.1509919719829413,
    "support_level": 0.20581798356152756,
    "recent_low_4h_18": 0.1839,
    "recent_high_4h_36": 0.226,
    "distance_to_support_pct": 0.08843563391438547,
    "binance_trade_url": "https://www.binance.com/en/trade/ENA_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AENAUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ENA",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ENA",
    "invalidation": "跌破 0.1811415 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-20T12:00+00:00",
        "open": 0.1864,
        "high": 0.203,
        "low": 0.1852,
        "close": 0.19,
        "quote_volume": 18211676.947625,
        "trades": 85395
      },
      {
        "open_time_utc": "2026-10-20T16:00+00:00",
        "open": 0.19,
        "high": 0.1964,
        "low": 0.1893,
        "close": 0.1926,
        "quote_volume": 5201894.679957,
        "trades": 32058
      },
      {
        "open_time_utc": "2026-10-20T20:00+00:00",
        "open": 0.1927,
        "high": 0.1988,
        "low": 0.1916,
        "close": 0.1961,
        "quote_volume": 3327853.278097,
        "trades": 19611
      },
      {
        "open_time_utc": "2026-10-21T00:00+00:00",
        "open": 0.196,
        "high": 0.2014,
        "low": 0.1952,
        "close": 0.1987,
        "quote_volume": 1962244.220923,
        "trades": 18440
      },
      {
        "open_time_utc": "2026-10-21T04:00+00:00",
        "open": 0.1988,
        "high": 0.2064,
        "low": 0.1985,
        "close": 0.2043,
        "quote_volume": 6820957.206999,
        "trades": 26814
      },
      {
        "open_time_utc": "2026-10-21T08:00+00:00",
        "open": 0.2043,
        "high": 0.2106,
        "low": 0.2017,
        "close": 0.2096,
        "quote_volume": 8982521.208579,
        "trades": 37275
      },
      {
        "open_time_utc": "2026-10-21T12:00+00:00",
        "open": 0.2095,
        "high": 0.2228,
        "low": 0.2051,
        "close": 0.2215,
        "quote_volume": 16645724.201246,
        "trades": 73487
      },
      {
        "open_time_utc": "2026-10-21T16:00+00:00",
        "open": 0.2214,
        "high": 0.226,
        "low": 0.2163,
        "close": 0.2173,
        "quote_volume": 11342960.857612,
        "trades": 57228
      },
      {
        "open_time_utc": "2026-10-21T20:00+00:00",
        "open": 0.2173,
        "high": 0.2189,
        "low": 0.2127,
        "close": 0.2138,
        "quote_volume": 4775403.9772,
        "trades": 22549
      },
      {
        "open_time_utc": "2026-10-22T00:00+00:00",
        "open": 0.2138,
        "high": 0.2156,
        "low": 0.2054,
        "close": 0.206,
        "quote_volume": 6636947.642353,
        "trades": 29560
      },
      {
        "open_time_utc": "2026-10-22T04:00+00:00",
        "open": 0.206,
        "high": 0.2072,
        "low": 0.1972,
        "close": 0.198,
        "quote_volume": 13001327.28974,
        "trades": 43200
      },
      {
        "open_time_utc": "2026-10-22T08:00+00:00",
        "open": 0.198,
        "high": 0.1995,
        "low": 0.1959,
        "close": 0.1986,
        "quote_volume": 4572766.244507,
        "trades": 18059
      },
      {
        "open_time_utc": "2026-10-22T12:00+00:00",
        "open": 0.1986,
        "high": 0.2038,
        "low": 0.1961,
        "close": 0.1987,
        "quote_volume": 9845125.229479,
        "trades": 39910
      },
      {
        "open_time_utc": "2026-10-22T16:00+00:00",
        "open": 0.1988,
        "high": 0.2021,
        "low": 0.1947,
        "close": 0.1998,
        "quote_volume": 5091049.20312,
        "trades": 23711
      },
      {
        "open_time_utc": "2026-10-22T20:00+00:00",
        "open": 0.1998,
        "high": 0.202,
        "low": 0.197,
        "close": 0.1983,
        "quote_volume": 2505243.141779,
        "trades": 14013
      },
      {
        "open_time_utc": "2026-10-23T00:00+00:00",
        "open": 0.1983,
        "high": 0.2021,
        "low": 0.1973,
        "close": 0.2002,
        "quote_volume": 3101718.941911,
        "trades": 18531
      },
      {
        "open_time_utc": "2026-10-23T04:00+00:00",
        "open": 0.2002,
        "high": 0.2043,
        "low": 0.1992,
        "close": 0.2004,
        "quote_volume": 4577124.08398,
        "trades": 18379
      },
      {
        "open_time_utc": "2026-10-23T08:00+00:00",
        "open": 0.2003,
        "high": 0.2025,
        "low": 0.1979,
        "close": 0.2007,
        "quote_volume": 4693730.509831,
        "trades": 17760
      },
      {
        "open_time_utc": "2026-10-23T12:00+00:00",
        "open": 0.2006,
        "high": 0.2077,
        "low": 0.1986,
        "close": 0.2071,
        "quote_volume": 9157089.79101,
        "trades": 46823
      },
      {
        "open_time_utc": "2026-10-23T16:00+00:00",
        "open": 0.207,
        "high": 0.2136,
        "low": 0.2041,
        "close": 0.2085,
        "quote_volume": 11791886.858333,
        "trades": 60972
      },
      {
        "open_time_utc": "2026-10-23T20:00+00:00",
        "open": 0.2086,
        "high": 0.21,
        "low": 0.1933,
        "close": 0.1992,
        "quote_volume": 7849265.863714,
        "trades": 39682
      },
      {
        "open_time_utc": "2026-10-24T00:00+00:00",
        "open": 0.1992,
        "high": 0.201,
        "low": 0.1943,
        "close": 0.1996,
        "quote_volume": 3224814.71839,
        "trades": 22325
      },
      {
        "open_time_utc": "2026-10-24T04:00+00:00",
        "open": 0.1996,
        "high": 0.2013,
        "low": 0.1896,
        "close": 0.1901,
        "quote_volume": 5153086.282688,
        "trades": 22739
      },
      {
        "open_time_utc": "2026-10-24T08:00+00:00",
        "open": 0.1901,
        "high": 0.1914,
        "low": 0.1887,
        "close": 0.19,
        "quote_volume": 5569435.853443,
        "trades": 26547
      },
      {
        "open_time_utc": "2026-10-24T12:00+00:00",
        "open": 0.19,
        "high": 0.1911,
        "low": 0.1845,
        "close": 0.1869,
        "quote_volume": 8116044.278359,
        "trades": 42069
      },
      {
        "open_time_utc": "2026-10-24T16:00+00:00",
        "open": 0.1869,
        "high": 0.1894,
        "low": 0.1839,
        "close": 0.1879,
        "quote_volume": 4877759.176828,
        "trades": 28843
      },
      {
        "open_time_utc": "2026-10-24T20:00+00:00",
        "open": 0.188,
        "high": 0.1967,
        "low": 0.188,
        "close": 0.1954,
        "quote_volume": 3974081.678225,
        "trades": 25090
      },
      {
        "open_time_utc": "2026-10-25T00:00+00:00",
        "open": 0.1955,
        "high": 0.1967,
        "low": 0.1934,
        "close": 0.1961,
        "quote_volume": 3928890.471323,
        "trades": 22273
      },
      {
        "open_time_utc": "2026-10-25T04:00+00:00",
        "open": 0.1961,
        "high": 0.1973,
        "low": 0.1911,
        "close": 0.1945,
        "quote_volume": 2683877.261299,
        "trades": 19281
      },
      {
        "open_time_utc": "2026-10-25T08:00+00:00",
        "open": 0.1946,
        "high": 0.1968,
        "low": 0.1887,
        "close": 0.1962,
        "quote_volume": 2412273.455477,
        "trades": 16536
      },
      {
        "open_time_utc": "2026-10-25T12:00+00:00",
        "open": 0.1963,
        "high": 0.2054,
        "low": 0.1934,
        "close": 0.2032,
        "quote_volume": 10019172.514077,
        "trades": 40119
      },
      {
        "open_time_utc": "2026-10-25T16:00+00:00",
        "open": 0.2032,
        "high": 0.209,
        "low": 0.2019,
        "close": 0.2074,
        "quote_volume": 5877744.522036,
        "trades": 37054
      },
      {
        "open_time_utc": "2026-10-25T20:00+00:00",
        "open": 0.2074,
        "high": 0.2116,
        "low": 0.2041,
        "close": 0.2069,
        "quote_volume": 5541768.119473,
        "trades": 43291
      },
      {
        "open_time_utc": "2026-10-26T00:00+00:00",
        "open": 0.2069,
        "high": 0.2092,
        "low": 0.2013,
        "close": 0.2031,
        "quote_volume": 6251352.904291,
        "trades": 42517
      },
      {
        "open_time_utc": "2026-10-26T04:00+00:00",
        "open": 0.2031,
        "high": 0.2114,
        "low": 0.2021,
        "close": 0.2049,
        "quote_volume": 4405270.260711,
        "trades": 30178
      },
      {
        "open_time_utc": "2026-10-26T08:00+00:00",
        "open": 0.205,
        "high": 0.2126,
        "low": 0.2034,
        "close": 0.206,
        "quote_volume": 10472084.959819,
        "trades": 55433
      }
    ],
    "risks": [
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
        "provider_asset_id": "ENAUSDT",
        "provider_symbol": "ENAUSDT",
        "price_usd": 0.206,
        "pct_24h": 4.58,
        "volume_24h": 42647542.563816,
        "last_updated": null,
        "fetched_at_utc": "2026-10-26T12:05:46+00:00",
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
        "provider_asset_id": "ethena",
        "provider_symbol": "ENA",
        "price_usd": 0.204932,
        "pct_24h": 4.47868,
        "volume_24h": 483805987.0,
        "last_updated": "2026-10-26T12:04:52.000Z",
        "fetched_at_utc": "2026-10-26T12:05:46+00:00",
        "price_diff_pct": 0.5184466019417406,
        "pct_24h_diff": 0.1013200000000003,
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
        "provider_symbol": "ENA",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-10-26T12:05:46+00:00",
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
    "rank": 2,
    "symbol": "BNBUSDT",
    "base_asset": "BNB",
    "price": 743.43,
    "score": 48.42903749165386,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 742.7972001235281,
    "entry_high": 745.6602899999999,
    "stop_loss": 707.23,
    "take_profit_1": 818.226235185292,
    "take_profit_2": 855.224980247056,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 0.004,
    "pct_3d": -0.3070857694577156,
    "pct_7d": 2.062025507612475,
    "quote_volume_24h": 56725675.64024,
    "trades_24h": 505748,
    "high_low_range_24h": 1.6014745033790634,
    "rsi_1h": 57.649313318428625,
    "rsi_4h": 52.983787512935415,
    "ema20_4h": 739.3301388852854,
    "ema50_4h": 737.6757296081001,
    "ema20_1d": 741.314570981565,
    "ema50_1d": 734.0633666703045,
    "atr_4h": 8.381428571428549,
    "macd_hist_4h": 0.0171894452049135,
    "volume_ratio_24h": 0.6920727414889577,
    "support_level": 741.314570981565,
    "recent_low_4h_18": 718.0,
    "recent_high_4h_36": 751.86,
    "distance_to_support_pct": 0.28536185598428965,
    "binance_trade_url": "https://www.binance.com/en/trade/BNB_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABNBUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BNB",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BNB",
    "invalidation": "跌破 707.23 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-20T12:00+00:00",
        "open": 728.69,
        "high": 741.99,
        "low": 728.37,
        "close": 734.25,
        "quote_volume": 24880354.61099,
        "trades": 160747
      },
      {
        "open_time_utc": "2026-10-20T16:00+00:00",
        "open": 734.26,
        "high": 739.63,
        "low": 733.27,
        "close": 739.08,
        "quote_volume": 10250216.82614,
        "trades": 85060
      },
      {
        "open_time_utc": "2026-10-20T20:00+00:00",
        "open": 739.09,
        "high": 743.0,
        "low": 738.44,
        "close": 741.69,
        "quote_volume": 6103147.7694,
        "trades": 42150
      },
      {
        "open_time_utc": "2026-10-21T00:00+00:00",
        "open": 741.7,
        "high": 744.52,
        "low": 739.89,
        "close": 740.37,
        "quote_volume": 9412196.59642,
        "trades": 51245
      },
      {
        "open_time_utc": "2026-10-21T04:00+00:00",
        "open": 740.37,
        "high": 748.0,
        "low": 740.21,
        "close": 747.46,
        "quote_volume": 10246057.44058,
        "trades": 60276
      },
      {
        "open_time_utc": "2026-10-21T08:00+00:00",
        "open": 747.47,
        "high": 749.99,
        "low": 745.62,
        "close": 746.77,
        "quote_volume": 13882326.87181,
        "trades": 73791
      },
      {
        "open_time_utc": "2026-10-21T12:00+00:00",
        "open": 746.78,
        "high": 750.48,
        "low": 744.0,
        "close": 749.53,
        "quote_volume": 25182170.15094,
        "trades": 137824
      },
      {
        "open_time_utc": "2026-10-21T16:00+00:00",
        "open": 749.53,
        "high": 751.86,
        "low": 747.71,
        "close": 749.01,
        "quote_volume": 12221751.46493,
        "trades": 82950
      },
      {
        "open_time_utc": "2026-10-21T20:00+00:00",
        "open": 749.01,
        "high": 751.0,
        "low": 746.04,
        "close": 746.31,
        "quote_volume": 10232462.97099,
        "trades": 64191
      },
      {
        "open_time_utc": "2026-10-22T00:00+00:00",
        "open": 746.32,
        "high": 749.75,
        "low": 740.0,
        "close": 742.11,
        "quote_volume": 17116795.48567,
        "trades": 74450
      },
      {
        "open_time_utc": "2026-10-22T04:00+00:00",
        "open": 742.1,
        "high": 742.78,
        "low": 736.77,
        "close": 737.32,
        "quote_volume": 11963611.91715,
        "trades": 66167
      },
      {
        "open_time_utc": "2026-10-22T08:00+00:00",
        "open": 737.32,
        "high": 737.63,
        "low": 730.35,
        "close": 733.12,
        "quote_volume": 14962764.31472,
        "trades": 81212
      },
      {
        "open_time_utc": "2026-10-22T12:00+00:00",
        "open": 733.12,
        "high": 735.49,
        "low": 729.76,
        "close": 731.12,
        "quote_volume": 13600679.41764,
        "trades": 114941
      },
      {
        "open_time_utc": "2026-10-22T16:00+00:00",
        "open": 731.13,
        "high": 733.49,
        "low": 725.62,
        "close": 731.93,
        "quote_volume": 11513158.43914,
        "trades": 96923
      },
      {
        "open_time_utc": "2026-10-22T20:00+00:00",
        "open": 731.93,
        "high": 733.22,
        "low": 729.29,
        "close": 731.28,
        "quote_volume": 4394871.8268,
        "trades": 46551
      },
      {
        "open_time_utc": "2026-10-23T00:00+00:00",
        "open": 731.28,
        "high": 741.0,
        "low": 730.1,
        "close": 739.92,
        "quote_volume": 9757344.87903,
        "trades": 62854
      },
      {
        "open_time_utc": "2026-10-23T04:00+00:00",
        "open": 739.93,
        "high": 746.57,
        "low": 738.53,
        "close": 744.82,
        "quote_volume": 15817461.87097,
        "trades": 71693
      },
      {
        "open_time_utc": "2026-10-23T08:00+00:00",
        "open": 744.83,
        "high": 749.27,
        "low": 743.16,
        "close": 747.7,
        "quote_volume": 27375724.99569,
        "trades": 98473
      },
      {
        "open_time_utc": "2026-10-23T12:00+00:00",
        "open": 747.71,
        "high": 750.5,
        "low": 743.0,
        "close": 748.45,
        "quote_volume": 20062669.43224,
        "trades": 118946
      },
      {
        "open_time_utc": "2026-10-23T16:00+00:00",
        "open": 748.45,
        "high": 749.15,
        "low": 740.0,
        "close": 741.53,
        "quote_volume": 15293328.11184,
        "trades": 95385
      },
      {
        "open_time_utc": "2026-10-23T20:00+00:00",
        "open": 741.53,
        "high": 743.56,
        "low": 733.1,
        "close": 739.59,
        "quote_volume": 17313973.89224,
        "trades": 65865
      },
      {
        "open_time_utc": "2026-10-24T00:00+00:00",
        "open": 739.59,
        "high": 741.53,
        "low": 734.0,
        "close": 739.97,
        "quote_volume": 8644389.03897,
        "trades": 85313
      },
      {
        "open_time_utc": "2026-10-24T04:00+00:00",
        "open": 739.97,
        "high": 741.41,
        "low": 735.34,
        "close": 735.63,
        "quote_volume": 14680276.98331,
        "trades": 52365
      },
      {
        "open_time_utc": "2026-10-24T08:00+00:00",
        "open": 735.63,
        "high": 736.15,
        "low": 731.0,
        "close": 731.76,
        "quote_volume": 15132959.08454,
        "trades": 75666
      },
      {
        "open_time_utc": "2026-10-24T12:00+00:00",
        "open": 731.76,
        "high": 733.16,
        "low": 718.0,
        "close": 721.63,
        "quote_volume": 31534187.20256,
        "trades": 157534
      },
      {
        "open_time_utc": "2026-10-24T16:00+00:00",
        "open": 721.64,
        "high": 730.74,
        "low": 720.0,
        "close": 730.16,
        "quote_volume": 7927174.85308,
        "trades": 90420
      },
      {
        "open_time_utc": "2026-10-24T20:00+00:00",
        "open": 730.17,
        "high": 740.0,
        "low": 730.17,
        "close": 740.0,
        "quote_volume": 7193355.14849,
        "trades": 48420
      },
      {
        "open_time_utc": "2026-10-25T00:00+00:00",
        "open": 740.0,
        "high": 746.6,
        "low": 738.82,
        "close": 745.47,
        "quote_volume": 13362939.41416,
        "trades": 87440
      },
      {
        "open_time_utc": "2026-10-25T04:00+00:00",
        "open": 745.48,
        "high": 748.65,
        "low": 741.65,
        "close": 744.49,
        "quote_volume": 14840096.20988,
        "trades": 72772
      },
      {
        "open_time_utc": "2026-10-25T08:00+00:00",
        "open": 744.5,
        "high": 744.7,
        "low": 735.38,
        "close": 743.54,
        "quote_volume": 12178671.98008,
        "trades": 97073
      },
      {
        "open_time_utc": "2026-10-25T12:00+00:00",
        "open": 743.54,
        "high": 743.54,
        "low": 735.82,
        "close": 742.69,
        "quote_volume": 7902304.64779,
        "trades": 76128
      },
      {
        "open_time_utc": "2026-10-25T16:00+00:00",
        "open": 742.7,
        "high": 744.18,
        "low": 740.49,
        "close": 742.28,
        "quote_volume": 7086237.22471,
        "trades": 51947
      },
      {
        "open_time_utc": "2026-10-25T20:00+00:00",
        "open": 742.29,
        "high": 742.95,
        "low": 735.58,
        "close": 738.69,
        "quote_volume": 5807565.17374,
        "trades": 48835
      },
      {
        "open_time_utc": "2026-10-26T00:00+00:00",
        "open": 738.68,
        "high": 742.86,
        "low": 734.08,
        "close": 736.55,
        "quote_volume": 11999595.10994,
        "trades": 115867
      },
      {
        "open_time_utc": "2026-10-26T04:00+00:00",
        "open": 736.55,
        "high": 743.5,
        "low": 736.26,
        "close": 738.66,
        "quote_volume": 10204875.47668,
        "trades": 98737
      },
      {
        "open_time_utc": "2026-10-26T08:00+00:00",
        "open": 738.66,
        "high": 743.93,
        "low": 732.45,
        "close": 743.43,
        "quote_volume": 13433188.62233,
        "trades": 112591
      }
    ],
    "risks": [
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
        "provider_asset_id": "BNBUSDT",
        "provider_symbol": "BNBUSDT",
        "price_usd": 743.43,
        "pct_24h": 0.004,
        "volume_24h": 56725675.64024,
        "last_updated": null,
        "fetched_at_utc": "2026-10-26T12:05:46+00:00",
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
        "price_usd": 741.4,
        "pct_24h": -0.04895,
        "volume_24h": 676493197.0,
        "last_updated": "2026-10-26T12:04:52.000Z",
        "fetched_at_utc": "2026-10-26T12:05:46+00:00",
        "price_diff_pct": 0.27305866053293154,
        "pct_24h_diff": 0.05295,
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
        "fetched_at_utc": "2026-10-26T12:05:46+00:00",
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
    "price": 1226.8,
    "score": 44.90323156609932,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 1210.000454071466,
    "entry_high": 1230.4804,
    "stop_loss": 1101.7717499999999,
    "take_profit_1": 1457.1777811071988,
    "take_profit_2": 1575.6464581429318,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 0.672,
    "pct_3d": -0.3533281890915063,
    "pct_7d": 7.478273058592655,
    "quote_volume_24h": 152669378.01071,
    "trades_24h": 495885,
    "high_low_range_24h": 5.444821731748739,
    "rsi_1h": 59.10017472335465,
    "rsi_4h": 62.32713618463228,
    "ema20_4h": 1207.585283504457,
    "ema50_4h": 1207.4145641675314,
    "ema20_1d": 1230.3931510673851,
    "ema50_1d": 1192.7309056169775,
    "atr_4h": 36.55928571428571,
    "macd_hist_4h": 1.9905887155440936,
    "volume_ratio_24h": 0.792052695185266,
    "support_level": 1207.585283504457,
    "recent_low_4h_18": 1118.55,
    "recent_high_4h_36": 1368.4,
    "distance_to_support_pct": 1.591168487891892,
    "binance_trade_url": "https://www.binance.com/en/trade/ZEC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ZEC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ZEC",
    "invalidation": "跌破 1101.7717 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-10-22T12:00+00:00",
        "open": 1250.92,
        "high": 1262.84,
        "low": 1217.19,
        "close": 1234.94,
        "quote_volume": 55439741.64534,
        "trades": 130766
      },
      {
        "open_time_utc": "2026-10-22T16:00+00:00",
        "open": 1234.86,
        "high": 1242.44,
        "low": 1187.5,
        "close": 1216.83,
        "quote_volume": 31769078.86973,
        "trades": 124209
      },
      {
        "open_time_utc": "2026-10-22T20:00+00:00",
        "open": 1216.75,
        "high": 1226.25,
        "low": 1203.74,
        "close": 1219.19,
        "quote_volume": 13025791.31855,
        "trades": 47704
      },
      {
        "open_time_utc": "2026-10-23T00:00+00:00",
        "open": 1219.49,
        "high": 1245.0,
        "low": 1211.21,
        "close": 1226.49,
        "quote_volume": 34283434.76938,
        "trades": 94321
      },
      {
        "open_time_utc": "2026-10-23T04:00+00:00",
        "open": 1226.41,
        "high": 1238.78,
        "low": 1213.24,
        "close": 1220.09,
        "quote_volume": 22512295.10297,
        "trades": 80151
      },
      {
        "open_time_utc": "2026-10-23T08:00+00:00",
        "open": 1220.09,
        "high": 1238.28,
        "low": 1198.62,
        "close": 1229.83,
        "quote_volume": 25557997.85293,
        "trades": 76968
      },
      {
        "open_time_utc": "2026-10-23T12:00+00:00",
        "open": 1229.76,
        "high": 1258.61,
        "low": 1213.76,
        "close": 1240.48,
        "quote_volume": 41344175.41642,
        "trades": 122018
      },
      {
        "open_time_utc": "2026-10-23T16:00+00:00",
        "open": 1240.67,
        "high": 1257.73,
        "low": 1223.72,
        "close": 1225.8,
        "quote_volume": 27424612.50242,
        "trades": 79319
      },
      {
        "open_time_utc": "2026-10-23T20:00+00:00",
        "open": 1225.83,
        "high": 1236.15,
        "low": 1158.36,
        "close": 1182.98,
        "quote_volume": 30784837.92187,
        "trades": 114509
      },
      {
        "open_time_utc": "2026-10-24T00:00+00:00",
        "open": 1182.98,
        "high": 1185.79,
        "low": 1162.55,
        "close": 1172.96,
        "quote_volume": 29794006.40052,
        "trades": 118033
      },
      {
        "open_time_utc": "2026-10-24T04:00+00:00",
        "open": 1172.96,
        "high": 1178.96,
        "low": 1162.19,
        "close": 1164.24,
        "quote_volume": 20349820.6536,
        "trades": 49998
      },
      {
        "open_time_utc": "2026-10-24T08:00+00:00",
        "open": 1164.24,
        "high": 1170.0,
        "low": 1142.22,
        "close": 1155.97,
        "quote_volume": 20482740.08824,
        "trades": 68740
      },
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
      }
    ],
    "risks": [
      "日线趋势未完全确认",
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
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
        "price_usd": 1226.8,
        "pct_24h": 0.672,
        "volume_24h": 152669378.01071,
        "last_updated": null,
        "fetched_at_utc": "2026-10-26T12:05:46+00:00",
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
              "row_index": 36,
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
              "row_index": 37,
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
        "price_usd": 1225.39,
        "pct_24h": 0.61113,
        "volume_24h": 686329569.0,
        "last_updated": "2026-10-26T12:04:52.000Z",
        "fetched_at_utc": "2026-10-26T12:05:46+00:00",
        "price_diff_pct": 0.11493315943917953,
        "pct_24h_diff": 0.06087000000000009,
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
        "fetched_at_utc": "2026-10-26T12:05:46+00:00",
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
          "row_index": 36,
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
          "row_index": 37,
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
    "price": 1.2944,
    "score": 14.015264588441994,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 1.2571092,
    "entry_high": 1.267525,
    "stop_loss": 1.235781,
    "take_profit_1": 1.392204,
    "take_profit_2": 1.44789216,
    "risk_reward_1": 4.894724545053729,
    "risk_reward_2": 6.9933057231469755,
    "pct_24h": -0.416,
    "pct_3d": -1.7533206831119474,
    "pct_7d": -1.258677244641082,
    "quote_volume_24h": 87867617.20788,
    "trades_24h": 448962,
    "high_low_range_24h": 2.9529568836880404,
    "rsi_1h": 51.10246433203634,
    "rsi_4h": 51.33047210300433,
    "ema20_4h": 1.298378942474518,
    "ema50_4h": 1.3123125494377896,
    "ema20_1d": 1.3485396141868529,
    "ema50_1d": 1.3649961524099252,
    "atr_4h": 0.018464285714285728,
    "macd_hist_4h": -0.00016367560752144662,
    "volume_ratio_24h": 0.8221805772482237,
    "support_level": 1.2546,
    "recent_low_4h_18": 1.2546,
    "recent_high_4h_36": 1.3992,
    "distance_to_support_pct": 3.1723258409054766,
    "binance_trade_url": "https://www.binance.com/en/trade/XRP_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AXRPUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=XRP",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=XRP",
    "invalidation": "跌破 1.235781 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-20T12:00+00:00",
        "open": 1.2974,
        "high": 1.3465,
        "low": 1.2953,
        "close": 1.3224,
        "quote_volume": 38828247.83383,
        "trades": 165347
      },
      {
        "open_time_utc": "2026-10-20T16:00+00:00",
        "open": 1.3224,
        "high": 1.332,
        "low": 1.3161,
        "close": 1.3291,
        "quote_volume": 12781138.9473,
        "trades": 62362
      },
      {
        "open_time_utc": "2026-10-20T20:00+00:00",
        "open": 1.3291,
        "high": 1.3445,
        "low": 1.3264,
        "close": 1.3358,
        "quote_volume": 11286363.3382,
        "trades": 49251
      },
      {
        "open_time_utc": "2026-10-21T00:00+00:00",
        "open": 1.3358,
        "high": 1.3431,
        "low": 1.3315,
        "close": 1.3324,
        "quote_volume": 13674314.24525,
        "trades": 60081
      },
      {
        "open_time_utc": "2026-10-21T04:00+00:00",
        "open": 1.3324,
        "high": 1.35,
        "low": 1.3314,
        "close": 1.3465,
        "quote_volume": 14500311.91725,
        "trades": 52344
      },
      {
        "open_time_utc": "2026-10-21T08:00+00:00",
        "open": 1.3464,
        "high": 1.3693,
        "low": 1.3427,
        "close": 1.3557,
        "quote_volume": 27878682.22283,
        "trades": 89167
      },
      {
        "open_time_utc": "2026-10-21T12:00+00:00",
        "open": 1.3557,
        "high": 1.3882,
        "low": 1.3525,
        "close": 1.3806,
        "quote_volume": 34176839.17125,
        "trades": 143708
      },
      {
        "open_time_utc": "2026-10-21T16:00+00:00",
        "open": 1.3807,
        "high": 1.3992,
        "low": 1.3766,
        "close": 1.3889,
        "quote_volume": 31945437.50344,
        "trades": 112670
      },
      {
        "open_time_utc": "2026-10-21T20:00+00:00",
        "open": 1.389,
        "high": 1.3929,
        "low": 1.3614,
        "close": 1.3654,
        "quote_volume": 20823275.97629,
        "trades": 79619
      },
      {
        "open_time_utc": "2026-10-22T00:00+00:00",
        "open": 1.3654,
        "high": 1.3698,
        "low": 1.337,
        "close": 1.3454,
        "quote_volume": 26063449.96257,
        "trades": 118072
      },
      {
        "open_time_utc": "2026-10-22T04:00+00:00",
        "open": 1.3454,
        "high": 1.353,
        "low": 1.3371,
        "close": 1.34,
        "quote_volume": 21542853.60283,
        "trades": 91329
      },
      {
        "open_time_utc": "2026-10-22T08:00+00:00",
        "open": 1.34,
        "high": 1.3402,
        "low": 1.3252,
        "close": 1.326,
        "quote_volume": 17419729.4449,
        "trades": 78741
      },
      {
        "open_time_utc": "2026-10-22T12:00+00:00",
        "open": 1.3261,
        "high": 1.3328,
        "low": 1.3146,
        "close": 1.3222,
        "quote_volume": 18376931.61748,
        "trades": 88876
      },
      {
        "open_time_utc": "2026-10-22T16:00+00:00",
        "open": 1.3223,
        "high": 1.3264,
        "low": 1.3028,
        "close": 1.3057,
        "quote_volume": 22491047.06239,
        "trades": 97769
      },
      {
        "open_time_utc": "2026-10-22T20:00+00:00",
        "open": 1.3058,
        "high": 1.3117,
        "low": 1.2954,
        "close": 1.3094,
        "quote_volume": 12702104.27845,
        "trades": 53350
      },
      {
        "open_time_utc": "2026-10-23T00:00+00:00",
        "open": 1.3093,
        "high": 1.3257,
        "low": 1.3065,
        "close": 1.3221,
        "quote_volume": 13726272.16367,
        "trades": 68306
      },
      {
        "open_time_utc": "2026-10-23T04:00+00:00",
        "open": 1.3221,
        "high": 1.3307,
        "low": 1.3172,
        "close": 1.3225,
        "quote_volume": 15488027.62449,
        "trades": 47631
      },
      {
        "open_time_utc": "2026-10-23T08:00+00:00",
        "open": 1.3226,
        "high": 1.3294,
        "low": 1.3156,
        "close": 1.3205,
        "quote_volume": 13467793.67475,
        "trades": 73827
      },
      {
        "open_time_utc": "2026-10-23T12:00+00:00",
        "open": 1.3205,
        "high": 1.3283,
        "low": 1.3025,
        "close": 1.3133,
        "quote_volume": 24174062.18734,
        "trades": 158001
      },
      {
        "open_time_utc": "2026-10-23T16:00+00:00",
        "open": 1.3133,
        "high": 1.3165,
        "low": 1.3,
        "close": 1.3032,
        "quote_volume": 11481104.56491,
        "trades": 67504
      },
      {
        "open_time_utc": "2026-10-23T20:00+00:00",
        "open": 1.3033,
        "high": 1.3112,
        "low": 1.2817,
        "close": 1.295,
        "quote_volume": 19966377.64731,
        "trades": 82941
      },
      {
        "open_time_utc": "2026-10-24T00:00+00:00",
        "open": 1.295,
        "high": 1.2961,
        "low": 1.2831,
        "close": 1.2913,
        "quote_volume": 10173591.30551,
        "trades": 51112
      },
      {
        "open_time_utc": "2026-10-24T04:00+00:00",
        "open": 1.2913,
        "high": 1.2946,
        "low": 1.2839,
        "close": 1.2852,
        "quote_volume": 9667760.53548,
        "trades": 42735
      },
      {
        "open_time_utc": "2026-10-24T08:00+00:00",
        "open": 1.2852,
        "high": 1.2863,
        "low": 1.2734,
        "close": 1.2817,
        "quote_volume": 14157623.68435,
        "trades": 67453
      },
      {
        "open_time_utc": "2026-10-24T12:00+00:00",
        "open": 1.2817,
        "high": 1.288,
        "low": 1.2546,
        "close": 1.2683,
        "quote_volume": 35407084.17213,
        "trades": 173348
      },
      {
        "open_time_utc": "2026-10-24T16:00+00:00",
        "open": 1.2683,
        "high": 1.2915,
        "low": 1.2631,
        "close": 1.2887,
        "quote_volume": 14512095.04995,
        "trades": 81022
      },
      {
        "open_time_utc": "2026-10-24T20:00+00:00",
        "open": 1.2888,
        "high": 1.3016,
        "low": 1.2888,
        "close": 1.2996,
        "quote_volume": 11755913.28084,
        "trades": 53027
      },
      {
        "open_time_utc": "2026-10-25T00:00+00:00",
        "open": 1.2996,
        "high": 1.3133,
        "low": 1.2985,
        "close": 1.3112,
        "quote_volume": 15089841.18248,
        "trades": 62990
      },
      {
        "open_time_utc": "2026-10-25T04:00+00:00",
        "open": 1.3112,
        "high": 1.3159,
        "low": 1.2944,
        "close": 1.3019,
        "quote_volume": 13565790.08327,
        "trades": 54313
      },
      {
        "open_time_utc": "2026-10-25T08:00+00:00",
        "open": 1.3019,
        "high": 1.3035,
        "low": 1.2891,
        "close": 1.3001,
        "quote_volume": 12497702.08136,
        "trades": 67630
      },
      {
        "open_time_utc": "2026-10-25T12:00+00:00",
        "open": 1.3001,
        "high": 1.3026,
        "low": 1.2921,
        "close": 1.3002,
        "quote_volume": 9926610.08737,
        "trades": 53500
      },
      {
        "open_time_utc": "2026-10-25T16:00+00:00",
        "open": 1.3002,
        "high": 1.3109,
        "low": 1.2974,
        "close": 1.3002,
        "quote_volume": 10386639.02194,
        "trades": 46203
      },
      {
        "open_time_utc": "2026-10-25T20:00+00:00",
        "open": 1.3002,
        "high": 1.3032,
        "low": 1.2852,
        "close": 1.2962,
        "quote_volume": 13379967.43846,
        "trades": 70945
      },
      {
        "open_time_utc": "2026-10-26T00:00+00:00",
        "open": 1.2961,
        "high": 1.3006,
        "low": 1.2733,
        "close": 1.2776,
        "quote_volume": 24488340.35884,
        "trades": 120982
      },
      {
        "open_time_utc": "2026-10-26T04:00+00:00",
        "open": 1.2777,
        "high": 1.294,
        "low": 1.2772,
        "close": 1.2788,
        "quote_volume": 13323872.5475,
        "trades": 72260
      },
      {
        "open_time_utc": "2026-10-26T08:00+00:00",
        "open": 1.2788,
        "high": 1.2968,
        "low": 1.2734,
        "close": 1.2944,
        "quote_volume": 16405388.6468,
        "trades": 84449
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
        "price_usd": 1.2944,
        "pct_24h": -0.416,
        "volume_24h": 87867617.20788,
        "last_updated": null,
        "fetched_at_utc": "2026-10-26T12:05:46+00:00",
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
        "price_usd": 1.29,
        "pct_24h": -0.46191,
        "volume_24h": 1150673686.0,
        "last_updated": "2026-10-26T12:04:52.000Z",
        "fetched_at_utc": "2026-10-26T12:05:46+00:00",
        "price_diff_pct": 0.33992583436340845,
        "pct_24h_diff": 0.045910000000000006,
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
        "fetched_at_utc": "2026-10-26T12:05:46+00:00",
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
    "price": 101.71,
    "score": 11.85099199471997,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 98.81724,
    "entry_high": 99.67,
    "stop_loss": 97.14070000000001,
    "take_profit_1": 108.654,
    "take_profit_2": 113.00016,
    "risk_reward_1": 4.474911076027656,
    "risk_reward_2": 6.541637342362102,
    "pct_24h": 0.405,
    "pct_3d": -2.6512251148545274,
    "pct_7d": -3.400132966093661,
    "quote_volume_24h": 126262116.2645,
    "trades_24h": 444716,
    "high_low_range_24h": 2.3928714457348788,
    "rsi_1h": 55.017301038062286,
    "rsi_4h": 45.329400196656835,
    "ema20_4h": 102.11847719933644,
    "ema50_4h": 103.66880307544507,
    "ema20_1d": 106.6082079838927,
    "ema50_1d": 106.19486870447489,
    "atr_4h": 1.499999999999996,
    "macd_hist_4h": 0.018223060902699206,
    "volume_ratio_24h": 0.6950643841676484,
    "support_level": 98.62,
    "recent_low_4h_18": 98.62,
    "recent_high_4h_36": 109.2,
    "distance_to_support_pct": 3.133238693976881,
    "binance_trade_url": "https://www.binance.com/en/trade/SOL_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ASOLUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=SOL",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=SOL",
    "invalidation": "跌破 97.1407 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-20T12:00+00:00",
        "open": 104.11,
        "high": 108.25,
        "low": 103.89,
        "close": 105.89,
        "quote_volume": 89519958.18101,
        "trades": 270092
      },
      {
        "open_time_utc": "2026-10-20T16:00+00:00",
        "open": 105.89,
        "high": 106.83,
        "low": 105.31,
        "close": 106.1,
        "quote_volume": 38820428.28097,
        "trades": 125948
      },
      {
        "open_time_utc": "2026-10-20T20:00+00:00",
        "open": 106.1,
        "high": 107.18,
        "low": 105.92,
        "close": 106.54,
        "quote_volume": 23350211.19362,
        "trades": 63172
      },
      {
        "open_time_utc": "2026-10-21T00:00+00:00",
        "open": 106.53,
        "high": 107.13,
        "low": 105.85,
        "close": 105.86,
        "quote_volume": 23022521.49384,
        "trades": 69944
      },
      {
        "open_time_utc": "2026-10-21T04:00+00:00",
        "open": 105.85,
        "high": 106.99,
        "low": 105.63,
        "close": 106.83,
        "quote_volume": 18801312.4949,
        "trades": 60648
      },
      {
        "open_time_utc": "2026-10-21T08:00+00:00",
        "open": 106.84,
        "high": 107.26,
        "low": 106.0,
        "close": 106.87,
        "quote_volume": 26335984.22189,
        "trades": 70872
      },
      {
        "open_time_utc": "2026-10-21T12:00+00:00",
        "open": 106.88,
        "high": 108.92,
        "low": 106.26,
        "close": 108.49,
        "quote_volume": 66351654.06493,
        "trades": 170423
      },
      {
        "open_time_utc": "2026-10-21T16:00+00:00",
        "open": 108.49,
        "high": 109.2,
        "low": 107.34,
        "close": 108.31,
        "quote_volume": 43112785.26916,
        "trades": 124964
      },
      {
        "open_time_utc": "2026-10-21T20:00+00:00",
        "open": 108.3,
        "high": 108.52,
        "low": 106.72,
        "close": 106.97,
        "quote_volume": 22982887.84533,
        "trades": 69313
      },
      {
        "open_time_utc": "2026-10-22T00:00+00:00",
        "open": 106.97,
        "high": 107.5,
        "low": 105.04,
        "close": 105.52,
        "quote_volume": 36219837.70135,
        "trades": 109725
      },
      {
        "open_time_utc": "2026-10-22T04:00+00:00",
        "open": 105.53,
        "high": 105.72,
        "low": 104.22,
        "close": 104.44,
        "quote_volume": 38164648.54983,
        "trades": 79565
      },
      {
        "open_time_utc": "2026-10-22T08:00+00:00",
        "open": 104.43,
        "high": 104.8,
        "low": 103.55,
        "close": 104.46,
        "quote_volume": 25726846.51165,
        "trades": 66343
      },
      {
        "open_time_utc": "2026-10-22T12:00+00:00",
        "open": 104.47,
        "high": 105.28,
        "low": 103.95,
        "close": 104.61,
        "quote_volume": 41139803.224,
        "trades": 108602
      },
      {
        "open_time_utc": "2026-10-22T16:00+00:00",
        "open": 104.62,
        "high": 104.91,
        "low": 103.04,
        "close": 103.63,
        "quote_volume": 31674891.61872,
        "trades": 99027
      },
      {
        "open_time_utc": "2026-10-22T20:00+00:00",
        "open": 103.64,
        "high": 104.1,
        "low": 103.06,
        "close": 103.65,
        "quote_volume": 17387736.07354,
        "trades": 56486
      },
      {
        "open_time_utc": "2026-10-23T00:00+00:00",
        "open": 103.65,
        "high": 104.85,
        "low": 103.46,
        "close": 104.25,
        "quote_volume": 18006193.14317,
        "trades": 66565
      },
      {
        "open_time_utc": "2026-10-23T04:00+00:00",
        "open": 104.26,
        "high": 104.79,
        "low": 103.84,
        "close": 104.32,
        "quote_volume": 18518311.50509,
        "trades": 49184
      },
      {
        "open_time_utc": "2026-10-23T08:00+00:00",
        "open": 104.31,
        "high": 104.91,
        "low": 103.82,
        "close": 104.54,
        "quote_volume": 22276499.14565,
        "trades": 61500
      },
      {
        "open_time_utc": "2026-10-23T12:00+00:00",
        "open": 104.54,
        "high": 105.24,
        "low": 103.5,
        "close": 104.77,
        "quote_volume": 45832269.33595,
        "trades": 153718
      },
      {
        "open_time_utc": "2026-10-23T16:00+00:00",
        "open": 104.78,
        "high": 105.01,
        "low": 103.52,
        "close": 103.56,
        "quote_volume": 22065776.50189,
        "trades": 63931
      },
      {
        "open_time_utc": "2026-10-23T20:00+00:00",
        "open": 103.57,
        "high": 104.12,
        "low": 101.73,
        "close": 102.85,
        "quote_volume": 32640364.15736,
        "trades": 96706
      },
      {
        "open_time_utc": "2026-10-24T00:00+00:00",
        "open": 102.85,
        "high": 103.13,
        "low": 101.99,
        "close": 102.66,
        "quote_volume": 22118932.86973,
        "trades": 57967
      },
      {
        "open_time_utc": "2026-10-24T04:00+00:00",
        "open": 102.67,
        "high": 102.88,
        "low": 101.81,
        "close": 101.91,
        "quote_volume": 27096525.94377,
        "trades": 47726
      },
      {
        "open_time_utc": "2026-10-24T08:00+00:00",
        "open": 101.9,
        "high": 102.19,
        "low": 101.14,
        "close": 101.52,
        "quote_volume": 22972434.02459,
        "trades": 56018
      },
      {
        "open_time_utc": "2026-10-24T12:00+00:00",
        "open": 101.52,
        "high": 101.8,
        "low": 98.62,
        "close": 99.78,
        "quote_volume": 67491556.00509,
        "trades": 214200
      },
      {
        "open_time_utc": "2026-10-24T16:00+00:00",
        "open": 99.77,
        "high": 101.46,
        "low": 99.49,
        "close": 101.17,
        "quote_volume": 22079774.63223,
        "trades": 79086
      },
      {
        "open_time_utc": "2026-10-24T20:00+00:00",
        "open": 101.17,
        "high": 102.6,
        "low": 101.12,
        "close": 102.38,
        "quote_volume": 13456044.95868,
        "trades": 40203
      },
      {
        "open_time_utc": "2026-10-25T00:00+00:00",
        "open": 102.37,
        "high": 102.73,
        "low": 102.18,
        "close": 102.43,
        "quote_volume": 12497338.2539,
        "trades": 32972
      },
      {
        "open_time_utc": "2026-10-25T04:00+00:00",
        "open": 102.43,
        "high": 102.77,
        "low": 101.22,
        "close": 101.64,
        "quote_volume": 11055039.11881,
        "trades": 36821
      },
      {
        "open_time_utc": "2026-10-25T08:00+00:00",
        "open": 101.64,
        "high": 101.66,
        "low": 100.37,
        "close": 101.33,
        "quote_volume": 15566174.20961,
        "trades": 53532
      },
      {
        "open_time_utc": "2026-10-25T12:00+00:00",
        "open": 101.33,
        "high": 101.88,
        "low": 100.62,
        "close": 101.63,
        "quote_volume": 21263177.61259,
        "trades": 55249
      },
      {
        "open_time_utc": "2026-10-25T16:00+00:00",
        "open": 101.63,
        "high": 102.27,
        "low": 101.29,
        "close": 101.79,
        "quote_volume": 13146600.04165,
        "trades": 39607
      },
      {
        "open_time_utc": "2026-10-25T20:00+00:00",
        "open": 101.79,
        "high": 102.08,
        "low": 100.67,
        "close": 101.4,
        "quote_volume": 19265373.21994,
        "trades": 71829
      },
      {
        "open_time_utc": "2026-10-26T00:00+00:00",
        "open": 101.39,
        "high": 101.67,
        "low": 99.88,
        "close": 100.21,
        "quote_volume": 31405483.98763,
        "trades": 117565
      },
      {
        "open_time_utc": "2026-10-26T04:00+00:00",
        "open": 100.22,
        "high": 101.59,
        "low": 100.19,
        "close": 100.72,
        "quote_volume": 16291468.97232,
        "trades": 66354
      },
      {
        "open_time_utc": "2026-10-26T08:00+00:00",
        "open": 100.73,
        "high": 102.02,
        "low": 100.0,
        "close": 101.71,
        "quote_volume": 24879914.1069,
        "trades": 93259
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
        "price_usd": 101.71,
        "pct_24h": 0.405,
        "volume_24h": 126262116.2645,
        "last_updated": null,
        "fetched_at_utc": "2026-10-26T12:05:46+00:00",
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
        "price_usd": 101.51,
        "pct_24h": 0.38175,
        "volume_24h": 1926072741.0,
        "last_updated": "2026-10-26T12:04:52.000Z",
        "fetched_at_utc": "2026-10-26T12:05:46+00:00",
        "price_diff_pct": 0.19663749877100448,
        "pct_24h_diff": 0.02325000000000005,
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
        "fetched_at_utc": "2026-10-26T12:05:46+00:00",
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
