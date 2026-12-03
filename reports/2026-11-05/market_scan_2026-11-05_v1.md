---
created: 2026-11-05 20:06:37 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: c1c2464c5509
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-11-05 20:06:37 CST
- Run ID：`20261105_120503_907772e0`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：c1c2464c5509
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-11-05T12:05:21.375000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-1.0320308322115501; ETH 7d=2.7516442907512983.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- UNIUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- PEPEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=zcash&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XAUTUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=tether-gold&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=solana&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SUIUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=sui&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- DOGEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=dogecoin&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `BTC` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 80,104.24 - 80,631.18 | 74,600.33 | 91,902.46 | 97,669.84 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 2 | `UNI` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 7.3897 - 7.4533 | 6.7069 | 8.8508 | 9.5654 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 3 | `ETH` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 2,362.82 - 2,387.31 | 2,193.04 | 2,739.11 | 2,921.14 或跌破 4h 关键支撑 | 2.00-3.00 | 只等回调 |
| 4 | `PEPE` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 4.9357596e-06 - 4.97488e-06 | 4.52115e-06 | 5.8236595e-06 | 6.2578293e-06 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 5 | `XRP` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 1.3057 - 1.3193 | 1.2170 | 1.5035 | 1.5990 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `BTC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.26% | 0.04 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `UNI` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.55% | 0.04 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `ETH` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.19% | 0.00 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `PEPE` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.40% | 0.22 pts | EXTERNAL_IDENTITY_AMBIGUOUS, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `XRP` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.11% | 0.05 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. BTC `BTCUSDT`

![BTCUSDT evidence chart](charts/c1c2464c5509_BTCUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +2.44%，7d +0.41%，4h RSI 74.60，24h 成交额 $1.55B。
- 交易失效条件：跌破 74600.334 或 4h 收盘重新失守关键支撑。
- 主要风险：BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/BTC_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=BTC)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=BTC)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | BTCUSDT | 80,390.01 | +2.44% | $1.55B | 0.00% | 0.00 pts | 2026-11-05T12:06:02+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | bitcoin | 80,184.00 | +2.47% | $35.14B | 0.26% | 0.04 pts | 2026-11-05T12:04:58.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-05T12:06:02+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 80,390.01 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +2.44% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +0.41% | 判断短线趋势是否延续 |
| 4h EMA20 | 78,892.60 | 判断短期趋势支撑 |
| 4h EMA50 | 78,875.94 | 判断中期趋势支撑 |
| 1d EMA20 | 79,944.35 | 判断日线趋势 |
| 1d EMA50 | 80,160.86 | 判断日线趋势 |
| 4h RSI14 | 74.60 | 判断是否过热/过弱 |
| 4h ATR14 | 1,034.26 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 75,736.38 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 81,196.01 | TP/压力参考 |
| 支撑位 | 79,944.35 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `79,944.35`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `80,104.24 - 80,631.18`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `74,600.33`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `91,902.46`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `97,669.84`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-03T20:00+00:00 | 77,612.00 | 78,063.30 | 77,421.19 | 77,453.86 | $79.7M | 289788 |
| 2026-11-04T00:00+00:00 | 77,453.85 | 77,544.01 | 75,736.38 | 76,496.04 | $301.3M | 997123 |
| 2026-11-04T04:00+00:00 | 76,496.05 | 78,374.42 | 76,434.11 | 78,140.00 | $249.8M | 697339 |
| 2026-11-04T08:00+00:00 | 78,140.01 | 78,718.00 | 78,140.01 | 78,477.25 | $163.7M | 365150 |
| 2026-11-04T12:00+00:00 | 78,477.24 | 81,196.01 | 78,001.77 | 80,296.01 | $575.3M | 1300218 |
| 2026-11-04T16:00+00:00 | 80,296.01 | 80,751.98 | 79,952.75 | 79,997.80 | $326.4M | 721773 |
| 2026-11-04T20:00+00:00 | 79,997.79 | 80,962.00 | 79,952.00 | 80,504.01 | $130.8M | 474110 |
| 2026-11-05T00:00+00:00 | 80,504.01 | 80,918.01 | 80,256.00 | 80,543.11 | $173.6M | 500208 |
| 2026-11-05T04:00+00:00 | 80,543.11 | 80,794.01 | 80,294.27 | 80,358.95 | $165.7M | 350909 |
| 2026-11-05T08:00+00:00 | 80,358.96 | 80,643.18 | 80,228.32 | 80,390.01 | $188.6M | 330659 |

### 2. UNI `UNIUSDT`

![UNIUSDT evidence chart](charts/c1c2464c5509_UNIUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -0.69%，7d +2.98%，4h RSI 63.37，24h 成交额 $62.2M。
- 交易失效条件：跌破 6.706865 或 4h 收盘重新失守关键支撑。
- 主要风险：BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/UNI_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AUNIUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=UNI)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=UNI)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | UNIUSDT | 7.4310 | -0.69% | $62.2M | 0.00% | 0.00 pts | 2026-11-05T12:06:02+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | uniswap | 7.3900 | -0.65% | $594.7M | 0.55% | 0.04 pts | 2026-11-05T12:05:54.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-05T12:06:02+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 7.4310 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -0.69% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +2.98% | 判断短线趋势是否延续 |
| 4h EMA20 | 7.3750 | 判断短期趋势支撑 |
| 4h EMA50 | 7.2368 | 判断中期趋势支撑 |
| 1d EMA20 | 7.2626 | 判断日线趋势 |
| 1d EMA50 | 7.2294 | 判断日线趋势 |
| 4h RSI14 | 63.37 | 判断是否过热/过弱 |
| 4h ATR14 | 0.26129 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 6.8090 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 7.8200 | TP/压力参考 |
| 支撑位 | 7.3750 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `7.3750`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `7.3897 - 7.4533`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `6.7069`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `8.8508`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `9.5654`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-03T20:00+00:00 | 7.2240 | 7.3050 | 7.1350 | 7.2200 | $4.2M | 19626 |
| 2026-11-04T00:00+00:00 | 7.2210 | 7.2550 | 6.9410 | 7.1060 | $8.9M | 44234 |
| 2026-11-04T04:00+00:00 | 7.1040 | 7.5480 | 7.0870 | 7.4730 | $15.0M | 45976 |
| 2026-11-04T08:00+00:00 | 7.4750 | 7.5500 | 7.4290 | 7.4390 | $8.3M | 24777 |
| 2026-11-04T12:00+00:00 | 7.4380 | 7.7500 | 7.2550 | 7.6700 | $20.2M | 66100 |
| 2026-11-04T16:00+00:00 | 7.6700 | 7.7850 | 7.5410 | 7.5470 | $7.7M | 41723 |
| 2026-11-04T20:00+00:00 | 7.5470 | 7.8200 | 7.5330 | 7.6270 | $8.0M | 30969 |
| 2026-11-05T00:00+00:00 | 7.6260 | 7.8180 | 7.6000 | 7.7080 | $7.1M | 28717 |
| 2026-11-05T04:00+00:00 | 7.7060 | 7.7540 | 7.5450 | 7.5880 | $9.5M | 26042 |
| 2026-11-05T08:00+00:00 | 7.5860 | 7.6590 | 7.3770 | 7.4310 | $9.8M | 24829 |

### 3. ETH `ETHUSDT`

![ETHUSDT evidence chart](charts/c1c2464c5509_ETHUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +4.06%，7d +4.21%，4h RSI 75.88，24h 成交额 $709.4M。
- 交易失效条件：跌破 2193.0434 或 4h 收盘重新失守关键支撑。
- 主要风险：4h RSI 偏热；日线趋势未完全确认；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/ETH_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=ETH)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=ETH)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | ETHUSDT | 2,421.00 | +4.06% | $709.4M | 0.00% | 0.00 pts | 2026-11-05T12:06:02+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ethereum | 2,416.39 | +4.06% | $15.02B | 0.19% | 0.00 pts | 2026-11-05T12:05:54.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-05T12:06:02+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 2,421.00 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +4.06% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +4.21% | 判断短线趋势是否延续 |
| 4h EMA20 | 2,342.75 | 判断短期趋势支撑 |
| 4h EMA50 | 2,320.23 | 判断中期趋势支撑 |
| 1d EMA20 | 2,358.10 | 判断日线趋势 |
| 1d EMA50 | 2,411.13 | 判断日线趋势 |
| 4h RSI14 | 75.88 | 判断是否过热/过弱 |
| 4h ATR14 | 41.7321 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 2,226.44 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 2,450.00 | TP/压力参考 |
| 支撑位 | 2,358.10 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `2,358.10`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `2,362.82 - 2,387.31`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `2,193.04`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `2,739.11`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `2,921.14`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-03T20:00+00:00 | 2,287.03 | 2,299.99 | 2,273.21 | 2,274.77 | $41.5M | 184609 |
| 2026-11-04T00:00+00:00 | 2,274.77 | 2,281.15 | 2,226.44 | 2,249.34 | $83.9M | 484016 |
| 2026-11-04T04:00+00:00 | 2,249.34 | 2,313.50 | 2,247.64 | 2,303.60 | $112.3M | 486205 |
| 2026-11-04T08:00+00:00 | 2,303.61 | 2,339.27 | 2,303.50 | 2,327.96 | $95.1M | 283084 |
| 2026-11-04T12:00+00:00 | 2,327.96 | 2,450.00 | 2,310.00 | 2,425.99 | $313.0M | 774887 |
| 2026-11-04T16:00+00:00 | 2,426.00 | 2,446.28 | 2,405.59 | 2,406.47 | $136.9M | 376563 |
| 2026-11-04T20:00+00:00 | 2,406.46 | 2,444.75 | 2,405.23 | 2,424.61 | $67.8M | 208169 |
| 2026-11-05T00:00+00:00 | 2,424.60 | 2,437.10 | 2,407.66 | 2,424.41 | $56.2M | 322534 |
| 2026-11-05T04:00+00:00 | 2,424.41 | 2,434.91 | 2,411.80 | 2,416.13 | $64.2M | 215279 |
| 2026-11-05T08:00+00:00 | 2,416.12 | 2,427.10 | 2,411.52 | 2,421.00 | $69.5M | 212291 |

### 4. PEPE `PEPEUSDT`

![PEPEUSDT evidence chart](charts/c1c2464c5509_PEPEUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -1.40%，7d +1.22%，4h RSI 63.54，24h 成交额 $62.3M。
- 交易失效条件：跌破 4.52115e-06 或 4h 收盘重新失守关键支撑。
- 主要风险：BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/PEPE_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=PEPE)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=PEPE)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | PEPEUSDT | 4.96e-06 | -1.40% | $62.3M | 0.00% | 0.00 pts | 2026-11-05T12:06:02+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | pepe | 4.94e-06 | -1.18% | $478.3M | 0.40% | 0.22 pts | 2026-11-05T12:05:54.000Z | EXTERNAL_IDENTITY_AMBIGUOUS | [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 5 exact matches; selected highest market-cap rank |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-05T12:06:02+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 4.96e-06 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -1.40% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +1.22% | 判断短线趋势是否延续 |
| 4h EMA20 | 4.9259078e-06 | 判断短期趋势支撑 |
| 4h EMA50 | 4.8511852e-06 | 判断中期趋势支撑 |
| 1d EMA20 | 4.6219713e-06 | 判断日线趋势 |
| 1d EMA50 | 4.3045381e-06 | 判断日线趋势 |
| 4h RSI14 | 63.54 | 判断是否过热/过弱 |
| 4h ATR14 | 1.9142857e-07 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 4.59e-06 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 5.41e-06 | TP/压力参考 |
| 支撑位 | 4.9259078e-06 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `4.9259078e-06`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `4.9357596e-06 - 4.97488e-06`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `4.52115e-06`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `5.8236595e-06`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `6.2578293e-06`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-03T20:00+00:00 | 4.87e-06 | 4.94e-06 | 4.82e-06 | 4.87e-06 | $3.4M | 11085 |
| 2026-11-04T00:00+00:00 | 4.86e-06 | 4.89e-06 | 4.72e-06 | 4.82e-06 | $7.3M | 28843 |
| 2026-11-04T04:00+00:00 | 4.81e-06 | 5.03e-06 | 4.8e-06 | 5e-06 | $10.4M | 35365 |
| 2026-11-04T08:00+00:00 | 5e-06 | 5.18e-06 | 4.99e-06 | 5.03e-06 | $10.6M | 35174 |
| 2026-11-04T12:00+00:00 | 5.03e-06 | 5.33e-06 | 4.86e-06 | 5.17e-06 | $28.4M | 79032 |
| 2026-11-04T16:00+00:00 | 5.16e-06 | 5.21e-06 | 4.93e-06 | 4.95e-06 | $11.1M | 42165 |
| 2026-11-04T20:00+00:00 | 4.95e-06 | 5.11e-06 | 4.93e-06 | 4.97e-06 | $5.3M | 22425 |
| 2026-11-05T00:00+00:00 | 4.97e-06 | 5.1e-06 | 4.95e-06 | 4.99e-06 | $6.7M | 18626 |
| 2026-11-05T04:00+00:00 | 4.99e-06 | 5.05e-06 | 4.92e-06 | 4.94e-06 | $7.0M | 18354 |
| 2026-11-05T08:00+00:00 | 4.94e-06 | 5.06e-06 | 4.92e-06 | 4.96e-06 | $4.2M | 15007 |

### 5. XRP `XRPUSDT`

![XRPUSDT evidence chart](charts/c1c2464c5509_XRPUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h +2.36%，7d +2.28%，4h RSI 73.80，24h 成交额 $126.5M。
- 交易失效条件：跌破 1.2169675 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | XRPUSDT | 1.3185 | +2.36% | $126.5M | 0.00% | 0.00 pts | 2026-11-05T12:06:02+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | ripple | 1.3200 | +2.41% | $1.99B | 0.11% | 0.05 pts | 2026-11-05T12:05:54.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-11-05T12:06:02+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 1.3185 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +2.36% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +2.28% | 判断短线趋势是否延续 |
| 4h EMA20 | 1.2857 | 判断短期趋势支撑 |
| 4h EMA50 | 1.2798 | 判断中期趋势支撑 |
| 1d EMA20 | 1.3031 | 判断日线趋势 |
| 1d EMA50 | 1.3364 | 判断日线趋势 |
| 4h RSI14 | 73.80 | 判断是否过热/过弱 |
| 4h ATR14 | 0.02314 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 1.2355 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 1.3414 | TP/压力参考 |
| 支撑位 | 1.3031 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `1.3031`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `1.3057 - 1.3193`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `1.2170`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `1.5035`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `1.5990`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-11-03T20:00+00:00 | 1.2775 | 1.2883 | 1.2730 | 1.2767 | $9.9M | 37854 |
| 2026-11-04T00:00+00:00 | 1.2767 | 1.2787 | 1.2420 | 1.2603 | $27.5M | 107255 |
| 2026-11-04T04:00+00:00 | 1.2603 | 1.2834 | 1.2583 | 1.2735 | $14.8M | 78342 |
| 2026-11-04T08:00+00:00 | 1.2735 | 1.2987 | 1.2735 | 1.2881 | $16.6M | 70865 |
| 2026-11-04T12:00+00:00 | 1.2881 | 1.3414 | 1.2764 | 1.3158 | $46.5M | 201128 |
| 2026-11-04T16:00+00:00 | 1.3158 | 1.3214 | 1.2982 | 1.2994 | $28.3M | 108377 |
| 2026-11-04T20:00+00:00 | 1.2994 | 1.3155 | 1.2972 | 1.3052 | $16.4M | 74916 |
| 2026-11-05T00:00+00:00 | 1.3052 | 1.3164 | 1.2970 | 1.3094 | $14.0M | 57595 |
| 2026-11-05T04:00+00:00 | 1.3093 | 1.3149 | 1.3046 | 1.3141 | $10.7M | 39048 |
| 2026-11-05T08:00+00:00 | 1.3141 | 1.3271 | 1.3132 | 1.3185 | $10.8M | 54742 |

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
    "symbol": "BTCUSDT",
    "base_asset": "BTC",
    "price": 80390.01,
    "score": 51.46908777845666,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 80104.24070583479,
    "entry_high": 80631.18002999999,
    "stop_loss": 74600.3343,
    "take_profit_1": 91902.46250375216,
    "take_profit_2": 97669.83857166955,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 2.435,
    "pct_3d": 3.3184244141445163,
    "pct_7d": 0.4146992911764791,
    "quote_volume_24h": 1551834717.9415843,
    "trades_24h": 3672051,
    "high_low_range_24h": 4.095086560215222,
    "rsi_1h": 53.449268155678645,
    "rsi_4h": 74.6022834147481,
    "ema20_4h": 78892.60070439905,
    "ema50_4h": 78875.94182718814,
    "ema20_1d": 79944.35200183112,
    "ema50_1d": 80160.85574489627,
    "atr_4h": 1034.2571428571391,
    "macd_hist_4h": 379.9867424450857,
    "volume_ratio_24h": 1.3428060923337002,
    "support_level": 79944.35200183112,
    "recent_low_4h_18": 75736.38,
    "recent_high_4h_36": 81196.01,
    "distance_to_support_pct": 0.5574602670600948,
    "binance_trade_url": "https://www.binance.com/en/trade/BTC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BTC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BTC",
    "invalidation": "跌破 74600.334 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-04T12:00+00:00",
        "open": 78477.24,
        "high": 81196.01,
        "low": 78001.77,
        "close": 80296.01,
        "quote_volume": 575332944.1008508,
        "trades": 1300218
      },
      {
        "open_time_utc": "2026-11-04T16:00+00:00",
        "open": 80296.01,
        "high": 80751.98,
        "low": 79952.75,
        "close": 79997.8,
        "quote_volume": 326359049.5820675,
        "trades": 721773
      },
      {
        "open_time_utc": "2026-11-04T20:00+00:00",
        "open": 79997.79,
        "high": 80962.0,
        "low": 79952.0,
        "close": 80504.01,
        "quote_volume": 130842767.4954705,
        "trades": 474110
      },
      {
        "open_time_utc": "2026-11-05T00:00+00:00",
        "open": 80504.01,
        "high": 80918.01,
        "low": 80256.0,
        "close": 80543.11,
        "quote_volume": 173626066.83279,
        "trades": 500208
      },
      {
        "open_time_utc": "2026-11-05T04:00+00:00",
        "open": 80543.11,
        "high": 80794.01,
        "low": 80294.27,
        "close": 80358.95,
        "quote_volume": 165712398.601158,
        "trades": 350909
      },
      {
        "open_time_utc": "2026-11-05T08:00+00:00",
        "open": 80358.96,
        "high": 80643.18,
        "low": 80228.32,
        "close": 80390.01,
        "quote_volume": 188637382.2111581,
        "trades": 330659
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
        "provider_asset_id": "BTCUSDT",
        "provider_symbol": "BTCUSDT",
        "price_usd": 80390.01,
        "pct_24h": 2.435,
        "volume_24h": 1551834717.9415843,
        "last_updated": null,
        "fetched_at_utc": "2026-11-05T12:06:02+00:00",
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
        "price_usd": 80184.0,
        "pct_24h": 2.4736,
        "volume_24h": 35137491462.0,
        "last_updated": "2026-11-05T12:04:58.000Z",
        "fetched_at_utc": "2026-11-05T12:06:02+00:00",
        "price_diff_pct": 0.25626318494051037,
        "pct_24h_diff": 0.038599999999999746,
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
        "fetched_at_utc": "2026-11-05T12:06:02+00:00",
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
    "symbol": "UNIUSDT",
    "base_asset": "UNI",
    "price": 7.431,
    "score": 47.65061148125205,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 7.3897249698013106,
    "entry_high": 7.4532929999999995,
    "stop_loss": 6.706865,
    "take_profit_1": 8.850796954701964,
    "take_profit_2": 9.56544093960262,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0000000000000013,
    "pct_24h": -0.685,
    "pct_3d": 2.7232513132430247,
    "pct_7d": 2.979490022172948,
    "quote_volume_24h": 62186348.67922,
    "trades_24h": 218053,
    "high_low_range_24h": 7.78773259820813,
    "rsi_1h": 40.000000000000036,
    "rsi_4h": 63.37115072933549,
    "ema20_4h": 7.374975019761787,
    "ema50_4h": 7.236822073063408,
    "ema20_1d": 7.262578010576709,
    "ema50_1d": 7.229409537894292,
    "atr_4h": 0.26128571428571423,
    "macd_hist_4h": 0.023680332751745636,
    "volume_ratio_24h": 1.0779644655205198,
    "support_level": 7.374975019761787,
    "recent_low_4h_18": 6.809,
    "recent_high_4h_36": 7.82,
    "distance_to_support_pct": 0.7596633220870563,
    "binance_trade_url": "https://www.binance.com/en/trade/UNI_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AUNIUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=UNI",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=UNI",
    "invalidation": "跌破 6.706865 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-04T12:00+00:00",
        "open": 7.438,
        "high": 7.75,
        "low": 7.255,
        "close": 7.67,
        "quote_volume": 20214169.55865,
        "trades": 66100
      },
      {
        "open_time_utc": "2026-11-04T16:00+00:00",
        "open": 7.67,
        "high": 7.785,
        "low": 7.541,
        "close": 7.547,
        "quote_volume": 7747780.37469,
        "trades": 41723
      },
      {
        "open_time_utc": "2026-11-04T20:00+00:00",
        "open": 7.547,
        "high": 7.82,
        "low": 7.533,
        "close": 7.627,
        "quote_volume": 7990269.91005,
        "trades": 30969
      },
      {
        "open_time_utc": "2026-11-05T00:00+00:00",
        "open": 7.626,
        "high": 7.818,
        "low": 7.6,
        "close": 7.708,
        "quote_volume": 7057049.81198,
        "trades": 28717
      },
      {
        "open_time_utc": "2026-11-05T04:00+00:00",
        "open": 7.706,
        "high": 7.754,
        "low": 7.545,
        "close": 7.588,
        "quote_volume": 9510246.2028,
        "trades": 26042
      },
      {
        "open_time_utc": "2026-11-05T08:00+00:00",
        "open": 7.586,
        "high": 7.659,
        "low": 7.377,
        "close": 7.431,
        "quote_volume": 9817402.23181,
        "trades": 24829
      }
    ],
    "risks": [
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
        "provider_asset_id": "UNIUSDT",
        "provider_symbol": "UNIUSDT",
        "price_usd": 7.431,
        "pct_24h": -0.685,
        "volume_24h": 62186348.67922,
        "last_updated": null,
        "fetched_at_utc": "2026-11-05T12:06:02+00:00",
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
        "price_usd": 7.39,
        "pct_24h": -0.64846,
        "volume_24h": 594667813.0,
        "last_updated": "2026-11-05T12:05:54.000Z",
        "fetched_at_utc": "2026-11-05T12:06:02+00:00",
        "price_diff_pct": 0.5517426995020909,
        "pct_24h_diff": 0.03654000000000002,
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
        "fetched_at_utc": "2026-11-05T12:06:02+00:00",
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
    "symbol": "ETHUSDT",
    "base_asset": "ETH",
    "price": 2421.0,
    "score": 46.42547879335983,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只等回调",
    "entry_low": 2362.8182165185003,
    "entry_high": 2387.3145124935136,
    "stop_loss": 2193.0434,
    "take_profit_1": 2739.11229351802,
    "take_profit_2": 2921.135258024027,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 4.06,
    "pct_3d": 5.913851484368848,
    "pct_7d": 4.2137479499464,
    "quote_volume_24h": 709389705.782693,
    "trades_24h": 2103101,
    "high_low_range_24h": 6.060606060606055,
    "rsi_1h": 51.523133302794236,
    "rsi_4h": 75.87826355631088,
    "ema20_4h": 2342.751022577299,
    "ema50_4h": 2320.2276418391084,
    "ema20_1d": 2358.1020124935135,
    "ema50_1d": 2411.126922384965,
    "atr_4h": 41.732142857142826,
    "macd_hist_4h": 15.62512741349872,
    "volume_ratio_24h": 1.2837748853227813,
    "support_level": 2358.1020124935135,
    "recent_low_4h_18": 2226.44,
    "recent_high_4h_36": 2450.0,
    "distance_to_support_pct": 2.6673141014784463,
    "binance_trade_url": "https://www.binance.com/en/trade/ETH_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AETHUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=ETH",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=ETH",
    "invalidation": "跌破 2193.0434 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-04T12:00+00:00",
        "open": 2327.96,
        "high": 2450.0,
        "low": 2310.0,
        "close": 2425.99,
        "quote_volume": 313006090.539548,
        "trades": 774887
      },
      {
        "open_time_utc": "2026-11-04T16:00+00:00",
        "open": 2426.0,
        "high": 2446.28,
        "low": 2405.59,
        "close": 2406.47,
        "quote_volume": 136891955.581602,
        "trades": 376563
      },
      {
        "open_time_utc": "2026-11-04T20:00+00:00",
        "open": 2406.46,
        "high": 2444.75,
        "low": 2405.23,
        "close": 2424.61,
        "quote_volume": 67769176.785203,
        "trades": 208169
      },
      {
        "open_time_utc": "2026-11-05T00:00+00:00",
        "open": 2424.6,
        "high": 2437.1,
        "low": 2407.66,
        "close": 2424.41,
        "quote_volume": 56176798.401365,
        "trades": 322534
      },
      {
        "open_time_utc": "2026-11-05T04:00+00:00",
        "open": 2424.41,
        "high": 2434.91,
        "low": 2411.8,
        "close": 2416.13,
        "quote_volume": 64230915.651108,
        "trades": 215279
      },
      {
        "open_time_utc": "2026-11-05T08:00+00:00",
        "open": 2416.12,
        "high": 2427.1,
        "low": 2411.52,
        "close": 2421.0,
        "quote_volume": 69464959.136422,
        "trades": 212291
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
        "provider_asset_id": "ETHUSDT",
        "provider_symbol": "ETHUSDT",
        "price_usd": 2421.0,
        "pct_24h": 4.06,
        "volume_24h": 709389705.782693,
        "last_updated": null,
        "fetched_at_utc": "2026-11-05T12:06:02+00:00",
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
        "price_usd": 2416.39,
        "pct_24h": 4.06263,
        "volume_24h": 15016326530.0,
        "last_updated": "2026-11-05T12:05:54.000Z",
        "fetched_at_utc": "2026-11-05T12:06:02+00:00",
        "price_diff_pct": 0.190417182982244,
        "pct_24h_diff": 0.0026300000000007984,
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
        "fetched_at_utc": "2026-11-05T12:06:02+00:00",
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
    "symbol": "PEPEUSDT",
    "base_asset": "PEPE",
    "price": 4.96e-06,
    "score": 43.99364020587535,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 4.93575963537481e-06,
    "entry_high": 4.974879999999999e-06,
    "stop_loss": 4.52115e-06,
    "take_profit_1": 5.823659453062214e-06,
    "take_profit_2": 6.257829270749618e-06,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": -1.4,
    "pct_3d": 2.4793388429751984,
    "pct_7d": 1.224489795918382,
    "quote_volume_24h": 62308553.05724745,
    "trades_24h": 195261,
    "high_low_range_24h": 9.670781893004099,
    "rsi_1h": 50.0,
    "rsi_4h": 63.54166666666669,
    "ema20_4h": 4.925907819735339e-06,
    "ema50_4h": 4.851185229988888e-06,
    "ema20_1d": 4.621971280921038e-06,
    "ema50_1d": 4.304538058069289e-06,
    "atr_4h": 1.9142857142857148e-07,
    "macd_hist_4h": 1.0001744213671979e-08,
    "volume_ratio_24h": 0.6596665969076756,
    "support_level": 4.925907819735339e-06,
    "recent_low_4h_18": 4.59e-06,
    "recent_high_4h_36": 5.41e-06,
    "distance_to_support_pct": 0.6920994365357869,
    "binance_trade_url": "https://www.binance.com/en/trade/PEPE_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=PEPE",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=PEPE",
    "invalidation": "跌破 4.52115e-06 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-11-04T12:00+00:00",
        "open": 5.03e-06,
        "high": 5.33e-06,
        "low": 4.86e-06,
        "close": 5.17e-06,
        "quote_volume": 28383496.60044533,
        "trades": 79032
      },
      {
        "open_time_utc": "2026-11-04T16:00+00:00",
        "open": 5.16e-06,
        "high": 5.21e-06,
        "low": 4.93e-06,
        "close": 4.95e-06,
        "quote_volume": 11103949.32921816,
        "trades": 42165
      },
      {
        "open_time_utc": "2026-11-04T20:00+00:00",
        "open": 4.95e-06,
        "high": 5.11e-06,
        "low": 4.93e-06,
        "close": 4.97e-06,
        "quote_volume": 5260285.780398,
        "trades": 22425
      },
      {
        "open_time_utc": "2026-11-05T00:00+00:00",
        "open": 4.97e-06,
        "high": 5.1e-06,
        "low": 4.95e-06,
        "close": 4.99e-06,
        "quote_volume": 6714101.70870928,
        "trades": 18626
      },
      {
        "open_time_utc": "2026-11-05T04:00+00:00",
        "open": 4.99e-06,
        "high": 5.05e-06,
        "low": 4.92e-06,
        "close": 4.94e-06,
        "quote_volume": 6961144.16451969,
        "trades": 18354
      },
      {
        "open_time_utc": "2026-11-05T08:00+00:00",
        "open": 4.94e-06,
        "high": 5.06e-06,
        "low": 4.92e-06,
        "close": 4.96e-06,
        "quote_volume": 4184785.85003756,
        "trades": 15007
      }
    ],
    "risks": [
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "24h 动量未确认",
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
        "price_usd": 4.96e-06,
        "pct_24h": -1.4,
        "volume_24h": 62308553.05724745,
        "last_updated": null,
        "fetched_at_utc": "2026-11-05T12:06:02+00:00",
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
        "price_usd": 4.94e-06,
        "pct_24h": -1.17739,
        "volume_24h": 478264477.0,
        "last_updated": "2026-11-05T12:05:54.000Z",
        "fetched_at_utc": "2026-11-05T12:06:02+00:00",
        "price_diff_pct": 0.4032258064516091,
        "pct_24h_diff": 0.22260999999999997,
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
        "fetched_at_utc": "2026-11-05T12:06:02+00:00",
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
    "rank": 5,
    "symbol": "XRPUSDT",
    "base_asset": "XRP",
    "price": 1.3185,
    "score": 42.189133566711014,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 1.305674490980633,
    "entry_high": 1.3192683542720889,
    "stop_loss": 1.2169675,
    "take_profit_1": 1.503479267879083,
    "take_profit_2": 1.598983190505444,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": 2.358,
    "pct_3d": 5.420964260014394,
    "pct_7d": 2.2806609262276067,
    "quote_volume_24h": 126487298.73366,
    "trades_24h": 536143,
    "high_low_range_24h": 5.092447508617992,
    "rsi_1h": 63.483146067415674,
    "rsi_4h": 73.80442541042115,
    "ema20_4h": 1.2856893411387764,
    "ema50_4h": 1.2797852132843173,
    "ema20_1d": 1.303068354272089,
    "ema50_1d": 1.336438580014994,
    "atr_4h": 0.02314285714285713,
    "macd_hist_4h": 0.005758679641470171,
    "volume_ratio_24h": 1.2603317423045675,
    "support_level": 1.303068354272089,
    "recent_low_4h_18": 1.2355,
    "recent_high_4h_36": 1.3414,
    "distance_to_support_pct": 1.184254508009408,
    "binance_trade_url": "https://www.binance.com/en/trade/XRP_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AXRPUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=XRP",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=XRP",
    "invalidation": "跌破 1.2169675 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-30T12:00+00:00",
        "open": 1.2468,
        "high": 1.2628,
        "low": 1.2291,
        "close": 1.255,
        "quote_volume": 19848474.62592,
        "trades": 129546
      },
      {
        "open_time_utc": "2026-10-30T16:00+00:00",
        "open": 1.2551,
        "high": 1.2552,
        "low": 1.2339,
        "close": 1.2509,
        "quote_volume": 11741708.1835,
        "trades": 124790
      },
      {
        "open_time_utc": "2026-10-30T20:00+00:00",
        "open": 1.2508,
        "high": 1.2572,
        "low": 1.2476,
        "close": 1.2567,
        "quote_volume": 7977841.94462,
        "trades": 51493
      },
      {
        "open_time_utc": "2026-10-31T00:00+00:00",
        "open": 1.2566,
        "high": 1.2623,
        "low": 1.2503,
        "close": 1.2505,
        "quote_volume": 4643182.04333,
        "trades": 32082
      },
      {
        "open_time_utc": "2026-10-31T04:00+00:00",
        "open": 1.2505,
        "high": 1.2517,
        "low": 1.2424,
        "close": 1.2467,
        "quote_volume": 7795544.28486,
        "trades": 30760
      },
      {
        "open_time_utc": "2026-10-31T08:00+00:00",
        "open": 1.2466,
        "high": 1.2513,
        "low": 1.244,
        "close": 1.2498,
        "quote_volume": 4572459.99576,
        "trades": 26459
      },
      {
        "open_time_utc": "2026-10-31T12:00+00:00",
        "open": 1.2498,
        "high": 1.2542,
        "low": 1.2464,
        "close": 1.253,
        "quote_volume": 3840137.74121,
        "trades": 21558
      },
      {
        "open_time_utc": "2026-10-31T16:00+00:00",
        "open": 1.253,
        "high": 1.2571,
        "low": 1.2518,
        "close": 1.2522,
        "quote_volume": 3760117.06378,
        "trades": 22691
      },
      {
        "open_time_utc": "2026-10-31T20:00+00:00",
        "open": 1.2523,
        "high": 1.2564,
        "low": 1.248,
        "close": 1.2519,
        "quote_volume": 3152030.9934,
        "trades": 18351
      },
      {
        "open_time_utc": "2026-11-01T00:00+00:00",
        "open": 1.2519,
        "high": 1.2577,
        "low": 1.2478,
        "close": 1.25,
        "quote_volume": 4625140.35171,
        "trades": 24712
      },
      {
        "open_time_utc": "2026-11-01T04:00+00:00",
        "open": 1.25,
        "high": 1.2569,
        "low": 1.2482,
        "close": 1.2543,
        "quote_volume": 4343971.6149,
        "trades": 23059
      },
      {
        "open_time_utc": "2026-11-01T08:00+00:00",
        "open": 1.2543,
        "high": 1.26,
        "low": 1.2483,
        "close": 1.2549,
        "quote_volume": 8720229.59503,
        "trades": 32574
      },
      {
        "open_time_utc": "2026-11-01T12:00+00:00",
        "open": 1.2549,
        "high": 1.2557,
        "low": 1.246,
        "close": 1.2499,
        "quote_volume": 6087966.0921,
        "trades": 36511
      },
      {
        "open_time_utc": "2026-11-01T16:00+00:00",
        "open": 1.25,
        "high": 1.2537,
        "low": 1.2429,
        "close": 1.2467,
        "quote_volume": 4514018.43062,
        "trades": 24337
      },
      {
        "open_time_utc": "2026-11-01T20:00+00:00",
        "open": 1.2466,
        "high": 1.2536,
        "low": 1.2429,
        "close": 1.2507,
        "quote_volume": 9306839.53963,
        "trades": 29507
      },
      {
        "open_time_utc": "2026-11-02T00:00+00:00",
        "open": 1.2508,
        "high": 1.2646,
        "low": 1.2423,
        "close": 1.2616,
        "quote_volume": 14935083.88715,
        "trades": 54454
      },
      {
        "open_time_utc": "2026-11-02T04:00+00:00",
        "open": 1.2617,
        "high": 1.2627,
        "low": 1.2474,
        "close": 1.2505,
        "quote_volume": 14075292.08529,
        "trades": 51194
      },
      {
        "open_time_utc": "2026-11-02T08:00+00:00",
        "open": 1.2506,
        "high": 1.2567,
        "low": 1.2473,
        "close": 1.2508,
        "quote_volume": 9059708.14555,
        "trades": 35562
      },
      {
        "open_time_utc": "2026-11-02T12:00+00:00",
        "open": 1.2508,
        "high": 1.264,
        "low": 1.2449,
        "close": 1.2492,
        "quote_volume": 16111963.77214,
        "trades": 85587
      },
      {
        "open_time_utc": "2026-11-02T16:00+00:00",
        "open": 1.2491,
        "high": 1.2535,
        "low": 1.2355,
        "close": 1.2507,
        "quote_volume": 25494082.92867,
        "trades": 78216
      },
      {
        "open_time_utc": "2026-11-02T20:00+00:00",
        "open": 1.2508,
        "high": 1.2555,
        "low": 1.2449,
        "close": 1.2502,
        "quote_volume": 14622641.49999,
        "trades": 52796
      },
      {
        "open_time_utc": "2026-11-03T00:00+00:00",
        "open": 1.2502,
        "high": 1.2559,
        "low": 1.2453,
        "close": 1.2518,
        "quote_volume": 11985538.52756,
        "trades": 38438
      },
      {
        "open_time_utc": "2026-11-03T04:00+00:00",
        "open": 1.2518,
        "high": 1.2585,
        "low": 1.2475,
        "close": 1.2537,
        "quote_volume": 12460925.62923,
        "trades": 38287
      },
      {
        "open_time_utc": "2026-11-03T08:00+00:00",
        "open": 1.2538,
        "high": 1.2627,
        "low": 1.25,
        "close": 1.2581,
        "quote_volume": 10569646.69991,
        "trades": 37398
      },
      {
        "open_time_utc": "2026-11-03T12:00+00:00",
        "open": 1.2581,
        "high": 1.2914,
        "low": 1.2569,
        "close": 1.2806,
        "quote_volume": 34898554.78014,
        "trades": 138570
      },
      {
        "open_time_utc": "2026-11-03T16:00+00:00",
        "open": 1.2805,
        "high": 1.2867,
        "low": 1.2733,
        "close": 1.2775,
        "quote_volume": 8270055.55419,
        "trades": 48976
      },
      {
        "open_time_utc": "2026-11-03T20:00+00:00",
        "open": 1.2775,
        "high": 1.2883,
        "low": 1.273,
        "close": 1.2767,
        "quote_volume": 9892608.82389,
        "trades": 37854
      },
      {
        "open_time_utc": "2026-11-04T00:00+00:00",
        "open": 1.2767,
        "high": 1.2787,
        "low": 1.242,
        "close": 1.2603,
        "quote_volume": 27489199.00366,
        "trades": 107255
      },
      {
        "open_time_utc": "2026-11-04T04:00+00:00",
        "open": 1.2603,
        "high": 1.2834,
        "low": 1.2583,
        "close": 1.2735,
        "quote_volume": 14831023.45116,
        "trades": 78342
      },
      {
        "open_time_utc": "2026-11-04T08:00+00:00",
        "open": 1.2735,
        "high": 1.2987,
        "low": 1.2735,
        "close": 1.2881,
        "quote_volume": 16577830.04178,
        "trades": 70865
      },
      {
        "open_time_utc": "2026-11-04T12:00+00:00",
        "open": 1.2881,
        "high": 1.3414,
        "low": 1.2764,
        "close": 1.3158,
        "quote_volume": 46500020.90112,
        "trades": 201128
      },
      {
        "open_time_utc": "2026-11-04T16:00+00:00",
        "open": 1.3158,
        "high": 1.3214,
        "low": 1.2982,
        "close": 1.2994,
        "quote_volume": 28334724.29008,
        "trades": 108377
      },
      {
        "open_time_utc": "2026-11-04T20:00+00:00",
        "open": 1.2994,
        "high": 1.3155,
        "low": 1.2972,
        "close": 1.3052,
        "quote_volume": 16446862.26592,
        "trades": 74916
      },
      {
        "open_time_utc": "2026-11-05T00:00+00:00",
        "open": 1.3052,
        "high": 1.3164,
        "low": 1.297,
        "close": 1.3094,
        "quote_volume": 14015383.41601,
        "trades": 57595
      },
      {
        "open_time_utc": "2026-11-05T04:00+00:00",
        "open": 1.3093,
        "high": 1.3149,
        "low": 1.3046,
        "close": 1.3141,
        "quote_volume": 10677176.45821,
        "trades": 39048
      },
      {
        "open_time_utc": "2026-11-05T08:00+00:00",
        "open": 1.3141,
        "high": 1.3271,
        "low": 1.3132,
        "close": 1.3185,
        "quote_volume": 10771217.56699,
        "trades": 54742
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
        "price_usd": 1.3185,
        "pct_24h": 2.358,
        "volume_24h": 126487298.73366,
        "last_updated": null,
        "fetched_at_utc": "2026-11-05T12:06:02+00:00",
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
        "price_usd": 1.32,
        "pct_24h": 2.4076,
        "volume_24h": 1986508822.0,
        "last_updated": "2026-11-05T12:05:54.000Z",
        "fetched_at_utc": "2026-11-05T12:06:02+00:00",
        "price_diff_pct": 0.113765642775886,
        "pct_24h_diff": 0.049599999999999866,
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
        "fetched_at_utc": "2026-11-05T12:06:02+00:00",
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
