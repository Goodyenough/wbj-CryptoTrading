---
created: 2026-10-24 20:06:25 CST
tags:
  - crypto
  - trading-system
  - market-scan
scan_id: a44496b9ef0d
report_version: v1
---

# Crypto 市场扫描报告 v1

- 报告时间：2026-10-24 20:06:25 CST
- Run ID：`20261024_120502_d9d27514`
- Run type：`daily_full`
- Data validation mode：`paper`
- 数据来源：SQLite
- 报告版本：v1
- 扫描 ID：a44496b9ef0d
- 数据源：Binance public spot API + CoinGecko/CoinMarketCap cross-check
- 过滤条件：USDT spot; 24h quote volume >= 30,000,000; trades >= 30,000; exclude stables/leveraged tokens; analyze 1h/4h/1d klines
- 默认单笔风险：账户权益的 1.00%

## 限制说明

- 交易信号仍以 Binance 现货公开 K 线为主源；外部数据源用于一致性复核。
- 结果是研究和模拟盘计划，不是确定收益或实盘下单指令。
- 历史长度过滤：候选币至少需要 180 根 1d K 线。
- 数据质量验证池：先验证 score 排名前 min(top_n * 2, 10) 的候选，再按 action + score 补足最终名单。
- 指标截止：2026-10-24T12:05:28.003000+00:00；仅使用此前至少60秒已闭合K线，ticker为扫描时点观测。
- 大盘环境过滤：RISK_OFF; BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。 BTC 7d=-0.5222160850542945; ETH 7d=-1.482954686120308.
- Data cross-validation enabled: Binance primary source plus CoinGecko; CoinMarketCap is checked when an API key is configured.
- CoinMarketCap cross-check skipped: no CMC_API_KEY or COINMARKETCAP_API_KEY configured.
- BMTUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PRICE_DIFF_ERROR] price diff 10.76% exceeds error threshold; [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 2 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- AIUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_IDENTITY_NOT_FOUND] CoinGecko could not map symbol AI to a unique coin id; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- PEPEUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 3 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BNBUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- BTCUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XAUTUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=tether-gold&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ETHUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ethereum&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- SOLUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=solana&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- XRPUSDT validation state DEGRADED: DEGRADED: [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=ripple&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.
- ZECUSDT validation state BLOCKED: BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PROVIDER_RATE_LIMITED] Provider rate limited request for https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids=zcash&price_change_percentage=24h&per_page=1&page=1: HTTP 429; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

## 5 个候选交易计划

| Rank | Coin | Action | Setup | Entry Zone | Stop Loss | TP1 | TP2 / Exit Rule | R/R | Verdict |
|---:|---|---|---|---:|---:|---:|---|---:|---|
| 1 | `BMT` | `WATCH_ONLY` | 涨幅较远，只等深回调 | 0.02731 - 0.03018 | 0.02007 | 0.05118 | 0.05476 或跌破 4h 关键支撑 | 2.59-3.00 | 只观察 |
| 2 | `AI` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 0.01974 - 0.01986 | 0.01852 | 0.02237 | 0.02365 或跌破 4h 关键支撑 | 2.00-3.00 | 只观察 |
| 3 | `PEPE` | `WATCH_ONLY` | 回踩支撑/4h EMA 附近 | 4.3889476e-06 - 4.40317e-06 | 4.187416e-06 | 5.08445e-06 | 5.287828e-06 或跌破 4h 关键支撑 | 3.30-4.27 | 只观察 |
| 4 | `BNB` | `REJECT` | 回踩支撑/4h EMA 附近 | 727.07 - 730.71 | 714.74 | 757.20 | 787.48 或跌破 4h 关键支撑 | 2.00-4.14 | 只观察 |
| 5 | `BTC` | `REJECT` | 回踩支撑/4h EMA 附近 | 80,612.08 - 80,841.21 | 79,244.41 | 84,473.51 | 87,852.45 或跌破 4h 关键支撑 | 2.53-4.81 | 只观察 |

## 数据交叉验证摘要

价格差异以 Binance 当前价为基准；成交量口径不同，Binance 是 USDT 现货成交额，CoinGecko/CoinMarketCap 通常是全市场成交量。

| Rank | Coin | State | Identity | Max Price Diff | Max 24h Diff | Issue Codes | Message |
|---:|---|---|---|---:|---:|---|---|
| 1 | `BMT` | BLOCKED (DATA_ERROR) | UNCONFIRMED | 10.76% | 2.82 pts | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_IDENTITY_AMBIGUOUS, EXTERNAL_PRICE_DIFF_ERROR, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PRICE_DIFF_ERROR] price diff 10.76% exceeds error threshold; [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 2 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 2 | `AI` | BLOCKED (DATA_ERROR) | UNCONFIRMED | n/a | n/a | BINANCE_KLINE_EXTREME_RANGE, EXTERNAL_IDENTITY_NOT_FOUND, EXTERNAL_PROVIDER_SKIPPED | BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_IDENTITY_NOT_FOUND] CoinGecko could not map symbol AI to a unique coin id; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 3 | `PEPE` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.23% | 0.02 pts | EXTERNAL_IDENTITY_AMBIGUOUS, EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 3 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 4 | `BNB` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.12% | 0.03 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |
| 5 | `BTC` | DEGRADED (DATA_WARNING) | UNCONFIRMED | 0.09% | 0.00 pts | EXTERNAL_PROVIDER_SKIPPED | DEGRADED: [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

## 候选币说明

### 1. BMT `BMTUSDT`

![BMTUSDT evidence chart](charts/a44496b9ef0d_BMTUSDT.svg)

- 入选原因：涨幅较远，只等深回调；24h +55.40%，7d +105.89%，4h RSI 63.59，24h 成交额 $47.3M。
- 交易失效条件：跌破 0.0200743 或 4h 收盘重新失守关键支撑。
- 主要风险：距离支撑偏远，不能追市价；24h 振幅较大，回撤风险高；成交量突增，可能是事件驱动；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PRICE_DIFF_ERROR] price diff 10.76% exceeds error threshold; [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 2 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/BMT_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3ABMTUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=BMT)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=BMT)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | BMTUSDT | 0.03461 | +55.40% | $47.3M | 0.00% | 0.00 pts | 2026-10-24T12:05:52+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_ERROR | UNCONFIRMED | yes | bubblemaps | 0.03834 | +52.58% | $216.8M | 10.76% | 2.82 pts | 2026-10-24T12:04:50.000Z | EXTERNAL_IDENTITY_AMBIGUOUS, EXTERNAL_PRICE_DIFF_ERROR | [EXTERNAL_PRICE_DIFF_ERROR] price diff 10.76% exceeds error threshold; [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 2 exact matches; selected highest market-cap rank |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-24T12:05:52+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.03461 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | +55.40% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +105.89% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.02726 | 判断短期趋势支撑 |
| 4h EMA50 | 0.02300 | 判断中期趋势支撑 |
| 1d EMA20 | 0.01975 | 判断日线趋势 |
| 1d EMA50 | 0.01898 | 判断日线趋势 |
| 4h RSI14 | 63.59 | 判断是否过热/过弱 |
| 4h ATR14 | 0.0059035714 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.02038 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 0.05144 | TP/压力参考 |
| 支撑位 | 0.02726 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.02726`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.02731 - 0.03018`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.02007`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `0.05118`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `0.05476`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-22T20:00+00:00 | 0.02727 | 0.02840 | 0.02587 | 0.02620 | $1.7M | 29151 |
| 2026-10-23T00:00+00:00 | 0.02619 | 0.02980 | 0.02595 | 0.02939 | $2.2M | 41891 |
| 2026-10-23T04:00+00:00 | 0.02942 | 0.03015 | 0.02654 | 0.02682 | $2.9M | 49945 |
| 2026-10-23T08:00+00:00 | 0.02681 | 0.02758 | 0.02323 | 0.02476 | $3.7M | 62103 |
| 2026-10-23T12:00+00:00 | 0.02476 | 0.02531 | 0.02287 | 0.02340 | $1.7M | 29696 |
| 2026-10-23T16:00+00:00 | 0.02340 | 0.02400 | 0.02183 | 0.02192 | $1.8M | 27643 |
| 2026-10-23T20:00+00:00 | 0.02194 | 0.02267 | 0.02183 | 0.02252 | $782,000 | 17255 |
| 2026-10-24T00:00+00:00 | 0.02251 | 0.05144 | 0.02247 | 0.04157 | $20.2M | 304322 |
| 2026-10-24T04:00+00:00 | 0.04156 | 0.04678 | 0.03682 | 0.04252 | $14.7M | 216901 |
| 2026-10-24T08:00+00:00 | 0.04257 | 0.04312 | 0.03286 | 0.03461 | $7.5M | 113198 |

### 2. AI `AIUSDT`

![AIUSDT evidence chart](charts/a44496b9ef0d_AIUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -2.46%，7d +0.51%，4h RSI 56.82，24h 成交额 $79.5M。
- 交易失效条件：跌破 0.018518 或 4h 收盘重新失守关键支撑。
- 主要风险：成交量突增，可能是事件驱动；BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；Blocking data-quality issue detected; paper plan creation is not allowed.。
- 数据交叉验证：BLOCKED / DATA_ERROR；身份=UNCONFIRMED；BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_IDENTITY_NOT_FOUND] CoinGecko could not map symbol AI to a unique coin id; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/AI_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3AAIUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=AI)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=AI)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_ERROR | CONFIRMED | yes | AIUSDT | 0.01980 | -2.46% | $79.5M | 0.00% | 0.00 pts | 2026-10-24T12:05:52+00:00 | BINANCE_KLINE_EXTREME_RANGE | [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%. |
| CoinGecko | DATA_ERROR | UNCONFIRMED | yes | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-24T12:05:52+00:00 | EXTERNAL_IDENTITY_NOT_FOUND | CoinGecko could not map symbol AI to a unique coin id |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-24T12:05:52+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 0.01980 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -2.46% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +0.51% | 判断短线趋势是否延续 |
| 4h EMA20 | 0.01989 | 判断短期趋势支撑 |
| 4h EMA50 | 0.01970 | 判断中期趋势支撑 |
| 1d EMA20 | 0.01963 | 判断日线趋势 |
| 1d EMA50 | 0.01934 | 判断日线趋势 |
| 4h RSI14 | 56.82 | 判断是否过热/过弱 |
| 4h ATR14 | 0.00077142857 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 0.01880 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 0.02140 | TP/压力参考 |
| 支撑位 | 0.01970 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `0.01970`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `0.01974 - 0.01986`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `0.01852`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `0.02237`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `0.02365`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-22T20:00+00:00 | 0.02030 | 0.02040 | 0.01930 | 0.01980 | $996,305 | 6275 |
| 2026-10-23T00:00+00:00 | 0.01980 | 0.02080 | 0.01970 | 0.02040 | $1.2M | 8286 |
| 2026-10-23T04:00+00:00 | 0.02050 | 0.02060 | 0.02020 | 0.02030 | $1.1M | 2442 |
| 2026-10-23T08:00+00:00 | 0.02040 | 0.02040 | 0.02020 | 0.02030 | $253,465 | 1408 |
| 2026-10-23T12:00+00:00 | 0.02030 | 0.02060 | 0.02000 | 0.02020 | $2.8M | 12714 |
| 2026-10-23T16:00+00:00 | 0.02020 | 0.02050 | 0.01990 | 0.02000 | $4.5M | 14028 |
| 2026-10-23T20:00+00:00 | 0.02000 | 0.02030 | 0.01990 | 0.02020 | $1.9M | 4760 |
| 2026-10-24T00:00+00:00 | 0.02030 | 0.02040 | 0.02010 | 0.02020 | $2.8M | 2684 |
| 2026-10-24T04:00+00:00 | 0.02020 | 0.02040 | 0.02010 | 0.02030 | $1.7M | 3471 |
| 2026-10-24T08:00+00:00 | 0.02040 | 0.02120 | 0.01970 | 0.01980 | $65.6M | 82952 |

### 3. PEPE `PEPEUSDT`

![PEPEUSDT evidence chart](charts/a44496b9ef0d_PEPEUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -13.58%，7d +11.42%，4h RSI 45.33，24h 成交额 $77.4M。
- 交易失效条件：跌破 4.187416e-06 或 4h 收盘重新失守关键支撑。
- 主要风险：BTC/ETH 大盘环境未确认强势，山寨币买入信号降级；24h 动量未确认；External validation is degraded; this candidate is not a clean data sample.；Paper mode allows degraded validation; candidate is excluded from clean-data samples.。
- 数据交叉验证：DEGRADED / DATA_WARNING；身份=UNCONFIRMED；DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 3 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.

#### 可点击人工验证

- [Binance 交易页](https://www.binance.com/en/trade/PEPE_USDT)
- [TradingView 图表](https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT)
- [CoinGecko 搜索](https://www.coingecko.com/en/search?query=PEPE)
- [CoinMarketCap 搜索](https://coinmarketcap.com/search/?q=PEPE)

#### 多数据源对照

| Source | Status | Identity | Blocking | Asset ID | Price | 24h Change | 24h Volume | Price Diff | 24h Diff | Updated | Issue Codes | Message |
|---|---|---|---:|---|---:|---:|---:|---:|---:|---|---|---|
| Binance | DATA_OK | CONFIRMED | no | PEPEUSDT | 4.39e-06 | -13.58% | $77.4M | 0.00% | 0.00 pts | 2026-10-24T12:05:52+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_WARNING | UNCONFIRMED | no | pepe | 4.38e-06 | -13.60% | $489.3M | 0.23% | 0.02 pts | 2026-10-24T12:04:50.000Z | EXTERNAL_IDENTITY_AMBIGUOUS | [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 3 exact matches; selected highest market-cap rank |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-24T12:05:52+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 4.39e-06 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -13.58% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +11.42% | 判断短线趋势是否延续 |
| 4h EMA20 | 4.5290905e-06 | 判断短期趋势支撑 |
| 4h EMA50 | 4.3801873e-06 | 判断中期趋势支撑 |
| 1d EMA20 | 4.2383328e-06 | 判断日线趋势 |
| 1d EMA50 | 4.0278899e-06 | 判断日线趋势 |
| 4h RSI14 | 45.33 | 判断是否过热/过弱 |
| 4h ATR14 | 1.8142857e-07 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 4.31e-06 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 5.11e-06 | TP/压力参考 |
| 支撑位 | 4.3801873e-06 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `4.3801873e-06`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `4.3889476e-06 - 4.40317e-06`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `4.187416e-06`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `5.08445e-06`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `5.287828e-06`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-22T20:00+00:00 | 4.4e-06 | 4.42e-06 | 4.36e-06 | 4.4e-06 | $3.3M | 12252 |
| 2026-10-23T00:00+00:00 | 4.4e-06 | 4.54e-06 | 4.38e-06 | 4.5e-06 | $6.5M | 23234 |
| 2026-10-23T04:00+00:00 | 4.51e-06 | 4.65e-06 | 4.49e-06 | 4.63e-06 | $8.0M | 23471 |
| 2026-10-23T08:00+00:00 | 4.64e-06 | 5.11e-06 | 4.62e-06 | 5.07e-06 | $44.1M | 119130 |
| 2026-10-23T12:00+00:00 | 5.06e-06 | 5.11e-06 | 4.79e-06 | 4.87e-06 | $33.6M | 82638 |
| 2026-10-23T16:00+00:00 | 4.87e-06 | 4.88e-06 | 4.65e-06 | 4.7e-06 | $11.8M | 30386 |
| 2026-10-23T20:00+00:00 | 4.7e-06 | 4.71e-06 | 4.5e-06 | 4.57e-06 | $8.0M | 23390 |
| 2026-10-24T00:00+00:00 | 4.57e-06 | 4.6e-06 | 4.51e-06 | 4.58e-06 | $4.7M | 16235 |
| 2026-10-24T04:00+00:00 | 4.58e-06 | 4.61e-06 | 4.4e-06 | 4.41e-06 | $7.7M | 28633 |
| 2026-10-24T08:00+00:00 | 4.42e-06 | 4.43e-06 | 4.31e-06 | 4.39e-06 | $12.4M | 30967 |

### 4. BNB `BNBUSDT`

![BNBUSDT evidence chart](charts/a44496b9ef0d_BNBUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -2.11%，7d +1.74%，4h RSI 39.01，24h 成交额 $90.4M。
- 交易失效条件：跌破 714.7357 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | BNBUSDT | 731.76 | -2.11% | $90.4M | 0.00% | 0.00 pts | 2026-10-24T12:05:52+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | binancecoin | 730.85 | -2.08% | $823.3M | 0.12% | 0.03 pts | 2026-10-24T12:04:50.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-24T12:05:52+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 731.76 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -2.11% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | +1.74% | 判断短线趋势是否延续 |
| 4h EMA20 | 738.25 | 判断短期趋势支撑 |
| 4h EMA50 | 736.92 | 判断中期趋势支撑 |
| 1d EMA20 | 741.76 | 判断日线趋势 |
| 1d EMA50 | 733.61 | 判断日线趋势 |
| 4h RSI14 | 39.01 | 判断是否过热/过弱 |
| 4h ATR14 | 7.2664 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 725.62 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 751.86 | TP/压力参考 |
| 支撑位 | 725.62 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `725.62`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `727.07 - 730.71`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `714.74`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `757.20`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `787.48`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-22T20:00+00:00 | 731.93 | 733.22 | 729.29 | 731.28 | $4.4M | 46551 |
| 2026-10-23T00:00+00:00 | 731.28 | 741.00 | 730.10 | 739.92 | $9.8M | 62854 |
| 2026-10-23T04:00+00:00 | 739.93 | 746.57 | 738.53 | 744.82 | $15.8M | 71693 |
| 2026-10-23T08:00+00:00 | 744.83 | 749.27 | 743.16 | 747.70 | $27.4M | 98473 |
| 2026-10-23T12:00+00:00 | 747.71 | 750.50 | 743.00 | 748.45 | $20.1M | 118946 |
| 2026-10-23T16:00+00:00 | 748.45 | 749.15 | 740.00 | 741.53 | $15.3M | 95385 |
| 2026-10-23T20:00+00:00 | 741.53 | 743.56 | 733.10 | 739.59 | $17.3M | 65865 |
| 2026-10-24T00:00+00:00 | 739.59 | 741.53 | 734.00 | 739.97 | $8.6M | 85313 |
| 2026-10-24T04:00+00:00 | 739.97 | 741.41 | 735.34 | 735.63 | $14.7M | 52365 |
| 2026-10-24T08:00+00:00 | 735.63 | 736.15 | 731.00 | 731.76 | $15.1M | 75666 |

### 5. BTC `BTCUSDT`

![BTCUSDT evidence chart](charts/a44496b9ef0d_BTCUSDT.svg)

- 入选原因：回踩支撑/4h EMA 附近；24h -1.29%，7d -1.13%，4h RSI 17.38，24h 成交额 $922.7M。
- 交易失效条件：跌破 79244.412 或 4h 收盘重新失守关键支撑。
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
| Binance | DATA_OK | CONFIRMED | no | BTCUSDT | 80,599.41 | -1.29% | $922.7M | 0.00% | 0.00 pts | 2026-10-24T12:05:52+00:00 | none | Primary market data source passed health checks. |
| CoinGecko | DATA_OK | CONFIRMED | no | bitcoin | 80,527.00 | -1.30% | $22.06B | 0.09% | 0.00 pts | 2026-10-24T12:04:50.000Z | none | External source agrees with Binance within thresholds. |
| CoinMarketCap | DATA_SKIPPED | NOT_CHECKED | no | n/a | n/a | n/a | n/a | n/a | n/a | 2026-10-24T12:05:52+00:00 | EXTERNAL_PROVIDER_SKIPPED | Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured. |

#### 指标证据

| 指标 | 数值 | 人工核对用途 |
|---|---:|---|
| 当前价 | 80,599.41 | 与 Binance/TradingView 当前价格对照 |
| 24h 涨跌 | -1.29% | 与交易所 24h 涨跌对照 |
| 7d 涨跌 | -1.13% | 判断短线趋势是否延续 |
| 4h EMA20 | 81,688.91 | 判断短期趋势支撑 |
| 4h EMA50 | 82,106.46 | 判断中期趋势支撑 |
| 1d EMA20 | 82,490.81 | 判断日线趋势 |
| 1d EMA50 | 80,869.25 | 判断日线趋势 |
| 4h RSI14 | 17.38 | 判断是否过热/过弱 |
| 4h ATR14 | 650.25 | 推导止损和入场缓冲 |
| 最近 18 根 4h 最低点 | 80,451.18 | 支撑/止损参考 |
| 最近 36 根 4h 最高点 | 84,898.00 | TP/压力参考 |
| 支撑位 | 80,451.18 | 入场区间推导基础 |

#### 交易计划推导

- 支撑位 = 最近低点、4h EMA20、4h EMA50、1d EMA20 中不高于当前价的最高有效支撑 = `80,451.18`。
- 入场区间 = 支撑位附近 + ATR 缓冲 = `80,612.08 - 80,841.21`。
- 止损 = min(最近 18 根 4h 最低点 * 0.985, 入场中位价 - 1.15 * ATR14) = `79,244.41`。
- TP1 = max(最近 36 根 4h 最高点 * 0.995, 入场中位价 + 2R) = `84,473.51`。
- TP2 = max(入场中位价 + 3R, TP1 * 1.04) = `87,852.45`。

#### 最近 10 根 4h K线

| UTC 开盘时间 | Open | High | Low | Close | Quote Volume | Trades |
|---|---:|---:|---:|---:|---:|---:|
| 2026-10-22T20:00+00:00 | 81,494.40 | 81,568.01 | 81,200.00 | 81,416.09 | $98.0M | 257857 |
| 2026-10-23T00:00+00:00 | 81,416.09 | 82,033.84 | 81,118.42 | 81,889.32 | $237.2M | 539326 |
| 2026-10-23T04:00+00:00 | 81,889.32 | 81,982.54 | 81,542.01 | 81,579.52 | $111.5M | 285674 |
| 2026-10-23T08:00+00:00 | 81,579.52 | 81,914.83 | 81,550.09 | 81,726.10 | $122.5M | 274056 |
| 2026-10-23T12:00+00:00 | 81,726.09 | 82,060.88 | 81,099.00 | 81,692.01 | $257.6M | 630691 |
| 2026-10-23T16:00+00:00 | 81,692.01 | 81,846.26 | 81,250.01 | 81,282.33 | $112.3M | 264164 |
| 2026-10-23T20:00+00:00 | 81,282.33 | 81,500.00 | 80,513.00 | 81,189.43 | $175.5M | 214472 |
| 2026-10-24T00:00+00:00 | 81,189.44 | 81,213.64 | 80,601.99 | 80,977.92 | $102.6M | 199927 |
| 2026-10-24T04:00+00:00 | 80,977.92 | 81,097.47 | 80,696.00 | 80,732.01 | $165.1M | 165213 |
| 2026-10-24T08:00+00:00 | 80,732.01 | 80,828.91 | 80,451.18 | 80,599.41 | $110.8M | 190349 |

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
    "symbol": "BMTUSDT",
    "base_asset": "BMT",
    "price": 0.03461,
    "score": 52.63682295895444,
    "setup": "涨幅较远，只等深回调",
    "verdict": "只观察",
    "entry_low": 0.02731160367863315,
    "entry_high": 0.03018232142857143,
    "stop_loss": 0.0200743,
    "take_profit_1": 0.0511828,
    "take_profit_2": 0.054764950214409164,
    "risk_reward_1": 2.5869607295026977,
    "risk_reward_2": 3.0000000000000004,
    "pct_24h": 55.395,
    "pct_3d": 39.61274707543365,
    "pct_7d": 105.8893515764426,
    "quote_volume_24h": 47285630.429101,
    "trades_24h": 717883,
    "high_low_range_24h": 135.63902885936784,
    "rsi_1h": 66.31186801490155,
    "rsi_4h": 63.58877721943049,
    "ema20_4h": 0.02725708949963388,
    "ema50_4h": 0.023000823084003356,
    "ema20_1d": 0.01975413346170296,
    "ema50_1d": 0.01898238074978072,
    "atr_4h": 0.005903571428571429,
    "macd_hist_4h": 0.0013017455296362658,
    "volume_ratio_24h": 5.486303645751238,
    "support_level": 0.02725708949963388,
    "recent_low_4h_18": 0.02038,
    "recent_high_4h_36": 0.05144,
    "distance_to_support_pct": 26.976139548813105,
    "binance_trade_url": "https://www.binance.com/en/trade/BMT_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABMTUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BMT",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BMT",
    "invalidation": "跌破 0.0200743 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-18T12:00+00:00",
        "open": 0.01642,
        "high": 0.01648,
        "low": 0.01609,
        "close": 0.01615,
        "quote_volume": 25617.757848,
        "trades": 708
      },
      {
        "open_time_utc": "2026-10-18T16:00+00:00",
        "open": 0.01613,
        "high": 0.01622,
        "low": 0.0159,
        "close": 0.01595,
        "quote_volume": 50676.934864,
        "trades": 1240
      },
      {
        "open_time_utc": "2026-10-18T20:00+00:00",
        "open": 0.01597,
        "high": 0.01648,
        "low": 0.01564,
        "close": 0.01646,
        "quote_volume": 34691.364958,
        "trades": 942
      },
      {
        "open_time_utc": "2026-10-19T00:00+00:00",
        "open": 0.01647,
        "high": 0.01671,
        "low": 0.01645,
        "close": 0.01654,
        "quote_volume": 11424.603785,
        "trades": 432
      },
      {
        "open_time_utc": "2026-10-19T04:00+00:00",
        "open": 0.01654,
        "high": 0.01668,
        "low": 0.01651,
        "close": 0.01663,
        "quote_volume": 6387.016592,
        "trades": 267
      },
      {
        "open_time_utc": "2026-10-19T08:00+00:00",
        "open": 0.01664,
        "high": 0.01673,
        "low": 0.01633,
        "close": 0.01636,
        "quote_volume": 16968.663782,
        "trades": 613
      },
      {
        "open_time_utc": "2026-10-19T12:00+00:00",
        "open": 0.01636,
        "high": 0.01682,
        "low": 0.01636,
        "close": 0.0167,
        "quote_volume": 37630.173678,
        "trades": 1664
      },
      {
        "open_time_utc": "2026-10-19T16:00+00:00",
        "open": 0.01671,
        "high": 0.01744,
        "low": 0.01655,
        "close": 0.01707,
        "quote_volume": 534131.936843,
        "trades": 13431
      },
      {
        "open_time_utc": "2026-10-19T20:00+00:00",
        "open": 0.01706,
        "high": 0.0183,
        "low": 0.01676,
        "close": 0.01789,
        "quote_volume": 428799.104621,
        "trades": 14720
      },
      {
        "open_time_utc": "2026-10-20T00:00+00:00",
        "open": 0.0179,
        "high": 0.01811,
        "low": 0.01724,
        "close": 0.01739,
        "quote_volume": 302970.787807,
        "trades": 9567
      },
      {
        "open_time_utc": "2026-10-20T04:00+00:00",
        "open": 0.01739,
        "high": 0.01781,
        "low": 0.01711,
        "close": 0.01756,
        "quote_volume": 225162.726469,
        "trades": 5121
      },
      {
        "open_time_utc": "2026-10-20T08:00+00:00",
        "open": 0.01755,
        "high": 0.01965,
        "low": 0.01739,
        "close": 0.0185,
        "quote_volume": 2595808.512471,
        "trades": 60590
      },
      {
        "open_time_utc": "2026-10-20T12:00+00:00",
        "open": 0.0185,
        "high": 0.02182,
        "low": 0.01841,
        "close": 0.02108,
        "quote_volume": 4065837.496979,
        "trades": 69917
      },
      {
        "open_time_utc": "2026-10-20T16:00+00:00",
        "open": 0.02111,
        "high": 0.022,
        "low": 0.01923,
        "close": 0.01956,
        "quote_volume": 2072339.450224,
        "trades": 33796
      },
      {
        "open_time_utc": "2026-10-20T20:00+00:00",
        "open": 0.0196,
        "high": 0.01988,
        "low": 0.0192,
        "close": 0.01935,
        "quote_volume": 577388.501822,
        "trades": 9479
      },
      {
        "open_time_utc": "2026-10-21T00:00+00:00",
        "open": 0.01937,
        "high": 0.02122,
        "low": 0.01899,
        "close": 0.02045,
        "quote_volume": 1029492.867559,
        "trades": 14443
      },
      {
        "open_time_utc": "2026-10-21T04:00+00:00",
        "open": 0.02045,
        "high": 0.02182,
        "low": 0.0197,
        "close": 0.02005,
        "quote_volume": 1474223.382625,
        "trades": 21670
      },
      {
        "open_time_utc": "2026-10-21T08:00+00:00",
        "open": 0.02006,
        "high": 0.0259,
        "low": 0.01978,
        "close": 0.02509,
        "quote_volume": 4543986.937201,
        "trades": 55958
      },
      {
        "open_time_utc": "2026-10-21T12:00+00:00",
        "open": 0.02511,
        "high": 0.02608,
        "low": 0.02172,
        "close": 0.02206,
        "quote_volume": 4300947.312487,
        "trades": 56525
      },
      {
        "open_time_utc": "2026-10-21T16:00+00:00",
        "open": 0.02206,
        "high": 0.02297,
        "low": 0.02132,
        "close": 0.02149,
        "quote_volume": 1488641.911638,
        "trades": 31617
      },
      {
        "open_time_utc": "2026-10-21T20:00+00:00",
        "open": 0.02149,
        "high": 0.02253,
        "low": 0.02131,
        "close": 0.02192,
        "quote_volume": 1388828.02553,
        "trades": 28497
      },
      {
        "open_time_utc": "2026-10-22T00:00+00:00",
        "open": 0.02194,
        "high": 0.02489,
        "low": 0.02153,
        "close": 0.02163,
        "quote_volume": 3217584.968048,
        "trades": 48921
      },
      {
        "open_time_utc": "2026-10-22T04:00+00:00",
        "open": 0.02164,
        "high": 0.02252,
        "low": 0.02038,
        "close": 0.02067,
        "quote_volume": 1632321.797637,
        "trades": 26264
      },
      {
        "open_time_utc": "2026-10-22T08:00+00:00",
        "open": 0.02066,
        "high": 0.02267,
        "low": 0.02066,
        "close": 0.02259,
        "quote_volume": 1956273.63315,
        "trades": 38549
      },
      {
        "open_time_utc": "2026-10-22T12:00+00:00",
        "open": 0.0226,
        "high": 0.02775,
        "low": 0.02253,
        "close": 0.02687,
        "quote_volume": 4351080.979924,
        "trades": 74353
      },
      {
        "open_time_utc": "2026-10-22T16:00+00:00",
        "open": 0.02687,
        "high": 0.02956,
        "low": 0.02526,
        "close": 0.02725,
        "quote_volume": 4164399.678179,
        "trades": 63929
      },
      {
        "open_time_utc": "2026-10-22T20:00+00:00",
        "open": 0.02727,
        "high": 0.0284,
        "low": 0.02587,
        "close": 0.0262,
        "quote_volume": 1666660.268799,
        "trades": 29151
      },
      {
        "open_time_utc": "2026-10-23T00:00+00:00",
        "open": 0.02619,
        "high": 0.0298,
        "low": 0.02595,
        "close": 0.02939,
        "quote_volume": 2216296.947312,
        "trades": 41891
      },
      {
        "open_time_utc": "2026-10-23T04:00+00:00",
        "open": 0.02942,
        "high": 0.03015,
        "low": 0.02654,
        "close": 0.02682,
        "quote_volume": 2943694.86496,
        "trades": 49945
      },
      {
        "open_time_utc": "2026-10-23T08:00+00:00",
        "open": 0.02681,
        "high": 0.02758,
        "low": 0.02323,
        "close": 0.02476,
        "quote_volume": 3684663.174742,
        "trades": 62103
      },
      {
        "open_time_utc": "2026-10-23T12:00+00:00",
        "open": 0.02476,
        "high": 0.02531,
        "low": 0.02287,
        "close": 0.0234,
        "quote_volume": 1744292.631402,
        "trades": 29696
      },
      {
        "open_time_utc": "2026-10-23T16:00+00:00",
        "open": 0.0234,
        "high": 0.024,
        "low": 0.02183,
        "close": 0.02192,
        "quote_volume": 1837728.540284,
        "trades": 27643
      },
      {
        "open_time_utc": "2026-10-23T20:00+00:00",
        "open": 0.02194,
        "high": 0.02267,
        "low": 0.02183,
        "close": 0.02252,
        "quote_volume": 782000.027768,
        "trades": 17255
      },
      {
        "open_time_utc": "2026-10-24T00:00+00:00",
        "open": 0.02251,
        "high": 0.05144,
        "low": 0.02247,
        "close": 0.04157,
        "quote_volume": 20224121.268006,
        "trades": 304322
      },
      {
        "open_time_utc": "2026-10-24T04:00+00:00",
        "open": 0.04156,
        "high": 0.04678,
        "low": 0.03682,
        "close": 0.04252,
        "quote_volume": 14652832.722479,
        "trades": 216901
      },
      {
        "open_time_utc": "2026-10-24T08:00+00:00",
        "open": 0.04257,
        "high": 0.04312,
        "low": 0.03286,
        "close": 0.03461,
        "quote_volume": 7520873.834625,
        "trades": 113198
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
    "data_quality_message": "BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_PRICE_DIFF_ERROR] price diff 10.76% exceeds error threshold; [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 2 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_ERROR",
        "provider_asset_id": "BMTUSDT",
        "provider_symbol": "BMTUSDT",
        "price_usd": 0.03461,
        "pct_24h": 55.395,
        "volume_24h": 47285630.429101,
        "last_updated": null,
        "fetched_at_utc": "2026-10-24T12:05:52+00:00",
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
              "symbol": "BMTUSDT",
              "interval": "1h",
              "row_index": 158,
              "open_time": 1792807200000,
              "range_pct": 78.13765182186233
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "BMTUSDT",
              "interval": "4h",
              "row_index": 117,
              "open_time": 1792800000000,
              "range_pct": 128.9274588340009
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "BMTUSDT",
              "interval": "1d",
              "row_index": 104,
              "open_time": 1786233600000,
              "range_pct": 215.44342507645257
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "BMTUSDT",
              "interval": "1d",
              "row_index": 105,
              "open_time": 1786320000000,
              "range_pct": 95.03577817531306
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "BMTUSDT",
              "interval": "1d",
              "row_index": 107,
              "open_time": 1786492800000,
              "range_pct": 48.82600842865743
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "BMTUSDT",
              "interval": "1d",
              "row_index": 120,
              "open_time": 1787616000000,
              "range_pct": 66.59919028340082
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "BMTUSDT",
              "interval": "1d",
              "row_index": 122,
              "open_time": 1787788800000,
              "range_pct": 54.19847328244274
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "BMTUSDT",
              "interval": "1d",
              "row_index": 178,
              "open_time": 1792627200000,
              "range_pct": 45.044160942100106
            }
          }
        ]
      },
      {
        "provider": "CoinGecko",
        "status": "DATA_ERROR",
        "provider_asset_id": "bubblemaps",
        "provider_symbol": "BMT",
        "price_usd": 0.03833514,
        "pct_24h": 52.5761,
        "volume_24h": 216829139.0,
        "last_updated": "2026-10-24T12:04:50.000Z",
        "fetched_at_utc": "2026-10-24T12:05:52+00:00",
        "price_diff_pct": 10.763189829529022,
        "pct_24h_diff": 2.8189000000000064,
        "volume_note": "CoinGecko total market volume; not the same venue scope as Binance quoteVolume.",
        "message": "[EXTERNAL_PRICE_DIFF_ERROR] price diff 10.76% exceeds error threshold; [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 2 exact matches; selected highest market-cap rank",
        "blocking": true,
        "identity_status": "UNCONFIRMED",
        "issues": [
          {
            "provider": "CoinGecko",
            "code": "EXTERNAL_PRICE_DIFF_ERROR",
            "severity": "ERROR",
            "blocking": true,
            "message": "price diff 10.76% exceeds error threshold",
            "context": {
              "price_diff_pct": 10.763189829529022
            }
          },
          {
            "provider": "CoinGecko",
            "code": "EXTERNAL_IDENTITY_AMBIGUOUS",
            "severity": "WARNING",
            "blocking": false,
            "message": "CoinGecko symbol mapping has 2 exact matches; selected highest market-cap rank",
            "context": {}
          }
        ]
      },
      {
        "provider": "CoinMarketCap",
        "status": "DATA_SKIPPED",
        "provider_asset_id": null,
        "provider_symbol": "BMT",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-10-24T12:05:52+00:00",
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
          "symbol": "BMTUSDT",
          "interval": "1h",
          "row_index": 158,
          "open_time": 1792807200000,
          "range_pct": 78.13765182186233
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "BMTUSDT",
          "interval": "4h",
          "row_index": 117,
          "open_time": 1792800000000,
          "range_pct": 128.9274588340009
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "BMTUSDT",
          "interval": "1d",
          "row_index": 104,
          "open_time": 1786233600000,
          "range_pct": 215.44342507645257
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "BMTUSDT",
          "interval": "1d",
          "row_index": 105,
          "open_time": 1786320000000,
          "range_pct": 95.03577817531306
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "BMTUSDT",
          "interval": "1d",
          "row_index": 107,
          "open_time": 1786492800000,
          "range_pct": 48.82600842865743
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "BMTUSDT",
          "interval": "1d",
          "row_index": 120,
          "open_time": 1787616000000,
          "range_pct": 66.59919028340082
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "BMTUSDT",
          "interval": "1d",
          "row_index": 122,
          "open_time": 1787788800000,
          "range_pct": 54.19847328244274
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "BMTUSDT",
          "interval": "1d",
          "row_index": 178,
          "open_time": 1792627200000,
          "range_pct": 45.044160942100106
        }
      },
      {
        "provider": "CoinGecko",
        "code": "EXTERNAL_PRICE_DIFF_ERROR",
        "severity": "ERROR",
        "blocking": true,
        "message": "price diff 10.76% exceeds error threshold",
        "context": {
          "price_diff_pct": 10.763189829529022
        }
      },
      {
        "provider": "CoinGecko",
        "code": "EXTERNAL_IDENTITY_AMBIGUOUS",
        "severity": "WARNING",
        "blocking": false,
        "message": "CoinGecko symbol mapping has 2 exact matches; selected highest market-cap rank",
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
    "rank": 2,
    "symbol": "AIUSDT",
    "base_asset": "AI",
    "price": 0.0198,
    "score": 24.20641657103282,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 0.019741382888667856,
    "entry_high": 0.0198594,
    "stop_loss": 0.018518,
    "take_profit_1": 0.022365174333001784,
    "take_profit_2": 0.023647565777335712,
    "risk_reward_1": 2.0,
    "risk_reward_2": 3.0,
    "pct_24h": -2.463,
    "pct_3d": 2.590673575129543,
    "pct_7d": 0.5076142131979822,
    "quote_volume_24h": 79504309.94613,
    "trades_24h": 120967,
    "high_low_range_24h": 7.614213197969555,
    "rsi_1h": 36.363636363636445,
    "rsi_4h": 56.81818181818187,
    "ema20_4h": 0.019894471815884242,
    "ema50_4h": 0.019701978930806243,
    "ema20_1d": 0.01963182179743025,
    "ema50_1d": 0.01933832600584902,
    "atr_4h": 0.0007714285714285717,
    "macd_hist_4h": -6.363070237172801e-06,
    "volume_ratio_24h": 5.417477703714444,
    "support_level": 0.019701978930806243,
    "recent_low_4h_18": 0.0188,
    "recent_high_4h_36": 0.0214,
    "distance_to_support_pct": 0.4975189017205395,
    "binance_trade_url": "https://www.binance.com/en/trade/AI_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3AAIUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=AI",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=AI",
    "invalidation": "跌破 0.018518 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-18T12:00+00:00",
        "open": 0.0194,
        "high": 0.0195,
        "low": 0.0189,
        "close": 0.0191,
        "quote_volume": 90429.7539,
        "trades": 503
      },
      {
        "open_time_utc": "2026-10-18T16:00+00:00",
        "open": 0.0191,
        "high": 0.0196,
        "low": 0.0189,
        "close": 0.0189,
        "quote_volume": 100897.06237,
        "trades": 706
      },
      {
        "open_time_utc": "2026-10-18T20:00+00:00",
        "open": 0.0189,
        "high": 0.0194,
        "low": 0.0188,
        "close": 0.0194,
        "quote_volume": 42150.67788,
        "trades": 449
      },
      {
        "open_time_utc": "2026-10-19T00:00+00:00",
        "open": 0.0193,
        "high": 0.0196,
        "low": 0.0192,
        "close": 0.0192,
        "quote_volume": 28215.64732,
        "trades": 482
      },
      {
        "open_time_utc": "2026-10-19T04:00+00:00",
        "open": 0.0192,
        "high": 0.0194,
        "low": 0.0189,
        "close": 0.019,
        "quote_volume": 44844.00158,
        "trades": 650
      },
      {
        "open_time_utc": "2026-10-19T08:00+00:00",
        "open": 0.019,
        "high": 0.0193,
        "low": 0.0189,
        "close": 0.0191,
        "quote_volume": 28910.8849,
        "trades": 304
      },
      {
        "open_time_utc": "2026-10-19T12:00+00:00",
        "open": 0.0191,
        "high": 0.0192,
        "low": 0.0187,
        "close": 0.0188,
        "quote_volume": 47189.04882,
        "trades": 614
      },
      {
        "open_time_utc": "2026-10-19T16:00+00:00",
        "open": 0.0188,
        "high": 0.0193,
        "low": 0.0187,
        "close": 0.0188,
        "quote_volume": 41550.00826,
        "trades": 402
      },
      {
        "open_time_utc": "2026-10-19T20:00+00:00",
        "open": 0.0189,
        "high": 0.0191,
        "low": 0.0186,
        "close": 0.0191,
        "quote_volume": 44774.89497,
        "trades": 468
      },
      {
        "open_time_utc": "2026-10-20T00:00+00:00",
        "open": 0.019,
        "high": 0.0191,
        "low": 0.0188,
        "close": 0.0191,
        "quote_volume": 28120.72709,
        "trades": 263
      },
      {
        "open_time_utc": "2026-10-20T04:00+00:00",
        "open": 0.0191,
        "high": 0.0192,
        "low": 0.0189,
        "close": 0.0189,
        "quote_volume": 14788.91272,
        "trades": 211
      },
      {
        "open_time_utc": "2026-10-20T08:00+00:00",
        "open": 0.0189,
        "high": 0.0191,
        "low": 0.0187,
        "close": 0.0187,
        "quote_volume": 31929.40239,
        "trades": 289
      },
      {
        "open_time_utc": "2026-10-20T12:00+00:00",
        "open": 0.0187,
        "high": 0.0195,
        "low": 0.0187,
        "close": 0.0191,
        "quote_volume": 57760.221,
        "trades": 617
      },
      {
        "open_time_utc": "2026-10-20T16:00+00:00",
        "open": 0.0192,
        "high": 0.0193,
        "low": 0.0191,
        "close": 0.0191,
        "quote_volume": 22020.61816,
        "trades": 247
      },
      {
        "open_time_utc": "2026-10-20T20:00+00:00",
        "open": 0.0191,
        "high": 0.0193,
        "low": 0.019,
        "close": 0.0192,
        "quote_volume": 18768.3169,
        "trades": 242
      },
      {
        "open_time_utc": "2026-10-21T00:00+00:00",
        "open": 0.019,
        "high": 0.0193,
        "low": 0.019,
        "close": 0.0191,
        "quote_volume": 17004.93331,
        "trades": 202
      },
      {
        "open_time_utc": "2026-10-21T04:00+00:00",
        "open": 0.0191,
        "high": 0.0195,
        "low": 0.0191,
        "close": 0.0194,
        "quote_volume": 21860.81976,
        "trades": 224
      },
      {
        "open_time_utc": "2026-10-21T08:00+00:00",
        "open": 0.0194,
        "high": 0.0195,
        "low": 0.019,
        "close": 0.0193,
        "quote_volume": 49425.46139,
        "trades": 404
      },
      {
        "open_time_utc": "2026-10-21T12:00+00:00",
        "open": 0.0193,
        "high": 0.0195,
        "low": 0.0191,
        "close": 0.0193,
        "quote_volume": 56919.49419,
        "trades": 676
      },
      {
        "open_time_utc": "2026-10-21T16:00+00:00",
        "open": 0.0193,
        "high": 0.0198,
        "low": 0.0193,
        "close": 0.0194,
        "quote_volume": 50805.17049,
        "trades": 589
      },
      {
        "open_time_utc": "2026-10-21T20:00+00:00",
        "open": 0.0194,
        "high": 0.0196,
        "low": 0.0194,
        "close": 0.0194,
        "quote_volume": 11374.47997,
        "trades": 136
      },
      {
        "open_time_utc": "2026-10-22T00:00+00:00",
        "open": 0.0195,
        "high": 0.0196,
        "low": 0.0191,
        "close": 0.0192,
        "quote_volume": 35379.86219,
        "trades": 385
      },
      {
        "open_time_utc": "2026-10-22T04:00+00:00",
        "open": 0.0193,
        "high": 0.0193,
        "low": 0.0189,
        "close": 0.0189,
        "quote_volume": 40538.5749,
        "trades": 318
      },
      {
        "open_time_utc": "2026-10-22T08:00+00:00",
        "open": 0.019,
        "high": 0.0214,
        "low": 0.0188,
        "close": 0.02,
        "quote_volume": 76274647.92809,
        "trades": 98719
      },
      {
        "open_time_utc": "2026-10-22T12:00+00:00",
        "open": 0.0201,
        "high": 0.0206,
        "low": 0.02,
        "close": 0.0205,
        "quote_volume": 6241128.6788,
        "trades": 21133
      },
      {
        "open_time_utc": "2026-10-22T16:00+00:00",
        "open": 0.0205,
        "high": 0.0207,
        "low": 0.02,
        "close": 0.0203,
        "quote_volume": 583404.07871,
        "trades": 4624
      },
      {
        "open_time_utc": "2026-10-22T20:00+00:00",
        "open": 0.0203,
        "high": 0.0204,
        "low": 0.0193,
        "close": 0.0198,
        "quote_volume": 996304.925,
        "trades": 6275
      },
      {
        "open_time_utc": "2026-10-23T00:00+00:00",
        "open": 0.0198,
        "high": 0.0208,
        "low": 0.0197,
        "close": 0.0204,
        "quote_volume": 1150531.79719,
        "trades": 8286
      },
      {
        "open_time_utc": "2026-10-23T04:00+00:00",
        "open": 0.0205,
        "high": 0.0206,
        "low": 0.0202,
        "close": 0.0203,
        "quote_volume": 1081474.88483,
        "trades": 2442
      },
      {
        "open_time_utc": "2026-10-23T08:00+00:00",
        "open": 0.0204,
        "high": 0.0204,
        "low": 0.0202,
        "close": 0.0203,
        "quote_volume": 253465.44615,
        "trades": 1408
      },
      {
        "open_time_utc": "2026-10-23T12:00+00:00",
        "open": 0.0203,
        "high": 0.0206,
        "low": 0.02,
        "close": 0.0202,
        "quote_volume": 2783236.03258,
        "trades": 12714
      },
      {
        "open_time_utc": "2026-10-23T16:00+00:00",
        "open": 0.0202,
        "high": 0.0205,
        "low": 0.0199,
        "close": 0.02,
        "quote_volume": 4545639.82991,
        "trades": 14028
      },
      {
        "open_time_utc": "2026-10-23T20:00+00:00",
        "open": 0.02,
        "high": 0.0203,
        "low": 0.0199,
        "close": 0.0202,
        "quote_volume": 1883703.6119,
        "trades": 4760
      },
      {
        "open_time_utc": "2026-10-24T00:00+00:00",
        "open": 0.0203,
        "high": 0.0204,
        "low": 0.0201,
        "close": 0.0202,
        "quote_volume": 2840302.49704,
        "trades": 2684
      },
      {
        "open_time_utc": "2026-10-24T04:00+00:00",
        "open": 0.0202,
        "high": 0.0204,
        "low": 0.0201,
        "close": 0.0203,
        "quote_volume": 1749664.65878,
        "trades": 3471
      },
      {
        "open_time_utc": "2026-10-24T08:00+00:00",
        "open": 0.0204,
        "high": 0.0212,
        "low": 0.0197,
        "close": 0.0198,
        "quote_volume": 65622366.89873,
        "trades": 82952
      }
    ],
    "risks": [
      "成交量突增，可能是事件驱动",
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "24h 动量未确认",
      "Blocking data-quality issue detected; paper plan creation is not allowed."
    ],
    "data_quality_status": "DATA_ERROR",
    "data_quality_message": "BLOCKED: [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [EXTERNAL_IDENTITY_NOT_FOUND] CoinGecko could not map symbol AI to a unique coin id; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_ERROR",
        "provider_asset_id": "AIUSDT",
        "provider_symbol": "AIUSDT",
        "price_usd": 0.0198,
        "pct_24h": -2.463,
        "volume_24h": 79504309.94613,
        "last_updated": null,
        "fetched_at_utc": "2026-10-24T12:05:52+00:00",
        "price_diff_pct": 0.0,
        "pct_24h_diff": 0.0,
        "volume_note": "Binance USDT spot 24h quoteVolume.",
        "message": "[BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.; [BINANCE_KLINE_EXTREME_RANGE] Binance candle range exceeds 40%.",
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
              "symbol": "AIUSDT",
              "interval": "1d",
              "row_index": 2,
              "open_time": 1777420800000,
              "range_pct": 81.60919540229887
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "AIUSDT",
              "interval": "1d",
              "row_index": 3,
              "open_time": 1777507200000,
              "range_pct": 46.632124352331594
            }
          },
          {
            "provider": "Binance",
            "code": "BINANCE_KLINE_EXTREME_RANGE",
            "severity": "ERROR",
            "blocking": true,
            "message": "Binance candle range exceeds 40%.",
            "context": {
              "symbol": "AIUSDT",
              "interval": "1d",
              "row_index": 17,
              "open_time": 1778716800000,
              "range_pct": 54.999999999999986
            }
          }
        ]
      },
      {
        "provider": "CoinGecko",
        "status": "DATA_ERROR",
        "provider_asset_id": null,
        "provider_symbol": "AI",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-10-24T12:05:52+00:00",
        "price_diff_pct": null,
        "pct_24h_diff": null,
        "volume_note": "External provider data unavailable.",
        "message": "CoinGecko could not map symbol AI to a unique coin id",
        "blocking": true,
        "identity_status": "UNCONFIRMED",
        "issues": [
          {
            "provider": "CoinGecko",
            "code": "EXTERNAL_IDENTITY_NOT_FOUND",
            "severity": "ERROR",
            "blocking": true,
            "message": "CoinGecko could not map symbol AI to a unique coin id",
            "context": {}
          }
        ]
      },
      {
        "provider": "CoinMarketCap",
        "status": "DATA_SKIPPED",
        "provider_asset_id": null,
        "provider_symbol": "AI",
        "price_usd": null,
        "pct_24h": null,
        "volume_24h": null,
        "last_updated": null,
        "fetched_at_utc": "2026-10-24T12:05:52+00:00",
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
          "symbol": "AIUSDT",
          "interval": "1d",
          "row_index": 2,
          "open_time": 1777420800000,
          "range_pct": 81.60919540229887
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "AIUSDT",
          "interval": "1d",
          "row_index": 3,
          "open_time": 1777507200000,
          "range_pct": 46.632124352331594
        }
      },
      {
        "provider": "Binance",
        "code": "BINANCE_KLINE_EXTREME_RANGE",
        "severity": "ERROR",
        "blocking": true,
        "message": "Binance candle range exceeds 40%.",
        "context": {
          "symbol": "AIUSDT",
          "interval": "1d",
          "row_index": 17,
          "open_time": 1778716800000,
          "range_pct": 54.999999999999986
        }
      },
      {
        "provider": "CoinGecko",
        "code": "EXTERNAL_IDENTITY_NOT_FOUND",
        "severity": "ERROR",
        "blocking": true,
        "message": "CoinGecko could not map symbol AI to a unique coin id",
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
    "rank": 3,
    "symbol": "PEPEUSDT",
    "base_asset": "PEPE",
    "price": 4.39e-06,
    "score": 22.005407309061475,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 4.3889476313013685e-06,
    "entry_high": 4.40317e-06,
    "stop_loss": 4.187415958507827e-06,
    "take_profit_1": 5.08445e-06,
    "take_profit_2": 5.287828e-06,
    "risk_reward_1": 3.299375755183301,
    "risk_reward_2": 4.274141931150437,
    "pct_24h": -13.583,
    "pct_3d": -4.357298474945526,
    "pct_7d": 11.421319796954311,
    "quote_volume_24h": 77441621.3976987,
    "trades_24h": 211302,
    "high_low_range_24h": 18.561484918793504,
    "rsi_1h": 22.916666666666828,
    "rsi_4h": 45.33333333333334,
    "ema20_4h": 4.529090462048226e-06,
    "ema50_4h": 4.380187256787793e-06,
    "ema20_1d": 4.238332810788891e-06,
    "ema50_1d": 4.0278899375761995e-06,
    "atr_4h": 1.8142857142857126e-07,
    "macd_hist_4h": -4.022735716863067e-08,
    "volume_ratio_24h": 1.904217435068938,
    "support_level": 4.380187256787793e-06,
    "recent_low_4h_18": 4.31e-06,
    "recent_high_4h_36": 5.11e-06,
    "distance_to_support_pct": 0.2240256554557396,
    "binance_trade_url": "https://www.binance.com/en/trade/PEPE_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3APEPEUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=PEPE",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=PEPE",
    "invalidation": "跌破 4.187416e-06 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
      {
        "open_time_utc": "2026-10-18T12:00+00:00",
        "open": 3.89e-06,
        "high": 3.93e-06,
        "low": 3.81e-06,
        "close": 3.85e-06,
        "quote_volume": 4474921.19311703,
        "trades": 15334
      },
      {
        "open_time_utc": "2026-10-18T16:00+00:00",
        "open": 3.84e-06,
        "high": 3.9e-06,
        "low": 3.78e-06,
        "close": 3.79e-06,
        "quote_volume": 2968753.53090555,
        "trades": 13575
      },
      {
        "open_time_utc": "2026-10-18T20:00+00:00",
        "open": 3.79e-06,
        "high": 4.05e-06,
        "low": 3.77e-06,
        "close": 4.01e-06,
        "quote_volume": 6121301.09347022,
        "trades": 18231
      },
      {
        "open_time_utc": "2026-10-19T00:00+00:00",
        "open": 4.02e-06,
        "high": 4.09e-06,
        "low": 3.98e-06,
        "close": 4.06e-06,
        "quote_volume": 4793923.11589789,
        "trades": 15686
      },
      {
        "open_time_utc": "2026-10-19T04:00+00:00",
        "open": 4.06e-06,
        "high": 4.12e-06,
        "low": 4.01e-06,
        "close": 4.11e-06,
        "quote_volume": 4223552.37024293,
        "trades": 14363
      },
      {
        "open_time_utc": "2026-10-19T08:00+00:00",
        "open": 4.11e-06,
        "high": 4.13e-06,
        "low": 4.05e-06,
        "close": 4.09e-06,
        "quote_volume": 3672436.69453695,
        "trades": 12688
      },
      {
        "open_time_utc": "2026-10-19T12:00+00:00",
        "open": 4.09e-06,
        "high": 4.18e-06,
        "low": 4.05e-06,
        "close": 4.12e-06,
        "quote_volume": 8406782.86381727,
        "trades": 26346
      },
      {
        "open_time_utc": "2026-10-19T16:00+00:00",
        "open": 4.12e-06,
        "high": 4.15e-06,
        "low": 4.07e-06,
        "close": 4.1e-06,
        "quote_volume": 2602335.59223827,
        "trades": 11185
      },
      {
        "open_time_utc": "2026-10-19T20:00+00:00",
        "open": 4.1e-06,
        "high": 4.18e-06,
        "low": 4.09e-06,
        "close": 4.16e-06,
        "quote_volume": 2205158.1510491,
        "trades": 8938
      },
      {
        "open_time_utc": "2026-10-20T00:00+00:00",
        "open": 4.16e-06,
        "high": 4.22e-06,
        "low": 4.1e-06,
        "close": 4.22e-06,
        "quote_volume": 4370897.19228926,
        "trades": 17277
      },
      {
        "open_time_utc": "2026-10-20T04:00+00:00",
        "open": 4.21e-06,
        "high": 4.23e-06,
        "low": 4.15e-06,
        "close": 4.17e-06,
        "quote_volume": 4539295.33230868,
        "trades": 14449
      },
      {
        "open_time_utc": "2026-10-20T08:00+00:00",
        "open": 4.18e-06,
        "high": 4.23e-06,
        "low": 4.15e-06,
        "close": 4.2e-06,
        "quote_volume": 4640766.93142298,
        "trades": 14681
      },
      {
        "open_time_utc": "2026-10-20T12:00+00:00",
        "open": 4.2e-06,
        "high": 4.59e-06,
        "low": 4.18e-06,
        "close": 4.53e-06,
        "quote_volume": 26894943.35255564,
        "trades": 80063
      },
      {
        "open_time_utc": "2026-10-20T16:00+00:00",
        "open": 4.53e-06,
        "high": 4.67e-06,
        "low": 4.48e-06,
        "close": 4.62e-06,
        "quote_volume": 15450954.5991209,
        "trades": 43953
      },
      {
        "open_time_utc": "2026-10-20T20:00+00:00",
        "open": 4.62e-06,
        "high": 4.63e-06,
        "low": 4.49e-06,
        "close": 4.56e-06,
        "quote_volume": 5832197.76050749,
        "trades": 16311
      },
      {
        "open_time_utc": "2026-10-21T00:00+00:00",
        "open": 4.56e-06,
        "high": 4.59e-06,
        "low": 4.46e-06,
        "close": 4.5e-06,
        "quote_volume": 3105465.12732309,
        "trades": 11827
      },
      {
        "open_time_utc": "2026-10-21T04:00+00:00",
        "open": 4.51e-06,
        "high": 4.57e-06,
        "low": 4.46e-06,
        "close": 4.57e-06,
        "quote_volume": 4728868.70868196,
        "trades": 12387
      },
      {
        "open_time_utc": "2026-10-21T08:00+00:00",
        "open": 4.57e-06,
        "high": 4.6e-06,
        "low": 4.52e-06,
        "close": 4.59e-06,
        "quote_volume": 4284486.43651211,
        "trades": 10979
      },
      {
        "open_time_utc": "2026-10-21T12:00+00:00",
        "open": 4.58e-06,
        "high": 4.79e-06,
        "low": 4.54e-06,
        "close": 4.69e-06,
        "quote_volume": 16098900.49257872,
        "trades": 34304
      },
      {
        "open_time_utc": "2026-10-21T16:00+00:00",
        "open": 4.69e-06,
        "high": 4.72e-06,
        "low": 4.62e-06,
        "close": 4.66e-06,
        "quote_volume": 5489583.38491199,
        "trades": 16137
      },
      {
        "open_time_utc": "2026-10-21T20:00+00:00",
        "open": 4.67e-06,
        "high": 4.7e-06,
        "low": 4.59e-06,
        "close": 4.63e-06,
        "quote_volume": 3265162.03900174,
        "trades": 8196
      },
      {
        "open_time_utc": "2026-10-22T00:00+00:00",
        "open": 4.64e-06,
        "high": 4.64e-06,
        "low": 4.49e-06,
        "close": 4.53e-06,
        "quote_volume": 5656507.95646526,
        "trades": 14760
      },
      {
        "open_time_utc": "2026-10-22T04:00+00:00",
        "open": 4.53e-06,
        "high": 4.56e-06,
        "low": 4.47e-06,
        "close": 4.5e-06,
        "quote_volume": 5396623.40623588,
        "trades": 15172
      },
      {
        "open_time_utc": "2026-10-22T08:00+00:00",
        "open": 4.5e-06,
        "high": 4.52e-06,
        "low": 4.38e-06,
        "close": 4.49e-06,
        "quote_volume": 8564476.86226125,
        "trades": 28100
      },
      {
        "open_time_utc": "2026-10-22T12:00+00:00",
        "open": 4.49e-06,
        "high": 4.53e-06,
        "low": 4.39e-06,
        "close": 4.44e-06,
        "quote_volume": 7493074.17785902,
        "trades": 23004
      },
      {
        "open_time_utc": "2026-10-22T16:00+00:00",
        "open": 4.43e-06,
        "high": 4.45e-06,
        "low": 4.33e-06,
        "close": 4.4e-06,
        "quote_volume": 5338684.54049057,
        "trades": 16540
      },
      {
        "open_time_utc": "2026-10-22T20:00+00:00",
        "open": 4.4e-06,
        "high": 4.42e-06,
        "low": 4.36e-06,
        "close": 4.4e-06,
        "quote_volume": 3284942.30822693,
        "trades": 12252
      },
      {
        "open_time_utc": "2026-10-23T00:00+00:00",
        "open": 4.4e-06,
        "high": 4.54e-06,
        "low": 4.38e-06,
        "close": 4.5e-06,
        "quote_volume": 6455628.30525472,
        "trades": 23234
      },
      {
        "open_time_utc": "2026-10-23T04:00+00:00",
        "open": 4.51e-06,
        "high": 4.65e-06,
        "low": 4.49e-06,
        "close": 4.63e-06,
        "quote_volume": 7992294.0562032,
        "trades": 23471
      },
      {
        "open_time_utc": "2026-10-23T08:00+00:00",
        "open": 4.64e-06,
        "high": 5.11e-06,
        "low": 4.62e-06,
        "close": 5.07e-06,
        "quote_volume": 44067620.1189123,
        "trades": 119130
      },
      {
        "open_time_utc": "2026-10-23T12:00+00:00",
        "open": 5.06e-06,
        "high": 5.11e-06,
        "low": 4.79e-06,
        "close": 4.87e-06,
        "quote_volume": 33573529.46084048,
        "trades": 82638
      },
      {
        "open_time_utc": "2026-10-23T16:00+00:00",
        "open": 4.87e-06,
        "high": 4.88e-06,
        "low": 4.65e-06,
        "close": 4.7e-06,
        "quote_volume": 11783736.87203697,
        "trades": 30386
      },
      {
        "open_time_utc": "2026-10-23T20:00+00:00",
        "open": 4.7e-06,
        "high": 4.71e-06,
        "low": 4.5e-06,
        "close": 4.57e-06,
        "quote_volume": 8009606.53867128,
        "trades": 23390
      },
      {
        "open_time_utc": "2026-10-24T00:00+00:00",
        "open": 4.57e-06,
        "high": 4.6e-06,
        "low": 4.51e-06,
        "close": 4.58e-06,
        "quote_volume": 4668929.43591501,
        "trades": 16235
      },
      {
        "open_time_utc": "2026-10-24T04:00+00:00",
        "open": 4.58e-06,
        "high": 4.61e-06,
        "low": 4.4e-06,
        "close": 4.41e-06,
        "quote_volume": 7671038.44367682,
        "trades": 28633
      },
      {
        "open_time_utc": "2026-10-24T08:00+00:00",
        "open": 4.42e-06,
        "high": 4.43e-06,
        "low": 4.31e-06,
        "close": 4.39e-06,
        "quote_volume": 12421338.17161165,
        "trades": 30967
      }
    ],
    "risks": [
      "BTC/ETH 大盘环境未确认强势，山寨币买入信号降级",
      "24h 动量未确认",
      "External validation is degraded; this candidate is not a clean data sample.",
      "Paper mode allows degraded validation; candidate is excluded from clean-data samples."
    ],
    "data_quality_status": "DATA_WARNING",
    "data_quality_message": "DEGRADED: [EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 3 exact matches; selected highest market-cap rank; [EXTERNAL_PROVIDER_SKIPPED] Skipped because CMC_API_KEY or COINMARKETCAP_API_KEY is not configured.",
    "data_checks": [
      {
        "provider": "Binance",
        "status": "DATA_OK",
        "provider_asset_id": "PEPEUSDT",
        "provider_symbol": "PEPEUSDT",
        "price_usd": 4.39e-06,
        "pct_24h": -13.583,
        "volume_24h": 77441621.3976987,
        "last_updated": null,
        "fetched_at_utc": "2026-10-24T12:05:52+00:00",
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
        "price_usd": 4.38e-06,
        "pct_24h": -13.60359,
        "volume_24h": 489326793.0,
        "last_updated": "2026-10-24T12:04:50.000Z",
        "fetched_at_utc": "2026-10-24T12:05:52+00:00",
        "price_diff_pct": 0.22779043280182015,
        "pct_24h_diff": 0.02059000000000033,
        "volume_note": "CoinGecko total market volume; not the same venue scope as Binance quoteVolume.",
        "message": "[EXTERNAL_IDENTITY_AMBIGUOUS] CoinGecko symbol mapping has 3 exact matches; selected highest market-cap rank",
        "blocking": false,
        "identity_status": "UNCONFIRMED",
        "issues": [
          {
            "provider": "CoinGecko",
            "code": "EXTERNAL_IDENTITY_AMBIGUOUS",
            "severity": "WARNING",
            "blocking": false,
            "message": "CoinGecko symbol mapping has 3 exact matches; selected highest market-cap rank",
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
        "fetched_at_utc": "2026-10-24T12:05:52+00:00",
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
        "message": "CoinGecko symbol mapping has 3 exact matches; selected highest market-cap rank",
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
    "symbol": "BNBUSDT",
    "base_asset": "BNB",
    "price": 731.76,
    "score": 13.380235292591387,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 727.07124,
    "entry_high": 730.7065,
    "stop_loss": 714.7357,
    "take_profit_1": 757.1952100000001,
    "take_profit_2": 787.4830184000001,
    "risk_reward_1": 2.0,
    "risk_reward_2": 4.1400017381265055,
    "pct_24h": -2.11,
    "pct_3d": -1.9574741750070346,
    "pct_7d": 1.7449701756093505,
    "quote_volume_24h": 90351959.47357,
    "trades_24h": 492752,
    "high_low_range_24h": 2.6675786593707285,
    "rsi_1h": 31.835637480798837,
    "rsi_4h": 39.0057361376673,
    "ema20_4h": 738.2538201429322,
    "ema50_4h": 736.9195688012005,
    "ema20_1d": 741.7582984362589,
    "ema50_1d": 733.6140050172452,
    "atr_4h": 7.266428571428564,
    "macd_hist_4h": -1.2014894641364258,
    "volume_ratio_24h": 1.2447000047609489,
    "support_level": 725.62,
    "recent_low_4h_18": 725.62,
    "recent_high_4h_36": 751.86,
    "distance_to_support_pct": 0.8461729279788388,
    "binance_trade_url": "https://www.binance.com/en/trade/BNB_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABNBUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BNB",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BNB",
    "invalidation": "跌破 714.7357 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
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
        "price_usd": 731.76,
        "pct_24h": -2.11,
        "volume_24h": 90351959.47357,
        "last_updated": null,
        "fetched_at_utc": "2026-10-24T12:05:52+00:00",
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
        "price_usd": 730.85,
        "pct_24h": -2.07964,
        "volume_24h": 823302826.0,
        "last_updated": "2026-10-24T12:04:50.000Z",
        "fetched_at_utc": "2026-10-24T12:05:52+00:00",
        "price_diff_pct": 0.12435771291133271,
        "pct_24h_diff": 0.030359999999999943,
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
        "fetched_at_utc": "2026-10-24T12:05:52+00:00",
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
    "symbol": "BTCUSDT",
    "base_asset": "BTC",
    "price": 80599.41,
    "score": 3.5366189021578585,
    "setup": "回踩支撑/4h EMA 附近",
    "verdict": "只观察",
    "entry_low": 80612.08236,
    "entry_high": 80841.20822999999,
    "stop_loss": 79244.4123,
    "take_profit_1": 84473.51,
    "take_profit_2": 87852.4504,
    "risk_reward_1": 2.5278513686034927,
    "risk_reward_2": 4.807479747811183,
    "pct_24h": -1.293,
    "pct_3d": -3.478384269017054,
    "pct_7d": -1.12928115799803,
    "quote_volume_24h": 922662605.8363234,
    "trades_24h": 1660716,
    "high_low_range_24h": 2.0008407583332,
    "rsi_1h": 33.2467666483213,
    "rsi_4h": 17.384268024177402,
    "ema20_4h": 81688.90771610646,
    "ema50_4h": 82106.46386068934,
    "ema20_1d": 82490.8148565912,
    "ema50_1d": 80869.24855537356,
    "atr_4h": 650.2478571428583,
    "macd_hist_4h": -178.05327974598305,
    "volume_ratio_24h": 0.8145407603199779,
    "support_level": 80451.18,
    "recent_low_4h_18": 80451.18,
    "recent_high_4h_36": 84898.0,
    "distance_to_support_pct": 0.18424838516974962,
    "binance_trade_url": "https://www.binance.com/en/trade/BTC_USDT",
    "tradingview_url": "https://www.tradingview.com/chart/?symbol=BINANCE%3ABTCUSDT",
    "coingecko_search_url": "https://www.coingecko.com/en/search?query=BTC",
    "coinmarketcap_search_url": "https://coinmarketcap.com/search/?q=BTC",
    "invalidation": "跌破 79244.412 或 4h 收盘重新失守关键支撑",
    "recent_4h_klines": [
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
      },
      {
        "open_time_utc": "2026-10-20T12:00+00:00",
        "open": 81504.32,
        "high": 83439.0,
        "low": 81322.22,
        "close": 82617.68,
        "quote_volume": 392427636.5977465,
        "trades": 1100026
      },
      {
        "open_time_utc": "2026-10-20T16:00+00:00",
        "open": 82617.68,
        "high": 82929.0,
        "low": 82337.54,
        "close": 82606.01,
        "quote_volume": 109773001.4690374,
        "trades": 384547
      },
      {
        "open_time_utc": "2026-10-20T20:00+00:00",
        "open": 82606.01,
        "high": 83189.45,
        "low": 82526.0,
        "close": 83028.15,
        "quote_volume": 136992981.6400956,
        "trades": 281919
      },
      {
        "open_time_utc": "2026-10-21T00:00+00:00",
        "open": 83028.14,
        "high": 83225.0,
        "low": 82728.8,
        "close": 82733.82,
        "quote_volume": 125407774.0016693,
        "trades": 374877
      },
      {
        "open_time_utc": "2026-10-21T04:00+00:00",
        "open": 82733.82,
        "high": 83255.37,
        "low": 82635.32,
        "close": 83153.78,
        "quote_volume": 136978550.6113486,
        "trades": 253565
      },
      {
        "open_time_utc": "2026-10-21T08:00+00:00",
        "open": 83153.78,
        "high": 83713.91,
        "low": 83100.15,
        "close": 83500.01,
        "quote_volume": 212652232.1187938,
        "trades": 430192
      },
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
        "price_usd": 80599.41,
        "pct_24h": -1.293,
        "volume_24h": 922662605.8363234,
        "last_updated": null,
        "fetched_at_utc": "2026-10-24T12:05:52+00:00",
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
        "price_usd": 80527.0,
        "pct_24h": -1.29669,
        "volume_24h": 22063605871.0,
        "last_updated": "2026-10-24T12:04:50.000Z",
        "fetched_at_utc": "2026-10-24T12:05:52+00:00",
        "price_diff_pct": 0.08983936731050945,
        "pct_24h_diff": 0.003689999999999971,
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
        "fetched_at_utc": "2026-10-24T12:05:52+00:00",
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
