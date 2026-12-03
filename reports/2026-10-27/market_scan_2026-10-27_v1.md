---
created: 2026-10-27 20:05:35 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: 5be4424554e4
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-10-27 20:05:35 CST
- Run ID：`20261027_120503_637190fc`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：5be4424554e4
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-10-27T12:05:05.905000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-2.1819317926637494; ETH 7d=-3.4659324504466404.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ENAUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=near&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=solana&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `ZEC` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 1,233.13 - 1,253.23 | 1,101.77 | 1,525.99 | 1,667.40 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 2 | `BNB` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 741.44 - 742.58 | 707.23 | 811.58 | 846.36 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 3 | `ENA` | `WATCH_ONLY` | 趋势中，等回调入场 | 0.19259 - 0.19900 | 0.18114 | 0.22510 | 0.23976 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 4 | `XRP` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 1.3023 - 1.3068 | 1.2358 | 1.4421 | 1.5109 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 5 | `BTC` | `REJECT` | 回踩支撑/4h EMA 附近 | 79,379.18 - 79,728.62 | 78,032.43 | 84,473.51 | 87,852.45 或跌破 4h 关键支撑 | 3.23-5.45 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `ZEC` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 0.27% | 0.03 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `BNB` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.22% | 0.01 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `ENA` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.31% | 0.18 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `XRP` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.22% | 0.02 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `BTC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.21% | 0.04 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. ZEC `ZECUSDT`

![ZECUSDT evidence chart](charts/5be4424554e4_ZECUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +1.69%，7d +8.52%，4h RSI 58.72，24h 成交额 $163.1M。
- 交易失效条件：跌破 1101.7717 或 4h 收盘重新失守关键支撑。
- 主要风险：BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/ZEC_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=ZEC)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=ZEC)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | ZECUSDT | 1,249.48 | +1.69% | $163.1M | 0.00% | 0.00 pts | 2026-10-27T12:05:15+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_OK | CONFIRMED | no | zcash | 1,246.13 | +1.66% | $792.5M | 0.27% | 0.03 pts | 2026-10-27T12:04:49.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-27T12:05:15+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1,249.48 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +1.69% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +8.52% | 判断短线趋势是否延续 |
| 4h EMA20 | 1,220.73 | 判断短期趋势支撑 |
| 4h EMA50 | 1,213.50 | 判断中期趋势支撑 |
| 1d EMA20 | 1,230.67 | 判断日线趋势 |
| 1d EMA50 | 1,194.35 | 判断日线趋势 |
| 4h RSI14 | 58.72 | 判断是否过热/过弱 |
| 4h ATR14 | 36.8921 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 1,118.55 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1,368.40 | TP/压力参考 |
| 支撑位 | 1,230.67 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `1,230.67`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `1,233.13 - 1,253.23`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1,101.77`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1,525.99`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1,667.40`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-25T20:00+00:00 | 1,218.55 | 1,225.34 | 1,184.24 | 1,213.76 | $31.5M | 83750 |
| 2026-10-26T00:00+00:00 | 1,213.71 | 1,219.79 | 1,178.00 | 1,187.05 | $31.7M | 132393 |
| 2026-10-26T04:00+00:00 | 1,187.05 | 1,220.40 | 1,185.99 | 1,200.36 | $19.3M | 70172 |
| 2026-10-26T08:00+00:00 | 1,200.33 | 1,242.14 | 1,191.91 | 1,226.80 | $24.9M | 87035 |
| 2026-10-26T12:00+00:00 | 1,226.73 | 1,268.34 | 1,215.68 | 1,248.29 | $51.0M | 137036 |
| 2026-10-26T16:00+00:00 | 1,248.30 | 1,256.00 | 1,220.81 | 1,228.30 | $32.4M | 82126 |
| 2026-10-26T20:00+00:00 | 1,228.49 | 1,238.89 | 1,210.49 | 1,233.26 | $23.5M | 60302 |
| 2026-10-27T00:00+00:00 | 1,233.34 | 1,242.59 | 1,217.00 | 1,222.25 | $13.8M | 65884 |
| 2026-10-27T04:00+00:00 | 1,222.35 | 1,241.99 | 1,212.49 | 1,236.89 | $13.9M | 45597 |
| 2026-10-27T08:00+00:00 | 1,236.89 | 1,264.97 | 1,234.34 | 1,249.48 | $28.6M | 70328 |

### 2. BNB `BNBUSDT`

![BNBUSDT evidence chart](charts/5be4424554e4_BNBUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -0.35%，7d +1.22%，4h RSI 41.26，24h 成交额 $75.4M。
- 交易失效条件：跌破 707.23 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/BNB_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ABNBUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=BNB)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=BNB)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | BNBUSDT | 740.36 | -0.35% | $75.4M | 0.00% | 0.00 pts | 2026-10-27T12:05:15+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | binancecoin | 738.72 | -0.36% | $860.4M | 0.22% | 0.01 pts | 2026-10-27T12:04:49.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-27T12:05:15+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 740.36 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -0.35% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +1.22% | 判断短线趋势是否延续 |
| 4h EMA20 | 739.96 | 判断短期趋势支撑 |
| 4h EMA50 | 738.33 | 判断中期趋势支撑 |
| 1d EMA20 | 741.46 | 判断日线趋势 |
| 1d EMA50 | 734.42 | 判断日线趋势 |
| 4h RSI14 | 41.26 | 判断是否过热/过弱 |
| 4h ATR14 | 7.5293 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 718.00 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 751.86 | TP/压力参考 |
| 支撑位 | 739.96 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `739.96`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `741.44 - 742.58`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `707.23`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `811.58`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `846.36`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-25T20:00+00:00 | 742.29 | 742.95 | 735.58 | 738.69 | $5.8M | 48835 |
| 2026-10-26T00:00+00:00 | 738.68 | 742.86 | 734.08 | 736.55 | $12.0M | 115867 |
| 2026-10-26T04:00+00:00 | 736.55 | 743.50 | 736.26 | 738.66 | $10.2M | 98737 |
| 2026-10-26T08:00+00:00 | 738.66 | 743.93 | 732.45 | 743.43 | $13.4M | 112591 |
| 2026-10-26T12:00+00:00 | 743.44 | 747.47 | 736.62 | 744.68 | $19.1M | 143880 |
| 2026-10-26T16:00+00:00 | 744.69 | 746.43 | 739.44 | 743.05 | $12.3M | 77343 |
| 2026-10-26T20:00+00:00 | 743.05 | 743.56 | 739.49 | 742.88 | $8.3M | 36948 |
| 2026-10-27T00:00+00:00 | 742.87 | 746.50 | 737.60 | 739.21 | $12.1M | 105734 |
| 2026-10-27T04:00+00:00 | 739.21 | 739.38 | 734.78 | 736.42 | $14.7M | 101110 |
| 2026-10-27T08:00+00:00 | 736.43 | 741.49 | 734.09 | 740.36 | $9.0M | 65461 |

### 3. ENA `ENAUSDT`

![ENAUSDT evidence chart](charts/5be4424554e4_ENAUSDT.svg)

- 入选原因：趋势中，等回调入场；24h -2.19%，7d +6.52%，4h RSI 56.30，24h 成交额 $38.1M。
- 交易失效条件：跌破 0.1811415 或 4h 收盘重新失守关键支撑。
- 主要风险：距离支撑偏远，不能追市价；日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/ENA_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AENAUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=ENA)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=ENA)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | ENAUSDT | 0.20100 | -2.19% | $38.1M | 0.00% | 0.00 pts | 2026-10-27T12:05:15+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ethena | 0.20038 | -2.37% | $448.2M | 0.31% | 0.18 pts | 2026-10-27T12:04:49.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-27T12:05:15+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.20100 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -2.19% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +6.52% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.20328 | 判断短期趋势支撑 |
| 4h EMA50 | 0.20155 | 判断中期趋势支撑 |
| 1d EMA20 | 0.20595 | 判断日线趋势 |
| 1d EMA50 | 0.19699 | 判断日线趋势 |
| 4h RSI14 | 56.30 | 判断是否过热/过弱 |
| 4h ATR14 | 0.0080071429 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.18390 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 0.22600 | TP/压力参考 |
| 支撑位 | 0.18390 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.18390`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.19259 - 0.19900`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.18114`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `0.22510`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `0.23976`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-25T20:00+00:00 | 0.20740 | 0.21160 | 0.20410 | 0.20690 | $5.5M | 43291 |
| 2026-10-26T00:00+00:00 | 0.20690 | 0.20920 | 0.20130 | 0.20310 | $6.3M | 42517 |
| 2026-10-26T04:00+00:00 | 0.20310 | 0.21140 | 0.20210 | 0.20490 | $4.4M | 30178 |
| 2026-10-26T08:00+00:00 | 0.20500 | 0.21260 | 0.20340 | 0.20600 | $10.5M | 55433 |
| 2026-10-26T12:00+00:00 | 0.20590 | 0.21290 | 0.20200 | 0.21050 | $9.9M | 59256 |
| 2026-10-26T16:00+00:00 | 0.21060 | 0.21300 | 0.20580 | 0.20900 | $6.0M | 38605 |
| 2026-10-26T20:00+00:00 | 0.20910 | 0.21010 | 0.20480 | 0.20720 | $3.6M | 23281 |
| 2026-10-27T00:00+00:00 | 0.20720 | 0.21160 | 0.20480 | 0.20880 | $7.0M | 39084 |
| 2026-10-27T04:00+00:00 | 0.20890 | 0.21060 | 0.20630 | 0.20640 | $5.0M | 31446 |
| 2026-10-27T08:00+00:00 | 0.20640 | 0.20770 | 0.19740 | 0.20100 | $6.8M | 35684 |

### 4. XRP `XRPUSDT`

![XRPUSDT evidence chart](charts/5be4424554e4_XRPUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +0.72%，7d +0.22%，4h RSI 45.10，24h 成交额 $89.8M。
- 交易失效条件：跌破 1.235781 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/XRP_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AXRPUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=XRP)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=XRP)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | XRPUSDT | 1.3029 | +0.72% | $89.8M | 0.00% | 0.00 pts | 2026-10-27T12:05:15+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ripple | 1.3000 | +0.74% | $1.37B | 0.22% | 0.02 pts | 2026-10-27T12:03:50.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-27T12:05:15+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1.3029 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +0.72% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +0.22% | 判断短线趋势是否延续 |
| 4h EMA20 | 1.2997 | 判断短期趋势支撑 |
| 4h EMA50 | 1.3098 | 判断中期趋势支撑 |
| 1d EMA20 | 1.3448 | 判断日线趋势 |
| 1d EMA50 | 1.3628 | 判断日线趋势 |
| 4h RSI14 | 45.10 | 判断是否过热/过弱 |
| 4h ATR14 | 0.01893 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 1.2546 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1.3992 | TP/压力参考 |
| 支撑位 | 1.2997 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `1.2997`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `1.3023 - 1.3068`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1.2358`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1.4421`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1.5109`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-25T20:00+00:00 | 1.3002 | 1.3032 | 1.2852 | 1.2962 | $13.4M | 70945 |
| 2026-10-26T00:00+00:00 | 1.2961 | 1.3006 | 1.2733 | 1.2776 | $24.5M | 120982 |
| 2026-10-26T04:00+00:00 | 1.2777 | 1.2940 | 1.2772 | 1.2788 | $13.3M | 72260 |
| 2026-10-26T08:00+00:00 | 1.2788 | 1.2968 | 1.2734 | 1.2944 | $16.4M | 84449 |
| 2026-10-26T12:00+00:00 | 1.2943 | 1.3071 | 1.2808 | 1.2973 | $20.1M | 126304 |
| 2026-10-26T16:00+00:00 | 1.2973 | 1.3042 | 1.2865 | 1.2937 | $10.8M | 57172 |
| 2026-10-26T20:00+00:00 | 1.2937 | 1.3122 | 1.2853 | 1.3092 | $12.0M | 58373 |
| 2026-10-27T00:00+00:00 | 1.3091 | 1.3134 | 1.2955 | 1.3000 | $20.3M | 105320 |
| 2026-10-27T04:00+00:00 | 1.3000 | 1.3071 | 1.2939 | 1.3026 | $12.3M | 62749 |
| 2026-10-27T08:00+00:00 | 1.3026 | 1.3086 | 1.2910 | 1.3029 | $14.3M | 71264 |

### 5. BTC `BTCUSDT`

![BTCUSDT evidence chart](charts/5be4424554e4_BTCUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -0.55%，7d -2.10%，4h RSI 35.06，24h 成交额 $1.18B。
- 交易失效条件：跌破 78032.429 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | BTCUSDT | 79,910.01 | -0.55% | $1.18B | 0.00% | 0.00 pts | 2026-10-27T12:05:15+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | bitcoin | 79,743.00 | -0.60% | $26.61B | 0.21% | 0.04 pts | 2026-10-27T12:03:50.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-27T12:05:15+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 79,910.01 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -0.55% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -2.10% | 判断短线趋势是否延续 |
| 4h EMA20 | 80,407.93 | 判断短期趋势支撑 |
| 4h EMA50 | 81,119.66 | 判断中期趋势支撑 |
| 1d EMA20 | 81,941.64 | 判断日线趋势 |
| 1d EMA50 | 80,816.64 | 判断日线趋势 |
| 4h RSI14 | 35.06 | 判断是否过热/过弱 |
| 4h ATR14 | 725.54 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 79,220.74 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 84,898.00 | TP/压力参考 |
| 支撑位 | 79,220.74 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `79,220.74`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `79,379.18 - 79,728.62`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `78,032.43`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `84,473.51`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `87,852.45`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-25T20:00+00:00 | 80,567.47 | 80,732.01 | 79,845.86 | 80,154.09 | $124.8M | 432330 |
| 2026-10-26T00:00+00:00 | 80,154.09 | 80,386.01 | 79,368.67 | 79,598.02 | $213.4M | 790080 |
| 2026-10-26T04:00+00:00 | 79,598.02 | 80,300.00 | 79,580.01 | 80,046.71 | $130.0M | 430463 |
| 2026-10-26T08:00+00:00 | 80,046.72 | 80,575.45 | 79,673.80 | 80,416.01 | $160.5M | 441426 |
| 2026-10-26T12:00+00:00 | 80,416.00 | 80,844.70 | 79,451.35 | 80,427.69 | $416.6M | 908413 |
| 2026-10-26T16:00+00:00 | 80,427.69 | 80,553.60 | 79,795.21 | 80,020.01 | $189.3M | 486397 |
| 2026-10-26T20:00+00:00 | 80,020.01 | 80,211.47 | 79,728.57 | 80,150.56 | $121.2M | 235544 |
| 2026-10-27T00:00+00:00 | 80,150.56 | 80,388.37 | 79,648.00 | 79,819.56 | $189.7M | 328631 |
| 2026-10-27T04:00+00:00 | 79,819.56 | 80,048.01 | 79,558.49 | 79,806.72 | $149.5M | 246696 |
| 2026-10-27T08:00+00:00 | 79,806.71 | 80,162.44 | 79,506.00 | 79,910.01 | $117.1M | 422001 |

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
    "price": 1249.48,
    "score": 58.24394609425005,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 1233.1275172937012,
    "entry_high": 1253.2284399999999,
    "stop_loss": 1101.7717499999999,
    "take_profit_1": 1525.9904359405518,
    "take_profit_2": 1667.3966645874025,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 1.694,
    "pct_3d": 7.601553551898443,
    "pct_7d": 8.516440569036487,
    "quote_volume_24h": 163120946.75083,
    "trades_24h": 461169,
    "high_low_range_24h": 4.779056415170713,
    "rsi_1h": 66.34575711731534,
    "rsi_4h": 58.72309899569584,
    "ema20_4h": 1220.7262809086792,
    "ema50_4h": 1213.4981753140453,
    "ema20_1d": 1230.6661849238535,
    "ema50_1d": 1194.347266513459,
    "atr_4h": 36.89214285714286,
    "macd_hist_4h": 4.384522155426052,
    "volume_ratio_24h": 0.8235316910874826,
    "support_level": 1230.6661849238535,
    "recent_low_4h_18": 1118.55,
    "recent_high_4h_36": 1368.4,
    "distance_to_support_pct": 1.5287504691867904,
    "binance_trade_url": "https://www.binance.com/en/trade/ZEC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ZEC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ZEC",
    "invalidation": "跌破 1101.7717 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      }
    ],
    "risks": [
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
        "price_usd": 1249.48,
        "pct_24h": 1.694,
        "volume_24h": 163120946.75083,
        "last_updated": null,
        "fetched_at_utc": "2026-10-27T12:05:15+00:00",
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
              "row_index": 35,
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
              "row_index": 36,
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
        "price_usd": 1246.13,
        "pct_24h": 1.66272,
        "volume_24h": 792451430.0,
        "last_updated": "2026-10-27T12:04:49.000Z",
        "fetched_at_utc": "2026-10-27T12:05:15+00:00",
        "price_diff_pct": 0.26811153439830243,
        "pct_24h_diff": 0.031279999999999974,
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
        "fetched_at_utc": "2026-10-27T12:05:15+00:00",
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
          "row_index": 35,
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
          "row_index": 36,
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
    "symbol": "BNBUSDT",
    "base_asset": "BNB",
    "price": 740.36,
    "score": 26.339425035663673,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 741.4445555081883,
    "entry_high": 742.5810799999999,
    "stop_loss": 707.23,
    "take_profit_1": 811.5784532622824,
    "take_profit_2": 846.3612710163766,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": -0.352,
    "pct_3d": 1.107545237282359,
    "pct_7d": 1.2167445930057585,
    "quote_volume_24h": 75383364.63327,
    "trades_24h": 529539,
    "high_low_range_24h": 1.8226647958697217,
    "rsi_1h": 43.68550368550388,
    "rsi_4h": 41.264957264957275,
    "ema20_4h": 739.9646262556769,
    "ema50_4h": 738.334963902028,
    "ema20_1d": 741.4636596330467,
    "ema50_1d": 734.4174515032049,
    "atr_4h": 7.529285714285687,
    "macd_hist_4h": -0.3534804328445573,
    "volume_ratio_24h": 0.9367815720556769,
    "support_level": 739.9646262556769,
    "recent_low_4h_18": 718.0,
    "recent_high_4h_36": 751.86,
    "distance_to_support_pct": 0.05343143851670451,
    "binance_trade_url": "https://www.binance.com/en/trade/BNB_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABNBUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BNB",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BNB",
    "invalidation": "跌破 707.23 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-10-26T12:00+00:00",
        "open": 743.44,
        "high": 747.47,
        "low": 736.62,
        "close": 744.68,
        "quote_volume": 19070330.76164,
        "trades": 143880
      },
      {
        "open_time_utc": "2026-10-26T16:00+00:00",
        "open": 744.69,
        "high": 746.43,
        "low": 739.44,
        "close": 743.05,
        "quote_volume": 12329225.63196,
        "trades": 77343
      },
      {
        "open_time_utc": "2026-10-26T20:00+00:00",
        "open": 743.05,
        "high": 743.56,
        "low": 739.49,
        "close": 742.88,
        "quote_volume": 8347686.50553,
        "trades": 36948
      },
      {
        "open_time_utc": "2026-10-27T00:00+00:00",
        "open": 742.87,
        "high": 746.5,
        "low": 737.6,
        "close": 739.21,
        "quote_volume": 12118670.20701,
        "trades": 105734
      },
      {
        "open_time_utc": "2026-10-27T04:00+00:00",
        "open": 739.21,
        "high": 739.38,
        "low": 734.78,
        "close": 736.42,
        "quote_volume": 14658899.10363,
        "trades": 101110
      },
      {
        "open_time_utc": "2026-10-27T08:00+00:00",
        "open": 736.43,
        "high": 741.49,
        "low": 734.09,
        "close": 740.36,
        "quote_volume": 8965869.02075,
        "trades": 65461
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
        "provider_asset_id": "BNBUSDT",
        "provider_symbol": "BNBUSDT",
        "price_usd": 740.36,
        "pct_24h": -0.352,
        "volume_24h": 75383364.63327,
        "last_updated": null,
        "fetched_at_utc": "2026-10-27T12:05:15+00:00",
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
        "price_usd": 738.72,
        "pct_24h": -0.36066,
        "volume_24h": 860353455.0,
        "last_updated": "2026-10-27T12:04:49.000Z",
        "fetched_at_utc": "2026-10-27T12:05:15+00:00",
        "price_diff_pct": 0.22151385812307342,
        "pct_24h_diff": 0.008660000000000001,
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
        "fetched_at_utc": "2026-10-27T12:05:15+00:00",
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
    "symbol": "ENAUSDT",
    "base_asset": "ENA",
    "price": 0.201,
    "score": 22.907497684392872,
    "setup": "趋势中，等回调入场",
    "verdict": "只观察",
    "entry_low": 0.1925925,
    "entry_high": 0.1989982142857143,
    "stop_loss": 0.1811415,
    "take_profit_1": 0.22510307142857142,
    "take_profit_2": 0.23975692857142855,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": -2.19,
    "pct_3d": 6.349206349206349,
    "pct_7d": 6.518282988871227,
    "quote_volume_24h": 38053298.893613,
    "trades_24h": 227033,
    "high_low_range_24h": 7.902735562310026,
    "rsi_1h": 34.61538461538467,
    "rsi_4h": 56.29820051413884,
    "ema20_4h": 0.20328123077164395,
    "ema50_4h": 0.20154665031460817,
    "ema20_1d": 0.20594960428181847,
    "ema50_1d": 0.19698986985116973,
    "atr_4h": 0.008007142857142857,
    "macd_hist_4h": 0.00016332959231378594,
    "volume_ratio_24h": 0.9450996774588277,
    "support_level": 0.1839,
    "recent_low_4h_18": 0.1839,
    "recent_high_4h_36": 0.226,
    "distance_to_support_pct": 9.298531810766718,
    "binance_trade_url": "https://www.binance.com/en/trade/ENA_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AENAUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ENA",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ENA",
    "invalidation": "跌破 0.1811415 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-10-26T12:00+00:00",
        "open": 0.2059,
        "high": 0.2129,
        "low": 0.202,
        "close": 0.2105,
        "quote_volume": 9867146.829603,
        "trades": 59256
      },
      {
        "open_time_utc": "2026-10-26T16:00+00:00",
        "open": 0.2106,
        "high": 0.213,
        "low": 0.2058,
        "close": 0.209,
        "quote_volume": 6008422.031898,
        "trades": 38605
      },
      {
        "open_time_utc": "2026-10-26T20:00+00:00",
        "open": 0.2091,
        "high": 0.2101,
        "low": 0.2048,
        "close": 0.2072,
        "quote_volume": 3621219.533762,
        "trades": 23281
      },
      {
        "open_time_utc": "2026-10-27T00:00+00:00",
        "open": 0.2072,
        "high": 0.2116,
        "low": 0.2048,
        "close": 0.2088,
        "quote_volume": 6975557.299087,
        "trades": 39084
      },
      {
        "open_time_utc": "2026-10-27T04:00+00:00",
        "open": 0.2089,
        "high": 0.2106,
        "low": 0.2063,
        "close": 0.2064,
        "quote_volume": 4974332.5091,
        "trades": 31446
      },
      {
        "open_time_utc": "2026-10-27T08:00+00:00",
        "open": 0.2064,
        "high": 0.2077,
        "low": 0.1974,
        "close": 0.201,
        "quote_volume": 6767193.558406,
        "trades": 35684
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
        "provider_asset_id": "ENAUSDT",
        "provider_symbol": "ENAUSDT",
        "price_usd": 0.201,
        "pct_24h": -2.19,
        "volume_24h": 38053298.893613,
        "last_updated": null,
        "fetched_at_utc": "2026-10-27T12:05:15+00:00",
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
        "price_usd": 0.200379,
        "pct_24h": -2.36837,
        "volume_24h": 448240777.0,
        "last_updated": "2026-10-27T12:04:49.000Z",
        "fetched_at_utc": "2026-10-27T12:05:15+00:00",
        "price_diff_pct": 0.3089552238806022,
        "pct_24h_diff": 0.17837000000000014,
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
        "fetched_at_utc": "2026-10-27T12:05:15+00:00",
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
    "symbol": "XRPUSDT",
    "base_asset": "XRP",
    "price": 1.3029,
    "score": 22.553794629927353,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 1.3023007211005857,
    "entry_high": 1.3068086999999997,
    "stop_loss": 1.235781,
    "take_profit_1": 1.4421021316508784,
    "take_profit_2": 1.5108758422011712,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 0.719,
    "pct_3d": 1.400887228578096,
    "pct_7d": 0.2153680486116416,
    "quote_volume_24h": 89815166.47817,
    "trades_24h": 480154,
    "high_low_range_24h": 2.5452841973766294,
    "rsi_1h": 57.94066317626518,
    "rsi_4h": 45.10035419126325,
    "ema20_4h": 1.2997013184636583,
    "ema50_4h": 1.3097536374990402,
    "ema20_1d": 1.3447929847869087,
    "ema50_1d": 1.3628194553768826,
    "atr_4h": 0.018928571428571406,
    "macd_hist_4h": 0.002345542352143887,
    "volume_ratio_24h": 0.8321759182783522,
    "support_level": 1.2997013184636583,
    "recent_low_4h_18": 1.2546,
    "recent_high_4h_36": 1.3992,
    "distance_to_support_pct": 0.24610897064585302,
    "binance_trade_url": "https://www.binance.com/en/trade/XRP_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AXRPUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=XRP",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=XRP",
    "invalidation": "跌破 1.235781 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-10-26T12:00+00:00",
        "open": 1.2943,
        "high": 1.3071,
        "low": 1.2808,
        "close": 1.2973,
        "quote_volume": 20138926.76655,
        "trades": 126304
      },
      {
        "open_time_utc": "2026-10-26T16:00+00:00",
        "open": 1.2973,
        "high": 1.3042,
        "low": 1.2865,
        "close": 1.2937,
        "quote_volume": 10781572.78237,
        "trades": 57172
      },
      {
        "open_time_utc": "2026-10-26T20:00+00:00",
        "open": 1.2937,
        "high": 1.3122,
        "low": 1.2853,
        "close": 1.3092,
        "quote_volume": 11987681.41843,
        "trades": 58373
      },
      {
        "open_time_utc": "2026-10-27T00:00+00:00",
        "open": 1.3091,
        "high": 1.3134,
        "low": 1.2955,
        "close": 1.3,
        "quote_volume": 20279046.58026,
        "trades": 105320
      },
      {
        "open_time_utc": "2026-10-27T04:00+00:00",
        "open": 1.3,
        "high": 1.3071,
        "low": 1.2939,
        "close": 1.3026,
        "quote_volume": 12282467.93851,
        "trades": 62749
      },
      {
        "open_time_utc": "2026-10-27T08:00+00:00",
        "open": 1.3026,
        "high": 1.3086,
        "low": 1.291,
        "close": 1.3029,
        "quote_volume": 14340475.02899,
        "trades": 71264
      }
    ],
    "risks": [
      "日线趋势未完全确认",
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
        "provider_asset_id": "XRPUSDT",
        "provider_symbol": "XRPUSDT",
        "price_usd": 1.3029,
        "pct_24h": 0.719,
        "volume_24h": 89815166.47817,
        "last_updated": null,
        "fetched_at_utc": "2026-10-27T12:05:15+00:00",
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
        "price_usd": 1.3,
        "pct_24h": 0.73548,
        "volume_24h": 1372823345.0,
        "last_updated": "2026-10-27T12:03:50.000Z",
        "fetched_at_utc": "2026-10-27T12:05:15+00:00",
        "price_diff_pct": 0.22258039757463371,
        "pct_24h_diff": 0.01648000000000005,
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
        "fetched_at_utc": "2026-10-27T12:05:15+00:00",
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
    "symbol": "BTCUSDT",
    "base_asset": "BTC",
    "price": 79910.01,
    "score": 12.998646671316124,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 79379.18148,
    "entry_high": 79728.6165,
    "stop_loss": 78032.4289,
    "take_profit_1": 84473.51,
    "take_profit_2": 87852.4504,
    "risk_reward_1": 3.233458904210194,
    "risk_reward_2": 5.454298092708472,
    "pct_24h": -0.553,
    "pct_3d": -1.0794482583436626,
    "pct_7d": -2.0953743592583507,
    "quote_volume_24h": 1181647877.3314579,
    "trades_24h": 2623176,
    "high_low_range_24h": 1.7537146945898252,
    "rsi_1h": 44.7564205177235,
    "rsi_4h": 35.06443028333018,
    "ema20_4h": 80407.93046115091,
    "ema50_4h": 81119.66306218662,
    "ema20_1d": 81941.63794989504,
    "ema50_1d": 80816.64387847675,
    "atr_4h": 725.5378571428549,
    "macd_hist_4h": 11.82111817536628,
    "volume_ratio_24h": 1.0765834242615366,
    "support_level": 79220.74,
    "recent_low_4h_18": 79220.74,
    "recent_high_4h_36": 84898.0,
    "distance_to_support_pct": 0.8700625618998092,
    "binance_trade_url": "https://www.binance.com/en/trade/BTC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BTC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BTC",
    "invalidation": "跌破 78032.429 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-21T12:00+00:00",
        "open": 83500.01,
        "high": 84828.0,
        "low": 83266.38,
        "close": 84540.01,
        "quote_volume": 457475969.334617,
        "trades": 1091807
      },
      {
        "open_time_utc": "2026-10-21T16:00+00:00",
        "open": 84540.01,
        "high": 84898.0,
        "low": 84180.09,
        "close": 84489.59,
        "quote_volume": 270230427.514811,
        "trades": 571312
      },
      {
        "open_time_utc": "2026-10-21T20:00+00:00",
        "open": 84489.59,
        "high": 84847.31,
        "low": 84057.59,
        "close": 84093.42,
        "quote_volume": 185996795.2418769,
        "trades": 374399
      },
      {
        "open_time_utc": "2026-10-22T00:00+00:00",
        "open": 84093.42,
        "high": 84377.21,
        "low": 82670.74,
        "close": 82925.14,
        "quote_volume": 357331481.8776175,
        "trades": 765013
      },
      {
        "open_time_utc": "2026-10-22T04:00+00:00",
        "open": 82925.14,
        "high": 82991.57,
        "low": 82111.0,
        "close": 82239.46,
        "quote_volume": 315012906.339094,
        "trades": 491200
      },
      {
        "open_time_utc": "2026-10-22T08:00+00:00",
        "open": 82239.46,
        "high": 82267.79,
        "low": 81653.0,
        "close": 81750.01,
        "quote_volume": 259278999.3901754,
        "trades": 497177
      },
      {
        "open_time_utc": "2026-10-22T12:00+00:00",
        "open": 81750.01,
        "high": 82086.96,
        "low": 81328.0,
        "close": 81681.69,
        "quote_volume": 350053011.9640797,
        "trades": 871194
      },
      {
        "open_time_utc": "2026-10-22T16:00+00:00",
        "open": 81681.69,
        "high": 81764.01,
        "low": 80939.54,
        "close": 81494.39,
        "quote_volume": 221276262.4123436,
        "trades": 574780
      },
      {
        "open_time_utc": "2026-10-22T20:00+00:00",
        "open": 81494.4,
        "high": 81568.01,
        "low": 81200.0,
        "close": 81416.09,
        "quote_volume": 97959490.1524859,
        "trades": 257857
      },
      {
        "open_time_utc": "2026-10-23T00:00+00:00",
        "open": 81416.09,
        "high": 82033.84,
        "low": 81118.42,
        "close": 81889.32,
        "quote_volume": 237151577.8737253,
        "trades": 539326
      },
      {
        "open_time_utc": "2026-10-23T04:00+00:00",
        "open": 81889.32,
        "high": 81982.54,
        "low": 81542.01,
        "close": 81579.52,
        "quote_volume": 111461958.2731793,
        "trades": 285674
      },
      {
        "open_time_utc": "2026-10-23T08:00+00:00",
        "open": 81579.52,
        "high": 81914.83,
        "low": 81550.09,
        "close": 81726.1,
        "quote_volume": 122533136.7274773,
        "trades": 274056
      },
      {
        "open_time_utc": "2026-10-23T12:00+00:00",
        "open": 81726.09,
        "high": 82060.88,
        "low": 81099.0,
        "close": 81692.01,
        "quote_volume": 257611025.5520818,
        "trades": 630691
      },
      {
        "open_time_utc": "2026-10-23T16:00+00:00",
        "open": 81692.01,
        "high": 81846.26,
        "low": 81250.01,
        "close": 81282.33,
        "quote_volume": 112342971.0760278,
        "trades": 264164
      },
      {
        "open_time_utc": "2026-10-23T20:00+00:00",
        "open": 81282.33,
        "high": 81500.0,
        "low": 80513.0,
        "close": 81189.43,
        "quote_volume": 175522794.0318709,
        "trades": 214472
      },
      {
        "open_time_utc": "2026-10-24T00:00+00:00",
        "open": 81189.44,
        "high": 81213.64,
        "low": 80601.99,
        "close": 80977.92,
        "quote_volume": 102643228.970954,
        "trades": 199927
      },
      {
        "open_time_utc": "2026-10-24T04:00+00:00",
        "open": 80977.92,
        "high": 81097.47,
        "low": 80696.0,
        "close": 80732.01,
        "quote_volume": 165095810.5479767,
        "trades": 165213
      },
      {
        "open_time_utc": "2026-10-24T08:00+00:00",
        "open": 80732.01,
        "high": 80828.91,
        "low": 80451.18,
        "close": 80599.41,
        "quote_volume": 110838452.2732012,
        "trades": 190349
      },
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
        "price_usd": 79910.01,
        "pct_24h": -0.553,
        "volume_24h": 1181647877.3314579,
        "last_updated": null,
        "fetched_at_utc": "2026-10-27T12:05:15+00:00",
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
        "price_usd": 79743.0,
        "pct_24h": -0.59646,
        "volume_24h": 26612342938.0,
        "last_updated": "2026-10-27T12:03:50.000Z",
        "fetched_at_utc": "2026-10-27T12:05:15+00:00",
        "price_diff_pct": 0.20899759617098632,
        "pct_24h_diff": 0.04345999999999994,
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
        "fetched_at_utc": "2026-10-27T12:05:15+00:00",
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
