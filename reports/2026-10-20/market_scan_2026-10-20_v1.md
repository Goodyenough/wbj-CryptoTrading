---
created: 2026-10-20 20:05:41 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: c240745525b9
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-10-20 20:05:41 CST
- Run ID：`20261020_120501_7bb6958a`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：c240745525b9
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-10-20T12:05:05.292000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=0.10800244349418175; ETH 7d=-1.6002157594282362.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- WLDUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ripple&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=zcash&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=near&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `WLD` | `WAIT_PULLBACK` | 趋势中，等回调入场 | 0.52085 - 0.53818 | 0.44965 | 0.68925 | 0.76912 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 2 | `BNB` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 727.17 - 730.41 | 695.27 | 795.83 | 829.35 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 3 | `SOL` | `REJECT` | 回踩支撑/4h EMA 附近 | 100.63 - 101.67 | 98.9236 | 107.42 | 111.72 或跌破 4h 关键支撑 | 2.82-4.75 | 只观察 |
| 4 | `BTC` | `REJECT` | 回踩支撑/4h EMA 附近 | 80,845.73 - 81,209.20 | 79,474.09 | 84,134.20 | 87,499.57 或跌破 4h 关键支撑 | 2.00-4.17 | 只观察 |
| 5 | `ETH` | `REJECT` | 回踩支撑/4h EMA 附近 | 2,333.66 - 2,353.85 | 2,294.07 | 2,508.81 | 2,609.17 或跌破 4h 关键支撑 | 3.32-5.34 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `WLD` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 0.39% | 0.21 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `BNB` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.07% | 0.03 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `SOL` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.01% | 0.05 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `BTC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.07% | 0.03 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `ETH` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.03% | 0.04 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. WLD `WLDUSDT`

![WLDUSDT evidence chart](charts/c240745525b9_WLDUSDT.svg)

- 入选原因：趋势中，等回调入场；24h +9.31%，7d +7.49%，4h RSI 64.48，24h 成交额 $64.2M。
- 交易失效条件：跌破 0.4496525 或 4h 收盘重新失守关键支撑。
- 主要风险：BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/WLD_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AWLDUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=WLD)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=WLD)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | WLDUSDT | 0.54360 | +9.31% | $64.2M | 0.00% | 0.00 pts | 2026-10-20T12:05:20+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_OK | CONFIRMED | no | worldcoin-wld | 0.54573 | +9.10% | $429.4M | 0.39% | 0.21 pts | 2026-10-20T12:04:53.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-20T12:05:20+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.54360 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +9.31% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +7.49% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.51303 | 判断短期趋势支撑 |
| 4h EMA50 | 0.51281 | 判断中期趋势支撑 |
| 1d EMA20 | 0.51019 | 判断日线趋势 |
| 1d EMA50 | 0.47587 | 判断日线趋势 |
| 4h RSI14 | 64.48 | 判断是否过热/过弱 |
| 4h ATR14 | 0.02166 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.45650 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 0.55430 | TP/压力参考 |
| 支撑位 | 0.51303 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.51303`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.52085 - 0.53818`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.44965`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `0.68925`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `0.76912`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-18T20:00+00:00 | 0.46270 | 0.49070 | 0.45650 | 0.48920 | $6.2M | 59274 |
| 2026-10-19T00:00+00:00 | 0.48920 | 0.49550 | 0.48280 | 0.49180 | $3.3M | 31009 |
| 2026-10-19T04:00+00:00 | 0.49170 | 0.51050 | 0.48950 | 0.50790 | $4.6M | 31356 |
| 2026-10-19T08:00+00:00 | 0.50790 | 0.51180 | 0.49450 | 0.49840 | $7.0M | 58797 |
| 2026-10-19T12:00+00:00 | 0.49830 | 0.51640 | 0.49800 | 0.50670 | $11.6M | 94125 |
| 2026-10-19T16:00+00:00 | 0.50660 | 0.51800 | 0.50130 | 0.50680 | $4.8M | 36888 |
| 2026-10-19T20:00+00:00 | 0.50690 | 0.53750 | 0.50690 | 0.53350 | $8.2M | 84902 |
| 2026-10-20T00:00+00:00 | 0.53340 | 0.54950 | 0.52240 | 0.54420 | $15.4M | 172915 |
| 2026-10-20T04:00+00:00 | 0.54420 | 0.55430 | 0.53430 | 0.53990 | $13.2M | 111627 |
| 2026-10-20T08:00+00:00 | 0.53980 | 0.54510 | 0.52800 | 0.54360 | $10.7M | 59926 |

### 2. BNB `BNBUSDT`

![BNBUSDT evidence chart](charts/c240745525b9_BNBUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +0.40%，7d -1.69%，4h RSI 55.72，24h 成交额 $62.1M。
- 交易失效条件：跌破 695.2721 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/BNB_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ABNBUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=BNB)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=BNB)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | BNBUSDT | 728.68 | +0.40% | $62.1M | 0.00% | 0.00 pts | 2026-10-20T12:05:20+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | binancecoin | 728.18 | +0.37% | $635.1M | 0.07% | 0.03 pts | 2026-10-20T12:04:53.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-20T12:05:20+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 728.68 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +0.40% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -1.69% | 判断短线趋势是否延续 |
| 4h EMA20 | 725.72 | 判断短期趋势支撑 |
| 4h EMA50 | 731.22 | 判断中期趋势支撑 |
| 1d EMA20 | 742.89 | 判断日线趋势 |
| 1d EMA50 | 732.56 | 判断日线趋势 |
| 4h RSI14 | 55.72 | 判断是否过热/过弱 |
| 4h ATR14 | 6.6943 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 705.86 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 745.33 | TP/压力参考 |
| 支撑位 | 725.72 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `725.72`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `727.17 - 730.41`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `695.27`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `795.83`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `829.35`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-18T20:00+00:00 | 706.80 | 723.97 | 705.86 | 723.36 | $10.3M | 67472 |
| 2026-10-19T00:00+00:00 | 723.36 | 728.76 | 721.80 | 726.55 | $10.4M | 62895 |
| 2026-10-19T04:00+00:00 | 726.56 | 729.49 | 726.14 | 726.85 | $13.8M | 59907 |
| 2026-10-19T08:00+00:00 | 726.85 | 727.96 | 723.19 | 725.88 | $14.2M | 93275 |
| 2026-10-19T12:00+00:00 | 725.89 | 730.75 | 724.45 | 724.77 | $23.2M | 113792 |
| 2026-10-19T16:00+00:00 | 724.77 | 728.48 | 724.00 | 726.96 | $6.9M | 47876 |
| 2026-10-19T20:00+00:00 | 726.96 | 733.64 | 726.76 | 732.13 | $6.8M | 39640 |
| 2026-10-20T00:00+00:00 | 732.14 | 732.39 | 725.00 | 730.60 | $7.6M | 57319 |
| 2026-10-20T04:00+00:00 | 730.61 | 731.97 | 728.00 | 728.58 | $7.7M | 50108 |
| 2026-10-20T08:00+00:00 | 728.58 | 729.90 | 727.00 | 728.68 | $10.1M | 63364 |

### 3. SOL `SOLUSDT`

![SOLUSDT evidence chart](charts/c240745525b9_SOLUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -0.59%，7d -2.41%，4h RSI 48.58，24h 成交额 $173.4M。
- 交易失效条件：跌破 98.92355 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | SOLUSDT | 104.12 | -0.59% | $173.4M | 0.00% | 0.00 pts | 2026-10-20T12:05:20+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | solana | 104.11 | -0.64% | $2.25B | 0.01% | 0.05 pts | 2026-10-20T12:04:53.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-20T12:05:20+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 104.12 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -0.59% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -2.41% | 判断短线趋势是否延续 |
| 4h EMA20 | 104.45 | 判断短期趋势支撑 |
| 4h EMA50 | 106.01 | 判断中期趋势支撑 |
| 1d EMA20 | 109.06 | 判断日线趋势 |
| 1d EMA50 | 106.83 | 判断日线趋势 |
| 4h RSI14 | 48.58 | 判断是否过热/过弱 |
| 4h ATR14 | 1.7700 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 100.43 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 107.96 | TP/压力参考 |
| 支撑位 | 100.43 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `100.43`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `100.63 - 101.67`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `98.9236`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `107.42`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `111.72`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-18T20:00+00:00 | 100.83 | 104.34 | 100.49 | 104.11 | $34.7M | 122170 |
| 2026-10-19T00:00+00:00 | 104.11 | 105.90 | 103.77 | 105.25 | $28.5M | 80911 |
| 2026-10-19T04:00+00:00 | 105.25 | 106.22 | 105.11 | 105.65 | $24.0M | 59178 |
| 2026-10-19T08:00+00:00 | 105.65 | 105.98 | 104.37 | 104.69 | $34.1M | 71277 |
| 2026-10-19T12:00+00:00 | 104.69 | 105.61 | 103.54 | 104.15 | $63.0M | 148873 |
| 2026-10-19T16:00+00:00 | 104.15 | 104.75 | 103.66 | 104.03 | $25.2M | 81755 |
| 2026-10-19T20:00+00:00 | 104.03 | 105.69 | 103.96 | 105.08 | $21.3M | 61480 |
| 2026-10-20T00:00+00:00 | 105.08 | 105.45 | 103.67 | 105.34 | $27.2M | 106605 |
| 2026-10-20T04:00+00:00 | 105.34 | 105.50 | 104.23 | 104.41 | $16.8M | 67345 |
| 2026-10-20T08:00+00:00 | 104.40 | 104.50 | 103.78 | 104.12 | $20.0M | 71196 |

### 4. BTC `BTCUSDT`

![BTCUSDT evidence chart](charts/c240745525b9_BTCUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -0.99%，7d -2.23%，4h RSI 45.80，24h 成交额 $964.1M。
- 交易失效条件：跌破 79474.095 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | BTCUSDT | 81,504.32 | -0.99% | $964.1M | 0.00% | 0.00 pts | 2026-10-20T12:05:20+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | bitcoin | 81,447.00 | -1.02% | $23.56B | 0.07% | 0.03 pts | 2026-10-20T12:03:55.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-20T12:05:20+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 81,504.32 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -0.99% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -2.23% | 判断短线趋势是否延续 |
| 4h EMA20 | 81,894.91 | 判断短期趋势支撑 |
| 4h EMA50 | 82,243.51 | 判断中期趋势支撑 |
| 1d EMA20 | 82,570.96 | 判断日线趋势 |
| 1d EMA50 | 80,602.69 | 判断日线趋势 |
| 4h RSI14 | 45.80 | 判断是否过热/过弱 |
| 4h ATR14 | 749.77 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 80,684.36 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 83,933.00 | TP/压力参考 |
| 支撑位 | 80,684.36 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `80,684.36`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `80,845.73 - 81,209.20`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `79,474.09`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `84,134.20`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `87,499.57`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-18T20:00+00:00 | 80,880.01 | 82,227.28 | 80,684.36 | 82,116.00 | $215.3M | 597271 |
| 2026-10-19T00:00+00:00 | 82,116.00 | 82,817.10 | 82,010.58 | 82,530.82 | $231.2M | 522248 |
| 2026-10-19T04:00+00:00 | 82,530.81 | 83,158.00 | 82,484.27 | 82,716.68 | $198.9M | 350559 |
| 2026-10-19T08:00+00:00 | 82,716.68 | 83,096.01 | 82,116.00 | 82,356.86 | $168.1M | 417855 |
| 2026-10-19T12:00+00:00 | 82,356.85 | 82,757.33 | 81,762.12 | 81,942.44 | $226.2M | 761723 |
| 2026-10-19T16:00+00:00 | 81,942.45 | 82,152.34 | 81,748.85 | 81,880.82 | $143.5M | 368465 |
| 2026-10-19T20:00+00:00 | 81,879.50 | 82,270.43 | 81,850.00 | 81,938.40 | $86.1M | 207593 |
| 2026-10-20T00:00+00:00 | 81,938.39 | 82,138.43 | 81,200.00 | 82,138.42 | $171.7M | 570095 |
| 2026-10-20T04:00+00:00 | 82,138.43 | 82,272.06 | 81,468.49 | 81,567.39 | $176.6M | 414241 |
| 2026-10-20T08:00+00:00 | 81,567.38 | 81,664.01 | 81,331.97 | 81,504.32 | $159.8M | 366995 |

### 5. ETH `ETHUSDT`

![ETHUSDT evidence chart](charts/c240745525b9_ETHUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -1.44%，7d -4.82%，4h RSI 42.88，24h 成交额 $409.4M。
- 交易失效条件：跌破 2294.065 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | ETHUSDT | 2,384.68 | -1.44% | $409.4M | 0.00% | 0.00 pts | 2026-10-20T12:05:20+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ethereum | 2,383.99 | -1.48% | $8.97B | 0.03% | 0.04 pts | 2026-10-20T12:04:53.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-20T12:05:20+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 2,384.68 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -1.44% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -4.82% | 判断短线趋势是否延续 |
| 4h EMA20 | 2,409.22 | 判断短期趋势支撑 |
| 4h EMA50 | 2,444.52 | 判断中期趋势支撑 |
| 1d EMA20 | 2,504.92 | 判断日线趋势 |
| 1d EMA50 | 2,483.88 | 判断日线趋势 |
| 4h RSI14 | 42.88 | 判断是否过热/过弱 |
| 4h ATR14 | 35.4936 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 2,329.00 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 2,521.42 | TP/压力参考 |
| 支撑位 | 2,329.00 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `2,329.00`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `2,333.66 - 2,353.85`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `2,294.07`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `2,508.81`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `2,609.17`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-18T20:00+00:00 | 2,338.25 | 2,414.00 | 2,334.48 | 2,410.31 | $101.3M | 707915 |
| 2026-10-19T00:00+00:00 | 2,410.31 | 2,438.40 | 2,403.47 | 2,424.51 | $67.4M | 549714 |
| 2026-10-19T04:00+00:00 | 2,424.51 | 2,444.79 | 2,420.19 | 2,430.86 | $59.6M | 348241 |
| 2026-10-19T08:00+00:00 | 2,430.87 | 2,446.27 | 2,411.80 | 2,420.04 | $69.9M | 430529 |
| 2026-10-19T12:00+00:00 | 2,420.04 | 2,429.93 | 2,385.18 | 2,394.29 | $126.5M | 970520 |
| 2026-10-19T16:00+00:00 | 2,394.28 | 2,408.24 | 2,387.59 | 2,395.04 | $56.7M | 525109 |
| 2026-10-19T20:00+00:00 | 2,395.04 | 2,418.00 | 2,394.11 | 2,408.01 | $30.7M | 243125 |
| 2026-10-20T00:00+00:00 | 2,408.00 | 2,415.50 | 2,372.62 | 2,415.01 | $63.6M | 594191 |
| 2026-10-20T04:00+00:00 | 2,415.01 | 2,417.66 | 2,387.29 | 2,391.32 | $71.8M | 423990 |
| 2026-10-20T08:00+00:00 | 2,391.30 | 2,392.29 | 2,377.60 | 2,384.68 | $60.6M | 451522 |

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
    "symbol": "WLDUSDT",
    "base_asset": "WLD",
    "price": 0.5436,
    "score": 57.70806165209612,
    "setup": "趋势中，等回调入场",
    "verdict": "只观察",
    "entry_low": 0.5208524999999999,
    "entry_high": 0.5381839285714285,
    "stop_loss": 0.4496525,
    "take_profit_1": 0.6892496428571426,
    "take_profit_2": 0.7691153571428568,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 9.311,
    "pct_3d": 8.265285799641497,
    "pct_7d": 7.494561993276627,
    "quote_volume_24h": 64200941.94104,
    "trades_24h": 561873,
    "high_low_range_24h": 11.282874924713916,
    "rsi_1h": 72.28714524207005,
    "rsi_4h": 64.4842495367511,
    "ema20_4h": 0.5130264100013487,
    "ema50_4h": 0.5128085579117867,
    "ema20_1d": 0.5101921702098239,
    "ema50_1d": 0.475873668929804,
    "atr_4h": 0.02166428571428571,
    "macd_hist_4h": 0.00651885108842252,
    "volume_ratio_24h": 1.767731657973827,
    "support_level": 0.5130264100013487,
    "recent_low_4h_18": 0.4565,
    "recent_high_4h_36": 0.5543,
    "distance_to_support_pct": 5.959457330582807,
    "binance_trade_url": "https://www.binance.com/en/trade/WLD_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AWLDUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=WLD",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=WLD",
    "invalidation": "跌破 0.4496525 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-14T12:00+00:00",
        "open": 0.5111,
        "high": 0.5152,
        "low": 0.485,
        "close": 0.4891,
        "quote_volume": 12299974.23306,
        "trades": 71963
      },
      {
        "open_time_utc": "2026-10-14T16:00+00:00",
        "open": 0.4892,
        "high": 0.5004,
        "low": 0.4866,
        "close": 0.4898,
        "quote_volume": 3488329.12245,
        "trades": 23463
      },
      {
        "open_time_utc": "2026-10-14T20:00+00:00",
        "open": 0.4899,
        "high": 0.4995,
        "low": 0.4869,
        "close": 0.4952,
        "quote_volume": 2522629.1968,
        "trades": 15965
      },
      {
        "open_time_utc": "2026-10-15T00:00+00:00",
        "open": 0.4953,
        "high": 0.4985,
        "low": 0.462,
        "close": 0.4756,
        "quote_volume": 9290850.46369,
        "trades": 62759
      },
      {
        "open_time_utc": "2026-10-15T04:00+00:00",
        "open": 0.4755,
        "high": 0.4871,
        "low": 0.4657,
        "close": 0.4746,
        "quote_volume": 5346075.90086,
        "trades": 39939
      },
      {
        "open_time_utc": "2026-10-15T08:00+00:00",
        "open": 0.4747,
        "high": 0.4796,
        "low": 0.4669,
        "close": 0.4689,
        "quote_volume": 3640523.43047,
        "trades": 27582
      },
      {
        "open_time_utc": "2026-10-15T12:00+00:00",
        "open": 0.469,
        "high": 0.5046,
        "low": 0.4625,
        "close": 0.5028,
        "quote_volume": 10163903.74956,
        "trades": 72828
      },
      {
        "open_time_utc": "2026-10-15T16:00+00:00",
        "open": 0.5028,
        "high": 0.512,
        "low": 0.4928,
        "close": 0.5041,
        "quote_volume": 7381281.43965,
        "trades": 52016
      },
      {
        "open_time_utc": "2026-10-15T20:00+00:00",
        "open": 0.5041,
        "high": 0.5071,
        "low": 0.4996,
        "close": 0.5063,
        "quote_volume": 3314000.6511,
        "trades": 25888
      },
      {
        "open_time_utc": "2026-10-16T00:00+00:00",
        "open": 0.5064,
        "high": 0.5117,
        "low": 0.4929,
        "close": 0.5001,
        "quote_volume": 4084827.40029,
        "trades": 31379
      },
      {
        "open_time_utc": "2026-10-16T04:00+00:00",
        "open": 0.5001,
        "high": 0.5079,
        "low": 0.4968,
        "close": 0.5019,
        "quote_volume": 2817248.81023,
        "trades": 26592
      },
      {
        "open_time_utc": "2026-10-16T08:00+00:00",
        "open": 0.502,
        "high": 0.5467,
        "low": 0.4997,
        "close": 0.5391,
        "quote_volume": 18920858.06054,
        "trades": 137096
      },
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
      }
    ],
    "risks": [
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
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
        "price_usd": 0.5436,
        "pct_24h": 9.311,
        "volume_24h": 64200941.94104,
        "last_updated": null,
        "fetched_at_utc": "2026-10-20T12:05:20+00:00",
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
              "row_index": 41,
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
        "price_usd": 0.545727,
        "pct_24h": 9.10462,
        "volume_24h": 429411035.0,
        "last_updated": "2026-10-20T12:04:53.000Z",
        "fetched_at_utc": "2026-10-20T12:05:20+00:00",
        "price_diff_pct": 0.39128035320088117,
        "pct_24h_diff": 0.20637999999999934,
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
        "fetched_at_utc": "2026-10-20T12:05:20+00:00",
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
          "symbol": "WLDUSDT",
          "interval": "1d",
          "row_index": 41,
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
  },
  {
    "rank": 2,
    "symbol": "BNBUSDT",
    "base_asset": "BNB",
    "price": 728.68,
    "score": 22.990184784949513,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 727.1732900096861,
    "entry_high": 730.407846317052,
    "stop_loss": 695.2721,
    "take_profit_1": 795.827504490107,
    "take_profit_2": 829.345972653476,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 0.397,
    "pct_3d": 1.3167225149816941,
    "pct_7d": -1.6864999055560048,
    "quote_volume_24h": 62118571.32315,
    "trades_24h": 370173,
    "high_low_range_24h": 1.331491712707189,
    "rsi_1h": 44.94535519125672,
    "rsi_4h": 55.716138595516,
    "ema20_4h": 725.7218463170519,
    "ema50_4h": 731.2231520131638,
    "ema20_1d": 742.8915053286887,
    "ema50_1d": 732.5588316658421,
    "atr_4h": 6.694285714285717,
    "macd_hist_4h": 1.6582559584280083,
    "volume_ratio_24h": 0.890819665818031,
    "support_level": 725.7218463170519,
    "recent_low_4h_18": 705.86,
    "recent_high_4h_36": 745.33,
    "distance_to_support_pct": 0.40761535538171856,
    "binance_trade_url": "https://www.binance.com/en/trade/BNB_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABNBUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BNB",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BNB",
    "invalidation": "跌破 695.2721 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-14T12:00+00:00",
        "open": 742.64,
        "high": 745.33,
        "low": 728.55,
        "close": 728.8,
        "quote_volume": 23074108.69859,
        "trades": 138758
      },
      {
        "open_time_utc": "2026-10-14T16:00+00:00",
        "open": 728.81,
        "high": 733.51,
        "low": 728.0,
        "close": 729.72,
        "quote_volume": 11693122.11525,
        "trades": 70452
      },
      {
        "open_time_utc": "2026-10-14T20:00+00:00",
        "open": 729.72,
        "high": 730.88,
        "low": 726.27,
        "close": 730.56,
        "quote_volume": 9915189.14439,
        "trades": 49149
      },
      {
        "open_time_utc": "2026-10-15T00:00+00:00",
        "open": 730.58,
        "high": 732.0,
        "low": 708.64,
        "close": 715.66,
        "quote_volume": 35380080.41393,
        "trades": 162320
      },
      {
        "open_time_utc": "2026-10-15T04:00+00:00",
        "open": 715.65,
        "high": 723.83,
        "low": 712.96,
        "close": 721.14,
        "quote_volume": 16497922.24444,
        "trades": 101715
      },
      {
        "open_time_utc": "2026-10-15T08:00+00:00",
        "open": 721.14,
        "high": 723.71,
        "low": 718.82,
        "close": 720.87,
        "quote_volume": 13009879.80761,
        "trades": 83429
      },
      {
        "open_time_utc": "2026-10-15T12:00+00:00",
        "open": 720.87,
        "high": 734.25,
        "low": 712.6,
        "close": 733.83,
        "quote_volume": 24864916.55759,
        "trades": 137176
      },
      {
        "open_time_utc": "2026-10-15T16:00+00:00",
        "open": 733.83,
        "high": 735.3,
        "low": 728.31,
        "close": 733.09,
        "quote_volume": 12593419.05012,
        "trades": 63377
      },
      {
        "open_time_utc": "2026-10-15T20:00+00:00",
        "open": 733.1,
        "high": 733.18,
        "low": 726.95,
        "close": 729.66,
        "quote_volume": 12394865.59337,
        "trades": 83011
      },
      {
        "open_time_utc": "2026-10-16T00:00+00:00",
        "open": 729.66,
        "high": 730.58,
        "low": 725.5,
        "close": 729.07,
        "quote_volume": 11419491.78732,
        "trades": 73763
      },
      {
        "open_time_utc": "2026-10-16T04:00+00:00",
        "open": 729.08,
        "high": 732.36,
        "low": 727.81,
        "close": 731.11,
        "quote_volume": 9053736.85412,
        "trades": 90600
      },
      {
        "open_time_utc": "2026-10-16T08:00+00:00",
        "open": 731.12,
        "high": 736.13,
        "low": 729.75,
        "close": 732.12,
        "quote_volume": 16745539.27595,
        "trades": 114156
      },
      {
        "open_time_utc": "2026-10-16T12:00+00:00",
        "open": 732.13,
        "high": 732.24,
        "low": 723.0,
        "close": 723.25,
        "quote_volume": 14353208.17232,
        "trades": 108964
      },
      {
        "open_time_utc": "2026-10-16T16:00+00:00",
        "open": 723.25,
        "high": 726.0,
        "low": 718.54,
        "close": 721.14,
        "quote_volume": 10476878.96864,
        "trades": 86759
      },
      {
        "open_time_utc": "2026-10-16T20:00+00:00",
        "open": 721.15,
        "high": 723.16,
        "low": 719.88,
        "close": 721.58,
        "quote_volume": 6739865.16637,
        "trades": 54446
      },
      {
        "open_time_utc": "2026-10-17T00:00+00:00",
        "open": 721.59,
        "high": 722.78,
        "low": 719.32,
        "close": 722.53,
        "quote_volume": 10723797.81334,
        "trades": 64049
      },
      {
        "open_time_utc": "2026-10-17T04:00+00:00",
        "open": 722.54,
        "high": 723.27,
        "low": 721.49,
        "close": 722.55,
        "quote_volume": 4782997.46721,
        "trades": 54605
      },
      {
        "open_time_utc": "2026-10-17T08:00+00:00",
        "open": 722.56,
        "high": 722.81,
        "low": 720.88,
        "close": 721.09,
        "quote_volume": 4353488.58352,
        "trades": 49959
      },
      {
        "open_time_utc": "2026-10-17T12:00+00:00",
        "open": 721.1,
        "high": 723.08,
        "low": 714.76,
        "close": 714.89,
        "quote_volume": 12286423.2673,
        "trades": 97380
      },
      {
        "open_time_utc": "2026-10-17T16:00+00:00",
        "open": 714.89,
        "high": 717.9,
        "low": 711.01,
        "close": 717.72,
        "quote_volume": 11855110.3096,
        "trades": 84819
      },
      {
        "open_time_utc": "2026-10-17T20:00+00:00",
        "open": 717.72,
        "high": 722.5,
        "low": 710.15,
        "close": 718.02,
        "quote_volume": 10989974.11067,
        "trades": 72920
      },
      {
        "open_time_utc": "2026-10-18T00:00+00:00",
        "open": 718.03,
        "high": 723.45,
        "low": 716.93,
        "close": 722.51,
        "quote_volume": 5890072.47509,
        "trades": 38596
      },
      {
        "open_time_utc": "2026-10-18T04:00+00:00",
        "open": 722.52,
        "high": 722.63,
        "low": 718.92,
        "close": 720.87,
        "quote_volume": 6871646.60833,
        "trades": 36109
      },
      {
        "open_time_utc": "2026-10-18T08:00+00:00",
        "open": 720.87,
        "high": 724.24,
        "low": 720.0,
        "close": 723.43,
        "quote_volume": 7063481.24316,
        "trades": 59496
      },
      {
        "open_time_utc": "2026-10-18T12:00+00:00",
        "open": 723.43,
        "high": 724.25,
        "low": 711.36,
        "close": 713.03,
        "quote_volume": 13665052.85589,
        "trades": 86598
      },
      {
        "open_time_utc": "2026-10-18T16:00+00:00",
        "open": 713.03,
        "high": 713.77,
        "low": 706.0,
        "close": 706.8,
        "quote_volume": 10861909.54858,
        "trades": 72921
      },
      {
        "open_time_utc": "2026-10-18T20:00+00:00",
        "open": 706.8,
        "high": 723.97,
        "low": 705.86,
        "close": 723.36,
        "quote_volume": 10345249.31497,
        "trades": 67472
      },
      {
        "open_time_utc": "2026-10-19T00:00+00:00",
        "open": 723.36,
        "high": 728.76,
        "low": 721.8,
        "close": 726.55,
        "quote_volume": 10394496.71318,
        "trades": 62895
      },
      {
        "open_time_utc": "2026-10-19T04:00+00:00",
        "open": 726.56,
        "high": 729.49,
        "low": 726.14,
        "close": 726.85,
        "quote_volume": 13802256.40722,
        "trades": 59907
      },
      {
        "open_time_utc": "2026-10-19T08:00+00:00",
        "open": 726.85,
        "high": 727.96,
        "low": 723.19,
        "close": 725.88,
        "quote_volume": 14154653.91599,
        "trades": 93275
      },
      {
        "open_time_utc": "2026-10-19T12:00+00:00",
        "open": 725.89,
        "high": 730.75,
        "low": 724.45,
        "close": 724.77,
        "quote_volume": 23195049.20789,
        "trades": 113792
      },
      {
        "open_time_utc": "2026-10-19T16:00+00:00",
        "open": 724.77,
        "high": 728.48,
        "low": 724.0,
        "close": 726.96,
        "quote_volume": 6877854.87387,
        "trades": 47876
      },
      {
        "open_time_utc": "2026-10-19T20:00+00:00",
        "open": 726.96,
        "high": 733.64,
        "low": 726.76,
        "close": 732.13,
        "quote_volume": 6755580.84975,
        "trades": 39640
      },
      {
        "open_time_utc": "2026-10-20T00:00+00:00",
        "open": 732.14,
        "high": 732.39,
        "low": 725.0,
        "close": 730.6,
        "quote_volume": 7643977.22667,
        "trades": 57319
      },
      {
        "open_time_utc": "2026-10-20T04:00+00:00",
        "open": 730.61,
        "high": 731.97,
        "low": 728.0,
        "close": 728.58,
        "quote_volume": 7656987.19047,
        "trades": 50108
      },
      {
        "open_time_utc": "2026-10-20T08:00+00:00",
        "open": 728.58,
        "high": 729.9,
        "low": 727.0,
        "close": 728.68,
        "quote_volume": 10052113.71411,
        "trades": 63364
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
        "provider_asset_id": "BNBUSDT",
        "provider_symbol": "BNBUSDT",
        "price_usd": 728.68,
        "pct_24h": 0.397,
        "volume_24h": 62118571.32315,
        "last_updated": null,
        "fetched_at_utc": "2026-10-20T12:05:20+00:00",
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
        "price_usd": 728.18,
        "pct_24h": 0.36731,
        "volume_24h": 635147456.0,
        "last_updated": "2026-10-20T12:04:53.000Z",
        "fetched_at_utc": "2026-10-20T12:05:20+00:00",
        "price_diff_pct": 0.06861722566833178,
        "pct_24h_diff": 0.029689999999999994,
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
        "fetched_at_utc": "2026-10-20T12:05:20+00:00",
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
    "symbol": "SOLUSDT",
    "base_asset": "SOL",
    "price": 104.12,
    "score": 18.71459507684927,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 100.63086000000001,
    "entry_high": 101.66900000000001,
    "stop_loss": 98.92355,
    "take_profit_1": 107.4202,
    "take_profit_2": 111.71700799999999,
    "risk_reward_1": 2.816352105211134,
    "risk_reward_2": 4.746304763786934,
    "pct_24h": -0.591,
    "pct_3d": 0.17317683278814666,
    "pct_7d": -2.408848064485891,
    "quote_volume_24h": 173407428.50259,
    "trades_24h": 536926,
    "high_low_range_24h": 2.0764921769364397,
    "rsi_1h": 40.88235294117667,
    "rsi_4h": 48.5754985754986,
    "ema20_4h": 104.44920528130343,
    "ema50_4h": 106.00670529716892,
    "ema20_1d": 109.05628553635785,
    "ema50_1d": 106.83146665037046,
    "atr_4h": 1.7700000000000011,
    "macd_hist_4h": 0.19225789769481083,
    "volume_ratio_24h": 0.8869946086975694,
    "support_level": 100.43,
    "recent_low_4h_18": 100.43,
    "recent_high_4h_36": 107.96,
    "distance_to_support_pct": 3.6742009359753025,
    "binance_trade_url": "https://www.binance.com/en/trade/SOL_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ASOLUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=SOL",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=SOL",
    "invalidation": "跌破 98.92355 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-14T12:00+00:00",
        "open": 107.17,
        "high": 107.96,
        "low": 103.52,
        "close": 103.88,
        "quote_volume": 87895686.27778,
        "trades": 270179
      },
      {
        "open_time_utc": "2026-10-14T16:00+00:00",
        "open": 103.88,
        "high": 105.39,
        "low": 103.79,
        "close": 104.21,
        "quote_volume": 31462964.25783,
        "trades": 109246
      },
      {
        "open_time_utc": "2026-10-14T20:00+00:00",
        "open": 104.22,
        "high": 104.97,
        "low": 103.7,
        "close": 104.29,
        "quote_volume": 24864231.87346,
        "trades": 85017
      },
      {
        "open_time_utc": "2026-10-15T00:00+00:00",
        "open": 104.3,
        "high": 104.87,
        "low": 100.62,
        "close": 102.47,
        "quote_volume": 80535190.79216,
        "trades": 263513
      },
      {
        "open_time_utc": "2026-10-15T04:00+00:00",
        "open": 102.47,
        "high": 104.33,
        "low": 101.4,
        "close": 103.28,
        "quote_volume": 52592416.04418,
        "trades": 164634
      },
      {
        "open_time_utc": "2026-10-15T08:00+00:00",
        "open": 103.28,
        "high": 103.41,
        "low": 101.81,
        "close": 102.18,
        "quote_volume": 25682198.67571,
        "trades": 92967
      },
      {
        "open_time_utc": "2026-10-15T12:00+00:00",
        "open": 102.19,
        "high": 106.3,
        "low": 100.91,
        "close": 106.08,
        "quote_volume": 90058196.19298,
        "trades": 290378
      },
      {
        "open_time_utc": "2026-10-15T16:00+00:00",
        "open": 106.09,
        "high": 106.51,
        "low": 105.13,
        "close": 106.03,
        "quote_volume": 31070904.64977,
        "trades": 110000
      },
      {
        "open_time_utc": "2026-10-15T20:00+00:00",
        "open": 106.03,
        "high": 106.26,
        "low": 105.28,
        "close": 105.44,
        "quote_volume": 15290899.90844,
        "trades": 56290
      },
      {
        "open_time_utc": "2026-10-16T00:00+00:00",
        "open": 105.44,
        "high": 105.82,
        "low": 104.59,
        "close": 105.33,
        "quote_volume": 26795400.622,
        "trades": 84430
      },
      {
        "open_time_utc": "2026-10-16T04:00+00:00",
        "open": 105.33,
        "high": 106.66,
        "low": 104.98,
        "close": 106.39,
        "quote_volume": 25691648.01273,
        "trades": 113057
      },
      {
        "open_time_utc": "2026-10-16T08:00+00:00",
        "open": 106.39,
        "high": 107.44,
        "low": 105.75,
        "close": 106.61,
        "quote_volume": 37704332.53136,
        "trades": 160751
      },
      {
        "open_time_utc": "2026-10-16T12:00+00:00",
        "open": 106.62,
        "high": 106.72,
        "low": 103.77,
        "close": 103.77,
        "quote_volume": 47332433.23988,
        "trades": 198254
      },
      {
        "open_time_utc": "2026-10-16T16:00+00:00",
        "open": 103.77,
        "high": 104.74,
        "low": 102.49,
        "close": 103.53,
        "quote_volume": 45233215.55168,
        "trades": 174927
      },
      {
        "open_time_utc": "2026-10-16T20:00+00:00",
        "open": 103.52,
        "high": 104.63,
        "low": 103.37,
        "close": 104.45,
        "quote_volume": 15976559.14129,
        "trades": 50014
      },
      {
        "open_time_utc": "2026-10-17T00:00+00:00",
        "open": 104.45,
        "high": 105.25,
        "low": 104.12,
        "close": 104.99,
        "quote_volume": 15069519.73349,
        "trades": 50672
      },
      {
        "open_time_utc": "2026-10-17T04:00+00:00",
        "open": 104.99,
        "high": 105.28,
        "low": 104.65,
        "close": 105.09,
        "quote_volume": 11496519.01027,
        "trades": 37346
      },
      {
        "open_time_utc": "2026-10-17T08:00+00:00",
        "open": 105.09,
        "high": 105.13,
        "low": 104.62,
        "close": 104.67,
        "quote_volume": 9475181.61994,
        "trades": 29045
      },
      {
        "open_time_utc": "2026-10-17T12:00+00:00",
        "open": 104.67,
        "high": 104.69,
        "low": 103.48,
        "close": 103.62,
        "quote_volume": 17910945.81473,
        "trades": 60045
      },
      {
        "open_time_utc": "2026-10-17T16:00+00:00",
        "open": 103.62,
        "high": 104.23,
        "low": 102.96,
        "close": 104.11,
        "quote_volume": 17540601.8584,
        "trades": 54099
      },
      {
        "open_time_utc": "2026-10-17T20:00+00:00",
        "open": 104.1,
        "high": 104.34,
        "low": 101.25,
        "close": 103.47,
        "quote_volume": 30988922.5546,
        "trades": 106793
      },
      {
        "open_time_utc": "2026-10-18T00:00+00:00",
        "open": 103.46,
        "high": 104.79,
        "low": 103.2,
        "close": 104.52,
        "quote_volume": 23246801.33897,
        "trades": 61385
      },
      {
        "open_time_utc": "2026-10-18T04:00+00:00",
        "open": 104.53,
        "high": 104.59,
        "low": 103.21,
        "close": 103.31,
        "quote_volume": 11176676.98708,
        "trades": 38441
      },
      {
        "open_time_utc": "2026-10-18T08:00+00:00",
        "open": 103.3,
        "high": 104.37,
        "low": 102.99,
        "close": 104.0,
        "quote_volume": 25265289.81599,
        "trades": 55296
      },
      {
        "open_time_utc": "2026-10-18T12:00+00:00",
        "open": 104.01,
        "high": 104.32,
        "low": 101.75,
        "close": 102.23,
        "quote_volume": 37496304.30458,
        "trades": 141314
      },
      {
        "open_time_utc": "2026-10-18T16:00+00:00",
        "open": 102.22,
        "high": 102.52,
        "low": 100.43,
        "close": 100.83,
        "quote_volume": 24777697.12336,
        "trades": 96640
      },
      {
        "open_time_utc": "2026-10-18T20:00+00:00",
        "open": 100.83,
        "high": 104.34,
        "low": 100.49,
        "close": 104.11,
        "quote_volume": 34681860.85628,
        "trades": 122170
      },
      {
        "open_time_utc": "2026-10-19T00:00+00:00",
        "open": 104.11,
        "high": 105.9,
        "low": 103.77,
        "close": 105.25,
        "quote_volume": 28491304.14612,
        "trades": 80911
      },
      {
        "open_time_utc": "2026-10-19T04:00+00:00",
        "open": 105.25,
        "high": 106.22,
        "low": 105.11,
        "close": 105.65,
        "quote_volume": 24037374.39017,
        "trades": 59178
      },
      {
        "open_time_utc": "2026-10-19T08:00+00:00",
        "open": 105.65,
        "high": 105.98,
        "low": 104.37,
        "close": 104.69,
        "quote_volume": 34110130.47131,
        "trades": 71277
      },
      {
        "open_time_utc": "2026-10-19T12:00+00:00",
        "open": 104.69,
        "high": 105.61,
        "low": 103.54,
        "close": 104.15,
        "quote_volume": 62993215.76199,
        "trades": 148873
      },
      {
        "open_time_utc": "2026-10-19T16:00+00:00",
        "open": 104.15,
        "high": 104.75,
        "low": 103.66,
        "close": 104.03,
        "quote_volume": 25221625.51853,
        "trades": 81755
      },
      {
        "open_time_utc": "2026-10-19T20:00+00:00",
        "open": 104.03,
        "high": 105.69,
        "low": 103.96,
        "close": 105.08,
        "quote_volume": 21318950.84974,
        "trades": 61480
      },
      {
        "open_time_utc": "2026-10-20T00:00+00:00",
        "open": 105.08,
        "high": 105.45,
        "low": 103.67,
        "close": 105.34,
        "quote_volume": 27154561.354,
        "trades": 106605
      },
      {
        "open_time_utc": "2026-10-20T04:00+00:00",
        "open": 105.34,
        "high": 105.5,
        "low": 104.23,
        "close": 104.41,
        "quote_volume": 16829421.06119,
        "trades": 67345
      },
      {
        "open_time_utc": "2026-10-20T08:00+00:00",
        "open": 104.4,
        "high": 104.5,
        "low": 103.78,
        "close": 104.12,
        "quote_volume": 20042001.34749,
        "trades": 71196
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
        "price_usd": 104.12,
        "pct_24h": -0.591,
        "volume_24h": 173407428.50259,
        "last_updated": null,
        "fetched_at_utc": "2026-10-20T12:05:20+00:00",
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
        "price_usd": 104.11,
        "pct_24h": -0.6424,
        "volume_24h": 2247523604.0,
        "last_updated": "2026-10-20T12:04:53.000Z",
        "fetched_at_utc": "2026-10-20T12:05:20+00:00",
        "price_diff_pct": 0.009604302727626888,
        "pct_24h_diff": 0.0514,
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
        "fetched_at_utc": "2026-10-20T12:05:20+00:00",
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
    "price": 81504.32,
    "score": 12.233982630006537,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 80845.72872,
    "entry_high": 81209.196,
    "stop_loss": 79474.0946,
    "take_profit_1": 84134.19788000002,
    "take_profit_2": 87499.56579520002,
    "risk_reward_1": 2.0,
    "risk_reward_2": 4.166497851867338,
    "pct_24h": -0.986,
    "pct_3d": -0.019234543670254567,
    "pct_7d": -2.2261036468329998,
    "quote_volume_24h": 964119912.7660621,
    "trades_24h": 2683824,
    "high_low_range_24h": 1.917894088669958,
    "rsi_1h": 33.83129457895835,
    "rsi_4h": 45.797364498944944,
    "ema20_4h": 81894.91298585571,
    "ema50_4h": 82243.51264255468,
    "ema20_1d": 82570.96021142667,
    "ema50_1d": 80602.68980176235,
    "atr_4h": 749.7657142857103,
    "macd_hist_4h": 0.12826609618743134,
    "volume_ratio_24h": 0.822341183436736,
    "support_level": 80684.36,
    "recent_low_4h_18": 80684.36,
    "recent_high_4h_36": 83933.0,
    "distance_to_support_pct": 1.0162564343325187,
    "binance_trade_url": "https://www.binance.com/en/trade/BTC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BTC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BTC",
    "invalidation": "跌破 79474.095 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-14T12:00+00:00",
        "open": 83465.94,
        "high": 83933.0,
        "low": 81588.88,
        "close": 81641.44,
        "quote_volume": 591563579.3587394,
        "trades": 1298189
      },
      {
        "open_time_utc": "2026-10-14T16:00+00:00",
        "open": 81641.44,
        "high": 82083.04,
        "low": 81514.28,
        "close": 81840.53,
        "quote_volume": 206056625.1771225,
        "trades": 522768
      },
      {
        "open_time_utc": "2026-10-14T20:00+00:00",
        "open": 81840.95,
        "high": 81980.1,
        "low": 81444.42,
        "close": 81682.01,
        "quote_volume": 178876599.9743045,
        "trades": 480427
      },
      {
        "open_time_utc": "2026-10-15T00:00+00:00",
        "open": 81682.02,
        "high": 81938.96,
        "low": 80226.35,
        "close": 80928.0,
        "quote_volume": 484512861.9078364,
        "trades": 1141461
      },
      {
        "open_time_utc": "2026-10-15T04:00+00:00",
        "open": 80928.0,
        "high": 81743.61,
        "low": 80500.01,
        "close": 81541.34,
        "quote_volume": 282407349.4050152,
        "trades": 757007
      },
      {
        "open_time_utc": "2026-10-15T08:00+00:00",
        "open": 81541.33,
        "high": 81585.0,
        "low": 80851.13,
        "close": 80980.01,
        "quote_volume": 159751538.8585345,
        "trades": 464150
      },
      {
        "open_time_utc": "2026-10-15T12:00+00:00",
        "open": 80980.01,
        "high": 82631.0,
        "low": 79800.0,
        "close": 82418.0,
        "quote_volume": 523842558.7959639,
        "trades": 1265883
      },
      {
        "open_time_utc": "2026-10-15T16:00+00:00",
        "open": 82418.0,
        "high": 82634.3,
        "low": 81943.84,
        "close": 82384.73,
        "quote_volume": 216719440.2026329,
        "trades": 449996
      },
      {
        "open_time_utc": "2026-10-15T20:00+00:00",
        "open": 82384.74,
        "high": 82588.01,
        "low": 81942.24,
        "close": 82245.93,
        "quote_volume": 169347451.2470014,
        "trades": 268427
      },
      {
        "open_time_utc": "2026-10-16T00:00+00:00",
        "open": 82245.93,
        "high": 82545.64,
        "low": 81688.0,
        "close": 82126.01,
        "quote_volume": 206681717.4232375,
        "trades": 396852
      },
      {
        "open_time_utc": "2026-10-16T04:00+00:00",
        "open": 82126.0,
        "high": 82430.01,
        "low": 81942.36,
        "close": 82290.0,
        "quote_volume": 105890702.1752353,
        "trades": 337900
      },
      {
        "open_time_utc": "2026-10-16T08:00+00:00",
        "open": 82289.99,
        "high": 82940.81,
        "low": 81842.2,
        "close": 82640.73,
        "quote_volume": 203839653.7894989,
        "trades": 528623
      },
      {
        "open_time_utc": "2026-10-16T12:00+00:00",
        "open": 82640.74,
        "high": 82658.97,
        "low": 81319.84,
        "close": 81353.14,
        "quote_volume": 259182626.8118434,
        "trades": 875079
      },
      {
        "open_time_utc": "2026-10-16T16:00+00:00",
        "open": 81353.15,
        "high": 81815.55,
        "low": 80809.25,
        "close": 81589.86,
        "quote_volume": 318338337.6906489,
        "trades": 814158
      },
      {
        "open_time_utc": "2026-10-16T20:00+00:00",
        "open": 81589.85,
        "high": 81820.93,
        "low": 81524.0,
        "close": 81615.64,
        "quote_volume": 114456535.0290766,
        "trades": 202879
      },
      {
        "open_time_utc": "2026-10-17T00:00+00:00",
        "open": 81615.91,
        "high": 81677.88,
        "low": 81416.0,
        "close": 81573.58,
        "quote_volume": 97493996.5439251,
        "trades": 202345
      },
      {
        "open_time_utc": "2026-10-17T04:00+00:00",
        "open": 81573.58,
        "high": 81770.01,
        "low": 81519.37,
        "close": 81738.87,
        "quote_volume": 80080125.7168346,
        "trades": 207854
      },
      {
        "open_time_utc": "2026-10-17T08:00+00:00",
        "open": 81738.87,
        "high": 81760.01,
        "low": 81558.0,
        "close": 81576.33,
        "quote_volume": 74954768.3180168,
        "trades": 127377
      },
      {
        "open_time_utc": "2026-10-17T12:00+00:00",
        "open": 81576.33,
        "high": 81616.01,
        "low": 81302.2,
        "close": 81355.2,
        "quote_volume": 76953802.7642583,
        "trades": 157701
      },
      {
        "open_time_utc": "2026-10-17T16:00+00:00",
        "open": 81355.2,
        "high": 81659.06,
        "low": 81190.71,
        "close": 81600.0,
        "quote_volume": 116546031.195907,
        "trades": 232613
      },
      {
        "open_time_utc": "2026-10-17T20:00+00:00",
        "open": 81600.0,
        "high": 81700.0,
        "low": 80819.66,
        "close": 81491.04,
        "quote_volume": 127702752.7680534,
        "trades": 240579
      },
      {
        "open_time_utc": "2026-10-18T00:00+00:00",
        "open": 81491.04,
        "high": 82078.0,
        "low": 81403.25,
        "close": 81960.0,
        "quote_volume": 131503190.3772245,
        "trades": 256115
      },
      {
        "open_time_utc": "2026-10-18T04:00+00:00",
        "open": 81960.01,
        "high": 81960.01,
        "low": 81626.0,
        "close": 81681.14,
        "quote_volume": 72784791.0796185,
        "trades": 115504
      },
      {
        "open_time_utc": "2026-10-18T08:00+00:00",
        "open": 81681.15,
        "high": 82295.47,
        "low": 81650.06,
        "close": 82069.72,
        "quote_volume": 112291940.6720074,
        "trades": 225558
      },
      {
        "open_time_utc": "2026-10-18T12:00+00:00",
        "open": 82069.73,
        "high": 82127.68,
        "low": 81003.88,
        "close": 81178.18,
        "quote_volume": 165913431.5422627,
        "trades": 408956
      },
      {
        "open_time_utc": "2026-10-18T16:00+00:00",
        "open": 81178.19,
        "high": 81282.93,
        "low": 80785.78,
        "close": 80880.02,
        "quote_volume": 125597376.8055575,
        "trades": 294401
      },
      {
        "open_time_utc": "2026-10-18T20:00+00:00",
        "open": 80880.01,
        "high": 82227.28,
        "low": 80684.36,
        "close": 82116.0,
        "quote_volume": 215326736.4746831,
        "trades": 597271
      },
      {
        "open_time_utc": "2026-10-19T00:00+00:00",
        "open": 82116.0,
        "high": 82817.1,
        "low": 82010.58,
        "close": 82530.82,
        "quote_volume": 231175248.3292391,
        "trades": 522248
      },
      {
        "open_time_utc": "2026-10-19T04:00+00:00",
        "open": 82530.81,
        "high": 83158.0,
        "low": 82484.27,
        "close": 82716.68,
        "quote_volume": 198926973.6195477,
        "trades": 350559
      },
      {
        "open_time_utc": "2026-10-19T08:00+00:00",
        "open": 82716.68,
        "high": 83096.01,
        "low": 82116.0,
        "close": 82356.86,
        "quote_volume": 168138558.0966005,
        "trades": 417855
      },
      {
        "open_time_utc": "2026-10-19T12:00+00:00",
        "open": 82356.85,
        "high": 82757.33,
        "low": 81762.12,
        "close": 81942.44,
        "quote_volume": 226247883.7557368,
        "trades": 761723
      },
      {
        "open_time_utc": "2026-10-19T16:00+00:00",
        "open": 81942.45,
        "high": 82152.34,
        "low": 81748.85,
        "close": 81880.82,
        "quote_volume": 143465441.7338559,
        "trades": 368465
      },
      {
        "open_time_utc": "2026-10-19T20:00+00:00",
        "open": 81879.5,
        "high": 82270.43,
        "low": 81850.0,
        "close": 81938.4,
        "quote_volume": 86146596.8634955,
        "trades": 207593
      },
      {
        "open_time_utc": "2026-10-20T00:00+00:00",
        "open": 81938.39,
        "high": 82138.43,
        "low": 81200.0,
        "close": 82138.42,
        "quote_volume": 171655566.6571213,
        "trades": 570095
      },
      {
        "open_time_utc": "2026-10-20T04:00+00:00",
        "open": 82138.43,
        "high": 82272.06,
        "low": 81468.49,
        "close": 81567.39,
        "quote_volume": 176564484.6207687,
        "trades": 414241
      },
      {
        "open_time_utc": "2026-10-20T08:00+00:00",
        "open": 81567.38,
        "high": 81664.01,
        "low": 81331.97,
        "close": 81504.32,
        "quote_volume": 159754074.4727919,
        "trades": 366995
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
        "price_usd": 81504.32,
        "pct_24h": -0.986,
        "volume_24h": 964119912.7660621,
        "last_updated": null,
        "fetched_at_utc": "2026-10-20T12:05:20+00:00",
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
        "price_usd": 81447.0,
        "pct_24h": -1.01906,
        "volume_24h": 23564604402.0,
        "last_updated": "2026-10-20T12:03:55.000Z",
        "fetched_at_utc": "2026-10-20T12:05:20+00:00",
        "price_diff_pct": 0.0703275605514002,
        "pct_24h_diff": 0.03306000000000009,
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
        "fetched_at_utc": "2026-10-20T12:05:20+00:00",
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
    "symbol": "ETHUSDT",
    "base_asset": "ETH",
    "price": 2384.68,
    "score": 7.419577815496009,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 2333.658,
    "entry_high": 2353.8455,
    "stop_loss": 2294.065,
    "take_profit_1": 2508.8129,
    "take_profit_2": 2609.165416,
    "risk_reward_1": 3.3220355527379133,
    "risk_reward_2": 5.341739316819892,
    "pct_24h": -1.439,
    "pct_3d": -1.7420971091406612,
    "pct_7d": -4.823330792287472,
    "quote_volume_24h": 409407273.084421,
    "trades_24h": 3204209,
    "high_low_range_24h": 2.4154731899756365,
    "rsi_1h": 37.16902819521963,
    "rsi_4h": 42.87657378021132,
    "ema20_4h": 2409.219800119569,
    "ema50_4h": 2444.5194443873493,
    "ema20_1d": 2504.9189826088054,
    "ema50_1d": 2483.883478305118,
    "atr_4h": 35.493571428571386,
    "macd_hist_4h": 0.9884263266148903,
    "volume_ratio_24h": 0.6738403727354668,
    "support_level": 2329.0,
    "recent_low_4h_18": 2329.0,
    "recent_high_4h_36": 2521.42,
    "distance_to_support_pct": 2.390725633319013,
    "binance_trade_url": "https://www.binance.com/en/trade/ETH_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ETH",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ETH",
    "invalidation": "跌破 2294.065 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-14T12:00+00:00",
        "open": 2504.75,
        "high": 2521.42,
        "low": 2413.52,
        "close": 2429.83,
        "quote_volume": 326053752.586823,
        "trades": 1478734
      },
      {
        "open_time_utc": "2026-10-14T16:00+00:00",
        "open": 2429.83,
        "high": 2453.4,
        "low": 2421.35,
        "close": 2430.98,
        "quote_volume": 114528504.02416,
        "trades": 719472
      },
      {
        "open_time_utc": "2026-10-14T20:00+00:00",
        "open": 2430.99,
        "high": 2435.17,
        "low": 2403.69,
        "close": 2421.6,
        "quote_volume": 167268513.713069,
        "trades": 701364
      },
      {
        "open_time_utc": "2026-10-15T00:00+00:00",
        "open": 2421.61,
        "high": 2429.41,
        "low": 2318.0,
        "close": 2359.63,
        "quote_volume": 276378477.629801,
        "trades": 1316690
      },
      {
        "open_time_utc": "2026-10-15T04:00+00:00",
        "open": 2359.64,
        "high": 2388.61,
        "low": 2343.46,
        "close": 2380.06,
        "quote_volume": 203576893.207487,
        "trades": 877271
      },
      {
        "open_time_utc": "2026-10-15T08:00+00:00",
        "open": 2380.06,
        "high": 2381.12,
        "low": 2359.76,
        "close": 2363.31,
        "quote_volume": 133316548.037799,
        "trades": 579791
      },
      {
        "open_time_utc": "2026-10-15T12:00+00:00",
        "open": 2363.32,
        "high": 2448.61,
        "low": 2324.22,
        "close": 2440.64,
        "quote_volume": 286043626.411903,
        "trades": 1587611
      },
      {
        "open_time_utc": "2026-10-15T16:00+00:00",
        "open": 2440.64,
        "high": 2462.49,
        "low": 2423.16,
        "close": 2452.9,
        "quote_volume": 106991519.957495,
        "trades": 599839
      },
      {
        "open_time_utc": "2026-10-15T20:00+00:00",
        "open": 2452.91,
        "high": 2467.05,
        "low": 2439.22,
        "close": 2442.08,
        "quote_volume": 58555585.919163,
        "trades": 332384
      },
      {
        "open_time_utc": "2026-10-16T00:00+00:00",
        "open": 2442.07,
        "high": 2447.5,
        "low": 2424.51,
        "close": 2440.22,
        "quote_volume": 60880818.450538,
        "trades": 489998
      },
      {
        "open_time_utc": "2026-10-16T04:00+00:00",
        "open": 2440.22,
        "high": 2459.63,
        "low": 2435.47,
        "close": 2455.07,
        "quote_volume": 85619034.495309,
        "trades": 507895
      },
      {
        "open_time_utc": "2026-10-16T08:00+00:00",
        "open": 2455.08,
        "high": 2494.0,
        "low": 2445.0,
        "close": 2477.77,
        "quote_volume": 214950063.978834,
        "trades": 825644
      },
      {
        "open_time_utc": "2026-10-16T12:00+00:00",
        "open": 2477.77,
        "high": 2480.25,
        "low": 2430.4,
        "close": 2431.32,
        "quote_volume": 154005502.913216,
        "trades": 1050293
      },
      {
        "open_time_utc": "2026-10-16T16:00+00:00",
        "open": 2431.31,
        "high": 2446.0,
        "low": 2393.48,
        "close": 2413.21,
        "quote_volume": 133107551.820962,
        "trades": 989934
      },
      {
        "open_time_utc": "2026-10-16T20:00+00:00",
        "open": 2413.2,
        "high": 2427.76,
        "low": 2407.73,
        "close": 2423.54,
        "quote_volume": 36788081.78289,
        "trades": 270997
      },
      {
        "open_time_utc": "2026-10-17T00:00+00:00",
        "open": 2423.55,
        "high": 2432.89,
        "low": 2417.57,
        "close": 2428.06,
        "quote_volume": 33398874.674565,
        "trades": 220301
      },
      {
        "open_time_utc": "2026-10-17T04:00+00:00",
        "open": 2428.06,
        "high": 2438.29,
        "low": 2425.08,
        "close": 2435.04,
        "quote_volume": 33070439.769866,
        "trades": 193808
      },
      {
        "open_time_utc": "2026-10-17T08:00+00:00",
        "open": 2435.04,
        "high": 2441.66,
        "low": 2433.1,
        "close": 2434.2,
        "quote_volume": 41881702.425394,
        "trades": 164538
      },
      {
        "open_time_utc": "2026-10-17T12:00+00:00",
        "open": 2434.2,
        "high": 2435.64,
        "low": 2407.58,
        "close": 2410.57,
        "quote_volume": 64399750.045477,
        "trades": 297686
      },
      {
        "open_time_utc": "2026-10-17T16:00+00:00",
        "open": 2410.56,
        "high": 2421.33,
        "low": 2398.68,
        "close": 2418.65,
        "quote_volume": 52960879.806632,
        "trades": 319826
      },
      {
        "open_time_utc": "2026-10-17T20:00+00:00",
        "open": 2418.65,
        "high": 2425.0,
        "low": 2356.79,
        "close": 2402.82,
        "quote_volume": 85266412.480508,
        "trades": 504841
      },
      {
        "open_time_utc": "2026-10-18T00:00+00:00",
        "open": 2402.81,
        "high": 2430.0,
        "low": 2398.19,
        "close": 2425.53,
        "quote_volume": 47908440.79023,
        "trades": 322377
      },
      {
        "open_time_utc": "2026-10-18T04:00+00:00",
        "open": 2425.54,
        "high": 2426.51,
        "low": 2406.52,
        "close": 2408.62,
        "quote_volume": 33028971.042794,
        "trades": 133922
      },
      {
        "open_time_utc": "2026-10-18T08:00+00:00",
        "open": 2408.63,
        "high": 2429.43,
        "low": 2407.07,
        "close": 2418.23,
        "quote_volume": 31922552.64023,
        "trades": 299719
      },
      {
        "open_time_utc": "2026-10-18T12:00+00:00",
        "open": 2418.24,
        "high": 2421.21,
        "low": 2368.0,
        "close": 2379.6,
        "quote_volume": 88322114.953596,
        "trades": 642048
      },
      {
        "open_time_utc": "2026-10-18T16:00+00:00",
        "open": 2379.59,
        "high": 2379.59,
        "low": 2329.0,
        "close": 2338.25,
        "quote_volume": 111142788.808617,
        "trades": 676466
      },
      {
        "open_time_utc": "2026-10-18T20:00+00:00",
        "open": 2338.25,
        "high": 2414.0,
        "low": 2334.48,
        "close": 2410.31,
        "quote_volume": 101259812.451054,
        "trades": 707915
      },
      {
        "open_time_utc": "2026-10-19T00:00+00:00",
        "open": 2410.31,
        "high": 2438.4,
        "low": 2403.47,
        "close": 2424.51,
        "quote_volume": 67430324.339362,
        "trades": 549714
      },
      {
        "open_time_utc": "2026-10-19T04:00+00:00",
        "open": 2424.51,
        "high": 2444.79,
        "low": 2420.19,
        "close": 2430.86,
        "quote_volume": 59582515.932148,
        "trades": 348241
      },
      {
        "open_time_utc": "2026-10-19T08:00+00:00",
        "open": 2430.87,
        "high": 2446.27,
        "low": 2411.8,
        "close": 2420.04,
        "quote_volume": 69903325.945875,
        "trades": 430529
      },
      {
        "open_time_utc": "2026-10-19T12:00+00:00",
        "open": 2420.04,
        "high": 2429.93,
        "low": 2385.18,
        "close": 2394.29,
        "quote_volume": 126462053.290236,
        "trades": 970520
      },
      {
        "open_time_utc": "2026-10-19T16:00+00:00",
        "open": 2394.28,
        "high": 2408.24,
        "low": 2387.59,
        "close": 2395.04,
        "quote_volume": 56713839.164106,
        "trades": 525109
      },
      {
        "open_time_utc": "2026-10-19T20:00+00:00",
        "open": 2395.04,
        "high": 2418.0,
        "low": 2394.11,
        "close": 2408.01,
        "quote_volume": 30670754.923044,
        "trades": 243125
      },
      {
        "open_time_utc": "2026-10-20T00:00+00:00",
        "open": 2408.0,
        "high": 2415.5,
        "low": 2372.62,
        "close": 2415.01,
        "quote_volume": 63575755.837228,
        "trades": 594191
      },
      {
        "open_time_utc": "2026-10-20T04:00+00:00",
        "open": 2415.01,
        "high": 2417.66,
        "low": 2387.29,
        "close": 2391.32,
        "quote_volume": 71804735.137344,
        "trades": 423990
      },
      {
        "open_time_utc": "2026-10-20T08:00+00:00",
        "open": 2391.3,
        "high": 2392.29,
        "low": 2377.6,
        "close": 2384.68,
        "quote_volume": 60565683.564117,
        "trades": 451522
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
        "price_usd": 2384.68,
        "pct_24h": -1.439,
        "volume_24h": 409407273.084421,
        "last_updated": null,
        "fetched_at_utc": "2026-10-20T12:05:20+00:00",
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
        "price_usd": 2383.99,
        "pct_24h": -1.47592,
        "volume_24h": 8970179166.0,
        "last_updated": "2026-10-20T12:04:53.000Z",
        "fetched_at_utc": "2026-10-20T12:05:20+00:00",
        "price_diff_pct": 0.028934699833942274,
        "pct_24h_diff": 0.03691999999999984,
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
        "fetched_at_utc": "2026-10-20T12:05:20+00:00",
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
