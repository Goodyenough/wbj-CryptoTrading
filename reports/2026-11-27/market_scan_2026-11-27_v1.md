---
created: 2026-11-27 20:06:16 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: aa5a498aaaf4
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-11-27 20:06:16 CST
- Run ID：`20261127_120502_76471c3a`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：aa5a498aaaf4
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-11-27T12:05:16.517000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-2.27395444153935; ETH 7d=-3.8393690392188096.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- NEARUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=binancecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `NEAR` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 3.0454 - 3.1106 | 2.6733 | 3.8875 | 4.2923 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 2 | `SOL` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 71.8741 - 72.8031 | 64.8524 | 87.3110 | 94.7971 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 3 | `XRP` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 0.95164 - 0.96419 | 0.87557 | 1.1226 | 1.2050 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 4 | `BTC` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 61,586.34 - 61,847.56 | 56,440.87 | 72,269.09 | 77,545.16 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 5 | `ZEC` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 744.25 - 758.40 | 652.68 | 948.60 | 1,047.25 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `NEAR` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.32% | 0.17 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `SOL` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.10% | 0.01 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `XRP` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.14% | 0.06 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `BTC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.07% | 0.02 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `ZEC` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 0.23% | 0.04 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. NEAR `NEARUSDT`

![NEARUSDT evidence chart](charts/aa5a498aaaf4_NEARUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +0.32%，7d +5.69%，4h RSI 70.72，24h 成交额 $54.7M。
- 交易失效条件：跌破 2.67329 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/NEAR_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ANEARUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=NEAR)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=NEAR)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | NEARUSDT | 3.1200 | +0.32% | $54.7M | 0.00% | 0.00 pts | 2026-11-27T12:05:54+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | near | 3.1100 | +0.49% | $497.7M | 0.32% | 0.17 pts | 2026-11-27T12:04:55.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-27T12:05:54+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 3.1200 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +0.32% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +5.69% | 判断短线趋势是否延续 |
| 4h EMA20 | 3.0167 | 判断短期趋势支撑 |
| 4h EMA50 | 3.0393 | 判断中期趋势支撑 |
| 1d EMA20 | 3.2885 | 判断日线趋势 |
| 1d EMA50 | 3.6608 | 判断日线趋势 |
| 4h RSI14 | 70.72 | 判断是否过热/过弱 |
| 4h ATR14 | 0.10186 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 2.7140 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 3.2800 | TP/压力参考 |
| 支撑位 | 3.0393 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `3.0393`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `3.0454 - 3.1106`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `2.6733`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `3.8875`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `4.2923`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-25T20:00+00:00 | 2.9200 | 3.0550 | 2.9170 | 3.0550 | $20.8M | 82555 |
| 2026-11-26T00:00+00:00 | 3.0540 | 3.1380 | 3.0410 | 3.0520 | $13.8M | 48621 |
| 2026-11-26T04:00+00:00 | 3.0520 | 3.0940 | 3.0390 | 3.0530 | $13.9M | 56391 |
| 2026-11-26T08:00+00:00 | 3.0540 | 3.0930 | 3.0340 | 3.0720 | $10.8M | 26574 |
| 2026-11-26T12:00+00:00 | 3.0710 | 3.1160 | 2.9620 | 3.0640 | $18.0M | 63397 |
| 2026-11-26T16:00+00:00 | 3.0630 | 3.1130 | 3.0350 | 3.0810 | $11.9M | 53721 |
| 2026-11-26T20:00+00:00 | 3.0800 | 3.1090 | 3.0290 | 3.0500 | $4.2M | 24644 |
| 2026-11-27T00:00+00:00 | 3.0510 | 3.1660 | 3.0480 | 3.1060 | $7.7M | 44198 |
| 2026-11-27T04:00+00:00 | 3.1060 | 3.1410 | 3.0750 | 3.0850 | $5.9M | 28877 |
| 2026-11-27T08:00+00:00 | 3.0850 | 3.1460 | 3.0840 | 3.1200 | $7.5M | 34282 |

### 2. SOL `SOLUSDT`

![SOLUSDT evidence chart](charts/aa5a498aaaf4_SOLUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +2.84%，7d +2.87%，4h RSI 72.37，24h 成交额 $139.7M。
- 交易失效条件：跌破 64.8524 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/SOL_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ASOLUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=SOL)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=SOL)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | SOLUSDT | 73.1600 | +2.84% | $139.7M | 0.00% | 0.00 pts | 2026-11-27T12:05:54+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | solana | 73.0900 | +2.83% | $2.18B | 0.10% | 0.01 pts | 2026-11-27T12:04:55.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-27T12:05:54+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 73.1600 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +2.84% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +2.87% | 判断短线趋势是否延续 |
| 4h EMA20 | 71.1654 | 判断短期趋势支撑 |
| 4h EMA50 | 71.7306 | 判断中期趋势支撑 |
| 1d EMA20 | 76.5658 | 判断日线趋势 |
| 1d EMA50 | 86.9335 | 判断日线趋势 |
| 4h RSI14 | 72.37 | 判断是否过热/过弱 |
| 4h ATR14 | 1.5321 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 65.8400 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 78.4800 | TP/压力参考 |
| 支撑位 | 71.7306 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `71.7306`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `71.8741 - 72.8031`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `64.8524`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `87.3110`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `94.7971`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-25T20:00+00:00 | 70.3300 | 70.9700 | 70.1000 | 70.4700 | $25.5M | 74644 |
| 2026-11-26T00:00+00:00 | 70.4700 | 71.9500 | 70.4100 | 71.0300 | $31.7M | 90416 |
| 2026-11-26T04:00+00:00 | 71.0400 | 71.4000 | 70.5400 | 70.8400 | $15.5M | 49623 |
| 2026-11-26T08:00+00:00 | 70.8500 | 71.3400 | 70.4500 | 70.8800 | $15.2M | 46413 |
| 2026-11-26T12:00+00:00 | 70.8700 | 71.5900 | 69.7100 | 71.0600 | $32.8M | 95597 |
| 2026-11-26T16:00+00:00 | 71.0500 | 71.5900 | 70.5400 | 71.2800 | $12.6M | 60012 |
| 2026-11-26T20:00+00:00 | 71.2800 | 71.8400 | 70.8400 | 71.0300 | $10.5M | 43773 |
| 2026-11-27T00:00+00:00 | 71.0300 | 73.2100 | 70.9200 | 72.7500 | $33.2M | 85429 |
| 2026-11-27T04:00+00:00 | 72.7400 | 73.5100 | 72.5100 | 73.2900 | $23.1M | 61389 |
| 2026-11-27T08:00+00:00 | 73.2900 | 73.9300 | 72.8900 | 73.1600 | $28.0M | 62221 |

### 3. XRP `XRPUSDT`

![XRPUSDT evidence chart](charts/aa5a498aaaf4_XRPUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +2.02%，7d +3.27%，4h RSI 70.07，24h 成交额 $83.0M。
- 交易失效条件：跌破 0.8755665 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | XRPUSDT | 0.97610 | +2.02% | $83.0M | 0.00% | 0.00 pts | 2026-11-27T12:05:54+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ripple | 0.97476 | +2.08% | $1.45B | 0.14% | 0.06 pts | 2026-11-27T12:04:55.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-27T12:05:54+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.97610 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +2.02% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +3.27% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.94750 | 判断短期趋势支撑 |
| 4h EMA50 | 0.94974 | 判断中期趋势支撑 |
| 1d EMA20 | 1.0050 | 判断日线趋势 |
| 1d EMA50 | 1.1335 | 判断日线趋势 |
| 4h RSI14 | 70.07 | 判断是否过热/过弱 |
| 4h ATR14 | 0.02064 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.88890 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1.0260 | TP/压力参考 |
| 支撑位 | 0.94974 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.94974`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.95164 - 0.96419`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.87557`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1.1226`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1.2050`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-25T20:00+00:00 | 0.93920 | 0.94890 | 0.93250 | 0.93790 | $15.0M | 58823 |
| 2026-11-26T00:00+00:00 | 0.93780 | 0.96090 | 0.93650 | 0.95760 | $21.0M | 72235 |
| 2026-11-26T04:00+00:00 | 0.95760 | 0.96380 | 0.94910 | 0.95320 | $12.8M | 53378 |
| 2026-11-26T08:00+00:00 | 0.95320 | 0.96000 | 0.94760 | 0.95240 | $8.0M | 46710 |
| 2026-11-26T12:00+00:00 | 0.95230 | 0.95650 | 0.93380 | 0.94770 | $17.7M | 82122 |
| 2026-11-26T16:00+00:00 | 0.94780 | 0.95780 | 0.94620 | 0.95290 | $7.1M | 45757 |
| 2026-11-26T20:00+00:00 | 0.95290 | 0.95590 | 0.94170 | 0.94380 | $9.4M | 41553 |
| 2026-11-27T00:00+00:00 | 0.94390 | 0.96710 | 0.94200 | 0.96160 | $16.5M | 66427 |
| 2026-11-27T04:00+00:00 | 0.96150 | 0.98120 | 0.95790 | 0.97860 | $16.5M | 56687 |
| 2026-11-27T08:00+00:00 | 0.97850 | 0.98740 | 0.97350 | 0.97610 | $15.9M | 61196 |

### 4. BTC `BTCUSDT`

![BTCUSDT evidence chart](charts/aa5a498aaaf4_BTCUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +1.32%，7d +0.16%，4h RSI 70.72，24h 成交额 $957.7M。
- 交易失效条件：跌破 56440.874 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/BTC_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=BTC)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=BTC)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | BTCUSDT | 61,662.57 | +1.32% | $957.7M | 0.00% | 0.00 pts | 2026-11-27T12:05:54+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | bitcoin | 61,620.00 | +1.35% | $23.37B | 0.07% | 0.02 pts | 2026-11-27T12:04:55.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-27T12:05:54+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 61,662.57 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +1.32% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +0.16% | 判断短线趋势是否延续 |
| 4h EMA20 | 60,643.46 | 判断短期趋势支撑 |
| 4h EMA50 | 61,463.41 | 判断中期趋势支撑 |
| 1d EMA20 | 65,455.58 | 判断日线趋势 |
| 1d EMA50 | 71,556.64 | 判断日线趋势 |
| 4h RSI14 | 70.72 | 判断是否过热/过弱 |
| 4h ATR14 | 1,017.61 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 57,300.38 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 64,603.12 | TP/压力参考 |
| 支撑位 | 61,463.41 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `61,463.41`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `61,586.34 - 61,847.56`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `56,440.87`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `72,269.09`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `77,545.16`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-25T20:00+00:00 | 59,879.23 | 60,568.01 | 59,795.23 | 60,458.01 | $165.7M | 487605 |
| 2026-11-26T00:00+00:00 | 60,458.00 | 61,622.38 | 60,377.37 | 60,779.98 | $248.4M | 1036362 |
| 2026-11-26T04:00+00:00 | 60,779.98 | 61,126.33 | 60,380.01 | 60,521.78 | $234.8M | 666939 |
| 2026-11-26T08:00+00:00 | 60,521.78 | 61,070.01 | 60,466.00 | 60,714.01 | $167.0M | 723599 |
| 2026-11-26T12:00+00:00 | 60,714.00 | 60,989.07 | 59,915.00 | 60,618.79 | $161.5M | 846153 |
| 2026-11-26T16:00+00:00 | 60,618.80 | 60,860.35 | 60,348.04 | 60,718.59 | $124.3M | 589421 |
| 2026-11-26T20:00+00:00 | 60,718.59 | 61,006.00 | 60,390.65 | 60,577.18 | $65.1M | 307303 |
| 2026-11-27T00:00+00:00 | 60,577.18 | 61,881.03 | 60,472.00 | 61,411.00 | $226.7M | 1042591 |
| 2026-11-27T04:00+00:00 | 61,411.00 | 62,025.00 | 61,336.73 | 61,673.45 | $182.2M | 765586 |
| 2026-11-27T08:00+00:00 | 61,672.09 | 62,248.91 | 61,415.65 | 61,662.57 | $200.9M | 541980 |

### 5. ZEC `ZECUSDT`

![ZECUSDT evidence chart](charts/aa5a498aaaf4_ZECUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +3.18%，7d -6.66%，4h RSI 53.46，24h 成交额 $210.4M。
- 交易失效条件：跌破 652.6807 或 4h 收盘重新失守关键支撑。
- 主要风险：日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；7d 趋势未确认；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/ZEC_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=ZEC)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=ZEC)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | ZECUSDT | 756.13 | +3.18% | $210.4M | 0.00% | 0.00 pts | 2026-11-27T12:05:54+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_OK | CONFIRMED | no | zcash | 754.39 | +3.22% | $1.02B | 0.23% | 0.04 pts | 2026-11-27T12:05:55.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-27T12:05:54+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 756.13 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +3.18% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -6.66% | 判断短线趋势是否延续 |
| 4h EMA20 | 742.76 | 判断短期趋势支撑 |
| 4h EMA50 | 787.93 | 判断中期趋势支撑 |
| 1d EMA20 | 897.37 | 判断日线趋势 |
| 1d EMA50 | 1,033.61 | 判断日线趋势 |
| 4h RSI14 | 53.46 | 判断是否过热/过弱 |
| 4h ATR14 | 39.6893 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 662.62 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 903.48 | TP/压力参考 |
| 支撑位 | 742.76 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `742.76`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `744.25 - 758.40`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `652.68`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `948.60`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1,047.25`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-25T20:00+00:00 | 750.13 | 775.88 | 750.13 | 771.41 | $30.0M | 191137 |
| 2026-11-26T00:00+00:00 | 771.30 | 789.00 | 764.83 | 767.85 | $30.5M | 135453 |
| 2026-11-26T04:00+00:00 | 767.86 | 772.78 | 745.21 | 745.64 | $25.0M | 147413 |
| 2026-11-26T08:00+00:00 | 745.64 | 756.13 | 726.17 | 726.57 | $25.1M | 76821 |
| 2026-11-26T12:00+00:00 | 726.55 | 734.54 | 662.62 | 701.56 | $59.4M | 180714 |
| 2026-11-26T16:00+00:00 | 701.67 | 719.40 | 691.46 | 717.48 | $25.3M | 120305 |
| 2026-11-26T20:00+00:00 | 717.47 | 723.63 | 676.98 | 682.52 | $20.7M | 100262 |
| 2026-11-27T00:00+00:00 | 682.57 | 757.69 | 681.71 | 757.03 | $45.9M | 168894 |
| 2026-11-27T04:00+00:00 | 757.03 | 766.14 | 737.65 | 742.41 | $31.5M | 156276 |
| 2026-11-27T08:00+00:00 | 742.40 | 761.50 | 741.69 | 756.13 | $28.2M | 134870 |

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
    "symbol": "NEARUSDT",
    "base_asset": "NEAR",
    "price": 3.12,
    "score": 27.882362902333014,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 3.0454237196282223,
    "entry_high": 3.110645029569084,
    "stop_loss": 2.6732899999999997,
    "take_profit_1": 3.88752312379596,
    "take_profit_2": 4.292267498394613,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 0.322,
    "pct_3d": 7.32714138286894,
    "pct_7d": 5.691056910569103,
    "quote_volume_24h": 54693494.7865,
    "trades_24h": 248331,
    "high_low_range_24h": 6.887238352464542,
    "rsi_1h": 56.80933852140079,
    "rsi_4h": 70.71999999999997,
    "ema20_4h": 3.016663155249399,
    "ema50_4h": 3.039345029569084,
    "ema20_1d": 3.2884587615413055,
    "ema50_1d": 3.660776220368374,
    "atr_4h": 0.10185714285714287,
    "macd_hist_4h": 0.021692878980558314,
    "volume_ratio_24h": 0.5986393490415562,
    "support_level": 3.039345029569084,
    "recent_low_4h_18": 2.714,
    "recent_high_4h_36": 3.28,
    "distance_to_support_pct": 2.653695768208042,
    "binance_trade_url": "https://www.binance.com/en/trade/NEAR_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ANEARUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=NEAR",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=NEAR",
    "invalidation": "跌破 2.67329 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
        "provider_asset_id": "NEARUSDT",
        "provider_symbol": "NEARUSDT",
        "price_usd": 3.12,
        "pct_24h": 0.322,
        "volume_24h": 54693494.7865,
        "last_updated": null,
        "fetched_at_utc": "2026-11-27T12:05:54+00:00",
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
        "price_usd": 3.11,
        "pct_24h": 0.49389,
        "volume_24h": 497717144.0,
        "last_updated": "2026-11-27T12:04:55.000Z",
        "fetched_at_utc": "2026-11-27T12:05:54+00:00",
        "price_diff_pct": 0.3205128205128279,
        "pct_24h_diff": 0.17189,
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
        "fetched_at_utc": "2026-11-27T12:05:54+00:00",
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
    "symbol": "SOLUSDT",
    "base_asset": "SOL",
    "price": 73.16,
    "score": 27.804320608118708,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 71.8740642070285,
    "entry_high": 72.80310300102644,
    "stop_loss": 64.8524,
    "take_profit_1": 87.31095081208238,
    "take_profit_2": 94.79713441610984,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 2.84,
    "pct_3d": 3.39174674957603,
    "pct_7d": 2.868391451068608,
    "quote_volume_24h": 139724483.87583,
    "trades_24h": 407007,
    "high_low_range_24h": 6.0536508391909605,
    "rsi_1h": 70.21276595744688,
    "rsi_4h": 72.36533957845424,
    "ema20_4h": 71.16542615556382,
    "ema50_4h": 71.73060300102644,
    "ema20_1d": 76.56580071249593,
    "ema50_1d": 86.93354413972287,
    "atr_4h": 1.5321428571428573,
    "macd_hist_4h": 0.4356611565106367,
    "volume_ratio_24h": 0.6142202541466802,
    "support_level": 71.73060300102644,
    "recent_low_4h_18": 65.84,
    "recent_high_4h_36": 78.48,
    "distance_to_support_pct": 1.9927296567590513,
    "binance_trade_url": "https://www.binance.com/en/trade/SOL_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ASOLUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=SOL",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=SOL",
    "invalidation": "跌破 64.8524 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
        "provider_asset_id": "SOLUSDT",
        "provider_symbol": "SOLUSDT",
        "price_usd": 73.16,
        "pct_24h": 2.84,
        "volume_24h": 139724483.87583,
        "last_updated": null,
        "fetched_at_utc": "2026-11-27T12:05:54+00:00",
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
        "price_usd": 73.09,
        "pct_24h": 2.82833,
        "volume_24h": 2183986659.0,
        "last_updated": "2026-11-27T12:04:55.000Z",
        "fetched_at_utc": "2026-11-27T12:05:54+00:00",
        "price_diff_pct": 0.09568069983596662,
        "pct_24h_diff": 0.01167000000000007,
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
        "fetched_at_utc": "2026-11-27T12:05:54+00:00",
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
    "symbol": "XRPUSDT",
    "base_asset": "XRP",
    "price": 0.9761,
    "score": 27.437124453240457,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 0.9516376097418713,
    "entry_high": 0.9641881334749214,
    "stop_loss": 0.8755665,
    "take_profit_1": 1.122605614825189,
    "take_profit_2": 1.2049519864335854,
    "risk_reward_1": 2.0000000000000013,
    "risk_reward_2": 3.0000000000000013,
    "pct_24h": 2.02,
    "pct_3d": 5.092592592592604,
    "pct_7d": 3.269149386373238,
    "quote_volume_24h": 83047355.02866,
    "trades_24h": 353104,
    "high_low_range_24h": 5.739987149282522,
    "rsi_1h": 69.16524701873934,
    "rsi_4h": 70.06554989075009,
    "ema20_4h": 0.9475020271959,
    "ema50_4h": 0.9497381334749214,
    "ema20_1d": 1.0049549509647488,
    "ema50_1d": 1.1335407341696937,
    "atr_4h": 0.020642857142857123,
    "macd_hist_4h": 0.005020178054569331,
    "volume_ratio_24h": 0.6814728717181564,
    "support_level": 0.9497381334749214,
    "recent_low_4h_18": 0.8889,
    "recent_high_4h_36": 1.026,
    "distance_to_support_pct": 2.775698436854923,
    "binance_trade_url": "https://www.binance.com/en/trade/XRP_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AXRPUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=XRP",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=XRP",
    "invalidation": "跌破 0.8755665 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-26T12:00+00:00",
        "open": 0.9523,
        "high": 0.9565,
        "low": 0.9338,
        "close": 0.9477,
        "quote_volume": 17746365.87052,
        "trades": 82122
      },
      {
        "open_time_utc": "2026-11-26T16:00+00:00",
        "open": 0.9478,
        "high": 0.9578,
        "low": 0.9462,
        "close": 0.9529,
        "quote_volume": 7070392.09613,
        "trades": 45757
      },
      {
        "open_time_utc": "2026-11-26T20:00+00:00",
        "open": 0.9529,
        "high": 0.9559,
        "low": 0.9417,
        "close": 0.9438,
        "quote_volume": 9381133.13592,
        "trades": 41553
      },
      {
        "open_time_utc": "2026-11-27T00:00+00:00",
        "open": 0.9439,
        "high": 0.9671,
        "low": 0.942,
        "close": 0.9616,
        "quote_volume": 16517534.7993,
        "trades": 66427
      },
      {
        "open_time_utc": "2026-11-27T04:00+00:00",
        "open": 0.9615,
        "high": 0.9812,
        "low": 0.9579,
        "close": 0.9786,
        "quote_volume": 16455402.55585,
        "trades": 56687
      },
      {
        "open_time_utc": "2026-11-27T08:00+00:00",
        "open": 0.9785,
        "high": 0.9874,
        "low": 0.9735,
        "close": 0.9761,
        "quote_volume": 15851341.80682,
        "trades": 61196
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
        "price_usd": 0.9761,
        "pct_24h": 2.02,
        "volume_24h": 83047355.02866,
        "last_updated": null,
        "fetched_at_utc": "2026-11-27T12:05:54+00:00",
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
        "price_usd": 0.974756,
        "pct_24h": 2.07859,
        "volume_24h": 1448659363.0,
        "last_updated": "2026-11-27T12:04:55.000Z",
        "fetched_at_utc": "2026-11-27T12:05:54+00:00",
        "price_diff_pct": 0.1376908103677914,
        "pct_24h_diff": 0.05859000000000014,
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
        "fetched_at_utc": "2026-11-27T12:05:54+00:00",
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
    "price": 61662.57,
    "score": 26.984376399580185,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 61586.33579115745,
    "entry_high": 61847.557709999994,
    "stop_loss": 56440.874299999996,
    "take_profit_1": 72269.09165173616,
    "take_profit_2": 77545.16410231488,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 1.324,
    "pct_3d": 1.9469636661682,
    "pct_7d": 0.1575393263573588,
    "quote_volume_24h": 957670849.3728055,
    "trades_24h": 4079322,
    "high_low_range_24h": 3.895368438621394,
    "rsi_1h": 73.3607512737687,
    "rsi_4h": 70.71740553494757,
    "ema20_4h": 60643.462264443755,
    "ema50_4h": 61463.40897321103,
    "ema20_1d": 65455.57648534318,
    "ema50_1d": 71556.63993750376,
    "atr_4h": 1017.6092857142851,
    "macd_hist_4h": 258.0847804855516,
    "volume_ratio_24h": 0.5332804417151128,
    "support_level": 61463.40897321103,
    "recent_low_4h_18": 57300.38,
    "recent_high_4h_36": 64603.12,
    "distance_to_support_pct": 0.3240318591436697,
    "binance_trade_url": "https://www.binance.com/en/trade/BTC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BTC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BTC",
    "invalidation": "跌破 56440.874 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
        "provider_asset_id": "BTCUSDT",
        "provider_symbol": "BTCUSDT",
        "price_usd": 61662.57,
        "pct_24h": 1.324,
        "volume_24h": 957670849.3728055,
        "last_updated": null,
        "fetched_at_utc": "2026-11-27T12:05:54+00:00",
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
        "price_usd": 61620.0,
        "pct_24h": 1.34664,
        "volume_24h": 23369146108.0,
        "last_updated": "2026-11-27T12:04:55.000Z",
        "fetched_at_utc": "2026-11-27T12:05:54+00:00",
        "price_diff_pct": 0.06903701872951405,
        "pct_24h_diff": 0.022639999999999993,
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
        "fetched_at_utc": "2026-11-27T12:05:54+00:00",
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
    "symbol": "ZECUSDT",
    "base_asset": "ZEC",
    "price": 756.13,
    "score": 24.290492737425325,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 744.2453701692671,
    "entry_high": 758.39839,
    "stop_loss": 652.6807,
    "take_profit_1": 948.6042402539003,
    "take_profit_2": 1047.2454203385337,
    "risk_reward_1": 2.0,
    "risk_reward_2": 2.9999999999999987,
    "pct_24h": 3.176,
    "pct_3d": 2.530272417861057,
    "pct_7d": -6.659836065573776,
    "quote_volume_24h": 210399813.64467,
    "trades_24h": 860560,
    "high_low_range_24h": 15.622830581630499,
    "rsi_1h": 63.25069945995187,
    "rsi_4h": 53.46433472510146,
    "ema20_4h": 742.7598504683305,
    "ema50_4h": 787.9288008345761,
    "ema20_1d": 897.3692672650319,
    "ema50_1d": 1033.6089226640133,
    "atr_4h": 39.6892857142857,
    "macd_hist_4h": 5.24351834482983,
    "volume_ratio_24h": 1.1611537355431074,
    "support_level": 742.7598504683305,
    "recent_low_4h_18": 662.62,
    "recent_high_4h_36": 903.48,
    "distance_to_support_pct": 1.8000635768397055,
    "binance_trade_url": "https://www.binance.com/en/trade/ZEC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AZECUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ZEC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ZEC",
    "invalidation": "跌破 652.6807 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-11-21T12:00+00:00",
        "open": 761.9,
        "high": 807.95,
        "low": 761.55,
        "close": 788.88,
        "quote_volume": 42438061.21491,
        "trades": 149814
      },
      {
        "open_time_utc": "2026-11-21T16:00+00:00",
        "open": 788.85,
        "high": 796.51,
        "low": 778.83,
        "close": 792.06,
        "quote_volume": 17458982.7414,
        "trades": 65665
      },
      {
        "open_time_utc": "2026-11-21T20:00+00:00",
        "open": 792.06,
        "high": 800.15,
        "low": 776.85,
        "close": 779.96,
        "quote_volume": 16229181.28406,
        "trades": 46502
      },
      {
        "open_time_utc": "2026-11-22T00:00+00:00",
        "open": 779.94,
        "high": 784.56,
        "low": 761.28,
        "close": 769.89,
        "quote_volume": 17627150.32114,
        "trades": 61261
      },
      {
        "open_time_utc": "2026-11-22T04:00+00:00",
        "open": 769.86,
        "high": 797.02,
        "low": 763.95,
        "close": 786.24,
        "quote_volume": 19880306.16829,
        "trades": 70158
      },
      {
        "open_time_utc": "2026-11-22T08:00+00:00",
        "open": 786.31,
        "high": 809.62,
        "low": 785.17,
        "close": 797.79,
        "quote_volume": 15684434.41498,
        "trades": 66505
      },
      {
        "open_time_utc": "2026-11-22T12:00+00:00",
        "open": 797.85,
        "high": 805.77,
        "low": 780.65,
        "close": 793.72,
        "quote_volume": 14991971.14781,
        "trades": 47736
      },
      {
        "open_time_utc": "2026-11-22T16:00+00:00",
        "open": 793.62,
        "high": 802.0,
        "low": 787.51,
        "close": 788.28,
        "quote_volume": 7860196.07637,
        "trades": 34923
      },
      {
        "open_time_utc": "2026-11-22T20:00+00:00",
        "open": 788.25,
        "high": 799.11,
        "low": 784.57,
        "close": 798.63,
        "quote_volume": 8998860.10348,
        "trades": 43741
      },
      {
        "open_time_utc": "2026-11-23T00:00+00:00",
        "open": 798.63,
        "high": 804.89,
        "low": 776.98,
        "close": 790.93,
        "quote_volume": 18744081.66972,
        "trades": 117521
      },
      {
        "open_time_utc": "2026-11-23T04:00+00:00",
        "open": 790.93,
        "high": 798.13,
        "low": 782.3,
        "close": 789.05,
        "quote_volume": 15080159.23551,
        "trades": 90782
      },
      {
        "open_time_utc": "2026-11-23T08:00+00:00",
        "open": 789.16,
        "high": 816.69,
        "low": 786.88,
        "close": 795.08,
        "quote_volume": 17667394.17031,
        "trades": 55571
      },
      {
        "open_time_utc": "2026-11-23T12:00+00:00",
        "open": 795.32,
        "high": 903.48,
        "low": 783.72,
        "close": 859.67,
        "quote_volume": 89874915.80341,
        "trades": 198950
      },
      {
        "open_time_utc": "2026-11-23T16:00+00:00",
        "open": 859.8,
        "high": 862.19,
        "low": 800.05,
        "close": 804.0,
        "quote_volume": 37769367.31594,
        "trades": 116403
      },
      {
        "open_time_utc": "2026-11-23T20:00+00:00",
        "open": 803.98,
        "high": 807.38,
        "low": 766.56,
        "close": 776.93,
        "quote_volume": 25907128.67051,
        "trades": 81299
      },
      {
        "open_time_utc": "2026-11-24T00:00+00:00",
        "open": 776.93,
        "high": 791.07,
        "low": 742.6,
        "close": 759.69,
        "quote_volume": 22502210.7349,
        "trades": 104223
      },
      {
        "open_time_utc": "2026-11-24T04:00+00:00",
        "open": 759.66,
        "high": 771.89,
        "low": 755.75,
        "close": 756.84,
        "quote_volume": 13993471.42988,
        "trades": 53073
      },
      {
        "open_time_utc": "2026-11-24T08:00+00:00",
        "open": 756.84,
        "high": 762.94,
        "low": 731.51,
        "close": 742.5,
        "quote_volume": 18586936.82256,
        "trades": 86911
      },
      {
        "open_time_utc": "2026-11-24T12:00+00:00",
        "open": 742.72,
        "high": 745.58,
        "low": 708.63,
        "close": 712.61,
        "quote_volume": 38437580.36566,
        "trades": 141587
      },
      {
        "open_time_utc": "2026-11-24T16:00+00:00",
        "open": 712.65,
        "high": 728.79,
        "low": 704.88,
        "close": 720.22,
        "quote_volume": 19579007.42963,
        "trades": 89269
      },
      {
        "open_time_utc": "2026-11-24T20:00+00:00",
        "open": 720.22,
        "high": 745.33,
        "low": 715.0,
        "close": 739.77,
        "quote_volume": 13791923.24946,
        "trades": 107261
      },
      {
        "open_time_utc": "2026-11-25T00:00+00:00",
        "open": 739.8,
        "high": 739.89,
        "low": 724.27,
        "close": 732.4,
        "quote_volume": 11115297.96678,
        "trades": 68709
      },
      {
        "open_time_utc": "2026-11-25T04:00+00:00",
        "open": 732.34,
        "high": 744.43,
        "low": 720.25,
        "close": 729.91,
        "quote_volume": 12591575.03338,
        "trades": 55396
      },
      {
        "open_time_utc": "2026-11-25T08:00+00:00",
        "open": 730.01,
        "high": 737.97,
        "low": 717.31,
        "close": 719.81,
        "quote_volume": 12443280.14498,
        "trades": 49897
      },
      {
        "open_time_utc": "2026-11-25T12:00+00:00",
        "open": 719.88,
        "high": 722.6,
        "low": 674.63,
        "close": 692.45,
        "quote_volume": 53718007.73423,
        "trades": 194700
      },
      {
        "open_time_utc": "2026-11-25T16:00+00:00",
        "open": 692.4,
        "high": 767.52,
        "low": 682.92,
        "close": 750.17,
        "quote_volume": 43487353.95444,
        "trades": 180571
      },
      {
        "open_time_utc": "2026-11-25T20:00+00:00",
        "open": 750.13,
        "high": 775.88,
        "low": 750.13,
        "close": 771.41,
        "quote_volume": 30047634.08778,
        "trades": 191137
      },
      {
        "open_time_utc": "2026-11-26T00:00+00:00",
        "open": 771.3,
        "high": 789.0,
        "low": 764.83,
        "close": 767.85,
        "quote_volume": 30548926.6317,
        "trades": 135453
      },
      {
        "open_time_utc": "2026-11-26T04:00+00:00",
        "open": 767.86,
        "high": 772.78,
        "low": 745.21,
        "close": 745.64,
        "quote_volume": 24982659.06772,
        "trades": 147413
      },
      {
        "open_time_utc": "2026-11-26T08:00+00:00",
        "open": 745.64,
        "high": 756.13,
        "low": 726.17,
        "close": 726.57,
        "quote_volume": 25060436.68578,
        "trades": 76821
      },
      {
        "open_time_utc": "2026-11-26T12:00+00:00",
        "open": 726.55,
        "high": 734.54,
        "low": 662.62,
        "close": 701.56,
        "quote_volume": 59396784.92832,
        "trades": 180714
      },
      {
        "open_time_utc": "2026-11-26T16:00+00:00",
        "open": 701.67,
        "high": 719.4,
        "low": 691.46,
        "close": 717.48,
        "quote_volume": 25334394.10719,
        "trades": 120305
      },
      {
        "open_time_utc": "2026-11-26T20:00+00:00",
        "open": 717.47,
        "high": 723.63,
        "low": 676.98,
        "close": 682.52,
        "quote_volume": 20666029.73344,
        "trades": 100262
      },
      {
        "open_time_utc": "2026-11-27T00:00+00:00",
        "open": 682.57,
        "high": 757.69,
        "low": 681.71,
        "close": 757.03,
        "quote_volume": 45932687.52088,
        "trades": 168894
      },
      {
        "open_time_utc": "2026-11-27T04:00+00:00",
        "open": 757.03,
        "high": 766.14,
        "low": 737.65,
        "close": 742.41,
        "quote_volume": 31481109.86544,
        "trades": 156276
      },
      {
        "open_time_utc": "2026-11-27T08:00+00:00",
        "open": 742.4,
        "high": 761.5,
        "low": 741.69,
        "close": 756.13,
        "quote_volume": 28240662.48679,
        "trades": 134870
      }
    ],
    "risks": [
      "日线趋势未完全确认",
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "7d 趋势未确认",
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
        "price_usd": 756.13,
        "pct_24h": 3.176,
        "volume_24h": 210399813.64467,
        "last_updated": null,
        "fetched_at_utc": "2026-11-27T12:05:54+00:00",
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
              "row_index": 4,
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
              "row_index": 5,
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
        "price_usd": 754.39,
        "pct_24h": 3.21881,
        "volume_24h": 1024542555.0,
        "last_updated": "2026-11-27T12:05:55.000Z",
        "fetched_at_utc": "2026-11-27T12:05:54+00:00",
        "price_diff_pct": 0.23011915940380742,
        "pct_24h_diff": 0.04280999999999979,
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
        "fetched_at_utc": "2026-11-27T12:05:54+00:00",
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
          "row_index": 4,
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
          "row_index": 5,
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
  }
]
```
