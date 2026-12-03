---
created: 2026-11-26 20:12:02 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: d3067b5a5833
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-11-26 20:12:02 CST
- Run ID：`20261126_120503_ed2dd0f1`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：d3067b5a5833
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-11-26T12:05:29.487000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-4.138708845754646; ETH 7d=-4.756947765855079.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- MMTUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PRICE_DIFF_ERROR] price diff 3.27% exceeds error threshold; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- PEPEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=pepe&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=solana&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XAUTUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `MMT` | `WATCH_ONLY` | 趋势中，等回调入场 | 0.22468 - 0.22644 | 0.18331 | 0.32646 | 0.35231 或跌破 4h 关键支撑 | 2.39-3.00 | 只观察 |
| 2 | `BTC` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 60,318.40 - 60,896.15 | 56,440.87 | 68,940.08 | 73,106.49 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 3 | `NEAR` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 3.0312 - 3.0812 | 2.6733 | 3.8220 | 4.2049 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 4 | `XRP` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 0.94856 - 0.95526 | 0.87557 | 1.1046 | 1.1809 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 5 | `ETH` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 1,691.74 - 1,705.46 | 1,584.73 | 1,926.35 | 2,040.23 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `MMT` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 3.27% | 0.15 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_PRICE_DIFF_ERROR, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PRICE_DIFF_ERROR] price diff 3.27% exceeds error threshold; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `BTC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.06% | 0.03 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `NEAR` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.59% | 0.26 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `XRP` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.10% | 0.17 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `ETH` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.18% | 0.12 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. MMT `MMTUSDT`

![MMTUSDT evidence chart](charts/d3067b5a5833_MMTUSDT.svg)

- 入选原因：趋势中，等回调入场；24h -12.65%，7d +12.31%，4h RSI 50.61，24h 成交额 $32.4M。
- 交易失效条件：跌破 0.1833085 或 4h 收盘重新失守关键支撑。
- 主要风险：24h 振幅较大，回撤风险高；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PRICE_DIFF_ERROR] price diff 3.27% exceeds error threshold; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/MMT_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AMMTUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=MMT)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=MMT)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | MMTUSDT | 0.23450 | -12.65% | $32.4M | 0.00% | 0.00 pts | 2026-11-26T12:10:05+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_ERROR | CONFIRMED | yes | momentum-3 | 0.22684 | -12.79% | $87.7M | 3.27% | 0.15 pts | 2026-11-26T12:09:59.000Z | EXTERNAL_PRICE_DIFF_ERROR | [EXTERNAL_PRICE_DIFF_ERROR] price diff 3.27% exceeds error threshold |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-26T12:10:05+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.23450 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -12.65% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +12.31% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.24910 | 判断短期趋势支撑 |
| 4h EMA50 | 0.22423 | 判断中期趋势支撑 |
| 1d EMA20 | 0.19047 | 判断日线趋势 |
| 1d EMA50 | 0.16634 | 判断日线趋势 |
| 4h RSI14 | 50.61 | 判断是否过热/过弱 |
| 4h ATR14 | 0.03224 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.18610 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 0.32810 | TP/压力参考 |
| 支撑位 | 0.22423 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.22423`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.22468 - 0.22644`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.18331`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `0.32646`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `0.35231`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-24T20:00+00:00 | 0.22390 | 0.22390 | 0.21700 | 0.22030 | $782,400 | 8570 |
| 2026-11-25T00:00+00:00 | 0.22030 | 0.22450 | 0.21670 | 0.22250 | $921,267 | 7279 |
| 2026-11-25T04:00+00:00 | 0.22270 | 0.23650 | 0.21890 | 0.22370 | $2.3M | 19839 |
| 2026-11-25T08:00+00:00 | 0.22360 | 0.26970 | 0.21540 | 0.26250 | $3.8M | 34347 |
| 2026-11-25T12:00+00:00 | 0.26250 | 0.28930 | 0.25060 | 0.28350 | $7.3M | 63272 |
| 2026-11-25T16:00+00:00 | 0.28320 | 0.30840 | 0.27970 | 0.30740 | $3.2M | 36360 |
| 2026-11-25T20:00+00:00 | 0.30740 | 0.32810 | 0.29640 | 0.32150 | $5.4M | 48277 |
| 2026-11-26T00:00+00:00 | 0.32200 | 0.32640 | 0.30080 | 0.30140 | $2.9M | 31112 |
| 2026-11-26T04:00+00:00 | 0.30110 | 0.30840 | 0.23500 | 0.23660 | $7.7M | 91529 |
| 2026-11-26T08:00+00:00 | 0.23690 | 0.24120 | 0.21740 | 0.23450 | $5.7M | 97087 |

### 2. BTC `BTCUSDT`

![BTCUSDT evidence chart](charts/d3067b5a5833_BTCUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +3.98%，7d -4.95%，4h RSI 53.49，24h 成交额 $1.52B。
- 交易失效条件：跌破 56440.874 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/BTC_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=BTC)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=BTC)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | BTCUSDT | 60,714.01 | +3.98% | $1.52B | 0.00% | 0.00 pts | 2026-11-26T12:10:05+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | bitcoin | 60,750.00 | +3.95% | $36.00B | 0.06% | 0.03 pts | 2026-11-26T12:09:59.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-26T12:10:05+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 60,714.01 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +3.98% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -4.95% | 判断短线趋势是否延续 |
| 4h EMA20 | 60,198.01 | 判断短期趋势支撑 |
| 4h EMA50 | 61,516.39 | 判断中期趋势支撑 |
| 1d EMA20 | 65,969.09 | 判断日线趋势 |
| 1d EMA50 | 72,006.09 | 判断日线趋势 |
| 4h RSI14 | 53.49 | 判断是否过热/过弱 |
| 4h ATR14 | 1,028.30 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 57,300.38 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 64,603.12 | TP/压力参考 |
| 支撑位 | 60,198.01 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `60,198.01`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `60,318.40 - 60,896.15`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `56,440.87`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `68,940.08`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `73,106.49`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-24T20:00+00:00 | 59,679.19 | 60,106.00 | 59,481.33 | 59,832.00 | $97.6M | 295775 |
| 2026-11-25T00:00+00:00 | 59,832.00 | 59,835.38 | 58,952.48 | 59,421.85 | $244.0M | 1073916 |
| 2026-11-25T04:00+00:00 | 59,421.85 | 59,421.85 | 58,633.12 | 58,738.33 | $192.3M | 808081 |
| 2026-11-25T08:00+00:00 | 58,738.33 | 59,489.63 | 58,456.25 | 58,640.34 | $288.8M | 934985 |
| 2026-11-25T12:00+00:00 | 58,640.34 | 58,922.16 | 57,300.38 | 58,344.01 | $366.5M | 1041367 |
| 2026-11-25T16:00+00:00 | 58,344.01 | 60,405.44 | 58,103.21 | 59,879.23 | $337.7M | 1025029 |
| 2026-11-25T20:00+00:00 | 59,879.23 | 60,568.01 | 59,795.23 | 60,458.01 | $165.7M | 487605 |
| 2026-11-26T00:00+00:00 | 60,458.00 | 61,622.38 | 60,377.37 | 60,779.98 | $248.4M | 1036362 |
| 2026-11-26T04:00+00:00 | 60,779.98 | 61,126.33 | 60,380.01 | 60,521.78 | $234.8M | 666939 |
| 2026-11-26T08:00+00:00 | 60,521.78 | 61,070.01 | 60,466.00 | 60,714.01 | $167.0M | 723599 |

### 3. NEAR `NEARUSDT`

![NEARUSDT evidence chart](charts/d3067b5a5833_NEARUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +10.10%，7d -9.75%，4h RSI 56.59，24h 成交额 $92.2M。
- 交易失效条件：跌破 2.67329 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/NEAR_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ANEARUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=NEAR)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=NEAR)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | NEARUSDT | 3.0720 | +10.10% | $92.2M | 0.00% | 0.00 pts | 2026-11-26T12:10:05+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | near | 3.0900 | +9.84% | $750.4M | 0.59% | 0.26 pts | 2026-11-26T12:09:59.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-26T12:10:05+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 3.0720 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +10.10% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -9.75% | 判断短线趋势是否延续 |
| 4h EMA20 | 2.9585 | 判断短期趋势支撑 |
| 4h EMA50 | 3.0251 | 判断中期趋势支撑 |
| 1d EMA20 | 3.3136 | 判断日线趋势 |
| 1d EMA50 | 3.6857 | 判断日线趋势 |
| 4h RSI14 | 56.59 | 判断是否过热/过弱 |
| 4h ATR14 | 0.10671 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 2.7140 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 3.2800 | TP/压力参考 |
| 支撑位 | 3.0251 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `3.0251`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `3.0312 - 3.0812`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `2.6733`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `3.8220`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `4.2049`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-24T20:00+00:00 | 2.8450 | 2.9060 | 2.8290 | 2.8900 | $4.6M | 20365 |
| 2026-11-25T00:00+00:00 | 2.8900 | 2.8900 | 2.8210 | 2.8610 | $6.2M | 27224 |
| 2026-11-25T04:00+00:00 | 2.8600 | 2.9030 | 2.8080 | 2.8490 | $7.2M | 31538 |
| 2026-11-25T08:00+00:00 | 2.8490 | 2.8820 | 2.8100 | 2.8150 | $6.2M | 30376 |
| 2026-11-25T12:00+00:00 | 2.8150 | 2.8300 | 2.7150 | 2.7410 | $17.4M | 75508 |
| 2026-11-25T16:00+00:00 | 2.7400 | 2.9510 | 2.7140 | 2.9200 | $14.0M | 70178 |
| 2026-11-25T20:00+00:00 | 2.9200 | 3.0550 | 2.9170 | 3.0550 | $20.8M | 82555 |
| 2026-11-26T00:00+00:00 | 3.0540 | 3.1380 | 3.0410 | 3.0520 | $13.8M | 48621 |
| 2026-11-26T04:00+00:00 | 3.0520 | 3.0940 | 3.0390 | 3.0530 | $13.9M | 56391 |
| 2026-11-26T08:00+00:00 | 3.0540 | 3.0930 | 3.0340 | 3.0720 | $10.8M | 26574 |

### 4. XRP `XRPUSDT`

![XRPUSDT evidence chart](charts/d3067b5a5833_XRPUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +5.39%，7d -3.77%，4h RSI 51.42，24h 成交额 $105.7M。
- 交易失效条件：跌破 0.8755665 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/XRP_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AXRPUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=XRP)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=XRP)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | XRPUSDT | 0.95240 | +5.39% | $105.7M | 0.00% | 0.00 pts | 2026-11-26T12:10:05+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ripple | 0.95339 | +5.23% | $1.90B | 0.10% | 0.17 pts | 2026-11-26T12:09:59.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-26T12:10:05+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.95240 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +5.39% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -3.77% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.93547 | 判断短期趋势支撑 |
| 4h EMA50 | 0.94667 | 判断中期趋势支撑 |
| 1d EMA20 | 1.0114 | 判断日线趋势 |
| 1d EMA50 | 1.1413 | 判断日线趋势 |
| 4h RSI14 | 51.42 | 判断是否过热/过弱 |
| 4h ATR14 | 0.02084 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.88890 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1.0260 | TP/压力参考 |
| 支撑位 | 0.94667 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.94667`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.94856 - 0.95526`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.87557`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1.1046`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1.1809`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-24T20:00+00:00 | 0.91760 | 0.92770 | 0.91600 | 0.92510 | $11.8M | 50839 |
| 2026-11-25T00:00+00:00 | 0.92500 | 0.92550 | 0.91110 | 0.92100 | $13.0M | 60137 |
| 2026-11-25T04:00+00:00 | 0.92090 | 0.92370 | 0.91000 | 0.91470 | $13.4M | 56916 |
| 2026-11-25T08:00+00:00 | 0.91480 | 0.92740 | 0.90480 | 0.90900 | $11.1M | 62792 |
| 2026-11-25T12:00+00:00 | 0.90890 | 0.91370 | 0.88890 | 0.90270 | $27.1M | 125280 |
| 2026-11-25T16:00+00:00 | 0.90260 | 0.94740 | 0.89820 | 0.93920 | $21.9M | 121563 |
| 2026-11-25T20:00+00:00 | 0.93920 | 0.94890 | 0.93250 | 0.93790 | $15.0M | 58823 |
| 2026-11-26T00:00+00:00 | 0.93780 | 0.96090 | 0.93650 | 0.95760 | $21.0M | 72235 |
| 2026-11-26T04:00+00:00 | 0.95760 | 0.96380 | 0.94910 | 0.95320 | $12.8M | 53378 |
| 2026-11-26T08:00+00:00 | 0.95320 | 0.96000 | 0.94760 | 0.95240 | $8.0M | 46710 |

### 5. ETH `ETHUSDT`

![ETHUSDT evidence chart](charts/d3067b5a5833_ETHUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +4.17%，7d -5.86%，4h RSI 51.22，24h 成交额 $665.0M。
- 交易失效条件：跌破 1584.7271 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | ETHUSDT | 1,700.36 | +4.17% | $665.0M | 0.00% | 0.00 pts | 2026-11-26T12:10:05+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ethereum | 1,703.45 | +4.05% | $12.62B | 0.18% | 0.12 pts | 2026-11-26T12:09:59.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-26T12:10:05+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1,700.36 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +4.17% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -5.86% | 判断短线趋势是否延续 |
| 4h EMA20 | 1,688.37 | 判断短期趋势支撑 |
| 4h EMA50 | 1,728.63 | 判断中期趋势支撑 |
| 1d EMA20 | 1,868.40 | 判断日线趋势 |
| 1d EMA50 | 2,095.67 | 判断日线趋势 |
| 4h RSI14 | 51.22 | 判断是否过热/过弱 |
| 4h ATR14 | 32.4800 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 1,608.86 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1,845.07 | TP/压力参考 |
| 支撑位 | 1,688.37 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `1,688.37`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `1,691.74 - 1,705.46`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1,584.73`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1,926.35`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `2,040.23`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-24T20:00+00:00 | 1,673.71 | 1,688.55 | 1,667.01 | 1,680.11 | $44.6M | 248646 |
| 2026-11-25T00:00+00:00 | 1,680.10 | 1,680.11 | 1,649.10 | 1,664.44 | $61.2M | 388451 |
| 2026-11-25T04:00+00:00 | 1,664.43 | 1,667.19 | 1,633.11 | 1,640.95 | $86.6M | 387518 |
| 2026-11-25T08:00+00:00 | 1,640.95 | 1,656.80 | 1,634.81 | 1,638.83 | $59.3M | 326440 |
| 2026-11-25T12:00+00:00 | 1,638.83 | 1,671.62 | 1,608.86 | 1,648.60 | $206.9M | 816300 |
| 2026-11-25T16:00+00:00 | 1,648.59 | 1,698.72 | 1,630.00 | 1,684.34 | $179.7M | 615459 |
| 2026-11-25T20:00+00:00 | 1,684.35 | 1,696.92 | 1,679.04 | 1,692.65 | $75.1M | 289184 |
| 2026-11-26T00:00+00:00 | 1,692.65 | 1,730.00 | 1,690.48 | 1,697.83 | $89.4M | 399591 |
| 2026-11-26T04:00+00:00 | 1,697.82 | 1,707.08 | 1,682.51 | 1,689.76 | $62.7M | 243067 |
| 2026-11-26T08:00+00:00 | 1,689.76 | 1,706.06 | 1,687.40 | 1,700.36 | $50.1M | 249254 |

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
    "price": 0.2345,
    "score": 27.243333345975635,
    "setup": "趋势中，等回调入场",
    "verdict": "只观察",
    "entry_low": 0.22467653182837605,
    "entry_high": 0.22644107142857142,
    "stop_loss": 0.18330849999999999,
    "take_profit_1": 0.3264595,
    "take_profit_2": 0.35230970651389504,
    "risk_reward_1": 2.3881651605423384,
    "risk_reward_2": 3.0,
    "pct_24h": -12.648,
    "pct_3d": 16.78286852589641,
    "pct_7d": 12.308429118773923,
    "quote_volume_24h": 32362516.93965,
    "trades_24h": 368045,
    "high_low_range_24h": 50.919963201471944,
    "rsi_1h": 17.550274223034734,
    "rsi_4h": 50.610632183908045,
    "ema20_4h": 0.24910461225930386,
    "ema50_4h": 0.224228075677022,
    "ema20_1d": 0.19046511251295692,
    "ema50_1d": 0.16633887278765921,
    "atr_4h": 0.032235714285714284,
    "macd_hist_4h": 0.000667197666512017,
    "volume_ratio_24h": 1.581865522981029,
    "support_level": 0.224228075677022,
    "recent_low_4h_18": 0.1861,
    "recent_high_4h_36": 0.3281,
    "distance_to_support_pct": 4.581016133668148,
    "binance_trade_url": "https://www.binance.com/en/trade/MMT_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AMMTUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=MMT",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=MMT",
    "invalidation": "跌破 0.1833085 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-20T12:00+00:00",
        "open": 0.2526,
        "high": 0.2567,
        "low": 0.2341,
        "close": 0.2433,
        "quote_volume": 3960014.39931,
        "trades": 37114
      },
      {
        "open_time_utc": "2026-11-20T16:00+00:00",
        "open": 0.2438,
        "high": 0.2607,
        "low": 0.2417,
        "close": 0.2549,
        "quote_volume": 2213851.80101,
        "trades": 17564
      },
      {
        "open_time_utc": "2026-11-20T20:00+00:00",
        "open": 0.2547,
        "high": 0.2755,
        "low": 0.2524,
        "close": 0.2677,
        "quote_volume": 1814986.00061,
        "trades": 15469
      },
      {
        "open_time_utc": "2026-11-21T00:00+00:00",
        "open": 0.2677,
        "high": 0.2787,
        "low": 0.2534,
        "close": 0.2571,
        "quote_volume": 4083434.63362,
        "trades": 36265
      },
      {
        "open_time_utc": "2026-11-21T04:00+00:00",
        "open": 0.257,
        "high": 0.2597,
        "low": 0.2385,
        "close": 0.2396,
        "quote_volume": 1826787.81725,
        "trades": 23041
      },
      {
        "open_time_utc": "2026-11-21T08:00+00:00",
        "open": 0.2397,
        "high": 0.2429,
        "low": 0.2283,
        "close": 0.2295,
        "quote_volume": 1352143.75742,
        "trades": 17927
      },
      {
        "open_time_utc": "2026-11-21T12:00+00:00",
        "open": 0.2295,
        "high": 0.2326,
        "low": 0.2131,
        "close": 0.2143,
        "quote_volume": 1027732.65302,
        "trades": 11355
      },
      {
        "open_time_utc": "2026-11-21T16:00+00:00",
        "open": 0.2142,
        "high": 0.2268,
        "low": 0.2106,
        "close": 0.2117,
        "quote_volume": 1139379.2804,
        "trades": 12787
      },
      {
        "open_time_utc": "2026-11-21T20:00+00:00",
        "open": 0.212,
        "high": 0.217,
        "low": 0.2084,
        "close": 0.2107,
        "quote_volume": 550844.3826,
        "trades": 7999
      },
      {
        "open_time_utc": "2026-11-22T00:00+00:00",
        "open": 0.2105,
        "high": 0.2163,
        "low": 0.2033,
        "close": 0.2037,
        "quote_volume": 868989.1397,
        "trades": 10515
      },
      {
        "open_time_utc": "2026-11-22T04:00+00:00",
        "open": 0.2037,
        "high": 0.2257,
        "low": 0.2009,
        "close": 0.2248,
        "quote_volume": 2060931.31503,
        "trades": 22017
      },
      {
        "open_time_utc": "2026-11-22T08:00+00:00",
        "open": 0.225,
        "high": 0.25,
        "low": 0.1968,
        "close": 0.2021,
        "quote_volume": 6405293.6252,
        "trades": 66242
      },
      {
        "open_time_utc": "2026-11-22T12:00+00:00",
        "open": 0.2022,
        "high": 0.2376,
        "low": 0.1997,
        "close": 0.2263,
        "quote_volume": 3601367.42171,
        "trades": 50219
      },
      {
        "open_time_utc": "2026-11-22T16:00+00:00",
        "open": 0.226,
        "high": 0.2318,
        "low": 0.2115,
        "close": 0.2179,
        "quote_volume": 1097830.82439,
        "trades": 14804
      },
      {
        "open_time_utc": "2026-11-22T20:00+00:00",
        "open": 0.2178,
        "high": 0.2205,
        "low": 0.2152,
        "close": 0.218,
        "quote_volume": 448932.07732,
        "trades": 4245
      },
      {
        "open_time_utc": "2026-11-23T00:00+00:00",
        "open": 0.218,
        "high": 0.2206,
        "low": 0.2125,
        "close": 0.2154,
        "quote_volume": 617279.18269,
        "trades": 6886
      },
      {
        "open_time_utc": "2026-11-23T04:00+00:00",
        "open": 0.2154,
        "high": 0.2187,
        "low": 0.2108,
        "close": 0.2154,
        "quote_volume": 520276.60983,
        "trades": 4965
      },
      {
        "open_time_utc": "2026-11-23T08:00+00:00",
        "open": 0.2157,
        "high": 0.2326,
        "low": 0.2055,
        "close": 0.2078,
        "quote_volume": 2579995.25089,
        "trades": 15625
      },
      {
        "open_time_utc": "2026-11-23T12:00+00:00",
        "open": 0.2079,
        "high": 0.2091,
        "low": 0.1907,
        "close": 0.1914,
        "quote_volume": 2831500.2485,
        "trades": 16211
      },
      {
        "open_time_utc": "2026-11-23T16:00+00:00",
        "open": 0.1915,
        "high": 0.2039,
        "low": 0.1861,
        "close": 0.1908,
        "quote_volume": 2157141.36016,
        "trades": 11177
      },
      {
        "open_time_utc": "2026-11-23T20:00+00:00",
        "open": 0.1907,
        "high": 0.2127,
        "low": 0.1902,
        "close": 0.2113,
        "quote_volume": 1736706.66624,
        "trades": 15475
      },
      {
        "open_time_utc": "2026-11-24T00:00+00:00",
        "open": 0.211,
        "high": 0.2377,
        "low": 0.2071,
        "close": 0.2311,
        "quote_volume": 3686361.82615,
        "trades": 39559
      },
      {
        "open_time_utc": "2026-11-24T04:00+00:00",
        "open": 0.231,
        "high": 0.2748,
        "low": 0.2228,
        "close": 0.2708,
        "quote_volume": 6743270.73726,
        "trades": 73586
      },
      {
        "open_time_utc": "2026-11-24T08:00+00:00",
        "open": 0.2706,
        "high": 0.2749,
        "low": 0.2266,
        "close": 0.2345,
        "quote_volume": 4272395.09237,
        "trades": 41753
      },
      {
        "open_time_utc": "2026-11-24T12:00+00:00",
        "open": 0.2343,
        "high": 0.238,
        "low": 0.2147,
        "close": 0.2306,
        "quote_volume": 3140444.7895,
        "trades": 25016
      },
      {
        "open_time_utc": "2026-11-24T16:00+00:00",
        "open": 0.2305,
        "high": 0.2403,
        "low": 0.2212,
        "close": 0.224,
        "quote_volume": 1900654.54383,
        "trades": 16343
      },
      {
        "open_time_utc": "2026-11-24T20:00+00:00",
        "open": 0.2239,
        "high": 0.2239,
        "low": 0.217,
        "close": 0.2203,
        "quote_volume": 782400.11284,
        "trades": 8570
      },
      {
        "open_time_utc": "2026-11-25T00:00+00:00",
        "open": 0.2203,
        "high": 0.2245,
        "low": 0.2167,
        "close": 0.2225,
        "quote_volume": 921267.15912,
        "trades": 7279
      },
      {
        "open_time_utc": "2026-11-25T04:00+00:00",
        "open": 0.2227,
        "high": 0.2365,
        "low": 0.2189,
        "close": 0.2237,
        "quote_volume": 2332808.51373,
        "trades": 19839
      },
      {
        "open_time_utc": "2026-11-25T08:00+00:00",
        "open": 0.2236,
        "high": 0.2697,
        "low": 0.2154,
        "close": 0.2625,
        "quote_volume": 3771778.39341,
        "trades": 34347
      },
      {
        "open_time_utc": "2026-11-25T12:00+00:00",
        "open": 0.2625,
        "high": 0.2893,
        "low": 0.2506,
        "close": 0.2835,
        "quote_volume": 7335385.10783,
        "trades": 63272
      },
      {
        "open_time_utc": "2026-11-25T16:00+00:00",
        "open": 0.2832,
        "high": 0.3084,
        "low": 0.2797,
        "close": 0.3074,
        "quote_volume": 3227586.28949,
        "trades": 36360
      },
      {
        "open_time_utc": "2026-11-25T20:00+00:00",
        "open": 0.3074,
        "high": 0.3281,
        "low": 0.2964,
        "close": 0.3215,
        "quote_volume": 5365837.70408,
        "trades": 48277
      },
      {
        "open_time_utc": "2026-11-26T00:00+00:00",
        "open": 0.322,
        "high": 0.3264,
        "low": 0.3008,
        "close": 0.3014,
        "quote_volume": 2887135.88658,
        "trades": 31112
      },
      {
        "open_time_utc": "2026-11-26T04:00+00:00",
        "open": 0.3011,
        "high": 0.3084,
        "low": 0.235,
        "close": 0.2366,
        "quote_volume": 7730124.98719,
        "trades": 91529
      },
      {
        "open_time_utc": "2026-11-26T08:00+00:00",
        "open": 0.2369,
        "high": 0.2412,
        "low": 0.2174,
        "close": 0.2345,
        "quote_volume": 5741083.18318,
        "trades": 97087
      }
    ],
    "risks": [
      "24h 振幅较大，回撤风险高",
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "24h 动量未确认",
      "Blocking data-quality issue detected; paper plan creation is not allowed."
    ],
    "data_quality_status": "DATA_ERROR",
    "data_quality_message": "BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PRICE_DIFF_ERROR] price diff 3.27% exceeds error threshold; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_ERROR",
        "provider_asset_id": "MMTUSDT",
        "provider_symbol": "MMTUSDT",
        "price_usd": 0.2345,
        "pct_24h": -12.648,
        "volume_24h": 32362516.93965,
        "last_updated": null,
        "fetched_at_utc": "2026-11-26T12:10:05+00:00",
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
              "row_index": 3,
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
              "row_index": 70,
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
              "row_index": 78,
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
              "row_index": 61,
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
              "row_index": 62,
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
              "row_index": 172,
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
              "row_index": 173,
              "open_time": 1795046400000,
              "range_pct": 64.95327102803739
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
              "open_time": 1795564800000,
              "range_pct": 52.32126276694522
            }
          }
        ]
      },
      {
        "provider": "CoinGecko",
        "status": "DATA_ERROR",
        "provider_asset_id": "momentum-3",
        "provider_symbol": "MMT",
        "price_usd": 0.226839,
        "pct_24h": -12.79332,
        "volume_24h": 87653187.0,
        "last_updated": "2026-11-26T12:09:59.000Z",
        "fetched_at_utc": "2026-11-26T12:10:05+00:00",
        "price_diff_pct": 3.2669509594882613,
        "pct_24h_diff": 0.1453199999999999,
        "volume_note": "CoinGecko total market volume; not the same venue scope as Binance quoteVolume.",
        "message": "[EXTERNAL_PRICE_DIFF_ERROR] price diff 3.27% exceeds error threshold",
        "blocking": true,
        "identity_status": "CONFIRMED",
        "issues": [
          {
            "provider": "CoinGecko",
            "code": "EXTERNAL_PRICE_DIFF_ERROR",
            "severity": "ERROR",
            "blocking": true,
            "message": "price diff 3.27% exceeds error threshold",
            "context": {
              "price_diff_pct": 3.2669509594882613
            }
          }
        ]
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
        "fetched_at_utc": "2026-11-26T12:10:05+00:00",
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
          "row_index": 3,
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
          "row_index": 70,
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
          "row_index": 78,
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
          "row_index": 61,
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
          "row_index": 62,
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
          "row_index": 172,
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
          "row_index": 173,
          "open_time": 1795046400000,
          "range_pct": 64.95327102803739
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
          "open_time": 1795564800000,
          "range_pct": 52.32126276694522
        }
      },
      {
        "provider": "CoinGecko",
        "code": "EXTERNAL_PRICE_DIFF_ERROR",
        "severity": "ERROR",
        "blocking": true,
        "message": "price diff 3.27% exceeds error threshold",
        "context": {
          "price_diff_pct": 3.2669509594882613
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
    "symbol": "BTCUSDT",
    "base_asset": "BTC",
    "price": 60714.01,
    "score": 26.21540838524917,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 60318.40330990711,
    "entry_high": 60896.15203,
    "stop_loss": 56440.874299999996,
    "take_profit_1": 68940.08440986066,
    "take_profit_2": 73106.48777981423,
    "risk_reward_1": 1.9999999999999982,
    "risk_reward_2": 3.0,
    "pct_24h": 3.98,
    "pct_3d": -1.0022392463426955,
    "pct_7d": -4.953488834455433,
    "quote_volume_24h": 1522282852.4527445,
    "trades_24h": 5001785,
    "high_low_range_24h": 7.542707395657766,
    "rsi_1h": 58.595789390071744,
    "rsi_4h": 53.49024752355668,
    "ema20_4h": 60198.00729531648,
    "ema50_4h": 61516.39442098715,
    "ema20_1d": 65969.09194997959,
    "ema50_1d": 72006.08516965105,
    "atr_4h": 1028.3042857142843,
    "macd_hist_4h": 181.48738572387526,
    "volume_ratio_24h": 0.848630314856383,
    "support_level": 60198.00729531648,
    "recent_low_4h_18": 57300.38,
    "recent_high_4h_36": 64603.12,
    "distance_to_support_pct": 0.8571757236948807,
    "binance_trade_url": "https://www.binance.com/en/trade/BTC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BTC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BTC",
    "invalidation": "跌破 56440.874 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
        "provider_asset_id": "BTCUSDT",
        "provider_symbol": "BTCUSDT",
        "price_usd": 60714.01,
        "pct_24h": 3.98,
        "volume_24h": 1522282852.4527445,
        "last_updated": null,
        "fetched_at_utc": "2026-11-26T12:10:05+00:00",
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
        "price_usd": 60750.0,
        "pct_24h": 3.94659,
        "volume_24h": 35995906231.0,
        "last_updated": "2026-11-26T12:09:59.000Z",
        "fetched_at_utc": "2026-11-26T12:10:05+00:00",
        "price_diff_pct": 0.05927791625029868,
        "pct_24h_diff": 0.03340999999999994,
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
        "fetched_at_utc": "2026-11-26T12:10:05+00:00",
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
    "symbol": "NEARUSDT",
    "base_asset": "NEAR",
    "price": 3.072,
    "score": 25.993384660849095,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 3.031155283720136,
    "entry_high": 3.0812159999999995,
    "stop_loss": 2.6732899999999997,
    "take_profit_1": 3.821976925580203,
    "take_profit_2": 4.204872567440271,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 10.096,
    "pct_3d": 3.0181086519114553,
    "pct_7d": -9.753231492361925,
    "quote_volume_24h": 92232038.0274,
    "trades_24h": 361597,
    "high_low_range_24h": 15.622697126013252,
    "rsi_1h": 61.36363636363641,
    "rsi_4h": 56.59411011523688,
    "ema20_4h": 2.9585355015076047,
    "ema50_4h": 3.02510507357299,
    "ema20_1d": 3.3135596837302055,
    "ema50_1d": 3.6857112104989227,
    "atr_4h": 0.10671428571428576,
    "macd_hist_4h": 0.027301251755069676,
    "volume_ratio_24h": 0.988812436492078,
    "support_level": 3.02510507357299,
    "recent_low_4h_18": 2.714,
    "recent_high_4h_36": 3.28,
    "distance_to_support_pct": 1.550191655710731,
    "binance_trade_url": "https://www.binance.com/en/trade/NEAR_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ANEARUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=NEAR",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=NEAR",
    "invalidation": "跌破 2.67329 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
        "provider_asset_id": "NEARUSDT",
        "provider_symbol": "NEARUSDT",
        "price_usd": 3.072,
        "pct_24h": 10.096,
        "volume_24h": 92232038.0274,
        "last_updated": null,
        "fetched_at_utc": "2026-11-26T12:10:05+00:00",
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
        "price_usd": 3.09,
        "pct_24h": 9.84059,
        "volume_24h": 750409596.0,
        "last_updated": "2026-11-26T12:09:59.000Z",
        "fetched_at_utc": "2026-11-26T12:10:05+00:00",
        "price_diff_pct": 0.5859374999999933,
        "pct_24h_diff": 0.25540999999999947,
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
        "fetched_at_utc": "2026-11-26T12:10:05+00:00",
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
    "price": 0.9524,
    "score": 25.580117226355064,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 0.9485600367810739,
    "entry_high": 0.9552571999999999,
    "stop_loss": 0.8755665,
    "take_profit_1": 1.1045928551716109,
    "take_profit_2": 1.180934973562148,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0000000000000013,
    "pct_24h": 5.394,
    "pct_3d": 1.2652844231791693,
    "pct_7d": -3.768818833990095,
    "quote_volume_24h": 105723940.90137,
    "trades_24h": 478865,
    "high_low_range_24h": 8.426144673191583,
    "rsi_1h": 60.844529750479786,
    "rsi_4h": 51.41545524100996,
    "ema20_4h": 0.9354749897988883,
    "ema50_4h": 0.9466667033743252,
    "ema20_1d": 1.0113923149057922,
    "ema50_1d": 1.1413054670117488,
    "atr_4h": 0.020842857142857125,
    "macd_hist_4h": 0.004053975560839345,
    "volume_ratio_24h": 0.8534244499747129,
    "support_level": 0.9466667033743252,
    "recent_low_4h_18": 0.8889,
    "recent_high_4h_36": 1.026,
    "distance_to_support_pct": 0.6056299017636269,
    "binance_trade_url": "https://www.binance.com/en/trade/XRP_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AXRPUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=XRP",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=XRP",
    "invalidation": "跌破 0.8755665 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-23T12:00+00:00",
        "open": 0.942,
        "high": 1.026,
        "low": 0.9359,
        "close": 0.9926,
        "quote_volume": 72800917.23034,
        "trades": 254514
      },
      {
        "open_time_utc": "2026-11-23T16:00+00:00",
        "open": 0.9925,
        "high": 0.9939,
        "low": 0.9397,
        "close": 0.944,
        "quote_volume": 33212302.23351,
        "trades": 135003
      },
      {
        "open_time_utc": "2026-11-23T20:00+00:00",
        "open": 0.944,
        "high": 0.9477,
        "low": 0.9339,
        "close": 0.9407,
        "quote_volume": 19098580.14373,
        "trades": 90507
      },
      {
        "open_time_utc": "2026-11-24T00:00+00:00",
        "open": 0.9406,
        "high": 0.9549,
        "low": 0.9323,
        "close": 0.9487,
        "quote_volume": 19122460.1508,
        "trades": 107752
      },
      {
        "open_time_utc": "2026-11-24T04:00+00:00",
        "open": 0.9486,
        "high": 0.9615,
        "low": 0.9425,
        "close": 0.9439,
        "quote_volume": 18203884.78944,
        "trades": 64746
      },
      {
        "open_time_utc": "2026-11-24T08:00+00:00",
        "open": 0.9438,
        "high": 0.9485,
        "low": 0.9245,
        "close": 0.934,
        "quote_volume": 19152755.25527,
        "trades": 84854
      },
      {
        "open_time_utc": "2026-11-24T12:00+00:00",
        "open": 0.934,
        "high": 0.9351,
        "low": 0.9096,
        "close": 0.9141,
        "quote_volume": 25136542.51768,
        "trades": 100545
      },
      {
        "open_time_utc": "2026-11-24T16:00+00:00",
        "open": 0.914,
        "high": 0.9283,
        "low": 0.9093,
        "close": 0.9176,
        "quote_volume": 9247012.62684,
        "trades": 70641
      },
      {
        "open_time_utc": "2026-11-24T20:00+00:00",
        "open": 0.9176,
        "high": 0.9277,
        "low": 0.916,
        "close": 0.9251,
        "quote_volume": 11804849.70755,
        "trades": 50839
      },
      {
        "open_time_utc": "2026-11-25T00:00+00:00",
        "open": 0.925,
        "high": 0.9255,
        "low": 0.9111,
        "close": 0.921,
        "quote_volume": 12971537.83668,
        "trades": 60137
      },
      {
        "open_time_utc": "2026-11-25T04:00+00:00",
        "open": 0.9209,
        "high": 0.9237,
        "low": 0.91,
        "close": 0.9147,
        "quote_volume": 13375393.92478,
        "trades": 56916
      },
      {
        "open_time_utc": "2026-11-25T08:00+00:00",
        "open": 0.9148,
        "high": 0.9274,
        "low": 0.9048,
        "close": 0.909,
        "quote_volume": 11067195.30313,
        "trades": 62792
      },
      {
        "open_time_utc": "2026-11-25T12:00+00:00",
        "open": 0.9089,
        "high": 0.9137,
        "low": 0.8889,
        "close": 0.9027,
        "quote_volume": 27082356.61081,
        "trades": 125280
      },
      {
        "open_time_utc": "2026-11-25T16:00+00:00",
        "open": 0.9026,
        "high": 0.9474,
        "low": 0.8982,
        "close": 0.9392,
        "quote_volume": 21854751.21951,
        "trades": 121563
      },
      {
        "open_time_utc": "2026-11-25T20:00+00:00",
        "open": 0.9392,
        "high": 0.9489,
        "low": 0.9325,
        "close": 0.9379,
        "quote_volume": 14978857.23754,
        "trades": 58823
      },
      {
        "open_time_utc": "2026-11-26T00:00+00:00",
        "open": 0.9378,
        "high": 0.9609,
        "low": 0.9365,
        "close": 0.9576,
        "quote_volume": 20974415.72537,
        "trades": 72235
      },
      {
        "open_time_utc": "2026-11-26T04:00+00:00",
        "open": 0.9576,
        "high": 0.9638,
        "low": 0.9491,
        "close": 0.9532,
        "quote_volume": 12825371.89759,
        "trades": 53378
      },
      {
        "open_time_utc": "2026-11-26T08:00+00:00",
        "open": 0.9532,
        "high": 0.96,
        "low": 0.9476,
        "close": 0.9524,
        "quote_volume": 8035424.56184,
        "trades": 46710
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
        "provider_asset_id": "XRPUSDT",
        "provider_symbol": "XRPUSDT",
        "price_usd": 0.9524,
        "pct_24h": 5.394,
        "volume_24h": 105723940.90137,
        "last_updated": null,
        "fetched_at_utc": "2026-11-26T12:10:05+00:00",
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
        "price_usd": 0.953392,
        "pct_24h": 5.22578,
        "volume_24h": 1902878057.0,
        "last_updated": "2026-11-26T12:09:59.000Z",
        "fetched_at_utc": "2026-11-26T12:10:05+00:00",
        "price_diff_pct": 0.10415791684166241,
        "pct_24h_diff": 0.16821999999999981,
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
        "fetched_at_utc": "2026-11-26T12:10:05+00:00",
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
    "symbol": "ETHUSDT",
    "base_asset": "ETH",
    "price": 1700.36,
    "score": 24.989553257289472,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 1691.7435375758437,
    "entry_high": 1705.4610799999998,
    "stop_loss": 1584.7270999999998,
    "take_profit_1": 1926.3527263637652,
    "take_profit_2": 2040.227935151687,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 4.169,
    "pct_3d": -1.2549579841693026,
    "pct_7d": -5.862943319344948,
    "quote_volume_24h": 664959422.579246,
    "trades_24h": 2612270,
    "high_low_range_24h": 7.529555088696349,
    "rsi_1h": 59.869244679371135,
    "rsi_4h": 51.221335992023874,
    "ema20_4h": 1688.3668039679078,
    "ema50_4h": 1728.6263134910137,
    "ema20_1d": 1868.398481760411,
    "ema50_1d": 2095.671537500936,
    "atr_4h": 32.480000000000004,
    "macd_hist_4h": 4.324736340800715,
    "volume_ratio_24h": 0.9119108085656169,
    "support_level": 1688.3668039679078,
    "recent_low_4h_18": 1608.86,
    "recent_high_4h_36": 1845.07,
    "distance_to_support_pct": 0.7103430370643649,
    "binance_trade_url": "https://www.binance.com/en/trade/ETH_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ETH",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ETH",
    "invalidation": "跌破 1584.7271 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-23T12:00+00:00",
        "open": 1725.58,
        "high": 1845.07,
        "low": 1713.33,
        "close": 1773.85,
        "quote_volume": 337731037.503733,
        "trades": 876214
      },
      {
        "open_time_utc": "2026-11-23T16:00+00:00",
        "open": 1773.82,
        "high": 1779.12,
        "low": 1715.37,
        "close": 1731.84,
        "quote_volume": 137767867.986662,
        "trades": 583452
      },
      {
        "open_time_utc": "2026-11-23T20:00+00:00",
        "open": 1731.84,
        "high": 1736.11,
        "low": 1703.52,
        "close": 1710.65,
        "quote_volume": 108364832.850064,
        "trades": 379820
      },
      {
        "open_time_utc": "2026-11-24T00:00+00:00",
        "open": 1710.61,
        "high": 1721.88,
        "low": 1669.0,
        "close": 1696.44,
        "quote_volume": 106116406.495295,
        "trades": 545420
      },
      {
        "open_time_utc": "2026-11-24T04:00+00:00",
        "open": 1696.44,
        "high": 1709.99,
        "low": 1693.15,
        "close": 1697.98,
        "quote_volume": 58877197.995118,
        "trades": 315590
      },
      {
        "open_time_utc": "2026-11-24T08:00+00:00",
        "open": 1697.97,
        "high": 1704.0,
        "low": 1672.7,
        "close": 1702.63,
        "quote_volume": 73793106.382695,
        "trades": 417716
      },
      {
        "open_time_utc": "2026-11-24T12:00+00:00",
        "open": 1702.63,
        "high": 1708.16,
        "low": 1667.56,
        "close": 1677.73,
        "quote_volume": 136930706.638767,
        "trades": 682216
      },
      {
        "open_time_utc": "2026-11-24T16:00+00:00",
        "open": 1677.73,
        "high": 1689.43,
        "low": 1664.18,
        "close": 1673.7,
        "quote_volume": 84225833.867402,
        "trades": 493171
      },
      {
        "open_time_utc": "2026-11-24T20:00+00:00",
        "open": 1673.71,
        "high": 1688.55,
        "low": 1667.01,
        "close": 1680.11,
        "quote_volume": 44554561.518477,
        "trades": 248646
      },
      {
        "open_time_utc": "2026-11-25T00:00+00:00",
        "open": 1680.1,
        "high": 1680.11,
        "low": 1649.1,
        "close": 1664.44,
        "quote_volume": 61202558.791326,
        "trades": 388451
      },
      {
        "open_time_utc": "2026-11-25T04:00+00:00",
        "open": 1664.43,
        "high": 1667.19,
        "low": 1633.11,
        "close": 1640.95,
        "quote_volume": 86625029.727773,
        "trades": 387518
      },
      {
        "open_time_utc": "2026-11-25T08:00+00:00",
        "open": 1640.95,
        "high": 1656.8,
        "low": 1634.81,
        "close": 1638.83,
        "quote_volume": 59321940.265922,
        "trades": 326440
      },
      {
        "open_time_utc": "2026-11-25T12:00+00:00",
        "open": 1638.83,
        "high": 1671.62,
        "low": 1608.86,
        "close": 1648.6,
        "quote_volume": 206939109.22566,
        "trades": 816300
      },
      {
        "open_time_utc": "2026-11-25T16:00+00:00",
        "open": 1648.59,
        "high": 1698.72,
        "low": 1630.0,
        "close": 1684.34,
        "quote_volume": 179674405.722638,
        "trades": 615459
      },
      {
        "open_time_utc": "2026-11-25T20:00+00:00",
        "open": 1684.35,
        "high": 1696.92,
        "low": 1679.04,
        "close": 1692.65,
        "quote_volume": 75117974.67955,
        "trades": 289184
      },
      {
        "open_time_utc": "2026-11-26T00:00+00:00",
        "open": 1692.65,
        "high": 1730.0,
        "low": 1690.48,
        "close": 1697.83,
        "quote_volume": 89402123.661986,
        "trades": 399591
      },
      {
        "open_time_utc": "2026-11-26T04:00+00:00",
        "open": 1697.82,
        "high": 1707.08,
        "low": 1682.51,
        "close": 1689.76,
        "quote_volume": 62652475.766518,
        "trades": 243067
      },
      {
        "open_time_utc": "2026-11-26T08:00+00:00",
        "open": 1689.76,
        "high": 1706.06,
        "low": 1687.4,
        "close": 1700.36,
        "quote_volume": 50110706.097131,
        "trades": 249254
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
        "price_usd": 1700.36,
        "pct_24h": 4.169,
        "volume_24h": 664959422.579246,
        "last_updated": null,
        "fetched_at_utc": "2026-11-26T12:10:05+00:00",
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
        "price_usd": 1703.45,
        "pct_24h": 4.05215,
        "volume_24h": 12615807748.0,
        "last_updated": "2026-11-26T12:09:59.000Z",
        "fetched_at_utc": "2026-11-26T12:10:05+00:00",
        "price_diff_pct": 0.1817262226822641,
        "pct_24h_diff": 0.11684999999999945,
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
        "fetched_at_utc": "2026-11-26T12:10:05+00:00",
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
  }
]
```
