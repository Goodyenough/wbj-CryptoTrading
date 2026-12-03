---
created: 2026-11-23 21:07:22 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: fba17b90acc9
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-11-23 21:07:22 CST
- Run ID：`20261123_130629_7a1dbf16`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：fba17b90acc9
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-11-23T13:06:33.629000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-6.243159061713621; ETH 7d=-6.0489824829051635.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=zcash&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `XRP` | `REJECT` | 回踩支撑/4h EMA 附近 | 0.93464 - 0.94332 | 0.84710 | 1.1227 | 1.2146 或跌破 4h 关键支撑 | 2.00-3.00 | 只等回调 |
| 2 | `SOL` | `REJECT` | 回踩支撑/4h EMA 附近 | 71.0769 - 72.0220 | 63.8970 | 86.8545 | 94.5071 或跌破 4h 关键支撑 | 2.00-3.00 | 只等回调 |
| 3 | `BTC` | `REJECT` | 回踩支撑/4h EMA 附近 | 60,996.19 - 61,512.66 | 54,303.05 | 75,157.17 | 82,108.54 或跌破 4h 关键支撑 | 2.00-3.00 | 只等回调 |
| 4 | `ETH` | `REJECT` | 回踩支撑/4h EMA 附近 | 1,713.80 - 1,727.14 | 1,514.93 | 2,131.54 | 2,337.08 或跌破 4h 关键支撑 | 2.00-3.00 | 只等回调 |
| 5 | `NEAR` | `REJECT` | 回踩支撑/4h EMA 附近 | 2.9868 - 2.9909 | 2.5117 | 3.9432 | 4.4203 或跌破 4h 关键支撑 | 2.00-3.00 | 只等回调 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `XRP` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.03% | 0.11 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `SOL` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.00% | 0.14 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `BTC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.12% | 0.08 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `ETH` | DEGRADED (DATA_WARNING) | UNCONFIRMED | n/a | n/a | EXTERNAL_PROVIDER_RATE_LIMITED, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `NEAR` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.27% | 0.05 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. XRP `XRPUSDT`

![XRPUSDT evidence chart](charts/fba17b90acc9_XRPUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +2.20%，7d -1.10%，4h RSI 76.96，24h 成交额 $73.2M。
- 交易失效条件：跌破 0.8471 或 4h 收盘重新失守关键支撑。
- 主要风险：4h RSI 偏热；日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/XRP_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AXRPUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=XRP)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=XRP)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | XRPUSDT | 0.94050 | +2.20% | $73.2M | 0.00% | 0.00 pts | 2026-11-23T13:07:00+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ripple | 0.94024 | +2.09% | $1.02B | 0.03% | 0.11 pts | 2026-11-23T13:05:52.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-23T13:07:00+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.94050 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +2.20% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -1.10% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.93278 | 判断短期趋势支撑 |
| 4h EMA50 | 0.95937 | 判断中期趋势支撑 |
| 1d EMA20 | 1.0383 | 判断日线趋势 |
| 1d EMA50 | 1.1677 | 判断日线趋势 |
| 4h RSI14 | 76.96 | 判断是否过热/过弱 |
| 4h ATR14 | 0.01979 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.86000 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1.0078 | TP/压力参考 |
| 支撑位 | 0.93278 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.93278`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.93464 - 0.94332`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.84710`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1.1227`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1.2146`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-21T20:00+00:00 | 0.93730 | 0.93790 | 0.92580 | 0.93210 | $11.8M | 37404 |
| 2026-11-22T00:00+00:00 | 0.93200 | 0.93450 | 0.91540 | 0.91910 | $13.9M | 53671 |
| 2026-11-22T04:00+00:00 | 0.91920 | 0.92320 | 0.91180 | 0.91570 | $9.5M | 45882 |
| 2026-11-22T08:00+00:00 | 0.91570 | 0.93880 | 0.91540 | 0.92860 | $17.2M | 72932 |
| 2026-11-22T12:00+00:00 | 0.92850 | 0.93750 | 0.91830 | 0.92480 | $12.4M | 62034 |
| 2026-11-22T16:00+00:00 | 0.92480 | 0.93130 | 0.92440 | 0.92930 | $7.5M | 35458 |
| 2026-11-22T20:00+00:00 | 0.92930 | 0.93030 | 0.92010 | 0.92900 | $11.3M | 45006 |
| 2026-11-23T00:00+00:00 | 0.92910 | 0.93780 | 0.91300 | 0.93270 | $16.9M | 69192 |
| 2026-11-23T04:00+00:00 | 0.93270 | 0.94680 | 0.93120 | 0.93700 | $17.8M | 66359 |
| 2026-11-23T08:00+00:00 | 0.93710 | 0.94320 | 0.93490 | 0.94190 | $10.0M | 41609 |

### 2. SOL `SOLUSDT`

![SOLUSDT evidence chart](charts/fba17b90acc9_SOLUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +3.15%，7d +1.96%，4h RSI 81.86，24h 成交额 $129.6M。
- 交易失效条件：跌破 63.89695 或 4h 收盘重新失守关键支撑。
- 主要风险：4h RSI 偏热；日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/SOL_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ASOLUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=SOL)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=SOL)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | SOLUSDT | 72.2300 | +3.15% | $129.6M | 0.00% | 0.00 pts | 2026-11-23T13:07:00+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | solana | 72.2300 | +3.01% | $1.79B | 0.00% | 0.14 pts | 2026-11-23T13:06:51.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-23T13:07:00+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 72.2300 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +3.15% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +1.96% | 判断短线趋势是否延续 |
| 4h EMA20 | 70.9350 | 判断短期趋势支撑 |
| 4h EMA50 | 72.8624 | 判断中期趋势支撑 |
| 1d EMA20 | 79.4138 | 判断日线趋势 |
| 1d EMA50 | 89.7393 | 判断日线趋势 |
| 4h RSI14 | 81.86 | 判断是否过热/过弱 |
| 4h ATR14 | 1.5529 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 64.8700 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 75.7800 | TP/压力参考 |
| 支撑位 | 70.9350 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `70.9350`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `71.0769 - 72.0220`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `63.8970`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `86.8545`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `94.5071`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-21T20:00+00:00 | 70.6300 | 70.7200 | 70.0300 | 70.3100 | $10.2M | 53893 |
| 2026-11-22T00:00+00:00 | 70.3100 | 70.5200 | 69.2000 | 69.4800 | $25.9M | 86260 |
| 2026-11-22T04:00+00:00 | 69.4900 | 69.8600 | 68.7400 | 69.1900 | $23.9M | 78654 |
| 2026-11-22T08:00+00:00 | 69.2000 | 70.9500 | 69.1700 | 70.6500 | $32.2M | 113139 |
| 2026-11-22T12:00+00:00 | 70.6500 | 71.4300 | 69.7800 | 70.3200 | $23.9M | 98815 |
| 2026-11-22T16:00+00:00 | 70.3200 | 70.7500 | 70.1500 | 70.3200 | $13.3M | 54888 |
| 2026-11-22T20:00+00:00 | 70.3200 | 70.8000 | 69.9100 | 70.7300 | $17.5M | 74272 |
| 2026-11-23T00:00+00:00 | 70.7400 | 71.7900 | 69.8900 | 71.3900 | $28.8M | 90071 |
| 2026-11-23T04:00+00:00 | 71.3900 | 72.3800 | 71.1700 | 72.0500 | $29.0M | 84058 |
| 2026-11-23T08:00+00:00 | 72.0500 | 72.8500 | 71.9400 | 72.5300 | $23.7M | 67278 |

### 3. BTC `BTCUSDT`

![BTCUSDT evidence chart](charts/fba17b90acc9_BTCUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +1.04%，7d -4.45%，4h RSI 80.07，24h 成交额 $977.5M。
- 交易失效条件：跌破 54303.05 或 4h 收盘重新失守关键支撑。
- 主要风险：4h RSI 偏热；日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/BTC_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=BTC)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=BTC)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | BTCUSDT | 61,328.67 | +1.04% | $977.5M | 0.00% | 0.00 pts | 2026-11-23T13:07:00+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | bitcoin | 61,257.00 | +0.96% | $23.85B | 0.12% | 0.08 pts | 2026-11-23T13:06:51.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-23T13:07:00+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 61,328.67 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +1.04% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -4.45% | 判断短线趋势是否延续 |
| 4h EMA20 | 60,874.44 | 判断短期趋势支撑 |
| 4h EMA50 | 62,926.18 | 判断中期趋势支撑 |
| 1d EMA20 | 67,886.32 | 判断日线趋势 |
| 1d EMA50 | 73,475.67 | 判断日线趋势 |
| 4h RSI14 | 80.07 | 判断是否过热/过弱 |
| 4h ATR14 | 1,384.45 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 55,130.00 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 65,447.00 | TP/压力参考 |
| 支撑位 | 60,874.44 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `60,874.44`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `60,996.19 - 61,512.66`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `54,303.05`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `75,157.17`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `82,108.54`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-21T20:00+00:00 | 60,364.02 | 60,568.01 | 59,988.00 | 60,215.77 | $128.8M | 199064 |
| 2026-11-22T00:00+00:00 | 60,215.78 | 60,352.16 | 59,129.99 | 59,359.98 | $165.6M | 577320 |
| 2026-11-22T04:00+00:00 | 59,359.99 | 59,668.02 | 58,768.51 | 59,170.02 | $168.3M | 784472 |
| 2026-11-22T08:00+00:00 | 59,170.03 | 61,365.24 | 59,086.00 | 61,062.74 | $352.8M | 1138425 |
| 2026-11-22T12:00+00:00 | 61,062.73 | 61,669.99 | 60,464.01 | 60,894.91 | $233.7M | 959874 |
| 2026-11-22T16:00+00:00 | 60,894.90 | 61,411.34 | 60,537.43 | 60,737.12 | $157.5M | 596796 |
| 2026-11-22T20:00+00:00 | 60,737.12 | 61,407.99 | 60,581.04 | 61,271.08 | $137.9M | 637597 |
| 2026-11-23T00:00+00:00 | 61,271.09 | 61,959.93 | 60,386.00 | 61,285.93 | $227.7M | 1196116 |
| 2026-11-23T04:00+00:00 | 61,285.93 | 61,830.00 | 61,060.00 | 61,459.50 | $160.2M | 891206 |
| 2026-11-23T08:00+00:00 | 61,460.01 | 61,941.38 | 61,139.36 | 61,426.01 | $153.0M | 749945 |

### 4. ETH `ETHUSDT`

![ETHUSDT evidence chart](charts/fba17b90acc9_ETHUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +1.28%，7d -4.54%，4h RSI 83.32，24h 成交额 $363.0M。
- 交易失效条件：跌破 1514.93 或 4h 收盘重新失守关键支撑。
- 主要风险：4h RSI 偏热；日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/ETH_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=ETH)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=ETH)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | ETHUSDT | 1,721.97 | +1.28% | $363.0M | 0.00% | 0.00 pts | 2026-11-23T13:07:00+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-23T13:07:00+00:00 | EXTERNAL_PROVIDER_RATE_LIMITED | Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429 |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-23T13:07:00+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1,721.97 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +1.28% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -4.54% | 判断短线趋势是否延续 |
| 4h EMA20 | 1,710.38 | 判断短期趋势支撑 |
| 4h EMA50 | 1,772.12 | 判断中期趋势支撑 |
| 1d EMA20 | 1,929.51 | 判断日线趋势 |
| 1d EMA50 | 2,147.00 | 判断日线趋势 |
| 4h RSI14 | 83.32 | 判断是否过热/过弱 |
| 4h ATR14 | 39.0986 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 1,538.00 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1,836.00 | TP/压力参考 |
| 支撑位 | 1,710.38 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `1,710.38`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `1,713.80 - 1,727.14`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1,514.93`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `2,131.54`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `2,337.08`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-21T20:00+00:00 | 1,687.33 | 1,689.83 | 1,675.40 | 1,685.63 | $45.5M | 163308 |
| 2026-11-22T00:00+00:00 | 1,685.62 | 1,690.01 | 1,654.38 | 1,661.48 | $59.4M | 290022 |
| 2026-11-22T04:00+00:00 | 1,661.48 | 1,671.51 | 1,648.35 | 1,666.35 | $54.1M | 317380 |
| 2026-11-22T08:00+00:00 | 1,666.35 | 1,723.88 | 1,665.93 | 1,708.46 | $93.3M | 498351 |
| 2026-11-22T12:00+00:00 | 1,708.46 | 1,732.52 | 1,695.76 | 1,718.40 | $86.6M | 410192 |
| 2026-11-22T16:00+00:00 | 1,718.40 | 1,724.46 | 1,710.02 | 1,715.72 | $51.6M | 213361 |
| 2026-11-22T20:00+00:00 | 1,715.72 | 1,729.77 | 1,711.51 | 1,724.33 | $52.7M | 235927 |
| 2026-11-23T00:00+00:00 | 1,724.34 | 1,752.38 | 1,696.50 | 1,732.42 | $86.0M | 457561 |
| 2026-11-23T04:00+00:00 | 1,732.41 | 1,737.65 | 1,719.90 | 1,722.58 | $58.8M | 298326 |
| 2026-11-23T08:00+00:00 | 1,722.59 | 1,734.64 | 1,715.24 | 1,725.58 | $51.3M | 224382 |

### 5. NEAR `NEARUSDT`

![NEARUSDT evidence chart](charts/fba17b90acc9_NEARUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +0.17%，7d -4.94%，4h RSI 88.30，24h 成交额 $61.1M。
- 交易失效条件：跌破 2.51175 或 4h 收盘重新失守关键支撑。
- 主要风险：4h RSI 偏热；日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/NEAR_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ANEARUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=NEAR)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=NEAR)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | NEARUSDT | 2.9820 | +0.17% | $61.1M | 0.00% | 0.00 pts | 2026-11-23T13:07:00+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | near | 2.9900 | +0.22% | $364.2M | 0.27% | 0.05 pts | 2026-11-23T13:06:51.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-23T13:07:00+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 2.9820 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +0.17% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -4.94% | 判断短线趋势是否延续 |
| 4h EMA20 | 2.9809 | 判断短期趋势支撑 |
| 4h EMA50 | 3.1057 | 判断中期趋势支撑 |
| 1d EMA20 | 3.4304 | 判断日线趋势 |
| 1d EMA50 | 3.7760 | 判断日线趋势 |
| 4h RSI14 | 88.30 | 判断是否过热/过弱 |
| 4h ATR14 | 0.09557 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 2.5500 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 3.4770 | TP/压力参考 |
| 支撑位 | 2.9809 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `2.9809`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `2.9868 - 2.9909`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `2.5117`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `3.9432`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `4.4203`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-21T20:00+00:00 | 2.8750 | 2.9190 | 2.8710 | 2.8930 | $6.2M | 24273 |
| 2026-11-22T00:00+00:00 | 2.8920 | 2.9200 | 2.8500 | 2.8680 | $9.6M | 35472 |
| 2026-11-22T04:00+00:00 | 2.8670 | 2.8910 | 2.8460 | 2.8640 | $6.8M | 28449 |
| 2026-11-22T08:00+00:00 | 2.8630 | 3.0200 | 2.8600 | 2.9840 | $18.9M | 55325 |
| 2026-11-22T12:00+00:00 | 2.9840 | 3.0600 | 2.9690 | 2.9980 | $16.7M | 50035 |
| 2026-11-22T16:00+00:00 | 2.9970 | 3.0240 | 2.9820 | 2.9840 | $8.5M | 23459 |
| 2026-11-22T20:00+00:00 | 2.9850 | 3.0110 | 2.9460 | 2.9860 | $8.5M | 29568 |
| 2026-11-23T00:00+00:00 | 2.9870 | 3.0450 | 2.9380 | 3.0150 | $9.8M | 30095 |
| 2026-11-23T04:00+00:00 | 3.0140 | 3.0500 | 2.9880 | 3.0170 | $11.4M | 25490 |
| 2026-11-23T08:00+00:00 | 3.0170 | 3.0260 | 2.9760 | 3.0070 | $10.2M | 27636 |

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
    "symbol": "XRPUSDT",
    "base_asset": "XRP",
    "price": 0.9405,
    "score": 17.26383120703067,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只等回调",
    "entry_low": 0.9346410245053597,
    "entry_high": 0.9433214999999999,
    "stop_loss": 0.8471,
    "take_profit_1": 1.1227437867580397,
    "take_profit_2": 1.2146250490107195,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 2.202,
    "pct_3d": -0.7387862796833788,
    "pct_7d": -1.1041009463722329,
    "quote_volume_24h": 73209770.35821,
    "trades_24h": 303795,
    "high_low_range_24h": 3.702081051478645,
    "rsi_1h": 63.62038664323374,
    "rsi_4h": 76.9642857142857,
    "ema20_4h": 0.9327754735582432,
    "ema50_4h": 0.9593711585063533,
    "ema20_1d": 1.03832355191866,
    "ema50_1d": 1.1677179857229059,
    "atr_4h": 0.019792857142857136,
    "macd_hist_4h": 0.0045335595406821565,
    "volume_ratio_24h": 0.6279522866834273,
    "support_level": 0.9327754735582432,
    "recent_low_4h_18": 0.86,
    "recent_high_4h_36": 1.0078,
    "distance_to_support_pct": 0.8281228077631875,
    "binance_trade_url": "https://www.binance.com/en/trade/XRP_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AXRPUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=XRP",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=XRP",
    "invalidation": "跌破 0.8471 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-20T12:00+00:00",
        "open": 0.9525,
        "high": 0.9535,
        "low": 0.904,
        "close": 0.9105,
        "quote_volume": 39998199.88733,
        "trades": 153693
      },
      {
        "open_time_utc": "2026-11-20T16:00+00:00",
        "open": 0.9105,
        "high": 0.9217,
        "low": 0.8916,
        "close": 0.8949,
        "quote_volume": 42832532.8141,
        "trades": 160216
      },
      {
        "open_time_utc": "2026-11-20T20:00+00:00",
        "open": 0.8948,
        "high": 0.918,
        "low": 0.8842,
        "close": 0.9107,
        "quote_volume": 25205495.67864,
        "trades": 91848
      },
      {
        "open_time_utc": "2026-11-21T00:00+00:00",
        "open": 0.9107,
        "high": 0.9144,
        "low": 0.8723,
        "close": 0.8815,
        "quote_volume": 32132894.49601,
        "trades": 111162
      },
      {
        "open_time_utc": "2026-11-21T04:00+00:00",
        "open": 0.8814,
        "high": 0.9039,
        "low": 0.86,
        "close": 0.8916,
        "quote_volume": 40996111.35272,
        "trades": 175629
      },
      {
        "open_time_utc": "2026-11-21T08:00+00:00",
        "open": 0.8916,
        "high": 0.9127,
        "low": 0.8803,
        "close": 0.9036,
        "quote_volume": 15655600.6883,
        "trades": 80909
      },
      {
        "open_time_utc": "2026-11-21T12:00+00:00",
        "open": 0.9036,
        "high": 0.9348,
        "low": 0.9011,
        "close": 0.924,
        "quote_volume": 23205714.93136,
        "trades": 101825
      },
      {
        "open_time_utc": "2026-11-21T16:00+00:00",
        "open": 0.9239,
        "high": 0.9389,
        "low": 0.9228,
        "close": 0.9374,
        "quote_volume": 11658495.5233,
        "trades": 44672
      },
      {
        "open_time_utc": "2026-11-21T20:00+00:00",
        "open": 0.9373,
        "high": 0.9379,
        "low": 0.9258,
        "close": 0.9321,
        "quote_volume": 11781562.10155,
        "trades": 37404
      },
      {
        "open_time_utc": "2026-11-22T00:00+00:00",
        "open": 0.932,
        "high": 0.9345,
        "low": 0.9154,
        "close": 0.9191,
        "quote_volume": 13875972.4081,
        "trades": 53671
      },
      {
        "open_time_utc": "2026-11-22T04:00+00:00",
        "open": 0.9192,
        "high": 0.9232,
        "low": 0.9118,
        "close": 0.9157,
        "quote_volume": 9534837.74435,
        "trades": 45882
      },
      {
        "open_time_utc": "2026-11-22T08:00+00:00",
        "open": 0.9157,
        "high": 0.9388,
        "low": 0.9154,
        "close": 0.9286,
        "quote_volume": 17215303.98326,
        "trades": 72932
      },
      {
        "open_time_utc": "2026-11-22T12:00+00:00",
        "open": 0.9285,
        "high": 0.9375,
        "low": 0.9183,
        "close": 0.9248,
        "quote_volume": 12381189.88038,
        "trades": 62034
      },
      {
        "open_time_utc": "2026-11-22T16:00+00:00",
        "open": 0.9248,
        "high": 0.9313,
        "low": 0.9244,
        "close": 0.9293,
        "quote_volume": 7491712.03598,
        "trades": 35458
      },
      {
        "open_time_utc": "2026-11-22T20:00+00:00",
        "open": 0.9293,
        "high": 0.9303,
        "low": 0.9201,
        "close": 0.929,
        "quote_volume": 11345860.16628,
        "trades": 45006
      },
      {
        "open_time_utc": "2026-11-23T00:00+00:00",
        "open": 0.9291,
        "high": 0.9378,
        "low": 0.913,
        "close": 0.9327,
        "quote_volume": 16911820.16309,
        "trades": 69192
      },
      {
        "open_time_utc": "2026-11-23T04:00+00:00",
        "open": 0.9327,
        "high": 0.9468,
        "low": 0.9312,
        "close": 0.937,
        "quote_volume": 17750614.06838,
        "trades": 66359
      },
      {
        "open_time_utc": "2026-11-23T08:00+00:00",
        "open": 0.9371,
        "high": 0.9432,
        "low": 0.9349,
        "close": 0.9419,
        "quote_volume": 10046772.32661,
        "trades": 41609
      }
    ],
    "risks": [
      "4h RSI 偏热",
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
        "price_usd": 0.9405,
        "pct_24h": 2.202,
        "volume_24h": 73209770.35821,
        "last_updated": null,
        "fetched_at_utc": "2026-11-23T13:07:00+00:00",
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
        "price_usd": 0.940235,
        "pct_24h": 2.09362,
        "volume_24h": 1017152247.0,
        "last_updated": "2026-11-23T13:05:52.000Z",
        "fetched_at_utc": "2026-11-23T13:07:00+00:00",
        "price_diff_pct": 0.028176501860708105,
        "pct_24h_diff": 0.10837999999999992,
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
        "fetched_at_utc": "2026-11-23T13:07:00+00:00",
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
    "rank": 2,
    "symbol": "SOLUSDT",
    "base_asset": "SOL",
    "price": 72.23,
    "score": 15.77377803904297,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只等回调",
    "entry_low": 71.0769109165563,
    "entry_high": 72.02204083488652,
    "stop_loss": 63.896950000000004,
    "take_profit_1": 86.85452762716423,
    "take_profit_2": 94.50705350288564,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 3.15,
    "pct_3d": 1.219170403587455,
    "pct_7d": 1.9621682665160955,
    "quote_volume_24h": 129578738.78372,
    "trades_24h": 446021,
    "high_low_range_24h": 4.399541415878461,
    "rsi_1h": 73.73737373737373,
    "rsi_4h": 81.8552497451579,
    "ema20_4h": 70.93504083488652,
    "ema50_4h": 72.86240684703549,
    "ema20_1d": 79.41384956081899,
    "ema50_1d": 89.73930295976017,
    "atr_4h": 1.5528571428571414,
    "macd_hist_4h": 0.4814953339103295,
    "volume_ratio_24h": 0.6022207437341621,
    "support_level": 70.93504083488652,
    "recent_low_4h_18": 64.87,
    "recent_high_4h_36": 75.78,
    "distance_to_support_pct": 1.8255563821098164,
    "binance_trade_url": "https://www.binance.com/en/trade/SOL_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ASOLUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=SOL",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=SOL",
    "invalidation": "跌破 63.89695 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-20T12:00+00:00",
        "open": 71.79,
        "high": 71.83,
        "low": 67.91,
        "close": 68.36,
        "quote_volume": 77622749.29045,
        "trades": 259976
      },
      {
        "open_time_utc": "2026-11-20T16:00+00:00",
        "open": 68.36,
        "high": 69.77,
        "low": 67.46,
        "close": 68.22,
        "quote_volume": 73115697.20032,
        "trades": 273391
      },
      {
        "open_time_utc": "2026-11-20T20:00+00:00",
        "open": 68.21,
        "high": 69.64,
        "low": 67.15,
        "close": 68.88,
        "quote_volume": 38464183.52251,
        "trades": 219332
      },
      {
        "open_time_utc": "2026-11-21T00:00+00:00",
        "open": 68.87,
        "high": 69.2,
        "low": 65.77,
        "close": 66.28,
        "quote_volume": 61148595.58942,
        "trades": 188292
      },
      {
        "open_time_utc": "2026-11-21T04:00+00:00",
        "open": 66.28,
        "high": 68.54,
        "low": 64.87,
        "close": 67.42,
        "quote_volume": 95826563.61592,
        "trades": 357766
      },
      {
        "open_time_utc": "2026-11-21T08:00+00:00",
        "open": 67.41,
        "high": 69.44,
        "low": 66.7,
        "close": 68.86,
        "quote_volume": 26740610.48638,
        "trades": 128534
      },
      {
        "open_time_utc": "2026-11-21T12:00+00:00",
        "open": 68.86,
        "high": 71.12,
        "low": 68.73,
        "close": 70.42,
        "quote_volume": 57547912.77489,
        "trades": 206254
      },
      {
        "open_time_utc": "2026-11-21T16:00+00:00",
        "open": 70.42,
        "high": 70.99,
        "low": 70.12,
        "close": 70.64,
        "quote_volume": 20794642.01839,
        "trades": 72169
      },
      {
        "open_time_utc": "2026-11-21T20:00+00:00",
        "open": 70.63,
        "high": 70.72,
        "low": 70.03,
        "close": 70.31,
        "quote_volume": 10196682.98333,
        "trades": 53893
      },
      {
        "open_time_utc": "2026-11-22T00:00+00:00",
        "open": 70.31,
        "high": 70.52,
        "low": 69.2,
        "close": 69.48,
        "quote_volume": 25877868.58003,
        "trades": 86260
      },
      {
        "open_time_utc": "2026-11-22T04:00+00:00",
        "open": 69.49,
        "high": 69.86,
        "low": 68.74,
        "close": 69.19,
        "quote_volume": 23927195.59861,
        "trades": 78654
      },
      {
        "open_time_utc": "2026-11-22T08:00+00:00",
        "open": 69.2,
        "high": 70.95,
        "low": 69.17,
        "close": 70.65,
        "quote_volume": 32152918.77077,
        "trades": 113139
      },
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
      }
    ],
    "risks": [
      "4h RSI 偏热",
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
        "provider_asset_id": "SOLUSDT",
        "provider_symbol": "SOLUSDT",
        "price_usd": 72.23,
        "pct_24h": 3.15,
        "volume_24h": 129578738.78372,
        "last_updated": null,
        "fetched_at_utc": "2026-11-23T13:07:00+00:00",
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
        "price_usd": 72.23,
        "pct_24h": 3.0118,
        "volume_24h": 1793313234.0,
        "last_updated": "2026-11-23T13:06:51.000Z",
        "fetched_at_utc": "2026-11-23T13:07:00+00:00",
        "price_diff_pct": 0.0,
        "pct_24h_diff": 0.13819999999999988,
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
        "fetched_at_utc": "2026-11-23T13:07:00+00:00",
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
    "symbol": "BTCUSDT",
    "base_asset": "BTC",
    "price": 61328.67,
    "score": 6.435107528363741,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只等回调",
    "entry_low": 60996.188437616016,
    "entry_high": 61512.65600999999,
    "stop_loss": 54303.049999999996,
    "take_profit_1": 75157.16667142403,
    "take_profit_2": 82108.53889523202,
    "risk_reward_1": 2.000000000000001,
    "risk_reward_2": 2.999999999999999,
    "pct_24h": 1.041,
    "pct_3d": -0.894169548495527,
    "pct_7d": -4.452042469518791,
    "quote_volume_24h": 977535865.418011,
    "trades_24h": 4801143,
    "high_low_range_24h": 2.6064485145563587,
    "rsi_1h": 54.09595256450077,
    "rsi_4h": 80.06737852614293,
    "ema20_4h": 60874.43955849902,
    "ema50_4h": 62926.184246634104,
    "ema20_1d": 67886.31712064719,
    "ema50_1d": 73475.67105342985,
    "atr_4h": 1384.4528571428568,
    "macd_hist_4h": 432.57082030126094,
    "volume_ratio_24h": 0.5380449110914832,
    "support_level": 60874.43955849902,
    "recent_low_4h_18": 55130.0,
    "recent_high_4h_36": 65447.0,
    "distance_to_support_pct": 0.7461759726994588,
    "binance_trade_url": "https://www.binance.com/en/trade/BTC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BTC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BTC",
    "invalidation": "跌破 54303.05 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-20T12:00+00:00",
        "open": 61808.0,
        "high": 62179.45,
        "low": 59388.0,
        "close": 59475.47,
        "quote_volume": 528508275.9235579,
        "trades": 1607600
      },
      {
        "open_time_utc": "2026-11-20T16:00+00:00",
        "open": 59475.47,
        "high": 60025.24,
        "low": 57778.35,
        "close": 58558.66,
        "quote_volume": 748426062.6277984,
        "trades": 1586219
      },
      {
        "open_time_utc": "2026-11-20T20:00+00:00",
        "open": 58558.66,
        "high": 59410.63,
        "low": 58200.0,
        "close": 58951.51,
        "quote_volume": 354800812.0746104,
        "trades": 692678
      },
      {
        "open_time_utc": "2026-11-21T00:00+00:00",
        "open": 58951.51,
        "high": 59248.06,
        "low": 56400.0,
        "close": 56740.43,
        "quote_volume": 557851603.6296854,
        "trades": 863676
      },
      {
        "open_time_utc": "2026-11-21T04:00+00:00",
        "open": 56740.43,
        "high": 58672.05,
        "low": 55130.0,
        "close": 57997.0,
        "quote_volume": 1024825528.9822097,
        "trades": 1806519
      },
      {
        "open_time_utc": "2026-11-21T08:00+00:00",
        "open": 57997.0,
        "high": 58637.49,
        "low": 57381.45,
        "close": 58206.1,
        "quote_volume": 376944754.4198949,
        "trades": 1097749
      },
      {
        "open_time_utc": "2026-11-21T12:00+00:00",
        "open": 58206.1,
        "high": 60996.0,
        "low": 58140.0,
        "close": 59943.7,
        "quote_volume": 580810670.4648398,
        "trades": 881647
      },
      {
        "open_time_utc": "2026-11-21T16:00+00:00",
        "open": 59940.17,
        "high": 60477.98,
        "low": 59783.45,
        "close": 60364.02,
        "quote_volume": 151431052.9871116,
        "trades": 385001
      },
      {
        "open_time_utc": "2026-11-21T20:00+00:00",
        "open": 60364.02,
        "high": 60568.01,
        "low": 59988.0,
        "close": 60215.77,
        "quote_volume": 128770056.9243773,
        "trades": 199064
      },
      {
        "open_time_utc": "2026-11-22T00:00+00:00",
        "open": 60215.78,
        "high": 60352.16,
        "low": 59129.99,
        "close": 59359.98,
        "quote_volume": 165622846.1632806,
        "trades": 577320
      },
      {
        "open_time_utc": "2026-11-22T04:00+00:00",
        "open": 59359.99,
        "high": 59668.02,
        "low": 58768.51,
        "close": 59170.02,
        "quote_volume": 168292836.5704705,
        "trades": 784472
      },
      {
        "open_time_utc": "2026-11-22T08:00+00:00",
        "open": 59170.03,
        "high": 61365.24,
        "low": 59086.0,
        "close": 61062.74,
        "quote_volume": 352815972.9630141,
        "trades": 1138425
      },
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
      }
    ],
    "risks": [
      "4h RSI 偏热",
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
        "provider_asset_id": "BTCUSDT",
        "provider_symbol": "BTCUSDT",
        "price_usd": 61328.67,
        "pct_24h": 1.041,
        "volume_24h": 977535865.418011,
        "last_updated": null,
        "fetched_at_utc": "2026-11-23T13:07:00+00:00",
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
        "price_usd": 61257.0,
        "pct_24h": 0.95967,
        "volume_24h": 23848149957.0,
        "last_updated": "2026-11-23T13:06:51.000Z",
        "fetched_at_utc": "2026-11-23T13:07:00+00:00",
        "price_diff_pct": 0.11686214620339598,
        "pct_24h_diff": 0.0813299999999999,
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
        "fetched_at_utc": "2026-11-23T13:07:00+00:00",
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
    "price": 1721.97,
    "score": 5.179576371505661,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只等回调",
    "entry_low": 1713.7967733166076,
    "entry_high": 1727.1359099999997,
    "stop_loss": 1514.93,
    "take_profit_1": 2131.5390249749107,
    "take_profit_2": 2337.075366633215,
    "risk_reward_1": 1.999999999999999,
    "risk_reward_2": 3.000000000000001,
    "pct_24h": 1.276,
    "pct_3d": -1.850173560643631,
    "pct_7d": -4.535475501446962,
    "quote_volume_24h": 362991107.759469,
    "trades_24h": 1772481,
    "high_low_range_24h": 3.2950580024521336,
    "rsi_1h": 51.68652037617558,
    "rsi_4h": 83.31667028906756,
    "ema20_4h": 1710.3760212740594,
    "ema50_4h": 1772.119554886618,
    "ema20_1d": 1929.5092562422924,
    "ema50_1d": 2146.9960118278113,
    "atr_4h": 39.09857142857144,
    "macd_hist_4h": 12.768981150642865,
    "volume_ratio_24h": 0.4945129252437456,
    "support_level": 1710.3760212740594,
    "recent_low_4h_18": 1538.0,
    "recent_high_4h_36": 1836.0,
    "distance_to_support_pct": 0.6778613931516686,
    "binance_trade_url": "https://www.binance.com/en/trade/ETH_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ETH",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ETH",
    "invalidation": "跌破 1514.93 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-20T12:00+00:00",
        "open": 1749.01,
        "high": 1759.63,
        "low": 1650.0,
        "close": 1655.57,
        "quote_volume": 286023503.970809,
        "trades": 1145622
      },
      {
        "open_time_utc": "2026-11-20T16:00+00:00",
        "open": 1655.56,
        "high": 1661.85,
        "low": 1581.47,
        "close": 1607.97,
        "quote_volume": 362673403.347851,
        "trades": 1455112
      },
      {
        "open_time_utc": "2026-11-20T20:00+00:00",
        "open": 1607.98,
        "high": 1632.69,
        "low": 1586.5,
        "close": 1623.09,
        "quote_volume": 178967867.89217,
        "trades": 779963
      },
      {
        "open_time_utc": "2026-11-21T00:00+00:00",
        "open": 1623.1,
        "high": 1629.46,
        "low": 1555.55,
        "close": 1572.29,
        "quote_volume": 186916098.766954,
        "trades": 652759
      },
      {
        "open_time_utc": "2026-11-21T04:00+00:00",
        "open": 1572.28,
        "high": 1657.19,
        "low": 1538.0,
        "close": 1630.93,
        "quote_volume": 355874162.845668,
        "trades": 1332570
      },
      {
        "open_time_utc": "2026-11-21T08:00+00:00",
        "open": 1630.94,
        "high": 1672.05,
        "low": 1618.0,
        "close": 1652.66,
        "quote_volume": 169740527.015645,
        "trades": 611372
      },
      {
        "open_time_utc": "2026-11-21T12:00+00:00",
        "open": 1652.67,
        "high": 1716.58,
        "low": 1650.12,
        "close": 1684.62,
        "quote_volume": 190975636.121006,
        "trades": 750340
      },
      {
        "open_time_utc": "2026-11-21T16:00+00:00",
        "open": 1684.61,
        "high": 1691.11,
        "low": 1677.09,
        "close": 1687.34,
        "quote_volume": 59322867.970033,
        "trades": 235663
      },
      {
        "open_time_utc": "2026-11-21T20:00+00:00",
        "open": 1687.33,
        "high": 1689.83,
        "low": 1675.4,
        "close": 1685.63,
        "quote_volume": 45546447.302241,
        "trades": 163308
      },
      {
        "open_time_utc": "2026-11-22T00:00+00:00",
        "open": 1685.62,
        "high": 1690.01,
        "low": 1654.38,
        "close": 1661.48,
        "quote_volume": 59374372.943025,
        "trades": 290022
      },
      {
        "open_time_utc": "2026-11-22T04:00+00:00",
        "open": 1661.48,
        "high": 1671.51,
        "low": 1648.35,
        "close": 1666.35,
        "quote_volume": 54050805.916775,
        "trades": 317380
      },
      {
        "open_time_utc": "2026-11-22T08:00+00:00",
        "open": 1666.35,
        "high": 1723.88,
        "low": 1665.93,
        "close": 1708.46,
        "quote_volume": 93252514.09064,
        "trades": 498351
      },
      {
        "open_time_utc": "2026-11-22T12:00+00:00",
        "open": 1708.46,
        "high": 1732.52,
        "low": 1695.76,
        "close": 1718.4,
        "quote_volume": 86577203.34269,
        "trades": 410192
      },
      {
        "open_time_utc": "2026-11-22T16:00+00:00",
        "open": 1718.4,
        "high": 1724.46,
        "low": 1710.02,
        "close": 1715.72,
        "quote_volume": 51592111.35671,
        "trades": 213361
      },
      {
        "open_time_utc": "2026-11-22T20:00+00:00",
        "open": 1715.72,
        "high": 1729.77,
        "low": 1711.51,
        "close": 1724.33,
        "quote_volume": 52706740.75046,
        "trades": 235927
      },
      {
        "open_time_utc": "2026-11-23T00:00+00:00",
        "open": 1724.34,
        "high": 1752.38,
        "low": 1696.5,
        "close": 1732.42,
        "quote_volume": 85978352.543059,
        "trades": 457561
      },
      {
        "open_time_utc": "2026-11-23T04:00+00:00",
        "open": 1732.41,
        "high": 1737.65,
        "low": 1719.9,
        "close": 1722.58,
        "quote_volume": 58767285.831861,
        "trades": 298326
      },
      {
        "open_time_utc": "2026-11-23T08:00+00:00",
        "open": 1722.59,
        "high": 1734.64,
        "low": 1715.24,
        "close": 1725.58,
        "quote_volume": 51276069.51892,
        "trades": 224382
      }
    ],
    "risks": [
      "4h RSI 偏热",
      "日线趋势未完全确认",
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "7d 趋势未确认",
      "External validation is degraded; this candidate is not a clean data sample.",
      "Paper mode allows degraded validation; candidate is excluded from clean-data samples."
    ],
    "data_quality_status": "DATA_WARNING",
    "data_quality_message": "DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_OK",
        "provider_asset_id": "ETHUSDT",
        "provider_symbol": "ETHUSDT",
        "price_usd": 1721.97,
        "pct_24h": 1.276,
        "volume_24h": 362991107.759469,
        "last_updated": null,
        "fetched_at_utc": "2026-11-23T13:07:00+00:00",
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
        "provider_symbol": "ETH",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-11-23T13:07:00+00:00",
        "price_diff_pct": null,
        "pct_24h_diff": null,
        "volume_note": "External provider data unavailable.",
        "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
        "blocking": false,
        "identity_status": "UNCONFIRMED",
        "issues": [
          {
            "provider": "CoinGecko",
            "code": "EXTERNAL_PROVIDER_RATE_LIMITED",
            "severity": "WARNING",
            "blocking": false,
            "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
            "context": {}
          }
        ]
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
        "fetched_at_utc": "2026-11-23T13:07:00+00:00",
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
        "message": "Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429",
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
    "symbol": "NEARUSDT",
    "base_asset": "NEAR",
    "price": 2.982,
    "score": 2.946536488836493,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只等回调",
    "entry_low": 2.986843576063043,
    "entry_high": 2.990946,
    "stop_loss": 2.5117499999999997,
    "take_profit_1": 3.943184364094565,
    "take_profit_2": 4.420329152126087,
    "risk_reward_1": 2.0,
    "risk_reward_2": 2.999999999999999,
    "pct_24h": 0.167,
    "pct_3d": 0.3027245206861817,
    "pct_7d": -4.941026458399733,
    "quote_volume_24h": 61079218.8118,
    "trades_24h": 173391,
    "high_low_range_24h": 4.152484683458124,
    "rsi_1h": 51.764705882353006,
    "rsi_4h": 88.30022075055189,
    "ema20_4h": 2.9808818124381666,
    "ema50_4h": 3.1057197873456928,
    "ema20_1d": 3.4303557743062707,
    "ema50_1d": 3.775956206295274,
    "atr_4h": 0.09557142857142854,
    "macd_hist_4h": 0.03167334209883464,
    "volume_ratio_24h": 0.6583514027758042,
    "support_level": 2.9808818124381666,
    "recent_low_4h_18": 2.55,
    "recent_high_4h_36": 3.477,
    "distance_to_support_pct": 0.03751197236896431,
    "binance_trade_url": "https://www.binance.com/en/trade/NEAR_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ANEARUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=NEAR",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=NEAR",
    "invalidation": "跌破 2.51175 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-19T12:00+00:00",
        "open": 3.407,
        "high": 3.419,
        "low": 3.254,
        "close": 3.274,
        "quote_volume": 15209972.0781,
        "trades": 47782
      },
      {
        "open_time_utc": "2026-11-19T16:00+00:00",
        "open": 3.275,
        "high": 3.317,
        "low": 3.234,
        "close": 3.283,
        "quote_volume": 14586900.8823,
        "trades": 54120
      },
      {
        "open_time_utc": "2026-11-19T20:00+00:00",
        "open": 3.282,
        "high": 3.284,
        "low": 3.154,
        "close": 3.209,
        "quote_volume": 15114681.5323,
        "trades": 45914
      },
      {
        "open_time_utc": "2026-11-20T00:00+00:00",
        "open": 3.209,
        "high": 3.226,
        "low": 3.02,
        "close": 3.05,
        "quote_volume": 20966026.2656,
        "trades": 64854
      },
      {
        "open_time_utc": "2026-11-20T04:00+00:00",
        "open": 3.051,
        "high": 3.063,
        "low": 3.006,
        "close": 3.043,
        "quote_volume": 9940531.1629,
        "trades": 36315
      },
      {
        "open_time_utc": "2026-11-20T08:00+00:00",
        "open": 3.043,
        "high": 3.049,
        "low": 2.966,
        "close": 2.974,
        "quote_volume": 11291347.1333,
        "trades": 32258
      },
      {
        "open_time_utc": "2026-11-20T12:00+00:00",
        "open": 2.974,
        "high": 3.024,
        "low": 2.815,
        "close": 2.848,
        "quote_volume": 29579046.9706,
        "trades": 87946
      },
      {
        "open_time_utc": "2026-11-20T16:00+00:00",
        "open": 2.848,
        "high": 2.895,
        "low": 2.793,
        "close": 2.836,
        "quote_volume": 24751084.8194,
        "trades": 91674
      },
      {
        "open_time_utc": "2026-11-20T20:00+00:00",
        "open": 2.835,
        "high": 2.894,
        "low": 2.764,
        "close": 2.851,
        "quote_volume": 15505831.5428,
        "trades": 59949
      },
      {
        "open_time_utc": "2026-11-21T00:00+00:00",
        "open": 2.851,
        "high": 2.853,
        "low": 2.61,
        "close": 2.66,
        "quote_volume": 24681358.851,
        "trades": 79306
      },
      {
        "open_time_utc": "2026-11-21T04:00+00:00",
        "open": 2.66,
        "high": 2.741,
        "low": 2.55,
        "close": 2.681,
        "quote_volume": 41624400.6948,
        "trades": 133283
      },
      {
        "open_time_utc": "2026-11-21T08:00+00:00",
        "open": 2.68,
        "high": 2.824,
        "low": 2.642,
        "close": 2.793,
        "quote_volume": 16819407.6074,
        "trades": 57831
      },
      {
        "open_time_utc": "2026-11-21T12:00+00:00",
        "open": 2.793,
        "high": 2.933,
        "low": 2.768,
        "close": 2.855,
        "quote_volume": 24167968.2401,
        "trades": 68405
      },
      {
        "open_time_utc": "2026-11-21T16:00+00:00",
        "open": 2.855,
        "high": 2.892,
        "low": 2.832,
        "close": 2.876,
        "quote_volume": 19626224.1631,
        "trades": 58003
      },
      {
        "open_time_utc": "2026-11-21T20:00+00:00",
        "open": 2.875,
        "high": 2.919,
        "low": 2.871,
        "close": 2.893,
        "quote_volume": 6170060.4742,
        "trades": 24273
      },
      {
        "open_time_utc": "2026-11-22T00:00+00:00",
        "open": 2.892,
        "high": 2.92,
        "low": 2.85,
        "close": 2.868,
        "quote_volume": 9645256.1171,
        "trades": 35472
      },
      {
        "open_time_utc": "2026-11-22T04:00+00:00",
        "open": 2.867,
        "high": 2.891,
        "low": 2.846,
        "close": 2.864,
        "quote_volume": 6836964.2722,
        "trades": 28449
      },
      {
        "open_time_utc": "2026-11-22T08:00+00:00",
        "open": 2.863,
        "high": 3.02,
        "low": 2.86,
        "close": 2.984,
        "quote_volume": 18914331.0748,
        "trades": 55325
      },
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
      }
    ],
    "risks": [
      "4h RSI 偏热",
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
        "price_usd": 2.982,
        "pct_24h": 0.167,
        "volume_24h": 61079218.8118,
        "last_updated": null,
        "fetched_at_utc": "2026-11-23T13:07:00+00:00",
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
        "pct_24h": 0.21678,
        "volume_24h": 364241634.0,
        "last_updated": "2026-11-23T13:06:51.000Z",
        "fetched_at_utc": "2026-11-23T13:07:00+00:00",
        "price_diff_pct": 0.26827632461435297,
        "pct_24h_diff": 0.04977999999999999,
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
        "fetched_at_utc": "2026-11-23T13:07:00+00:00",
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
