---
created: 2026-11-11 20:06:23 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: 92df32837bb0
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-11-11 20:06:23 CST
- Run ID：`20261111_120503_c325c5e4`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：92df32837bb0
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-11-11T12:05:21.854000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-4.722553530579365; ETH 7d=-9.739885790651359.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- INITUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PRICE_DIFF_ERROR] price diff 3.01% exceeds error threshold; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- AVAXUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- PEPEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ENAUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethena&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=solana&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- DOGEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=dogecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `INIT` | `WATCH_ONLY` | 涨幅较远，只等深回调 | 0.14084 - 0.17051 | 0.08058 | 0.39303 | 0.40875 或跌破 4h 关键支撑 | 3.16-3.37 | 只观察 |
| 2 | `AVAX` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 8.4403 - 8.6027 | 7.6564 | 10.2518 | 11.1169 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 3 | `NEAR` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 3.7869 - 3.7984 | 3.3943 | 4.5893 | 4.9877 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 4 | `BTC` | `REJECT` | 回踩支撑/4h EMA 附近 | 72,872.72 - 73,401.80 | 71,636.36 | 79,988.07 | 83,187.59 或跌破 4h 关键支撑 | 4.56-6.70 | 只观察 |
| 5 | `PEPE` | `REJECT` | 回踩支撑/4h EMA 附近 | 4.8243228e-06 - 4.9746934e-06 | 4.6366509e-06 | 5.5919e-06 | 5.815576e-06 或跌破 4h 关键支撑 | 2.63-3.49 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `INIT` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 3.01% | 0.92 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_PRICE_DIFF_ERROR, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PRICE_DIFF_ERROR] price diff 3.01% exceeds error threshold; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `AVAX` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.08% | 0.25 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `NEAR` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.08% | 0.45 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `BTC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.11% | 0.16 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `PEPE` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.00% | 0.22 pts | EXTERNAL_IDENTITY_AMBIGUOUS, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. INIT `INITUSDT`

![INITUSDT evidence chart](charts/92df32837bb0_INITUSDT.svg)

- 入选原因：涨幅较远，只等深回调；24h -5.41%，7d +42.57%，4h RSI 58.14，24h 成交额 $49.0M。
- 交易失效条件：跌破 0.080575569 或 4h 收盘重新失守关键支撑。
- 主要风险：距离支撑偏远，不能追市价；24h 振幅较大，回撤风险高；成交量突增，可能是事件驱动；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PRICE_DIFF_ERROR] price diff 3.01% exceeds error threshold; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/INIT_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AINITUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=INIT)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=INIT)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | INITUSDT | 0.18982 | -5.41% | $49.0M | 0.00% | 0.00 pts | 2026-11-11T12:05:50+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_ERROR | CONFIRMED | yes | initia | 0.18411 | -4.49% | $112.1M | 3.01% | 0.92 pts | 2026-11-11T12:04:54.000Z | EXTERNAL_PRICE_DIFF_ERROR | [EXTERNAL_PRICE_DIFF_ERROR] price diff 3.01% exceeds error threshold |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-11T12:05:50+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.18982 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -5.41% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +42.57% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.19844 | 判断短期趋势支撑 |
| 4h EMA50 | 0.17017 | 判断中期趋势支撑 |
| 1d EMA20 | 0.16045 | 判断日线趋势 |
| 1d EMA50 | 0.13615 | 判断日线趋势 |
| 4h RSI14 | 58.14 | 判断是否过热/过弱 |
| 4h ATR14 | 0.06531 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.11779 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 0.39500 | TP/压力参考 |
| 支撑位 | 0.17017 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.17017`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.14084 - 0.17051`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.08058`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `0.39303`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `0.40875`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-09T20:00+00:00 | 0.16943 | 0.20700 | 0.16831 | 0.19114 | $4.8M | 110098 |
| 2026-11-10T00:00+00:00 | 0.19113 | 0.21402 | 0.16503 | 0.18080 | $3.7M | 90698 |
| 2026-11-10T04:00+00:00 | 0.18078 | 0.23727 | 0.17923 | 0.22283 | $5.2M | 114461 |
| 2026-11-10T08:00+00:00 | 0.22283 | 0.23016 | 0.19154 | 0.19335 | $3.5M | 79066 |
| 2026-11-10T12:00+00:00 | 0.19316 | 0.33193 | 0.19156 | 0.27300 | $11.4M | 204845 |
| 2026-11-10T16:00+00:00 | 0.27260 | 0.32210 | 0.26044 | 0.30608 | $6.5M | 125563 |
| 2026-11-10T20:00+00:00 | 0.30568 | 0.30632 | 0.23129 | 0.27484 | $4.7M | 118721 |
| 2026-11-11T00:00+00:00 | 0.27508 | 0.30077 | 0.23268 | 0.29114 | $4.7M | 108401 |
| 2026-11-11T04:00+00:00 | 0.29158 | 0.39500 | 0.18800 | 0.22054 | $13.6M | 253246 |
| 2026-11-11T08:00+00:00 | 0.22054 | 0.27356 | 0.18464 | 0.18982 | $8.1M | 159365 |

### 2. AVAX `AVAXUSDT`

![AVAXUSDT evidence chart](charts/92df32837bb0_AVAXUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +2.96%，7d -0.97%，4h RSI 60.15，24h 成交额 $30.2M。
- 交易失效条件：跌破 7.656405 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/AVAX_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AAVAXUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=AVAX)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=AVAX)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | AVAXUSDT | 8.5770 | +2.96% | $30.2M | 0.00% | 0.00 pts | 2026-11-11T12:05:50+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | avalanche-2 | 8.5700 | +3.21% | $326.3M | 0.08% | 0.25 pts | 2026-11-11T12:04:54.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-11T12:05:50+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 8.5770 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +2.96% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -0.97% | 判断短线趋势是否延续 |
| 4h EMA20 | 8.3925 | 判断短期趋势支撑 |
| 4h EMA50 | 8.4235 | 判断中期趋势支撑 |
| 1d EMA20 | 8.7071 | 判断日线趋势 |
| 1d EMA50 | 9.0182 | 判断日线趋势 |
| 4h RSI14 | 60.15 | 判断是否过热/过弱 |
| 4h ATR14 | 0.29329 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 7.7730 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 9.0140 | TP/压力参考 |
| 支撑位 | 8.4235 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `8.4235`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `8.4403 - 8.6027`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `7.6564`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `10.2518`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `11.1169`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-09T20:00+00:00 | 8.5620 | 8.7590 | 8.5460 | 8.6560 | $7.1M | 64087 |
| 2026-11-10T00:00+00:00 | 8.6560 | 8.7470 | 8.5660 | 8.5700 | $5.9M | 51382 |
| 2026-11-10T04:00+00:00 | 8.5700 | 8.6210 | 8.4510 | 8.4640 | $4.1M | 34049 |
| 2026-11-10T08:00+00:00 | 8.4650 | 8.4990 | 8.2600 | 8.3130 | $5.7M | 55292 |
| 2026-11-10T12:00+00:00 | 8.3140 | 8.4590 | 8.0680 | 8.2110 | $9.8M | 98917 |
| 2026-11-10T16:00+00:00 | 8.2100 | 8.3340 | 8.1440 | 8.2590 | $5.1M | 44655 |
| 2026-11-10T20:00+00:00 | 8.2600 | 8.4070 | 8.2330 | 8.3760 | $3.1M | 25956 |
| 2026-11-11T00:00+00:00 | 8.3760 | 8.5500 | 8.3760 | 8.4450 | $3.6M | 44097 |
| 2026-11-11T04:00+00:00 | 8.4450 | 8.5920 | 8.4010 | 8.5840 | $3.4M | 36895 |
| 2026-11-11T08:00+00:00 | 8.5850 | 8.7350 | 8.5450 | 8.5770 | $5.2M | 50724 |

### 3. NEAR `NEARUSDT`

![NEARUSDT evidence chart](charts/92df32837bb0_NEARUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +4.37%，7d -5.35%，4h RSI 59.56，24h 成交额 $106.7M。
- 交易失效条件：跌破 3.39431 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | NEARUSDT | 3.7870 | +4.37% | $106.7M | 0.00% | 0.00 pts | 2026-11-11T12:05:50+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | near | 3.7900 | +4.82% | $683.6M | 0.08% | 0.45 pts | 2026-11-11T12:04:54.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-11T12:05:50+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 3.7870 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +4.37% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -5.35% | 判断短线趋势是否延续 |
| 4h EMA20 | 3.6528 | 判断短期趋势支撑 |
| 4h EMA50 | 3.7794 | 判断中期趋势支撑 |
| 1d EMA20 | 4.0806 | 判断日线趋势 |
| 1d EMA50 | 4.1398 | 判断日线趋势 |
| 4h RSI14 | 59.56 | 判断是否过热/过弱 |
| 4h ATR14 | 0.13536 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 3.4460 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 4.0130 | TP/压力参考 |
| 支撑位 | 3.7794 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `3.7794`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `3.7869 - 3.7984`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `3.3943`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `4.5893`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `4.9877`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-09T20:00+00:00 | 3.6150 | 3.6690 | 3.6000 | 3.6300 | $6.9M | 47677 |
| 2026-11-10T00:00+00:00 | 3.6300 | 3.6530 | 3.5490 | 3.5990 | $8.0M | 37854 |
| 2026-11-10T04:00+00:00 | 3.5990 | 3.6570 | 3.5910 | 3.6380 | $6.2M | 32224 |
| 2026-11-10T08:00+00:00 | 3.6370 | 3.6460 | 3.5590 | 3.6110 | $7.7M | 38519 |
| 2026-11-10T12:00+00:00 | 3.6120 | 3.7650 | 3.4980 | 3.5610 | $33.9M | 125083 |
| 2026-11-10T16:00+00:00 | 3.5610 | 3.6180 | 3.4710 | 3.5770 | $21.8M | 79230 |
| 2026-11-10T20:00+00:00 | 3.5780 | 3.6120 | 3.5300 | 3.5870 | $6.9M | 33507 |
| 2026-11-11T00:00+00:00 | 3.5860 | 3.7240 | 3.5840 | 3.6900 | $14.9M | 51021 |
| 2026-11-11T04:00+00:00 | 3.6900 | 3.6980 | 3.5770 | 3.6290 | $7.5M | 34579 |
| 2026-11-11T08:00+00:00 | 3.6300 | 3.7920 | 3.5630 | 3.7870 | $16.5M | 61196 |

### 4. BTC `BTCUSDT`

![BTCUSDT evidence chart](charts/92df32837bb0_BTCUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -0.70%，7d -5.50%，4h RSI 44.29，24h 成交额 $1.41B。
- 交易失效条件：跌破 71636.361 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | BTCUSDT | 73,992.38 | -0.70% | $1.41B | 0.00% | 0.00 pts | 2026-11-11T12:05:50+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | bitcoin | 73,910.00 | -0.54% | $32.87B | 0.11% | 0.16 pts | 2026-11-11T12:04:54.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-11T12:05:50+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 73,992.38 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -0.70% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -5.50% | 判断短线趋势是否延续 |
| 4h EMA20 | 74,631.64 | 判断短期趋势支撑 |
| 4h EMA50 | 75,867.20 | 判断中期趋势支撑 |
| 1d EMA20 | 77,795.54 | 判断日线趋势 |
| 1d EMA50 | 79,111.63 | 判断日线趋势 |
| 4h RSI14 | 44.29 | 判断是否过热/过弱 |
| 4h ATR14 | 963.62 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 72,727.27 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 80,390.02 | TP/压力参考 |
| 支撑位 | 72,727.27 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `72,727.27`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `72,872.72 - 73,401.80`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `71,636.36`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `79,988.07`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `83,187.59`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-09T20:00+00:00 | 74,878.01 | 75,397.28 | 74,675.88 | 75,368.41 | $100.1M | 231465 |
| 2026-11-10T00:00+00:00 | 75,368.41 | 75,442.01 | 74,379.05 | 74,562.23 | $137.3M | 373991 |
| 2026-11-10T04:00+00:00 | 74,562.23 | 74,996.01 | 74,543.62 | 74,848.60 | $112.8M | 339880 |
| 2026-11-10T08:00+00:00 | 74,848.60 | 74,890.01 | 74,115.65 | 74,420.01 | $152.9M | 553183 |
| 2026-11-10T12:00+00:00 | 74,420.02 | 74,843.82 | 72,866.00 | 73,216.01 | $419.9M | 1222994 |
| 2026-11-10T16:00+00:00 | 73,216.01 | 73,679.66 | 72,727.27 | 73,473.07 | $274.3M | 968961 |
| 2026-11-10T20:00+00:00 | 73,473.07 | 74,055.71 | 73,312.01 | 73,796.06 | $120.6M | 436702 |
| 2026-11-11T00:00+00:00 | 73,796.06 | 74,034.64 | 73,209.12 | 73,770.16 | $203.6M | 584910 |
| 2026-11-11T04:00+00:00 | 73,770.16 | 74,112.00 | 73,478.00 | 74,089.27 | $243.9M | 548777 |
| 2026-11-11T08:00+00:00 | 74,089.27 | 74,179.64 | 73,563.00 | 73,992.38 | $148.7M | 547303 |

### 5. PEPE `PEPEUSDT`

![PEPEUSDT evidence chart](charts/92df32837bb0_PEPEUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -5.85%，7d +0.00%，4h RSI 47.18，24h 成交额 $108.5M。
- 交易失效条件：跌破 4.6366509e-06 或 4h 收盘重新失守关键支撑。
- 主要风险：BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；7d 趋势未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/PEPE_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=PEPE)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=PEPE)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | PEPEUSDT | 4.99e-06 | -5.85% | $108.5M | 0.00% | 0.00 pts | 2026-11-11T12:05:50+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | pepe | 4.99e-06 | -5.63% | $789.9M | 0.00% | 0.22 pts | 2026-11-11T12:04:54.000Z | EXTERNAL_IDENTITY_AMBIGUOUS | [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-11T12:05:50+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 4.99e-06 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -5.85% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +0.00% | 判断短线趋势是否延续 |
| 4h EMA20 | 5.1606798e-06 | 判断短期趋势支撑 |
| 4h EMA50 | 5.0415874e-06 | 判断中期趋势支撑 |
| 1d EMA20 | 4.8146934e-06 | 判断日线趋势 |
| 1d EMA50 | 4.4594133e-06 | 判断日线趋势 |
| 4h RSI14 | 47.18 | 判断是否过热/过弱 |
| 4h ATR14 | 2.2857143e-07 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 4.8e-06 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 5.62e-06 | TP/压力参考 |
| 支撑位 | 4.8146934e-06 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `4.8146934e-06`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `4.8243228e-06 - 4.9746934e-06`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `4.6366509e-06`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `5.5919e-06`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `5.815576e-06`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-09T20:00+00:00 | 5.12e-06 | 5.17e-06 | 5.06e-06 | 5.12e-06 | $7.3M | 23409 |
| 2026-11-10T00:00+00:00 | 5.13e-06 | 5.17e-06 | 5.1e-06 | 5.16e-06 | $5.4M | 14623 |
| 2026-11-10T04:00+00:00 | 5.16e-06 | 5.37e-06 | 5.15e-06 | 5.35e-06 | $13.9M | 35133 |
| 2026-11-10T08:00+00:00 | 5.35e-06 | 5.38e-06 | 5.25e-06 | 5.31e-06 | $9.1M | 29209 |
| 2026-11-10T12:00+00:00 | 5.3e-06 | 5.62e-06 | 5.2e-06 | 5.26e-06 | $42.1M | 96794 |
| 2026-11-10T16:00+00:00 | 5.26e-06 | 5.37e-06 | 5.11e-06 | 5.26e-06 | $15.8M | 62598 |
| 2026-11-10T20:00+00:00 | 5.26e-06 | 5.39e-06 | 5.2e-06 | 5.38e-06 | $8.0M | 22429 |
| 2026-11-11T00:00+00:00 | 5.37e-06 | 5.52e-06 | 5.34e-06 | 5.38e-06 | $11.9M | 36208 |
| 2026-11-11T04:00+00:00 | 5.38e-06 | 5.43e-06 | 5.2e-06 | 5.26e-06 | $7.5M | 27206 |
| 2026-11-11T08:00+00:00 | 5.25e-06 | 5.27e-06 | 4.93e-06 | 4.99e-06 | $22.8M | 69472 |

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
    "symbol": "INITUSDT",
    "base_asset": "INIT",
    "price": 0.18982,
    "score": 39.45627210017235,
    "setup": "涨幅较远，只等深回调",
    "verdict": "只观察",
    "entry_low": 0.14084124999999997,
    "entry_high": 0.17051138790305398,
    "stop_loss": 0.08057556895152698,
    "take_profit_1": 0.393025,
    "take_profit_2": 0.40874600000000005,
    "risk_reward_1": 3.1604036051367403,
    "risk_reward_2": 3.3697357356414295,
    "pct_24h": -5.413,
    "pct_3d": 54.80345783722067,
    "pct_7d": 42.57172900706021,
    "quote_volume_24h": 48965347.397477,
    "trades_24h": 970441,
    "high_low_range_24h": 115.76446168132408,
    "rsi_1h": 37.919999999999995,
    "rsi_4h": 58.13703216549086,
    "ema20_4h": 0.19844084140434795,
    "ema50_4h": 0.1701710458114311,
    "ema20_1d": 0.16045171488665105,
    "ema50_1d": 0.1361530385773307,
    "atr_4h": 0.065305,
    "macd_hist_4h": 0.004521226901247906,
    "volume_ratio_24h": 8.799590765053729,
    "support_level": 0.1701710458114311,
    "recent_low_4h_18": 0.11779,
    "recent_high_4h_36": 0.395,
    "distance_to_support_pct": 11.546590722808482,
    "binance_trade_url": "https://www.binance.com/en/trade/INIT_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AINITUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=INIT",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=INIT",
    "invalidation": "跌破 0.080575569 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-05T12:00+00:00",
        "open": 0.13393,
        "high": 0.14095,
        "low": 0.1306,
        "close": 0.13428,
        "quote_volume": 857648.719827,
        "trades": 12098
      },
      {
        "open_time_utc": "2026-11-05T16:00+00:00",
        "open": 0.13423,
        "high": 0.1376,
        "low": 0.128,
        "close": 0.13009,
        "quote_volume": 464086.615812,
        "trades": 7257
      },
      {
        "open_time_utc": "2026-11-05T20:00+00:00",
        "open": 0.13013,
        "high": 0.13438,
        "low": 0.12964,
        "close": 0.13341,
        "quote_volume": 167236.124262,
        "trades": 4306
      },
      {
        "open_time_utc": "2026-11-06T00:00+00:00",
        "open": 0.13324,
        "high": 0.13713,
        "low": 0.13255,
        "close": 0.13505,
        "quote_volume": 167451.390531,
        "trades": 4333
      },
      {
        "open_time_utc": "2026-11-06T04:00+00:00",
        "open": 0.13475,
        "high": 0.13521,
        "low": 0.13162,
        "close": 0.13353,
        "quote_volume": 166565.993431,
        "trades": 3688
      },
      {
        "open_time_utc": "2026-11-06T08:00+00:00",
        "open": 0.13348,
        "high": 0.13939,
        "low": 0.13327,
        "close": 0.13714,
        "quote_volume": 216742.32733,
        "trades": 5867
      },
      {
        "open_time_utc": "2026-11-06T12:00+00:00",
        "open": 0.13706,
        "high": 0.1384,
        "low": 0.12616,
        "close": 0.1295,
        "quote_volume": 410411.417921,
        "trades": 5748
      },
      {
        "open_time_utc": "2026-11-06T16:00+00:00",
        "open": 0.12938,
        "high": 0.13312,
        "low": 0.12756,
        "close": 0.13191,
        "quote_volume": 255818.832594,
        "trades": 4101
      },
      {
        "open_time_utc": "2026-11-06T20:00+00:00",
        "open": 0.13187,
        "high": 0.1324,
        "low": 0.12893,
        "close": 0.1306,
        "quote_volume": 80208.725005,
        "trades": 1358
      },
      {
        "open_time_utc": "2026-11-07T00:00+00:00",
        "open": 0.1306,
        "high": 0.13148,
        "low": 0.12942,
        "close": 0.13068,
        "quote_volume": 41999.928263,
        "trades": 1068
      },
      {
        "open_time_utc": "2026-11-07T04:00+00:00",
        "open": 0.13066,
        "high": 0.13237,
        "low": 0.12797,
        "close": 0.12856,
        "quote_volume": 73078.606072,
        "trades": 1637
      },
      {
        "open_time_utc": "2026-11-07T08:00+00:00",
        "open": 0.12847,
        "high": 0.12856,
        "low": 0.12428,
        "close": 0.1256,
        "quote_volume": 141510.964982,
        "trades": 2707
      },
      {
        "open_time_utc": "2026-11-07T12:00+00:00",
        "open": 0.12572,
        "high": 0.12833,
        "low": 0.12389,
        "close": 0.12427,
        "quote_volume": 120177.546319,
        "trades": 2097
      },
      {
        "open_time_utc": "2026-11-07T16:00+00:00",
        "open": 0.12429,
        "high": 0.1252,
        "low": 0.12306,
        "close": 0.12344,
        "quote_volume": 72700.965281,
        "trades": 1359
      },
      {
        "open_time_utc": "2026-11-07T20:00+00:00",
        "open": 0.12335,
        "high": 0.12409,
        "low": 0.12164,
        "close": 0.12188,
        "quote_volume": 74490.847207,
        "trades": 1279
      },
      {
        "open_time_utc": "2026-11-08T00:00+00:00",
        "open": 0.12194,
        "high": 0.12287,
        "low": 0.11845,
        "close": 0.11927,
        "quote_volume": 117975.296064,
        "trades": 2755
      },
      {
        "open_time_utc": "2026-11-08T04:00+00:00",
        "open": 0.11927,
        "high": 0.12304,
        "low": 0.11752,
        "close": 0.12147,
        "quote_volume": 291038.802693,
        "trades": 8001
      },
      {
        "open_time_utc": "2026-11-08T08:00+00:00",
        "open": 0.12141,
        "high": 0.12778,
        "low": 0.12068,
        "close": 0.12437,
        "quote_volume": 254411.222282,
        "trades": 9139
      },
      {
        "open_time_utc": "2026-11-08T12:00+00:00",
        "open": 0.12448,
        "high": 0.12483,
        "low": 0.11937,
        "close": 0.1218,
        "quote_volume": 277052.472822,
        "trades": 10733
      },
      {
        "open_time_utc": "2026-11-08T16:00+00:00",
        "open": 0.12186,
        "high": 0.12445,
        "low": 0.12039,
        "close": 0.12165,
        "quote_volume": 155397.923268,
        "trades": 6359
      },
      {
        "open_time_utc": "2026-11-08T20:00+00:00",
        "open": 0.12165,
        "high": 0.12225,
        "low": 0.11779,
        "close": 0.12041,
        "quote_volume": 187298.134185,
        "trades": 6038
      },
      {
        "open_time_utc": "2026-11-09T00:00+00:00",
        "open": 0.12044,
        "high": 0.12698,
        "low": 0.1194,
        "close": 0.12177,
        "quote_volume": 220621.640985,
        "trades": 8025
      },
      {
        "open_time_utc": "2026-11-09T04:00+00:00",
        "open": 0.12159,
        "high": 0.13229,
        "low": 0.12024,
        "close": 0.12935,
        "quote_volume": 810597.167463,
        "trades": 19301
      },
      {
        "open_time_utc": "2026-11-09T08:00+00:00",
        "open": 0.12945,
        "high": 0.15,
        "low": 0.12508,
        "close": 0.12668,
        "quote_volume": 2340848.693459,
        "trades": 50638
      },
      {
        "open_time_utc": "2026-11-09T12:00+00:00",
        "open": 0.12676,
        "high": 0.13236,
        "low": 0.12081,
        "close": 0.13048,
        "quote_volume": 519396.439081,
        "trades": 10963
      },
      {
        "open_time_utc": "2026-11-09T16:00+00:00",
        "open": 0.13043,
        "high": 0.16991,
        "low": 0.12957,
        "close": 0.16944,
        "quote_volume": 2934504.528638,
        "trades": 58447
      },
      {
        "open_time_utc": "2026-11-09T20:00+00:00",
        "open": 0.16943,
        "high": 0.207,
        "low": 0.16831,
        "close": 0.19114,
        "quote_volume": 4809442.271246,
        "trades": 110098
      },
      {
        "open_time_utc": "2026-11-10T00:00+00:00",
        "open": 0.19113,
        "high": 0.21402,
        "low": 0.16503,
        "close": 0.1808,
        "quote_volume": 3658523.506059,
        "trades": 90698
      },
      {
        "open_time_utc": "2026-11-10T04:00+00:00",
        "open": 0.18078,
        "high": 0.23727,
        "low": 0.17923,
        "close": 0.22283,
        "quote_volume": 5178192.777729,
        "trades": 114461
      },
      {
        "open_time_utc": "2026-11-10T08:00+00:00",
        "open": 0.22283,
        "high": 0.23016,
        "low": 0.19154,
        "close": 0.19335,
        "quote_volume": 3518418.902062,
        "trades": 79066
      },
      {
        "open_time_utc": "2026-11-10T12:00+00:00",
        "open": 0.19316,
        "high": 0.33193,
        "low": 0.19156,
        "close": 0.273,
        "quote_volume": 11351668.544134,
        "trades": 204845
      },
      {
        "open_time_utc": "2026-11-10T16:00+00:00",
        "open": 0.2726,
        "high": 0.3221,
        "low": 0.26044,
        "close": 0.30608,
        "quote_volume": 6528525.089957,
        "trades": 125563
      },
      {
        "open_time_utc": "2026-11-10T20:00+00:00",
        "open": 0.30568,
        "high": 0.30632,
        "low": 0.23129,
        "close": 0.27484,
        "quote_volume": 4739271.377302,
        "trades": 118721
      },
      {
        "open_time_utc": "2026-11-11T00:00+00:00",
        "open": 0.27508,
        "high": 0.30077,
        "low": 0.23268,
        "close": 0.29114,
        "quote_volume": 4666865.80286,
        "trades": 108401
      },
      {
        "open_time_utc": "2026-11-11T04:00+00:00",
        "open": 0.29158,
        "high": 0.395,
        "low": 0.188,
        "close": 0.22054,
        "quote_volume": 13576628.118327,
        "trades": 253246
      },
      {
        "open_time_utc": "2026-11-11T08:00+00:00",
        "open": 0.22054,
        "high": 0.27356,
        "low": 0.18464,
        "close": 0.18982,
        "quote_volume": 8085125.684843,
        "trades": 159365
      }
    ],
    "risks": [
      "距离支撑偏远，不能追市价",
      "24h 振幅较大，回撤风险高",
      "成交量突增，可能是事件驱动",
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "24h 动量未确认",
      "Blocking data-quality issue detected; paper plan creation is not allowed."
    ],
    "data_quality_status": "DATA_ERROR",
    "data_quality_message": "BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PRICE_DIFF_ERROR] price diff 3.01% exceeds error threshold; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_ERROR",
        "provider_asset_id": "INITUSDT",
        "provider_symbol": "INITUSDT",
        "price_usd": 0.18982,
        "pct_24h": -5.413,
        "volume_24h": 48965347.397477,
        "last_updated": null,
        "fetched_at_utc": "2026-11-11T12:05:50+00:00",
        "price_diff_pct": 0.0,
        "pct_24h_diff": 0.0,
        "volume_note": "Binance USDT spot 24h quoteVolume.",
        "message": "[BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.",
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
              "symbol": "INITUSDT",
              "interval": "1h",
              "row_index": 146,
              "open_time": 1794319200000,
              "range_pct": 40.0784942606347
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "INITUSDT",
              "interval": "1h",
              "row_index": 163,
              "open_time": 1794380400000,
              "range_pct": 43.085106382978736
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "INITUSDT",
              "interval": "4h",
              "row_index": 114,
              "open_time": 1794312000000,
              "range_pct": 73.27730215076215
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "INITUSDT",
              "interval": "4h",
              "row_index": 118,
              "open_time": 1794369600000,
              "range_pct": 110.10638297872339
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "INITUSDT",
              "interval": "4h",
              "row_index": 119,
              "open_time": 1794384000000,
              "range_pct": 48.15857885615253
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "INITUSDT",
              "interval": "1d",
              "row_index": 166,
              "open_time": 1793145600000,
              "range_pct": 64.108926639944
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "INITUSDT",
              "interval": "1d",
              "row_index": 171,
              "open_time": 1793577600000,
              "range_pct": 44.309890936442265
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "INITUSDT",
              "interval": "1d",
              "row_index": 178,
              "open_time": 1794182400000,
              "range_pct": 73.36683417085426
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "INITUSDT",
              "interval": "1d",
              "row_index": 179,
              "open_time": 1794268800000,
              "range_pct": 101.133127310186
            }
          }
        ]
      },
      {
        "provider": "CoinGecko",
        "status": "DATA_ERROR",
        "provider_asset_id": "initia",
        "provider_symbol": "INIT",
        "price_usd": 0.184106,
        "pct_24h": -4.4928,
        "volume_24h": 112118243.0,
        "last_updated": "2026-11-11T12:04:54.000Z",
        "fetched_at_utc": "2026-11-11T12:05:50+00:00",
        "price_diff_pct": 3.0102202086186898,
        "pct_24h_diff": 0.9202000000000004,
        "volume_note": "CoinGecko total market volume; not the same venue scope as Binance quoteVolume.",
        "message": "[EXTERNAL_PRICE_DIFF_ERROR] price diff 3.01% exceeds error threshold",
        "blocking": true,
        "identity_status": "CONFIRMED",
        "issues": [
          {
            "provider": "CoinGecko",
            "code": "EXTERNAL_PRICE_DIFF_ERROR",
            "severity": "ERROR",
            "blocking": true,
            "message": "price diff 3.01% exceeds error threshold",
            "context": {
              "price_diff_pct": 3.0102202086186898
            }
          }
        ]
      },
      {
        "provider": "CoinMarketCap",
        "status": "DATA_SKIPPED",
        "provider_asset_id": null,
        "provider_symbol": "INIT",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-11-11T12:05:50+00:00",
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
          "symbol": "INITUSDT",
          "interval": "1h",
          "row_index": 146,
          "open_time": 1794319200000,
          "range_pct": 40.0784942606347
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "INITUSDT",
          "interval": "1h",
          "row_index": 163,
          "open_time": 1794380400000,
          "range_pct": 43.085106382978736
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "INITUSDT",
          "interval": "4h",
          "row_index": 114,
          "open_time": 1794312000000,
          "range_pct": 73.27730215076215
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "INITUSDT",
          "interval": "4h",
          "row_index": 118,
          "open_time": 1794369600000,
          "range_pct": 110.10638297872339
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "INITUSDT",
          "interval": "4h",
          "row_index": 119,
          "open_time": 1794384000000,
          "range_pct": 48.15857885615253
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "INITUSDT",
          "interval": "1d",
          "row_index": 166,
          "open_time": 1793145600000,
          "range_pct": 64.108926639944
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "INITUSDT",
          "interval": "1d",
          "row_index": 171,
          "open_time": 1793577600000,
          "range_pct": 44.309890936442265
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "INITUSDT",
          "interval": "1d",
          "row_index": 178,
          "open_time": 1794182400000,
          "range_pct": 73.36683417085426
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "INITUSDT",
          "interval": "1d",
          "row_index": 179,
          "open_time": 1794268800000,
          "range_pct": 101.133127310186
        }
      },
      {
        "provider": "CoinGecko",
        "code": "EXTERNAL_PRICE_DIFF_ERROR",
        "severity": "ERROR",
        "blocking": true,
        "message": "price diff 3.01% exceeds error threshold",
        "context": {
          "price_diff_pct": 3.0102202086186898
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
    "symbol": "AVAXUSDT",
    "base_asset": "AVAX",
    "price": 8.577,
    "score": 26.65143173896859,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 8.440339327040855,
    "entry_high": 8.602730999999999,
    "stop_loss": 7.6564049999999995,
    "take_profit_1": 10.251795490561278,
    "take_profit_2": 11.116925654081705,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 2.96,
    "pct_3d": 4.853300733496346,
    "pct_7d": -0.9698649116730129,
    "quote_volume_24h": 30208765.88245,
    "trades_24h": 300038,
    "high_low_range_24h": 8.267228557263252,
    "rsi_1h": 70.56962025316456,
    "rsi_4h": 60.14814814814816,
    "ema20_4h": 8.392480965104497,
    "ema50_4h": 8.423492342356143,
    "ema20_1d": 8.707054949084801,
    "ema50_1d": 9.018198278090754,
    "atr_4h": 0.29328571428571426,
    "macd_hist_4h": 0.029710701585327536,
    "volume_ratio_24h": 1.5522673808950134,
    "support_level": 8.423492342356143,
    "recent_low_4h_18": 7.773,
    "recent_high_4h_36": 9.014,
    "distance_to_support_pct": 1.8223754638200251,
    "binance_trade_url": "https://www.binance.com/en/trade/AVAX_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AAVAXUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=AVAX",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=AVAX",
    "invalidation": "跌破 7.656405 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-05T12:00+00:00",
        "open": 8.75,
        "high": 8.751,
        "low": 8.134,
        "close": 8.197,
        "quote_volume": 5331769.77792,
        "trades": 45481
      },
      {
        "open_time_utc": "2026-11-05T16:00+00:00",
        "open": 8.196,
        "high": 8.447,
        "low": 8.156,
        "close": 8.403,
        "quote_volume": 4240018.17458,
        "trades": 45123
      },
      {
        "open_time_utc": "2026-11-05T20:00+00:00",
        "open": 8.403,
        "high": 8.445,
        "low": 8.084,
        "close": 8.174,
        "quote_volume": 1973521.49972,
        "trades": 27631
      },
      {
        "open_time_utc": "2026-11-06T00:00+00:00",
        "open": 8.175,
        "high": 8.348,
        "low": 8.172,
        "close": 8.295,
        "quote_volume": 1823246.67546,
        "trades": 15159
      },
      {
        "open_time_utc": "2026-11-06T04:00+00:00",
        "open": 8.295,
        "high": 8.329,
        "low": 8.198,
        "close": 8.256,
        "quote_volume": 805405.07441,
        "trades": 11249
      },
      {
        "open_time_utc": "2026-11-06T08:00+00:00",
        "open": 8.254,
        "high": 8.411,
        "low": 8.24,
        "close": 8.389,
        "quote_volume": 1700652.93532,
        "trades": 14014
      },
      {
        "open_time_utc": "2026-11-06T12:00+00:00",
        "open": 8.39,
        "high": 8.476,
        "low": 8.288,
        "close": 8.414,
        "quote_volume": 2828644.246,
        "trades": 40270
      },
      {
        "open_time_utc": "2026-11-06T16:00+00:00",
        "open": 8.414,
        "high": 8.454,
        "low": 8.344,
        "close": 8.402,
        "quote_volume": 2002968.11625,
        "trades": 21703
      },
      {
        "open_time_utc": "2026-11-06T20:00+00:00",
        "open": 8.402,
        "high": 8.447,
        "low": 8.333,
        "close": 8.343,
        "quote_volume": 741928.14563,
        "trades": 11715
      },
      {
        "open_time_utc": "2026-11-07T00:00+00:00",
        "open": 8.343,
        "high": 8.358,
        "low": 8.259,
        "close": 8.307,
        "quote_volume": 526064.45132,
        "trades": 7495
      },
      {
        "open_time_utc": "2026-11-07T04:00+00:00",
        "open": 8.308,
        "high": 8.37,
        "low": 8.289,
        "close": 8.344,
        "quote_volume": 842602.24334,
        "trades": 7902
      },
      {
        "open_time_utc": "2026-11-07T08:00+00:00",
        "open": 8.343,
        "high": 8.359,
        "low": 8.263,
        "close": 8.274,
        "quote_volume": 860888.65241,
        "trades": 9923
      },
      {
        "open_time_utc": "2026-11-07T12:00+00:00",
        "open": 8.275,
        "high": 8.29,
        "low": 8.185,
        "close": 8.217,
        "quote_volume": 571551.3256,
        "trades": 9579
      },
      {
        "open_time_utc": "2026-11-07T16:00+00:00",
        "open": 8.217,
        "high": 8.271,
        "low": 8.18,
        "close": 8.205,
        "quote_volume": 1283539.12477,
        "trades": 9470
      },
      {
        "open_time_utc": "2026-11-07T20:00+00:00",
        "open": 8.204,
        "high": 8.238,
        "low": 8.134,
        "close": 8.233,
        "quote_volume": 506984.13613,
        "trades": 10631
      },
      {
        "open_time_utc": "2026-11-08T00:00+00:00",
        "open": 8.232,
        "high": 8.232,
        "low": 8.155,
        "close": 8.2,
        "quote_volume": 414998.9743,
        "trades": 6966
      },
      {
        "open_time_utc": "2026-11-08T04:00+00:00",
        "open": 8.201,
        "high": 8.213,
        "low": 8.16,
        "close": 8.198,
        "quote_volume": 760910.79642,
        "trades": 10304
      },
      {
        "open_time_utc": "2026-11-08T08:00+00:00",
        "open": 8.197,
        "high": 8.213,
        "low": 8.125,
        "close": 8.193,
        "quote_volume": 965676.39929,
        "trades": 14157
      },
      {
        "open_time_utc": "2026-11-08T12:00+00:00",
        "open": 8.194,
        "high": 8.255,
        "low": 8.146,
        "close": 8.248,
        "quote_volume": 842853.92016,
        "trades": 13784
      },
      {
        "open_time_utc": "2026-11-08T16:00+00:00",
        "open": 8.249,
        "high": 8.273,
        "low": 8.143,
        "close": 8.21,
        "quote_volume": 911372.32068,
        "trades": 12061
      },
      {
        "open_time_utc": "2026-11-08T20:00+00:00",
        "open": 8.21,
        "high": 8.224,
        "low": 7.773,
        "close": 7.936,
        "quote_volume": 4697154.91927,
        "trades": 59730
      },
      {
        "open_time_utc": "2026-11-09T00:00+00:00",
        "open": 7.936,
        "high": 8.108,
        "low": 7.893,
        "close": 8.029,
        "quote_volume": 1534091.97417,
        "trades": 27594
      },
      {
        "open_time_utc": "2026-11-09T04:00+00:00",
        "open": 8.029,
        "high": 8.056,
        "low": 7.814,
        "close": 7.839,
        "quote_volume": 1894551.09919,
        "trades": 34232
      },
      {
        "open_time_utc": "2026-11-09T08:00+00:00",
        "open": 7.839,
        "high": 8.092,
        "low": 7.837,
        "close": 8.034,
        "quote_volume": 1823291.15797,
        "trades": 24250
      },
      {
        "open_time_utc": "2026-11-09T12:00+00:00",
        "open": 8.034,
        "high": 9.003,
        "low": 8.034,
        "close": 8.997,
        "quote_volume": 33194147.09884,
        "trades": 179520
      },
      {
        "open_time_utc": "2026-11-09T16:00+00:00",
        "open": 8.997,
        "high": 9.014,
        "low": 8.487,
        "close": 8.563,
        "quote_volume": 8079570.83962,
        "trades": 62778
      },
      {
        "open_time_utc": "2026-11-09T20:00+00:00",
        "open": 8.562,
        "high": 8.759,
        "low": 8.546,
        "close": 8.656,
        "quote_volume": 7103177.96721,
        "trades": 64087
      },
      {
        "open_time_utc": "2026-11-10T00:00+00:00",
        "open": 8.656,
        "high": 8.747,
        "low": 8.566,
        "close": 8.57,
        "quote_volume": 5901273.1613,
        "trades": 51382
      },
      {
        "open_time_utc": "2026-11-10T04:00+00:00",
        "open": 8.57,
        "high": 8.621,
        "low": 8.451,
        "close": 8.464,
        "quote_volume": 4096418.42953,
        "trades": 34049
      },
      {
        "open_time_utc": "2026-11-10T08:00+00:00",
        "open": 8.465,
        "high": 8.499,
        "low": 8.26,
        "close": 8.313,
        "quote_volume": 5723687.99989,
        "trades": 55292
      },
      {
        "open_time_utc": "2026-11-10T12:00+00:00",
        "open": 8.314,
        "high": 8.459,
        "low": 8.068,
        "close": 8.211,
        "quote_volume": 9776599.45746,
        "trades": 98917
      },
      {
        "open_time_utc": "2026-11-10T16:00+00:00",
        "open": 8.21,
        "high": 8.334,
        "low": 8.144,
        "close": 8.259,
        "quote_volume": 5110339.16274,
        "trades": 44655
      },
      {
        "open_time_utc": "2026-11-10T20:00+00:00",
        "open": 8.26,
        "high": 8.407,
        "low": 8.233,
        "close": 8.376,
        "quote_volume": 3103440.74499,
        "trades": 25956
      },
      {
        "open_time_utc": "2026-11-11T00:00+00:00",
        "open": 8.376,
        "high": 8.55,
        "low": 8.376,
        "close": 8.445,
        "quote_volume": 3633850.5501,
        "trades": 44097
      },
      {
        "open_time_utc": "2026-11-11T04:00+00:00",
        "open": 8.445,
        "high": 8.592,
        "low": 8.401,
        "close": 8.584,
        "quote_volume": 3435196.04732,
        "trades": 36895
      },
      {
        "open_time_utc": "2026-11-11T08:00+00:00",
        "open": 8.585,
        "high": 8.735,
        "low": 8.545,
        "close": 8.577,
        "quote_volume": 5207076.6196,
        "trades": 50724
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
        "provider_asset_id": "AVAXUSDT",
        "provider_symbol": "AVAXUSDT",
        "price_usd": 8.577,
        "pct_24h": 2.96,
        "volume_24h": 30208765.88245,
        "last_updated": null,
        "fetched_at_utc": "2026-11-11T12:05:50+00:00",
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
        "provider_asset_id": "avalanche-2",
        "provider_symbol": "AVAX",
        "price_usd": 8.57,
        "pct_24h": 3.20817,
        "volume_24h": 326262529.0,
        "last_updated": "2026-11-11T12:04:54.000Z",
        "fetched_at_utc": "2026-11-11T12:05:50+00:00",
        "price_diff_pct": 0.08161361781508306,
        "pct_24h_diff": 0.24817,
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
        "provider_symbol": "AVAX",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-11-11T12:05:50+00:00",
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
    "price": 3.787,
    "score": 25.640414996611263,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 3.7869336508022444,
    "entry_high": 3.7983609999999994,
    "stop_loss": 3.39431,
    "take_profit_1": 4.589321976203365,
    "take_profit_2": 4.987659301604487,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 4.371,
    "pct_3d": 2.102992720409813,
    "pct_7d": -5.34866283429144,
    "quote_volume_24h": 106740916.3587,
    "trades_24h": 395842,
    "high_low_range_24h": 9.737827715355806,
    "rsi_1h": 68.88454011741685,
    "rsi_4h": 59.558011049723774,
    "ema20_4h": 3.652811474718787,
    "ema50_4h": 3.779374901000244,
    "ema20_1d": 4.0805962971543375,
    "ema50_1d": 4.139838672618166,
    "atr_4h": 0.13535714285714281,
    "macd_hist_4h": 0.025589206325490187,
    "volume_ratio_24h": 1.519652211108554,
    "support_level": 3.779374901000244,
    "recent_low_4h_18": 3.446,
    "recent_high_4h_36": 4.013,
    "distance_to_support_pct": 0.20175556009904838,
    "binance_trade_url": "https://www.binance.com/en/trade/NEAR_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ANEARUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=NEAR",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=NEAR",
    "invalidation": "跌破 3.39431 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-05T12:00+00:00",
        "open": 4.013,
        "high": 4.013,
        "low": 3.634,
        "close": 3.703,
        "quote_volume": 36126996.8957,
        "trades": 126157
      },
      {
        "open_time_utc": "2026-11-05T16:00+00:00",
        "open": 3.702,
        "high": 3.81,
        "low": 3.639,
        "close": 3.711,
        "quote_volume": 24581661.2728,
        "trades": 101377
      },
      {
        "open_time_utc": "2026-11-05T20:00+00:00",
        "open": 3.71,
        "high": 3.728,
        "low": 3.626,
        "close": 3.661,
        "quote_volume": 10709157.501,
        "trades": 55153
      },
      {
        "open_time_utc": "2026-11-06T00:00+00:00",
        "open": 3.66,
        "high": 3.779,
        "low": 3.66,
        "close": 3.69,
        "quote_volume": 9119296.2439,
        "trades": 49526
      },
      {
        "open_time_utc": "2026-11-06T04:00+00:00",
        "open": 3.689,
        "high": 3.714,
        "low": 3.635,
        "close": 3.696,
        "quote_volume": 6054884.2258,
        "trades": 29715
      },
      {
        "open_time_utc": "2026-11-06T08:00+00:00",
        "open": 3.696,
        "high": 3.759,
        "low": 3.692,
        "close": 3.737,
        "quote_volume": 11716040.8037,
        "trades": 39106
      },
      {
        "open_time_utc": "2026-11-06T12:00+00:00",
        "open": 3.737,
        "high": 3.827,
        "low": 3.684,
        "close": 3.76,
        "quote_volume": 22066057.7282,
        "trades": 83696
      },
      {
        "open_time_utc": "2026-11-06T16:00+00:00",
        "open": 3.759,
        "high": 3.795,
        "low": 3.704,
        "close": 3.737,
        "quote_volume": 7007618.5805,
        "trades": 40461
      },
      {
        "open_time_utc": "2026-11-06T20:00+00:00",
        "open": 3.737,
        "high": 3.765,
        "low": 3.693,
        "close": 3.714,
        "quote_volume": 5576141.408,
        "trades": 25149
      },
      {
        "open_time_utc": "2026-11-07T00:00+00:00",
        "open": 3.714,
        "high": 3.78,
        "low": 3.699,
        "close": 3.752,
        "quote_volume": 5810550.0861,
        "trades": 25321
      },
      {
        "open_time_utc": "2026-11-07T04:00+00:00",
        "open": 3.751,
        "high": 3.776,
        "low": 3.731,
        "close": 3.741,
        "quote_volume": 3728972.1375,
        "trades": 19387
      },
      {
        "open_time_utc": "2026-11-07T08:00+00:00",
        "open": 3.741,
        "high": 3.759,
        "low": 3.675,
        "close": 3.704,
        "quote_volume": 4655070.6389,
        "trades": 19192
      },
      {
        "open_time_utc": "2026-11-07T12:00+00:00",
        "open": 3.705,
        "high": 3.729,
        "low": 3.656,
        "close": 3.682,
        "quote_volume": 8069237.9703,
        "trades": 35265
      },
      {
        "open_time_utc": "2026-11-07T16:00+00:00",
        "open": 3.681,
        "high": 3.686,
        "low": 3.633,
        "close": 3.648,
        "quote_volume": 6337158.7078,
        "trades": 23558
      },
      {
        "open_time_utc": "2026-11-07T20:00+00:00",
        "open": 3.647,
        "high": 3.743,
        "low": 3.621,
        "close": 3.736,
        "quote_volume": 6359612.3808,
        "trades": 30751
      },
      {
        "open_time_utc": "2026-11-08T00:00+00:00",
        "open": 3.736,
        "high": 3.738,
        "low": 3.681,
        "close": 3.706,
        "quote_volume": 3277756.1004,
        "trades": 18578
      },
      {
        "open_time_utc": "2026-11-08T04:00+00:00",
        "open": 3.706,
        "high": 3.724,
        "low": 3.66,
        "close": 3.709,
        "quote_volume": 2388954.7047,
        "trades": 13786
      },
      {
        "open_time_utc": "2026-11-08T08:00+00:00",
        "open": 3.709,
        "high": 3.746,
        "low": 3.684,
        "close": 3.718,
        "quote_volume": 3696936.5551,
        "trades": 19741
      },
      {
        "open_time_utc": "2026-11-08T12:00+00:00",
        "open": 3.719,
        "high": 3.735,
        "low": 3.674,
        "close": 3.701,
        "quote_volume": 4142018.8882,
        "trades": 22477
      },
      {
        "open_time_utc": "2026-11-08T16:00+00:00",
        "open": 3.702,
        "high": 3.713,
        "low": 3.585,
        "close": 3.64,
        "quote_volume": 27858073.1942,
        "trades": 90545
      },
      {
        "open_time_utc": "2026-11-08T20:00+00:00",
        "open": 3.64,
        "high": 3.689,
        "low": 3.446,
        "close": 3.586,
        "quote_volume": 24027796.2602,
        "trades": 108695
      },
      {
        "open_time_utc": "2026-11-09T00:00+00:00",
        "open": 3.586,
        "high": 3.659,
        "low": 3.558,
        "close": 3.614,
        "quote_volume": 8257231.3571,
        "trades": 50506
      },
      {
        "open_time_utc": "2026-11-09T04:00+00:00",
        "open": 3.614,
        "high": 3.638,
        "low": 3.461,
        "close": 3.478,
        "quote_volume": 10426664.3956,
        "trades": 44137
      },
      {
        "open_time_utc": "2026-11-09T08:00+00:00",
        "open": 3.478,
        "high": 3.579,
        "low": 3.458,
        "close": 3.511,
        "quote_volume": 9945826.7444,
        "trades": 49832
      },
      {
        "open_time_utc": "2026-11-09T12:00+00:00",
        "open": 3.512,
        "high": 3.678,
        "low": 3.508,
        "close": 3.675,
        "quote_volume": 15952056.9704,
        "trades": 77212
      },
      {
        "open_time_utc": "2026-11-09T16:00+00:00",
        "open": 3.676,
        "high": 3.68,
        "low": 3.565,
        "close": 3.614,
        "quote_volume": 8878800.1286,
        "trades": 58686
      },
      {
        "open_time_utc": "2026-11-09T20:00+00:00",
        "open": 3.615,
        "high": 3.669,
        "low": 3.6,
        "close": 3.63,
        "quote_volume": 6941832.859,
        "trades": 47677
      },
      {
        "open_time_utc": "2026-11-10T00:00+00:00",
        "open": 3.63,
        "high": 3.653,
        "low": 3.549,
        "close": 3.599,
        "quote_volume": 8046991.7532,
        "trades": 37854
      },
      {
        "open_time_utc": "2026-11-10T04:00+00:00",
        "open": 3.599,
        "high": 3.657,
        "low": 3.591,
        "close": 3.638,
        "quote_volume": 6229508.9608,
        "trades": 32224
      },
      {
        "open_time_utc": "2026-11-10T08:00+00:00",
        "open": 3.637,
        "high": 3.646,
        "low": 3.559,
        "close": 3.611,
        "quote_volume": 7687853.8756,
        "trades": 38519
      },
      {
        "open_time_utc": "2026-11-10T12:00+00:00",
        "open": 3.612,
        "high": 3.765,
        "low": 3.498,
        "close": 3.561,
        "quote_volume": 33917002.1778,
        "trades": 125083
      },
      {
        "open_time_utc": "2026-11-10T16:00+00:00",
        "open": 3.561,
        "high": 3.618,
        "low": 3.471,
        "close": 3.577,
        "quote_volume": 21756300.2941,
        "trades": 79230
      },
      {
        "open_time_utc": "2026-11-10T20:00+00:00",
        "open": 3.578,
        "high": 3.612,
        "low": 3.53,
        "close": 3.587,
        "quote_volume": 6860248.6162,
        "trades": 33507
      },
      {
        "open_time_utc": "2026-11-11T00:00+00:00",
        "open": 3.586,
        "high": 3.724,
        "low": 3.584,
        "close": 3.69,
        "quote_volume": 14906475.5858,
        "trades": 51021
      },
      {
        "open_time_utc": "2026-11-11T04:00+00:00",
        "open": 3.69,
        "high": 3.698,
        "low": 3.577,
        "close": 3.629,
        "quote_volume": 7456950.5697,
        "trades": 34579
      },
      {
        "open_time_utc": "2026-11-11T08:00+00:00",
        "open": 3.63,
        "high": 3.792,
        "low": 3.563,
        "close": 3.787,
        "quote_volume": 16525851.7166,
        "trades": 61196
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
        "price_usd": 3.787,
        "pct_24h": 4.371,
        "volume_24h": 106740916.3587,
        "last_updated": null,
        "fetched_at_utc": "2026-11-11T12:05:50+00:00",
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
        "price_usd": 3.79,
        "pct_24h": 4.8223,
        "volume_24h": 683564697.0,
        "last_updated": "2026-11-11T12:04:54.000Z",
        "fetched_at_utc": "2026-11-11T12:05:50+00:00",
        "price_diff_pct": 0.07921837866385302,
        "pct_24h_diff": 0.4512999999999998,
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
        "fetched_at_utc": "2026-11-11T12:05:50+00:00",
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
    "symbol": "BTCUSDT",
    "base_asset": "BTC",
    "price": 73992.38,
    "score": 11.015615122286931,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 72872.72454000001,
    "entry_high": 73401.803,
    "stop_loss": 71636.36095,
    "take_profit_1": 79988.0699,
    "take_profit_2": 83187.592696,
    "risk_reward_1": 4.56445683138898,
    "risk_reward_2": 6.696188981775637,
    "pct_24h": -0.696,
    "pct_3d": -2.6159907059764675,
    "pct_7d": -5.499016577690352,
    "quote_volume_24h": 1410980334.4405494,
    "trades_24h": 4312885,
    "high_low_range_24h": 2.910256359134622,
    "rsi_1h": 52.86312764852903,
    "rsi_4h": 44.29453109559812,
    "ema20_4h": 74631.64059687385,
    "ema50_4h": 75867.19600892726,
    "ema20_1d": 77795.54388868858,
    "ema50_1d": 79111.63087491241,
    "atr_4h": 963.6185714285727,
    "macd_hist_4h": 6.27543918207266,
    "volume_ratio_24h": 1.2017345248913938,
    "support_level": 72727.27,
    "recent_low_4h_18": 72727.27,
    "recent_high_4h_36": 80390.02,
    "distance_to_support_pct": 1.7395263152322427,
    "binance_trade_url": "https://www.binance.com/en/trade/BTC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BTC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BTC",
    "invalidation": "跌破 71636.361 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-05T12:00+00:00",
        "open": 80390.01,
        "high": 80390.02,
        "low": 75568.0,
        "close": 76029.79,
        "quote_volume": 754754431.7134632,
        "trades": 1465420
      },
      {
        "open_time_utc": "2026-11-05T16:00+00:00",
        "open": 76029.78,
        "high": 77006.01,
        "low": 75641.97,
        "close": 76368.25,
        "quote_volume": 451935165.4630993,
        "trades": 1422239
      },
      {
        "open_time_utc": "2026-11-05T20:00+00:00",
        "open": 76368.26,
        "high": 76400.0,
        "low": 75208.42,
        "close": 76088.01,
        "quote_volume": 290795442.0747764,
        "trades": 860351
      },
      {
        "open_time_utc": "2026-11-06T00:00+00:00",
        "open": 76088.01,
        "high": 76416.24,
        "low": 75778.0,
        "close": 75912.71,
        "quote_volume": 184583653.033885,
        "trades": 720848
      },
      {
        "open_time_utc": "2026-11-06T04:00+00:00",
        "open": 75912.71,
        "high": 75920.01,
        "low": 75304.11,
        "close": 75615.55,
        "quote_volume": 213062105.6947241,
        "trades": 440489
      },
      {
        "open_time_utc": "2026-11-06T08:00+00:00",
        "open": 75615.55,
        "high": 76300.0,
        "low": 75483.76,
        "close": 76147.73,
        "quote_volume": 175965652.1384259,
        "trades": 468264
      },
      {
        "open_time_utc": "2026-11-06T12:00+00:00",
        "open": 76147.72,
        "high": 76378.0,
        "low": 74888.0,
        "close": 75866.01,
        "quote_volume": 377014079.965568,
        "trades": 1172264
      },
      {
        "open_time_utc": "2026-11-06T16:00+00:00",
        "open": 75866.01,
        "high": 76150.0,
        "low": 75410.0,
        "close": 75888.01,
        "quote_volume": 161348122.561627,
        "trades": 610209
      },
      {
        "open_time_utc": "2026-11-06T20:00+00:00",
        "open": 75888.0,
        "high": 76208.25,
        "low": 75732.0,
        "close": 75844.0,
        "quote_volume": 192323898.5135853,
        "trades": 211274
      },
      {
        "open_time_utc": "2026-11-07T00:00+00:00",
        "open": 75844.0,
        "high": 76102.52,
        "low": 75790.0,
        "close": 75893.66,
        "quote_volume": 84684872.0244465,
        "trades": 128846
      },
      {
        "open_time_utc": "2026-11-07T04:00+00:00",
        "open": 75893.66,
        "high": 76120.32,
        "low": 75847.3,
        "close": 76094.95,
        "quote_volume": 90387048.8352611,
        "trades": 105257
      },
      {
        "open_time_utc": "2026-11-07T08:00+00:00",
        "open": 76094.95,
        "high": 76249.99,
        "low": 75931.25,
        "close": 75984.5,
        "quote_volume": 56184015.0798346,
        "trades": 112729
      },
      {
        "open_time_utc": "2026-11-07T12:00+00:00",
        "open": 75984.51,
        "high": 76017.83,
        "low": 75600.82,
        "close": 75758.01,
        "quote_volume": 61585037.0320659,
        "trades": 123764
      },
      {
        "open_time_utc": "2026-11-07T16:00+00:00",
        "open": 75758.01,
        "high": 75891.52,
        "low": 75695.89,
        "close": 75805.19,
        "quote_volume": 32341623.302479,
        "trades": 88750
      },
      {
        "open_time_utc": "2026-11-07T20:00+00:00",
        "open": 75805.19,
        "high": 75924.0,
        "low": 75571.08,
        "close": 75867.59,
        "quote_volume": 70798887.4944412,
        "trades": 126823
      },
      {
        "open_time_utc": "2026-11-08T00:00+00:00",
        "open": 75867.58,
        "high": 75928.95,
        "low": 75655.76,
        "close": 75918.01,
        "quote_volume": 77749004.2904346,
        "trades": 97515
      },
      {
        "open_time_utc": "2026-11-08T04:00+00:00",
        "open": 75918.01,
        "high": 76000.01,
        "low": 75779.89,
        "close": 75975.64,
        "quote_volume": 80559450.7747375,
        "trades": 88605
      },
      {
        "open_time_utc": "2026-11-08T08:00+00:00",
        "open": 75975.64,
        "high": 76037.07,
        "low": 75803.75,
        "close": 75981.09,
        "quote_volume": 63629857.2586021,
        "trades": 94340
      },
      {
        "open_time_utc": "2026-11-08T12:00+00:00",
        "open": 75981.08,
        "high": 76200.0,
        "low": 75894.44,
        "close": 76073.74,
        "quote_volume": 48019923.6428821,
        "trades": 119312
      },
      {
        "open_time_utc": "2026-11-08T16:00+00:00",
        "open": 76073.75,
        "high": 76095.32,
        "low": 75668.0,
        "close": 75929.03,
        "quote_volume": 54931305.6765001,
        "trades": 124034
      },
      {
        "open_time_utc": "2026-11-08T20:00+00:00",
        "open": 75929.04,
        "high": 75943.13,
        "low": 73510.0,
        "close": 74851.44,
        "quote_volume": 386418289.7611732,
        "trades": 608835
      },
      {
        "open_time_utc": "2026-11-09T00:00+00:00",
        "open": 74851.44,
        "high": 75599.22,
        "low": 74485.6,
        "close": 74852.67,
        "quote_volume": 196437253.310983,
        "trades": 566117
      },
      {
        "open_time_utc": "2026-11-09T04:00+00:00",
        "open": 74852.68,
        "high": 75091.82,
        "low": 73772.03,
        "close": 73870.02,
        "quote_volume": 262638282.2344162,
        "trades": 498887
      },
      {
        "open_time_utc": "2026-11-09T08:00+00:00",
        "open": 73870.02,
        "high": 74818.26,
        "low": 73750.0,
        "close": 74372.01,
        "quote_volume": 233483962.4582451,
        "trades": 485372
      },
      {
        "open_time_utc": "2026-11-09T12:00+00:00",
        "open": 74372.0,
        "high": 75568.18,
        "low": 74356.01,
        "close": 75533.53,
        "quote_volume": 244713373.0312261,
        "trades": 524222
      },
      {
        "open_time_utc": "2026-11-09T16:00+00:00",
        "open": 75533.54,
        "high": 75545.71,
        "low": 74416.45,
        "close": 74878.01,
        "quote_volume": 134297446.7178645,
        "trades": 389414
      },
      {
        "open_time_utc": "2026-11-09T20:00+00:00",
        "open": 74878.01,
        "high": 75397.28,
        "low": 74675.88,
        "close": 75368.41,
        "quote_volume": 100050280.1179485,
        "trades": 231465
      },
      {
        "open_time_utc": "2026-11-10T00:00+00:00",
        "open": 75368.41,
        "high": 75442.01,
        "low": 74379.05,
        "close": 74562.23,
        "quote_volume": 137286177.9317963,
        "trades": 373991
      },
      {
        "open_time_utc": "2026-11-10T04:00+00:00",
        "open": 74562.23,
        "high": 74996.01,
        "low": 74543.62,
        "close": 74848.6,
        "quote_volume": 112794596.7971766,
        "trades": 339880
      },
      {
        "open_time_utc": "2026-11-10T08:00+00:00",
        "open": 74848.6,
        "high": 74890.01,
        "low": 74115.65,
        "close": 74420.01,
        "quote_volume": 152881701.1109175,
        "trades": 553183
      },
      {
        "open_time_utc": "2026-11-10T12:00+00:00",
        "open": 74420.02,
        "high": 74843.82,
        "low": 72866.0,
        "close": 73216.01,
        "quote_volume": 419873786.9936445,
        "trades": 1222994
      },
      {
        "open_time_utc": "2026-11-10T16:00+00:00",
        "open": 73216.01,
        "high": 73679.66,
        "low": 72727.27,
        "close": 73473.07,
        "quote_volume": 274305848.5826536,
        "trades": 968961
      },
      {
        "open_time_utc": "2026-11-10T20:00+00:00",
        "open": 73473.07,
        "high": 74055.71,
        "low": 73312.01,
        "close": 73796.06,
        "quote_volume": 120563249.4720192,
        "trades": 436702
      },
      {
        "open_time_utc": "2026-11-11T00:00+00:00",
        "open": 73796.06,
        "high": 74034.64,
        "low": 73209.12,
        "close": 73770.16,
        "quote_volume": 203594174.885549,
        "trades": 584910
      },
      {
        "open_time_utc": "2026-11-11T04:00+00:00",
        "open": 73770.16,
        "high": 74112.0,
        "low": 73478.0,
        "close": 74089.27,
        "quote_volume": 243855968.7896265,
        "trades": 548777
      },
      {
        "open_time_utc": "2026-11-11T08:00+00:00",
        "open": 74089.27,
        "high": 74179.64,
        "low": 73563.0,
        "close": 73992.38,
        "quote_volume": 148676461.1303246,
        "trades": 547303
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
        "price_usd": 73992.38,
        "pct_24h": -0.696,
        "volume_24h": 1410980334.4405494,
        "last_updated": null,
        "fetched_at_utc": "2026-11-11T12:05:50+00:00",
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
        "price_usd": 73910.0,
        "pct_24h": -0.53684,
        "volume_24h": 32872944800.0,
        "last_updated": "2026-11-11T12:04:54.000Z",
        "fetched_at_utc": "2026-11-11T12:05:50+00:00",
        "price_diff_pct": 0.1113357889015121,
        "pct_24h_diff": 0.15915999999999997,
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
        "fetched_at_utc": "2026-11-11T12:05:50+00:00",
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
    "symbol": "PEPEUSDT",
    "base_asset": "PEPE",
    "price": 4.99e-06,
    "score": 9.152527888243057,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 4.824322773885237e-06,
    "entry_high": 4.9746933871110145e-06,
    "stop_loss": 4.636650937640983e-06,
    "take_profit_1": 5.591900000000001e-06,
    "take_profit_2": 5.815576000000001e-06,
    "risk_reward_1": 2.6340996937571366,
    "risk_reward_2": 3.4850409981049646,
    "pct_24h": -5.849,
    "pct_3d": -0.20000000000001128,
    "pct_7d": 0.0,
    "quote_volume_24h": 108547626.72394721,
    "trades_24h": 315123,
    "high_low_range_24h": 13.995943204868166,
    "rsi_1h": 30.98591549295773,
    "rsi_4h": 47.18309859154929,
    "ema20_4h": 5.160679847330981e-06,
    "ema50_4h": 5.041587438225563e-06,
    "ema20_1d": 4.814693387111014e-06,
    "ema50_1d": 4.4594132564071084e-06,
    "atr_4h": 2.285714285714285e-07,
    "macd_hist_4h": -1.0072733265131594e-08,
    "volume_ratio_24h": 1.9626635284756206,
    "support_level": 4.814693387111014e-06,
    "recent_low_4h_18": 4.8e-06,
    "recent_high_4h_36": 5.62e-06,
    "distance_to_support_pct": 3.641075324926879,
    "binance_trade_url": "https://www.binance.com/en/trade/PEPE_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=PEPE",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=PEPE",
    "invalidation": "跌破 4.6366509e-06 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-05T12:00+00:00",
        "open": 4.96e-06,
        "high": 4.96e-06,
        "low": 4.63e-06,
        "close": 4.7e-06,
        "quote_volume": 23921876.75772711,
        "trades": 58223
      },
      {
        "open_time_utc": "2026-11-05T16:00+00:00",
        "open": 4.7e-06,
        "high": 4.86e-06,
        "low": 4.66e-06,
        "close": 4.83e-06,
        "quote_volume": 10632808.50361449,
        "trades": 36055
      },
      {
        "open_time_utc": "2026-11-05T20:00+00:00",
        "open": 4.83e-06,
        "high": 4.86e-06,
        "low": 4.71e-06,
        "close": 4.8e-06,
        "quote_volume": 6963178.1768126,
        "trades": 23973
      },
      {
        "open_time_utc": "2026-11-06T00:00+00:00",
        "open": 4.79e-06,
        "high": 4.93e-06,
        "low": 4.79e-06,
        "close": 4.9e-06,
        "quote_volume": 7192337.99555472,
        "trades": 24798
      },
      {
        "open_time_utc": "2026-11-06T04:00+00:00",
        "open": 4.89e-06,
        "high": 4.98e-06,
        "low": 4.87e-06,
        "close": 4.96e-06,
        "quote_volume": 5284363.58628802,
        "trades": 20911
      },
      {
        "open_time_utc": "2026-11-06T08:00+00:00",
        "open": 4.97e-06,
        "high": 5.15e-06,
        "low": 4.94e-06,
        "close": 5.07e-06,
        "quote_volume": 13903153.20990711,
        "trades": 46511
      },
      {
        "open_time_utc": "2026-11-06T12:00+00:00",
        "open": 5.08e-06,
        "high": 5.2e-06,
        "low": 5.01e-06,
        "close": 5.09e-06,
        "quote_volume": 19202945.17487175,
        "trades": 68172
      },
      {
        "open_time_utc": "2026-11-06T16:00+00:00",
        "open": 5.09e-06,
        "high": 5.15e-06,
        "low": 5.01e-06,
        "close": 5.07e-06,
        "quote_volume": 5879066.82919547,
        "trades": 29378
      },
      {
        "open_time_utc": "2026-11-06T20:00+00:00",
        "open": 5.07e-06,
        "high": 5.1e-06,
        "low": 4.94e-06,
        "close": 4.99e-06,
        "quote_volume": 5908655.89931395,
        "trades": 16052
      },
      {
        "open_time_utc": "2026-11-07T00:00+00:00",
        "open": 4.99e-06,
        "high": 5.05e-06,
        "low": 4.95e-06,
        "close": 4.97e-06,
        "quote_volume": 3150207.30183779,
        "trades": 10197
      },
      {
        "open_time_utc": "2026-11-07T04:00+00:00",
        "open": 4.97e-06,
        "high": 5e-06,
        "low": 4.88e-06,
        "close": 4.94e-06,
        "quote_volume": 3875026.04667023,
        "trades": 10038
      },
      {
        "open_time_utc": "2026-11-07T08:00+00:00",
        "open": 4.95e-06,
        "high": 5e-06,
        "low": 4.9e-06,
        "close": 4.9e-06,
        "quote_volume": 2986928.66924307,
        "trades": 9609
      },
      {
        "open_time_utc": "2026-11-07T12:00+00:00",
        "open": 4.91e-06,
        "high": 4.98e-06,
        "low": 4.86e-06,
        "close": 4.88e-06,
        "quote_volume": 3385970.04365576,
        "trades": 14226
      },
      {
        "open_time_utc": "2026-11-07T16:00+00:00",
        "open": 4.89e-06,
        "high": 4.91e-06,
        "low": 4.85e-06,
        "close": 4.88e-06,
        "quote_volume": 2137478.10731502,
        "trades": 9551
      },
      {
        "open_time_utc": "2026-11-07T20:00+00:00",
        "open": 4.88e-06,
        "high": 4.88e-06,
        "low": 4.81e-06,
        "close": 4.87e-06,
        "quote_volume": 2182806.38268165,
        "trades": 7987
      },
      {
        "open_time_utc": "2026-11-08T00:00+00:00",
        "open": 4.87e-06,
        "high": 4.89e-06,
        "low": 4.78e-06,
        "close": 4.88e-06,
        "quote_volume": 2805769.53859547,
        "trades": 12024
      },
      {
        "open_time_utc": "2026-11-08T04:00+00:00",
        "open": 4.89e-06,
        "high": 4.94e-06,
        "low": 4.86e-06,
        "close": 4.92e-06,
        "quote_volume": 2733420.8728515,
        "trades": 12196
      },
      {
        "open_time_utc": "2026-11-08T08:00+00:00",
        "open": 4.91e-06,
        "high": 5.01e-06,
        "low": 4.85e-06,
        "close": 4.99e-06,
        "quote_volume": 5279433.26041115,
        "trades": 21064
      },
      {
        "open_time_utc": "2026-11-08T12:00+00:00",
        "open": 5e-06,
        "high": 5.13e-06,
        "low": 4.97e-06,
        "close": 5.07e-06,
        "quote_volume": 9793741.98490618,
        "trades": 37180
      },
      {
        "open_time_utc": "2026-11-08T16:00+00:00",
        "open": 5.07e-06,
        "high": 5.11e-06,
        "low": 4.98e-06,
        "close": 5.08e-06,
        "quote_volume": 7258837.12311502,
        "trades": 29583
      },
      {
        "open_time_utc": "2026-11-08T20:00+00:00",
        "open": 5.07e-06,
        "high": 5.12e-06,
        "low": 4.8e-06,
        "close": 4.96e-06,
        "quote_volume": 18517763.88722424,
        "trades": 69335
      },
      {
        "open_time_utc": "2026-11-09T00:00+00:00",
        "open": 4.95e-06,
        "high": 5.19e-06,
        "low": 4.93e-06,
        "close": 5.07e-06,
        "quote_volume": 12008624.10757873,
        "trades": 48417
      },
      {
        "open_time_utc": "2026-11-09T04:00+00:00",
        "open": 5.07e-06,
        "high": 5.1e-06,
        "low": 4.94e-06,
        "close": 5e-06,
        "quote_volume": 10489511.47754471,
        "trades": 31077
      },
      {
        "open_time_utc": "2026-11-09T08:00+00:00",
        "open": 5.01e-06,
        "high": 5.24e-06,
        "low": 4.98e-06,
        "close": 5.02e-06,
        "quote_volume": 15094594.7535038,
        "trades": 49396
      },
      {
        "open_time_utc": "2026-11-09T12:00+00:00",
        "open": 5.03e-06,
        "high": 5.35e-06,
        "low": 5.02e-06,
        "close": 5.32e-06,
        "quote_volume": 19716255.98826846,
        "trades": 53740
      },
      {
        "open_time_utc": "2026-11-09T16:00+00:00",
        "open": 5.32e-06,
        "high": 5.4e-06,
        "low": 5.1e-06,
        "close": 5.13e-06,
        "quote_volume": 12184162.64426942,
        "trades": 40538
      },
      {
        "open_time_utc": "2026-11-09T20:00+00:00",
        "open": 5.12e-06,
        "high": 5.17e-06,
        "low": 5.06e-06,
        "close": 5.12e-06,
        "quote_volume": 7260820.34889204,
        "trades": 23409
      },
      {
        "open_time_utc": "2026-11-10T00:00+00:00",
        "open": 5.13e-06,
        "high": 5.17e-06,
        "low": 5.1e-06,
        "close": 5.16e-06,
        "quote_volume": 5378085.77730887,
        "trades": 14623
      },
      {
        "open_time_utc": "2026-11-10T04:00+00:00",
        "open": 5.16e-06,
        "high": 5.37e-06,
        "low": 5.15e-06,
        "close": 5.35e-06,
        "quote_volume": 13930953.15204962,
        "trades": 35133
      },
      {
        "open_time_utc": "2026-11-10T08:00+00:00",
        "open": 5.35e-06,
        "high": 5.38e-06,
        "low": 5.25e-06,
        "close": 5.31e-06,
        "quote_volume": 9084458.84000022,
        "trades": 29209
      },
      {
        "open_time_utc": "2026-11-10T12:00+00:00",
        "open": 5.3e-06,
        "high": 5.62e-06,
        "low": 5.2e-06,
        "close": 5.26e-06,
        "quote_volume": 42114043.17344567,
        "trades": 96794
      },
      {
        "open_time_utc": "2026-11-10T16:00+00:00",
        "open": 5.26e-06,
        "high": 5.37e-06,
        "low": 5.11e-06,
        "close": 5.26e-06,
        "quote_volume": 15819713.73134591,
        "trades": 62598
      },
      {
        "open_time_utc": "2026-11-10T20:00+00:00",
        "open": 5.26e-06,
        "high": 5.39e-06,
        "low": 5.2e-06,
        "close": 5.38e-06,
        "quote_volume": 8036658.67079342,
        "trades": 22429
      },
      {
        "open_time_utc": "2026-11-11T00:00+00:00",
        "open": 5.37e-06,
        "high": 5.52e-06,
        "low": 5.34e-06,
        "close": 5.38e-06,
        "quote_volume": 11921687.2895046,
        "trades": 36208
      },
      {
        "open_time_utc": "2026-11-11T04:00+00:00",
        "open": 5.38e-06,
        "high": 5.43e-06,
        "low": 5.2e-06,
        "close": 5.26e-06,
        "quote_volume": 7456889.47660232,
        "trades": 27206
      },
      {
        "open_time_utc": "2026-11-11T08:00+00:00",
        "open": 5.25e-06,
        "high": 5.27e-06,
        "low": 4.93e-06,
        "close": 4.99e-06,
        "quote_volume": 22843161.7350742,
        "trades": 69472
      }
    ],
    "risks": [
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "24h 动量未确认",
      "7d 趋势未确认",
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
        "price_usd": 4.99e-06,
        "pct_24h": -5.849,
        "volume_24h": 108547626.72394721,
        "last_updated": null,
        "fetched_at_utc": "2026-11-11T12:05:50+00:00",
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
        "price_usd": 4.99e-06,
        "pct_24h": -5.62827,
        "volume_24h": 789915007.0,
        "last_updated": "2026-11-11T12:04:54.000Z",
        "fetched_at_utc": "2026-11-11T12:05:50+00:00",
        "price_diff_pct": 0.0,
        "pct_24h_diff": 0.22073000000000054,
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
        "fetched_at_utc": "2026-11-11T12:05:50+00:00",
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
  }
]
```
