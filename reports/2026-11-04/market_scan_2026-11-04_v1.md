---
created: 2026-11-04 20:06:21 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: cb068660e8f6
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-11-04 20:06:21 CST
- Run ID：`20261104_120502_74c8f78e`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：cb068660e8f6
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-11-04T12:05:06.284000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-4.271313587963488; ETH 7d=-3.216103065062381.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- UNIUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- PEPEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ripple&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SUIUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=sui&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XAUTUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=tether-gold&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- TRXUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=tron&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=near&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `ZEC` | `WAIT_PULLBACK` | 趋势中，等回调入场 | 1,244.03 - 1,285.67 | 1,103.23 | 1,588.09 | 1,749.72 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 2 | `UNI` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 7.2387 - 7.3879 | 6.7069 | 8.5261 | 9.1325 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 3 | `PEPE` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 4.8842526e-06 - 4.9905036e-06 | 4.52115e-06 | 5.7698344e-06 | 6.1860625e-06 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 4 | `ETH` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 2,297.57 - 2,316.36 | 2,193.04 | 2,534.81 | 2,648.74 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 5 | `BTC` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 78,622.74 - 78,712.68 | 74,600.33 | 86,802.46 | 90,869.83 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `ZEC` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 0.59% | 0.21 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `UNI` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.15% | 0.11 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `PEPE` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.40% | 0.09 pts | EXTERNAL_IDENTITY_AMBIGUOUS, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `ETH` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.25% | 0.08 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `BTC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | n/a | n/a | EXTERNAL_PROVIDER_RATE_LIMITED, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. ZEC `ZECUSDT`

![ZECUSDT evidence chart](charts/cb068660e8f6_ZECUSDT.svg)

- 入选原因：趋势中，等回调入场；24h +9.51%，7d +1.19%，4h RSI 52.70，24h 成交额 $217.2M。
- 交易失效条件：跌破 1103.2296 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_ERROR | CONFIRMED | yes | ZECUSDT | 1,298.68 | +9.51% | $217.2M | 0.00% | 0.00 pts | 2026-11-04T12:05:43+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_OK | CONFIRMED | no | zcash | 1,291.03 | +9.72% | $1.21B | 0.59% | 0.21 pts | 2026-11-04T12:04:52.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-04T12:05:43+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1,298.68 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +9.51% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +1.19% | 判断短线趋势是否延续 |
| 4h EMA20 | 1,225.14 | 判断短期趋势支撑 |
| 4h EMA50 | 1,232.31 | 判断中期趋势支撑 |
| 1d EMA20 | 1,233.04 | 判断日线趋势 |
| 1d EMA50 | 1,207.08 | 判断日线趋势 |
| 4h RSI14 | 52.70 | 判断是否过热/过弱 |
| 4h ATR14 | 52.0443 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 1,120.03 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1,398.14 | TP/压力参考 |
| 支撑位 | 1,233.04 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `1,233.04`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `1,244.03 - 1,285.67`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1,103.23`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1,588.09`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1,749.72`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-02T20:00+00:00 | 1,152.11 | 1,167.03 | 1,126.25 | 1,134.55 | $32.8M | 99893 |
| 2026-11-03T00:00+00:00 | 1,134.57 | 1,161.51 | 1,128.55 | 1,136.58 | $17.8M | 70266 |
| 2026-11-03T04:00+00:00 | 1,136.58 | 1,145.40 | 1,120.03 | 1,139.15 | $12.7M | 46574 |
| 2026-11-03T08:00+00:00 | 1,139.09 | 1,186.66 | 1,124.69 | 1,182.07 | $40.2M | 87260 |
| 2026-11-03T12:00+00:00 | 1,182.02 | 1,216.46 | 1,175.05 | 1,204.13 | $40.2M | 107895 |
| 2026-11-03T16:00+00:00 | 1,204.24 | 1,229.63 | 1,190.00 | 1,207.26 | $19.1M | 59863 |
| 2026-11-03T20:00+00:00 | 1,207.28 | 1,245.13 | 1,201.71 | 1,219.04 | $21.0M | 46674 |
| 2026-11-04T00:00+00:00 | 1,219.02 | 1,225.10 | 1,158.88 | 1,187.50 | $37.1M | 119441 |
| 2026-11-04T04:00+00:00 | 1,187.40 | 1,287.89 | 1,183.49 | 1,281.72 | $50.1M | 125009 |
| 2026-11-04T08:00+00:00 | 1,281.78 | 1,325.27 | 1,278.40 | 1,298.68 | $48.7M | 124867 |

### 2. UNI `UNIUSDT`

![UNIUSDT evidence chart](charts/cb068660e8f6_UNIUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +3.57%，7d +5.85%，4h RSI 54.38，24h 成交额 $53.3M。
- 交易失效条件：跌破 6.706865 或 4h 收盘重新失守关键支撑。
- 主要风险：BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/UNI_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AUNIUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=UNI)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=UNI)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | UNIUSDT | 7.4390 | +3.57% | $53.3M | 0.00% | 0.00 pts | 2026-11-04T12:05:43+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | uniswap | 7.4500 | +3.68% | $569.8M | 0.15% | 0.11 pts | 2026-11-04T12:04:52.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-04T12:05:43+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 7.4390 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +3.57% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +5.85% | 判断短线趋势是否延续 |
| 4h EMA20 | 7.2010 | 判断短期趋势支撑 |
| 4h EMA50 | 7.1388 | 判断中期趋势支撑 |
| 1d EMA20 | 7.2242 | 判断日线趋势 |
| 1d EMA50 | 7.2132 | 判断日线趋势 |
| 4h RSI14 | 54.38 | 判断是否过热/过弱 |
| 4h ATR14 | 0.23379 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 6.8090 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 7.5500 | TP/压力参考 |
| 支撑位 | 7.2242 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `7.2242`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `7.2387 - 7.3879`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `6.7069`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `8.5261`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `9.1325`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-02T20:00+00:00 | 7.0450 | 7.1500 | 6.9910 | 7.0980 | $5.3M | 30957 |
| 2026-11-03T00:00+00:00 | 7.0980 | 7.1540 | 6.8090 | 6.9360 | $9.4M | 45243 |
| 2026-11-03T04:00+00:00 | 6.9360 | 7.1100 | 6.9040 | 7.0340 | $5.7M | 31781 |
| 2026-11-03T08:00+00:00 | 7.0340 | 7.2460 | 6.9960 | 7.1890 | $5.3M | 28862 |
| 2026-11-03T12:00+00:00 | 7.1890 | 7.4070 | 7.1680 | 7.3500 | $12.7M | 44710 |
| 2026-11-03T16:00+00:00 | 7.3510 | 7.3530 | 7.1910 | 7.2230 | $3.8M | 18761 |
| 2026-11-03T20:00+00:00 | 7.2240 | 7.3050 | 7.1350 | 7.2200 | $4.2M | 19626 |
| 2026-11-04T00:00+00:00 | 7.2210 | 7.2550 | 6.9410 | 7.1060 | $8.9M | 44234 |
| 2026-11-04T04:00+00:00 | 7.1040 | 7.5480 | 7.0870 | 7.4730 | $15.0M | 45976 |
| 2026-11-04T08:00+00:00 | 7.4750 | 7.5500 | 7.4290 | 7.4390 | $8.3M | 24777 |

### 3. PEPE `PEPEUSDT`

![PEPEUSDT evidence chart](charts/cb068660e8f6_PEPEUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +4.82%，7d +2.44%，4h RSI 55.67，24h 成交额 $56.6M。
- 交易失效条件：跌破 4.52115e-06 或 4h 收盘重新失守关键支撑。
- 主要风险：BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/PEPE_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=PEPE)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=PEPE)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | PEPEUSDT | 5.03e-06 | +4.82% | $56.6M | 0.00% | 0.00 pts | 2026-11-04T12:05:43+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | pepe | 5.01e-06 | +4.91% | $476.6M | 0.40% | 0.09 pts | 2026-11-04T12:04:52.000Z | EXTERNAL_IDENTITY_AMBIGUOUS | [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-04T12:05:43+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 5.03e-06 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +4.82% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +2.44% | 判断短线趋势是否延续 |
| 4h EMA20 | 4.8745036e-06 | 判断短期趋势支撑 |
| 4h EMA50 | 4.8126903e-06 | 判断中期趋势支撑 |
| 1d EMA20 | 4.5853367e-06 | 判断日线趋势 |
| 1d EMA50 | 4.2773952e-06 | 判断日线趋势 |
| 4h RSI14 | 55.67 | 判断是否过热/过弱 |
| 4h ATR14 | 1.6571429e-07 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 4.59e-06 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 5.68e-06 | TP/压力参考 |
| 支撑位 | 4.8745036e-06 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `4.8745036e-06`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `4.8842526e-06 - 4.9905036e-06`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `4.52115e-06`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `5.7698344e-06`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `6.1860625e-06`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-02T20:00+00:00 | 4.73e-06 | 4.81e-06 | 4.69e-06 | 4.78e-06 | $6.1M | 17857 |
| 2026-11-03T00:00+00:00 | 4.78e-06 | 4.86e-06 | 4.66e-06 | 4.7e-06 | $6.7M | 23326 |
| 2026-11-03T04:00+00:00 | 4.69e-06 | 4.76e-06 | 4.67e-06 | 4.69e-06 | $4.7M | 19712 |
| 2026-11-03T08:00+00:00 | 4.69e-06 | 4.84e-06 | 4.66e-06 | 4.79e-06 | $5.1M | 17036 |
| 2026-11-03T12:00+00:00 | 4.79e-06 | 5.01e-06 | 4.76e-06 | 4.89e-06 | $19.8M | 47995 |
| 2026-11-03T16:00+00:00 | 4.89e-06 | 4.91e-06 | 4.81e-06 | 4.87e-06 | $4.9M | 16201 |
| 2026-11-03T20:00+00:00 | 4.87e-06 | 4.94e-06 | 4.82e-06 | 4.87e-06 | $3.4M | 11085 |
| 2026-11-04T00:00+00:00 | 4.86e-06 | 4.89e-06 | 4.72e-06 | 4.82e-06 | $7.3M | 28843 |
| 2026-11-04T04:00+00:00 | 4.81e-06 | 5.03e-06 | 4.8e-06 | 5e-06 | $10.4M | 35365 |
| 2026-11-04T08:00+00:00 | 5e-06 | 5.18e-06 | 4.99e-06 | 5.03e-06 | $10.6M | 35174 |

### 4. ETH `ETHUSDT`

![ETHUSDT evidence chart](charts/cb068660e8f6_ETHUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +2.52%，7d -0.51%，4h RSI 53.98，24h 成交额 $476.7M。
- 交易失效条件：跌破 2193.0434 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/ETH_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=ETH)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=ETH)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | ETHUSDT | 2,327.96 | +2.52% | $476.7M | 0.00% | 0.00 pts | 2026-11-04T12:05:43+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ethereum | 2,322.21 | +2.60% | $11.54B | 0.25% | 0.08 pts | 2026-11-04T12:04:52.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-04T12:05:43+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 2,327.96 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +2.52% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -0.51% | 判断短线趋势是否延续 |
| 4h EMA20 | 2,279.33 | 判断短期趋势支撑 |
| 4h EMA50 | 2,292.98 | 判断中期趋势支撑 |
| 1d EMA20 | 2,351.10 | 判断日线趋势 |
| 1d EMA50 | 2,410.58 | 判断日线趋势 |
| 4h RSI14 | 53.98 | 判断是否过热/过弱 |
| 4h ATR14 | 33.4014 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 2,226.44 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 2,379.55 | TP/压力参考 |
| 支撑位 | 2,292.98 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `2,292.98`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `2,297.57 - 2,316.36`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `2,193.04`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `2,534.81`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `2,648.74`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-02T20:00+00:00 | 2,254.17 | 2,261.67 | 2,245.24 | 2,253.29 | $38.5M | 208068 |
| 2026-11-03T00:00+00:00 | 2,253.30 | 2,264.66 | 2,244.70 | 2,253.49 | $35.2M | 194008 |
| 2026-11-03T04:00+00:00 | 2,253.49 | 2,265.44 | 2,241.15 | 2,258.64 | $73.6M | 222347 |
| 2026-11-03T08:00+00:00 | 2,258.65 | 2,275.00 | 2,250.68 | 2,267.14 | $43.8M | 202424 |
| 2026-11-03T12:00+00:00 | 2,267.13 | 2,309.00 | 2,264.14 | 2,299.41 | $101.2M | 409128 |
| 2026-11-03T16:00+00:00 | 2,299.41 | 2,303.83 | 2,284.51 | 2,287.04 | $39.9M | 186234 |
| 2026-11-03T20:00+00:00 | 2,287.03 | 2,299.99 | 2,273.21 | 2,274.77 | $41.5M | 184609 |
| 2026-11-04T00:00+00:00 | 2,274.77 | 2,281.15 | 2,226.44 | 2,249.34 | $83.9M | 484016 |
| 2026-11-04T04:00+00:00 | 2,249.34 | 2,313.50 | 2,247.64 | 2,303.60 | $112.3M | 486205 |
| 2026-11-04T08:00+00:00 | 2,303.61 | 2,339.27 | 2,303.50 | 2,327.96 | $95.1M | 283084 |

### 5. BTC `BTCUSDT`

![BTCUSDT evidence chart](charts/cb068660e8f6_BTCUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +1.58%，7d -2.81%，4h RSI 48.71，24h 成交额 $1.16B。
- 交易失效条件：跌破 74600.334 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/BTC_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=BTC)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=BTC)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | BTCUSDT | 78,477.25 | +1.58% | $1.16B | 0.00% | 0.00 pts | 2026-11-04T12:05:43+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-04T12:05:43+00:00 | EXTERNAL_PROVIDER_RATE_LIMITED | Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429 |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-04T12:05:43+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 78,477.25 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +1.58% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -2.81% | 判断短线趋势是否延续 |
| 4h EMA20 | 77,684.19 | 判断短期趋势支撑 |
| 4h EMA50 | 78,465.81 | 判断中期趋势支撑 |
| 1d EMA20 | 79,885.44 | 判断日线趋势 |
| 1d EMA50 | 80,146.85 | 判断日线趋势 |
| 4h RSI14 | 48.71 | 判断是否过热/过弱 |
| 4h ATR14 | 894.89 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 75,736.38 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 81,971.00 | TP/压力参考 |
| 支撑位 | 78,465.81 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `78,465.81`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `78,622.74 - 78,712.68`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `74,600.33`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `86,802.46`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `90,869.83`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-02T20:00+00:00 | 77,096.28 | 77,220.00 | 76,714.76 | 76,816.00 | $118.1M | 426195 |
| 2026-11-03T00:00+00:00 | 76,816.01 | 77,314.01 | 76,541.60 | 76,937.05 | $242.0M | 517956 |
| 2026-11-03T04:00+00:00 | 76,937.06 | 77,156.01 | 76,388.88 | 76,829.55 | $159.9M | 350761 |
| 2026-11-03T08:00+00:00 | 76,829.56 | 77,279.07 | 76,512.00 | 77,108.37 | $129.5M | 335434 |
| 2026-11-03T12:00+00:00 | 77,108.37 | 77,886.86 | 77,002.44 | 77,688.47 | $238.1M | 802192 |
| 2026-11-03T16:00+00:00 | 77,688.47 | 77,892.85 | 77,380.00 | 77,612.00 | $120.2M | 427595 |
| 2026-11-03T20:00+00:00 | 77,612.00 | 78,063.30 | 77,421.19 | 77,453.86 | $79.7M | 289788 |
| 2026-11-04T00:00+00:00 | 77,453.85 | 77,544.01 | 75,736.38 | 76,496.04 | $301.3M | 997123 |
| 2026-11-04T04:00+00:00 | 76,496.05 | 78,374.42 | 76,434.11 | 78,140.00 | $249.8M | 697339 |
| 2026-11-04T08:00+00:00 | 78,140.01 | 78,718.00 | 78,140.01 | 78,477.25 | $163.7M | 365150 |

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
    "price": 1298.68,
    "score": 41.82341261942354,
    "setup": "趋势中，等回调入场",
    "verdict": "只观察",
    "entry_low": 1244.0335,
    "entry_high": 1285.6689285714285,
    "stop_loss": 1103.22955,
    "take_profit_1": 1588.094542857143,
    "take_profit_2": 1749.7162071428575,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 9.51,
    "pct_3d": 5.2406382444226685,
    "pct_7d": 1.186645369901429,
    "quote_volume_24h": 217185988.14421,
    "trades_24h": 586144,
    "high_low_range_24h": 14.357828247963544,
    "rsi_1h": 67.12976647945612,
    "rsi_4h": 52.701883809774735,
    "ema20_4h": 1225.138644837005,
    "ema50_4h": 1232.3129728603246,
    "ema20_1d": 1233.0362236460169,
    "ema50_1d": 1207.0766806948898,
    "atr_4h": 52.04428571428572,
    "macd_hist_4h": 11.435240157195185,
    "volume_ratio_24h": 1.287493342439735,
    "support_level": 1233.0362236460169,
    "recent_low_4h_18": 1120.03,
    "recent_high_4h_36": 1398.14,
    "distance_to_support_pct": 5.323750843254094,
    "binance_trade_url": "https://www.binance.com/en/trade/ZEC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ZEC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ZEC",
    "invalidation": "跌破 1103.2296 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-10-30T12:00+00:00",
        "open": 1239.31,
        "high": 1261.31,
        "low": 1215.73,
        "close": 1227.4,
        "quote_volume": 34980859.22308,
        "trades": 124073
      },
      {
        "open_time_utc": "2026-10-30T16:00+00:00",
        "open": 1227.43,
        "high": 1243.87,
        "low": 1208.1,
        "close": 1229.81,
        "quote_volume": 23759219.32505,
        "trades": 109082
      },
      {
        "open_time_utc": "2026-10-30T20:00+00:00",
        "open": 1229.72,
        "high": 1273.0,
        "low": 1220.79,
        "close": 1269.94,
        "quote_volume": 11571635.88454,
        "trades": 43540
      },
      {
        "open_time_utc": "2026-10-31T00:00+00:00",
        "open": 1269.92,
        "high": 1297.77,
        "low": 1262.7,
        "close": 1264.99,
        "quote_volume": 23435224.18565,
        "trades": 97814
      },
      {
        "open_time_utc": "2026-10-31T04:00+00:00",
        "open": 1265.0,
        "high": 1277.47,
        "low": 1254.15,
        "close": 1272.66,
        "quote_volume": 10981300.80988,
        "trades": 68286
      },
      {
        "open_time_utc": "2026-10-31T08:00+00:00",
        "open": 1272.69,
        "high": 1289.0,
        "low": 1260.43,
        "close": 1281.69,
        "quote_volume": 12987796.42805,
        "trades": 52049
      },
      {
        "open_time_utc": "2026-10-31T12:00+00:00",
        "open": 1281.56,
        "high": 1290.83,
        "low": 1273.2,
        "close": 1284.84,
        "quote_volume": 13429209.46015,
        "trades": 54348
      },
      {
        "open_time_utc": "2026-10-31T16:00+00:00",
        "open": 1284.85,
        "high": 1288.41,
        "low": 1270.43,
        "close": 1273.76,
        "quote_volume": 7762152.76471,
        "trades": 33569
      },
      {
        "open_time_utc": "2026-10-31T20:00+00:00",
        "open": 1273.75,
        "high": 1285.29,
        "low": 1244.14,
        "close": 1251.42,
        "quote_volume": 12687282.83911,
        "trades": 51649
      },
      {
        "open_time_utc": "2026-11-01T00:00+00:00",
        "open": 1251.48,
        "high": 1264.0,
        "low": 1238.84,
        "close": 1244.04,
        "quote_volume": 21030183.38082,
        "trades": 55929
      },
      {
        "open_time_utc": "2026-11-01T04:00+00:00",
        "open": 1244.0,
        "high": 1255.51,
        "low": 1239.45,
        "close": 1245.53,
        "quote_volume": 9462020.54437,
        "trades": 47634
      },
      {
        "open_time_utc": "2026-11-01T08:00+00:00",
        "open": 1245.53,
        "high": 1254.53,
        "low": 1242.0,
        "close": 1242.16,
        "quote_volume": 13721755.49222,
        "trades": 69125
      },
      {
        "open_time_utc": "2026-11-01T12:00+00:00",
        "open": 1242.24,
        "high": 1247.78,
        "low": 1219.45,
        "close": 1238.3,
        "quote_volume": 24408452.69749,
        "trades": 66621
      },
      {
        "open_time_utc": "2026-11-01T16:00+00:00",
        "open": 1238.28,
        "high": 1240.09,
        "low": 1214.72,
        "close": 1217.83,
        "quote_volume": 8801165.08268,
        "trades": 26127
      },
      {
        "open_time_utc": "2026-11-01T20:00+00:00",
        "open": 1217.87,
        "high": 1242.91,
        "low": 1210.62,
        "close": 1234.56,
        "quote_volume": 10647921.10771,
        "trades": 36435
      },
      {
        "open_time_utc": "2026-11-02T00:00+00:00",
        "open": 1234.68,
        "high": 1281.2,
        "low": 1220.0,
        "close": 1278.17,
        "quote_volume": 25944722.39452,
        "trades": 77940
      },
      {
        "open_time_utc": "2026-11-02T04:00+00:00",
        "open": 1278.17,
        "high": 1284.96,
        "low": 1258.02,
        "close": 1263.0,
        "quote_volume": 27315822.93672,
        "trades": 90975
      },
      {
        "open_time_utc": "2026-11-02T08:00+00:00",
        "open": 1262.9,
        "high": 1269.08,
        "low": 1242.9,
        "close": 1250.31,
        "quote_volume": 11744321.13205,
        "trades": 45270
      },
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
        "price_usd": 1298.68,
        "pct_24h": 9.51,
        "volume_24h": 217185988.14421,
        "last_updated": null,
        "fetched_at_utc": "2026-11-04T12:05:43+00:00",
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
              "row_index": 27,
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
              "row_index": 28,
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
        "price_usd": 1291.03,
        "pct_24h": 9.72137,
        "volume_24h": 1213261223.0,
        "last_updated": "2026-11-04T12:04:52.000Z",
        "fetched_at_utc": "2026-11-04T12:05:43+00:00",
        "price_diff_pct": 0.5890596605784405,
        "pct_24h_diff": 0.2113700000000005,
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
        "fetched_at_utc": "2026-11-04T12:05:43+00:00",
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
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "ZECUSDT",
          "interval": "1d",
          "row_index": 27,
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
          "row_index": 28,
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
    "symbol": "UNIUSDT",
    "base_asset": "UNI",
    "price": 7.439,
    "score": 55.63230124276893,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 7.238666234851137,
    "entry_high": 7.387867799252631,
    "stop_loss": 6.706865,
    "take_profit_1": 8.526071051155654,
    "take_profit_2": 9.132473068207538,
    "risk_reward_1": 2.0000000000000013,
    "risk_reward_2": 3.0000000000000013,
    "pct_24h": 3.57,
    "pct_3d": 2.6635385040022053,
    "pct_7d": 5.848036425725667,
    "quote_volume_24h": 53335041.90341,
    "trades_24h": 198889,
    "high_low_range_24h": 8.773951880132547,
    "rsi_1h": 67.78350515463922,
    "rsi_4h": 54.37817258883248,
    "ema20_4h": 7.200980358419718,
    "ema50_4h": 7.138815760199638,
    "ema20_1d": 7.2242177992526315,
    "ema50_1d": 7.21322767178401,
    "atr_4h": 0.23378571428571432,
    "macd_hist_4h": 0.025721641492080324,
    "volume_ratio_24h": 0.98939402791415,
    "support_level": 7.2242177992526315,
    "recent_low_4h_18": 6.809,
    "recent_high_4h_36": 7.55,
    "distance_to_support_pct": 2.97308589961931,
    "binance_trade_url": "https://www.binance.com/en/trade/UNI_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AUNIUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=UNI",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=UNI",
    "invalidation": "跌破 6.706865 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-29T12:00+00:00",
        "open": 7.184,
        "high": 7.425,
        "low": 7.129,
        "close": 7.398,
        "quote_volume": 12316432.29041,
        "trades": 48571
      },
      {
        "open_time_utc": "2026-10-29T16:00+00:00",
        "open": 7.399,
        "high": 7.521,
        "low": 7.153,
        "close": 7.175,
        "quote_volume": 8063707.46705,
        "trades": 35624
      },
      {
        "open_time_utc": "2026-10-29T20:00+00:00",
        "open": 7.176,
        "high": 7.18,
        "low": 6.254,
        "close": 6.471,
        "quote_volume": 51076763.25796,
        "trades": 265467
      },
      {
        "open_time_utc": "2026-10-30T00:00+00:00",
        "open": 6.469,
        "high": 6.77,
        "low": 6.261,
        "close": 6.734,
        "quote_volume": 28082280.22016,
        "trades": 105558
      },
      {
        "open_time_utc": "2026-10-30T04:00+00:00",
        "open": 6.734,
        "high": 6.892,
        "low": 6.672,
        "close": 6.702,
        "quote_volume": 11713942.77468,
        "trades": 46750
      },
      {
        "open_time_utc": "2026-10-30T08:00+00:00",
        "open": 6.701,
        "high": 6.979,
        "low": 6.668,
        "close": 6.885,
        "quote_volume": 14559332.65545,
        "trades": 62838
      },
      {
        "open_time_utc": "2026-10-30T12:00+00:00",
        "open": 6.883,
        "high": 7.167,
        "low": 6.79,
        "close": 6.958,
        "quote_volume": 18939015.54415,
        "trades": 71438
      },
      {
        "open_time_utc": "2026-10-30T16:00+00:00",
        "open": 6.957,
        "high": 7.058,
        "low": 6.851,
        "close": 6.968,
        "quote_volume": 6783847.35418,
        "trades": 39334
      },
      {
        "open_time_utc": "2026-10-30T20:00+00:00",
        "open": 6.968,
        "high": 7.208,
        "low": 6.9,
        "close": 7.161,
        "quote_volume": 6082463.80863,
        "trades": 28695
      },
      {
        "open_time_utc": "2026-10-31T00:00+00:00",
        "open": 7.162,
        "high": 7.247,
        "low": 6.976,
        "close": 6.984,
        "quote_volume": 8738017.4007,
        "trades": 42143
      },
      {
        "open_time_utc": "2026-10-31T04:00+00:00",
        "open": 6.985,
        "high": 7.061,
        "low": 6.893,
        "close": 6.984,
        "quote_volume": 6243588.58167,
        "trades": 27930
      },
      {
        "open_time_utc": "2026-10-31T08:00+00:00",
        "open": 6.983,
        "high": 7.021,
        "low": 6.924,
        "close": 6.958,
        "quote_volume": 4144359.32396,
        "trades": 19515
      },
      {
        "open_time_utc": "2026-10-31T12:00+00:00",
        "open": 6.96,
        "high": 7.074,
        "low": 6.948,
        "close": 7.036,
        "quote_volume": 4621189.13312,
        "trades": 19591
      },
      {
        "open_time_utc": "2026-10-31T16:00+00:00",
        "open": 7.039,
        "high": 7.167,
        "low": 7.001,
        "close": 7.119,
        "quote_volume": 4209694.13413,
        "trades": 15799
      },
      {
        "open_time_utc": "2026-10-31T20:00+00:00",
        "open": 7.119,
        "high": 7.185,
        "low": 7.078,
        "close": 7.103,
        "quote_volume": 3427093.11544,
        "trades": 12034
      },
      {
        "open_time_utc": "2026-11-01T00:00+00:00",
        "open": 7.102,
        "high": 7.177,
        "low": 7.075,
        "close": 7.108,
        "quote_volume": 3045542.96604,
        "trades": 12102
      },
      {
        "open_time_utc": "2026-11-01T04:00+00:00",
        "open": 7.109,
        "high": 7.33,
        "low": 7.021,
        "close": 7.287,
        "quote_volume": 10218481.69697,
        "trades": 34747
      },
      {
        "open_time_utc": "2026-11-01T08:00+00:00",
        "open": 7.288,
        "high": 7.317,
        "low": 7.215,
        "close": 7.217,
        "quote_volume": 9989804.3612,
        "trades": 55101
      },
      {
        "open_time_utc": "2026-11-01T12:00+00:00",
        "open": 7.217,
        "high": 7.4,
        "low": 7.17,
        "close": 7.255,
        "quote_volume": 10727608.27525,
        "trades": 47518
      },
      {
        "open_time_utc": "2026-11-01T16:00+00:00",
        "open": 7.256,
        "high": 7.261,
        "low": 7.06,
        "close": 7.119,
        "quote_volume": 5317374.73955,
        "trades": 26787
      },
      {
        "open_time_utc": "2026-11-01T20:00+00:00",
        "open": 7.121,
        "high": 7.265,
        "low": 7.1,
        "close": 7.217,
        "quote_volume": 2759946.42099,
        "trades": 15314
      },
      {
        "open_time_utc": "2026-11-02T00:00+00:00",
        "open": 7.217,
        "high": 7.348,
        "low": 7.16,
        "close": 7.301,
        "quote_volume": 5143719.31113,
        "trades": 29067
      },
      {
        "open_time_utc": "2026-11-02T04:00+00:00",
        "open": 7.3,
        "high": 7.313,
        "low": 7.133,
        "close": 7.194,
        "quote_volume": 7158903.09889,
        "trades": 43077
      },
      {
        "open_time_utc": "2026-11-02T08:00+00:00",
        "open": 7.193,
        "high": 7.322,
        "low": 7.132,
        "close": 7.177,
        "quote_volume": 9305389.07975,
        "trades": 34946
      },
      {
        "open_time_utc": "2026-11-02T12:00+00:00",
        "open": 7.178,
        "high": 7.351,
        "low": 7.164,
        "close": 7.202,
        "quote_volume": 8260849.95196,
        "trades": 50185
      },
      {
        "open_time_utc": "2026-11-02T16:00+00:00",
        "open": 7.203,
        "high": 7.255,
        "low": 6.966,
        "close": 7.047,
        "quote_volume": 7438829.0864,
        "trades": 37279
      },
      {
        "open_time_utc": "2026-11-02T20:00+00:00",
        "open": 7.045,
        "high": 7.15,
        "low": 6.991,
        "close": 7.098,
        "quote_volume": 5274368.09759,
        "trades": 30957
      },
      {
        "open_time_utc": "2026-11-03T00:00+00:00",
        "open": 7.098,
        "high": 7.154,
        "low": 6.809,
        "close": 6.936,
        "quote_volume": 9367789.41517,
        "trades": 45243
      },
      {
        "open_time_utc": "2026-11-03T04:00+00:00",
        "open": 6.936,
        "high": 7.11,
        "low": 6.904,
        "close": 7.034,
        "quote_volume": 5723576.42979,
        "trades": 31781
      },
      {
        "open_time_utc": "2026-11-03T08:00+00:00",
        "open": 7.034,
        "high": 7.246,
        "low": 6.996,
        "close": 7.189,
        "quote_volume": 5303545.06332,
        "trades": 28862
      },
      {
        "open_time_utc": "2026-11-03T12:00+00:00",
        "open": 7.189,
        "high": 7.407,
        "low": 7.168,
        "close": 7.35,
        "quote_volume": 12747620.10907,
        "trades": 44710
      },
      {
        "open_time_utc": "2026-11-03T16:00+00:00",
        "open": 7.351,
        "high": 7.353,
        "low": 7.191,
        "close": 7.223,
        "quote_volume": 3781508.89769,
        "trades": 18761
      },
      {
        "open_time_utc": "2026-11-03T20:00+00:00",
        "open": 7.224,
        "high": 7.305,
        "low": 7.135,
        "close": 7.22,
        "quote_volume": 4226522.57234,
        "trades": 19626
      },
      {
        "open_time_utc": "2026-11-04T00:00+00:00",
        "open": 7.221,
        "high": 7.255,
        "low": 6.941,
        "close": 7.106,
        "quote_volume": 8879423.62536,
        "trades": 44234
      },
      {
        "open_time_utc": "2026-11-04T04:00+00:00",
        "open": 7.104,
        "high": 7.548,
        "low": 7.087,
        "close": 7.473,
        "quote_volume": 14961205.58884,
        "trades": 45976
      },
      {
        "open_time_utc": "2026-11-04T08:00+00:00",
        "open": 7.475,
        "high": 7.55,
        "low": 7.429,
        "close": 7.439,
        "quote_volume": 8336429.21974,
        "trades": 24777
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
        "provider_asset_id": "UNIUSDT",
        "provider_symbol": "UNIUSDT",
        "price_usd": 7.439,
        "pct_24h": 3.57,
        "volume_24h": 53335041.90341,
        "last_updated": null,
        "fetched_at_utc": "2026-11-04T12:05:43+00:00",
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
        "price_usd": 7.45,
        "pct_24h": 3.6763,
        "volume_24h": 569837232.0,
        "last_updated": "2026-11-04T12:04:52.000Z",
        "fetched_at_utc": "2026-11-04T12:05:43+00:00",
        "price_diff_pct": 0.14786933727651727,
        "pct_24h_diff": 0.10630000000000006,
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
        "fetched_at_utc": "2026-11-04T12:05:43+00:00",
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
    "symbol": "PEPEUSDT",
    "base_asset": "PEPE",
    "price": 5.03e-06,
    "score": 52.720238521540416,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 4.884252632215342e-06,
    "entry_high": 4.990503624965411e-06,
    "stop_loss": 4.52115e-06,
    "take_profit_1": 5.76983438577113e-06,
    "take_profit_2": 6.186062514361507e-06,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 4.822,
    "pct_3d": 2.862985685071573,
    "pct_7d": 2.4439918533605054,
    "quote_volume_24h": 56642044.21344448,
    "trades_24h": 175659,
    "high_low_range_24h": 9.745762711864426,
    "rsi_1h": 59.32203389830504,
    "rsi_4h": 55.67010309278348,
    "ema20_4h": 4.874503624965411e-06,
    "ema50_4h": 4.812690298588895e-06,
    "ema20_1d": 4.585336679073446e-06,
    "ema50_1d": 4.277395156972726e-06,
    "atr_4h": 1.6571428571428576e-07,
    "macd_hist_4h": 2.1893492024058526e-08,
    "volume_ratio_24h": 0.545124353888652,
    "support_level": 4.874503624965411e-06,
    "recent_low_4h_18": 4.59e-06,
    "recent_high_4h_36": 5.68e-06,
    "distance_to_support_pct": 3.1899940383302683,
    "binance_trade_url": "https://www.binance.com/en/trade/PEPE_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=PEPE",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=PEPE",
    "invalidation": "跌破 4.52115e-06 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-10-30T12:00+00:00",
        "open": 5.28e-06,
        "high": 5.41e-06,
        "low": 4.96e-06,
        "close": 5.08e-06,
        "quote_volume": 49857286.52582341,
        "trades": 174005
      },
      {
        "open_time_utc": "2026-10-30T16:00+00:00",
        "open": 5.08e-06,
        "high": 5.29e-06,
        "low": 5.01e-06,
        "close": 5.09e-06,
        "quote_volume": 19764245.77799025,
        "trades": 87030
      },
      {
        "open_time_utc": "2026-10-30T20:00+00:00",
        "open": 5.09e-06,
        "high": 5.11e-06,
        "low": 4.91e-06,
        "close": 4.94e-06,
        "quote_volume": 7713818.11974741,
        "trades": 31071
      },
      {
        "open_time_utc": "2026-10-31T00:00+00:00",
        "open": 4.94e-06,
        "high": 5.05e-06,
        "low": 4.9e-06,
        "close": 4.93e-06,
        "quote_volume": 6453620.03716849,
        "trades": 23646
      },
      {
        "open_time_utc": "2026-10-31T04:00+00:00",
        "open": 4.92e-06,
        "high": 5.14e-06,
        "low": 4.81e-06,
        "close": 5.07e-06,
        "quote_volume": 11028874.26968936,
        "trades": 37163
      },
      {
        "open_time_utc": "2026-10-31T08:00+00:00",
        "open": 5.07e-06,
        "high": 5.15e-06,
        "low": 4.98e-06,
        "close": 5.08e-06,
        "quote_volume": 9252979.25744992,
        "trades": 30704
      },
      {
        "open_time_utc": "2026-10-31T12:00+00:00",
        "open": 5.07e-06,
        "high": 5.09e-06,
        "low": 4.97e-06,
        "close": 4.99e-06,
        "quote_volume": 6442849.97509824,
        "trades": 25893
      },
      {
        "open_time_utc": "2026-10-31T16:00+00:00",
        "open": 4.99e-06,
        "high": 5.11e-06,
        "low": 4.95e-06,
        "close": 5.01e-06,
        "quote_volume": 8047956.39786844,
        "trades": 27714
      },
      {
        "open_time_utc": "2026-10-31T20:00+00:00",
        "open": 5.01e-06,
        "high": 5.07e-06,
        "low": 4.97e-06,
        "close": 5e-06,
        "quote_volume": 4351937.23353211,
        "trades": 19078
      },
      {
        "open_time_utc": "2026-11-01T00:00+00:00",
        "open": 5e-06,
        "high": 5.1e-06,
        "low": 4.98e-06,
        "close": 5.05e-06,
        "quote_volume": 7230912.59712151,
        "trades": 33108
      },
      {
        "open_time_utc": "2026-11-01T04:00+00:00",
        "open": 5.05e-06,
        "high": 5.05e-06,
        "low": 4.91e-06,
        "close": 5.01e-06,
        "quote_volume": 8356300.49446293,
        "trades": 37433
      },
      {
        "open_time_utc": "2026-11-01T08:00+00:00",
        "open": 5e-06,
        "high": 5.05e-06,
        "low": 4.89e-06,
        "close": 4.91e-06,
        "quote_volume": 8818041.29593679,
        "trades": 49288
      },
      {
        "open_time_utc": "2026-11-01T12:00+00:00",
        "open": 4.92e-06,
        "high": 4.95e-06,
        "low": 4.8e-06,
        "close": 4.82e-06,
        "quote_volume": 9568936.31375322,
        "trades": 41446
      },
      {
        "open_time_utc": "2026-11-01T16:00+00:00",
        "open": 4.81e-06,
        "high": 4.92e-06,
        "low": 4.81e-06,
        "close": 4.9e-06,
        "quote_volume": 3037646.66152763,
        "trades": 16271
      },
      {
        "open_time_utc": "2026-11-01T20:00+00:00",
        "open": 4.9e-06,
        "high": 4.94e-06,
        "low": 4.82e-06,
        "close": 4.88e-06,
        "quote_volume": 2706908.59224081,
        "trades": 15480
      },
      {
        "open_time_utc": "2026-11-02T00:00+00:00",
        "open": 4.89e-06,
        "high": 5e-06,
        "low": 4.86e-06,
        "close": 4.92e-06,
        "quote_volume": 6007929.58499202,
        "trades": 25602
      },
      {
        "open_time_utc": "2026-11-02T04:00+00:00",
        "open": 4.92e-06,
        "high": 4.95e-06,
        "low": 4.77e-06,
        "close": 4.82e-06,
        "quote_volume": 7123569.14970179,
        "trades": 24512
      },
      {
        "open_time_utc": "2026-11-02T08:00+00:00",
        "open": 4.81e-06,
        "high": 4.91e-06,
        "low": 4.81e-06,
        "close": 4.85e-06,
        "quote_volume": 5649922.30173465,
        "trades": 20644
      },
      {
        "open_time_utc": "2026-11-02T12:00+00:00",
        "open": 4.85e-06,
        "high": 4.89e-06,
        "low": 4.65e-06,
        "close": 4.68e-06,
        "quote_volume": 11155641.87142435,
        "trades": 39696
      },
      {
        "open_time_utc": "2026-11-02T16:00+00:00",
        "open": 4.68e-06,
        "high": 4.74e-06,
        "low": 4.59e-06,
        "close": 4.73e-06,
        "quote_volume": 11381273.80002227,
        "trades": 33289
      },
      {
        "open_time_utc": "2026-11-02T20:00+00:00",
        "open": 4.73e-06,
        "high": 4.81e-06,
        "low": 4.69e-06,
        "close": 4.78e-06,
        "quote_volume": 6056135.39376708,
        "trades": 17857
      },
      {
        "open_time_utc": "2026-11-03T00:00+00:00",
        "open": 4.78e-06,
        "high": 4.86e-06,
        "low": 4.66e-06,
        "close": 4.7e-06,
        "quote_volume": 6673947.13223787,
        "trades": 23326
      },
      {
        "open_time_utc": "2026-11-03T04:00+00:00",
        "open": 4.69e-06,
        "high": 4.76e-06,
        "low": 4.67e-06,
        "close": 4.69e-06,
        "quote_volume": 4685724.474886,
        "trades": 19712
      },
      {
        "open_time_utc": "2026-11-03T08:00+00:00",
        "open": 4.69e-06,
        "high": 4.84e-06,
        "low": 4.66e-06,
        "close": 4.79e-06,
        "quote_volume": 5094372.68563309,
        "trades": 17036
      },
      {
        "open_time_utc": "2026-11-03T12:00+00:00",
        "open": 4.79e-06,
        "high": 5.01e-06,
        "low": 4.76e-06,
        "close": 4.89e-06,
        "quote_volume": 19767258.11818956,
        "trades": 47995
      },
      {
        "open_time_utc": "2026-11-03T16:00+00:00",
        "open": 4.89e-06,
        "high": 4.91e-06,
        "low": 4.81e-06,
        "close": 4.87e-06,
        "quote_volume": 4874333.62544879,
        "trades": 16201
      },
      {
        "open_time_utc": "2026-11-03T20:00+00:00",
        "open": 4.87e-06,
        "high": 4.94e-06,
        "low": 4.82e-06,
        "close": 4.87e-06,
        "quote_volume": 3364160.37549016,
        "trades": 11085
      },
      {
        "open_time_utc": "2026-11-04T00:00+00:00",
        "open": 4.86e-06,
        "high": 4.89e-06,
        "low": 4.72e-06,
        "close": 4.82e-06,
        "quote_volume": 7278141.50015599,
        "trades": 28843
      },
      {
        "open_time_utc": "2026-11-04T04:00+00:00",
        "open": 4.81e-06,
        "high": 5.03e-06,
        "low": 4.8e-06,
        "close": 5e-06,
        "quote_volume": 10437997.47150385,
        "trades": 35365
      },
      {
        "open_time_utc": "2026-11-04T08:00+00:00",
        "open": 5e-06,
        "high": 5.18e-06,
        "low": 4.99e-06,
        "close": 5.03e-06,
        "quote_volume": 10588751.18347372,
        "trades": 35174
      }
    ],
    "risks": [
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "External validation is degraded; this candidate is not a clean data sample.",
      "Paper mode allows degraded validation; candidate is excluded from clean-data samples."
    ],
    "data_quality_status": "DATA_WARNING",
    "data_quality_message": "DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_OK",
        "provider_asset_id": "PEPEUSDT",
        "provider_symbol": "PEPEUSDT",
        "price_usd": 5.03e-06,
        "pct_24h": 4.822,
        "volume_24h": 56642044.21344448,
        "last_updated": null,
        "fetched_at_utc": "2026-11-04T12:05:43+00:00",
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
        "price_usd": 5.01e-06,
        "pct_24h": 4.91061,
        "volume_24h": 476587339.0,
        "last_updated": "2026-11-04T12:04:52.000Z",
        "fetched_at_utc": "2026-11-04T12:05:43+00:00",
        "price_diff_pct": 0.3976143141153043,
        "pct_24h_diff": 0.08861000000000008,
        "volume_note": "CoinGecko total market volume; not the same venue scope as Binance quoteVolume.",
        "message": "[EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank",
        "blocking": false,
        "identity_status": "UNCONFIRMED",
        "issues": [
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
        "fetched_at_utc": "2026-11-04T12:05:43+00:00",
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
    "rank": 4,
    "symbol": "ETHUSDT",
    "base_asset": "ETH",
    "price": 2327.96,
    "score": 27.636082094355785,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 2297.56914843334,
    "entry_high": 2316.3641820692014,
    "stop_loss": 2193.0434,
    "take_profit_1": 2534.8131957538117,
    "take_profit_2": 2648.736461005082,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 2.516,
    "pct_3d": 2.9205535169547714,
    "pct_7d": -0.5145299145299154,
    "quote_volume_24h": 476732099.908604,
    "trades_24h": 2039247,
    "high_low_range_24h": 5.067731445716017,
    "rsi_1h": 62.265124161815535,
    "rsi_4h": 53.98475103292586,
    "ema20_4h": 2279.3314933597203,
    "ema50_4h": 2292.9831820692016,
    "ema20_1d": 2351.1011714812953,
    "ema50_1d": 2410.582327938591,
    "atr_4h": 33.40142857142853,
    "macd_hist_4h": 6.23396380306322,
    "volume_ratio_24h": 0.8559107519321472,
    "support_level": 2292.9831820692016,
    "recent_low_4h_18": 2226.44,
    "recent_high_4h_36": 2379.55,
    "distance_to_support_pct": 1.5253848438275597,
    "binance_trade_url": "https://www.binance.com/en/trade/ETH_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ETH",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ETH",
    "invalidation": "跌破 2193.0434 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-29T12:00+00:00",
        "open": 2325.28,
        "high": 2373.0,
        "low": 2313.65,
        "close": 2369.06,
        "quote_volume": 119281237.133782,
        "trades": 546824
      },
      {
        "open_time_utc": "2026-10-29T16:00+00:00",
        "open": 2369.07,
        "high": 2379.55,
        "low": 2324.38,
        "close": 2336.89,
        "quote_volume": 137231098.522613,
        "trades": 472949
      },
      {
        "open_time_utc": "2026-10-29T20:00+00:00",
        "open": 2336.9,
        "high": 2337.1,
        "low": 2233.0,
        "close": 2253.13,
        "quote_volume": 476519033.764358,
        "trades": 1164281
      },
      {
        "open_time_utc": "2026-10-30T00:00+00:00",
        "open": 2253.13,
        "high": 2257.8,
        "low": 2174.08,
        "close": 2237.82,
        "quote_volume": 337397914.873321,
        "trades": 1386429
      },
      {
        "open_time_utc": "2026-10-30T04:00+00:00",
        "open": 2237.82,
        "high": 2259.02,
        "low": 2226.8,
        "close": 2237.07,
        "quote_volume": 144099749.60516,
        "trades": 501806
      },
      {
        "open_time_utc": "2026-10-30T08:00+00:00",
        "open": 2237.07,
        "high": 2252.7,
        "low": 2221.27,
        "close": 2236.62,
        "quote_volume": 114864195.099717,
        "trades": 462426
      },
      {
        "open_time_utc": "2026-10-30T12:00+00:00",
        "open": 2236.63,
        "high": 2262.49,
        "low": 2208.4,
        "close": 2227.44,
        "quote_volume": 224943833.946656,
        "trades": 755071
      },
      {
        "open_time_utc": "2026-10-30T16:00+00:00",
        "open": 2227.42,
        "high": 2247.75,
        "low": 2217.46,
        "close": 2240.32,
        "quote_volume": 161451275.420634,
        "trades": 493538
      },
      {
        "open_time_utc": "2026-10-30T20:00+00:00",
        "open": 2240.31,
        "high": 2248.22,
        "low": 2234.21,
        "close": 2245.54,
        "quote_volume": 49997830.748751,
        "trades": 147162
      },
      {
        "open_time_utc": "2026-10-31T00:00+00:00",
        "open": 2245.54,
        "high": 2252.62,
        "low": 2239.38,
        "close": 2240.0,
        "quote_volume": 27024844.396017,
        "trades": 136775
      },
      {
        "open_time_utc": "2026-10-31T04:00+00:00",
        "open": 2240.0,
        "high": 2249.0,
        "low": 2237.0,
        "close": 2244.04,
        "quote_volume": 18054849.720969,
        "trades": 67796
      },
      {
        "open_time_utc": "2026-10-31T08:00+00:00",
        "open": 2244.04,
        "high": 2252.0,
        "low": 2238.57,
        "close": 2248.64,
        "quote_volume": 16392349.869846,
        "trades": 125335
      },
      {
        "open_time_utc": "2026-10-31T12:00+00:00",
        "open": 2248.64,
        "high": 2255.58,
        "low": 2244.73,
        "close": 2250.88,
        "quote_volume": 22105248.541817,
        "trades": 106488
      },
      {
        "open_time_utc": "2026-10-31T16:00+00:00",
        "open": 2250.89,
        "high": 2259.15,
        "low": 2246.53,
        "close": 2254.68,
        "quote_volume": 18501060.24587,
        "trades": 63815
      },
      {
        "open_time_utc": "2026-10-31T20:00+00:00",
        "open": 2254.69,
        "high": 2268.76,
        "low": 2251.36,
        "close": 2255.66,
        "quote_volume": 31830339.173727,
        "trades": 112286
      },
      {
        "open_time_utc": "2026-11-01T00:00+00:00",
        "open": 2255.65,
        "high": 2276.31,
        "low": 2254.6,
        "close": 2268.43,
        "quote_volume": 29822824.086142,
        "trades": 116912
      },
      {
        "open_time_utc": "2026-11-01T04:00+00:00",
        "open": 2268.43,
        "high": 2274.35,
        "low": 2264.9,
        "close": 2270.3,
        "quote_volume": 23008432.986487,
        "trades": 79544
      },
      {
        "open_time_utc": "2026-11-01T08:00+00:00",
        "open": 2270.3,
        "high": 2278.0,
        "low": 2266.88,
        "close": 2270.32,
        "quote_volume": 40512368.007148,
        "trades": 177942
      },
      {
        "open_time_utc": "2026-11-01T12:00+00:00",
        "open": 2270.32,
        "high": 2273.22,
        "low": 2255.31,
        "close": 2266.97,
        "quote_volume": 40633725.394654,
        "trades": 170917
      },
      {
        "open_time_utc": "2026-11-01T16:00+00:00",
        "open": 2266.97,
        "high": 2271.77,
        "low": 2254.65,
        "close": 2259.3,
        "quote_volume": 29145463.569102,
        "trades": 98013
      },
      {
        "open_time_utc": "2026-11-01T20:00+00:00",
        "open": 2259.31,
        "high": 2277.81,
        "low": 2247.84,
        "close": 2275.31,
        "quote_volume": 41289446.675676,
        "trades": 157018
      },
      {
        "open_time_utc": "2026-11-02T00:00+00:00",
        "open": 2275.3,
        "high": 2317.84,
        "low": 2268.47,
        "close": 2309.25,
        "quote_volume": 142911978.706252,
        "trades": 441288
      },
      {
        "open_time_utc": "2026-11-02T04:00+00:00",
        "open": 2309.26,
        "high": 2311.0,
        "low": 2278.5,
        "close": 2284.62,
        "quote_volume": 92782421.221225,
        "trades": 187648
      },
      {
        "open_time_utc": "2026-11-02T08:00+00:00",
        "open": 2284.61,
        "high": 2304.43,
        "low": 2282.63,
        "close": 2286.62,
        "quote_volume": 110720781.549245,
        "trades": 249466
      },
      {
        "open_time_utc": "2026-11-02T12:00+00:00",
        "open": 2286.62,
        "high": 2304.72,
        "low": 2264.4,
        "close": 2273.41,
        "quote_volume": 112795485.146162,
        "trades": 446294
      },
      {
        "open_time_utc": "2026-11-02T16:00+00:00",
        "open": 2273.4,
        "high": 2278.08,
        "low": 2237.38,
        "close": 2254.18,
        "quote_volume": 78573233.41041,
        "trades": 418374
      },
      {
        "open_time_utc": "2026-11-02T20:00+00:00",
        "open": 2254.17,
        "high": 2261.67,
        "low": 2245.24,
        "close": 2253.29,
        "quote_volume": 38459760.500092,
        "trades": 208068
      },
      {
        "open_time_utc": "2026-11-03T00:00+00:00",
        "open": 2253.3,
        "high": 2264.66,
        "low": 2244.7,
        "close": 2253.49,
        "quote_volume": 35240293.136721,
        "trades": 194008
      },
      {
        "open_time_utc": "2026-11-03T04:00+00:00",
        "open": 2253.49,
        "high": 2265.44,
        "low": 2241.15,
        "close": 2258.64,
        "quote_volume": 73612315.005438,
        "trades": 222347
      },
      {
        "open_time_utc": "2026-11-03T08:00+00:00",
        "open": 2258.65,
        "high": 2275.0,
        "low": 2250.68,
        "close": 2267.14,
        "quote_volume": 43811308.346587,
        "trades": 202424
      },
      {
        "open_time_utc": "2026-11-03T12:00+00:00",
        "open": 2267.13,
        "high": 2309.0,
        "low": 2264.14,
        "close": 2299.41,
        "quote_volume": 101208511.361182,
        "trades": 409128
      },
      {
        "open_time_utc": "2026-11-03T16:00+00:00",
        "open": 2299.41,
        "high": 2303.83,
        "low": 2284.51,
        "close": 2287.04,
        "quote_volume": 39900583.906363,
        "trades": 186234
      },
      {
        "open_time_utc": "2026-11-03T20:00+00:00",
        "open": 2287.03,
        "high": 2299.99,
        "low": 2273.21,
        "close": 2274.77,
        "quote_volume": 41470994.46309,
        "trades": 184609
      },
      {
        "open_time_utc": "2026-11-04T00:00+00:00",
        "open": 2274.77,
        "high": 2281.15,
        "low": 2226.44,
        "close": 2249.34,
        "quote_volume": 83868473.092018,
        "trades": 484016
      },
      {
        "open_time_utc": "2026-11-04T04:00+00:00",
        "open": 2249.34,
        "high": 2313.5,
        "low": 2247.64,
        "close": 2303.6,
        "quote_volume": 112271955.792591,
        "trades": 486205
      },
      {
        "open_time_utc": "2026-11-04T08:00+00:00",
        "open": 2303.61,
        "high": 2339.27,
        "low": 2303.5,
        "close": 2327.96,
        "quote_volume": 95105744.423812,
        "trades": 283084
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
        "provider_asset_id": "ETHUSDT",
        "provider_symbol": "ETHUSDT",
        "price_usd": 2327.96,
        "pct_24h": 2.516,
        "volume_24h": 476732099.908604,
        "last_updated": null,
        "fetched_at_utc": "2026-11-04T12:05:43+00:00",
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
        "price_usd": 2322.21,
        "pct_24h": 2.59576,
        "volume_24h": 11539601120.0,
        "last_updated": "2026-11-04T12:04:52.000Z",
        "fetched_at_utc": "2026-11-04T12:05:43+00:00",
        "price_diff_pct": 0.24699737108885034,
        "pct_24h_diff": 0.07975999999999983,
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
        "fetched_at_utc": "2026-11-04T12:05:43+00:00",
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
    "price": 78477.25,
    "score": 26.358823899546742,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 78622.73706249661,
    "entry_high": 78712.68174999999,
    "stop_loss": 74600.3343,
    "take_profit_1": 86802.45961874488,
    "take_profit_2": 90869.83472499317,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 1.585,
    "pct_3d": 0.7539220043851547,
    "pct_7d": -2.8142863051763056,
    "quote_volume_24h": 1163151045.1231568,
    "trades_24h": 3587014,
    "high_low_range_24h": 3.936839864804731,
    "rsi_1h": 56.384058792035134,
    "rsi_4h": 48.710668649409826,
    "ema20_4h": 77684.19047976655,
    "ema50_4h": 78465.80545159342,
    "ema20_1d": 79885.440618921,
    "ema50_1d": 80146.85361277836,
    "atr_4h": 894.8892857142845,
    "macd_hist_4h": 158.58463378765896,
    "volume_ratio_24h": 0.9930822389792444,
    "support_level": 78465.80545159342,
    "recent_low_4h_18": 75736.38,
    "recent_high_4h_36": 81971.0,
    "distance_to_support_pct": 0.014585395945032609,
    "binance_trade_url": "https://www.binance.com/en/trade/BTC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BTC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BTC",
    "invalidation": "跌破 74600.334 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-10-30T12:00+00:00",
        "open": 77382.01,
        "high": 78110.0,
        "low": 76632.0,
        "close": 77622.0,
        "quote_volume": 302581501.498108,
        "trades": 981850
      },
      {
        "open_time_utc": "2026-10-30T16:00+00:00",
        "open": 77622.01,
        "high": 77692.31,
        "low": 76325.98,
        "close": 76942.57,
        "quote_volume": 191702718.6245874,
        "trades": 835719
      },
      {
        "open_time_utc": "2026-10-30T20:00+00:00",
        "open": 76942.57,
        "high": 77384.01,
        "low": 76626.0,
        "close": 77368.77,
        "quote_volume": 103652385.7110843,
        "trades": 406968
      },
      {
        "open_time_utc": "2026-10-31T00:00+00:00",
        "open": 77368.76,
        "high": 77654.44,
        "low": 77136.2,
        "close": 77170.74,
        "quote_volume": 101955421.1812732,
        "trades": 298589
      },
      {
        "open_time_utc": "2026-10-31T04:00+00:00",
        "open": 77170.74,
        "high": 77518.01,
        "low": 77114.01,
        "close": 77356.0,
        "quote_volume": 87405405.2855656,
        "trades": 220607
      },
      {
        "open_time_utc": "2026-10-31T08:00+00:00",
        "open": 77356.0,
        "high": 77699.99,
        "low": 77262.72,
        "close": 77618.97,
        "quote_volume": 58358103.7988532,
        "trades": 184780
      },
      {
        "open_time_utc": "2026-10-31T12:00+00:00",
        "open": 77618.97,
        "high": 77745.33,
        "low": 77392.01,
        "close": 77622.01,
        "quote_volume": 100385373.6308905,
        "trades": 227023
      },
      {
        "open_time_utc": "2026-10-31T16:00+00:00",
        "open": 77622.01,
        "high": 77796.01,
        "low": 77562.94,
        "close": 77588.83,
        "quote_volume": 99429536.3181855,
        "trades": 149645
      },
      {
        "open_time_utc": "2026-10-31T20:00+00:00",
        "open": 77588.83,
        "high": 77764.01,
        "low": 77450.0,
        "close": 77582.02,
        "quote_volume": 39694411.3234159,
        "trades": 119842
      },
      {
        "open_time_utc": "2026-11-01T00:00+00:00",
        "open": 77582.02,
        "high": 77897.03,
        "low": 77517.2,
        "close": 77802.0,
        "quote_volume": 60357468.1972842,
        "trades": 146370
      },
      {
        "open_time_utc": "2026-11-01T04:00+00:00",
        "open": 77802.01,
        "high": 78068.0,
        "low": 77721.14,
        "close": 77991.28,
        "quote_volume": 99478783.0556879,
        "trades": 156844
      },
      {
        "open_time_utc": "2026-11-01T08:00+00:00",
        "open": 77991.28,
        "high": 78285.0,
        "low": 77913.66,
        "close": 77962.62,
        "quote_volume": 107311088.066799,
        "trades": 212037
      },
      {
        "open_time_utc": "2026-11-01T12:00+00:00",
        "open": 77962.63,
        "high": 78138.01,
        "low": 77749.09,
        "close": 77988.03,
        "quote_volume": 92332237.2264473,
        "trades": 240891
      },
      {
        "open_time_utc": "2026-11-01T16:00+00:00",
        "open": 77988.03,
        "high": 78172.7,
        "low": 77622.81,
        "close": 77799.29,
        "quote_volume": 69120273.3657755,
        "trades": 158809
      },
      {
        "open_time_utc": "2026-11-01T20:00+00:00",
        "open": 77799.29,
        "high": 78422.23,
        "low": 77620.0,
        "close": 78354.0,
        "quote_volume": 81560601.3410691,
        "trades": 232257
      },
      {
        "open_time_utc": "2026-11-02T00:00+00:00",
        "open": 78354.01,
        "high": 78878.01,
        "low": 78044.11,
        "close": 78634.01,
        "quote_volume": 142873615.9907846,
        "trades": 398878
      },
      {
        "open_time_utc": "2026-11-02T04:00+00:00",
        "open": 78634.01,
        "high": 78723.76,
        "low": 77926.7,
        "close": 78113.85,
        "quote_volume": 103748975.798375,
        "trades": 268258
      },
      {
        "open_time_utc": "2026-11-02T08:00+00:00",
        "open": 78113.85,
        "high": 78405.66,
        "low": 77788.07,
        "close": 77894.16,
        "quote_volume": 150690222.8763747,
        "trades": 285376
      },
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
    "data_quality_message": "DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=bitcoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_OK",
        "provider_asset_id": "BTCUSDT",
        "provider_symbol": "BTCUSDT",
        "price_usd": 78477.25,
        "pct_24h": 1.585,
        "volume_24h": 1163151045.1231568,
        "last_updated": null,
        "fetched_at_utc": "2026-11-04T12:05:43+00:00",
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
        "fetched_at_utc": "2026-11-04T12:05:43+00:00",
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
        "fetched_at_utc": "2026-11-04T12:05:43+00:00",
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
