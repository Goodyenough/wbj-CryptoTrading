---
created: 2026-12-04 00:10:27 CST
tags:
  - crypto
  - trading-system
  - paper-trading
account: demo
report_version: v1
---

# 模拟盘报告 demo v1

- 报告时间：2026-12-04 00:10:27 CST
- Run ID：`20261203_161003_55620efb`
- Run type：`paper_4h_update`
- 数据来源：SQLite
- 报告版本：v1
- 模拟账户权益基准：10,000.00 USDT
- 单笔计划风险：1.00%
- 开放交易/观察：9
- 已结束交易：59
- 已实现 PnL：1,190.24 USDT
- 未实现 PnL：0.00 USDT
- 已入场交易数：23
- 胜率：16.95%
- TP1 命中率：43.48%

## 今日大盘环境

- **状态：RISK_OFF** — BTC/ETH 大盘偏弱，山寨币买入候选降级为观察。
- BTC 7d 涨跌：-9.80% ⚠ 低于阈值 -3.0%（阈值 -3.0%）
- ETH 7d 涨跌：-4.26%（阈值 -5.0%）
- BTC 日线趋势：✗ 趋势未确认
- ETH 日线趋势：✗ 趋势未确认
- require_both_trend：是

## 复盘统计

| Metric | Value |
|---|---:|
| Total plans | 68 |
| Open watching/positions | 9 |
| Entered trades | 23 |
| Closed trades | 59 |
| Winning closed trades | 10 |
| Losing closed trades | 12 |
| Win rate | 16.95% |
| TP1 hit rate | 43.48% |
| Realized PnL | 1,190.24 USDT |
| Unrealized PnL | 0.00 USDT |
| Entry reclaim blocks | 2871 |
| Avg holding time | 560.5h |
| TP1 EMA trailing activated | 10 |
| TP1 EMA trailing raises | 56 |
| TP1 EMA trailing stops | 7 |
| TP1 EMA trailing active trades | 0 |
| This run events | 9 |
| This run API delay skipped | 0 |

## Entry Reclaim 后续追踪

| Symbol | Status | Pending Events | First Pending | Last Pending | Outcome | Detail |
|---|---|---:|---|---|---|---|
| `NEARUSDT` | WATCHING | 226 | 2026-10-22 12:10:07 CST | 2026-12-04 00:10:15 CST | still_waiting | Watching: entry zone touched, but 4h close has not reclaimed entry_high. |
| `ENAUSDT` | WATCHING | 223 | 2026-10-21 20:06:28 CST | 2026-12-04 00:10:15 CST | still_waiting | Watching: entry zone touched, but 4h close has not reclaimed entry_high. |
| `BTCUSDT` | WATCHING | 227 | 2026-10-22 12:10:07 CST | 2026-12-04 00:10:16 CST | still_waiting | Watching: entry zone touched, but 4h close has not reclaimed entry_high. |
| `DOGEUSDT` | WATCHING | 300 | 2026-09-24 00:10:20 CST | 2026-12-04 00:10:13 CST | still_waiting | Watching: entry zone touched, but 4h close has not reclaimed entry_high. |
| `XRPUSDT` | WATCHING | 299 | 2026-09-24 00:10:20 CST | 2026-12-04 00:10:13 CST | still_waiting | Watching: entry zone touched, but 4h close has not reclaimed entry_high. |
| `HBARUSDT` | WATCHING | 300 | 2026-09-24 00:10:21 CST | 2026-12-04 00:10:14 CST | still_waiting | Watching: entry zone touched, but 4h close has not reclaimed entry_high. |
| `LTCUSDT` | WATCHING | 249 | 2026-09-22 20:07:11 CST | 2026-12-04 00:10:13 CST | still_waiting | Watching: entry zone touched, but 4h close has not reclaimed entry_high. |
| `SUIUSDT` | STOPPED | 2 | 2026-09-10 00:10:25 CST | 2026-09-10 04:10:09 CST | reclaimed_then_stopped | Stop loss hit at 0.7362875. |
| `ENAUSDT` | ARCHIVED | 10 | 2026-09-07 00:10:32 CST | 2026-09-10 04:10:08 CST | archived | Archived because scan db162d839237 created a newer WATCHING plan for ENAUSDT. |
| `DOGEUSDT` | STOPPED | 1 | 2026-09-07 00:10:33 CST | 2026-09-07 00:10:33 CST | reclaimed_entered | Paper entry triggered at 0.08898; quantity 15487.788. |
| `SUIUSDT` | ARCHIVED | 1 | 2026-09-07 00:10:34 CST | 2026-09-07 00:10:34 CST | archived | Archived because scan 1be61ae78f1e created a newer WATCHING plan for SUIUSDT. |
| `ADAUSDT` | CLOSED | 1 | 2026-09-07 00:10:35 CST | 2026-09-07 00:10:35 CST | reclaimed_entered | Paper entry triggered at 0.219; quantity 7670.7705. |
| `BNBUSDT` | WATCHING | 280 | 2026-09-07 00:10:35 CST | 2026-12-04 00:10:12 CST | still_waiting | Watching: entry zone touched, but 4h close has not reclaimed entry_high. |
| `SOLUSDT` | STOPPED | 1 | 2026-09-03 20:17:47 CST | 2026-09-03 20:17:47 CST | reclaimed_then_stopped | Stop loss hit at 93.52575. |
| `BTCUSDT` | STOPPED | 8 | 2026-08-28 20:06:29 CST | 2026-09-07 00:10:31 CST | reclaimed_entered | Paper entry triggered at 79776.6; quantity 0.030225098. |
| `LINKUSDT` | WATCHING | 221 | 2026-08-28 20:06:30 CST | 2026-12-04 00:10:11 CST | still_waiting | Watching: entry zone touched, but 4h close has not reclaimed entry_high. |
| `ETHUSDT` | STOPPED | 2 | 2026-08-28 20:06:30 CST | 2026-09-03 20:17:49 CST | reclaimed_entered | Paper entry triggered at 2500.89; quantity 0.81652916. |
| `ENAUSDT` | ARCHIVED | 1 | 2026-08-27 20:07:47 CST | 2026-08-27 20:07:47 CST | archived | Archived because scan 23537861af20 created a newer WATCHING plan for ENAUSDT. |
| `ETHUSDT` | ARCHIVED | 1 | 2026-08-28 12:10:09 CST | 2026-08-28 12:10:09 CST | archived | Archived because scan 637752924d13 created a newer WATCHING plan for ETHUSDT. |
| `PEPEUSDT` | STOPPED | 52 | 2026-08-27 20:07:49 CST | 2026-11-15 08:10:04 CST | reclaimed_then_stopped | Stop loss hit at 3.59525e-06. |
| `ZROUSDT` | STOPPED | 36 | 2026-08-26 20:06:43 CST | 2026-09-10 04:10:07 CST | reclaimed_entered | Paper entry triggered at 1.172; quantity 696.08799. |
| `BNBUSDT` | ARCHIVED | 4 | 2026-08-26 20:06:44 CST | 2026-08-27 12:10:11 CST | archived | Archived because scan 05233b4f12a0 created a newer WATCHING plan for BNBUSDT. |
| `SOLUSDT` | ARCHIVED | 6 | 2026-08-26 08:10:08 CST | 2026-08-27 04:10:10 CST | archived | Archived because scan 637752924d13 created a newer WATCHING plan for SOLUSDT. |
| `BTCUSDT` | ARCHIVED | 4 | 2026-08-26 08:10:09 CST | 2026-08-27 04:10:10 CST | archived | Archived because scan 637752924d13 created a newer WATCHING plan for BTCUSDT. |
| `TAOUSDT` | CLOSED | 2 | 2026-08-26 04:10:07 CST | 2026-08-26 08:10:08 CST | reclaimed_entered | Paper entry triggered at 233.7; quantity 4.3649062. |
| `TRXUSDT` | STOPPED | 8 | 2026-08-26 08:10:07 CST | 2026-08-27 20:07:45 CST | reclaimed_entered | Paper entry triggered at 0.3375; quantity 9196.2479. |
| `ETHUSDT` | ARCHIVED | 1 | 2026-08-18 12:10:06 CST | 2026-08-18 12:10:06 CST | archived | Archived because scan 110604e1204a created a newer WATCHING plan for ETHUSDT. |
| `ONDOUSDT` | STOPPED | 405 | 2026-06-11 20:47:37 CST | 2026-10-29 16:10:05 CST | reclaimed_then_stopped | Stop loss hit at 0.338446. |

## TP1 EMA Trailing Stop 追踪

| Metric | Value |
|---|---:|
| Activated events | 10 |
| Stop raise events | 56 |
| Stop exits from EMA trailing | 7 |
| Currently active trades | 0 |

## 本次 Run 状态变化

| Time | Event | Symbol | Old Status | New Status | Price | Old Stop | New Stop | Kline Time | Reason |
|---|---|---|---|---|---:|---:|---:|---|---|
| 2026-12-04 00:10:11 CST | RECLAIM_PENDING_SET | `LINKUSDT` | WATCHING | WATCHING | 8.7730 | 10.9000 | 10.9000 | 2026-12-03T15:59:59Z | Entry zone touched (price=8.7730) but 4h close 8.7630 < entry_high 11.8172; waiting for reclaim. |
| 2026-12-04 00:10:12 CST | RECLAIM_PENDING_SET | `BNBUSDT` | WATCHING | WATCHING | 527.55 | 698.25 | 698.25 | 2026-12-03T15:59:59Z | Entry zone touched (price=527.55) but 4h close 525.50 < entry_high 747.76; waiting for reclaim. |
| 2026-12-04 00:10:13 CST | RECLAIM_PENDING_SET | `DOGEUSDT` | WATCHING | WATCHING | 0.05687 | 0.08433 | 0.08433 | 2026-12-03T15:59:59Z | Entry zone touched (price=0.05687) but 4h close 0.05670 < entry_high 0.09924; waiting for reclaim. |
| 2026-12-04 00:10:13 CST | RECLAIM_PENDING_SET | `LTCUSDT` | WATCHING | WATCHING | 40.7500 | 55.6821 | 55.6821 | 2026-12-03T15:59:59Z | Entry zone touched (price=40.7500) but 4h close 40.6600 < entry_high 60.4671; waiting for reclaim. |
| 2026-12-04 00:10:13 CST | RECLAIM_PENDING_SET | `XRPUSDT` | WATCHING | WATCHING | 0.89080 | 1.3668 | 1.3668 | 2026-12-03T15:59:59Z | Entry zone touched (price=0.89080) but 4h close 0.89010 < entry_high 1.5546; waiting for reclaim. |
| 2026-12-04 00:10:14 CST | RECLAIM_PENDING_SET | `HBARUSDT` | WATCHING | WATCHING | 0.05226 | 0.08324 | 0.08324 | 2026-12-03T15:59:59Z | Entry zone touched (price=0.05226) but 4h close 0.05214 < entry_high 0.09509; waiting for reclaim. |
| 2026-12-04 00:10:15 CST | RECLAIM_PENDING_SET | `NEARUSDT` | WATCHING | WATCHING | 3.4770 | 4.5517 | 4.5517 | 2026-12-03T15:59:59Z | Entry zone touched (price=3.4770) but 4h close 3.5160 < entry_high 5.1290; waiting for reclaim. |
| 2026-12-04 00:10:15 CST | RECLAIM_PENDING_SET | `ENAUSDT` | WATCHING | WATCHING | 0.10290 | 0.17178 | 0.17178 | 2026-12-03T15:59:59Z | Entry zone touched (price=0.10290) but 4h close 0.10190 < entry_high 0.21023; waiting for reclaim. |
| 2026-12-04 00:10:16 CST | RECLAIM_PENDING_SET | `BTCUSDT` | WATCHING | WATCHING | 54,699.30 | 79,474.09 | 79,474.09 | 2026-12-03T15:59:59Z | Entry zone touched (price=54,699.30) but 4h close 54,682.14 < entry_high 83,146.93; waiting for reclaim. |

## 当前观察与持仓

| Status | Symbol | Last | Entry Zone | Entry | Stop | TP1 | TP2 | Qty | Unrealized | Notes |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| WATCHING | `NEARUSDT` | 3.4770 | 5.0122 - 5.1290 | n/a | 4.5517 | 6.1084 | 6.6274 | n/a | 0.00 | Watching: entry zone touched, but 4h close has not reclaimed entry_high. |
| WATCHING | `ENAUSDT` | 0.10290 | 0.20843 - 0.21023 | n/a | 0.17178 | 0.28442 | 0.32197 | n/a | 0.00 | Watching: entry zone touched, but 4h close has not reclaimed entry_high. |
| WATCHING | `BTCUSDT` | 54,699.30 | 82,779.73 - 83,146.93 | n/a | 79,474.09 | 89,941.81 | 93,539.48 | n/a | 0.00 | Watching: entry zone touched, but 4h close has not reclaimed entry_high. |
| WATCHING | `DOGEUSDT` | 0.05687 | 0.09675 - 0.09924 | n/a | 0.08433 | 0.12533 | 0.13900 | n/a | 0.00 | Watching: entry zone touched, but 4h close has not reclaimed entry_high. |
| WATCHING | `XRPUSDT` | 0.89080 | 1.5245 - 1.5546 | n/a | 1.3668 | 1.8849 | 2.0577 | n/a | 0.00 | Watching: entry zone touched, but 4h close has not reclaimed entry_high. |
| WATCHING | `HBARUSDT` | 0.05226 | 0.09281 - 0.09509 | n/a | 0.08324 | 0.11537 | 0.12608 | n/a | 0.00 | Watching: entry zone touched, but 4h close has not reclaimed entry_high. |
| WATCHING | `LTCUSDT` | 40.7500 | 59.4888 - 60.4671 | n/a | 55.6821 | 68.5698 | 72.8657 | n/a | 0.00 | Watching: entry zone touched, but 4h close has not reclaimed entry_high. |
| WATCHING | `BNBUSDT` | 527.55 | 741.35 - 747.76 | n/a | 698.25 | 837.17 | 883.47 | n/a | 0.00 | Watching: entry zone touched, but 4h close has not reclaimed entry_high. |
| WATCHING | `LINKUSDT` | 8.7730 | 11.6712 - 11.8172 | n/a | 10.9000 | 13.4326 | 14.2767 | n/a | 0.00 | Watching: entry zone touched, but 4h close has not reclaimed entry_high. |

## 已结束交易

| Status | Symbol | Entry | Exit | Qty | Realized PnL | Source Scan | Notes |
|---|---|---:|---:|---:|---:|---|---|
| STOPPED | `AAVEUSDT` | 147.42 | 171.78 | 6.90 | 168.10 | 75c59fd5991f | EMA20 trailing stop hit. |
| STOPPED | `SUIUSDT` | 0.80330 | 0.73629 | 1,492.26 | -100.00 | 1be61ae78f1e | Stop loss hit. |
| ARCHIVED | `ENAUSDT` | n/a | n/a | n/a | 0.00 | 23537861af20 | Archived because scan db162d839237 created a newer WATCHING plan for ENAUSDT. |
| STOPPED | `DOGEUSDT` | 0.08898 | 0.09527 | 15,487.79 | 97.41 | 23537861af20 | EMA20 trailing stop hit. |
| ARCHIVED | `SUIUSDT` | n/a | n/a | n/a | 0.00 | 23537861af20 | Archived because scan 1be61ae78f1e created a newer WATCHING plan for SUIUSDT. |
| CLOSED | `ADAUSDT` | 0.21900 | 0.25241 | 7,670.77 | 256.25 | 23537861af20 | TP2 hit; paper trade closed. |
| ARCHIVED | `SUIUSDT` | n/a | n/a | n/a | 0.00 | 6da7db425dbd | Archived because scan 23537861af20 created a newer WATCHING plan for SUIUSDT. |
| STOPPED | `SOLUSDT` | 104.48 | 93.5258 | 9.13 | -100.00 | 637752924d13 | Stop loss hit. |
| STOPPED | `BTCUSDT` | 79,776.60 | 84,250.98 | 0.03 | 135.24 | 637752924d13 | EMA20 trailing stop hit. |
| STOPPED | `ETHUSDT` | 2,500.89 | 2,702.34 | 0.82 | 164.49 | 637752924d13 | EMA20 trailing stop hit. |
| ARCHIVED | `ENAUSDT` | n/a | n/a | n/a | 0.00 | 05233b4f12a0 | Archived because scan 23537861af20 created a newer WATCHING plan for ENAUSDT. |
| ARCHIVED | `ETHUSDT` | n/a | n/a | n/a | 0.00 | 05233b4f12a0 | Archived because scan 637752924d13 created a newer WATCHING plan for ETHUSDT. |
| STOPPED | `BNBUSDT` | 706.50 | 741.96 | 3.47 | 123.03 | 05233b4f12a0 | EMA20 trailing stop hit. |
| STOPPED | `PEPEUSDT` | 3.92e-06 | 3.59525e-06 | 307,929,176.29 | -100.00 | 05233b4f12a0 | Stop loss hit. |
| STOPPED | `ZROUSDT` | 1.1720 | 2.0939 | 696.09 | 641.70 | 6d047ae7c4f5 | EMA20 trailing stop hit. |
| ARCHIVED | `BNBUSDT` | n/a | n/a | n/a | 0.00 | 6d047ae7c4f5 | Archived because scan 05233b4f12a0 created a newer WATCHING plan for BNBUSDT. |
| ARCHIVED | `SOLUSDT` | n/a | n/a | n/a | 0.00 | 1480a9add8c9 | Archived because scan 637752924d13 created a newer WATCHING plan for SOLUSDT. |
| ARCHIVED | `BTCUSDT` | n/a | n/a | n/a | 0.00 | 1480a9add8c9 | Archived because scan 637752924d13 created a newer WATCHING plan for BTCUSDT. |
| CLOSED | `UNIUSDT` | 4.3370 | 6.1301 | 153.81 | 275.80 | ed103f737b70 | TP2 hit; paper trade closed. |
| CLOSED | `ETHUSDT` | 2,436.56 | 2,748.66 | 0.86 | 268.63 | ed103f737b70 | TP2 hit; paper trade closed. |
| CLOSED | `TAOUSDT` | 233.70 | 293.17 | 4.36 | 259.59 | ed103f737b70 | TP2 hit; paper trade closed. |
| ARCHIVED | `SOLUSDT` | n/a | n/a | n/a | 0.00 | ed103f737b70 | Archived because scan 1480a9add8c9 created a newer WATCHING plan for SOLUSDT. |
| ARCHIVED | `BTCUSDT` | n/a | n/a | n/a | 0.00 | ed103f737b70 | Archived because scan 1480a9add8c9 created a newer WATCHING plan for BTCUSDT. |
| ARCHIVED | `SOLUSDT` | n/a | n/a | n/a | 0.00 | 320bc0bceb6a | Archived because scan ed103f737b70 created a newer WATCHING plan for SOLUSDT. |
| ARCHIVED | `ETHUSDT` | n/a | n/a | n/a | 0.00 | 320bc0bceb6a | Archived because scan ed103f737b70 created a newer WATCHING plan for ETHUSDT. |
| ARCHIVED | `BTCUSDT` | n/a | n/a | n/a | 0.00 | 320bc0bceb6a | Archived because scan ed103f737b70 created a newer WATCHING plan for BTCUSDT. |
| STOPPED | `TRXUSDT` | 0.33750 | 0.33750 | 9,196.25 | 0.00 | 2ee5c0fa058f | EMA20 trailing stop hit. |
| ARCHIVED | `TRXUSDT` | n/a | n/a | n/a | 0.00 | 6a84e67a5013 | Archived because scan 2ee5c0fa058f created a newer WATCHING plan for TRXUSDT. |
| ARCHIVED | `ETHUSDT` | n/a | n/a | n/a | 0.00 | 110604e1204a | Archived because scan 320bc0bceb6a created a newer WATCHING plan for ETHUSDT. |
| ARCHIVED | `BTCUSDT` | n/a | n/a | n/a | 0.00 | 110604e1204a | Archived because scan 320bc0bceb6a created a newer WATCHING plan for BTCUSDT. |
| ARCHIVED | `SOLUSDT` | n/a | n/a | n/a | 0.00 | 110604e1204a | Archived because scan 320bc0bceb6a created a newer WATCHING plan for SOLUSDT. |
| ARCHIVED | `SOLUSDT` | n/a | n/a | n/a | 0.00 | 741093cc2c86 | Archived because scan 110604e1204a created a newer WATCHING plan for SOLUSDT. |
| ARCHIVED | `BTCUSDT` | n/a | n/a | n/a | 0.00 | 741093cc2c86 | Archived because scan 110604e1204a created a newer WATCHING plan for BTCUSDT. |
| ARCHIVED | `ETHUSDT` | n/a | n/a | n/a | 0.00 | d889ad7bd72e | Archived because scan 110604e1204a created a newer WATCHING plan for ETHUSDT. |
| STOPPED | `ZECUSDT` | 597.81 | 518.76 | 1.27 | -100.00 | 7a562bac13ec | Stop loss hit. |
| STOPPED | `WLDUSDT` | 0.45830 | 0.31687 | 707.09 | -100.00 | 7a562bac13ec | Stop loss hit. |
| INVALIDATED | `NEARUSDT` | n/a | 1.9710 | n/a | 0.00 | 7a562bac13ec | Plan invalidated before entry: current price is below stop loss. |
| STOPPED | `ONDOUSDT` | 0.41080 | 0.33845 | 1,382.09 | -100.00 | 7a562bac13ec | Stop loss hit. |
| INVALIDATED | `PORTALUSDT` | n/a | 0.01492 | n/a | 0.00 | 7a562bac13ec | Plan invalidated before entry: current price is below stop loss. |
| ARCHIVED | `NEARUSDT` | n/a | n/a | n/a | 0.00 | c2d8a8204b8a | Archived because scan 7a562bac13ec created a newer WATCHING plan for NEARUSDT. |
| ARCHIVED | `ZECUSDT` | n/a | n/a | n/a | 0.00 | c2d8a8204b8a | Archived because scan 7a562bac13ec created a newer WATCHING plan for ZECUSDT. |
| ARCHIVED | `ONDOUSDT` | n/a | n/a | n/a | 0.00 | c2d8a8204b8a | Archived because scan 7a562bac13ec created a newer WATCHING plan for ONDOUSDT. |
| INVALIDATED | `TRXUSDT` | n/a | 0.33220 | n/a | 0.00 | c2d8a8204b8a | Plan invalidated before entry: current price is below stop loss. |
| STOPPED | `TONUSDT` | 1.9770 | 1.8311 | 685.47 | -100.00 | c2d8a8204b8a | Stop loss hit. |
| ARCHIVED | `NEARUSDT` | n/a | n/a | n/a | 0.00 | 5e1db9afc001 | Archived because scan c2d8a8204b8a created a newer WATCHING plan for NEARUSDT. |
| ARCHIVED | `ZECUSDT` | n/a | n/a | n/a | 0.00 | 5e1db9afc001 | Archived because scan c2d8a8204b8a created a newer WATCHING plan for ZECUSDT. |
| STOPPED | `ONDOUSDT` | 0.36110 | 0.32820 | 3,039.70 | -100.00 | 5e1db9afc001 | Stop loss hit. |
| ARCHIVED | `TRXUSDT` | n/a | n/a | n/a | 0.00 | 5e1db9afc001 | Archived because scan c2d8a8204b8a created a newer WATCHING plan for TRXUSDT. |
| ARCHIVED | `TONUSDT` | n/a | n/a | n/a | 0.00 | 5e1db9afc001 | Archived because scan c2d8a8204b8a created a newer WATCHING plan for TONUSDT. |
| ARCHIVED | `NEARUSDT` | n/a | n/a | n/a | 0.00 | a0af416b7052 | Archived because scan 5e1db9afc001 created a newer WATCHING plan for NEARUSDT. |
| ARCHIVED | `ZECUSDT` | n/a | n/a | n/a | 0.00 | a0af416b7052 | Archived because scan 5e1db9afc001 created a newer WATCHING plan for ZECUSDT. |
| STOPPED | `ONDOUSDT` | 0.36190 | 0.32820 | 2,967.54 | -100.00 | a0af416b7052 | Stop loss hit. |
| ARCHIVED | `TRXUSDT` | n/a | n/a | n/a | 0.00 | a0af416b7052 | Archived because scan 5e1db9afc001 created a newer WATCHING plan for TRXUSDT. |
| STOPPED | `TONUSDT` | 1.9710 | 1.8311 | 714.87 | -100.00 | a0af416b7052 | Stop loss hit. |
| STOPPED | `ZECUSDT` | 553.89 | 489.02 | 1.54 | -100.00 | 644f2c98e0a5 | Stop loss hit. |
| ARCHIVED | `NEARUSDT` | n/a | n/a | n/a | 0.00 | 644f2c98e0a5 | Archived because scan 5e1db9afc001 created a newer WATCHING plan for NEARUSDT. |
| ARCHIVED | `ONDOUSDT` | n/a | n/a | n/a | 0.00 | 644f2c98e0a5 | Archived because scan 5e1db9afc001 created a newer WATCHING plan for ONDOUSDT. |
| ARCHIVED | `TRXUSDT` | n/a | n/a | n/a | 0.00 | 644f2c98e0a5 | Archived because scan 5e1db9afc001 created a newer WATCHING plan for TRXUSDT. |
| STOPPED | `TONUSDT` | 1.9710 | 1.8311 | 714.87 | -100.00 | 644f2c98e0a5 | Stop loss hit. |

## 交易生命周期

### NEARUSDT `aaade125eaab`

- 当前状态：`WATCHING`
- 来源扫描：`db162d839237` rank 1

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-10-21 20:06:23 CST | PLAN_CREATED | 5.1720 | n/a | 0.00 | 0.00 | Imported rank 1 from scan db162d839237; entry zone 5.012179-5.1290246. |
| 2026-10-22 12:10:07 CST | RECLAIM_PENDING_SET | 5.1100 | n/a | 0.00 | 0.00 | Entry zone touched (price=5.1100) but 4h close 5.1250 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-22 16:10:10 CST | RECLAIM_PENDING_SET | 4.9920 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.9920) but 4h close 5.0160 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-22 20:06:28 CST | RECLAIM_PENDING_SET | 4.9670 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.9670) but 4h close 4.9730 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-23 00:10:13 CST | RECLAIM_PENDING_SET | 4.9630 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.9630) but 4h close 4.9460 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-23 04:10:07 CST | RECLAIM_PENDING_SET | 4.8990 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.8990) but 4h close 4.9220 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-23 08:10:06 CST | RECLAIM_PENDING_SET | 4.8760 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.8760) but 4h close 4.8840 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-23 12:10:07 CST | RECLAIM_PENDING_SET | 4.9380 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.9380) but 4h close 4.9560 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-23 16:10:07 CST | RECLAIM_PENDING_SET | 4.9430 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.9430) but 4h close 4.9250 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-23 20:06:34 CST | RECLAIM_PENDING_SET | 4.9130 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.9130) but 4h close 4.9320 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-24 00:10:41 CST | RECLAIM_PENDING_SET | 4.8440 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.8440) but 4h close 4.8620 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-24 04:10:06 CST | RECLAIM_PENDING_SET | 4.7520 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.7520) but 4h close 4.7420 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-24 08:10:11 CST | RECLAIM_PENDING_SET | 4.6770 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.6770) but 4h close 4.6910 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-24 12:10:09 CST | RECLAIM_PENDING_SET | 4.6280 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.6280) but 4h close 4.6350 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-24 16:10:17 CST | RECLAIM_PENDING_SET | 4.5690 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.5690) but 4h close 4.5720 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-24 20:06:31 CST | RECLAIM_PENDING_SET | 4.4790 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.4790) but 4h close 4.5000 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-25 00:10:14 CST | RECLAIM_PENDING_SET | 4.4180 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.4180) but 4h close 4.4070 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-25 04:10:07 CST | RECLAIM_PENDING_SET | 4.4860 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.4860) but 4h close 4.4600 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-25 08:10:08 CST | RECLAIM_PENDING_SET | 4.5010 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.5010) but 4h close 4.5000 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-25 12:10:07 CST | RECLAIM_PENDING_SET | 4.4900 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.4900) but 4h close 4.4860 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-25 16:10:08 CST | RECLAIM_PENDING_SET | 4.4310 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.4310) but 4h close 4.4410 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-25 20:06:16 CST | RECLAIM_PENDING_SET | 4.4860 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.4860) but 4h close 4.4830 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-26 00:10:26 CST | RECLAIM_PENDING_SET | 4.5280 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.5280) but 4h close 4.5460 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-26 04:10:07 CST | RECLAIM_PENDING_SET | 4.5610 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.5610) but 4h close 4.5750 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-26 08:10:07 CST | RECLAIM_PENDING_SET | 4.6070 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.6070) but 4h close 4.5960 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-26 12:10:12 CST | RECLAIM_PENDING_SET | 4.4680 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.4680) but 4h close 4.4590 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-26 16:10:10 CST | RECLAIM_PENDING_SET | 4.4670 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.4670) but 4h close 4.4720 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-26 20:06:18 CST | RECLAIM_PENDING_SET | 4.5690 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.5690) but 4h close 4.5840 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-27 00:10:10 CST | RECLAIM_PENDING_SET | 4.5680 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.5680) but 4h close 4.5780 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-27 04:10:06 CST | RECLAIM_PENDING_SET | 4.4650 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.4650) but 4h close 4.4800 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-27 08:10:06 CST | RECLAIM_PENDING_SET | 4.5190 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.5190) but 4h close 4.5100 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-27 12:10:06 CST | RECLAIM_PENDING_SET | 4.4160 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.4160) but 4h close 4.4290 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-27 16:10:06 CST | RECLAIM_PENDING_SET | 4.4670 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.4670) but 4h close 4.4640 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-27 20:05:39 CST | RECLAIM_PENDING_SET | 4.4750 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.4750) but 4h close 4.4820 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-28 00:10:13 CST | RECLAIM_PENDING_SET | 4.6080 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.6080) but 4h close 4.5630 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-28 04:10:06 CST | RECLAIM_PENDING_SET | 4.6310 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.6310) but 4h close 4.6420 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-28 08:10:07 CST | RECLAIM_PENDING_SET | 4.6640 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.6640) but 4h close 4.6820 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-28 12:10:07 CST | RECLAIM_PENDING_SET | 4.6740 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.6740) but 4h close 4.7030 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-28 16:10:07 CST | RECLAIM_PENDING_SET | 4.7510 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.7510) but 4h close 4.7350 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-28 20:05:59 CST | RECLAIM_PENDING_SET | 4.6490 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.6490) but 4h close 4.6640 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-29 00:10:13 CST | RECLAIM_PENDING_SET | 4.6130 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.6130) but 4h close 4.6320 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-29 04:10:07 CST | RECLAIM_PENDING_SET | 4.7710 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.7710) but 4h close 4.7480 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-29 08:10:06 CST | RECLAIM_PENDING_SET | 4.7290 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.7290) but 4h close 4.7340 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-29 12:10:09 CST | RECLAIM_PENDING_SET | 4.4120 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.4120) but 4h close 4.4230 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-29 16:10:10 CST | RECLAIM_PENDING_SET | 4.3220 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.3220) but 4h close 4.3170 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-29 20:06:14 CST | RECLAIM_PENDING_SET | 4.3930 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.3930) but 4h close 4.4200 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-30 00:10:09 CST | RECLAIM_PENDING_SET | 4.6720 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.6720) but 4h close 4.6520 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-30 04:10:07 CST | RECLAIM_PENDING_SET | 4.3300 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.3300) but 4h close 4.4060 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-30 08:10:07 CST | RECLAIM_PENDING_SET | 4.0400 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.0400) but 4h close 4.0590 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-30 12:10:08 CST | RECLAIM_PENDING_SET | 4.1420 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.1420) but 4h close 4.1680 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-30 16:10:11 CST | RECLAIM_PENDING_SET | 4.2830 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.2830) but 4h close 4.2560 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-30 20:06:26 CST | RECLAIM_PENDING_SET | 4.3030 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.3030) but 4h close 4.3160 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-31 00:10:09 CST | RECLAIM_PENDING_SET | 4.3500 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.3500) but 4h close 4.3260 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-31 04:10:07 CST | RECLAIM_PENDING_SET | 4.3250 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.3250) but 4h close 4.3440 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-31 08:10:07 CST | RECLAIM_PENDING_SET | 4.3050 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.3050) but 4h close 4.2970 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-31 12:10:10 CST | RECLAIM_PENDING_SET | 4.3080 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.3080) but 4h close 4.3030 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-31 16:10:11 CST | RECLAIM_PENDING_SET | 4.3260 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.3260) but 4h close 4.3270 < entry_high 5.1290; waiting for reclaim. |
| 2026-10-31 20:06:02 CST | RECLAIM_PENDING_SET | 4.3480 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.3480) but 4h close 4.3430 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-01 00:10:18 CST | RECLAIM_PENDING_SET | 4.4790 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.4790) but 4h close 4.4790 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-01 04:10:22 CST | RECLAIM_PENDING_SET | 4.4470 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.4470) but 4h close 4.4410 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-01 08:10:07 CST | RECLAIM_PENDING_SET | 4.4330 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.4330) but 4h close 4.4360 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-01 12:10:08 CST | RECLAIM_PENDING_SET | 4.4030 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.4030) but 4h close 4.4140 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-01 16:10:16 CST | RECLAIM_PENDING_SET | 4.3740 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.3740) but 4h close 4.3720 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-01 20:06:15 CST | RECLAIM_PENDING_SET | 4.3840 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.3840) but 4h close 4.3800 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-02 00:10:39 CST | RECLAIM_PENDING_SET | 4.3260 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.3260) but 4h close 4.3310 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-02 04:10:06 CST | RECLAIM_PENDING_SET | 4.2620 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.2620) but 4h close 4.2630 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-02 08:10:06 CST | RECLAIM_PENDING_SET | 4.2800 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.2800) but 4h close 4.2890 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-02 12:10:07 CST | RECLAIM_PENDING_SET | 4.2830 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.2830) but 4h close 4.2990 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-02 16:10:14 CST | RECLAIM_PENDING_SET | 4.1220 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.1220) but 4h close 4.1090 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-02 20:06:31 CST | RECLAIM_PENDING_SET | 4.1320 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.1320) but 4h close 4.1300 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-03 00:10:14 CST | RECLAIM_PENDING_SET | 4.0200 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.0200) but 4h close 4.0140 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-03 04:10:12 CST | RECLAIM_PENDING_SET | 3.9140 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.9140) but 4h close 3.8930 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-03 08:10:06 CST | RECLAIM_PENDING_SET | 3.8750 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.8750) but 4h close 3.8670 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-03 12:10:08 CST | RECLAIM_PENDING_SET | 3.8260 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.8260) but 4h close 3.8270 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-03 16:10:13 CST | RECLAIM_PENDING_SET | 3.7690 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.7690) but 4h close 3.7840 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-03 20:06:20 CST | RECLAIM_PENDING_SET | 3.8600 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.8600) but 4h close 3.8720 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-04 00:10:09 CST | RECLAIM_PENDING_SET | 3.8430 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.8430) but 4h close 3.8560 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-04 04:10:06 CST | RECLAIM_PENDING_SET | 3.8270 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.8270) but 4h close 3.8230 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-04 08:10:06 CST | RECLAIM_PENDING_SET | 3.8420 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.8420) but 4h close 3.8320 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-04 12:10:16 CST | RECLAIM_PENDING_SET | 3.8070 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.8070) but 4h close 3.7490 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-04 16:10:08 CST | RECLAIM_PENDING_SET | 4.0450 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.0450) but 4h close 4.0210 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-04 20:06:27 CST | RECLAIM_PENDING_SET | 4.0620 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.0620) but 4h close 4.0830 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-05 00:10:22 CST | RECLAIM_PENDING_SET | 4.1600 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.1600) but 4h close 4.1400 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-05 04:10:06 CST | RECLAIM_PENDING_SET | 3.9970 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.9970) but 4h close 3.9870 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-05 08:10:06 CST | RECLAIM_PENDING_SET | 4.0060 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.0060) but 4h close 4.0080 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-05 12:10:08 CST | RECLAIM_PENDING_SET | 4.0110 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.0110) but 4h close 4.0340 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-05 16:10:08 CST | RECLAIM_PENDING_SET | 4.0170 | n/a | 0.00 | 0.00 | Entry zone touched (price=4.0170) but 4h close 4.0170 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-05 20:06:47 CST | RECLAIM_PENDING_SET | 3.9970 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.9970) but 4h close 4.0130 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-06 00:10:16 CST | RECLAIM_PENDING_SET | 3.7130 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.7130) but 4h close 3.7030 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-06 04:10:14 CST | RECLAIM_PENDING_SET | 3.6980 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.6980) but 4h close 3.7110 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-06 08:10:06 CST | RECLAIM_PENDING_SET | 3.6790 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.6790) but 4h close 3.6610 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-06 12:10:13 CST | RECLAIM_PENDING_SET | 3.6670 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.6670) but 4h close 3.6900 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-06 16:10:13 CST | RECLAIM_PENDING_SET | 3.6940 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.6940) but 4h close 3.6960 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-06 20:08:16 CST | RECLAIM_PENDING_SET | 3.7540 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.7540) but 4h close 3.7370 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-07 00:10:10 CST | RECLAIM_PENDING_SET | 3.7390 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.7390) but 4h close 3.7600 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-07 04:10:07 CST | RECLAIM_PENDING_SET | 3.7400 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.7400) but 4h close 3.7370 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-07 08:10:07 CST | RECLAIM_PENDING_SET | 3.7090 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.7090) but 4h close 3.7140 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-07 12:10:12 CST | RECLAIM_PENDING_SET | 3.7410 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.7410) but 4h close 3.7520 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-07 16:10:13 CST | RECLAIM_PENDING_SET | 3.7450 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.7450) but 4h close 3.7410 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-07 20:05:50 CST | RECLAIM_PENDING_SET | 3.6830 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.6830) but 4h close 3.7040 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-08 00:10:08 CST | RECLAIM_PENDING_SET | 3.6670 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.6670) but 4h close 3.6820 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-08 04:10:06 CST | RECLAIM_PENDING_SET | 3.6500 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.6500) but 4h close 3.6480 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-08 08:10:06 CST | RECLAIM_PENDING_SET | 3.7110 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.7110) but 4h close 3.7360 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-08 12:10:11 CST | RECLAIM_PENDING_SET | 3.7040 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.7040) but 4h close 3.7060 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-08 16:10:07 CST | RECLAIM_PENDING_SET | 3.7070 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.7070) but 4h close 3.7090 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-08 20:05:33 CST | RECLAIM_PENDING_SET | 3.7170 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.7170) but 4h close 3.7180 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-09 00:10:11 CST | RECLAIM_PENDING_SET | 3.6970 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.6970) but 4h close 3.7010 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-09 04:10:25 CST | RECLAIM_PENDING_SET | 3.6280 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.6280) but 4h close 3.6400 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-09 08:10:06 CST | RECLAIM_PENDING_SET | 3.6090 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.6090) but 4h close 3.5860 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-09 12:10:08 CST | RECLAIM_PENDING_SET | 3.6270 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.6270) but 4h close 3.6140 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-09 16:10:11 CST | RECLAIM_PENDING_SET | 3.4630 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.4630) but 4h close 3.4780 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-09 20:06:15 CST | RECLAIM_PENDING_SET | 3.5380 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.5380) but 4h close 3.5110 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-10 00:10:11 CST | RECLAIM_PENDING_SET | 3.6420 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.6420) but 4h close 3.6750 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-10 04:10:10 CST | RECLAIM_PENDING_SET | 3.6180 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.6180) but 4h close 3.6140 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-10 08:10:06 CST | RECLAIM_PENDING_SET | 3.6340 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.6340) but 4h close 3.6300 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-10 12:10:08 CST | RECLAIM_PENDING_SET | 3.6050 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.6050) but 4h close 3.5990 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-10 16:10:08 CST | RECLAIM_PENDING_SET | 3.6200 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.6200) but 4h close 3.6380 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-10 20:06:46 CST | RECLAIM_PENDING_SET | 3.6090 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.6090) but 4h close 3.6110 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-11 00:10:11 CST | RECLAIM_PENDING_SET | 3.5630 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.5630) but 4h close 3.5610 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-11 04:10:12 CST | RECLAIM_PENDING_SET | 3.5670 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.5670) but 4h close 3.5770 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-11 08:10:06 CST | RECLAIM_PENDING_SET | 3.5970 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.5970) but 4h close 3.5870 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-11 12:10:10 CST | RECLAIM_PENDING_SET | 3.6810 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.6810) but 4h close 3.6900 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-11 16:10:08 CST | RECLAIM_PENDING_SET | 3.6380 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.6380) but 4h close 3.6290 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-11 20:06:31 CST | RECLAIM_PENDING_SET | 3.7700 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.7700) but 4h close 3.7870 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-12 00:10:12 CST | RECLAIM_PENDING_SET | 3.7640 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.7640) but 4h close 3.7470 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-12 04:10:06 CST | RECLAIM_PENDING_SET | 3.7300 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.7300) but 4h close 3.7220 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-12 08:10:15 CST | RECLAIM_PENDING_SET | 3.5720 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.5720) but 4h close 3.5860 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-12 12:10:09 CST | RECLAIM_PENDING_SET | 3.5570 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.5570) but 4h close 3.5610 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-12 16:10:12 CST | RECLAIM_PENDING_SET | 3.5030 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.5030) but 4h close 3.5060 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-12 20:06:09 CST | RECLAIM_PENDING_SET | 3.4370 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.4370) but 4h close 3.4490 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-13 00:10:25 CST | RECLAIM_PENDING_SET | 3.4440 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.4440) but 4h close 3.4030 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-13 04:10:37 CST | RECLAIM_PENDING_SET | 3.4280 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.4280) but 4h close 3.4270 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-13 08:10:07 CST | RECLAIM_PENDING_SET | 3.4190 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.4190) but 4h close 3.4230 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-13 12:10:18 CST | RECLAIM_PENDING_SET | 3.3340 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.3340) but 4h close 3.3390 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-13 16:10:13 CST | RECLAIM_PENDING_SET | 3.5330 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.5330) but 4h close 3.5090 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-13 20:07:15 CST | RECLAIM_PENDING_SET | 3.5610 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.5610) but 4h close 3.5540 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-14 00:10:19 CST | RECLAIM_PENDING_SET | 3.5250 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.5250) but 4h close 3.5100 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-14 04:10:07 CST | RECLAIM_PENDING_SET | 3.5530 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.5530) but 4h close 3.5470 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-14 08:10:07 CST | RECLAIM_PENDING_SET | 3.4670 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.4670) but 4h close 3.4450 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-14 12:10:13 CST | RECLAIM_PENDING_SET | 3.3340 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.3340) but 4h close 3.3460 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-14 16:10:12 CST | RECLAIM_PENDING_SET | 3.3230 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.3230) but 4h close 3.3180 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-14 20:06:44 CST | RECLAIM_PENDING_SET | 3.3350 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.3350) but 4h close 3.3330 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-15 00:10:52 CST | RECLAIM_PENDING_SET | 3.1460 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.1460) but 4h close 3.2190 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-15 04:10:08 CST | RECLAIM_PENDING_SET | 3.0810 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.0810) but 4h close 3.0890 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-15 08:10:07 CST | RECLAIM_PENDING_SET | 3.0400 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.0400) but 4h close 3.0300 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-15 12:10:07 CST | RECLAIM_PENDING_SET | 3.1190 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.1190) but 4h close 3.1350 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-15 16:10:10 CST | RECLAIM_PENDING_SET | 3.1210 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.1210) but 4h close 3.1190 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-15 20:07:09 CST | RECLAIM_PENDING_SET | 3.1780 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.1780) but 4h close 3.1710 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-16 00:10:11 CST | RECLAIM_PENDING_SET | 3.1310 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.1310) but 4h close 3.1350 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-16 04:11:25 CST | RECLAIM_PENDING_SET | 3.1600 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.1600) but 4h close 3.1720 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-16 08:10:03 CST | API_DELAY_SKIPPED | 3.1600 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error _ssl.c:993: The handshake operation timed out> |
| 2026-11-16 12:10:41 CST | RECLAIM_PENDING_SET | 3.1790 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.1790) but 4h close 3.2040 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-16 16:10:17 CST | RECLAIM_PENDING_SET | 3.1770 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.1770) but 4h close 3.1900 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-16 20:07:09 CST | RECLAIM_PENDING_SET | 3.1900 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.1900) but 4h close 3.2010 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-17 00:10:18 CST | RECLAIM_PENDING_SET | 3.1380 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.1380) but 4h close 3.1480 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-17 04:10:06 CST | RECLAIM_PENDING_SET | 3.1970 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.1970) but 4h close 3.1840 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-17 08:10:07 CST | RECLAIM_PENDING_SET | 3.1630 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.1630) but 4h close 3.1600 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-17 12:10:07 CST | RECLAIM_PENDING_SET | 3.2510 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.2510) but 4h close 3.2800 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-17 16:10:03 CST | API_DELAY_SKIPPED | 3.2510 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-11-17 20:10:15 CST | RECLAIM_PENDING_SET | 3.2840 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.2840) but 4h close 3.2870 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-18 00:10:15 CST | RECLAIM_PENDING_SET | 3.1880 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.1880) but 4h close 3.1730 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-18 04:10:06 CST | RECLAIM_PENDING_SET | 3.1930 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.1930) but 4h close 3.1950 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-18 08:10:08 CST | RECLAIM_PENDING_SET | 3.3790 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.3790) but 4h close 3.3960 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-18 12:10:09 CST | RECLAIM_PENDING_SET | 3.3850 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.3850) but 4h close 3.3870 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-18 16:10:54 CST | RECLAIM_PENDING_SET | 3.3580 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.3580) but 4h close 3.3710 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-18 20:08:44 CST | RECLAIM_PENDING_SET | 3.3410 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.3410) but 4h close 3.3500 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-19 00:10:11 CST | RECLAIM_PENDING_SET | 3.2150 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.2150) but 4h close 3.2110 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-19 04:10:06 CST | RECLAIM_PENDING_SET | 3.2640 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.2640) but 4h close 3.2370 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-19 08:10:08 CST | RECLAIM_PENDING_SET | 3.2910 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.2910) but 4h close 3.3030 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-19 12:10:39 CST | RECLAIM_PENDING_SET | 3.4170 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.4170) but 4h close 3.3860 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-19 16:10:09 CST | RECLAIM_PENDING_SET | 3.4240 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.4240) but 4h close 3.4300 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-19 20:06:47 CST | RECLAIM_PENDING_SET | 3.4040 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.4040) but 4h close 3.4060 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-20 00:10:09 CST | RECLAIM_PENDING_SET | 3.2740 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.2740) but 4h close 3.2740 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-20 04:10:07 CST | RECLAIM_PENDING_SET | 3.2690 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.2690) but 4h close 3.2830 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-20 08:10:07 CST | RECLAIM_PENDING_SET | 3.2220 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.2220) but 4h close 3.2090 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-20 12:10:07 CST | RECLAIM_PENDING_SET | 3.0300 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.0300) but 4h close 3.0500 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-20 16:10:08 CST | RECLAIM_PENDING_SET | 3.0380 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.0380) but 4h close 3.0430 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-20 20:06:27 CST | RECLAIM_PENDING_SET | 2.9630 | n/a | 0.00 | 0.00 | Entry zone touched (price=2.9630) but 4h close 2.9740 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-21 00:10:09 CST | RECLAIM_PENDING_SET | 2.8740 | n/a | 0.00 | 0.00 | Entry zone touched (price=2.8740) but 4h close 2.8480 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-22 17:32:10 CST | RECLAIM_PENDING_SET | 2.9060 | n/a | 0.00 | 0.00 | Entry zone touched (price=2.9060) but 4h close 2.8640 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-22 20:06:05 CST | RECLAIM_PENDING_SET | 3.0050 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.0050) but 4h close 2.9840 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-23 21:07:29 CST | RECLAIM_PENDING_SET | 2.9960 | n/a | 0.00 | 0.00 | Entry zone touched (price=2.9960) but 4h close 3.0070 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-24 00:10:03 CST | API_DELAY_SKIPPED | 2.9960 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 04:10:02 CST | API_DELAY_SKIPPED | 2.9960 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 08:10:02 CST | API_DELAY_SKIPPED | 2.9960 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 12:10:02 CST | API_DELAY_SKIPPED | 2.9960 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 16:10:02 CST | API_DELAY_SKIPPED | 2.9960 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-25 00:10:55 CST | RECLAIM_PENDING_SET | 2.8170 | n/a | 0.00 | 0.00 | Entry zone touched (price=2.8170) but 4h close 2.8190 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-25 20:11:00 CST | RECLAIM_PENDING_SET | 2.8140 | n/a | 0.00 | 0.00 | Entry zone touched (price=2.8140) but 4h close 2.8150 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-26 00:10:02 CST | API_DELAY_SKIPPED | 2.7400 | n/a | 0.00 | 0.00 | 4h kline unavailable; state update skipped: RemoteDisconnected: Remote end closed connection without response |
| 2026-11-26 04:10:47 CST | RECLAIM_PENDING_SET | 2.9310 | n/a | 0.00 | 0.00 | Entry zone touched (price=2.9310) but 4h close 2.9200 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-26 08:10:51 CST | RECLAIM_PENDING_SET | 3.0760 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.0760) but 4h close 3.0550 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-26 12:10:49 CST | RECLAIM_PENDING_SET | 3.0510 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.0510) but 4h close 3.0520 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-26 20:12:51 CST | RECLAIM_PENDING_SET | 3.0780 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.0780) but 4h close 3.0720 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-27 00:10:59 CST | RECLAIM_PENDING_SET | 3.0750 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.0750) but 4h close 3.0640 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-27 04:10:48 CST | RECLAIM_PENDING_SET | 3.0830 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.0830) but 4h close 3.0810 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-27 08:10:07 CST | RECLAIM_PENDING_SET | 3.0560 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.0560) but 4h close 3.0500 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-27 12:10:08 CST | RECLAIM_PENDING_SET | 3.1030 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.1030) but 4h close 3.1060 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-27 16:10:09 CST | RECLAIM_PENDING_SET | 3.1030 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.1030) but 4h close 3.0850 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-27 20:06:25 CST | RECLAIM_PENDING_SET | 3.1120 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.1120) but 4h close 3.1200 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-28 00:10:11 CST | RECLAIM_PENDING_SET | 3.0160 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.0160) but 4h close 3.0070 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-28 04:10:06 CST | RECLAIM_PENDING_SET | 3.0540 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.0540) but 4h close 3.0560 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-28 08:10:07 CST | RECLAIM_PENDING_SET | 3.0210 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.0210) but 4h close 3.0210 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-28 12:10:07 CST | RECLAIM_PENDING_SET | 3.0550 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.0550) but 4h close 3.0590 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-28 16:10:10 CST | RECLAIM_PENDING_SET | 3.0230 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.0230) but 4h close 3.0320 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-28 20:07:12 CST | RECLAIM_PENDING_SET | 2.9920 | n/a | 0.00 | 0.00 | Entry zone touched (price=2.9920) but 4h close 2.9870 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-29 00:10:14 CST | RECLAIM_PENDING_SET | 2.9610 | n/a | 0.00 | 0.00 | Entry zone touched (price=2.9610) but 4h close 2.9630 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-29 04:10:07 CST | RECLAIM_PENDING_SET | 2.9390 | n/a | 0.00 | 0.00 | Entry zone touched (price=2.9390) but 4h close 2.9380 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-29 08:10:07 CST | RECLAIM_PENDING_SET | 2.9670 | n/a | 0.00 | 0.00 | Entry zone touched (price=2.9670) but 4h close 2.9700 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-29 12:10:09 CST | RECLAIM_PENDING_SET | 2.9320 | n/a | 0.00 | 0.00 | Entry zone touched (price=2.9320) but 4h close 2.9310 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-29 16:10:11 CST | RECLAIM_PENDING_SET | 2.9420 | n/a | 0.00 | 0.00 | Entry zone touched (price=2.9420) but 4h close 2.9360 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-29 20:06:16 CST | RECLAIM_PENDING_SET | 2.9110 | n/a | 0.00 | 0.00 | Entry zone touched (price=2.9110) but 4h close 2.9150 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-30 00:10:24 CST | RECLAIM_PENDING_SET | 2.9460 | n/a | 0.00 | 0.00 | Entry zone touched (price=2.9460) but 4h close 2.9570 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-30 04:10:07 CST | RECLAIM_PENDING_SET | 2.9970 | n/a | 0.00 | 0.00 | Entry zone touched (price=2.9970) but 4h close 2.9970 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-30 08:10:09 CST | RECLAIM_PENDING_SET | 2.9600 | n/a | 0.00 | 0.00 | Entry zone touched (price=2.9600) but 4h close 2.9620 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-30 12:10:08 CST | RECLAIM_PENDING_SET | 2.9920 | n/a | 0.00 | 0.00 | Entry zone touched (price=2.9920) but 4h close 2.9940 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-30 16:10:09 CST | RECLAIM_PENDING_SET | 2.9880 | n/a | 0.00 | 0.00 | Entry zone touched (price=2.9880) but 4h close 2.9940 < entry_high 5.1290; waiting for reclaim. |
| 2026-11-30 20:06:13 CST | RECLAIM_PENDING_SET | 2.9570 | n/a | 0.00 | 0.00 | Entry zone touched (price=2.9570) but 4h close 2.9650 < entry_high 5.1290; waiting for reclaim. |
| 2026-12-01 00:10:15 CST | RECLAIM_PENDING_SET | 2.9490 | n/a | 0.00 | 0.00 | Entry zone touched (price=2.9490) but 4h close 2.9430 < entry_high 5.1290; waiting for reclaim. |
| 2026-12-01 04:10:19 CST | RECLAIM_PENDING_SET | 2.9310 | n/a | 0.00 | 0.00 | Entry zone touched (price=2.9310) but 4h close 2.9310 < entry_high 5.1290; waiting for reclaim. |
| 2026-12-01 08:10:11 CST | RECLAIM_PENDING_SET | 3.1200 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.1200) but 4h close 3.1410 < entry_high 5.1290; waiting for reclaim. |
| 2026-12-01 12:10:07 CST | RECLAIM_PENDING_SET | 3.3150 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.3150) but 4h close 3.3220 < entry_high 5.1290; waiting for reclaim. |
| 2026-12-01 16:10:14 CST | RECLAIM_PENDING_SET | 3.2680 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.2680) but 4h close 3.2770 < entry_high 5.1290; waiting for reclaim. |
| 2026-12-01 20:06:56 CST | RECLAIM_PENDING_SET | 3.2730 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.2730) but 4h close 3.2710 < entry_high 5.1290; waiting for reclaim. |
| 2026-12-02 00:10:47 CST | RECLAIM_PENDING_SET | 3.2580 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.2580) but 4h close 3.2430 < entry_high 5.1290; waiting for reclaim. |
| 2026-12-02 04:10:05 CST | RECLAIM_PENDING_SET | 3.2800 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.2800) but 4h close 3.2700 < entry_high 5.1290; waiting for reclaim. |
| 2026-12-02 08:10:05 CST | RECLAIM_PENDING_SET | 3.1460 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.1460) but 4h close 3.1500 < entry_high 5.1290; waiting for reclaim. |
| 2026-12-02 12:10:05 CST | RECLAIM_PENDING_SET | 3.1080 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.1080) but 4h close 3.1040 < entry_high 5.1290; waiting for reclaim. |
| 2026-12-02 16:10:07 CST | RECLAIM_PENDING_SET | 3.1370 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.1370) but 4h close 3.1150 < entry_high 5.1290; waiting for reclaim. |
| 2026-12-02 20:06:08 CST | RECLAIM_PENDING_SET | 3.1340 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.1340) but 4h close 3.1280 < entry_high 5.1290; waiting for reclaim. |
| 2026-12-03 00:10:11 CST | RECLAIM_PENDING_SET | 3.1210 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.1210) but 4h close 3.1190 < entry_high 5.1290; waiting for reclaim. |
| 2026-12-03 12:10:07 CST | RECLAIM_PENDING_SET | 3.2790 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.2790) but 4h close 3.2510 < entry_high 5.1290; waiting for reclaim. |
| 2026-12-03 16:10:09 CST | RECLAIM_PENDING_SET | 3.1620 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.1620) but 4h close 3.1360 < entry_high 5.1290; waiting for reclaim. |
| 2026-12-03 20:06:11 CST | RECLAIM_PENDING_SET | 3.0780 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.0780) but 4h close 3.1070 < entry_high 5.1290; waiting for reclaim. |
| 2026-12-04 00:10:15 CST | RECLAIM_PENDING_SET | 3.4770 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.4770) but 4h close 3.5160 < entry_high 5.1290; waiting for reclaim. |

### ENAUSDT `cc2cd8f25f45`

- 当前状态：`WATCHING`
- 来源扫描：`db162d839237` rank 2

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-10-21 20:06:23 CST | PLAN_CREATED | 0.20960 | n/a | 0.00 | 0.00 | Imported rank 2 from scan db162d839237; entry zone 0.20843017-0.2102288. |
| 2026-10-21 20:06:28 CST | RECLAIM_PENDING_SET | 0.20960 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.20960) but 4h close 0.20960 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-22 12:10:07 CST | RECLAIM_PENDING_SET | 0.20610 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.20610) but 4h close 0.20600 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-22 16:10:11 CST | RECLAIM_PENDING_SET | 0.19780 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.19780) but 4h close 0.19800 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-22 20:06:29 CST | RECLAIM_PENDING_SET | 0.19830 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.19830) but 4h close 0.19860 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-23 00:10:14 CST | RECLAIM_PENDING_SET | 0.19940 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.19940) but 4h close 0.19870 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-23 04:10:07 CST | RECLAIM_PENDING_SET | 0.19980 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.19980) but 4h close 0.19980 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-23 08:10:06 CST | RECLAIM_PENDING_SET | 0.19830 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.19830) but 4h close 0.19830 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-23 12:10:08 CST | RECLAIM_PENDING_SET | 0.19990 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.19990) but 4h close 0.20020 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-23 16:10:07 CST | RECLAIM_PENDING_SET | 0.20040 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.20040) but 4h close 0.20040 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-23 20:06:34 CST | RECLAIM_PENDING_SET | 0.20050 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.20050) but 4h close 0.20070 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-24 00:10:42 CST | RECLAIM_PENDING_SET | 0.20650 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.20650) but 4h close 0.20710 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-24 04:10:07 CST | RECLAIM_PENDING_SET | 0.20820 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.20820) but 4h close 0.20850 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-24 08:10:11 CST | RECLAIM_PENDING_SET | 0.19760 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.19760) but 4h close 0.19920 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-24 12:10:10 CST | RECLAIM_PENDING_SET | 0.19920 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.19920) but 4h close 0.19960 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-24 16:10:18 CST | RECLAIM_PENDING_SET | 0.19040 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.19040) but 4h close 0.19010 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-24 20:06:32 CST | RECLAIM_PENDING_SET | 0.18950 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.18950) but 4h close 0.19000 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-25 00:10:19 CST | RECLAIM_PENDING_SET | 0.18690 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.18690) but 4h close 0.18690 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-25 04:10:07 CST | RECLAIM_PENDING_SET | 0.18990 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.18990) but 4h close 0.18790 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-25 08:10:08 CST | RECLAIM_PENDING_SET | 0.19480 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.19480) but 4h close 0.19540 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-25 12:10:08 CST | RECLAIM_PENDING_SET | 0.19660 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.19660) but 4h close 0.19610 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-25 16:10:08 CST | RECLAIM_PENDING_SET | 0.19390 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.19390) but 4h close 0.19450 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-25 20:06:17 CST | RECLAIM_PENDING_SET | 0.19610 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.19610) but 4h close 0.19620 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-26 00:10:27 CST | RECLAIM_PENDING_SET | 0.20470 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.20470) but 4h close 0.20320 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-26 04:10:07 CST | RECLAIM_PENDING_SET | 0.20630 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.20630) but 4h close 0.20740 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-26 08:10:07 CST | RECLAIM_PENDING_SET | 0.20700 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.20700) but 4h close 0.20690 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-26 12:10:12 CST | RECLAIM_PENDING_SET | 0.20340 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.20340) but 4h close 0.20310 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-26 16:10:12 CST | RECLAIM_PENDING_SET | 0.20480 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.20480) but 4h close 0.20490 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-26 20:06:18 CST | RECLAIM_PENDING_SET | 0.20560 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.20560) but 4h close 0.20600 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-27 04:10:06 CST | RECLAIM_PENDING_SET | 0.20900 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.20900) but 4h close 0.20900 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-27 08:10:06 CST | RECLAIM_PENDING_SET | 0.20810 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.20810) but 4h close 0.20720 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-27 12:10:06 CST | RECLAIM_PENDING_SET | 0.20990 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.20990) but 4h close 0.20880 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-27 16:10:06 CST | RECLAIM_PENDING_SET | 0.20650 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.20650) but 4h close 0.20640 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-27 20:05:39 CST | RECLAIM_PENDING_SET | 0.20090 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.20090) but 4h close 0.20100 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-28 08:10:07 CST | RECLAIM_PENDING_SET | 0.20800 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.20800) but 4h close 0.20870 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-28 12:10:07 CST | RECLAIM_PENDING_SET | 0.20550 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.20550) but 4h close 0.20700 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-28 16:10:07 CST | RECLAIM_PENDING_SET | 0.20830 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.20830) but 4h close 0.20690 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-28 20:06:00 CST | RECLAIM_PENDING_SET | 0.20270 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.20270) but 4h close 0.20380 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-29 00:10:13 CST | RECLAIM_PENDING_SET | 0.19600 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.19600) but 4h close 0.19630 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-29 08:10:06 CST | RECLAIM_PENDING_SET | 0.20940 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.20940) but 4h close 0.20970 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-29 12:10:09 CST | RECLAIM_PENDING_SET | 0.19560 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.19560) but 4h close 0.19580 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-29 16:10:10 CST | RECLAIM_PENDING_SET | 0.19680 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.19680) but 4h close 0.19600 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-29 20:06:14 CST | RECLAIM_PENDING_SET | 0.20160 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.20160) but 4h close 0.20250 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-30 04:10:07 CST | RECLAIM_PENDING_SET | 0.20500 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.20500) but 4h close 0.20940 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-30 08:10:08 CST | RECLAIM_PENDING_SET | 0.17110 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.17110) but 4h close 0.17550 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-30 12:10:08 CST | RECLAIM_PENDING_SET | 0.18430 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.18430) but 4h close 0.18560 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-30 16:10:12 CST | RECLAIM_PENDING_SET | 0.18890 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.18890) but 4h close 0.18930 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-30 20:06:27 CST | RECLAIM_PENDING_SET | 0.18390 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.18390) but 4h close 0.18560 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-31 00:10:09 CST | RECLAIM_PENDING_SET | 0.19090 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.19090) but 4h close 0.19020 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-31 04:10:07 CST | RECLAIM_PENDING_SET | 0.18680 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.18680) but 4h close 0.18810 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-31 08:10:08 CST | RECLAIM_PENDING_SET | 0.18930 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.18930) but 4h close 0.19020 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-31 12:10:11 CST | RECLAIM_PENDING_SET | 0.19230 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.19230) but 4h close 0.19250 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-31 16:10:12 CST | RECLAIM_PENDING_SET | 0.19420 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.19420) but 4h close 0.19410 < entry_high 0.21023; waiting for reclaim. |
| 2026-10-31 20:06:02 CST | RECLAIM_PENDING_SET | 0.19160 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.19160) but 4h close 0.19180 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-01 00:10:19 CST | RECLAIM_PENDING_SET | 0.19470 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.19470) but 4h close 0.19430 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-01 04:10:23 CST | RECLAIM_PENDING_SET | 0.18990 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.18990) but 4h close 0.18920 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-01 08:10:07 CST | RECLAIM_PENDING_SET | 0.18940 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.18940) but 4h close 0.18890 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-01 12:10:08 CST | RECLAIM_PENDING_SET | 0.18710 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.18710) but 4h close 0.18820 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-01 16:10:17 CST | RECLAIM_PENDING_SET | 0.18790 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.18790) but 4h close 0.18850 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-01 20:06:16 CST | RECLAIM_PENDING_SET | 0.18670 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.18670) but 4h close 0.18700 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-02 00:10:40 CST | RECLAIM_PENDING_SET | 0.18450 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.18450) but 4h close 0.18520 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-02 04:10:06 CST | RECLAIM_PENDING_SET | 0.18130 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.18130) but 4h close 0.18080 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-02 08:10:07 CST | RECLAIM_PENDING_SET | 0.18300 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.18300) but 4h close 0.18320 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-02 12:10:07 CST | RECLAIM_PENDING_SET | 0.18480 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.18480) but 4h close 0.18540 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-02 16:10:15 CST | RECLAIM_PENDING_SET | 0.17900 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.17900) but 4h close 0.17850 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-02 20:06:32 CST | RECLAIM_PENDING_SET | 0.17920 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.17920) but 4h close 0.17890 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-03 00:10:15 CST | RECLAIM_PENDING_SET | 0.17450 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.17450) but 4h close 0.17510 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-03 04:10:12 CST | RECLAIM_PENDING_SET | 0.17100 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.17100) but 4h close 0.17070 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-03 08:10:07 CST | RECLAIM_PENDING_SET | 0.17080 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.17080) but 4h close 0.17070 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-03 12:10:08 CST | RECLAIM_PENDING_SET | 0.17010 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.17010) but 4h close 0.17020 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-03 16:10:14 CST | RECLAIM_PENDING_SET | 0.16740 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.16740) but 4h close 0.16840 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-03 20:06:21 CST | RECLAIM_PENDING_SET | 0.17140 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.17140) but 4h close 0.17150 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-04 00:10:09 CST | RECLAIM_PENDING_SET | 0.17150 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.17150) but 4h close 0.17220 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-04 04:10:06 CST | RECLAIM_PENDING_SET | 0.17280 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.17280) but 4h close 0.17230 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-04 08:10:07 CST | RECLAIM_PENDING_SET | 0.17510 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.17510) but 4h close 0.17480 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-04 12:10:17 CST | RECLAIM_PENDING_SET | 0.17090 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.17090) but 4h close 0.16930 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-04 16:10:09 CST | RECLAIM_PENDING_SET | 0.18180 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.18180) but 4h close 0.18080 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-04 20:06:28 CST | RECLAIM_PENDING_SET | 0.18240 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.18240) but 4h close 0.18320 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-05 00:10:23 CST | RECLAIM_PENDING_SET | 0.18640 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.18640) but 4h close 0.18580 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-05 04:10:06 CST | RECLAIM_PENDING_SET | 0.17820 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.17820) but 4h close 0.17810 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-05 08:10:07 CST | RECLAIM_PENDING_SET | 0.18130 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.18130) but 4h close 0.18100 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-05 12:10:09 CST | RECLAIM_PENDING_SET | 0.18050 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.18050) but 4h close 0.18140 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-05 16:10:09 CST | RECLAIM_PENDING_SET | 0.18020 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.18020) but 4h close 0.17950 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-05 20:06:47 CST | RECLAIM_PENDING_SET | 0.17880 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.17880) but 4h close 0.17940 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-06 00:10:16 CST | RECLAIM_PENDING_SET | 0.16310 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.16310) but 4h close 0.16270 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-06 04:10:14 CST | RECLAIM_PENDING_SET | 0.16470 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.16470) but 4h close 0.16510 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-06 08:10:07 CST | RECLAIM_PENDING_SET | 0.16050 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.16050) but 4h close 0.16030 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-06 12:10:13 CST | RECLAIM_PENDING_SET | 0.16320 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.16320) but 4h close 0.16330 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-06 16:10:14 CST | RECLAIM_PENDING_SET | 0.16400 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.16400) but 4h close 0.16430 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-06 20:08:17 CST | RECLAIM_PENDING_SET | 0.16690 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.16690) but 4h close 0.16620 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-07 00:10:11 CST | RECLAIM_PENDING_SET | 0.16630 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.16630) but 4h close 0.16760 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-07 04:10:07 CST | RECLAIM_PENDING_SET | 0.16640 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.16640) but 4h close 0.16600 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-07 08:10:07 CST | RECLAIM_PENDING_SET | 0.16380 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.16380) but 4h close 0.16370 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-07 12:10:12 CST | RECLAIM_PENDING_SET | 0.16450 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.16450) but 4h close 0.16460 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-07 16:10:13 CST | RECLAIM_PENDING_SET | 0.16470 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.16470) but 4h close 0.16440 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-07 20:05:50 CST | RECLAIM_PENDING_SET | 0.16060 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.16060) but 4h close 0.16110 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-08 00:10:08 CST | RECLAIM_PENDING_SET | 0.15790 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.15790) but 4h close 0.15830 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-08 04:10:06 CST | RECLAIM_PENDING_SET | 0.15750 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.15750) but 4h close 0.15720 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-08 08:10:06 CST | RECLAIM_PENDING_SET | 0.15810 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.15810) but 4h close 0.15880 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-08 12:10:11 CST | RECLAIM_PENDING_SET | 0.15470 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.15470) but 4h close 0.15460 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-08 16:10:07 CST | RECLAIM_PENDING_SET | 0.15420 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.15420) but 4h close 0.15470 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-08 20:05:33 CST | RECLAIM_PENDING_SET | 0.15490 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.15490) but 4h close 0.15500 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-09 00:10:11 CST | RECLAIM_PENDING_SET | 0.15380 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.15380) but 4h close 0.15410 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-09 04:10:25 CST | RECLAIM_PENDING_SET | 0.15330 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.15330) but 4h close 0.15400 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-09 08:10:07 CST | RECLAIM_PENDING_SET | 0.14940 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.14940) but 4h close 0.14880 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-09 12:10:08 CST | RECLAIM_PENDING_SET | 0.15360 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.15360) but 4h close 0.15320 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-09 16:10:12 CST | RECLAIM_PENDING_SET | 0.14690 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.14690) but 4h close 0.14650 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-09 20:06:16 CST | RECLAIM_PENDING_SET | 0.15200 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.15200) but 4h close 0.15090 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-10 00:10:11 CST | RECLAIM_PENDING_SET | 0.15570 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.15570) but 4h close 0.15740 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-10 04:10:10 CST | RECLAIM_PENDING_SET | 0.15570 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.15570) but 4h close 0.15590 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-10 08:10:07 CST | RECLAIM_PENDING_SET | 0.15350 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.15350) but 4h close 0.15340 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-10 12:10:08 CST | RECLAIM_PENDING_SET | 0.15270 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.15270) but 4h close 0.15230 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-10 16:10:09 CST | RECLAIM_PENDING_SET | 0.15320 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.15320) but 4h close 0.15360 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-10 20:06:47 CST | RECLAIM_PENDING_SET | 0.15320 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.15320) but 4h close 0.15320 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-11 00:10:12 CST | RECLAIM_PENDING_SET | 0.14970 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.14970) but 4h close 0.14940 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-11 04:10:12 CST | RECLAIM_PENDING_SET | 0.14830 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.14830) but 4h close 0.14880 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-11 08:10:07 CST | RECLAIM_PENDING_SET | 0.15150 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.15150) but 4h close 0.15010 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-11 12:10:10 CST | RECLAIM_PENDING_SET | 0.15370 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.15370) but 4h close 0.15400 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-11 16:10:09 CST | RECLAIM_PENDING_SET | 0.15310 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.15310) but 4h close 0.15300 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-11 20:06:32 CST | RECLAIM_PENDING_SET | 0.15260 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.15260) but 4h close 0.15290 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-12 00:10:12 CST | RECLAIM_PENDING_SET | 0.15480 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.15480) but 4h close 0.15440 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-12 04:10:06 CST | RECLAIM_PENDING_SET | 0.15090 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.15090) but 4h close 0.15080 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-12 08:10:15 CST | RECLAIM_PENDING_SET | 0.14550 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.14550) but 4h close 0.14560 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-12 12:10:09 CST | RECLAIM_PENDING_SET | 0.14400 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.14400) but 4h close 0.14400 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-12 16:10:13 CST | RECLAIM_PENDING_SET | 0.14200 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.14200) but 4h close 0.14210 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-12 20:06:10 CST | RECLAIM_PENDING_SET | 0.14060 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.14060) but 4h close 0.14110 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-13 00:10:26 CST | RECLAIM_PENDING_SET | 0.14150 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.14150) but 4h close 0.13960 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-13 04:10:38 CST | RECLAIM_PENDING_SET | 0.13990 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.13990) but 4h close 0.13980 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-13 08:10:08 CST | RECLAIM_PENDING_SET | 0.14040 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.14040) but 4h close 0.14040 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-13 12:10:18 CST | RECLAIM_PENDING_SET | 0.13410 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.13410) but 4h close 0.13450 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-13 16:10:14 CST | RECLAIM_PENDING_SET | 0.13820 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.13820) but 4h close 0.13780 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-13 20:07:16 CST | RECLAIM_PENDING_SET | 0.13840 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.13840) but 4h close 0.13790 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-14 00:10:20 CST | RECLAIM_PENDING_SET | 0.13760 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.13760) but 4h close 0.13710 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-14 04:10:07 CST | RECLAIM_PENDING_SET | 0.13700 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.13700) but 4h close 0.13680 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-14 08:10:08 CST | RECLAIM_PENDING_SET | 0.13460 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.13460) but 4h close 0.13450 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-14 12:10:13 CST | RECLAIM_PENDING_SET | 0.12890 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.12890) but 4h close 0.12890 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-14 16:10:12 CST | RECLAIM_PENDING_SET | 0.12800 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.12800) but 4h close 0.12750 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-14 20:06:45 CST | RECLAIM_PENDING_SET | 0.12710 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.12710) but 4h close 0.12710 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-15 00:10:53 CST | RECLAIM_PENDING_SET | 0.12070 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.12070) but 4h close 0.12290 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-15 04:10:08 CST | RECLAIM_PENDING_SET | 0.11820 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.11820) but 4h close 0.11870 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-15 08:10:07 CST | RECLAIM_PENDING_SET | 0.11490 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.11490) but 4h close 0.11510 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-15 12:10:07 CST | RECLAIM_PENDING_SET | 0.11890 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.11890) but 4h close 0.11930 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-15 16:10:11 CST | RECLAIM_PENDING_SET | 0.11760 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.11760) but 4h close 0.11760 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-15 20:07:09 CST | RECLAIM_PENDING_SET | 0.12070 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.12070) but 4h close 0.12030 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-16 00:10:12 CST | RECLAIM_PENDING_SET | 0.12010 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.12010) but 4h close 0.11970 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-16 04:11:26 CST | RECLAIM_PENDING_SET | 0.12010 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.12010) but 4h close 0.12070 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-16 08:10:03 CST | API_DELAY_SKIPPED | 0.12010 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error _ssl.c:993: The handshake operation timed out> |
| 2026-11-16 12:10:42 CST | RECLAIM_PENDING_SET | 0.11850 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.11850) but 4h close 0.11940 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-16 16:10:18 CST | RECLAIM_PENDING_SET | 0.11750 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.11750) but 4h close 0.11810 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-16 20:07:10 CST | RECLAIM_PENDING_SET | 0.11660 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.11660) but 4h close 0.11700 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-17 00:10:18 CST | RECLAIM_PENDING_SET | 0.11620 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.11620) but 4h close 0.11670 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-17 04:10:07 CST | RECLAIM_PENDING_SET | 0.11720 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.11720) but 4h close 0.11690 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-17 08:10:08 CST | RECLAIM_PENDING_SET | 0.11460 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.11460) but 4h close 0.11480 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-17 12:10:07 CST | RECLAIM_PENDING_SET | 0.11630 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.11630) but 4h close 0.11670 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-17 16:10:03 CST | API_DELAY_SKIPPED | 0.11630 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-11-17 20:10:17 CST | RECLAIM_PENDING_SET | 0.11770 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.11770) but 4h close 0.11790 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-18 00:10:16 CST | RECLAIM_PENDING_SET | 0.11570 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.11570) but 4h close 0.11500 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-18 04:10:07 CST | RECLAIM_PENDING_SET | 0.11490 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.11490) but 4h close 0.11510 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-18 08:10:08 CST | RECLAIM_PENDING_SET | 0.11770 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.11770) but 4h close 0.11810 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-18 12:10:10 CST | RECLAIM_PENDING_SET | 0.11370 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.11370) but 4h close 0.11420 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-18 16:10:56 CST | RECLAIM_PENDING_SET | 0.11310 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.11310) but 4h close 0.11370 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-18 20:08:47 CST | RECLAIM_PENDING_SET | 0.11160 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.11160) but 4h close 0.11200 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-19 00:10:11 CST | RECLAIM_PENDING_SET | 0.10900 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10900) but 4h close 0.10910 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-19 04:10:06 CST | RECLAIM_PENDING_SET | 0.11080 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.11080) but 4h close 0.11070 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-19 08:10:08 CST | RECLAIM_PENDING_SET | 0.11160 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.11160) but 4h close 0.11200 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-19 12:10:39 CST | RECLAIM_PENDING_SET | 0.11310 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.11310) but 4h close 0.11290 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-19 16:10:11 CST | RECLAIM_PENDING_SET | 0.11070 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.11070) but 4h close 0.11150 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-19 20:06:48 CST | RECLAIM_PENDING_SET | 0.11110 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.11110) but 4h close 0.11140 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-20 00:10:10 CST | RECLAIM_PENDING_SET | 0.10670 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10670) but 4h close 0.10680 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-20 04:10:07 CST | RECLAIM_PENDING_SET | 0.10530 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10530) but 4h close 0.10640 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-20 08:10:07 CST | RECLAIM_PENDING_SET | 0.10500 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10500) but 4h close 0.10490 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-20 12:10:08 CST | RECLAIM_PENDING_SET | 0.10200 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10200) but 4h close 0.10260 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-20 16:10:09 CST | RECLAIM_PENDING_SET | 0.10570 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10570) but 4h close 0.10560 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-20 20:06:28 CST | RECLAIM_PENDING_SET | 0.10400 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10400) but 4h close 0.10440 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-21 00:10:09 CST | RECLAIM_PENDING_SET | 0.09890 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09890) but 4h close 0.09800 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-22 17:32:10 CST | RECLAIM_PENDING_SET | 0.09920 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09920) but 4h close 0.09790 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-22 20:06:07 CST | RECLAIM_PENDING_SET | 0.10280 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10280) but 4h close 0.10240 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-23 21:07:29 CST | RECLAIM_PENDING_SET | 0.10330 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10330) but 4h close 0.10380 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-24 00:10:03 CST | API_DELAY_SKIPPED | 0.10330 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 04:10:02 CST | API_DELAY_SKIPPED | 0.10330 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 08:10:02 CST | API_DELAY_SKIPPED | 0.10330 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 12:10:02 CST | API_DELAY_SKIPPED | 0.10330 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 16:10:02 CST | API_DELAY_SKIPPED | 0.10330 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-25 00:11:01 CST | RECLAIM_PENDING_SET | 0.09750 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09750) but 4h close 0.09750 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-25 20:11:05 CST | RECLAIM_PENDING_SET | 0.09420 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09420) but 4h close 0.09420 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-26 00:11:46 CST | RECLAIM_PENDING_SET | 0.09240 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09240) but 4h close 0.09240 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-26 04:10:56 CST | RECLAIM_PENDING_SET | 0.09950 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09950) but 4h close 0.09940 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-26 08:10:56 CST | RECLAIM_PENDING_SET | 0.10130 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10130) but 4h close 0.10090 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-26 12:10:54 CST | RECLAIM_PENDING_SET | 0.10350 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10350) but 4h close 0.10340 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-26 20:12:56 CST | RECLAIM_PENDING_SET | 0.10280 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10280) but 4h close 0.10280 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-27 00:11:06 CST | RECLAIM_PENDING_SET | 0.10030 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10030) but 4h close 0.10000 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-27 04:10:53 CST | RECLAIM_PENDING_SET | 0.10160 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10160) but 4h close 0.10150 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-27 08:10:08 CST | RECLAIM_PENDING_SET | 0.10040 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10040) but 4h close 0.10030 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-27 12:10:08 CST | RECLAIM_PENDING_SET | 0.10450 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10450) but 4h close 0.10450 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-27 16:10:10 CST | RECLAIM_PENDING_SET | 0.10680 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10680) but 4h close 0.10650 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-27 20:06:26 CST | RECLAIM_PENDING_SET | 0.10830 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10830) but 4h close 0.10840 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-28 00:10:12 CST | RECLAIM_PENDING_SET | 0.10310 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10310) but 4h close 0.10280 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-28 04:10:07 CST | RECLAIM_PENDING_SET | 0.10400 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10400) but 4h close 0.10420 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-28 08:10:07 CST | RECLAIM_PENDING_SET | 0.10410 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10410) but 4h close 0.10420 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-28 12:10:08 CST | RECLAIM_PENDING_SET | 0.10300 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10300) but 4h close 0.10280 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-28 16:10:12 CST | RECLAIM_PENDING_SET | 0.10240 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10240) but 4h close 0.10240 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-28 20:07:13 CST | RECLAIM_PENDING_SET | 0.10130 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10130) but 4h close 0.10120 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-29 00:10:16 CST | RECLAIM_PENDING_SET | 0.09960 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09960) but 4h close 0.09970 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-29 04:10:08 CST | RECLAIM_PENDING_SET | 0.10030 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10030) but 4h close 0.10020 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-29 08:10:07 CST | RECLAIM_PENDING_SET | 0.10100 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10100) but 4h close 0.10110 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-29 12:10:09 CST | RECLAIM_PENDING_SET | 0.10050 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10050) but 4h close 0.10050 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-29 16:10:11 CST | RECLAIM_PENDING_SET | 0.10020 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10020) but 4h close 0.10010 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-29 20:06:17 CST | RECLAIM_PENDING_SET | 0.09890 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09890) but 4h close 0.09880 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-30 00:10:24 CST | RECLAIM_PENDING_SET | 0.10040 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10040) but 4h close 0.10050 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-30 04:10:08 CST | RECLAIM_PENDING_SET | 0.10090 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10090) but 4h close 0.10110 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-30 08:10:09 CST | RECLAIM_PENDING_SET | 0.09930 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09930) but 4h close 0.09960 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-30 12:10:08 CST | RECLAIM_PENDING_SET | 0.10070 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10070) but 4h close 0.10070 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-30 16:10:10 CST | RECLAIM_PENDING_SET | 0.10110 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10110) but 4h close 0.10110 < entry_high 0.21023; waiting for reclaim. |
| 2026-11-30 20:06:14 CST | RECLAIM_PENDING_SET | 0.09950 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09950) but 4h close 0.09950 < entry_high 0.21023; waiting for reclaim. |
| 2026-12-01 00:10:16 CST | RECLAIM_PENDING_SET | 0.09820 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09820) but 4h close 0.09790 < entry_high 0.21023; waiting for reclaim. |
| 2026-12-01 04:10:19 CST | RECLAIM_PENDING_SET | 0.09840 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09840) but 4h close 0.09850 < entry_high 0.21023; waiting for reclaim. |
| 2026-12-01 08:10:12 CST | RECLAIM_PENDING_SET | 0.10350 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10350) but 4h close 0.10400 < entry_high 0.21023; waiting for reclaim. |
| 2026-12-01 12:10:07 CST | RECLAIM_PENDING_SET | 0.10900 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10900) but 4h close 0.10900 < entry_high 0.21023; waiting for reclaim. |
| 2026-12-01 16:10:15 CST | RECLAIM_PENDING_SET | 0.10690 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10690) but 4h close 0.10720 < entry_high 0.21023; waiting for reclaim. |
| 2026-12-01 20:06:57 CST | RECLAIM_PENDING_SET | 0.10940 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10940) but 4h close 0.10910 < entry_high 0.21023; waiting for reclaim. |
| 2026-12-02 00:10:48 CST | RECLAIM_PENDING_SET | 0.10960 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10960) but 4h close 0.10920 < entry_high 0.21023; waiting for reclaim. |
| 2026-12-02 04:10:05 CST | RECLAIM_PENDING_SET | 0.10830 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10830) but 4h close 0.10850 < entry_high 0.21023; waiting for reclaim. |
| 2026-12-02 08:10:06 CST | RECLAIM_PENDING_SET | 0.10520 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10520) but 4h close 0.10540 < entry_high 0.21023; waiting for reclaim. |
| 2026-12-02 12:10:05 CST | RECLAIM_PENDING_SET | 0.10550 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10550) but 4h close 0.10550 < entry_high 0.21023; waiting for reclaim. |
| 2026-12-02 16:10:07 CST | RECLAIM_PENDING_SET | 0.10700 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10700) but 4h close 0.10580 < entry_high 0.21023; waiting for reclaim. |
| 2026-12-02 20:06:08 CST | RECLAIM_PENDING_SET | 0.10580 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10580) but 4h close 0.10580 < entry_high 0.21023; waiting for reclaim. |
| 2026-12-03 00:10:12 CST | RECLAIM_PENDING_SET | 0.10600 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10600) but 4h close 0.10580 < entry_high 0.21023; waiting for reclaim. |
| 2026-12-03 12:10:07 CST | RECLAIM_PENDING_SET | 0.10800 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10800) but 4h close 0.10800 < entry_high 0.21023; waiting for reclaim. |
| 2026-12-03 16:10:09 CST | RECLAIM_PENDING_SET | 0.09960 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09960) but 4h close 0.09950 < entry_high 0.21023; waiting for reclaim. |
| 2026-12-03 20:06:11 CST | RECLAIM_PENDING_SET | 0.09490 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09490) but 4h close 0.09540 < entry_high 0.21023; waiting for reclaim. |
| 2026-12-04 00:10:15 CST | RECLAIM_PENDING_SET | 0.10290 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.10290) but 4h close 0.10190 < entry_high 0.21023; waiting for reclaim. |

### BTCUSDT `ef5d8c8956f9`

- 当前状态：`WATCHING`
- 来源扫描：`db162d839237` rank 3

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-10-21 20:06:23 CST | PLAN_CREATED | 83,500.01 | n/a | 0.00 | 0.00 | Imported rank 3 from scan db162d839237; entry zone 82779.731-83146.933. |
| 2026-10-22 12:10:07 CST | RECLAIM_PENDING_SET | 82,921.79 | n/a | 0.00 | 0.00 | Entry zone touched (price=82,921.79) but 4h close 82,925.14 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-22 16:10:12 CST | RECLAIM_PENDING_SET | 82,126.81 | n/a | 0.00 | 0.00 | Entry zone touched (price=82,126.81) but 4h close 82,239.46 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-22 20:06:29 CST | RECLAIM_PENDING_SET | 81,710.35 | n/a | 0.00 | 0.00 | Entry zone touched (price=81,710.35) but 4h close 81,750.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-23 00:10:14 CST | RECLAIM_PENDING_SET | 81,762.74 | n/a | 0.00 | 0.00 | Entry zone touched (price=81,762.74) but 4h close 81,681.69 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-23 04:10:07 CST | RECLAIM_PENDING_SET | 81,426.27 | n/a | 0.00 | 0.00 | Entry zone touched (price=81,426.27) but 4h close 81,494.39 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-23 08:10:06 CST | RECLAIM_PENDING_SET | 81,264.90 | n/a | 0.00 | 0.00 | Entry zone touched (price=81,264.90) but 4h close 81,416.09 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-23 12:10:08 CST | RECLAIM_PENDING_SET | 81,806.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=81,806.01) but 4h close 81,889.32 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-23 16:10:08 CST | RECLAIM_PENDING_SET | 81,669.65 | n/a | 0.00 | 0.00 | Entry zone touched (price=81,669.65) but 4h close 81,579.52 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-23 20:06:34 CST | RECLAIM_PENDING_SET | 81,656.68 | n/a | 0.00 | 0.00 | Entry zone touched (price=81,656.68) but 4h close 81,726.10 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-24 00:10:42 CST | RECLAIM_PENDING_SET | 81,656.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=81,656.00) but 4h close 81,692.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-24 04:10:07 CST | RECLAIM_PENDING_SET | 81,333.99 | n/a | 0.00 | 0.00 | Entry zone touched (price=81,333.99) but 4h close 81,282.33 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-24 08:10:12 CST | RECLAIM_PENDING_SET | 81,043.51 | n/a | 0.00 | 0.00 | Entry zone touched (price=81,043.51) but 4h close 81,189.43 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-24 12:10:10 CST | RECLAIM_PENDING_SET | 80,931.55 | n/a | 0.00 | 0.00 | Entry zone touched (price=80,931.55) but 4h close 80,977.92 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-24 16:10:19 CST | RECLAIM_PENDING_SET | 80,735.69 | n/a | 0.00 | 0.00 | Entry zone touched (price=80,735.69) but 4h close 80,732.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-24 20:06:32 CST | RECLAIM_PENDING_SET | 80,606.97 | n/a | 0.00 | 0.00 | Entry zone touched (price=80,606.97) but 4h close 80,599.41 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-25 00:10:20 CST | RECLAIM_PENDING_SET | 79,717.55 | n/a | 0.00 | 0.00 | Entry zone touched (price=79,717.55) but 4h close 79,803.75 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-25 04:10:08 CST | RECLAIM_PENDING_SET | 80,554.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=80,554.01) but 4h close 80,489.11 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-25 08:10:09 CST | RECLAIM_PENDING_SET | 80,816.16 | n/a | 0.00 | 0.00 | Entry zone touched (price=80,816.16) but 4h close 80,888.16 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-25 12:10:08 CST | RECLAIM_PENDING_SET | 80,876.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=80,876.00) but 4h close 80,862.98 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-25 16:10:08 CST | RECLAIM_PENDING_SET | 80,616.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=80,616.01) but 4h close 80,672.83 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-25 20:06:17 CST | RECLAIM_PENDING_SET | 80,538.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=80,538.01) but 4h close 80,580.97 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-26 00:10:29 CST | RECLAIM_PENDING_SET | 80,611.89 | n/a | 0.00 | 0.00 | Entry zone touched (price=80,611.89) but 4h close 80,636.11 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-26 04:10:08 CST | RECLAIM_PENDING_SET | 80,574.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=80,574.01) but 4h close 80,567.47 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-26 08:10:07 CST | RECLAIM_PENDING_SET | 80,148.65 | n/a | 0.00 | 0.00 | Entry zone touched (price=80,148.65) but 4h close 80,154.09 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-26 12:10:13 CST | RECLAIM_PENDING_SET | 79,782.13 | n/a | 0.00 | 0.00 | Entry zone touched (price=79,782.13) but 4h close 79,598.02 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-26 16:10:12 CST | RECLAIM_PENDING_SET | 79,828.55 | n/a | 0.00 | 0.00 | Entry zone touched (price=79,828.55) but 4h close 80,046.71 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-26 20:06:19 CST | RECLAIM_PENDING_SET | 80,353.98 | n/a | 0.00 | 0.00 | Entry zone touched (price=80,353.98) but 4h close 80,416.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-27 00:10:11 CST | RECLAIM_PENDING_SET | 80,327.52 | n/a | 0.00 | 0.00 | Entry zone touched (price=80,327.52) but 4h close 80,427.69 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-27 04:10:07 CST | RECLAIM_PENDING_SET | 79,936.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=79,936.00) but 4h close 80,020.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-27 08:10:07 CST | RECLAIM_PENDING_SET | 80,265.87 | n/a | 0.00 | 0.00 | Entry zone touched (price=80,265.87) but 4h close 80,150.56 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-27 12:10:07 CST | RECLAIM_PENDING_SET | 79,811.18 | n/a | 0.00 | 0.00 | Entry zone touched (price=79,811.18) but 4h close 79,819.56 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-27 16:10:07 CST | RECLAIM_PENDING_SET | 79,865.71 | n/a | 0.00 | 0.00 | Entry zone touched (price=79,865.71) but 4h close 79,806.72 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-27 20:05:39 CST | RECLAIM_PENDING_SET | 79,864.06 | n/a | 0.00 | 0.00 | Entry zone touched (price=79,864.06) but 4h close 79,910.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-28 00:10:14 CST | RECLAIM_PENDING_SET | 80,502.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=80,502.01) but 4h close 80,562.27 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-28 04:10:07 CST | RECLAIM_PENDING_SET | 80,782.22 | n/a | 0.00 | 0.00 | Entry zone touched (price=80,782.22) but 4h close 80,817.76 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-28 08:10:07 CST | RECLAIM_PENDING_SET | 80,763.06 | n/a | 0.00 | 0.00 | Entry zone touched (price=80,763.06) but 4h close 80,909.77 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-28 12:10:07 CST | RECLAIM_PENDING_SET | 81,000.06 | n/a | 0.00 | 0.00 | Entry zone touched (price=81,000.06) but 4h close 81,145.11 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-28 16:10:07 CST | RECLAIM_PENDING_SET | 81,194.73 | n/a | 0.00 | 0.00 | Entry zone touched (price=81,194.73) but 4h close 81,082.00 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-28 20:06:01 CST | RECLAIM_PENDING_SET | 81,182.07 | n/a | 0.00 | 0.00 | Entry zone touched (price=81,182.07) but 4h close 81,341.96 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-29 00:10:14 CST | RECLAIM_PENDING_SET | 80,558.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=80,558.01) but 4h close 80,553.13 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-29 04:10:07 CST | RECLAIM_PENDING_SET | 81,488.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=81,488.01) but 4h close 81,585.39 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-29 08:10:07 CST | RECLAIM_PENDING_SET | 81,330.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=81,330.01) but 4h close 81,343.50 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-29 12:10:10 CST | RECLAIM_PENDING_SET | 79,812.51 | n/a | 0.00 | 0.00 | Entry zone touched (price=79,812.51) but 4h close 79,858.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-29 16:10:11 CST | RECLAIM_PENDING_SET | 80,004.67 | n/a | 0.00 | 0.00 | Entry zone touched (price=80,004.67) but 4h close 79,861.89 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-29 20:06:14 CST | RECLAIM_PENDING_SET | 80,100.02 | n/a | 0.00 | 0.00 | Entry zone touched (price=80,100.02) but 4h close 80,170.02 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-30 00:10:09 CST | RECLAIM_PENDING_SET | 81,840.07 | n/a | 0.00 | 0.00 | Entry zone touched (price=81,840.07) but 4h close 81,777.74 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-30 04:10:08 CST | RECLAIM_PENDING_SET | 80,316.29 | n/a | 0.00 | 0.00 | Entry zone touched (price=80,316.29) but 4h close 80,848.64 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-30 08:10:08 CST | RECLAIM_PENDING_SET | 77,896.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=77,896.00) but 4h close 77,991.89 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-30 12:10:09 CST | RECLAIM_PENDING_SET | 78,020.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=78,020.01) but 4h close 78,235.15 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-30 16:10:12 CST | RECLAIM_PENDING_SET | 78,031.47 | n/a | 0.00 | 0.00 | Entry zone touched (price=78,031.47) but 4h close 78,185.38 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-30 20:06:27 CST | RECLAIM_PENDING_SET | 77,460.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=77,460.00) but 4h close 77,382.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-31 00:10:10 CST | RECLAIM_PENDING_SET | 77,548.02 | n/a | 0.00 | 0.00 | Entry zone touched (price=77,548.02) but 4h close 77,622.00 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-31 04:10:07 CST | RECLAIM_PENDING_SET | 76,986.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=76,986.01) but 4h close 76,942.57 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-31 08:10:08 CST | RECLAIM_PENDING_SET | 77,302.02 | n/a | 0.00 | 0.00 | Entry zone touched (price=77,302.02) but 4h close 77,368.77 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-31 12:10:11 CST | RECLAIM_PENDING_SET | 77,273.32 | n/a | 0.00 | 0.00 | Entry zone touched (price=77,273.32) but 4h close 77,170.74 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-31 16:10:12 CST | RECLAIM_PENDING_SET | 77,367.87 | n/a | 0.00 | 0.00 | Entry zone touched (price=77,367.87) but 4h close 77,356.00 < entry_high 83,146.93; waiting for reclaim. |
| 2026-10-31 20:06:03 CST | RECLAIM_PENDING_SET | 77,603.17 | n/a | 0.00 | 0.00 | Entry zone touched (price=77,603.17) but 4h close 77,618.97 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-01 00:10:20 CST | RECLAIM_PENDING_SET | 77,646.26 | n/a | 0.00 | 0.00 | Entry zone touched (price=77,646.26) but 4h close 77,622.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-01 04:10:23 CST | RECLAIM_PENDING_SET | 77,647.77 | n/a | 0.00 | 0.00 | Entry zone touched (price=77,647.77) but 4h close 77,588.83 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-01 08:10:08 CST | RECLAIM_PENDING_SET | 77,550.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=77,550.01) but 4h close 77,582.02 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-01 12:10:09 CST | RECLAIM_PENDING_SET | 77,740.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=77,740.01) but 4h close 77,802.00 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-01 16:10:18 CST | RECLAIM_PENDING_SET | 77,984.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=77,984.00) but 4h close 77,991.28 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-01 20:06:17 CST | RECLAIM_PENDING_SET | 77,988.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=77,988.00) but 4h close 77,962.62 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-02 00:10:40 CST | RECLAIM_PENDING_SET | 78,008.36 | n/a | 0.00 | 0.00 | Entry zone touched (price=78,008.36) but 4h close 77,988.03 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-02 04:10:07 CST | RECLAIM_PENDING_SET | 77,829.06 | n/a | 0.00 | 0.00 | Entry zone touched (price=77,829.06) but 4h close 77,799.29 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-02 08:10:07 CST | RECLAIM_PENDING_SET | 78,279.93 | n/a | 0.00 | 0.00 | Entry zone touched (price=78,279.93) but 4h close 78,354.00 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-02 12:10:07 CST | RECLAIM_PENDING_SET | 78,596.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=78,596.00) but 4h close 78,634.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-02 16:10:54 CST | RECLAIM_PENDING_SET | 78,190.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=78,190.00) but 4h close 78,113.85 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-02 20:06:32 CST | RECLAIM_PENDING_SET | 77,885.09 | n/a | 0.00 | 0.00 | Entry zone touched (price=77,885.09) but 4h close 77,894.16 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-03 00:10:16 CST | RECLAIM_PENDING_SET | 77,452.09 | n/a | 0.00 | 0.00 | Entry zone touched (price=77,452.09) but 4h close 77,519.24 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-03 04:10:13 CST | RECLAIM_PENDING_SET | 77,000.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=77,000.00) but 4h close 77,096.29 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-03 08:10:07 CST | RECLAIM_PENDING_SET | 76,706.72 | n/a | 0.00 | 0.00 | Entry zone touched (price=76,706.72) but 4h close 76,816.00 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-03 12:10:08 CST | RECLAIM_PENDING_SET | 76,856.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=76,856.01) but 4h close 76,937.05 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-03 16:10:15 CST | RECLAIM_PENDING_SET | 76,734.33 | n/a | 0.00 | 0.00 | Entry zone touched (price=76,734.33) but 4h close 76,829.55 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-03 20:06:21 CST | RECLAIM_PENDING_SET | 77,074.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=77,074.01) but 4h close 77,108.37 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-04 00:10:10 CST | RECLAIM_PENDING_SET | 77,604.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=77,604.01) but 4h close 77,688.47 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-04 04:10:07 CST | RECLAIM_PENDING_SET | 77,712.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=77,712.00) but 4h close 77,612.00 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-04 08:10:07 CST | RECLAIM_PENDING_SET | 77,532.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=77,532.01) but 4h close 77,453.86 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-04 12:10:17 CST | RECLAIM_PENDING_SET | 76,761.43 | n/a | 0.00 | 0.00 | Entry zone touched (price=76,761.43) but 4h close 76,496.04 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-04 16:10:09 CST | RECLAIM_PENDING_SET | 78,401.71 | n/a | 0.00 | 0.00 | Entry zone touched (price=78,401.71) but 4h close 78,140.00 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-04 20:06:28 CST | RECLAIM_PENDING_SET | 78,355.11 | n/a | 0.00 | 0.00 | Entry zone touched (price=78,355.11) but 4h close 78,477.25 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-05 00:10:24 CST | RECLAIM_PENDING_SET | 80,616.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=80,616.00) but 4h close 80,296.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-05 04:10:07 CST | RECLAIM_PENDING_SET | 80,198.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=80,198.00) but 4h close 79,997.80 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-05 08:10:07 CST | RECLAIM_PENDING_SET | 80,638.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=80,638.00) but 4h close 80,504.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-05 12:10:09 CST | RECLAIM_PENDING_SET | 80,447.22 | n/a | 0.00 | 0.00 | Entry zone touched (price=80,447.22) but 4h close 80,543.11 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-05 16:10:09 CST | RECLAIM_PENDING_SET | 80,533.51 | n/a | 0.00 | 0.00 | Entry zone touched (price=80,533.51) but 4h close 80,358.95 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-05 20:06:48 CST | RECLAIM_PENDING_SET | 80,170.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=80,170.01) but 4h close 80,390.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-06 00:10:17 CST | RECLAIM_PENDING_SET | 75,839.45 | n/a | 0.00 | 0.00 | Entry zone touched (price=75,839.45) but 4h close 76,029.79 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-06 04:10:14 CST | RECLAIM_PENDING_SET | 76,089.39 | n/a | 0.00 | 0.00 | Entry zone touched (price=76,089.39) but 4h close 76,368.25 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-06 08:10:07 CST | RECLAIM_PENDING_SET | 76,250.04 | n/a | 0.00 | 0.00 | Entry zone touched (price=76,250.04) but 4h close 76,088.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-06 12:10:14 CST | RECLAIM_PENDING_SET | 75,692.22 | n/a | 0.00 | 0.00 | Entry zone touched (price=75,692.22) but 4h close 75,912.71 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-06 16:10:14 CST | RECLAIM_PENDING_SET | 75,501.80 | n/a | 0.00 | 0.00 | Entry zone touched (price=75,501.80) but 4h close 75,615.55 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-06 20:08:19 CST | RECLAIM_PENDING_SET | 76,206.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=76,206.01) but 4h close 76,147.73 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-07 00:10:11 CST | RECLAIM_PENDING_SET | 75,684.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=75,684.00) but 4h close 75,866.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-07 04:10:08 CST | RECLAIM_PENDING_SET | 75,991.94 | n/a | 0.00 | 0.00 | Entry zone touched (price=75,991.94) but 4h close 75,888.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-07 08:10:07 CST | RECLAIM_PENDING_SET | 75,944.16 | n/a | 0.00 | 0.00 | Entry zone touched (price=75,944.16) but 4h close 75,844.00 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-07 12:10:12 CST | RECLAIM_PENDING_SET | 75,868.91 | n/a | 0.00 | 0.00 | Entry zone touched (price=75,868.91) but 4h close 75,893.66 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-07 16:10:14 CST | RECLAIM_PENDING_SET | 76,117.37 | n/a | 0.00 | 0.00 | Entry zone touched (price=76,117.37) but 4h close 76,094.95 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-07 20:05:51 CST | RECLAIM_PENDING_SET | 75,987.30 | n/a | 0.00 | 0.00 | Entry zone touched (price=75,987.30) but 4h close 75,984.50 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-08 00:10:08 CST | RECLAIM_PENDING_SET | 75,762.18 | n/a | 0.00 | 0.00 | Entry zone touched (price=75,762.18) but 4h close 75,758.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-08 04:10:06 CST | RECLAIM_PENDING_SET | 75,788.78 | n/a | 0.00 | 0.00 | Entry zone touched (price=75,788.78) but 4h close 75,805.19 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-08 08:10:07 CST | RECLAIM_PENDING_SET | 75,822.95 | n/a | 0.00 | 0.00 | Entry zone touched (price=75,822.95) but 4h close 75,867.59 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-08 12:10:12 CST | RECLAIM_PENDING_SET | 75,920.99 | n/a | 0.00 | 0.00 | Entry zone touched (price=75,920.99) but 4h close 75,918.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-08 16:10:08 CST | RECLAIM_PENDING_SET | 75,928.03 | n/a | 0.00 | 0.00 | Entry zone touched (price=75,928.03) but 4h close 75,975.64 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-08 20:05:33 CST | RECLAIM_PENDING_SET | 75,992.47 | n/a | 0.00 | 0.00 | Entry zone touched (price=75,992.47) but 4h close 75,981.09 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-09 00:10:11 CST | RECLAIM_PENDING_SET | 76,039.52 | n/a | 0.00 | 0.00 | Entry zone touched (price=76,039.52) but 4h close 76,073.74 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-09 04:10:26 CST | RECLAIM_PENDING_SET | 75,876.82 | n/a | 0.00 | 0.00 | Entry zone touched (price=75,876.82) but 4h close 75,929.03 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-09 08:10:07 CST | RECLAIM_PENDING_SET | 74,786.10 | n/a | 0.00 | 0.00 | Entry zone touched (price=74,786.10) but 4h close 74,851.44 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-09 12:10:08 CST | RECLAIM_PENDING_SET | 74,980.48 | n/a | 0.00 | 0.00 | Entry zone touched (price=74,980.48) but 4h close 74,852.67 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-09 16:10:12 CST | RECLAIM_PENDING_SET | 73,866.82 | n/a | 0.00 | 0.00 | Entry zone touched (price=73,866.82) but 4h close 73,870.02 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-09 20:06:16 CST | RECLAIM_PENDING_SET | 74,550.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=74,550.00) but 4h close 74,372.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-10 00:10:12 CST | RECLAIM_PENDING_SET | 75,180.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=75,180.00) but 4h close 75,533.53 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-10 04:10:11 CST | RECLAIM_PENDING_SET | 74,916.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=74,916.01) but 4h close 74,878.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-10 08:10:07 CST | RECLAIM_PENDING_SET | 75,404.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=75,404.00) but 4h close 75,368.41 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-10 12:10:09 CST | RECLAIM_PENDING_SET | 74,614.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=74,614.00) but 4h close 74,562.23 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-10 16:10:09 CST | RECLAIM_PENDING_SET | 74,798.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=74,798.00) but 4h close 74,848.60 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-10 20:06:48 CST | RECLAIM_PENDING_SET | 74,344.25 | n/a | 0.00 | 0.00 | Entry zone touched (price=74,344.25) but 4h close 74,420.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-11 00:10:12 CST | RECLAIM_PENDING_SET | 73,298.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=73,298.01) but 4h close 73,216.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-11 04:10:12 CST | RECLAIM_PENDING_SET | 73,398.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=73,398.01) but 4h close 73,473.07 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-11 08:10:07 CST | RECLAIM_PENDING_SET | 73,724.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=73,724.00) but 4h close 73,796.06 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-11 12:10:11 CST | RECLAIM_PENDING_SET | 73,855.27 | n/a | 0.00 | 0.00 | Entry zone touched (price=73,855.27) but 4h close 73,770.16 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-11 16:10:11 CST | RECLAIM_PENDING_SET | 74,078.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=74,078.01) but 4h close 74,089.27 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-11 20:06:33 CST | RECLAIM_PENDING_SET | 73,864.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=73,864.01) but 4h close 73,992.38 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-12 00:10:13 CST | RECLAIM_PENDING_SET | 74,133.26 | n/a | 0.00 | 0.00 | Entry zone touched (price=74,133.26) but 4h close 73,991.97 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-12 04:10:07 CST | RECLAIM_PENDING_SET | 74,460.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=74,460.00) but 4h close 74,394.99 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-12 08:10:15 CST | RECLAIM_PENDING_SET | 73,909.84 | n/a | 0.00 | 0.00 | Entry zone touched (price=73,909.84) but 4h close 74,015.19 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-12 12:10:10 CST | RECLAIM_PENDING_SET | 73,798.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=73,798.00) but 4h close 73,807.45 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-12 16:10:13 CST | RECLAIM_PENDING_SET | 73,672.94 | n/a | 0.00 | 0.00 | Entry zone touched (price=73,672.94) but 4h close 73,660.61 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-12 20:06:10 CST | RECLAIM_PENDING_SET | 72,941.18 | n/a | 0.00 | 0.00 | Entry zone touched (price=72,941.18) but 4h close 72,957.41 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-13 00:10:30 CST | RECLAIM_PENDING_SET | 72,100.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=72,100.00) but 4h close 71,710.05 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-13 04:10:38 CST | RECLAIM_PENDING_SET | 71,644.32 | n/a | 0.00 | 0.00 | Entry zone touched (price=71,644.32) but 4h close 71,686.75 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-13 08:10:08 CST | RECLAIM_PENDING_SET | 71,360.40 | n/a | 0.00 | 0.00 | Entry zone touched (price=71,360.40) but 4h close 71,460.00 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-13 12:10:19 CST | RECLAIM_PENDING_SET | 68,871.86 | n/a | 0.00 | 0.00 | Entry zone touched (price=68,871.86) but 4h close 68,965.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-13 16:10:14 CST | RECLAIM_PENDING_SET | 68,780.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=68,780.01) but 4h close 68,594.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-13 20:07:17 CST | RECLAIM_PENDING_SET | 69,411.03 | n/a | 0.00 | 0.00 | Entry zone touched (price=69,411.03) but 4h close 69,318.23 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-14 00:10:21 CST | RECLAIM_PENDING_SET | 68,822.61 | n/a | 0.00 | 0.00 | Entry zone touched (price=68,822.61) but 4h close 68,899.65 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-14 04:10:07 CST | RECLAIM_PENDING_SET | 69,079.82 | n/a | 0.00 | 0.00 | Entry zone touched (price=69,079.82) but 4h close 69,060.50 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-14 08:10:08 CST | RECLAIM_PENDING_SET | 68,426.21 | n/a | 0.00 | 0.00 | Entry zone touched (price=68,426.21) but 4h close 68,314.00 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-14 12:10:14 CST | RECLAIM_PENDING_SET | 66,770.74 | n/a | 0.00 | 0.00 | Entry zone touched (price=66,770.74) but 4h close 66,755.66 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-14 16:10:13 CST | RECLAIM_PENDING_SET | 67,324.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=67,324.00) but 4h close 67,165.42 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-14 20:06:46 CST | RECLAIM_PENDING_SET | 67,234.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=67,234.01) but 4h close 67,272.79 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-15 00:10:53 CST | RECLAIM_PENDING_SET | 65,282.35 | n/a | 0.00 | 0.00 | Entry zone touched (price=65,282.35) but 4h close 65,742.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-15 04:10:08 CST | RECLAIM_PENDING_SET | 65,646.10 | n/a | 0.00 | 0.00 | Entry zone touched (price=65,646.10) but 4h close 65,727.61 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-15 08:10:08 CST | RECLAIM_PENDING_SET | 64,027.10 | n/a | 0.00 | 0.00 | Entry zone touched (price=64,027.10) but 4h close 64,150.00 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-15 12:10:08 CST | RECLAIM_PENDING_SET | 64,679.82 | n/a | 0.00 | 0.00 | Entry zone touched (price=64,679.82) but 4h close 64,825.99 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-15 16:10:12 CST | RECLAIM_PENDING_SET | 64,095.84 | n/a | 0.00 | 0.00 | Entry zone touched (price=64,095.84) but 4h close 64,012.60 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-15 20:07:10 CST | RECLAIM_PENDING_SET | 65,302.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=65,302.00) but 4h close 65,351.00 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-16 00:10:18 CST | RECLAIM_PENDING_SET | 64,684.96 | n/a | 0.00 | 0.00 | Entry zone touched (price=64,684.96) but 4h close 64,748.30 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-16 04:11:26 CST | RECLAIM_PENDING_SET | 64,777.74 | n/a | 0.00 | 0.00 | Entry zone touched (price=64,777.74) but 4h close 64,947.43 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-16 08:10:03 CST | API_DELAY_SKIPPED | 64,777.74 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error _ssl.c:993: The handshake operation timed out> |
| 2026-11-16 12:10:42 CST | RECLAIM_PENDING_SET | 64,844.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=64,844.01) but 4h close 65,113.92 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-16 16:10:18 CST | RECLAIM_PENDING_SET | 64,726.99 | n/a | 0.00 | 0.00 | Entry zone touched (price=64,726.99) but 4h close 64,995.12 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-16 20:07:10 CST | RECLAIM_PENDING_SET | 64,266.43 | n/a | 0.00 | 0.00 | Entry zone touched (price=64,266.43) but 4h close 64,448.32 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-17 00:10:21 CST | RECLAIM_PENDING_SET | 64,440.43 | n/a | 0.00 | 0.00 | Entry zone touched (price=64,440.43) but 4h close 64,467.00 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-17 04:10:07 CST | RECLAIM_PENDING_SET | 65,108.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=65,108.01) but 4h close 65,068.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-17 08:10:08 CST | RECLAIM_PENDING_SET | 64,788.89 | n/a | 0.00 | 0.00 | Entry zone touched (price=64,788.89) but 4h close 64,882.87 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-17 12:10:08 CST | RECLAIM_PENDING_SET | 64,953.22 | n/a | 0.00 | 0.00 | Entry zone touched (price=64,953.22) but 4h close 65,056.52 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-17 16:10:03 CST | API_DELAY_SKIPPED | 64,953.22 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-11-17 20:10:19 CST | RECLAIM_PENDING_SET | 64,873.20 | n/a | 0.00 | 0.00 | Entry zone touched (price=64,873.20) but 4h close 64,995.54 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-18 00:10:19 CST | RECLAIM_PENDING_SET | 64,408.96 | n/a | 0.00 | 0.00 | Entry zone touched (price=64,408.96) but 4h close 64,115.09 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-18 04:10:07 CST | RECLAIM_PENDING_SET | 63,775.31 | n/a | 0.00 | 0.00 | Entry zone touched (price=63,775.31) but 4h close 63,753.75 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-18 08:10:09 CST | RECLAIM_PENDING_SET | 64,959.55 | n/a | 0.00 | 0.00 | Entry zone touched (price=64,959.55) but 4h close 64,947.35 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-18 12:10:10 CST | RECLAIM_PENDING_SET | 64,429.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=64,429.00) but 4h close 64,457.96 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-18 16:10:57 CST | RECLAIM_PENDING_SET | 64,673.22 | n/a | 0.00 | 0.00 | Entry zone touched (price=64,673.22) but 4h close 64,884.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-18 20:08:48 CST | RECLAIM_PENDING_SET | 64,168.71 | n/a | 0.00 | 0.00 | Entry zone touched (price=64,168.71) but 4h close 64,231.52 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-19 00:10:12 CST | RECLAIM_PENDING_SET | 63,052.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=63,052.00) but 4h close 63,122.53 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-19 04:10:07 CST | RECLAIM_PENDING_SET | 62,774.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=62,774.01) but 4h close 62,747.22 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-19 08:10:08 CST | RECLAIM_PENDING_SET | 62,763.81 | n/a | 0.00 | 0.00 | Entry zone touched (price=62,763.81) but 4h close 63,068.22 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-19 12:10:39 CST | RECLAIM_PENDING_SET | 63,352.48 | n/a | 0.00 | 0.00 | Entry zone touched (price=63,352.48) but 4h close 63,205.64 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-19 16:10:12 CST | RECLAIM_PENDING_SET | 63,717.35 | n/a | 0.00 | 0.00 | Entry zone touched (price=63,717.35) but 4h close 63,737.63 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-19 20:06:49 CST | RECLAIM_PENDING_SET | 63,841.32 | n/a | 0.00 | 0.00 | Entry zone touched (price=63,841.32) but 4h close 63,947.59 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-20 00:10:12 CST | RECLAIM_PENDING_SET | 63,064.59 | n/a | 0.00 | 0.00 | Entry zone touched (price=63,064.59) but 4h close 63,103.30 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-20 04:10:08 CST | RECLAIM_PENDING_SET | 62,220.10 | n/a | 0.00 | 0.00 | Entry zone touched (price=62,220.10) but 4h close 62,372.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-20 08:10:08 CST | RECLAIM_PENDING_SET | 62,049.66 | n/a | 0.00 | 0.00 | Entry zone touched (price=62,049.66) but 4h close 61,986.73 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-20 12:10:08 CST | RECLAIM_PENDING_SET | 61,726.31 | n/a | 0.00 | 0.00 | Entry zone touched (price=61,726.31) but 4h close 62,156.32 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-20 16:10:09 CST | RECLAIM_PENDING_SET | 61,960.64 | n/a | 0.00 | 0.00 | Entry zone touched (price=61,960.64) but 4h close 61,858.96 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-20 20:06:29 CST | RECLAIM_PENDING_SET | 61,467.34 | n/a | 0.00 | 0.00 | Entry zone touched (price=61,467.34) but 4h close 61,808.00 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-21 00:10:10 CST | RECLAIM_PENDING_SET | 59,392.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=59,392.00) but 4h close 59,475.47 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-22 17:32:11 CST | RECLAIM_PENDING_SET | 59,976.20 | n/a | 0.00 | 0.00 | Entry zone touched (price=59,976.20) but 4h close 59,170.02 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-22 20:06:07 CST | RECLAIM_PENDING_SET | 61,145.43 | n/a | 0.00 | 0.00 | Entry zone touched (price=61,145.43) but 4h close 61,062.74 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-23 21:07:30 CST | RECLAIM_PENDING_SET | 61,291.62 | n/a | 0.00 | 0.00 | Entry zone touched (price=61,291.62) but 4h close 61,426.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-24 00:10:03 CST | API_DELAY_SKIPPED | 61,291.62 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 04:10:02 CST | API_DELAY_SKIPPED | 61,291.62 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 08:10:02 CST | API_DELAY_SKIPPED | 61,291.62 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 12:10:02 CST | API_DELAY_SKIPPED | 61,291.62 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 16:10:02 CST | API_DELAY_SKIPPED | 61,291.62 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-25 00:11:06 CST | RECLAIM_PENDING_SET | 59,752.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=59,752.01) but 4h close 59,721.61 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-25 20:11:11 CST | RECLAIM_PENDING_SET | 58,490.02 | n/a | 0.00 | 0.00 | Entry zone touched (price=58,490.02) but 4h close 58,640.34 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-26 00:11:51 CST | RECLAIM_PENDING_SET | 58,420.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=58,420.00) but 4h close 58,344.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-26 04:11:02 CST | RECLAIM_PENDING_SET | 59,958.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=59,958.01) but 4h close 59,879.23 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-26 08:11:02 CST | RECLAIM_PENDING_SET | 60,561.48 | n/a | 0.00 | 0.00 | Entry zone touched (price=60,561.48) but 4h close 60,458.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-26 12:11:00 CST | RECLAIM_PENDING_SET | 60,903.19 | n/a | 0.00 | 0.00 | Entry zone touched (price=60,903.19) but 4h close 60,779.98 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-26 20:13:03 CST | RECLAIM_PENDING_SET | 60,730.05 | n/a | 0.00 | 0.00 | Entry zone touched (price=60,730.05) but 4h close 60,714.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-27 00:11:12 CST | RECLAIM_PENDING_SET | 60,673.16 | n/a | 0.00 | 0.00 | Entry zone touched (price=60,673.16) but 4h close 60,618.79 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-27 04:10:59 CST | RECLAIM_PENDING_SET | 60,752.36 | n/a | 0.00 | 0.00 | Entry zone touched (price=60,752.36) but 4h close 60,718.59 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-27 08:10:08 CST | RECLAIM_PENDING_SET | 60,511.96 | n/a | 0.00 | 0.00 | Entry zone touched (price=60,511.96) but 4h close 60,577.18 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-27 12:10:09 CST | RECLAIM_PENDING_SET | 61,406.77 | n/a | 0.00 | 0.00 | Entry zone touched (price=61,406.77) but 4h close 61,411.00 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-27 16:10:10 CST | RECLAIM_PENDING_SET | 61,888.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=61,888.00) but 4h close 61,673.45 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-27 20:06:26 CST | RECLAIM_PENDING_SET | 61,642.97 | n/a | 0.00 | 0.00 | Entry zone touched (price=61,642.97) but 4h close 61,662.57 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-28 00:10:14 CST | RECLAIM_PENDING_SET | 60,091.68 | n/a | 0.00 | 0.00 | Entry zone touched (price=60,091.68) but 4h close 60,116.98 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-28 04:10:07 CST | RECLAIM_PENDING_SET | 59,828.53 | n/a | 0.00 | 0.00 | Entry zone touched (price=59,828.53) but 4h close 59,910.33 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-28 08:10:08 CST | RECLAIM_PENDING_SET | 59,993.53 | n/a | 0.00 | 0.00 | Entry zone touched (price=59,993.53) but 4h close 59,923.10 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-28 12:10:08 CST | RECLAIM_PENDING_SET | 60,048.78 | n/a | 0.00 | 0.00 | Entry zone touched (price=60,048.78) but 4h close 60,029.20 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-28 16:10:13 CST | RECLAIM_PENDING_SET | 59,754.06 | n/a | 0.00 | 0.00 | Entry zone touched (price=59,754.06) but 4h close 59,832.00 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-28 20:07:13 CST | RECLAIM_PENDING_SET | 59,350.58 | n/a | 0.00 | 0.00 | Entry zone touched (price=59,350.58) but 4h close 59,238.30 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-29 00:10:17 CST | RECLAIM_PENDING_SET | 59,502.32 | n/a | 0.00 | 0.00 | Entry zone touched (price=59,502.32) but 4h close 59,496.72 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-29 04:10:08 CST | RECLAIM_PENDING_SET | 59,340.93 | n/a | 0.00 | 0.00 | Entry zone touched (price=59,340.93) but 4h close 59,342.67 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-29 08:10:08 CST | RECLAIM_PENDING_SET | 59,331.55 | n/a | 0.00 | 0.00 | Entry zone touched (price=59,331.55) but 4h close 59,373.34 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-29 12:10:10 CST | RECLAIM_PENDING_SET | 59,322.34 | n/a | 0.00 | 0.00 | Entry zone touched (price=59,322.34) but 4h close 59,293.03 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-29 16:10:14 CST | RECLAIM_PENDING_SET | 59,355.69 | n/a | 0.00 | 0.00 | Entry zone touched (price=59,355.69) but 4h close 59,381.12 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-29 20:06:18 CST | RECLAIM_PENDING_SET | 59,055.64 | n/a | 0.00 | 0.00 | Entry zone touched (price=59,055.64) but 4h close 59,092.23 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-30 00:10:25 CST | RECLAIM_PENDING_SET | 59,958.85 | n/a | 0.00 | 0.00 | Entry zone touched (price=59,958.85) but 4h close 59,984.30 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-30 04:10:10 CST | RECLAIM_PENDING_SET | 60,437.60 | n/a | 0.00 | 0.00 | Entry zone touched (price=60,437.60) but 4h close 60,459.82 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-30 08:10:09 CST | RECLAIM_PENDING_SET | 60,044.22 | n/a | 0.00 | 0.00 | Entry zone touched (price=60,044.22) but 4h close 60,013.02 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-30 12:10:09 CST | RECLAIM_PENDING_SET | 60,441.36 | n/a | 0.00 | 0.00 | Entry zone touched (price=60,441.36) but 4h close 60,437.61 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-30 16:10:10 CST | RECLAIM_PENDING_SET | 59,736.92 | n/a | 0.00 | 0.00 | Entry zone touched (price=59,736.92) but 4h close 59,702.45 < entry_high 83,146.93; waiting for reclaim. |
| 2026-11-30 20:06:14 CST | RECLAIM_PENDING_SET | 59,262.34 | n/a | 0.00 | 0.00 | Entry zone touched (price=59,262.34) but 4h close 59,384.77 < entry_high 83,146.93; waiting for reclaim. |
| 2026-12-01 00:10:17 CST | RECLAIM_PENDING_SET | 58,984.50 | n/a | 0.00 | 0.00 | Entry zone touched (price=58,984.50) but 4h close 58,894.67 < entry_high 83,146.93; waiting for reclaim. |
| 2026-12-01 04:10:20 CST | RECLAIM_PENDING_SET | 58,027.45 | n/a | 0.00 | 0.00 | Entry zone touched (price=58,027.45) but 4h close 58,104.01 < entry_high 83,146.93; waiting for reclaim. |
| 2026-12-01 08:10:12 CST | RECLAIM_PENDING_SET | 59,465.75 | n/a | 0.00 | 0.00 | Entry zone touched (price=59,465.75) but 4h close 59,612.76 < entry_high 83,146.93; waiting for reclaim. |
| 2026-12-01 12:10:08 CST | RECLAIM_PENDING_SET | 60,551.32 | n/a | 0.00 | 0.00 | Entry zone touched (price=60,551.32) but 4h close 60,567.19 < entry_high 83,146.93; waiting for reclaim. |
| 2026-12-01 16:10:22 CST | RECLAIM_PENDING_SET | 60,672.79 | n/a | 0.00 | 0.00 | Entry zone touched (price=60,672.79) but 4h close 60,697.85 < entry_high 83,146.93; waiting for reclaim. |
| 2026-12-01 20:06:58 CST | RECLAIM_PENDING_SET | 61,293.28 | n/a | 0.00 | 0.00 | Entry zone touched (price=61,293.28) but 4h close 61,222.53 < entry_high 83,146.93; waiting for reclaim. |
| 2026-12-02 00:10:49 CST | RECLAIM_PENDING_SET | 61,040.70 | n/a | 0.00 | 0.00 | Entry zone touched (price=61,040.70) but 4h close 61,035.67 < entry_high 83,146.93; waiting for reclaim. |
| 2026-12-02 04:10:06 CST | RECLAIM_PENDING_SET | 60,533.49 | n/a | 0.00 | 0.00 | Entry zone touched (price=60,533.49) but 4h close 60,660.90 < entry_high 83,146.93; waiting for reclaim. |
| 2026-12-02 08:10:06 CST | RECLAIM_PENDING_SET | 59,782.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=59,782.01) but 4h close 59,696.32 < entry_high 83,146.93; waiting for reclaim. |
| 2026-12-02 12:10:06 CST | RECLAIM_PENDING_SET | 59,946.23 | n/a | 0.00 | 0.00 | Entry zone touched (price=59,946.23) but 4h close 59,860.18 < entry_high 83,146.93; waiting for reclaim. |
| 2026-12-02 16:10:08 CST | RECLAIM_PENDING_SET | 60,421.91 | n/a | 0.00 | 0.00 | Entry zone touched (price=60,421.91) but 4h close 60,190.00 < entry_high 83,146.93; waiting for reclaim. |
| 2026-12-02 20:06:09 CST | RECLAIM_PENDING_SET | 60,007.63 | n/a | 0.00 | 0.00 | Entry zone touched (price=60,007.63) but 4h close 60,026.04 < entry_high 83,146.93; waiting for reclaim. |
| 2026-12-03 00:10:13 CST | RECLAIM_PENDING_SET | 59,786.25 | n/a | 0.00 | 0.00 | Entry zone touched (price=59,786.25) but 4h close 59,707.26 < entry_high 83,146.93; waiting for reclaim. |
| 2026-12-03 12:10:08 CST | RECLAIM_PENDING_SET | 59,319.76 | n/a | 0.00 | 0.00 | Entry zone touched (price=59,319.76) but 4h close 59,379.71 < entry_high 83,146.93; waiting for reclaim. |
| 2026-12-03 16:10:09 CST | RECLAIM_PENDING_SET | 56,132.93 | n/a | 0.00 | 0.00 | Entry zone touched (price=56,132.93) but 4h close 56,173.55 < entry_high 83,146.93; waiting for reclaim. |
| 2026-12-03 20:06:12 CST | RECLAIM_PENDING_SET | 52,383.81 | n/a | 0.00 | 0.00 | Entry zone touched (price=52,383.81) but 4h close 52,510.76 < entry_high 83,146.93; waiting for reclaim. |
| 2026-12-04 00:10:16 CST | RECLAIM_PENDING_SET | 54,699.30 | n/a | 0.00 | 0.00 | Entry zone touched (price=54,699.30) but 4h close 54,682.14 < entry_high 83,146.93; waiting for reclaim. |

### AAVEUSDT `94119a9f7aee`

- 当前状态：`STOPPED`
- 来源扫描：`75c59fd5991f` rank 1

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-09-23 20:06:31 CST | ENTERED | 147.42 | 6.90 | 0.00 | 0.00 | Paper entry triggered at 147.42; quantity 6.8992876. |
| 2026-09-23 20:06:31 CST | PLAN_CREATED | 147.28 | n/a | 0.00 | 0.00 | Imported rank 1 from scan 75c59fd5991f; entry zone 144.29942-147.6174. |
| 2026-10-09 04:10:03 CST | API_DELAY_SKIPPED | 165.58 | 6.90 | 0.00 | 125.29 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-10-09 16:10:03 CST | API_DELAY_SKIPPED | 166.14 | 6.90 | 0.00 | 129.15 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-10-10 16:10:03 CST | TP1_EMA_TRAILING_ACTIVATED | 171.78 | 6.90 | 0.00 | 186.90 | EMA20 trailing stop activated at 171.78485. |
| 2026-10-10 16:10:03 CST | TP1_HIT | 172.02 | 6.90 | 0.00 | 186.90 | TP1 hit at 172.02373; trade remains open. |
| 2026-10-11 00:10:03 CST | EMA_TRAILING_STOPPED | 171.78 | 6.90 | 168.10 | 0.00 | EMA20 trailing stop hit at 171.78485. |

### DOGEUSDT `e83962372405`

- 当前状态：`WATCHING`
- 来源扫描：`75c59fd5991f` rank 2

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-09-23 20:06:31 CST | PLAN_CREATED | 0.09920 | n/a | 0.00 | 0.00 | Imported rank 2 from scan 75c59fd5991f; entry zone 0.096753091-0.099237972. |
| 2026-09-24 00:10:20 CST | RECLAIM_PENDING_SET | 0.09319 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09319) but 4h close 0.09277 < entry_high 0.09924; waiting for reclaim. |
| 2026-09-24 04:10:10 CST | RECLAIM_PENDING_SET | 0.09230 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09230) but 4h close 0.09235 < entry_high 0.09924; waiting for reclaim. |
| 2026-09-24 08:10:07 CST | RECLAIM_PENDING_SET | 0.09269 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09269) but 4h close 0.09272 < entry_high 0.09924; waiting for reclaim. |
| 2026-09-24 12:10:07 CST | RECLAIM_PENDING_SET | 0.09336 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09336) but 4h close 0.09318 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-09 00:10:13 CST | RECLAIM_PENDING_SET | 0.08308 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08308) but 4h close 0.08266 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-09 04:10:03 CST | API_DELAY_SKIPPED | 0.08308 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-10-09 08:10:10 CST | RECLAIM_PENDING_SET | 0.08417 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08417) but 4h close 0.08404 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-09 12:11:04 CST | RECLAIM_PENDING_SET | 0.08505 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08505) but 4h close 0.08505 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-09 16:10:03 CST | API_DELAY_SKIPPED | 0.08505 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-10-09 20:07:50 CST | RECLAIM_PENDING_SET | 0.08502 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08502) but 4h close 0.08501 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-10 00:10:59 CST | RECLAIM_PENDING_SET | 0.08480 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08480) but 4h close 0.08465 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-10 04:10:09 CST | RECLAIM_PENDING_SET | 0.08458 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08458) but 4h close 0.08441 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-10 08:10:08 CST | RECLAIM_PENDING_SET | 0.08552 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08552) but 4h close 0.08539 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-10 12:10:11 CST | RECLAIM_PENDING_SET | 0.08645 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08645) but 4h close 0.08629 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-10 16:10:17 CST | RECLAIM_PENDING_SET | 0.08621 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08621) but 4h close 0.08613 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-10 20:07:29 CST | RECLAIM_PENDING_SET | 0.08586 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08586) but 4h close 0.08589 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-11 00:10:07 CST | RECLAIM_PENDING_SET | 0.08609 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08609) but 4h close 0.08624 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-11 04:10:05 CST | RECLAIM_PENDING_SET | 0.08609 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08609) but 4h close 0.08608 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-11 08:10:05 CST | RECLAIM_PENDING_SET | 0.08590 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08590) but 4h close 0.08577 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-11 12:10:07 CST | RECLAIM_PENDING_SET | 0.08518 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08518) but 4h close 0.08504 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-11 16:10:07 CST | RECLAIM_PENDING_SET | 0.08528 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08528) but 4h close 0.08522 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-11 20:06:10 CST | RECLAIM_PENDING_SET | 0.08552 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08552) but 4h close 0.08537 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-12 00:10:09 CST | RECLAIM_PENDING_SET | 0.08713 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08713) but 4h close 0.08725 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-12 04:10:06 CST | RECLAIM_PENDING_SET | 0.08679 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08679) but 4h close 0.08690 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-12 08:10:04 CST | RECLAIM_PENDING_SET | 0.08683 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08683) but 4h close 0.08679 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-12 12:10:08 CST | RECLAIM_PENDING_SET | 0.08683 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08683) but 4h close 0.08688 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-12 16:10:08 CST | RECLAIM_PENDING_SET | 0.08763 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08763) but 4h close 0.08783 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-12 20:06:14 CST | RECLAIM_PENDING_SET | 0.08715 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08715) but 4h close 0.08712 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-13 00:10:06 CST | RECLAIM_PENDING_SET | 0.08524 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08524) but 4h close 0.08502 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-13 04:10:05 CST | RECLAIM_PENDING_SET | 0.08546 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08546) but 4h close 0.08524 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-13 08:10:05 CST | RECLAIM_PENDING_SET | 0.08191 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08191) but 4h close 0.08223 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-13 12:10:07 CST | RECLAIM_PENDING_SET | 0.08440 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08440) but 4h close 0.08438 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-13 16:10:07 CST | RECLAIM_PENDING_SET | 0.08512 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08512) but 4h close 0.08495 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-13 20:06:37 CST | RECLAIM_PENDING_SET | 0.08353 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08353) but 4h close 0.08355 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-14 00:10:10 CST | RECLAIM_PENDING_SET | 0.08453 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08453) but 4h close 0.08420 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-14 04:10:08 CST | RECLAIM_PENDING_SET | 0.08464 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08464) but 4h close 0.08458 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-14 08:10:06 CST | RECLAIM_PENDING_SET | 0.08462 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08462) but 4h close 0.08439 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-14 12:10:08 CST | RECLAIM_PENDING_SET | 0.08480 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08480) but 4h close 0.08490 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-14 16:10:08 CST | RECLAIM_PENDING_SET | 0.08553 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08553) but 4h close 0.08476 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-14 20:06:44 CST | RECLAIM_PENDING_SET | 0.08471 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08471) but 4h close 0.08441 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-15 00:10:10 CST | RECLAIM_PENDING_SET | 0.08237 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08237) but 4h close 0.08201 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-15 04:10:07 CST | RECLAIM_PENDING_SET | 0.08222 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08222) but 4h close 0.08203 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-15 08:10:06 CST | RECLAIM_PENDING_SET | 0.08199 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08199) but 4h close 0.08186 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-15 12:10:06 CST | RECLAIM_PENDING_SET | 0.08003 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08003) but 4h close 0.07979 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-15 16:10:07 CST | RECLAIM_PENDING_SET | 0.08006 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08006) but 4h close 0.08033 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-15 20:06:54 CST | RECLAIM_PENDING_SET | 0.08034 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08034) but 4h close 0.08027 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-16 00:10:08 CST | RECLAIM_PENDING_SET | 0.08151 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08151) but 4h close 0.08146 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-16 04:10:06 CST | RECLAIM_PENDING_SET | 0.08150 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08150) but 4h close 0.08147 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-16 08:10:06 CST | RECLAIM_PENDING_SET | 0.08108 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08108) but 4h close 0.08115 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-16 12:10:06 CST | RECLAIM_PENDING_SET | 0.08141 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08141) but 4h close 0.08170 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-16 16:10:08 CST | RECLAIM_PENDING_SET | 0.08231 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08231) but 4h close 0.08224 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-16 20:06:24 CST | RECLAIM_PENDING_SET | 0.08221 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08221) but 4h close 0.08243 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-17 00:10:09 CST | RECLAIM_PENDING_SET | 0.08050 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08050) but 4h close 0.08041 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-18 04:10:06 CST | RECLAIM_PENDING_SET | 0.08019 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08019) but 4h close 0.08007 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-18 08:10:05 CST | RECLAIM_PENDING_SET | 0.07923 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07923) but 4h close 0.07937 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-18 12:10:06 CST | RECLAIM_PENDING_SET | 0.07961 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07961) but 4h close 0.07983 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-18 16:10:17 CST | RECLAIM_PENDING_SET | 0.07904 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07904) but 4h close 0.07904 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-19 00:10:07 CST | RECLAIM_PENDING_SET | 0.07746 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07746) but 4h close 0.07751 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-19 04:10:06 CST | RECLAIM_PENDING_SET | 0.07653 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07653) but 4h close 0.07637 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-19 08:10:05 CST | RECLAIM_PENDING_SET | 0.07941 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07941) but 4h close 0.07944 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-19 12:10:07 CST | RECLAIM_PENDING_SET | 0.07966 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07966) but 4h close 0.07966 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-19 16:10:06 CST | RECLAIM_PENDING_SET | 0.07953 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07953) but 4h close 0.07977 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-19 20:06:05 CST | RECLAIM_PENDING_SET | 0.07945 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07945) but 4h close 0.07915 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-20 00:10:08 CST | RECLAIM_PENDING_SET | 0.07918 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07918) but 4h close 0.07907 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-20 16:10:07 CST | RECLAIM_PENDING_SET | 0.07904 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07904) but 4h close 0.07928 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-20 20:05:44 CST | RECLAIM_PENDING_SET | 0.07916 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07916) but 4h close 0.07908 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-21 00:10:06 CST | RECLAIM_PENDING_SET | 0.08070 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08070) but 4h close 0.08059 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-21 04:10:21 CST | RECLAIM_PENDING_SET | 0.08168 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08168) but 4h close 0.08158 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-21 08:10:05 CST | RECLAIM_PENDING_SET | 0.08187 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08187) but 4h close 0.08187 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-21 12:10:05 CST | RECLAIM_PENDING_SET | 0.08162 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08162) but 4h close 0.08149 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-21 16:10:08 CST | RECLAIM_PENDING_SET | 0.08196 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08196) but 4h close 0.08209 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-21 20:06:26 CST | RECLAIM_PENDING_SET | 0.08204 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08204) but 4h close 0.08208 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-22 00:10:09 CST | RECLAIM_PENDING_SET | 0.08339 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08339) but 4h close 0.08347 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-22 04:10:05 CST | RECLAIM_PENDING_SET | 0.08296 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08296) but 4h close 0.08296 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-22 08:10:09 CST | RECLAIM_PENDING_SET | 0.08217 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08217) but 4h close 0.08197 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-22 12:10:06 CST | RECLAIM_PENDING_SET | 0.08040 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08040) but 4h close 0.08036 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-22 16:10:08 CST | RECLAIM_PENDING_SET | 0.07924 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07924) but 4h close 0.07963 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-22 20:06:26 CST | RECLAIM_PENDING_SET | 0.07918 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07918) but 4h close 0.07932 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-23 00:10:11 CST | RECLAIM_PENDING_SET | 0.07941 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07941) but 4h close 0.07922 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-23 04:10:06 CST | RECLAIM_PENDING_SET | 0.07864 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07864) but 4h close 0.07869 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-23 08:10:05 CST | RECLAIM_PENDING_SET | 0.07877 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07877) but 4h close 0.07882 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-23 12:10:06 CST | RECLAIM_PENDING_SET | 0.07951 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07951) but 4h close 0.07965 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-23 16:10:05 CST | RECLAIM_PENDING_SET | 0.08005 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08005) but 4h close 0.07989 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-23 20:06:32 CST | RECLAIM_PENDING_SET | 0.08022 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08022) but 4h close 0.08029 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-24 00:10:40 CST | RECLAIM_PENDING_SET | 0.08012 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08012) but 4h close 0.08019 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-24 04:10:05 CST | RECLAIM_PENDING_SET | 0.07921 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07921) but 4h close 0.07914 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-24 08:10:10 CST | RECLAIM_PENDING_SET | 0.07857 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07857) but 4h close 0.07864 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-24 12:10:07 CST | RECLAIM_PENDING_SET | 0.07885 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07885) but 4h close 0.07882 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-24 16:10:12 CST | RECLAIM_PENDING_SET | 0.07779 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07779) but 4h close 0.07781 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-24 20:06:30 CST | RECLAIM_PENDING_SET | 0.07744 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07744) but 4h close 0.07760 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-25 00:10:11 CST | RECLAIM_PENDING_SET | 0.07571 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07571) but 4h close 0.07569 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-25 04:10:06 CST | RECLAIM_PENDING_SET | 0.07733 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07733) but 4h close 0.07712 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-25 08:10:07 CST | RECLAIM_PENDING_SET | 0.07765 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07765) but 4h close 0.07766 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-25 12:10:06 CST | RECLAIM_PENDING_SET | 0.07788 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07788) but 4h close 0.07787 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-25 16:10:06 CST | RECLAIM_PENDING_SET | 0.07680 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07680) but 4h close 0.07695 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-25 20:06:14 CST | RECLAIM_PENDING_SET | 0.07674 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07674) but 4h close 0.07677 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-26 00:10:19 CST | RECLAIM_PENDING_SET | 0.07722 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07722) but 4h close 0.07724 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-26 04:10:06 CST | RECLAIM_PENDING_SET | 0.07725 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07725) but 4h close 0.07731 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-26 08:10:06 CST | RECLAIM_PENDING_SET | 0.07711 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07711) but 4h close 0.07693 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-26 12:10:11 CST | RECLAIM_PENDING_SET | 0.07647 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07647) but 4h close 0.07630 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-26 16:10:09 CST | RECLAIM_PENDING_SET | 0.07650 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07650) but 4h close 0.07679 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-26 20:06:16 CST | RECLAIM_PENDING_SET | 0.07721 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07721) but 4h close 0.07726 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-27 00:10:09 CST | RECLAIM_PENDING_SET | 0.07761 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07761) but 4h close 0.07778 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-27 04:10:05 CST | RECLAIM_PENDING_SET | 0.07725 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07725) but 4h close 0.07725 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-27 08:10:05 CST | RECLAIM_PENDING_SET | 0.07790 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07790) but 4h close 0.07777 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-27 12:10:05 CST | RECLAIM_PENDING_SET | 0.07747 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07747) but 4h close 0.07749 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-27 16:10:05 CST | RECLAIM_PENDING_SET | 0.07738 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07738) but 4h close 0.07743 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-27 20:05:38 CST | RECLAIM_PENDING_SET | 0.07715 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07715) but 4h close 0.07724 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-28 00:10:10 CST | RECLAIM_PENDING_SET | 0.07807 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07807) but 4h close 0.07817 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-28 04:10:05 CST | RECLAIM_PENDING_SET | 0.07842 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07842) but 4h close 0.07840 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-28 08:10:06 CST | RECLAIM_PENDING_SET | 0.07897 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07897) but 4h close 0.07908 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-28 12:10:06 CST | RECLAIM_PENDING_SET | 0.07971 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07971) but 4h close 0.07982 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-28 16:10:05 CST | RECLAIM_PENDING_SET | 0.08009 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08009) but 4h close 0.08007 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-28 20:05:58 CST | RECLAIM_PENDING_SET | 0.07996 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07996) but 4h close 0.08017 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-29 00:10:09 CST | RECLAIM_PENDING_SET | 0.07926 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07926) but 4h close 0.07932 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-29 04:10:06 CST | RECLAIM_PENDING_SET | 0.08041 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08041) but 4h close 0.08021 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-29 08:10:05 CST | RECLAIM_PENDING_SET | 0.07979 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07979) but 4h close 0.07977 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-29 12:10:08 CST | RECLAIM_PENDING_SET | 0.07764 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07764) but 4h close 0.07782 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-29 16:10:08 CST | RECLAIM_PENDING_SET | 0.07773 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07773) but 4h close 0.07770 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-29 20:06:12 CST | RECLAIM_PENDING_SET | 0.07850 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07850) but 4h close 0.07866 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-30 00:10:07 CST | RECLAIM_PENDING_SET | 0.08114 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08114) but 4h close 0.08067 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-30 04:10:06 CST | RECLAIM_PENDING_SET | 0.07821 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07821) but 4h close 0.07927 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-30 08:10:06 CST | RECLAIM_PENDING_SET | 0.07514 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07514) but 4h close 0.07527 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-30 12:10:07 CST | RECLAIM_PENDING_SET | 0.07575 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07575) but 4h close 0.07609 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-30 16:10:10 CST | RECLAIM_PENDING_SET | 0.07568 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07568) but 4h close 0.07564 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-30 20:06:24 CST | RECLAIM_PENDING_SET | 0.07579 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07579) but 4h close 0.07578 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-31 00:10:08 CST | RECLAIM_PENDING_SET | 0.07588 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07588) but 4h close 0.07587 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-31 04:10:06 CST | RECLAIM_PENDING_SET | 0.07541 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07541) but 4h close 0.07542 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-31 08:10:06 CST | RECLAIM_PENDING_SET | 0.07600 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07600) but 4h close 0.07596 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-31 12:10:09 CST | RECLAIM_PENDING_SET | 0.07567 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07567) but 4h close 0.07569 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-31 16:10:09 CST | RECLAIM_PENDING_SET | 0.07518 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07518) but 4h close 0.07519 < entry_high 0.09924; waiting for reclaim. |
| 2026-10-31 20:06:01 CST | RECLAIM_PENDING_SET | 0.07526 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07526) but 4h close 0.07526 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-01 00:10:16 CST | RECLAIM_PENDING_SET | 0.07579 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07579) but 4h close 0.07569 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-01 04:10:21 CST | RECLAIM_PENDING_SET | 0.07593 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07593) but 4h close 0.07583 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-01 08:10:06 CST | RECLAIM_PENDING_SET | 0.07563 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07563) but 4h close 0.07563 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-01 12:10:07 CST | RECLAIM_PENDING_SET | 0.07545 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07545) but 4h close 0.07552 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-01 16:10:13 CST | RECLAIM_PENDING_SET | 0.07577 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07577) but 4h close 0.07583 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-01 20:06:14 CST | RECLAIM_PENDING_SET | 0.07583 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07583) but 4h close 0.07577 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-02 00:10:38 CST | RECLAIM_PENDING_SET | 0.07562 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07562) but 4h close 0.07567 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-02 04:10:05 CST | RECLAIM_PENDING_SET | 0.07507 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07507) but 4h close 0.07509 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-02 08:10:05 CST | RECLAIM_PENDING_SET | 0.07551 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07551) but 4h close 0.07552 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-02 12:10:06 CST | RECLAIM_PENDING_SET | 0.07607 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07607) but 4h close 0.07619 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-02 16:10:11 CST | RECLAIM_PENDING_SET | 0.07528 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07528) but 4h close 0.07520 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-02 20:06:29 CST | RECLAIM_PENDING_SET | 0.07545 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07545) but 4h close 0.07541 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-03 00:10:12 CST | RECLAIM_PENDING_SET | 0.07498 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07498) but 4h close 0.07506 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-03 04:10:11 CST | RECLAIM_PENDING_SET | 0.07392 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07392) but 4h close 0.07378 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-03 08:10:05 CST | RECLAIM_PENDING_SET | 0.07413 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07413) but 4h close 0.07423 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-03 12:10:07 CST | RECLAIM_PENDING_SET | 0.07406 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07406) but 4h close 0.07412 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-03 16:10:08 CST | RECLAIM_PENDING_SET | 0.07391 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07391) but 4h close 0.07404 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-03 20:06:17 CST | RECLAIM_PENDING_SET | 0.07444 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07444) but 4h close 0.07452 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-04 00:10:07 CST | RECLAIM_PENDING_SET | 0.07529 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07529) but 4h close 0.07552 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-04 04:10:05 CST | RECLAIM_PENDING_SET | 0.07520 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07520) but 4h close 0.07513 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-04 08:10:05 CST | RECLAIM_PENDING_SET | 0.07529 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07529) but 4h close 0.07521 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-04 12:10:13 CST | RECLAIM_PENDING_SET | 0.07368 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07368) but 4h close 0.07336 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-04 16:10:07 CST | RECLAIM_PENDING_SET | 0.07522 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07522) but 4h close 0.07485 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-04 20:06:25 CST | RECLAIM_PENDING_SET | 0.07514 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07514) but 4h close 0.07529 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-05 00:10:19 CST | RECLAIM_PENDING_SET | 0.07784 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07784) but 4h close 0.07731 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-05 04:10:05 CST | RECLAIM_PENDING_SET | 0.07673 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07673) but 4h close 0.07648 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-05 08:10:05 CST | RECLAIM_PENDING_SET | 0.07706 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07706) but 4h close 0.07708 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-05 12:10:07 CST | RECLAIM_PENDING_SET | 0.07673 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07673) but 4h close 0.07694 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-05 16:10:07 CST | RECLAIM_PENDING_SET | 0.07662 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07662) but 4h close 0.07643 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-05 20:06:46 CST | RECLAIM_PENDING_SET | 0.07654 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07654) but 4h close 0.07688 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-06 00:10:12 CST | RECLAIM_PENDING_SET | 0.07191 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07191) but 4h close 0.07182 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-06 04:10:13 CST | RECLAIM_PENDING_SET | 0.07241 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07241) but 4h close 0.07259 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-06 08:10:05 CST | RECLAIM_PENDING_SET | 0.07157 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07157) but 4h close 0.07117 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-06 12:10:11 CST | RECLAIM_PENDING_SET | 0.07165 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07165) but 4h close 0.07186 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-06 16:10:12 CST | RECLAIM_PENDING_SET | 0.07178 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07178) but 4h close 0.07180 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-06 20:08:14 CST | RECLAIM_PENDING_SET | 0.07281 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07281) but 4h close 0.07264 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-07 00:10:09 CST | RECLAIM_PENDING_SET | 0.07282 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07282) but 4h close 0.07314 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-07 04:10:06 CST | RECLAIM_PENDING_SET | 0.07301 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07301) but 4h close 0.07292 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-07 08:10:06 CST | RECLAIM_PENDING_SET | 0.07242 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07242) but 4h close 0.07243 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-07 12:10:11 CST | RECLAIM_PENDING_SET | 0.07191 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07191) but 4h close 0.07200 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-07 16:10:10 CST | RECLAIM_PENDING_SET | 0.07206 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07206) but 4h close 0.07210 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-07 20:05:48 CST | RECLAIM_PENDING_SET | 0.07182 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07182) but 4h close 0.07191 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-08 00:10:06 CST | RECLAIM_PENDING_SET | 0.07164 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07164) but 4h close 0.07161 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-08 04:10:05 CST | RECLAIM_PENDING_SET | 0.07178 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07178) but 4h close 0.07178 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-08 08:10:05 CST | RECLAIM_PENDING_SET | 0.07156 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07156) but 4h close 0.07165 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-08 12:10:08 CST | RECLAIM_PENDING_SET | 0.07138 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07138) but 4h close 0.07131 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-08 16:10:06 CST | RECLAIM_PENDING_SET | 0.07125 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07125) but 4h close 0.07131 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-08 20:05:32 CST | RECLAIM_PENDING_SET | 0.07134 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07134) but 4h close 0.07126 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-09 00:10:08 CST | RECLAIM_PENDING_SET | 0.07138 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07138) but 4h close 0.07139 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-09 04:10:24 CST | RECLAIM_PENDING_SET | 0.07115 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07115) but 4h close 0.07123 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-09 08:10:05 CST | RECLAIM_PENDING_SET | 0.06916 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06916) but 4h close 0.06896 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-09 12:10:07 CST | RECLAIM_PENDING_SET | 0.06976 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06976) but 4h close 0.06961 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-09 16:10:09 CST | RECLAIM_PENDING_SET | 0.06826 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06826) but 4h close 0.06809 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-09 20:06:14 CST | RECLAIM_PENDING_SET | 0.06915 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06915) but 4h close 0.06884 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-10 00:10:10 CST | RECLAIM_PENDING_SET | 0.07053 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07053) but 4h close 0.07085 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-10 04:10:09 CST | RECLAIM_PENDING_SET | 0.07002 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07002) but 4h close 0.07005 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-10 08:10:05 CST | RECLAIM_PENDING_SET | 0.07004 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07004) but 4h close 0.07007 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-10 12:10:07 CST | RECLAIM_PENDING_SET | 0.06959 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06959) but 4h close 0.06959 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-10 16:10:07 CST | RECLAIM_PENDING_SET | 0.07000 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07000) but 4h close 0.07010 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-10 20:06:45 CST | RECLAIM_PENDING_SET | 0.06935 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06935) but 4h close 0.06943 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-11 00:10:10 CST | RECLAIM_PENDING_SET | 0.06779 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06779) but 4h close 0.06762 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-11 04:10:11 CST | RECLAIM_PENDING_SET | 0.06741 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06741) but 4h close 0.06744 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-11 08:10:06 CST | RECLAIM_PENDING_SET | 0.06827 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06827) but 4h close 0.06804 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-11 12:10:08 CST | RECLAIM_PENDING_SET | 0.06849 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06849) but 4h close 0.06838 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-11 16:10:07 CST | RECLAIM_PENDING_SET | 0.06812 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06812) but 4h close 0.06815 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-11 20:06:30 CST | RECLAIM_PENDING_SET | 0.06817 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06817) but 4h close 0.06823 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-12 00:10:10 CST | RECLAIM_PENDING_SET | 0.06902 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06902) but 4h close 0.06906 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-12 04:10:05 CST | RECLAIM_PENDING_SET | 0.06852 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06852) but 4h close 0.06852 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-12 08:10:14 CST | RECLAIM_PENDING_SET | 0.06734 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06734) but 4h close 0.06751 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-12 12:10:06 CST | RECLAIM_PENDING_SET | 0.06727 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06727) but 4h close 0.06734 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-12 16:10:10 CST | RECLAIM_PENDING_SET | 0.06704 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06704) but 4h close 0.06704 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-12 20:06:08 CST | RECLAIM_PENDING_SET | 0.06647 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06647) but 4h close 0.06657 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-13 00:10:19 CST | RECLAIM_PENDING_SET | 0.06600 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06600) but 4h close 0.06556 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-13 04:10:36 CST | RECLAIM_PENDING_SET | 0.06601 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06601) but 4h close 0.06605 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-13 08:10:06 CST | RECLAIM_PENDING_SET | 0.06652 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06652) but 4h close 0.06651 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-13 12:10:17 CST | RECLAIM_PENDING_SET | 0.06363 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06363) but 4h close 0.06365 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-13 16:10:11 CST | RECLAIM_PENDING_SET | 0.06454 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06454) but 4h close 0.06443 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-13 20:07:13 CST | RECLAIM_PENDING_SET | 0.06547 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06547) but 4h close 0.06532 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-14 00:10:16 CST | RECLAIM_PENDING_SET | 0.06527 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06527) but 4h close 0.06526 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-14 04:10:06 CST | RECLAIM_PENDING_SET | 0.06575 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06575) but 4h close 0.06573 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-14 08:10:06 CST | RECLAIM_PENDING_SET | 0.06471 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06471) but 4h close 0.06454 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-14 12:10:11 CST | RECLAIM_PENDING_SET | 0.06263 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06263) but 4h close 0.06263 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-14 16:10:10 CST | RECLAIM_PENDING_SET | 0.06279 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06279) but 4h close 0.06261 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-14 20:06:42 CST | RECLAIM_PENDING_SET | 0.06306 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06306) but 4h close 0.06305 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-15 00:10:48 CST | RECLAIM_PENDING_SET | 0.06042 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06042) but 4h close 0.06112 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-15 04:10:07 CST | RECLAIM_PENDING_SET | 0.05968 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05968) but 4h close 0.05974 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-15 08:10:06 CST | RECLAIM_PENDING_SET | 0.05720 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05720) but 4h close 0.05737 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-15 12:10:06 CST | RECLAIM_PENDING_SET | 0.05865 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05865) but 4h close 0.05886 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-15 16:10:07 CST | RECLAIM_PENDING_SET | 0.05766 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05766) but 4h close 0.05757 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-15 20:07:07 CST | RECLAIM_PENDING_SET | 0.05901 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05901) but 4h close 0.05905 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-16 00:10:09 CST | RECLAIM_PENDING_SET | 0.05839 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05839) but 4h close 0.05855 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-16 04:11:24 CST | RECLAIM_PENDING_SET | 0.05869 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05869) but 4h close 0.05904 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-16 08:10:03 CST | API_DELAY_SKIPPED | 0.05869 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error _ssl.c:993: The handshake operation timed out> |
| 2026-11-16 12:10:40 CST | RECLAIM_PENDING_SET | 0.05877 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05877) but 4h close 0.05910 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-16 16:10:15 CST | RECLAIM_PENDING_SET | 0.05875 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05875) but 4h close 0.05900 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-16 20:07:08 CST | RECLAIM_PENDING_SET | 0.05862 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05862) but 4h close 0.05879 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-17 00:10:14 CST | RECLAIM_PENDING_SET | 0.05882 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05882) but 4h close 0.05872 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-17 04:10:05 CST | RECLAIM_PENDING_SET | 0.05969 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05969) but 4h close 0.05958 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-17 08:10:06 CST | RECLAIM_PENDING_SET | 0.05894 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05894) but 4h close 0.05893 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-17 12:10:06 CST | RECLAIM_PENDING_SET | 0.05920 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05920) but 4h close 0.05937 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-17 16:10:03 CST | API_DELAY_SKIPPED | 0.05920 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-11-17 20:10:10 CST | RECLAIM_PENDING_SET | 0.05921 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05921) but 4h close 0.05939 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-18 00:10:10 CST | RECLAIM_PENDING_SET | 0.05866 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05866) but 4h close 0.05840 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-18 04:10:05 CST | RECLAIM_PENDING_SET | 0.05903 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05903) but 4h close 0.05905 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-18 08:10:07 CST | RECLAIM_PENDING_SET | 0.06005 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06005) but 4h close 0.06014 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-18 12:10:07 CST | RECLAIM_PENDING_SET | 0.05936 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05936) but 4h close 0.05934 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-18 16:10:50 CST | RECLAIM_PENDING_SET | 0.05971 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05971) but 4h close 0.05976 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-18 20:08:41 CST | RECLAIM_PENDING_SET | 0.05937 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05937) but 4h close 0.05938 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-19 00:10:09 CST | RECLAIM_PENDING_SET | 0.05874 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05874) but 4h close 0.05872 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-19 04:10:05 CST | RECLAIM_PENDING_SET | 0.05874 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05874) but 4h close 0.05868 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-19 08:10:07 CST | RECLAIM_PENDING_SET | 0.05866 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05866) but 4h close 0.05878 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-19 12:10:38 CST | RECLAIM_PENDING_SET | 0.05900 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05900) but 4h close 0.05900 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-19 16:10:07 CST | RECLAIM_PENDING_SET | 0.05946 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05946) but 4h close 0.05959 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-19 20:06:46 CST | RECLAIM_PENDING_SET | 0.05957 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05957) but 4h close 0.05966 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-20 00:10:08 CST | RECLAIM_PENDING_SET | 0.05861 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05861) but 4h close 0.05857 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-20 04:10:06 CST | RECLAIM_PENDING_SET | 0.05843 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05843) but 4h close 0.05865 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-20 08:10:06 CST | RECLAIM_PENDING_SET | 0.05826 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05826) but 4h close 0.05823 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-20 12:10:05 CST | RECLAIM_PENDING_SET | 0.05715 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05715) but 4h close 0.05748 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-20 16:10:07 CST | RECLAIM_PENDING_SET | 0.05765 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05765) but 4h close 0.05757 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-20 20:06:26 CST | RECLAIM_PENDING_SET | 0.05655 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05655) but 4h close 0.05690 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-21 00:10:07 CST | RECLAIM_PENDING_SET | 0.05388 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05388) but 4h close 0.05385 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-22 17:32:08 CST | RECLAIM_PENDING_SET | 0.05483 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05483) but 4h close 0.05429 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-22 20:06:03 CST | RECLAIM_PENDING_SET | 0.05546 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05546) but 4h close 0.05541 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-23 21:07:27 CST | RECLAIM_PENDING_SET | 0.05568 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05568) but 4h close 0.05577 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-24 00:10:03 CST | API_DELAY_SKIPPED | 0.05568 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 04:10:02 CST | API_DELAY_SKIPPED | 0.05568 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 08:10:02 CST | API_DELAY_SKIPPED | 0.05568 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 12:10:02 CST | API_DELAY_SKIPPED | 0.05568 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 16:10:02 CST | API_DELAY_SKIPPED | 0.05568 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-25 00:10:35 CST | RECLAIM_PENDING_SET | 0.05467 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05467) but 4h close 0.05459 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-25 20:10:43 CST | RECLAIM_PENDING_SET | 0.05359 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05359) but 4h close 0.05367 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-26 00:10:40 CST | RECLAIM_PENDING_SET | 0.05333 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05333) but 4h close 0.05341 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-26 04:10:31 CST | RECLAIM_PENDING_SET | 0.05579 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05579) but 4h close 0.05579 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-26 08:10:34 CST | RECLAIM_PENDING_SET | 0.05624 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05624) but 4h close 0.05605 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-26 12:10:32 CST | RECLAIM_PENDING_SET | 0.05687 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05687) but 4h close 0.05687 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-26 20:12:34 CST | RECLAIM_PENDING_SET | 0.05687 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05687) but 4h close 0.05686 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-27 00:10:40 CST | RECLAIM_PENDING_SET | 0.05670 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05670) but 4h close 0.05664 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-27 04:10:31 CST | RECLAIM_PENDING_SET | 0.05712 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05712) but 4h close 0.05713 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-27 08:10:06 CST | RECLAIM_PENDING_SET | 0.05647 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05647) but 4h close 0.05648 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-27 12:10:06 CST | RECLAIM_PENDING_SET | 0.05765 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05765) but 4h close 0.05773 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-27 16:10:08 CST | RECLAIM_PENDING_SET | 0.05829 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05829) but 4h close 0.05817 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-27 20:06:22 CST | RECLAIM_PENDING_SET | 0.05881 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05881) but 4h close 0.05889 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-28 00:10:09 CST | RECLAIM_PENDING_SET | 0.05767 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05767) but 4h close 0.05770 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-28 04:10:05 CST | RECLAIM_PENDING_SET | 0.05772 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05772) but 4h close 0.05778 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-28 08:10:05 CST | RECLAIM_PENDING_SET | 0.05785 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05785) but 4h close 0.05775 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-28 12:10:06 CST | RECLAIM_PENDING_SET | 0.05769 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05769) but 4h close 0.05772 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-28 16:10:08 CST | RECLAIM_PENDING_SET | 0.05683 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05683) but 4h close 0.05697 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-28 20:07:02 CST | RECLAIM_PENDING_SET | 0.05682 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05682) but 4h close 0.05674 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-29 00:10:11 CST | RECLAIM_PENDING_SET | 0.05644 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05644) but 4h close 0.05646 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-29 04:10:06 CST | RECLAIM_PENDING_SET | 0.05640 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05640) but 4h close 0.05638 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-29 08:10:05 CST | RECLAIM_PENDING_SET | 0.05669 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05669) but 4h close 0.05677 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-29 12:10:07 CST | RECLAIM_PENDING_SET | 0.05639 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05639) but 4h close 0.05634 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-29 16:10:09 CST | RECLAIM_PENDING_SET | 0.05647 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05647) but 4h close 0.05648 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-29 20:06:13 CST | RECLAIM_PENDING_SET | 0.05615 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05615) but 4h close 0.05615 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-30 00:10:14 CST | RECLAIM_PENDING_SET | 0.05788 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05788) but 4h close 0.05792 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-30 04:10:05 CST | RECLAIM_PENDING_SET | 0.05804 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05804) but 4h close 0.05806 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-30 08:10:06 CST | RECLAIM_PENDING_SET | 0.05752 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05752) but 4h close 0.05750 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-30 12:10:06 CST | RECLAIM_PENDING_SET | 0.05785 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05785) but 4h close 0.05781 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-30 16:10:07 CST | RECLAIM_PENDING_SET | 0.05801 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05801) but 4h close 0.05796 < entry_high 0.09924; waiting for reclaim. |
| 2026-11-30 20:06:11 CST | RECLAIM_PENDING_SET | 0.05788 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05788) but 4h close 0.05798 < entry_high 0.09924; waiting for reclaim. |
| 2026-12-01 00:10:13 CST | RECLAIM_PENDING_SET | 0.05752 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05752) but 4h close 0.05751 < entry_high 0.09924; waiting for reclaim. |
| 2026-12-01 04:10:17 CST | RECLAIM_PENDING_SET | 0.05756 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05756) but 4h close 0.05749 < entry_high 0.09924; waiting for reclaim. |
| 2026-12-01 08:10:10 CST | RECLAIM_PENDING_SET | 0.05914 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05914) but 4h close 0.05933 < entry_high 0.09924; waiting for reclaim. |
| 2026-12-01 12:10:05 CST | RECLAIM_PENDING_SET | 0.06041 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06041) but 4h close 0.06042 < entry_high 0.09924; waiting for reclaim. |
| 2026-12-01 16:10:11 CST | RECLAIM_PENDING_SET | 0.05921 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05921) but 4h close 0.05931 < entry_high 0.09924; waiting for reclaim. |
| 2026-12-01 20:06:53 CST | RECLAIM_PENDING_SET | 0.05940 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05940) but 4h close 0.05935 < entry_high 0.09924; waiting for reclaim. |
| 2026-12-02 00:10:45 CST | RECLAIM_PENDING_SET | 0.05942 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05942) but 4h close 0.05930 < entry_high 0.09924; waiting for reclaim. |
| 2026-12-02 04:10:05 CST | RECLAIM_PENDING_SET | 0.05922 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05922) but 4h close 0.05928 < entry_high 0.09924; waiting for reclaim. |
| 2026-12-02 08:10:05 CST | RECLAIM_PENDING_SET | 0.05879 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05879) but 4h close 0.05873 < entry_high 0.09924; waiting for reclaim. |
| 2026-12-02 12:10:04 CST | RECLAIM_PENDING_SET | 0.05911 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05911) but 4h close 0.05896 < entry_high 0.09924; waiting for reclaim. |
| 2026-12-02 16:10:06 CST | RECLAIM_PENDING_SET | 0.05997 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05997) but 4h close 0.05948 < entry_high 0.09924; waiting for reclaim. |
| 2026-12-02 20:06:07 CST | RECLAIM_PENDING_SET | 0.05919 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05919) but 4h close 0.05916 < entry_high 0.09924; waiting for reclaim. |
| 2026-12-03 00:10:09 CST | RECLAIM_PENDING_SET | 0.05893 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05893) but 4h close 0.05885 < entry_high 0.09924; waiting for reclaim. |
| 2026-12-03 12:10:06 CST | RECLAIM_PENDING_SET | 0.05800 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05800) but 4h close 0.05801 < entry_high 0.09924; waiting for reclaim. |
| 2026-12-03 16:10:07 CST | RECLAIM_PENDING_SET | 0.05582 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05582) but 4h close 0.05565 < entry_high 0.09924; waiting for reclaim. |
| 2026-12-03 20:06:10 CST | RECLAIM_PENDING_SET | 0.05384 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05384) but 4h close 0.05399 < entry_high 0.09924; waiting for reclaim. |
| 2026-12-04 00:10:13 CST | RECLAIM_PENDING_SET | 0.05687 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05687) but 4h close 0.05670 < entry_high 0.09924; waiting for reclaim. |

### XRPUSDT `d7619461e7f7`

- 当前状态：`WATCHING`
- 来源扫描：`75c59fd5991f` rank 3

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-09-23 20:06:31 CST | PLAN_CREATED | 1.5650 | n/a | 0.00 | 0.00 | Imported rank 3 from scan 75c59fd5991f; entry zone 1.5244605-1.5545527. |
| 2026-09-24 00:10:20 CST | RECLAIM_PENDING_SET | 1.5178 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.5178) but 4h close 1.5062 < entry_high 1.5546; waiting for reclaim. |
| 2026-09-24 04:10:10 CST | RECLAIM_PENDING_SET | 1.4922 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.4922) but 4h close 1.4938 < entry_high 1.5546; waiting for reclaim. |
| 2026-09-24 08:10:07 CST | RECLAIM_PENDING_SET | 1.5007 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.5007) but 4h close 1.5010 < entry_high 1.5546; waiting for reclaim. |
| 2026-09-24 12:10:08 CST | RECLAIM_PENDING_SET | 1.4929 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.4929) but 4h close 1.4942 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-09 00:10:14 CST | RECLAIM_PENDING_SET | 1.3504 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3504) but 4h close 1.3464 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-09 04:10:03 CST | API_DELAY_SKIPPED | 1.3504 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-10-09 08:10:11 CST | RECLAIM_PENDING_SET | 1.3854 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3854) but 4h close 1.3805 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-09 12:11:04 CST | RECLAIM_PENDING_SET | 1.3967 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3967) but 4h close 1.3956 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-09 16:10:03 CST | API_DELAY_SKIPPED | 1.3967 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-10-09 20:07:51 CST | RECLAIM_PENDING_SET | 1.4003 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.4003) but 4h close 1.4016 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-10 00:11:00 CST | RECLAIM_PENDING_SET | 1.3841 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3841) but 4h close 1.3825 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-10 04:10:09 CST | RECLAIM_PENDING_SET | 1.3876 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3876) but 4h close 1.3837 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-10 08:10:09 CST | RECLAIM_PENDING_SET | 1.3979 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3979) but 4h close 1.3958 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-10 12:10:11 CST | RECLAIM_PENDING_SET | 1.4057 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.4057) but 4h close 1.4038 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-10 16:10:23 CST | RECLAIM_PENDING_SET | 1.4071 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.4071) but 4h close 1.4065 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-10 20:07:30 CST | RECLAIM_PENDING_SET | 1.4034 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.4034) but 4h close 1.4043 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-11 00:10:07 CST | RECLAIM_PENDING_SET | 1.4063 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.4063) but 4h close 1.4084 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-11 04:10:05 CST | RECLAIM_PENDING_SET | 1.4062 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.4062) but 4h close 1.4057 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-11 08:10:05 CST | RECLAIM_PENDING_SET | 1.4031 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.4031) but 4h close 1.4024 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-11 12:10:08 CST | RECLAIM_PENDING_SET | 1.3910 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3910) but 4h close 1.3893 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-11 16:10:07 CST | RECLAIM_PENDING_SET | 1.3930 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3930) but 4h close 1.3929 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-11 20:06:10 CST | RECLAIM_PENDING_SET | 1.3964 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3964) but 4h close 1.3943 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-12 00:10:09 CST | RECLAIM_PENDING_SET | 1.4191 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.4191) but 4h close 1.4254 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-12 04:10:06 CST | RECLAIM_PENDING_SET | 1.4049 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.4049) but 4h close 1.4105 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-12 08:10:05 CST | RECLAIM_PENDING_SET | 1.4108 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.4108) but 4h close 1.4103 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-12 12:10:08 CST | RECLAIM_PENDING_SET | 1.4056 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.4056) but 4h close 1.4060 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-12 16:10:09 CST | RECLAIM_PENDING_SET | 1.4106 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.4106) but 4h close 1.4127 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-12 20:06:14 CST | RECLAIM_PENDING_SET | 1.3998 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3998) but 4h close 1.3989 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-13 00:10:06 CST | RECLAIM_PENDING_SET | 1.3821 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3821) but 4h close 1.3772 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-13 04:10:06 CST | RECLAIM_PENDING_SET | 1.3713 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3713) but 4h close 1.3653 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-13 08:10:06 CST | RECLAIM_PENDING_SET | 1.3387 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3387) but 4h close 1.3422 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-13 12:10:07 CST | RECLAIM_PENDING_SET | 1.3668 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3668) but 4h close 1.3681 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-13 16:10:08 CST | RECLAIM_PENDING_SET | 1.3802 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3802) but 4h close 1.3779 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-13 20:06:37 CST | RECLAIM_PENDING_SET | 1.3600 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3600) but 4h close 1.3580 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-14 00:10:11 CST | RECLAIM_PENDING_SET | 1.3752 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3752) but 4h close 1.3705 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-14 04:10:08 CST | RECLAIM_PENDING_SET | 1.3750 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3750) but 4h close 1.3722 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-14 08:10:06 CST | RECLAIM_PENDING_SET | 1.3687 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3687) but 4h close 1.3661 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-14 12:10:08 CST | RECLAIM_PENDING_SET | 1.3716 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3716) but 4h close 1.3736 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-14 16:10:08 CST | RECLAIM_PENDING_SET | 1.3847 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3847) but 4h close 1.3731 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-14 20:06:44 CST | RECLAIM_PENDING_SET | 1.3779 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3779) but 4h close 1.3742 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-15 00:10:11 CST | RECLAIM_PENDING_SET | 1.3325 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3325) but 4h close 1.3273 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-15 04:10:07 CST | RECLAIM_PENDING_SET | 1.3289 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3289) but 4h close 1.3266 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-15 08:10:06 CST | RECLAIM_PENDING_SET | 1.3334 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3334) but 4h close 1.3316 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-15 12:10:06 CST | RECLAIM_PENDING_SET | 1.3070 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3070) but 4h close 1.3039 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-15 16:10:08 CST | RECLAIM_PENDING_SET | 1.3079 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3079) but 4h close 1.3139 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-15 20:06:55 CST | RECLAIM_PENDING_SET | 1.3061 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3061) but 4h close 1.3063 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-16 00:10:09 CST | RECLAIM_PENDING_SET | 1.3408 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3408) but 4h close 1.3391 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-16 04:10:06 CST | RECLAIM_PENDING_SET | 1.3425 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3425) but 4h close 1.3441 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-16 08:10:06 CST | RECLAIM_PENDING_SET | 1.3364 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3364) but 4h close 1.3349 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-16 12:10:06 CST | RECLAIM_PENDING_SET | 1.3301 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3301) but 4h close 1.3336 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-16 16:10:09 CST | RECLAIM_PENDING_SET | 1.3412 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3412) but 4h close 1.3402 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-16 20:06:25 CST | RECLAIM_PENDING_SET | 1.3428 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3428) but 4h close 1.3465 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-17 00:10:10 CST | RECLAIM_PENDING_SET | 1.3093 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3093) but 4h close 1.3089 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-18 04:10:07 CST | RECLAIM_PENDING_SET | 1.3009 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3009) but 4h close 1.3002 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-18 08:10:05 CST | RECLAIM_PENDING_SET | 1.2927 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2927) but 4h close 1.2941 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-18 12:10:06 CST | RECLAIM_PENDING_SET | 1.3009 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3009) but 4h close 1.3037 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-18 16:10:17 CST | RECLAIM_PENDING_SET | 1.2924 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2924) but 4h close 1.2929 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-19 00:10:07 CST | RECLAIM_PENDING_SET | 1.2711 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2711) but 4h close 1.2738 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-19 04:10:06 CST | RECLAIM_PENDING_SET | 1.2621 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2621) but 4h close 1.2605 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-19 08:10:05 CST | RECLAIM_PENDING_SET | 1.3092 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3092) but 4h close 1.3071 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-19 12:10:07 CST | RECLAIM_PENDING_SET | 1.3110 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3110) but 4h close 1.3102 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-19 16:10:06 CST | RECLAIM_PENDING_SET | 1.3108 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3108) but 4h close 1.3137 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-19 20:06:05 CST | RECLAIM_PENDING_SET | 1.3076 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3076) but 4h close 1.3035 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-20 00:10:09 CST | RECLAIM_PENDING_SET | 1.2998 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2998) but 4h close 1.2985 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-20 16:10:08 CST | RECLAIM_PENDING_SET | 1.2953 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2953) but 4h close 1.2972 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-20 20:05:44 CST | RECLAIM_PENDING_SET | 1.2993 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2993) but 4h close 1.2974 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-21 00:10:07 CST | RECLAIM_PENDING_SET | 1.3229 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3229) but 4h close 1.3224 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-21 04:10:22 CST | RECLAIM_PENDING_SET | 1.3310 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3310) but 4h close 1.3291 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-21 08:10:06 CST | RECLAIM_PENDING_SET | 1.3367 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3367) but 4h close 1.3358 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-21 12:10:05 CST | RECLAIM_PENDING_SET | 1.3340 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3340) but 4h close 1.3324 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-21 16:10:08 CST | RECLAIM_PENDING_SET | 1.3446 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3446) but 4h close 1.3465 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-21 20:06:27 CST | RECLAIM_PENDING_SET | 1.3566 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3566) but 4h close 1.3557 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-22 00:10:09 CST | RECLAIM_PENDING_SET | 1.3797 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3797) but 4h close 1.3806 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-22 04:10:05 CST | RECLAIM_PENDING_SET | 1.3891 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3891) but 4h close 1.3889 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-22 08:10:09 CST | RECLAIM_PENDING_SET | 1.3696 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3696) but 4h close 1.3654 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-22 12:10:06 CST | RECLAIM_PENDING_SET | 1.3466 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3466) but 4h close 1.3454 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-22 16:10:08 CST | RECLAIM_PENDING_SET | 1.3342 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3342) but 4h close 1.3400 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-22 20:06:27 CST | RECLAIM_PENDING_SET | 1.3227 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3227) but 4h close 1.3260 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-23 00:10:11 CST | RECLAIM_PENDING_SET | 1.3261 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3261) but 4h close 1.3222 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-23 04:10:06 CST | RECLAIM_PENDING_SET | 1.3038 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3038) but 4h close 1.3057 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-23 08:10:05 CST | RECLAIM_PENDING_SET | 1.3073 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3073) but 4h close 1.3094 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-23 12:10:07 CST | RECLAIM_PENDING_SET | 1.3198 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3198) but 4h close 1.3221 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-23 16:10:06 CST | RECLAIM_PENDING_SET | 1.3237 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3237) but 4h close 1.3225 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-23 20:06:33 CST | RECLAIM_PENDING_SET | 1.3195 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3195) but 4h close 1.3205 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-24 00:10:41 CST | RECLAIM_PENDING_SET | 1.3128 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3128) but 4h close 1.3133 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-24 04:10:06 CST | RECLAIM_PENDING_SET | 1.3045 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3045) but 4h close 1.3032 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-24 08:10:10 CST | RECLAIM_PENDING_SET | 1.2931 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2931) but 4h close 1.2950 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-24 12:10:08 CST | RECLAIM_PENDING_SET | 1.2920 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2920) but 4h close 1.2913 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-24 16:10:15 CST | RECLAIM_PENDING_SET | 1.2839 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2839) but 4h close 1.2852 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-24 20:06:31 CST | RECLAIM_PENDING_SET | 1.2802 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2802) but 4h close 1.2817 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-25 00:10:12 CST | RECLAIM_PENDING_SET | 1.2676 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2676) but 4h close 1.2683 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-25 04:10:06 CST | RECLAIM_PENDING_SET | 1.2930 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2930) but 4h close 1.2887 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-25 08:10:07 CST | RECLAIM_PENDING_SET | 1.2999 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2999) but 4h close 1.2996 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-25 12:10:07 CST | RECLAIM_PENDING_SET | 1.3096 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3096) but 4h close 1.3112 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-25 16:10:07 CST | RECLAIM_PENDING_SET | 1.3003 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3003) but 4h close 1.3019 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-25 20:06:16 CST | RECLAIM_PENDING_SET | 1.2992 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2992) but 4h close 1.3001 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-26 00:10:22 CST | RECLAIM_PENDING_SET | 1.2996 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2996) but 4h close 1.3002 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-26 04:10:06 CST | RECLAIM_PENDING_SET | 1.2998 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2998) but 4h close 1.3002 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-26 08:10:06 CST | RECLAIM_PENDING_SET | 1.2987 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2987) but 4h close 1.2962 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-26 12:10:11 CST | RECLAIM_PENDING_SET | 1.2815 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2815) but 4h close 1.2776 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-26 16:10:10 CST | RECLAIM_PENDING_SET | 1.2755 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2755) but 4h close 1.2788 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-26 20:06:16 CST | RECLAIM_PENDING_SET | 1.2941 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2941) but 4h close 1.2944 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-27 00:10:09 CST | RECLAIM_PENDING_SET | 1.2949 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2949) but 4h close 1.2973 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-27 04:10:06 CST | RECLAIM_PENDING_SET | 1.2938 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2938) but 4h close 1.2937 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-27 08:10:06 CST | RECLAIM_PENDING_SET | 1.3109 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3109) but 4h close 1.3092 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-27 12:10:06 CST | RECLAIM_PENDING_SET | 1.2982 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2982) but 4h close 1.3000 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-27 16:10:06 CST | RECLAIM_PENDING_SET | 1.3026 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3026) but 4h close 1.3026 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-27 20:05:38 CST | RECLAIM_PENDING_SET | 1.3023 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3023) but 4h close 1.3029 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-28 00:10:11 CST | RECLAIM_PENDING_SET | 1.3207 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3207) but 4h close 1.3210 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-28 04:10:06 CST | RECLAIM_PENDING_SET | 1.3250 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3250) but 4h close 1.3245 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-28 08:10:06 CST | RECLAIM_PENDING_SET | 1.3278 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3278) but 4h close 1.3313 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-28 12:10:06 CST | RECLAIM_PENDING_SET | 1.3329 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3329) but 4h close 1.3372 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-28 16:10:06 CST | RECLAIM_PENDING_SET | 1.3312 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3312) but 4h close 1.3290 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-28 20:05:59 CST | RECLAIM_PENDING_SET | 1.3202 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3202) but 4h close 1.3249 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-29 00:10:09 CST | RECLAIM_PENDING_SET | 1.3111 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3111) but 4h close 1.3118 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-29 04:10:06 CST | RECLAIM_PENDING_SET | 1.3365 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3365) but 4h close 1.3356 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-29 08:10:05 CST | RECLAIM_PENDING_SET | 1.3246 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3246) but 4h close 1.3260 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-29 12:10:08 CST | RECLAIM_PENDING_SET | 1.2883 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2883) but 4h close 1.2901 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-29 16:10:08 CST | RECLAIM_PENDING_SET | 1.2910 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2910) but 4h close 1.2888 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-29 20:06:13 CST | RECLAIM_PENDING_SET | 1.2893 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2893) but 4h close 1.2915 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-30 00:10:08 CST | RECLAIM_PENDING_SET | 1.3143 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3143) but 4h close 1.3102 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-30 04:10:06 CST | RECLAIM_PENDING_SET | 1.2694 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2694) but 4h close 1.2823 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-30 08:10:07 CST | RECLAIM_PENDING_SET | 1.2359 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2359) but 4h close 1.2377 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-30 12:10:07 CST | RECLAIM_PENDING_SET | 1.2460 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2460) but 4h close 1.2473 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-30 16:10:10 CST | RECLAIM_PENDING_SET | 1.2506 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2506) but 4h close 1.2514 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-30 20:06:25 CST | RECLAIM_PENDING_SET | 1.2462 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2462) but 4h close 1.2467 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-31 00:10:08 CST | RECLAIM_PENDING_SET | 1.2491 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2491) but 4h close 1.2550 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-31 04:10:06 CST | RECLAIM_PENDING_SET | 1.2499 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2499) but 4h close 1.2509 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-31 08:10:06 CST | RECLAIM_PENDING_SET | 1.2586 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2586) but 4h close 1.2567 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-31 12:10:09 CST | RECLAIM_PENDING_SET | 1.2485 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2485) but 4h close 1.2505 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-31 16:10:10 CST | RECLAIM_PENDING_SET | 1.2460 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2460) but 4h close 1.2467 < entry_high 1.5546; waiting for reclaim. |
| 2026-10-31 20:06:01 CST | RECLAIM_PENDING_SET | 1.2489 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2489) but 4h close 1.2498 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-01 00:10:17 CST | RECLAIM_PENDING_SET | 1.2541 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2541) but 4h close 1.2530 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-01 04:10:21 CST | RECLAIM_PENDING_SET | 1.2536 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2536) but 4h close 1.2522 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-01 08:10:06 CST | RECLAIM_PENDING_SET | 1.2526 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2526) but 4h close 1.2519 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-01 12:10:07 CST | RECLAIM_PENDING_SET | 1.2488 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2488) but 4h close 1.2500 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-01 16:10:14 CST | RECLAIM_PENDING_SET | 1.2535 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2535) but 4h close 1.2543 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-01 20:06:14 CST | RECLAIM_PENDING_SET | 1.2547 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2547) but 4h close 1.2549 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-02 00:10:38 CST | RECLAIM_PENDING_SET | 1.2509 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2509) but 4h close 1.2499 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-02 04:10:05 CST | RECLAIM_PENDING_SET | 1.2474 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2474) but 4h close 1.2467 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-02 08:10:06 CST | RECLAIM_PENDING_SET | 1.2496 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2496) but 4h close 1.2507 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-02 12:10:06 CST | RECLAIM_PENDING_SET | 1.2590 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2590) but 4h close 1.2616 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-02 16:10:12 CST | RECLAIM_PENDING_SET | 1.2520 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2520) but 4h close 1.2505 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-02 20:06:29 CST | RECLAIM_PENDING_SET | 1.2505 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2505) but 4h close 1.2508 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-03 00:10:13 CST | RECLAIM_PENDING_SET | 1.2484 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2484) but 4h close 1.2492 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-03 04:10:11 CST | RECLAIM_PENDING_SET | 1.2510 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2510) but 4h close 1.2507 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-03 08:10:06 CST | RECLAIM_PENDING_SET | 1.2498 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2498) but 4h close 1.2502 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-03 12:10:07 CST | RECLAIM_PENDING_SET | 1.2514 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2514) but 4h close 1.2518 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-03 16:10:09 CST | RECLAIM_PENDING_SET | 1.2532 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2532) but 4h close 1.2537 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-03 20:06:18 CST | RECLAIM_PENDING_SET | 1.2578 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2578) but 4h close 1.2581 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-04 00:10:08 CST | RECLAIM_PENDING_SET | 1.2775 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2775) but 4h close 1.2806 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-04 04:10:06 CST | RECLAIM_PENDING_SET | 1.2758 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2758) but 4h close 1.2775 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-04 08:10:06 CST | RECLAIM_PENDING_SET | 1.2781 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2781) but 4h close 1.2767 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-04 12:10:15 CST | RECLAIM_PENDING_SET | 1.2641 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2641) but 4h close 1.2603 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-04 16:10:07 CST | RECLAIM_PENDING_SET | 1.2779 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2779) but 4h close 1.2735 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-04 20:06:26 CST | RECLAIM_PENDING_SET | 1.2863 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2863) but 4h close 1.2881 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-05 00:10:20 CST | RECLAIM_PENDING_SET | 1.3212 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3212) but 4h close 1.3158 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-05 04:10:05 CST | RECLAIM_PENDING_SET | 1.3022 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3022) but 4h close 1.2994 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-05 08:10:06 CST | RECLAIM_PENDING_SET | 1.3055 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3055) but 4h close 1.3052 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-05 12:10:08 CST | RECLAIM_PENDING_SET | 1.3072 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3072) but 4h close 1.3094 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-05 16:10:07 CST | RECLAIM_PENDING_SET | 1.3172 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3172) but 4h close 1.3141 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-05 20:06:46 CST | RECLAIM_PENDING_SET | 1.3136 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.3136) but 4h close 1.3185 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-06 00:10:13 CST | RECLAIM_PENDING_SET | 1.2474 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2474) but 4h close 1.2455 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-06 04:10:13 CST | RECLAIM_PENDING_SET | 1.2416 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2416) but 4h close 1.2442 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-06 08:10:06 CST | RECLAIM_PENDING_SET | 1.2130 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2130) but 4h close 1.2072 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-06 12:10:12 CST | RECLAIM_PENDING_SET | 1.2025 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2025) but 4h close 1.2061 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-06 16:10:12 CST | RECLAIM_PENDING_SET | 1.1875 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1875) but 4h close 1.1859 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-06 20:08:14 CST | RECLAIM_PENDING_SET | 1.2011 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.2011) but 4h close 1.1981 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-07 00:10:09 CST | RECLAIM_PENDING_SET | 1.1886 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1886) but 4h close 1.1880 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-07 04:10:06 CST | RECLAIM_PENDING_SET | 1.1855 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1855) but 4h close 1.1858 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-07 08:10:06 CST | RECLAIM_PENDING_SET | 1.1820 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1820) but 4h close 1.1790 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-07 12:10:11 CST | RECLAIM_PENDING_SET | 1.1561 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1561) but 4h close 1.1603 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-07 16:10:11 CST | RECLAIM_PENDING_SET | 1.1779 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1779) but 4h close 1.1755 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-07 20:05:48 CST | RECLAIM_PENDING_SET | 1.1704 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1704) but 4h close 1.1730 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-08 00:10:07 CST | RECLAIM_PENDING_SET | 1.1591 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1591) but 4h close 1.1588 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-08 04:10:05 CST | RECLAIM_PENDING_SET | 1.1625 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1625) but 4h close 1.1622 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-08 08:10:05 CST | RECLAIM_PENDING_SET | 1.1627 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1627) but 4h close 1.1640 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-08 12:10:09 CST | RECLAIM_PENDING_SET | 1.1625 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1625) but 4h close 1.1622 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-08 16:10:06 CST | RECLAIM_PENDING_SET | 1.1635 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1635) but 4h close 1.1648 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-08 20:05:32 CST | RECLAIM_PENDING_SET | 1.1659 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1659) but 4h close 1.1662 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-09 00:10:09 CST | RECLAIM_PENDING_SET | 1.1543 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1543) but 4h close 1.1563 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-09 04:10:24 CST | RECLAIM_PENDING_SET | 1.1525 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1525) but 4h close 1.1520 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-09 08:10:06 CST | RECLAIM_PENDING_SET | 1.1136 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1136) but 4h close 1.1132 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-09 12:10:07 CST | RECLAIM_PENDING_SET | 1.1132 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1132) but 4h close 1.1113 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-09 16:10:09 CST | RECLAIM_PENDING_SET | 1.0865 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0865) but 4h close 1.0842 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-09 20:06:15 CST | RECLAIM_PENDING_SET | 1.0867 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0867) but 4h close 1.0810 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-10 00:10:10 CST | RECLAIM_PENDING_SET | 1.1095 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1095) but 4h close 1.1148 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-10 04:10:09 CST | RECLAIM_PENDING_SET | 1.0945 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0945) but 4h close 1.0943 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-10 08:10:06 CST | RECLAIM_PENDING_SET | 1.1027 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1027) but 4h close 1.0989 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-10 12:10:07 CST | RECLAIM_PENDING_SET | 1.0914 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0914) but 4h close 1.0934 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-10 16:10:07 CST | RECLAIM_PENDING_SET | 1.0910 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0910) but 4h close 1.0960 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-10 20:06:46 CST | RECLAIM_PENDING_SET | 1.0763 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0763) but 4h close 1.0791 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-11 00:10:10 CST | RECLAIM_PENDING_SET | 1.0450 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0450) but 4h close 1.0419 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-11 04:10:11 CST | RECLAIM_PENDING_SET | 1.0637 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0637) but 4h close 1.0660 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-11 08:10:06 CST | RECLAIM_PENDING_SET | 1.0588 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0588) but 4h close 1.0565 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-11 12:10:08 CST | RECLAIM_PENDING_SET | 1.0590 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0590) but 4h close 1.0585 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-11 16:10:07 CST | RECLAIM_PENDING_SET | 1.0589 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0589) but 4h close 1.0597 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-11 20:06:31 CST | RECLAIM_PENDING_SET | 1.0557 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0557) but 4h close 1.0587 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-12 00:10:10 CST | RECLAIM_PENDING_SET | 1.0711 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0711) but 4h close 1.0727 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-12 04:10:06 CST | RECLAIM_PENDING_SET | 1.0610 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0610) but 4h close 1.0598 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-12 08:10:14 CST | RECLAIM_PENDING_SET | 1.0498 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0498) but 4h close 1.0524 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-12 12:10:06 CST | RECLAIM_PENDING_SET | 1.0476 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0476) but 4h close 1.0482 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-12 16:10:10 CST | RECLAIM_PENDING_SET | 1.0448 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0448) but 4h close 1.0440 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-12 20:06:08 CST | RECLAIM_PENDING_SET | 1.0370 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0370) but 4h close 1.0386 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-13 00:10:20 CST | RECLAIM_PENDING_SET | 1.0323 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0323) but 4h close 1.0269 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-13 04:10:36 CST | RECLAIM_PENDING_SET | 1.0326 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0326) but 4h close 1.0332 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-13 08:10:07 CST | RECLAIM_PENDING_SET | 1.0417 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0417) but 4h close 1.0413 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-13 12:10:17 CST | RECLAIM_PENDING_SET | 1.0090 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0090) but 4h close 1.0062 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-13 16:10:12 CST | RECLAIM_PENDING_SET | 1.0307 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0307) but 4h close 1.0256 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-13 20:07:14 CST | RECLAIM_PENDING_SET | 1.0251 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0251) but 4h close 1.0235 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-14 00:10:17 CST | RECLAIM_PENDING_SET | 1.0203 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0203) but 4h close 1.0209 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-14 04:10:06 CST | RECLAIM_PENDING_SET | 1.0295 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0295) but 4h close 1.0279 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-14 08:10:06 CST | RECLAIM_PENDING_SET | 1.0124 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0124) but 4h close 1.0110 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-14 12:10:12 CST | RECLAIM_PENDING_SET | 0.99000 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.99000) but 4h close 0.99050 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-14 16:10:11 CST | RECLAIM_PENDING_SET | 0.98720 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.98720) but 4h close 0.98270 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-14 20:06:42 CST | RECLAIM_PENDING_SET | 0.99550 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.99550) but 4h close 0.99480 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-15 00:10:49 CST | RECLAIM_PENDING_SET | 0.96470 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.96470) but 4h close 0.97190 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-15 04:10:07 CST | RECLAIM_PENDING_SET | 0.95070 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.95070) but 4h close 0.95340 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-15 08:10:06 CST | RECLAIM_PENDING_SET | 0.91740 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.91740) but 4h close 0.91440 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-15 12:10:06 CST | RECLAIM_PENDING_SET | 0.96600 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.96600) but 4h close 0.96710 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-15 16:10:08 CST | RECLAIM_PENDING_SET | 0.95100 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.95100) but 4h close 0.94780 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-15 20:07:08 CST | RECLAIM_PENDING_SET | 0.96280 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.96280) but 4h close 0.96300 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-16 00:10:10 CST | RECLAIM_PENDING_SET | 0.95570 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.95570) but 4h close 0.95800 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-16 04:11:24 CST | RECLAIM_PENDING_SET | 0.95630 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.95630) but 4h close 0.96130 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-16 08:10:03 CST | API_DELAY_SKIPPED | 0.95630 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error _ssl.c:993: The handshake operation timed out> |
| 2026-11-16 12:10:40 CST | RECLAIM_PENDING_SET | 0.95910 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.95910) but 4h close 0.96370 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-16 16:10:16 CST | RECLAIM_PENDING_SET | 0.95550 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.95550) but 4h close 0.96000 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-16 20:07:09 CST | RECLAIM_PENDING_SET | 0.95310 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.95310) but 4h close 0.95600 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-17 00:10:15 CST | RECLAIM_PENDING_SET | 0.95100 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.95100) but 4h close 0.95260 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-17 04:10:06 CST | RECLAIM_PENDING_SET | 0.96200 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.96200) but 4h close 0.96030 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-17 08:10:07 CST | RECLAIM_PENDING_SET | 0.95550 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.95550) but 4h close 0.95530 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-17 12:10:06 CST | RECLAIM_PENDING_SET | 0.96500 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.96500) but 4h close 0.96760 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-17 16:10:03 CST | API_DELAY_SKIPPED | 0.96500 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-11-17 20:10:11 CST | RECLAIM_PENDING_SET | 0.96750 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.96750) but 4h close 0.97120 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-18 00:10:13 CST | RECLAIM_PENDING_SET | 0.96700 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.96700) but 4h close 0.96080 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-18 04:10:06 CST | RECLAIM_PENDING_SET | 0.96440 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.96440) but 4h close 0.96560 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-18 08:10:07 CST | RECLAIM_PENDING_SET | 0.98190 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.98190) but 4h close 0.98370 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-18 12:10:08 CST | RECLAIM_PENDING_SET | 0.97850 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.97850) but 4h close 0.97720 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-18 16:10:51 CST | RECLAIM_PENDING_SET | 1.0029 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0029) but 4h close 1.0021 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-18 20:08:42 CST | RECLAIM_PENDING_SET | 0.98480 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.98480) but 4h close 0.98800 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-19 00:10:10 CST | RECLAIM_PENDING_SET | 0.97730 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.97730) but 4h close 0.97670 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-19 04:10:06 CST | RECLAIM_PENDING_SET | 0.96760 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.96760) but 4h close 0.96700 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-19 08:10:07 CST | RECLAIM_PENDING_SET | 0.96440 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.96440) but 4h close 0.96770 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-19 12:10:38 CST | RECLAIM_PENDING_SET | 0.97170 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.97170) but 4h close 0.96920 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-19 16:10:08 CST | RECLAIM_PENDING_SET | 0.98130 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.98130) but 4h close 0.98320 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-19 20:06:46 CST | RECLAIM_PENDING_SET | 0.98730 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.98730) but 4h close 0.98920 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-20 00:10:08 CST | RECLAIM_PENDING_SET | 0.97240 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.97240) but 4h close 0.96960 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-20 04:10:06 CST | RECLAIM_PENDING_SET | 0.96360 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.96360) but 4h close 0.96740 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-20 08:10:06 CST | RECLAIM_PENDING_SET | 0.96230 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.96230) but 4h close 0.96040 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-20 12:10:06 CST | RECLAIM_PENDING_SET | 0.95840 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.95840) but 4h close 0.96340 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-20 16:10:07 CST | RECLAIM_PENDING_SET | 0.96660 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.96660) but 4h close 0.96540 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-20 20:06:26 CST | RECLAIM_PENDING_SET | 0.94830 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.94830) but 4h close 0.95260 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-21 00:10:08 CST | RECLAIM_PENDING_SET | 0.91430 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.91430) but 4h close 0.91050 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-22 17:32:09 CST | RECLAIM_PENDING_SET | 0.92540 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.92540) but 4h close 0.91570 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-22 20:06:03 CST | RECLAIM_PENDING_SET | 0.92910 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.92910) but 4h close 0.92860 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-23 21:07:28 CST | RECLAIM_PENDING_SET | 0.94080 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.94080) but 4h close 0.94190 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-24 00:10:03 CST | API_DELAY_SKIPPED | 0.94080 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 04:10:02 CST | API_DELAY_SKIPPED | 0.94080 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 08:10:02 CST | API_DELAY_SKIPPED | 0.94080 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 12:10:02 CST | API_DELAY_SKIPPED | 0.94080 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 16:10:02 CST | API_DELAY_SKIPPED | 0.94080 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-25 00:10:42 CST | RECLAIM_PENDING_SET | 0.91530 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.91530) but 4h close 0.91410 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-25 20:10:49 CST | RECLAIM_PENDING_SET | 0.90690 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.90690) but 4h close 0.90900 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-26 00:10:02 CST | API_DELAY_SKIPPED | 0.90050 | n/a | 0.00 | 0.00 | 4h kline unavailable; state update skipped: RemoteDisconnected: Remote end closed connection without response |
| 2026-11-26 04:10:36 CST | RECLAIM_PENDING_SET | 0.93790 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.93790) but 4h close 0.93920 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-26 08:10:40 CST | RECLAIM_PENDING_SET | 0.93910 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.93910) but 4h close 0.93790 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-26 12:10:37 CST | RECLAIM_PENDING_SET | 0.95800 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.95800) but 4h close 0.95760 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-26 20:12:39 CST | RECLAIM_PENDING_SET | 0.95280 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.95280) but 4h close 0.95240 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-27 00:10:45 CST | RECLAIM_PENDING_SET | 0.94970 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.94970) but 4h close 0.94770 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-27 04:10:37 CST | RECLAIM_PENDING_SET | 0.95310 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.95310) but 4h close 0.95290 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-27 08:10:06 CST | RECLAIM_PENDING_SET | 0.94300 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.94300) but 4h close 0.94380 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-27 12:10:06 CST | RECLAIM_PENDING_SET | 0.95980 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.95980) but 4h close 0.96160 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-27 16:10:08 CST | RECLAIM_PENDING_SET | 0.97810 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.97810) but 4h close 0.97860 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-27 20:06:23 CST | RECLAIM_PENDING_SET | 0.97490 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.97490) but 4h close 0.97610 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-28 00:10:10 CST | RECLAIM_PENDING_SET | 0.95150 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.95150) but 4h close 0.95250 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-28 04:10:05 CST | RECLAIM_PENDING_SET | 0.94930 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.94930) but 4h close 0.95110 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-28 08:10:06 CST | RECLAIM_PENDING_SET | 0.94940 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.94940) but 4h close 0.94890 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-28 12:10:06 CST | RECLAIM_PENDING_SET | 0.95060 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.95060) but 4h close 0.95020 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-28 16:10:09 CST | RECLAIM_PENDING_SET | 0.94330 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.94330) but 4h close 0.94510 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-28 20:07:02 CST | RECLAIM_PENDING_SET | 0.94230 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.94230) but 4h close 0.93980 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-29 00:10:11 CST | RECLAIM_PENDING_SET | 0.94120 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.94120) but 4h close 0.94210 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-29 04:10:07 CST | RECLAIM_PENDING_SET | 0.93840 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.93840) but 4h close 0.93820 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-29 08:10:06 CST | RECLAIM_PENDING_SET | 0.93960 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.93960) but 4h close 0.94000 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-29 12:10:07 CST | RECLAIM_PENDING_SET | 0.93510 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.93510) but 4h close 0.93520 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-29 16:10:09 CST | RECLAIM_PENDING_SET | 0.92940 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.92940) but 4h close 0.93140 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-29 20:06:13 CST | RECLAIM_PENDING_SET | 0.92540 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.92540) but 4h close 0.92700 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-30 00:10:16 CST | RECLAIM_PENDING_SET | 0.94620 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.94620) but 4h close 0.94560 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-30 04:10:06 CST | RECLAIM_PENDING_SET | 0.94770 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.94770) but 4h close 0.94850 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-30 08:10:08 CST | RECLAIM_PENDING_SET | 0.93890 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.93890) but 4h close 0.93950 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-30 12:10:07 CST | RECLAIM_PENDING_SET | 0.94370 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.94370) but 4h close 0.94420 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-30 16:10:08 CST | RECLAIM_PENDING_SET | 0.94480 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.94480) but 4h close 0.94410 < entry_high 1.5546; waiting for reclaim. |
| 2026-11-30 20:06:11 CST | RECLAIM_PENDING_SET | 0.93640 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.93640) but 4h close 0.93670 < entry_high 1.5546; waiting for reclaim. |
| 2026-12-01 00:10:14 CST | RECLAIM_PENDING_SET | 0.92760 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.92760) but 4h close 0.92760 < entry_high 1.5546; waiting for reclaim. |
| 2026-12-01 04:10:18 CST | RECLAIM_PENDING_SET | 0.92340 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.92340) but 4h close 0.92420 < entry_high 1.5546; waiting for reclaim. |
| 2026-12-01 08:10:10 CST | RECLAIM_PENDING_SET | 0.93960 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.93960) but 4h close 0.94300 < entry_high 1.5546; waiting for reclaim. |
| 2026-12-01 12:10:06 CST | RECLAIM_PENDING_SET | 0.95450 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.95450) but 4h close 0.95700 < entry_high 1.5546; waiting for reclaim. |
| 2026-12-01 16:10:13 CST | RECLAIM_PENDING_SET | 0.95360 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.95360) but 4h close 0.95530 < entry_high 1.5546; waiting for reclaim. |
| 2026-12-01 20:06:54 CST | RECLAIM_PENDING_SET | 0.95740 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.95740) but 4h close 0.95620 < entry_high 1.5546; waiting for reclaim. |
| 2026-12-02 00:10:46 CST | RECLAIM_PENDING_SET | 0.95870 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.95870) but 4h close 0.95680 < entry_high 1.5546; waiting for reclaim. |
| 2026-12-02 04:10:05 CST | RECLAIM_PENDING_SET | 0.95690 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.95690) but 4h close 0.95810 < entry_high 1.5546; waiting for reclaim. |
| 2026-12-02 08:10:05 CST | RECLAIM_PENDING_SET | 0.94710 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.94710) but 4h close 0.94740 < entry_high 1.5546; waiting for reclaim. |
| 2026-12-02 12:10:05 CST | RECLAIM_PENDING_SET | 0.94650 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.94650) but 4h close 0.94610 < entry_high 1.5546; waiting for reclaim. |
| 2026-12-02 16:10:06 CST | RECLAIM_PENDING_SET | 0.95410 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.95410) but 4h close 0.94630 < entry_high 1.5546; waiting for reclaim. |
| 2026-12-02 20:06:07 CST | RECLAIM_PENDING_SET | 0.94230 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.94230) but 4h close 0.94250 < entry_high 1.5546; waiting for reclaim. |
| 2026-12-03 00:10:09 CST | RECLAIM_PENDING_SET | 0.93780 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.93780) but 4h close 0.93610 < entry_high 1.5546; waiting for reclaim. |
| 2026-12-03 12:10:07 CST | RECLAIM_PENDING_SET | 0.93090 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.93090) but 4h close 0.93090 < entry_high 1.5546; waiting for reclaim. |
| 2026-12-03 16:10:08 CST | RECLAIM_PENDING_SET | 0.90330 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.90330) but 4h close 0.89950 < entry_high 1.5546; waiting for reclaim. |
| 2026-12-03 20:06:10 CST | RECLAIM_PENDING_SET | 0.86800 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.86800) but 4h close 0.87020 < entry_high 1.5546; waiting for reclaim. |
| 2026-12-04 00:10:13 CST | RECLAIM_PENDING_SET | 0.89080 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.89080) but 4h close 0.89010 < entry_high 1.5546; waiting for reclaim. |

### HBARUSDT `ed61c745d8b8`

- 当前状态：`WATCHING`
- 来源扫描：`75c59fd5991f` rank 4

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-09-23 20:06:31 CST | PLAN_CREATED | 0.09492 | n/a | 0.00 | 0.00 | Imported rank 4 from scan 75c59fd5991f; entry zone 0.092813717-0.09508746. |
| 2026-09-24 00:10:21 CST | RECLAIM_PENDING_SET | 0.09088 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09088) but 4h close 0.08998 < entry_high 0.09509; waiting for reclaim. |
| 2026-09-24 04:10:10 CST | RECLAIM_PENDING_SET | 0.09031 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09031) but 4h close 0.09029 < entry_high 0.09509; waiting for reclaim. |
| 2026-09-24 08:10:08 CST | RECLAIM_PENDING_SET | 0.09026 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09026) but 4h close 0.09050 < entry_high 0.09509; waiting for reclaim. |
| 2026-09-24 12:10:08 CST | RECLAIM_PENDING_SET | 0.09063 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09063) but 4h close 0.09067 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-09 00:10:15 CST | RECLAIM_PENDING_SET | 0.08980 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08980) but 4h close 0.08909 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-09 04:10:03 CST | API_DELAY_SKIPPED | 0.08980 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-10-09 08:10:12 CST | RECLAIM_PENDING_SET | 0.09035 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09035) but 4h close 0.09034 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-09 12:11:05 CST | RECLAIM_PENDING_SET | 0.09145 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09145) but 4h close 0.09149 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-09 16:10:03 CST | API_DELAY_SKIPPED | 0.09145 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-10-09 20:07:52 CST | RECLAIM_PENDING_SET | 0.09211 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09211) but 4h close 0.09209 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-10 00:11:01 CST | RECLAIM_PENDING_SET | 0.09125 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09125) but 4h close 0.09089 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-10 04:10:10 CST | RECLAIM_PENDING_SET | 0.09014 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09014) but 4h close 0.08948 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-10 08:10:10 CST | RECLAIM_PENDING_SET | 0.09247 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09247) but 4h close 0.09226 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-10 12:10:12 CST | RECLAIM_PENDING_SET | 0.09205 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09205) but 4h close 0.09206 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-10 16:10:24 CST | RECLAIM_PENDING_SET | 0.09266 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09266) but 4h close 0.09249 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-10 20:07:30 CST | RECLAIM_PENDING_SET | 0.09272 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09272) but 4h close 0.09256 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-11 00:10:07 CST | RECLAIM_PENDING_SET | 0.09266 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09266) but 4h close 0.09275 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-11 04:10:06 CST | RECLAIM_PENDING_SET | 0.09245 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09245) but 4h close 0.09246 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-11 08:10:06 CST | RECLAIM_PENDING_SET | 0.09241 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09241) but 4h close 0.09244 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-11 12:10:08 CST | RECLAIM_PENDING_SET | 0.09120 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09120) but 4h close 0.09105 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-11 16:10:08 CST | RECLAIM_PENDING_SET | 0.09210 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09210) but 4h close 0.09204 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-11 20:06:10 CST | RECLAIM_PENDING_SET | 0.09178 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09178) but 4h close 0.09148 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-12 00:10:10 CST | RECLAIM_PENDING_SET | 0.09369 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09369) but 4h close 0.09380 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-12 04:10:06 CST | RECLAIM_PENDING_SET | 0.09370 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09370) but 4h close 0.09354 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-12 08:10:05 CST | RECLAIM_PENDING_SET | 0.09417 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09417) but 4h close 0.09413 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-12 12:10:08 CST | RECLAIM_PENDING_SET | 0.09395 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09395) but 4h close 0.09416 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-12 16:10:10 CST | RECLAIM_PENDING_SET | 0.09401 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09401) but 4h close 0.09445 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-12 20:06:14 CST | RECLAIM_PENDING_SET | 0.09294 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09294) but 4h close 0.09293 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-13 00:10:06 CST | RECLAIM_PENDING_SET | 0.09089 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.09089) but 4h close 0.09053 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-13 04:10:06 CST | RECLAIM_PENDING_SET | 0.08995 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08995) but 4h close 0.08967 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-13 08:10:06 CST | RECLAIM_PENDING_SET | 0.08641 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08641) but 4h close 0.08690 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-13 12:10:07 CST | RECLAIM_PENDING_SET | 0.08762 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08762) but 4h close 0.08742 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-13 16:10:08 CST | RECLAIM_PENDING_SET | 0.08861 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08861) but 4h close 0.08822 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-13 20:06:38 CST | RECLAIM_PENDING_SET | 0.08647 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08647) but 4h close 0.08617 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-14 00:10:12 CST | RECLAIM_PENDING_SET | 0.08727 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08727) but 4h close 0.08684 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-14 04:10:09 CST | RECLAIM_PENDING_SET | 0.08789 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08789) but 4h close 0.08762 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-14 08:10:07 CST | RECLAIM_PENDING_SET | 0.08725 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08725) but 4h close 0.08699 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-14 12:10:09 CST | RECLAIM_PENDING_SET | 0.08687 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08687) but 4h close 0.08678 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-14 16:10:08 CST | RECLAIM_PENDING_SET | 0.08770 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08770) but 4h close 0.08688 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-14 20:06:45 CST | RECLAIM_PENDING_SET | 0.08686 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08686) but 4h close 0.08636 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-15 00:10:12 CST | RECLAIM_PENDING_SET | 0.08432 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08432) but 4h close 0.08404 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-15 04:10:07 CST | RECLAIM_PENDING_SET | 0.08438 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08438) but 4h close 0.08382 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-15 08:10:06 CST | RECLAIM_PENDING_SET | 0.08483 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08483) but 4h close 0.08449 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-15 12:10:06 CST | RECLAIM_PENDING_SET | 0.08164 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08164) but 4h close 0.08141 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-15 16:10:08 CST | RECLAIM_PENDING_SET | 0.08160 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08160) but 4h close 0.08193 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-15 20:06:55 CST | RECLAIM_PENDING_SET | 0.08175 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08175) but 4h close 0.08164 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-16 00:10:09 CST | RECLAIM_PENDING_SET | 0.08376 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08376) but 4h close 0.08355 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-16 04:10:06 CST | RECLAIM_PENDING_SET | 0.08516 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08516) but 4h close 0.08518 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-16 08:10:06 CST | RECLAIM_PENDING_SET | 0.08541 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08541) but 4h close 0.08520 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-16 12:10:06 CST | RECLAIM_PENDING_SET | 0.08459 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08459) but 4h close 0.08485 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-16 16:10:09 CST | RECLAIM_PENDING_SET | 0.08623 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08623) but 4h close 0.08619 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-16 20:06:25 CST | RECLAIM_PENDING_SET | 0.08678 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08678) but 4h close 0.08713 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-17 00:10:10 CST | RECLAIM_PENDING_SET | 0.08415 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08415) but 4h close 0.08417 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-18 04:10:07 CST | RECLAIM_PENDING_SET | 0.08489 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08489) but 4h close 0.08511 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-18 08:10:06 CST | RECLAIM_PENDING_SET | 0.08528 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08528) but 4h close 0.08532 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-18 12:10:07 CST | RECLAIM_PENDING_SET | 0.08634 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08634) but 4h close 0.08621 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-18 16:10:18 CST | RECLAIM_PENDING_SET | 0.08699 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08699) but 4h close 0.08690 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-19 00:10:08 CST | RECLAIM_PENDING_SET | 0.08575 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08575) but 4h close 0.08585 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-19 04:10:07 CST | RECLAIM_PENDING_SET | 0.08205 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08205) but 4h close 0.08186 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-19 08:10:05 CST | RECLAIM_PENDING_SET | 0.08534 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08534) but 4h close 0.08544 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-19 12:10:08 CST | RECLAIM_PENDING_SET | 0.08438 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08438) but 4h close 0.08414 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-19 16:10:06 CST | RECLAIM_PENDING_SET | 0.08445 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08445) but 4h close 0.08450 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-19 20:06:06 CST | RECLAIM_PENDING_SET | 0.08337 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08337) but 4h close 0.08297 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-20 00:10:09 CST | RECLAIM_PENDING_SET | 0.08216 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08216) but 4h close 0.08189 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-20 16:10:10 CST | RECLAIM_PENDING_SET | 0.08273 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08273) but 4h close 0.08335 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-20 20:05:45 CST | RECLAIM_PENDING_SET | 0.08241 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08241) but 4h close 0.08214 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-21 00:10:07 CST | RECLAIM_PENDING_SET | 0.08373 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08373) but 4h close 0.08341 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-21 04:10:22 CST | RECLAIM_PENDING_SET | 0.08357 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08357) but 4h close 0.08341 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-21 08:10:06 CST | RECLAIM_PENDING_SET | 0.08414 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08414) but 4h close 0.08434 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-21 12:10:05 CST | RECLAIM_PENDING_SET | 0.08360 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08360) but 4h close 0.08343 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-21 16:10:09 CST | RECLAIM_PENDING_SET | 0.08466 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08466) but 4h close 0.08458 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-21 20:06:27 CST | RECLAIM_PENDING_SET | 0.08488 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08488) but 4h close 0.08480 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-22 00:10:10 CST | RECLAIM_PENDING_SET | 0.08588 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08588) but 4h close 0.08599 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-22 04:10:06 CST | RECLAIM_PENDING_SET | 0.08559 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08559) but 4h close 0.08568 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-22 08:10:10 CST | RECLAIM_PENDING_SET | 0.08423 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08423) but 4h close 0.08394 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-22 12:10:06 CST | RECLAIM_PENDING_SET | 0.08260 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08260) but 4h close 0.08261 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-22 16:10:09 CST | RECLAIM_PENDING_SET | 0.08106 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08106) but 4h close 0.08147 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-22 20:06:27 CST | RECLAIM_PENDING_SET | 0.08057 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08057) but 4h close 0.08072 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-23 00:10:13 CST | RECLAIM_PENDING_SET | 0.08031 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08031) but 4h close 0.08015 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-23 04:10:07 CST | RECLAIM_PENDING_SET | 0.07926 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07926) but 4h close 0.07936 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-23 08:10:05 CST | RECLAIM_PENDING_SET | 0.07962 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07962) but 4h close 0.07996 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-23 12:10:07 CST | RECLAIM_PENDING_SET | 0.08123 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08123) but 4h close 0.08103 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-23 16:10:06 CST | RECLAIM_PENDING_SET | 0.08004 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08004) but 4h close 0.08028 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-23 20:06:33 CST | RECLAIM_PENDING_SET | 0.07945 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07945) but 4h close 0.07954 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-24 00:10:41 CST | RECLAIM_PENDING_SET | 0.07901 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07901) but 4h close 0.07908 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-24 04:10:06 CST | RECLAIM_PENDING_SET | 0.07819 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07819) but 4h close 0.07808 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-24 08:10:11 CST | RECLAIM_PENDING_SET | 0.07728 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07728) but 4h close 0.07748 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-24 12:10:08 CST | RECLAIM_PENDING_SET | 0.07774 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07774) but 4h close 0.07792 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-24 16:10:15 CST | RECLAIM_PENDING_SET | 0.07703 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07703) but 4h close 0.07709 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-24 20:06:31 CST | RECLAIM_PENDING_SET | 0.07697 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07697) but 4h close 0.07690 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-25 00:10:13 CST | RECLAIM_PENDING_SET | 0.07614 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07614) but 4h close 0.07624 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-25 04:10:07 CST | RECLAIM_PENDING_SET | 0.07776 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07776) but 4h close 0.07765 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-25 08:10:08 CST | RECLAIM_PENDING_SET | 0.07789 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07789) but 4h close 0.07789 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-25 12:10:07 CST | RECLAIM_PENDING_SET | 0.07818 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07818) but 4h close 0.07857 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-25 16:10:07 CST | RECLAIM_PENDING_SET | 0.07765 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07765) but 4h close 0.07779 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-25 20:06:16 CST | RECLAIM_PENDING_SET | 0.07690 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07690) but 4h close 0.07695 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-26 00:10:23 CST | RECLAIM_PENDING_SET | 0.07727 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07727) but 4h close 0.07717 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-26 04:10:07 CST | RECLAIM_PENDING_SET | 0.07755 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07755) but 4h close 0.07783 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-26 08:10:06 CST | RECLAIM_PENDING_SET | 0.07771 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07771) but 4h close 0.07750 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-26 12:10:12 CST | RECLAIM_PENDING_SET | 0.07665 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07665) but 4h close 0.07658 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-26 16:10:10 CST | RECLAIM_PENDING_SET | 0.07664 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07664) but 4h close 0.07649 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-26 20:06:17 CST | RECLAIM_PENDING_SET | 0.07737 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07737) but 4h close 0.07745 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-27 00:10:09 CST | RECLAIM_PENDING_SET | 0.07721 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07721) but 4h close 0.07740 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-27 04:10:06 CST | RECLAIM_PENDING_SET | 0.07681 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07681) but 4h close 0.07681 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-27 08:10:06 CST | RECLAIM_PENDING_SET | 0.07740 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07740) but 4h close 0.07735 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-27 12:10:06 CST | RECLAIM_PENDING_SET | 0.07630 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07630) but 4h close 0.07641 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-27 16:10:06 CST | RECLAIM_PENDING_SET | 0.07666 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07666) but 4h close 0.07662 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-27 20:05:38 CST | RECLAIM_PENDING_SET | 0.07570 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07570) but 4h close 0.07570 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-28 00:10:12 CST | RECLAIM_PENDING_SET | 0.07630 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07630) but 4h close 0.07616 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-28 04:10:06 CST | RECLAIM_PENDING_SET | 0.07617 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07617) but 4h close 0.07624 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-28 08:10:06 CST | RECLAIM_PENDING_SET | 0.07581 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07581) but 4h close 0.07610 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-28 12:10:06 CST | RECLAIM_PENDING_SET | 0.07652 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07652) but 4h close 0.07686 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-28 16:10:06 CST | RECLAIM_PENDING_SET | 0.07633 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07633) but 4h close 0.07633 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-28 20:05:59 CST | RECLAIM_PENDING_SET | 0.07593 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07593) but 4h close 0.07624 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-29 00:10:11 CST | RECLAIM_PENDING_SET | 0.07566 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07566) but 4h close 0.07596 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-29 04:10:06 CST | RECLAIM_PENDING_SET | 0.07658 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07658) but 4h close 0.07613 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-29 08:10:06 CST | RECLAIM_PENDING_SET | 0.07500 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07500) but 4h close 0.07495 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-29 12:10:09 CST | RECLAIM_PENDING_SET | 0.07321 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07321) but 4h close 0.07323 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-29 16:10:09 CST | RECLAIM_PENDING_SET | 0.07353 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07353) but 4h close 0.07341 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-29 20:06:13 CST | RECLAIM_PENDING_SET | 0.07335 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07335) but 4h close 0.07349 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-30 00:10:08 CST | RECLAIM_PENDING_SET | 0.07562 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07562) but 4h close 0.07528 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-30 04:10:07 CST | RECLAIM_PENDING_SET | 0.07246 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07246) but 4h close 0.07316 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-30 08:10:07 CST | RECLAIM_PENDING_SET | 0.06890 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06890) but 4h close 0.06900 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-30 12:10:08 CST | RECLAIM_PENDING_SET | 0.07031 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07031) but 4h close 0.07051 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-30 16:10:11 CST | RECLAIM_PENDING_SET | 0.07093 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07093) but 4h close 0.07085 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-30 20:06:25 CST | RECLAIM_PENDING_SET | 0.07193 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07193) but 4h close 0.07200 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-31 00:10:09 CST | RECLAIM_PENDING_SET | 0.07194 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07194) but 4h close 0.07190 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-31 04:10:07 CST | RECLAIM_PENDING_SET | 0.07180 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07180) but 4h close 0.07166 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-31 08:10:07 CST | RECLAIM_PENDING_SET | 0.07229 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07229) but 4h close 0.07231 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-31 12:10:10 CST | RECLAIM_PENDING_SET | 0.07180 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07180) but 4h close 0.07173 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-31 16:10:11 CST | RECLAIM_PENDING_SET | 0.07183 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07183) but 4h close 0.07184 < entry_high 0.09509; waiting for reclaim. |
| 2026-10-31 20:06:02 CST | RECLAIM_PENDING_SET | 0.07221 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07221) but 4h close 0.07228 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-01 00:10:18 CST | RECLAIM_PENDING_SET | 0.07218 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07218) but 4h close 0.07211 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-01 04:10:22 CST | RECLAIM_PENDING_SET | 0.07255 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07255) but 4h close 0.07242 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-01 08:10:07 CST | RECLAIM_PENDING_SET | 0.07189 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07189) but 4h close 0.07186 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-01 12:10:08 CST | RECLAIM_PENDING_SET | 0.07190 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07190) but 4h close 0.07191 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-01 16:10:15 CST | RECLAIM_PENDING_SET | 0.07202 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07202) but 4h close 0.07196 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-01 20:06:15 CST | RECLAIM_PENDING_SET | 0.07187 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07187) but 4h close 0.07176 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-02 00:10:39 CST | RECLAIM_PENDING_SET | 0.07187 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07187) but 4h close 0.07175 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-02 04:10:06 CST | RECLAIM_PENDING_SET | 0.07152 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07152) but 4h close 0.07147 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-02 08:10:06 CST | RECLAIM_PENDING_SET | 0.07161 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07161) but 4h close 0.07175 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-02 12:10:06 CST | RECLAIM_PENDING_SET | 0.07181 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07181) but 4h close 0.07174 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-02 16:10:14 CST | RECLAIM_PENDING_SET | 0.07106 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07106) but 4h close 0.07093 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-02 20:06:30 CST | RECLAIM_PENDING_SET | 0.07088 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07088) but 4h close 0.07087 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-03 00:10:14 CST | RECLAIM_PENDING_SET | 0.07041 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07041) but 4h close 0.07055 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-03 04:10:11 CST | RECLAIM_PENDING_SET | 0.06945 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06945) but 4h close 0.06937 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-03 08:10:06 CST | RECLAIM_PENDING_SET | 0.06971 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06971) but 4h close 0.06971 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-03 12:10:07 CST | RECLAIM_PENDING_SET | 0.06960 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06960) but 4h close 0.06966 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-03 16:10:09 CST | RECLAIM_PENDING_SET | 0.06928 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06928) but 4h close 0.06941 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-03 20:06:18 CST | RECLAIM_PENDING_SET | 0.06986 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06986) but 4h close 0.06989 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-04 00:10:08 CST | RECLAIM_PENDING_SET | 0.06981 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06981) but 4h close 0.07006 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-04 04:10:06 CST | RECLAIM_PENDING_SET | 0.06930 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06930) but 4h close 0.06932 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-04 08:10:06 CST | RECLAIM_PENDING_SET | 0.06974 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06974) but 4h close 0.06959 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-04 12:10:16 CST | RECLAIM_PENDING_SET | 0.06853 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06853) but 4h close 0.06842 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-04 16:10:08 CST | RECLAIM_PENDING_SET | 0.07052 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07052) but 4h close 0.07028 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-04 20:06:27 CST | RECLAIM_PENDING_SET | 0.07119 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07119) but 4h close 0.07114 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-05 00:10:21 CST | RECLAIM_PENDING_SET | 0.07291 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07291) but 4h close 0.07290 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-05 04:10:06 CST | RECLAIM_PENDING_SET | 0.07183 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07183) but 4h close 0.07161 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-05 08:10:06 CST | RECLAIM_PENDING_SET | 0.07282 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07282) but 4h close 0.07271 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-05 12:10:08 CST | RECLAIM_PENDING_SET | 0.07279 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07279) but 4h close 0.07293 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-05 16:10:08 CST | RECLAIM_PENDING_SET | 0.07277 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07277) but 4h close 0.07265 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-05 20:06:47 CST | RECLAIM_PENDING_SET | 0.07190 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.07190) but 4h close 0.07218 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-06 00:10:14 CST | RECLAIM_PENDING_SET | 0.06801 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06801) but 4h close 0.06760 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-06 04:10:13 CST | RECLAIM_PENDING_SET | 0.06823 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06823) but 4h close 0.06840 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-06 08:10:06 CST | RECLAIM_PENDING_SET | 0.06775 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06775) but 4h close 0.06753 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-06 12:10:12 CST | RECLAIM_PENDING_SET | 0.06834 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06834) but 4h close 0.06849 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-06 16:10:13 CST | RECLAIM_PENDING_SET | 0.06820 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06820) but 4h close 0.06815 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-06 20:08:16 CST | RECLAIM_PENDING_SET | 0.06895 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06895) but 4h close 0.06873 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-07 00:10:10 CST | RECLAIM_PENDING_SET | 0.06823 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06823) but 4h close 0.06846 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-07 04:10:06 CST | RECLAIM_PENDING_SET | 0.06872 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06872) but 4h close 0.06855 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-07 08:10:06 CST | RECLAIM_PENDING_SET | 0.06750 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06750) but 4h close 0.06763 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-07 12:10:11 CST | RECLAIM_PENDING_SET | 0.06713 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06713) but 4h close 0.06712 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-07 16:10:12 CST | RECLAIM_PENDING_SET | 0.06811 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06811) but 4h close 0.06812 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-07 20:05:49 CST | RECLAIM_PENDING_SET | 0.06792 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06792) but 4h close 0.06786 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-08 00:10:07 CST | RECLAIM_PENDING_SET | 0.06734 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06734) but 4h close 0.06728 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-08 04:10:05 CST | RECLAIM_PENDING_SET | 0.06720 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06720) but 4h close 0.06736 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-08 08:10:06 CST | RECLAIM_PENDING_SET | 0.06708 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06708) but 4h close 0.06717 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-08 12:10:10 CST | RECLAIM_PENDING_SET | 0.06685 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06685) but 4h close 0.06674 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-08 16:10:07 CST | RECLAIM_PENDING_SET | 0.06667 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06667) but 4h close 0.06667 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-08 20:05:32 CST | RECLAIM_PENDING_SET | 0.06702 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06702) but 4h close 0.06692 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-09 00:10:10 CST | RECLAIM_PENDING_SET | 0.06665 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06665) but 4h close 0.06658 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-09 04:10:24 CST | RECLAIM_PENDING_SET | 0.06684 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06684) but 4h close 0.06694 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-09 08:10:06 CST | RECLAIM_PENDING_SET | 0.06573 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06573) but 4h close 0.06560 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-09 12:10:07 CST | RECLAIM_PENDING_SET | 0.06698 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06698) but 4h close 0.06681 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-09 16:10:09 CST | RECLAIM_PENDING_SET | 0.06558 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06558) but 4h close 0.06560 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-09 20:06:15 CST | RECLAIM_PENDING_SET | 0.06777 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06777) but 4h close 0.06720 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-10 00:10:11 CST | RECLAIM_PENDING_SET | 0.06834 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06834) but 4h close 0.06852 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-10 04:10:10 CST | RECLAIM_PENDING_SET | 0.06719 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06719) but 4h close 0.06710 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-10 08:10:06 CST | RECLAIM_PENDING_SET | 0.06667 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06667) but 4h close 0.06688 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-10 12:10:08 CST | RECLAIM_PENDING_SET | 0.06698 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06698) but 4h close 0.06688 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-10 16:10:08 CST | RECLAIM_PENDING_SET | 0.06710 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06710) but 4h close 0.06729 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-10 20:06:46 CST | RECLAIM_PENDING_SET | 0.06649 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06649) but 4h close 0.06646 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-11 00:10:11 CST | RECLAIM_PENDING_SET | 0.06581 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06581) but 4h close 0.06582 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-11 04:10:11 CST | RECLAIM_PENDING_SET | 0.06600 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06600) but 4h close 0.06602 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-11 08:10:06 CST | RECLAIM_PENDING_SET | 0.06569 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06569) but 4h close 0.06559 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-11 12:10:08 CST | RECLAIM_PENDING_SET | 0.06604 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06604) but 4h close 0.06601 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-11 16:10:08 CST | RECLAIM_PENDING_SET | 0.06563 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06563) but 4h close 0.06554 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-11 20:06:31 CST | RECLAIM_PENDING_SET | 0.06601 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06601) but 4h close 0.06606 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-12 00:10:11 CST | RECLAIM_PENDING_SET | 0.06691 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06691) but 4h close 0.06671 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-12 04:10:06 CST | RECLAIM_PENDING_SET | 0.06640 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06640) but 4h close 0.06640 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-12 08:10:15 CST | RECLAIM_PENDING_SET | 0.06524 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06524) but 4h close 0.06546 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-12 12:10:08 CST | RECLAIM_PENDING_SET | 0.06566 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06566) but 4h close 0.06556 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-12 16:10:12 CST | RECLAIM_PENDING_SET | 0.06583 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06583) but 4h close 0.06593 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-12 20:06:08 CST | RECLAIM_PENDING_SET | 0.06521 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06521) but 4h close 0.06528 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-13 00:10:22 CST | RECLAIM_PENDING_SET | 0.06378 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06378) but 4h close 0.06366 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-13 04:10:37 CST | RECLAIM_PENDING_SET | 0.06372 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06372) but 4h close 0.06372 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-13 08:10:07 CST | RECLAIM_PENDING_SET | 0.06357 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06357) but 4h close 0.06377 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-13 12:10:17 CST | RECLAIM_PENDING_SET | 0.06110 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06110) but 4h close 0.06133 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-13 16:10:12 CST | RECLAIM_PENDING_SET | 0.06249 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06249) but 4h close 0.06226 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-13 20:07:15 CST | RECLAIM_PENDING_SET | 0.06291 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06291) but 4h close 0.06282 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-14 00:10:18 CST | RECLAIM_PENDING_SET | 0.06316 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06316) but 4h close 0.06316 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-14 04:10:06 CST | RECLAIM_PENDING_SET | 0.06303 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06303) but 4h close 0.06307 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-14 08:10:07 CST | RECLAIM_PENDING_SET | 0.06146 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06146) but 4h close 0.06151 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-14 12:10:12 CST | RECLAIM_PENDING_SET | 0.05979 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05979) but 4h close 0.05984 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-14 16:10:11 CST | RECLAIM_PENDING_SET | 0.05985 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05985) but 4h close 0.05965 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-14 20:06:43 CST | RECLAIM_PENDING_SET | 0.06024 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.06024) but 4h close 0.06027 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-15 00:10:50 CST | RECLAIM_PENDING_SET | 0.05824 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05824) but 4h close 0.05877 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-15 04:10:07 CST | RECLAIM_PENDING_SET | 0.05776 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05776) but 4h close 0.05782 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-15 08:10:07 CST | RECLAIM_PENDING_SET | 0.05618 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05618) but 4h close 0.05628 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-15 12:10:07 CST | RECLAIM_PENDING_SET | 0.05731 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05731) but 4h close 0.05760 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-15 16:10:08 CST | RECLAIM_PENDING_SET | 0.05679 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05679) but 4h close 0.05681 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-15 20:07:08 CST | RECLAIM_PENDING_SET | 0.05882 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05882) but 4h close 0.05879 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-16 00:10:11 CST | RECLAIM_PENDING_SET | 0.05805 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05805) but 4h close 0.05823 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-16 04:11:25 CST | RECLAIM_PENDING_SET | 0.05831 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05831) but 4h close 0.05841 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-16 08:10:03 CST | API_DELAY_SKIPPED | 0.05831 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error _ssl.c:993: The handshake operation timed out> |
| 2026-11-16 12:10:41 CST | RECLAIM_PENDING_SET | 0.05880 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05880) but 4h close 0.05899 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-16 16:10:16 CST | RECLAIM_PENDING_SET | 0.05851 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05851) but 4h close 0.05872 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-16 20:07:09 CST | RECLAIM_PENDING_SET | 0.05799 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05799) but 4h close 0.05814 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-17 00:10:16 CST | RECLAIM_PENDING_SET | 0.05741 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05741) but 4h close 0.05766 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-17 04:10:06 CST | RECLAIM_PENDING_SET | 0.05787 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05787) but 4h close 0.05780 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-17 08:10:07 CST | RECLAIM_PENDING_SET | 0.05717 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05717) but 4h close 0.05740 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-17 12:10:07 CST | RECLAIM_PENDING_SET | 0.05734 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05734) but 4h close 0.05755 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-17 16:10:03 CST | API_DELAY_SKIPPED | 0.05734 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-11-17 20:10:13 CST | RECLAIM_PENDING_SET | 0.05769 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05769) but 4h close 0.05782 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-18 00:10:14 CST | RECLAIM_PENDING_SET | 0.05722 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05722) but 4h close 0.05687 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-18 04:10:06 CST | RECLAIM_PENDING_SET | 0.05653 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05653) but 4h close 0.05649 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-18 08:10:08 CST | RECLAIM_PENDING_SET | 0.05826 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05826) but 4h close 0.05835 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-18 12:10:08 CST | RECLAIM_PENDING_SET | 0.05744 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05744) but 4h close 0.05743 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-18 16:10:53 CST | RECLAIM_PENDING_SET | 0.05756 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05756) but 4h close 0.05755 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-18 20:08:43 CST | RECLAIM_PENDING_SET | 0.05722 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05722) but 4h close 0.05728 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-19 00:10:10 CST | RECLAIM_PENDING_SET | 0.05630 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05630) but 4h close 0.05630 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-19 04:10:06 CST | RECLAIM_PENDING_SET | 0.05559 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05559) but 4h close 0.05543 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-19 08:10:07 CST | RECLAIM_PENDING_SET | 0.05569 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05569) but 4h close 0.05610 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-19 12:10:38 CST | RECLAIM_PENDING_SET | 0.05593 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05593) but 4h close 0.05587 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-19 16:10:08 CST | RECLAIM_PENDING_SET | 0.05579 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05579) but 4h close 0.05600 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-19 20:06:47 CST | RECLAIM_PENDING_SET | 0.05620 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05620) but 4h close 0.05609 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-20 00:10:09 CST | RECLAIM_PENDING_SET | 0.05517 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05517) but 4h close 0.05512 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-20 04:10:07 CST | RECLAIM_PENDING_SET | 0.05462 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05462) but 4h close 0.05484 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-20 08:10:06 CST | RECLAIM_PENDING_SET | 0.05373 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05373) but 4h close 0.05376 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-20 12:10:06 CST | RECLAIM_PENDING_SET | 0.05301 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05301) but 4h close 0.05313 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-20 16:10:08 CST | RECLAIM_PENDING_SET | 0.05387 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05387) but 4h close 0.05393 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-20 20:06:27 CST | RECLAIM_PENDING_SET | 0.05332 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05332) but 4h close 0.05346 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-21 00:10:08 CST | RECLAIM_PENDING_SET | 0.05124 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05124) but 4h close 0.05127 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-22 17:32:10 CST | RECLAIM_PENDING_SET | 0.05102 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05102) but 4h close 0.05064 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-22 20:06:05 CST | RECLAIM_PENDING_SET | 0.05163 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05163) but 4h close 0.05159 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-23 21:07:28 CST | RECLAIM_PENDING_SET | 0.05229 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05229) but 4h close 0.05202 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-24 00:10:03 CST | API_DELAY_SKIPPED | 0.05229 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 04:10:02 CST | API_DELAY_SKIPPED | 0.05229 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 08:10:02 CST | API_DELAY_SKIPPED | 0.05229 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 12:10:02 CST | API_DELAY_SKIPPED | 0.05229 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 16:10:02 CST | API_DELAY_SKIPPED | 0.05229 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-25 00:10:49 CST | RECLAIM_PENDING_SET | 0.05012 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05012) but 4h close 0.05005 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-25 20:10:54 CST | RECLAIM_PENDING_SET | 0.04933 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.04933) but 4h close 0.04951 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-26 00:11:11 CST | RECLAIM_PENDING_SET | 0.04952 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.04952) but 4h close 0.04947 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-26 04:10:42 CST | RECLAIM_PENDING_SET | 0.05162 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05162) but 4h close 0.05162 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-26 08:10:45 CST | RECLAIM_PENDING_SET | 0.05248 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05248) but 4h close 0.05216 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-26 12:10:43 CST | RECLAIM_PENDING_SET | 0.05333 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05333) but 4h close 0.05342 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-26 20:12:45 CST | RECLAIM_PENDING_SET | 0.05390 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05390) but 4h close 0.05392 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-27 00:10:52 CST | RECLAIM_PENDING_SET | 0.05368 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05368) but 4h close 0.05370 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-27 04:10:42 CST | RECLAIM_PENDING_SET | 0.05498 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05498) but 4h close 0.05489 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-27 08:10:07 CST | RECLAIM_PENDING_SET | 0.05399 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05399) but 4h close 0.05399 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-27 12:10:07 CST | RECLAIM_PENDING_SET | 0.05467 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05467) but 4h close 0.05467 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-27 16:10:09 CST | RECLAIM_PENDING_SET | 0.05552 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05552) but 4h close 0.05551 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-27 20:06:23 CST | RECLAIM_PENDING_SET | 0.05563 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05563) but 4h close 0.05568 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-28 00:10:10 CST | RECLAIM_PENDING_SET | 0.05398 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05398) but 4h close 0.05398 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-28 04:10:06 CST | RECLAIM_PENDING_SET | 0.05400 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05400) but 4h close 0.05395 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-28 08:10:06 CST | RECLAIM_PENDING_SET | 0.05397 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05397) but 4h close 0.05399 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-28 12:10:07 CST | RECLAIM_PENDING_SET | 0.05358 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05358) but 4h close 0.05357 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-28 16:10:10 CST | RECLAIM_PENDING_SET | 0.05326 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05326) but 4h close 0.05327 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-28 20:07:03 CST | RECLAIM_PENDING_SET | 0.05311 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05311) but 4h close 0.05299 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-29 00:10:13 CST | RECLAIM_PENDING_SET | 0.05232 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05232) but 4h close 0.05239 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-29 04:10:07 CST | RECLAIM_PENDING_SET | 0.05224 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05224) but 4h close 0.05228 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-29 08:10:06 CST | RECLAIM_PENDING_SET | 0.05223 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05223) but 4h close 0.05231 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-29 12:10:08 CST | RECLAIM_PENDING_SET | 0.05167 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05167) but 4h close 0.05167 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-29 16:10:10 CST | RECLAIM_PENDING_SET | 0.05171 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05171) but 4h close 0.05171 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-29 20:06:14 CST | RECLAIM_PENDING_SET | 0.05139 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05139) but 4h close 0.05138 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-30 00:10:22 CST | RECLAIM_PENDING_SET | 0.05243 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05243) but 4h close 0.05248 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-30 04:10:06 CST | RECLAIM_PENDING_SET | 0.05269 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05269) but 4h close 0.05274 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-30 08:10:08 CST | RECLAIM_PENDING_SET | 0.05218 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05218) but 4h close 0.05216 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-30 12:10:07 CST | RECLAIM_PENDING_SET | 0.05175 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05175) but 4h close 0.05167 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-30 16:10:08 CST | RECLAIM_PENDING_SET | 0.05195 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05195) but 4h close 0.05183 < entry_high 0.09509; waiting for reclaim. |
| 2026-11-30 20:06:12 CST | RECLAIM_PENDING_SET | 0.05140 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05140) but 4h close 0.05150 < entry_high 0.09509; waiting for reclaim. |
| 2026-12-01 00:10:14 CST | RECLAIM_PENDING_SET | 0.05090 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05090) but 4h close 0.05095 < entry_high 0.09509; waiting for reclaim. |
| 2026-12-01 04:10:18 CST | RECLAIM_PENDING_SET | 0.05031 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05031) but 4h close 0.05025 < entry_high 0.09509; waiting for reclaim. |
| 2026-12-01 08:10:11 CST | RECLAIM_PENDING_SET | 0.05181 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05181) but 4h close 0.05190 < entry_high 0.09509; waiting for reclaim. |
| 2026-12-01 12:10:06 CST | RECLAIM_PENDING_SET | 0.05313 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05313) but 4h close 0.05335 < entry_high 0.09509; waiting for reclaim. |
| 2026-12-01 16:10:13 CST | RECLAIM_PENDING_SET | 0.05242 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05242) but 4h close 0.05262 < entry_high 0.09509; waiting for reclaim. |
| 2026-12-01 20:06:55 CST | RECLAIM_PENDING_SET | 0.05278 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05278) but 4h close 0.05276 < entry_high 0.09509; waiting for reclaim. |
| 2026-12-02 00:10:47 CST | RECLAIM_PENDING_SET | 0.05207 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05207) but 4h close 0.05184 < entry_high 0.09509; waiting for reclaim. |
| 2026-12-02 04:10:05 CST | RECLAIM_PENDING_SET | 0.05145 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05145) but 4h close 0.05141 < entry_high 0.09509; waiting for reclaim. |
| 2026-12-02 08:10:05 CST | RECLAIM_PENDING_SET | 0.05132 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05132) but 4h close 0.05118 < entry_high 0.09509; waiting for reclaim. |
| 2026-12-02 12:10:05 CST | RECLAIM_PENDING_SET | 0.05133 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05133) but 4h close 0.05123 < entry_high 0.09509; waiting for reclaim. |
| 2026-12-02 16:10:07 CST | RECLAIM_PENDING_SET | 0.05109 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05109) but 4h close 0.05086 < entry_high 0.09509; waiting for reclaim. |
| 2026-12-02 20:06:08 CST | RECLAIM_PENDING_SET | 0.05116 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05116) but 4h close 0.05106 < entry_high 0.09509; waiting for reclaim. |
| 2026-12-03 00:10:10 CST | RECLAIM_PENDING_SET | 0.05021 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05021) but 4h close 0.05033 < entry_high 0.09509; waiting for reclaim. |
| 2026-12-03 12:10:07 CST | RECLAIM_PENDING_SET | 0.05038 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05038) but 4h close 0.05028 < entry_high 0.09509; waiting for reclaim. |
| 2026-12-03 16:10:08 CST | RECLAIM_PENDING_SET | 0.04932 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.04932) but 4h close 0.04900 < entry_high 0.09509; waiting for reclaim. |
| 2026-12-03 20:06:11 CST | RECLAIM_PENDING_SET | 0.04804 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.04804) but 4h close 0.04825 < entry_high 0.09509; waiting for reclaim. |
| 2026-12-04 00:10:14 CST | RECLAIM_PENDING_SET | 0.05226 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.05226) but 4h close 0.05214 < entry_high 0.09509; waiting for reclaim. |

### LTCUSDT `8be03a0ebd7e`

- 当前状态：`WATCHING`
- 来源扫描：`1f452162056b` rank 1

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-09-22 20:07:07 CST | PLAN_CREATED | 60.3600 | n/a | 0.00 | 0.00 | Imported rank 1 from scan 1f452162056b; entry zone 59.488823-60.467083. |
| 2026-09-22 20:07:11 CST | RECLAIM_PENDING_SET | 60.4000 | n/a | 0.00 | 0.00 | Entry zone touched (price=60.4000) but 4h close 60.4000 < entry_high 60.4671; waiting for reclaim. |
| 2026-09-24 00:10:19 CST | RECLAIM_PENDING_SET | 60.1600 | n/a | 0.00 | 0.00 | Entry zone touched (price=60.1600) but 4h close 59.4800 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-09 04:10:03 CST | API_DELAY_SKIPPED | 62.0800 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-10-09 16:10:03 CST | API_DELAY_SKIPPED | 63.8800 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-10-15 00:10:10 CST | RECLAIM_PENDING_SET | 59.2700 | n/a | 0.00 | 0.00 | Entry zone touched (price=59.2700) but 4h close 59.0100 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-15 04:10:06 CST | RECLAIM_PENDING_SET | 59.9700 | n/a | 0.00 | 0.00 | Entry zone touched (price=59.9700) but 4h close 59.8000 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-15 08:10:05 CST | RECLAIM_PENDING_SET | 59.3900 | n/a | 0.00 | 0.00 | Entry zone touched (price=59.3900) but 4h close 59.2800 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-15 12:10:06 CST | RECLAIM_PENDING_SET | 57.9800 | n/a | 0.00 | 0.00 | Entry zone touched (price=57.9800) but 4h close 57.9400 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-15 16:10:07 CST | RECLAIM_PENDING_SET | 58.1600 | n/a | 0.00 | 0.00 | Entry zone touched (price=58.1600) but 4h close 58.3600 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-15 20:06:54 CST | RECLAIM_PENDING_SET | 58.3800 | n/a | 0.00 | 0.00 | Entry zone touched (price=58.3800) but 4h close 58.3900 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-17 00:10:08 CST | RECLAIM_PENDING_SET | 60.0700 | n/a | 0.00 | 0.00 | Entry zone touched (price=60.0700) but 4h close 59.9000 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-18 04:10:06 CST | RECLAIM_PENDING_SET | 59.3900 | n/a | 0.00 | 0.00 | Entry zone touched (price=59.3900) but 4h close 59.3600 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-18 08:10:05 CST | RECLAIM_PENDING_SET | 58.7600 | n/a | 0.00 | 0.00 | Entry zone touched (price=58.7600) but 4h close 58.8400 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-18 12:10:06 CST | RECLAIM_PENDING_SET | 59.1500 | n/a | 0.00 | 0.00 | Entry zone touched (price=59.1500) but 4h close 59.2600 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-18 16:10:16 CST | RECLAIM_PENDING_SET | 59.1100 | n/a | 0.00 | 0.00 | Entry zone touched (price=59.1100) but 4h close 59.0400 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-19 00:10:07 CST | RECLAIM_PENDING_SET | 58.0300 | n/a | 0.00 | 0.00 | Entry zone touched (price=58.0300) but 4h close 58.1300 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-19 04:10:06 CST | RECLAIM_PENDING_SET | 57.0700 | n/a | 0.00 | 0.00 | Entry zone touched (price=57.0700) but 4h close 56.8500 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-19 08:10:04 CST | RECLAIM_PENDING_SET | 59.1800 | n/a | 0.00 | 0.00 | Entry zone touched (price=59.1800) but 4h close 59.1200 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-19 12:10:07 CST | RECLAIM_PENDING_SET | 59.3100 | n/a | 0.00 | 0.00 | Entry zone touched (price=59.3100) but 4h close 59.3400 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-19 16:10:05 CST | RECLAIM_PENDING_SET | 59.6800 | n/a | 0.00 | 0.00 | Entry zone touched (price=59.6800) but 4h close 59.8900 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-19 20:06:04 CST | RECLAIM_PENDING_SET | 59.9800 | n/a | 0.00 | 0.00 | Entry zone touched (price=59.9800) but 4h close 59.7100 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-20 00:10:08 CST | RECLAIM_PENDING_SET | 59.9000 | n/a | 0.00 | 0.00 | Entry zone touched (price=59.9000) but 4h close 59.7800 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-20 16:10:07 CST | RECLAIM_PENDING_SET | 59.2100 | n/a | 0.00 | 0.00 | Entry zone touched (price=59.2100) but 4h close 59.3700 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-20 20:05:44 CST | RECLAIM_PENDING_SET | 58.5800 | n/a | 0.00 | 0.00 | Entry zone touched (price=58.5800) but 4h close 58.5600 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-21 00:10:06 CST | RECLAIM_PENDING_SET | 59.8300 | n/a | 0.00 | 0.00 | Entry zone touched (price=59.8300) but 4h close 59.7600 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-22 16:10:07 CST | RECLAIM_PENDING_SET | 59.6100 | n/a | 0.00 | 0.00 | Entry zone touched (price=59.6100) but 4h close 59.8300 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-22 20:06:26 CST | RECLAIM_PENDING_SET | 59.2700 | n/a | 0.00 | 0.00 | Entry zone touched (price=59.2700) but 4h close 59.4000 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-23 00:10:10 CST | RECLAIM_PENDING_SET | 59.0600 | n/a | 0.00 | 0.00 | Entry zone touched (price=59.0600) but 4h close 58.9500 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-23 04:10:06 CST | RECLAIM_PENDING_SET | 58.5900 | n/a | 0.00 | 0.00 | Entry zone touched (price=58.5900) but 4h close 58.7700 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-23 08:10:05 CST | RECLAIM_PENDING_SET | 58.3900 | n/a | 0.00 | 0.00 | Entry zone touched (price=58.3900) but 4h close 58.8700 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-23 12:10:05 CST | RECLAIM_PENDING_SET | 59.4600 | n/a | 0.00 | 0.00 | Entry zone touched (price=59.4600) but 4h close 59.3700 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-23 16:10:05 CST | RECLAIM_PENDING_SET | 59.4300 | n/a | 0.00 | 0.00 | Entry zone touched (price=59.4300) but 4h close 59.4000 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-23 20:06:32 CST | RECLAIM_PENDING_SET | 58.8300 | n/a | 0.00 | 0.00 | Entry zone touched (price=58.8300) but 4h close 59.0200 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-24 00:10:40 CST | RECLAIM_PENDING_SET | 58.4200 | n/a | 0.00 | 0.00 | Entry zone touched (price=58.4200) but 4h close 58.4700 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-24 04:10:05 CST | RECLAIM_PENDING_SET | 58.2700 | n/a | 0.00 | 0.00 | Entry zone touched (price=58.2700) but 4h close 58.4000 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-24 08:10:10 CST | RECLAIM_PENDING_SET | 57.1300 | n/a | 0.00 | 0.00 | Entry zone touched (price=57.1300) but 4h close 57.2700 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-24 12:10:07 CST | RECLAIM_PENDING_SET | 57.1400 | n/a | 0.00 | 0.00 | Entry zone touched (price=57.1400) but 4h close 57.1700 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-24 16:10:11 CST | RECLAIM_PENDING_SET | 56.6000 | n/a | 0.00 | 0.00 | Entry zone touched (price=56.6000) but 4h close 56.5900 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-24 20:06:30 CST | RECLAIM_PENDING_SET | 56.3000 | n/a | 0.00 | 0.00 | Entry zone touched (price=56.3000) but 4h close 56.3700 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-25 00:10:10 CST | RECLAIM_PENDING_SET | 55.6500 | n/a | 0.00 | 0.00 | Entry zone touched (price=55.6500) but 4h close 55.7500 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-25 04:10:06 CST | RECLAIM_PENDING_SET | 56.8400 | n/a | 0.00 | 0.00 | Entry zone touched (price=56.8400) but 4h close 56.6600 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-25 08:10:07 CST | RECLAIM_PENDING_SET | 56.9900 | n/a | 0.00 | 0.00 | Entry zone touched (price=56.9900) but 4h close 57.0500 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-25 12:10:06 CST | RECLAIM_PENDING_SET | 56.9800 | n/a | 0.00 | 0.00 | Entry zone touched (price=56.9800) but 4h close 57.0000 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-25 16:10:06 CST | RECLAIM_PENDING_SET | 56.4800 | n/a | 0.00 | 0.00 | Entry zone touched (price=56.4800) but 4h close 56.5000 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-25 20:06:13 CST | RECLAIM_PENDING_SET | 56.3900 | n/a | 0.00 | 0.00 | Entry zone touched (price=56.3900) but 4h close 56.3800 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-26 00:10:17 CST | RECLAIM_PENDING_SET | 57.0200 | n/a | 0.00 | 0.00 | Entry zone touched (price=57.0200) but 4h close 57.0400 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-26 04:10:06 CST | RECLAIM_PENDING_SET | 57.0400 | n/a | 0.00 | 0.00 | Entry zone touched (price=57.0400) but 4h close 57.0800 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-26 08:10:05 CST | RECLAIM_PENDING_SET | 56.9600 | n/a | 0.00 | 0.00 | Entry zone touched (price=56.9600) but 4h close 56.7500 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-26 12:10:10 CST | RECLAIM_PENDING_SET | 56.2800 | n/a | 0.00 | 0.00 | Entry zone touched (price=56.2800) but 4h close 56.2000 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-26 16:10:09 CST | RECLAIM_PENDING_SET | 56.1300 | n/a | 0.00 | 0.00 | Entry zone touched (price=56.1300) but 4h close 56.2600 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-26 20:06:15 CST | RECLAIM_PENDING_SET | 56.7100 | n/a | 0.00 | 0.00 | Entry zone touched (price=56.7100) but 4h close 56.7200 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-27 00:10:07 CST | RECLAIM_PENDING_SET | 56.8400 | n/a | 0.00 | 0.00 | Entry zone touched (price=56.8400) but 4h close 56.9700 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-27 04:10:05 CST | RECLAIM_PENDING_SET | 56.4500 | n/a | 0.00 | 0.00 | Entry zone touched (price=56.4500) but 4h close 56.4100 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-27 08:10:05 CST | RECLAIM_PENDING_SET | 56.8900 | n/a | 0.00 | 0.00 | Entry zone touched (price=56.8900) but 4h close 56.8100 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-27 12:10:05 CST | RECLAIM_PENDING_SET | 56.3400 | n/a | 0.00 | 0.00 | Entry zone touched (price=56.3400) but 4h close 56.4600 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-27 16:10:05 CST | RECLAIM_PENDING_SET | 56.5000 | n/a | 0.00 | 0.00 | Entry zone touched (price=56.5000) but 4h close 56.5300 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-27 20:05:38 CST | RECLAIM_PENDING_SET | 56.0500 | n/a | 0.00 | 0.00 | Entry zone touched (price=56.0500) but 4h close 56.2100 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-28 00:10:09 CST | RECLAIM_PENDING_SET | 56.6800 | n/a | 0.00 | 0.00 | Entry zone touched (price=56.6800) but 4h close 56.6800 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-28 04:10:05 CST | RECLAIM_PENDING_SET | 56.6900 | n/a | 0.00 | 0.00 | Entry zone touched (price=56.6900) but 4h close 56.7800 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-28 08:10:05 CST | RECLAIM_PENDING_SET | 57.1600 | n/a | 0.00 | 0.00 | Entry zone touched (price=57.1600) but 4h close 57.2100 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-28 12:10:05 CST | RECLAIM_PENDING_SET | 57.5000 | n/a | 0.00 | 0.00 | Entry zone touched (price=57.5000) but 4h close 57.5500 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-28 16:10:05 CST | RECLAIM_PENDING_SET | 57.7300 | n/a | 0.00 | 0.00 | Entry zone touched (price=57.7300) but 4h close 57.7000 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-28 20:05:57 CST | RECLAIM_PENDING_SET | 57.6100 | n/a | 0.00 | 0.00 | Entry zone touched (price=57.6100) but 4h close 57.8300 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-29 00:10:08 CST | RECLAIM_PENDING_SET | 58.4100 | n/a | 0.00 | 0.00 | Entry zone touched (price=58.4100) but 4h close 58.4200 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-29 04:10:05 CST | RECLAIM_PENDING_SET | 59.7500 | n/a | 0.00 | 0.00 | Entry zone touched (price=59.7500) but 4h close 59.5300 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-29 08:10:05 CST | RECLAIM_PENDING_SET | 59.4200 | n/a | 0.00 | 0.00 | Entry zone touched (price=59.4200) but 4h close 59.2500 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-29 12:10:07 CST | RECLAIM_PENDING_SET | 57.0700 | n/a | 0.00 | 0.00 | Entry zone touched (price=57.0700) but 4h close 57.2500 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-29 16:10:07 CST | RECLAIM_PENDING_SET | 57.0200 | n/a | 0.00 | 0.00 | Entry zone touched (price=57.0200) but 4h close 57.0800 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-29 20:06:12 CST | RECLAIM_PENDING_SET | 57.8800 | n/a | 0.00 | 0.00 | Entry zone touched (price=57.8800) but 4h close 58.0200 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-30 00:10:07 CST | RECLAIM_PENDING_SET | 58.7500 | n/a | 0.00 | 0.00 | Entry zone touched (price=58.7500) but 4h close 58.6500 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-30 04:10:06 CST | RECLAIM_PENDING_SET | 57.1800 | n/a | 0.00 | 0.00 | Entry zone touched (price=57.1800) but 4h close 58.0300 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-30 08:10:06 CST | RECLAIM_PENDING_SET | 54.8000 | n/a | 0.00 | 0.00 | Entry zone touched (price=54.8000) but 4h close 54.9600 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-30 12:10:07 CST | RECLAIM_PENDING_SET | 55.8100 | n/a | 0.00 | 0.00 | Entry zone touched (price=55.8100) but 4h close 56.2800 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-30 16:10:09 CST | RECLAIM_PENDING_SET | 55.7900 | n/a | 0.00 | 0.00 | Entry zone touched (price=55.7900) but 4h close 56.0000 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-30 20:06:24 CST | RECLAIM_PENDING_SET | 55.0800 | n/a | 0.00 | 0.00 | Entry zone touched (price=55.0800) but 4h close 55.1500 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-31 00:10:08 CST | RECLAIM_PENDING_SET | 55.7900 | n/a | 0.00 | 0.00 | Entry zone touched (price=55.7900) but 4h close 55.7700 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-31 04:10:06 CST | RECLAIM_PENDING_SET | 55.3300 | n/a | 0.00 | 0.00 | Entry zone touched (price=55.3300) but 4h close 55.4300 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-31 08:10:06 CST | RECLAIM_PENDING_SET | 55.8000 | n/a | 0.00 | 0.00 | Entry zone touched (price=55.8000) but 4h close 56.0200 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-31 12:10:08 CST | RECLAIM_PENDING_SET | 55.3400 | n/a | 0.00 | 0.00 | Entry zone touched (price=55.3400) but 4h close 55.3700 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-31 16:10:08 CST | RECLAIM_PENDING_SET | 54.7900 | n/a | 0.00 | 0.00 | Entry zone touched (price=54.7900) but 4h close 54.8800 < entry_high 60.4671; waiting for reclaim. |
| 2026-10-31 20:06:01 CST | RECLAIM_PENDING_SET | 54.8600 | n/a | 0.00 | 0.00 | Entry zone touched (price=54.8600) but 4h close 54.8900 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-01 00:10:16 CST | RECLAIM_PENDING_SET | 55.5200 | n/a | 0.00 | 0.00 | Entry zone touched (price=55.5200) but 4h close 55.4900 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-01 04:10:21 CST | RECLAIM_PENDING_SET | 55.9300 | n/a | 0.00 | 0.00 | Entry zone touched (price=55.9300) but 4h close 55.8300 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-01 08:10:06 CST | RECLAIM_PENDING_SET | 55.7300 | n/a | 0.00 | 0.00 | Entry zone touched (price=55.7300) but 4h close 55.7800 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-01 12:10:07 CST | RECLAIM_PENDING_SET | 55.7500 | n/a | 0.00 | 0.00 | Entry zone touched (price=55.7500) but 4h close 55.9700 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-01 16:10:12 CST | RECLAIM_PENDING_SET | 56.1700 | n/a | 0.00 | 0.00 | Entry zone touched (price=56.1700) but 4h close 56.3000 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-01 20:06:13 CST | RECLAIM_PENDING_SET | 55.9800 | n/a | 0.00 | 0.00 | Entry zone touched (price=55.9800) but 4h close 56.0400 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-02 00:10:37 CST | RECLAIM_PENDING_SET | 55.6700 | n/a | 0.00 | 0.00 | Entry zone touched (price=55.6700) but 4h close 55.6800 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-02 04:10:05 CST | RECLAIM_PENDING_SET | 55.2100 | n/a | 0.00 | 0.00 | Entry zone touched (price=55.2100) but 4h close 55.2000 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-02 08:10:05 CST | RECLAIM_PENDING_SET | 55.6400 | n/a | 0.00 | 0.00 | Entry zone touched (price=55.6400) but 4h close 55.6300 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-02 12:10:05 CST | RECLAIM_PENDING_SET | 55.9300 | n/a | 0.00 | 0.00 | Entry zone touched (price=55.9300) but 4h close 56.0700 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-02 16:10:11 CST | RECLAIM_PENDING_SET | 55.1000 | n/a | 0.00 | 0.00 | Entry zone touched (price=55.1000) but 4h close 55.0500 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-02 20:06:28 CST | RECLAIM_PENDING_SET | 54.9900 | n/a | 0.00 | 0.00 | Entry zone touched (price=54.9900) but 4h close 54.8800 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-03 00:10:12 CST | RECLAIM_PENDING_SET | 54.5600 | n/a | 0.00 | 0.00 | Entry zone touched (price=54.5600) but 4h close 54.6100 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-03 04:10:10 CST | RECLAIM_PENDING_SET | 54.0000 | n/a | 0.00 | 0.00 | Entry zone touched (price=54.0000) but 4h close 53.9700 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-03 08:10:05 CST | RECLAIM_PENDING_SET | 53.8600 | n/a | 0.00 | 0.00 | Entry zone touched (price=53.8600) but 4h close 53.7200 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-03 12:10:06 CST | RECLAIM_PENDING_SET | 53.8500 | n/a | 0.00 | 0.00 | Entry zone touched (price=53.8500) but 4h close 53.9200 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-03 16:10:08 CST | RECLAIM_PENDING_SET | 53.7400 | n/a | 0.00 | 0.00 | Entry zone touched (price=53.7400) but 4h close 53.8600 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-03 20:06:16 CST | RECLAIM_PENDING_SET | 54.2900 | n/a | 0.00 | 0.00 | Entry zone touched (price=54.2900) but 4h close 54.3400 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-04 00:10:07 CST | RECLAIM_PENDING_SET | 54.2400 | n/a | 0.00 | 0.00 | Entry zone touched (price=54.2400) but 4h close 54.3500 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-04 04:10:05 CST | RECLAIM_PENDING_SET | 54.2400 | n/a | 0.00 | 0.00 | Entry zone touched (price=54.2400) but 4h close 54.1700 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-04 08:10:05 CST | RECLAIM_PENDING_SET | 54.2700 | n/a | 0.00 | 0.00 | Entry zone touched (price=54.2700) but 4h close 54.3000 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-04 12:10:12 CST | RECLAIM_PENDING_SET | 53.1800 | n/a | 0.00 | 0.00 | Entry zone touched (price=53.1800) but 4h close 53.0100 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-04 16:10:07 CST | RECLAIM_PENDING_SET | 54.7500 | n/a | 0.00 | 0.00 | Entry zone touched (price=54.7500) but 4h close 54.6300 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-04 20:06:25 CST | RECLAIM_PENDING_SET | 54.7600 | n/a | 0.00 | 0.00 | Entry zone touched (price=54.7600) but 4h close 54.7900 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-05 00:10:18 CST | RECLAIM_PENDING_SET | 56.5500 | n/a | 0.00 | 0.00 | Entry zone touched (price=56.5500) but 4h close 56.3000 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-05 04:10:05 CST | RECLAIM_PENDING_SET | 55.7800 | n/a | 0.00 | 0.00 | Entry zone touched (price=55.7800) but 4h close 55.5800 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-05 08:10:05 CST | RECLAIM_PENDING_SET | 56.1700 | n/a | 0.00 | 0.00 | Entry zone touched (price=56.1700) but 4h close 56.2800 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-05 12:10:07 CST | RECLAIM_PENDING_SET | 56.0100 | n/a | 0.00 | 0.00 | Entry zone touched (price=56.0100) but 4h close 56.1500 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-05 16:10:06 CST | RECLAIM_PENDING_SET | 55.9300 | n/a | 0.00 | 0.00 | Entry zone touched (price=55.9300) but 4h close 55.8700 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-05 20:06:46 CST | RECLAIM_PENDING_SET | 55.5600 | n/a | 0.00 | 0.00 | Entry zone touched (price=55.5600) but 4h close 55.7700 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-06 00:10:12 CST | RECLAIM_PENDING_SET | 52.0400 | n/a | 0.00 | 0.00 | Entry zone touched (price=52.0400) but 4h close 51.8100 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-06 04:10:12 CST | RECLAIM_PENDING_SET | 52.5400 | n/a | 0.00 | 0.00 | Entry zone touched (price=52.5400) but 4h close 52.6400 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-06 08:10:05 CST | RECLAIM_PENDING_SET | 51.7900 | n/a | 0.00 | 0.00 | Entry zone touched (price=51.7900) but 4h close 51.6300 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-06 12:10:10 CST | RECLAIM_PENDING_SET | 52.4200 | n/a | 0.00 | 0.00 | Entry zone touched (price=52.4200) but 4h close 52.5300 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-06 16:10:11 CST | RECLAIM_PENDING_SET | 52.2800 | n/a | 0.00 | 0.00 | Entry zone touched (price=52.2800) but 4h close 52.2700 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-06 20:08:13 CST | RECLAIM_PENDING_SET | 53.1000 | n/a | 0.00 | 0.00 | Entry zone touched (price=53.1000) but 4h close 53.0400 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-07 00:10:08 CST | RECLAIM_PENDING_SET | 52.8500 | n/a | 0.00 | 0.00 | Entry zone touched (price=52.8500) but 4h close 53.0600 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-07 04:10:05 CST | RECLAIM_PENDING_SET | 52.9000 | n/a | 0.00 | 0.00 | Entry zone touched (price=52.9000) but 4h close 52.7800 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-07 08:10:05 CST | RECLAIM_PENDING_SET | 52.5800 | n/a | 0.00 | 0.00 | Entry zone touched (price=52.5800) but 4h close 52.6000 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-07 12:10:10 CST | RECLAIM_PENDING_SET | 52.3300 | n/a | 0.00 | 0.00 | Entry zone touched (price=52.3300) but 4h close 52.3200 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-07 16:10:08 CST | RECLAIM_PENDING_SET | 52.3900 | n/a | 0.00 | 0.00 | Entry zone touched (price=52.3900) but 4h close 52.3900 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-07 20:05:48 CST | RECLAIM_PENDING_SET | 52.2100 | n/a | 0.00 | 0.00 | Entry zone touched (price=52.2100) but 4h close 52.2800 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-08 00:10:06 CST | RECLAIM_PENDING_SET | 51.9000 | n/a | 0.00 | 0.00 | Entry zone touched (price=51.9000) but 4h close 51.8500 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-08 04:10:05 CST | RECLAIM_PENDING_SET | 52.1300 | n/a | 0.00 | 0.00 | Entry zone touched (price=52.1300) but 4h close 52.2000 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-08 08:10:05 CST | RECLAIM_PENDING_SET | 52.1100 | n/a | 0.00 | 0.00 | Entry zone touched (price=52.1100) but 4h close 52.1800 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-08 12:10:07 CST | RECLAIM_PENDING_SET | 52.2700 | n/a | 0.00 | 0.00 | Entry zone touched (price=52.2700) but 4h close 52.1900 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-08 16:10:06 CST | RECLAIM_PENDING_SET | 52.0600 | n/a | 0.00 | 0.00 | Entry zone touched (price=52.0600) but 4h close 52.1500 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-08 20:05:31 CST | RECLAIM_PENDING_SET | 52.0700 | n/a | 0.00 | 0.00 | Entry zone touched (price=52.0700) but 4h close 52.0500 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-09 00:10:07 CST | RECLAIM_PENDING_SET | 51.7700 | n/a | 0.00 | 0.00 | Entry zone touched (price=51.7700) but 4h close 51.8400 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-09 04:10:23 CST | RECLAIM_PENDING_SET | 51.5100 | n/a | 0.00 | 0.00 | Entry zone touched (price=51.5100) but 4h close 51.6200 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-09 08:10:05 CST | RECLAIM_PENDING_SET | 50.2800 | n/a | 0.00 | 0.00 | Entry zone touched (price=50.2800) but 4h close 50.1100 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-09 12:10:06 CST | RECLAIM_PENDING_SET | 51.0700 | n/a | 0.00 | 0.00 | Entry zone touched (price=51.0700) but 4h close 51.0000 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-09 16:10:08 CST | RECLAIM_PENDING_SET | 49.9500 | n/a | 0.00 | 0.00 | Entry zone touched (price=49.9500) but 4h close 49.9000 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-09 20:06:14 CST | RECLAIM_PENDING_SET | 51.0100 | n/a | 0.00 | 0.00 | Entry zone touched (price=51.0100) but 4h close 50.7600 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-10 00:10:08 CST | RECLAIM_PENDING_SET | 52.0200 | n/a | 0.00 | 0.00 | Entry zone touched (price=52.0200) but 4h close 52.2300 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-10 04:10:08 CST | RECLAIM_PENDING_SET | 51.6400 | n/a | 0.00 | 0.00 | Entry zone touched (price=51.6400) but 4h close 51.5800 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-10 08:10:05 CST | RECLAIM_PENDING_SET | 51.4900 | n/a | 0.00 | 0.00 | Entry zone touched (price=51.4900) but 4h close 51.4200 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-10 12:10:06 CST | RECLAIM_PENDING_SET | 51.1900 | n/a | 0.00 | 0.00 | Entry zone touched (price=51.1900) but 4h close 51.0400 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-10 16:10:06 CST | RECLAIM_PENDING_SET | 51.5400 | n/a | 0.00 | 0.00 | Entry zone touched (price=51.5400) but 4h close 51.4700 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-10 20:06:45 CST | RECLAIM_PENDING_SET | 51.2400 | n/a | 0.00 | 0.00 | Entry zone touched (price=51.2400) but 4h close 51.3200 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-11 00:10:09 CST | RECLAIM_PENDING_SET | 50.2100 | n/a | 0.00 | 0.00 | Entry zone touched (price=50.2100) but 4h close 50.1800 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-11 04:10:11 CST | RECLAIM_PENDING_SET | 50.2100 | n/a | 0.00 | 0.00 | Entry zone touched (price=50.2100) but 4h close 50.3100 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-11 08:10:05 CST | RECLAIM_PENDING_SET | 50.9100 | n/a | 0.00 | 0.00 | Entry zone touched (price=50.9100) but 4h close 50.7300 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-11 12:10:06 CST | RECLAIM_PENDING_SET | 51.2000 | n/a | 0.00 | 0.00 | Entry zone touched (price=51.2000) but 4h close 51.1700 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-11 16:10:07 CST | RECLAIM_PENDING_SET | 50.7800 | n/a | 0.00 | 0.00 | Entry zone touched (price=50.7800) but 4h close 50.8000 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-11 20:06:29 CST | RECLAIM_PENDING_SET | 50.9200 | n/a | 0.00 | 0.00 | Entry zone touched (price=50.9200) but 4h close 51.0300 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-12 00:10:09 CST | RECLAIM_PENDING_SET | 51.3400 | n/a | 0.00 | 0.00 | Entry zone touched (price=51.3400) but 4h close 51.3600 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-12 04:10:05 CST | RECLAIM_PENDING_SET | 51.0600 | n/a | 0.00 | 0.00 | Entry zone touched (price=51.0600) but 4h close 50.9800 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-12 08:10:14 CST | RECLAIM_PENDING_SET | 50.0800 | n/a | 0.00 | 0.00 | Entry zone touched (price=50.0800) but 4h close 50.2300 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-12 12:10:06 CST | RECLAIM_PENDING_SET | 50.0700 | n/a | 0.00 | 0.00 | Entry zone touched (price=50.0700) but 4h close 50.0900 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-12 16:10:09 CST | RECLAIM_PENDING_SET | 49.7200 | n/a | 0.00 | 0.00 | Entry zone touched (price=49.7200) but 4h close 49.6900 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-12 20:06:07 CST | RECLAIM_PENDING_SET | 49.1400 | n/a | 0.00 | 0.00 | Entry zone touched (price=49.1400) but 4h close 49.1500 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-13 00:10:17 CST | RECLAIM_PENDING_SET | 49.3700 | n/a | 0.00 | 0.00 | Entry zone touched (price=49.3700) but 4h close 49.0900 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-13 04:10:35 CST | RECLAIM_PENDING_SET | 50.0000 | n/a | 0.00 | 0.00 | Entry zone touched (price=50.0000) but 4h close 50.0400 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-13 08:10:06 CST | RECLAIM_PENDING_SET | 50.1200 | n/a | 0.00 | 0.00 | Entry zone touched (price=50.1200) but 4h close 50.0400 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-13 12:10:16 CST | RECLAIM_PENDING_SET | 48.0800 | n/a | 0.00 | 0.00 | Entry zone touched (price=48.0800) but 4h close 48.1100 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-13 16:10:11 CST | RECLAIM_PENDING_SET | 49.0400 | n/a | 0.00 | 0.00 | Entry zone touched (price=49.0400) but 4h close 48.9300 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-13 20:07:13 CST | RECLAIM_PENDING_SET | 49.1800 | n/a | 0.00 | 0.00 | Entry zone touched (price=49.1800) but 4h close 49.1900 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-14 00:10:14 CST | RECLAIM_PENDING_SET | 49.4000 | n/a | 0.00 | 0.00 | Entry zone touched (price=49.4000) but 4h close 49.3100 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-14 04:10:05 CST | RECLAIM_PENDING_SET | 49.9400 | n/a | 0.00 | 0.00 | Entry zone touched (price=49.9400) but 4h close 49.9400 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-14 08:10:05 CST | RECLAIM_PENDING_SET | 49.5800 | n/a | 0.00 | 0.00 | Entry zone touched (price=49.5800) but 4h close 49.3800 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-14 12:10:10 CST | RECLAIM_PENDING_SET | 48.3400 | n/a | 0.00 | 0.00 | Entry zone touched (price=48.3400) but 4h close 48.4300 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-14 16:10:08 CST | RECLAIM_PENDING_SET | 48.3200 | n/a | 0.00 | 0.00 | Entry zone touched (price=48.3200) but 4h close 48.2500 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-14 20:06:41 CST | RECLAIM_PENDING_SET | 48.4100 | n/a | 0.00 | 0.00 | Entry zone touched (price=48.4100) but 4h close 48.4400 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-15 00:10:47 CST | RECLAIM_PENDING_SET | 45.6400 | n/a | 0.00 | 0.00 | Entry zone touched (price=45.6400) but 4h close 46.1100 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-15 04:10:06 CST | RECLAIM_PENDING_SET | 45.4900 | n/a | 0.00 | 0.00 | Entry zone touched (price=45.4900) but 4h close 45.5200 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-15 08:10:06 CST | RECLAIM_PENDING_SET | 44.3900 | n/a | 0.00 | 0.00 | Entry zone touched (price=44.3900) but 4h close 44.5100 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-15 12:10:05 CST | RECLAIM_PENDING_SET | 44.5600 | n/a | 0.00 | 0.00 | Entry zone touched (price=44.5600) but 4h close 44.9200 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-15 16:10:07 CST | RECLAIM_PENDING_SET | 44.7900 | n/a | 0.00 | 0.00 | Entry zone touched (price=44.7900) but 4h close 44.7400 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-15 20:07:07 CST | RECLAIM_PENDING_SET | 45.2600 | n/a | 0.00 | 0.00 | Entry zone touched (price=45.2600) but 4h close 45.4100 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-16 00:10:08 CST | RECLAIM_PENDING_SET | 44.8400 | n/a | 0.00 | 0.00 | Entry zone touched (price=44.8400) but 4h close 44.7900 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-16 04:11:23 CST | RECLAIM_PENDING_SET | 45.1900 | n/a | 0.00 | 0.00 | Entry zone touched (price=45.1900) but 4h close 45.3800 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-16 08:10:03 CST | API_DELAY_SKIPPED | 45.1900 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error _ssl.c:993: The handshake operation timed out> |
| 2026-11-16 12:10:40 CST | RECLAIM_PENDING_SET | 44.7000 | n/a | 0.00 | 0.00 | Entry zone touched (price=44.7000) but 4h close 44.9200 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-16 16:10:14 CST | RECLAIM_PENDING_SET | 44.7100 | n/a | 0.00 | 0.00 | Entry zone touched (price=44.7100) but 4h close 44.8900 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-16 20:07:08 CST | RECLAIM_PENDING_SET | 44.3900 | n/a | 0.00 | 0.00 | Entry zone touched (price=44.3900) but 4h close 44.4900 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-17 00:10:13 CST | RECLAIM_PENDING_SET | 44.3900 | n/a | 0.00 | 0.00 | Entry zone touched (price=44.3900) but 4h close 44.4200 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-17 04:10:05 CST | RECLAIM_PENDING_SET | 45.1600 | n/a | 0.00 | 0.00 | Entry zone touched (price=45.1600) but 4h close 45.1400 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-17 08:10:06 CST | RECLAIM_PENDING_SET | 44.5100 | n/a | 0.00 | 0.00 | Entry zone touched (price=44.5100) but 4h close 44.5000 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-17 12:10:05 CST | RECLAIM_PENDING_SET | 44.8800 | n/a | 0.00 | 0.00 | Entry zone touched (price=44.8800) but 4h close 44.9800 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-17 16:10:03 CST | API_DELAY_SKIPPED | 44.8800 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-11-17 20:10:08 CST | RECLAIM_PENDING_SET | 45.0000 | n/a | 0.00 | 0.00 | Entry zone touched (price=45.0000) but 4h close 45.0900 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-18 00:10:10 CST | RECLAIM_PENDING_SET | 44.6200 | n/a | 0.00 | 0.00 | Entry zone touched (price=44.6200) but 4h close 44.3600 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-18 04:10:05 CST | RECLAIM_PENDING_SET | 44.4100 | n/a | 0.00 | 0.00 | Entry zone touched (price=44.4100) but 4h close 44.4800 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-18 08:10:06 CST | RECLAIM_PENDING_SET | 45.3200 | n/a | 0.00 | 0.00 | Entry zone touched (price=45.3200) but 4h close 45.3800 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-18 12:10:07 CST | RECLAIM_PENDING_SET | 44.6400 | n/a | 0.00 | 0.00 | Entry zone touched (price=44.6400) but 4h close 44.7100 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-18 16:10:49 CST | RECLAIM_PENDING_SET | 44.7300 | n/a | 0.00 | 0.00 | Entry zone touched (price=44.7300) but 4h close 44.8300 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-18 20:08:40 CST | RECLAIM_PENDING_SET | 44.1100 | n/a | 0.00 | 0.00 | Entry zone touched (price=44.1100) but 4h close 44.2000 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-19 00:10:09 CST | RECLAIM_PENDING_SET | 43.7300 | n/a | 0.00 | 0.00 | Entry zone touched (price=43.7300) but 4h close 43.7500 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-19 04:10:05 CST | RECLAIM_PENDING_SET | 43.7900 | n/a | 0.00 | 0.00 | Entry zone touched (price=43.7900) but 4h close 43.7100 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-19 08:10:06 CST | RECLAIM_PENDING_SET | 43.9300 | n/a | 0.00 | 0.00 | Entry zone touched (price=43.9300) but 4h close 44.0600 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-19 12:10:37 CST | RECLAIM_PENDING_SET | 44.4600 | n/a | 0.00 | 0.00 | Entry zone touched (price=44.4600) but 4h close 44.4500 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-19 16:10:07 CST | RECLAIM_PENDING_SET | 44.5900 | n/a | 0.00 | 0.00 | Entry zone touched (price=44.5900) but 4h close 44.6700 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-19 20:06:40 CST | RECLAIM_PENDING_SET | 44.5600 | n/a | 0.00 | 0.00 | Entry zone touched (price=44.5600) but 4h close 44.5700 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-20 00:10:07 CST | RECLAIM_PENDING_SET | 43.3600 | n/a | 0.00 | 0.00 | Entry zone touched (price=43.3600) but 4h close 43.3700 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-20 04:10:05 CST | RECLAIM_PENDING_SET | 42.7500 | n/a | 0.00 | 0.00 | Entry zone touched (price=42.7500) but 4h close 42.9400 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-20 08:10:05 CST | RECLAIM_PENDING_SET | 42.2500 | n/a | 0.00 | 0.00 | Entry zone touched (price=42.2500) but 4h close 42.3300 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-20 12:10:05 CST | RECLAIM_PENDING_SET | 41.5800 | n/a | 0.00 | 0.00 | Entry zone touched (price=41.5800) but 4h close 41.8400 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-20 16:10:06 CST | RECLAIM_PENDING_SET | 41.9800 | n/a | 0.00 | 0.00 | Entry zone touched (price=41.9800) but 4h close 41.8600 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-20 20:06:25 CST | RECLAIM_PENDING_SET | 41.2800 | n/a | 0.00 | 0.00 | Entry zone touched (price=41.2800) but 4h close 41.3700 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-21 00:10:06 CST | RECLAIM_PENDING_SET | 40.0000 | n/a | 0.00 | 0.00 | Entry zone touched (price=40.0000) but 4h close 39.9400 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-22 17:32:08 CST | RECLAIM_PENDING_SET | 39.3800 | n/a | 0.00 | 0.00 | Entry zone touched (price=39.3800) but 4h close 39.0600 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-22 20:06:01 CST | RECLAIM_PENDING_SET | 39.8900 | n/a | 0.00 | 0.00 | Entry zone touched (price=39.8900) but 4h close 39.8700 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-23 21:07:26 CST | RECLAIM_PENDING_SET | 40.8600 | n/a | 0.00 | 0.00 | Entry zone touched (price=40.8600) but 4h close 40.9200 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-24 00:10:03 CST | API_DELAY_SKIPPED | 40.8600 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 04:10:02 CST | API_DELAY_SKIPPED | 40.8600 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 08:10:02 CST | API_DELAY_SKIPPED | 40.8600 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 12:10:02 CST | API_DELAY_SKIPPED | 40.8600 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 16:10:02 CST | API_DELAY_SKIPPED | 40.8600 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-25 00:10:28 CST | RECLAIM_PENDING_SET | 40.2000 | n/a | 0.00 | 0.00 | Entry zone touched (price=40.2000) but 4h close 40.1100 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-25 20:10:37 CST | RECLAIM_PENDING_SET | 40.1500 | n/a | 0.00 | 0.00 | Entry zone touched (price=40.1500) but 4h close 40.1400 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-26 00:10:34 CST | RECLAIM_PENDING_SET | 40.3100 | n/a | 0.00 | 0.00 | Entry zone touched (price=40.3100) but 4h close 40.3400 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-26 04:10:25 CST | RECLAIM_PENDING_SET | 42.3800 | n/a | 0.00 | 0.00 | Entry zone touched (price=42.3800) but 4h close 42.3700 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-26 08:10:25 CST | RECLAIM_PENDING_SET | 43.0100 | n/a | 0.00 | 0.00 | Entry zone touched (price=43.0100) but 4h close 42.7900 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-26 12:10:27 CST | RECLAIM_PENDING_SET | 43.9200 | n/a | 0.00 | 0.00 | Entry zone touched (price=43.9200) but 4h close 43.8000 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-26 20:12:28 CST | RECLAIM_PENDING_SET | 43.5400 | n/a | 0.00 | 0.00 | Entry zone touched (price=43.5400) but 4h close 43.5600 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-27 00:10:34 CST | RECLAIM_PENDING_SET | 43.4600 | n/a | 0.00 | 0.00 | Entry zone touched (price=43.4600) but 4h close 43.4500 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-27 04:10:26 CST | RECLAIM_PENDING_SET | 43.6300 | n/a | 0.00 | 0.00 | Entry zone touched (price=43.6300) but 4h close 43.6100 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-27 08:10:05 CST | RECLAIM_PENDING_SET | 43.8000 | n/a | 0.00 | 0.00 | Entry zone touched (price=43.8000) but 4h close 43.8000 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-27 12:10:05 CST | RECLAIM_PENDING_SET | 44.4400 | n/a | 0.00 | 0.00 | Entry zone touched (price=44.4400) but 4h close 44.4600 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-27 16:10:07 CST | RECLAIM_PENDING_SET | 44.5000 | n/a | 0.00 | 0.00 | Entry zone touched (price=44.5000) but 4h close 44.5800 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-27 20:06:21 CST | RECLAIM_PENDING_SET | 44.5900 | n/a | 0.00 | 0.00 | Entry zone touched (price=44.5900) but 4h close 44.6300 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-28 00:10:08 CST | RECLAIM_PENDING_SET | 43.7700 | n/a | 0.00 | 0.00 | Entry zone touched (price=43.7700) but 4h close 43.7000 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-28 04:10:05 CST | RECLAIM_PENDING_SET | 44.0500 | n/a | 0.00 | 0.00 | Entry zone touched (price=44.0500) but 4h close 44.0400 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-28 08:10:05 CST | RECLAIM_PENDING_SET | 45.0700 | n/a | 0.00 | 0.00 | Entry zone touched (price=45.0700) but 4h close 45.2000 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-28 12:10:06 CST | RECLAIM_PENDING_SET | 44.6200 | n/a | 0.00 | 0.00 | Entry zone touched (price=44.6200) but 4h close 44.6600 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-28 16:10:07 CST | RECLAIM_PENDING_SET | 44.1600 | n/a | 0.00 | 0.00 | Entry zone touched (price=44.1600) but 4h close 44.1600 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-28 20:07:01 CST | RECLAIM_PENDING_SET | 44.0500 | n/a | 0.00 | 0.00 | Entry zone touched (price=44.0500) but 4h close 44.0900 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-29 00:10:10 CST | RECLAIM_PENDING_SET | 43.9900 | n/a | 0.00 | 0.00 | Entry zone touched (price=43.9900) but 4h close 44.0700 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-29 04:10:06 CST | RECLAIM_PENDING_SET | 43.8000 | n/a | 0.00 | 0.00 | Entry zone touched (price=43.8000) but 4h close 43.8000 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-29 08:10:05 CST | RECLAIM_PENDING_SET | 43.8000 | n/a | 0.00 | 0.00 | Entry zone touched (price=43.8000) but 4h close 43.8200 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-29 12:10:06 CST | RECLAIM_PENDING_SET | 43.7000 | n/a | 0.00 | 0.00 | Entry zone touched (price=43.7000) but 4h close 43.6800 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-29 16:10:08 CST | RECLAIM_PENDING_SET | 43.4400 | n/a | 0.00 | 0.00 | Entry zone touched (price=43.4400) but 4h close 43.4400 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-29 20:06:12 CST | RECLAIM_PENDING_SET | 42.9400 | n/a | 0.00 | 0.00 | Entry zone touched (price=42.9400) but 4h close 42.9600 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-30 00:10:13 CST | RECLAIM_PENDING_SET | 44.2000 | n/a | 0.00 | 0.00 | Entry zone touched (price=44.2000) but 4h close 44.2600 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-30 04:10:05 CST | RECLAIM_PENDING_SET | 44.1400 | n/a | 0.00 | 0.00 | Entry zone touched (price=44.1400) but 4h close 43.9300 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-30 08:10:05 CST | RECLAIM_PENDING_SET | 43.6700 | n/a | 0.00 | 0.00 | Entry zone touched (price=43.6700) but 4h close 43.6600 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-30 12:10:06 CST | RECLAIM_PENDING_SET | 43.5000 | n/a | 0.00 | 0.00 | Entry zone touched (price=43.5000) but 4h close 43.6200 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-30 16:10:07 CST | RECLAIM_PENDING_SET | 43.5700 | n/a | 0.00 | 0.00 | Entry zone touched (price=43.5700) but 4h close 43.6100 < entry_high 60.4671; waiting for reclaim. |
| 2026-11-30 20:06:10 CST | RECLAIM_PENDING_SET | 43.0800 | n/a | 0.00 | 0.00 | Entry zone touched (price=43.0800) but 4h close 43.1400 < entry_high 60.4671; waiting for reclaim. |
| 2026-12-01 00:10:12 CST | RECLAIM_PENDING_SET | 43.0000 | n/a | 0.00 | 0.00 | Entry zone touched (price=43.0000) but 4h close 42.9500 < entry_high 60.4671; waiting for reclaim. |
| 2026-12-01 04:10:10 CST | RECLAIM_PENDING_SET | 42.8100 | n/a | 0.00 | 0.00 | Entry zone touched (price=42.8100) but 4h close 42.7400 < entry_high 60.4671; waiting for reclaim. |
| 2026-12-01 08:10:09 CST | RECLAIM_PENDING_SET | 43.7100 | n/a | 0.00 | 0.00 | Entry zone touched (price=43.7100) but 4h close 43.8900 < entry_high 60.4671; waiting for reclaim. |
| 2026-12-01 12:10:05 CST | RECLAIM_PENDING_SET | 44.1500 | n/a | 0.00 | 0.00 | Entry zone touched (price=44.1500) but 4h close 44.2900 < entry_high 60.4671; waiting for reclaim. |
| 2026-12-01 16:10:11 CST | RECLAIM_PENDING_SET | 43.3200 | n/a | 0.00 | 0.00 | Entry zone touched (price=43.3200) but 4h close 43.4300 < entry_high 60.4671; waiting for reclaim. |
| 2026-12-01 20:06:53 CST | RECLAIM_PENDING_SET | 43.7400 | n/a | 0.00 | 0.00 | Entry zone touched (price=43.7400) but 4h close 43.7300 < entry_high 60.4671; waiting for reclaim. |
| 2026-12-02 00:10:45 CST | RECLAIM_PENDING_SET | 43.6100 | n/a | 0.00 | 0.00 | Entry zone touched (price=43.6100) but 4h close 43.4700 < entry_high 60.4671; waiting for reclaim. |
| 2026-12-02 04:10:04 CST | RECLAIM_PENDING_SET | 43.1600 | n/a | 0.00 | 0.00 | Entry zone touched (price=43.1600) but 4h close 43.1800 < entry_high 60.4671; waiting for reclaim. |
| 2026-12-02 08:10:04 CST | RECLAIM_PENDING_SET | 42.9400 | n/a | 0.00 | 0.00 | Entry zone touched (price=42.9400) but 4h close 42.8500 < entry_high 60.4671; waiting for reclaim. |
| 2026-12-02 12:10:04 CST | RECLAIM_PENDING_SET | 43.1500 | n/a | 0.00 | 0.00 | Entry zone touched (price=43.1500) but 4h close 43.1900 < entry_high 60.4671; waiting for reclaim. |
| 2026-12-02 16:10:06 CST | RECLAIM_PENDING_SET | 42.6100 | n/a | 0.00 | 0.00 | Entry zone touched (price=42.6100) but 4h close 42.5100 < entry_high 60.4671; waiting for reclaim. |
| 2026-12-02 20:06:07 CST | RECLAIM_PENDING_SET | 42.4400 | n/a | 0.00 | 0.00 | Entry zone touched (price=42.4400) but 4h close 42.4500 < entry_high 60.4671; waiting for reclaim. |
| 2026-12-03 00:10:08 CST | RECLAIM_PENDING_SET | 42.6000 | n/a | 0.00 | 0.00 | Entry zone touched (price=42.6000) but 4h close 42.5500 < entry_high 60.4671; waiting for reclaim. |
| 2026-12-03 12:10:06 CST | RECLAIM_PENDING_SET | 41.6200 | n/a | 0.00 | 0.00 | Entry zone touched (price=41.6200) but 4h close 41.6200 < entry_high 60.4671; waiting for reclaim. |
| 2026-12-03 16:10:07 CST | RECLAIM_PENDING_SET | 40.5000 | n/a | 0.00 | 0.00 | Entry zone touched (price=40.5000) but 4h close 40.3700 < entry_high 60.4671; waiting for reclaim. |
| 2026-12-03 20:06:09 CST | RECLAIM_PENDING_SET | 39.2300 | n/a | 0.00 | 0.00 | Entry zone touched (price=39.2300) but 4h close 39.4200 < entry_high 60.4671; waiting for reclaim. |
| 2026-12-04 00:10:13 CST | RECLAIM_PENDING_SET | 40.7500 | n/a | 0.00 | 0.00 | Entry zone touched (price=40.7500) but 4h close 40.6600 < entry_high 60.4671; waiting for reclaim. |

### SUIUSDT `94043786e3ef`

- 当前状态：`STOPPED`
- 来源扫描：`1be61ae78f1e` rank 1

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-09-07 20:06:52 CST | PLAN_CREATED | 0.81050 | n/a | 0.00 | 0.00 | Imported rank 1 from scan 1be61ae78f1e; entry zone 0.79279113-0.80478872. |
| 2026-09-09 00:10:03 CST | API_DELAY_SKIPPED | 0.81330 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 04:10:05 CST | API_DELAY_SKIPPED | 0.81330 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 08:10:03 CST | API_DELAY_SKIPPED | 0.81330 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 12:10:02 CST | API_DELAY_SKIPPED | 0.81330 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 16:10:03 CST | API_DELAY_SKIPPED | 0.81330 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-10 00:10:25 CST | RECLAIM_PENDING_SET | 0.79360 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.79360) but 4h close 0.79450 < entry_high 0.80479; waiting for reclaim. |
| 2026-09-10 04:10:09 CST | RECLAIM_PENDING_SET | 0.78640 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.78640) but 4h close 0.78550 < entry_high 0.80479; waiting for reclaim. |
| 2026-10-09 04:10:03 CST | API_DELAY_SKIPPED | 1.0308 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-10-09 16:10:03 CST | API_DELAY_SKIPPED | 1.0565 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-11-12 20:06:03 CST | RECLAIM_CONFIRMED_ENTERED | 0.80330 | 1,492.26 | 0.00 | 0.00 | Paper entry triggered at 0.8033; quantity 1492.2589. |
| 2026-11-15 00:10:36 CST | STOPPED | 0.73629 | 1,492.26 | -100.00 | 0.00 | Stop loss hit at 0.7362875. |

### ENAUSDT `307336166337`

- 当前状态：`ARCHIVED`
- 来源扫描：`23537861af20` rank 1

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-09-06 20:13:07 CST | PLAN_CREATED | 0.17350 | n/a | 0.00 | 0.00 | Imported rank 1 from scan 23537861af20; entry zone 0.16739584-0.17167171. |
| 2026-09-07 00:10:32 CST | RECLAIM_PENDING_SET | 0.17120 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.17120) but 4h close 0.17150 < entry_high 0.17167; waiting for reclaim. |
| 2026-09-07 16:10:34 CST | RECLAIM_PENDING_SET | 0.17130 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.17130) but 4h close 0.17000 < entry_high 0.17167; waiting for reclaim. |
| 2026-09-07 20:07:01 CST | RECLAIM_PENDING_SET | 0.17010 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.17010) but 4h close 0.16980 < entry_high 0.17167; waiting for reclaim. |
| 2026-09-08 00:13:06 CST | RECLAIM_PENDING_SET | 0.16540 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.16540) but 4h close 0.16410 < entry_high 0.17167; waiting for reclaim. |
| 2026-09-08 04:10:11 CST | RECLAIM_PENDING_SET | 0.16500 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.16500) but 4h close 0.16640 < entry_high 0.17167; waiting for reclaim. |
| 2026-09-08 08:10:07 CST | RECLAIM_PENDING_SET | 0.16410 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.16410) but 4h close 0.16420 < entry_high 0.17167; waiting for reclaim. |
| 2026-09-08 12:10:26 CST | RECLAIM_PENDING_SET | 0.16430 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.16430) but 4h close 0.16420 < entry_high 0.17167; waiting for reclaim. |
| 2026-09-08 16:10:34 CST | RECLAIM_PENDING_SET | 0.16170 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.16170) but 4h close 0.16220 < entry_high 0.17167; waiting for reclaim. |
| 2026-09-09 00:10:03 CST | API_DELAY_SKIPPED | 0.16170 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 04:10:05 CST | API_DELAY_SKIPPED | 0.16170 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 08:10:03 CST | API_DELAY_SKIPPED | 0.16170 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 12:10:02 CST | API_DELAY_SKIPPED | 0.16170 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 16:10:03 CST | API_DELAY_SKIPPED | 0.16170 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-10 00:10:22 CST | RECLAIM_PENDING_SET | 0.15580 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.15580) but 4h close 0.15640 < entry_high 0.17167; waiting for reclaim. |
| 2026-09-10 04:10:08 CST | RECLAIM_PENDING_SET | 0.15360 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.15360) but 4h close 0.15280 < entry_high 0.17167; waiting for reclaim. |
| 2026-10-09 04:10:03 CST | API_DELAY_SKIPPED | 0.20470 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-10-09 16:10:03 CST | API_DELAY_SKIPPED | 0.21220 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-10-21 20:06:23 CST | ARCHIVED | 0.20390 | n/a | 0.00 | 0.00 | Archived because scan db162d839237 created a newer WATCHING plan for ENAUSDT. |

### DOGEUSDT `549cfdd6bdc4`

- 当前状态：`STOPPED`
- 来源扫描：`23537861af20` rank 2

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-09-06 20:13:07 CST | PLAN_CREATED | 0.08991 | n/a | 0.00 | 0.00 | Imported rank 2 from scan 23537861af20; entry zone 0.087811653-0.08911488. |
| 2026-09-07 00:10:33 CST | RECLAIM_PENDING_SET | 0.08883 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.08883) but 4h close 0.08897 < entry_high 0.08911; waiting for reclaim. |
| 2026-09-08 16:10:02 CST | RECLAIM_CONFIRMED_ENTERED | 0.08898 | 15,487.79 | 0.00 | 0.00 | Paper entry triggered at 0.08898; quantity 15487.788. |
| 2026-09-09 00:10:03 CST | API_DELAY_SKIPPED | 0.08898 | 15,487.79 | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 04:10:05 CST | API_DELAY_SKIPPED | 0.08898 | 15,487.79 | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 08:10:03 CST | API_DELAY_SKIPPED | 0.08898 | 15,487.79 | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 12:10:02 CST | API_DELAY_SKIPPED | 0.08898 | 15,487.79 | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 16:10:03 CST | API_DELAY_SKIPPED | 0.08898 | 15,487.79 | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-22 12:10:06 CST | TP1_EMA_TRAILING_ACTIVATED | 0.09149 | 15,487.79 | 0.00 | 239.91 | EMA20 trailing stop activated at 0.09148501. |
| 2026-09-22 12:10:06 CST | TP1_HIT | 0.10034 | 15,487.79 | 0.00 | 239.91 | TP1 hit at 0.1003432; trade remains open. |
| 2026-09-22 16:10:03 CST | TP1_EMA_TRAILING_RAISED | 0.09199 | 15,487.79 | 0.00 | 157.51 | EMA20 trailing stop raised from 0.09148501 to 0.091988557. |
| 2026-09-22 20:07:07 CST | TP1_EMA_TRAILING_RAISED | 0.09233 | 15,487.79 | 0.00 | 141.25 | EMA20 trailing stop raised from 0.091988557 to 0.092331096. |
| 2026-09-23 00:10:03 CST | TP1_EMA_TRAILING_RAISED | 0.09277 | 15,487.79 | 0.00 | 163.86 | EMA20 trailing stop raised from 0.092331096 to 0.092770716. |
| 2026-09-23 04:10:03 CST | TP1_EMA_TRAILING_RAISED | 0.09313 | 15,487.79 | 0.00 | 167.89 | EMA20 trailing stop raised from 0.092770716 to 0.093129661. |
| 2026-09-23 08:10:03 CST | TP1_EMA_TRAILING_RAISED | 0.09365 | 15,487.79 | 0.00 | 177.49 | EMA20 trailing stop raised from 0.093129661 to 0.093649345. |
| 2026-09-23 12:10:05 CST | TP1_EMA_TRAILING_RAISED | 0.09450 | 15,487.79 | 0.00 | 229.37 | EMA20 trailing stop raised from 0.093649345 to 0.094497941. |
| 2026-09-23 16:10:03 CST | TP1_EMA_TRAILING_RAISED | 0.09499 | 15,487.79 | 0.00 | 183.99 | EMA20 trailing stop raised from 0.094497941 to 0.094987053. |
| 2026-09-23 20:06:31 CST | TP1_EMA_TRAILING_RAISED | 0.09527 | 15,487.79 | 0.00 | 159.68 | EMA20 trailing stop raised from 0.094987053 to 0.095269728. |
| 2026-09-24 00:10:05 CST | EMA_TRAILING_STOPPED | 0.09527 | 15,487.79 | 97.41 | 0.00 | EMA20 trailing stop hit at 0.095269728. |

### SUIUSDT `ae8588dfe3b4`

- 当前状态：`ARCHIVED`
- 来源扫描：`23537861af20` rank 3

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-09-06 20:13:07 CST | PLAN_CREATED | 0.80580 | n/a | 0.00 | 0.00 | Imported rank 3 from scan 23537861af20; entry zone 0.78371849-0.79525418. |
| 2026-09-07 00:10:34 CST | RECLAIM_PENDING_SET | 0.79110 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.79110) but 4h close 0.79230 < entry_high 0.79525; waiting for reclaim. |
| 2026-09-07 20:06:52 CST | ARCHIVED | 0.81050 | n/a | 0.00 | 0.00 | Archived because scan 1be61ae78f1e created a newer WATCHING plan for SUIUSDT. |

### ADAUSDT `2d74b7ff6191`

- 当前状态：`CLOSED`
- 来源扫描：`23537861af20` rank 4

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-09-06 20:13:07 CST | PLAN_CREATED | 0.22100 | n/a | 0.00 | 0.00 | Imported rank 4 from scan 23537861af20; entry zone 0.21609244-0.21905612. |
| 2026-09-07 00:10:35 CST | RECLAIM_PENDING_SET | 0.21750 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.21750) but 4h close 0.21750 < entry_high 0.21906; waiting for reclaim. |
| 2026-09-07 04:10:03 CST | RECLAIM_CONFIRMED_ENTERED | 0.21900 | 7,670.77 | 0.00 | 0.00 | Paper entry triggered at 0.219; quantity 7670.7705. |
| 2026-09-09 00:10:03 CST | API_DELAY_SKIPPED | 0.21630 | 7,670.77 | 0.00 | -20.71 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 04:10:05 CST | API_DELAY_SKIPPED | 0.21630 | 7,670.77 | 0.00 | -20.71 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 08:10:03 CST | API_DELAY_SKIPPED | 0.21630 | 7,670.77 | 0.00 | -20.71 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 12:10:02 CST | API_DELAY_SKIPPED | 0.21630 | 7,670.77 | 0.00 | -20.71 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 16:10:03 CST | API_DELAY_SKIPPED | 0.21630 | 7,670.77 | 0.00 | -20.71 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-22 00:10:04 CST | TP1_EMA_TRAILING_ACTIVATED | 0.22685 | 7,670.77 | 0.00 | 197.14 | EMA20 trailing stop activated at 0.22685284. |
| 2026-09-22 00:10:04 CST | TP1_HIT | 0.24080 | 7,670.77 | 0.00 | 197.14 | TP1 hit at 0.24079584; trade remains open. |
| 2026-09-22 04:10:03 CST | TP1_EMA_TRAILING_RAISED | 0.22889 | 7,670.77 | 0.00 | 195.60 | EMA20 trailing stop raised from 0.22685284 to 0.22888868. |
| 2026-09-22 08:10:04 CST | TP1_EMA_TRAILING_RAISED | 0.23082 | 7,670.77 | 0.00 | 196.37 | EMA20 trailing stop raised from 0.22888868 to 0.23081633. |
| 2026-09-22 12:10:06 CST | TP1_EMA_TRAILING_RAISED | 0.23219 | 7,670.77 | 0.00 | 237.03 | EMA20 trailing stop raised from 0.23081633 to 0.23219052. |
| 2026-09-22 16:10:03 CST | TP1_EMA_TRAILING_RAISED | 0.23324 | 7,670.77 | 0.00 | 207.11 | EMA20 trailing stop raised from 0.23219052 to 0.23324334. |
| 2026-09-22 20:07:07 CST | TP1_EMA_TRAILING_RAISED | 0.23436 | 7,670.77 | 0.00 | 204.81 | EMA20 trailing stop raised from 0.23324334 to 0.23435674. |
| 2026-09-23 00:10:03 CST | TP1_EMA_TRAILING_RAISED | 0.23584 | 7,670.77 | 0.00 | 234.73 | EMA20 trailing stop raised from 0.23435674 to 0.23583928. |
| 2026-09-23 04:10:03 CST | TP1_EMA_TRAILING_RAISED | 0.23714 | 7,670.77 | 0.00 | 250.07 | EMA20 trailing stop raised from 0.23583928 to 0.23713698. |
| 2026-09-23 08:10:03 CST | TP1_EMA_TRAILING_RAISED | 0.23856 | 7,670.77 | 256.25 | 0.00 | EMA20 trailing stop raised from 0.23713698 to 0.23855728. |
| 2026-09-23 08:10:03 CST | TP2_HIT | 0.25241 | 7,670.77 | 256.25 | 0.00 | TP2 hit at 0.25240662; trade closed. |

### BNBUSDT `cf227f0cc559`

- 当前状态：`WATCHING`
- 来源扫描：`23537861af20` rank 5

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-09-06 20:13:07 CST | PLAN_CREATED | 757.33 | n/a | 0.00 | 0.00 | Imported rank 5 from scan 23537861af20; entry zone 741.34995-747.75671. |
| 2026-09-07 00:10:35 CST | RECLAIM_PENDING_SET | 745.33 | n/a | 0.00 | 0.00 | Entry zone touched (price=745.33) but 4h close 745.97 < entry_high 747.76; waiting for reclaim. |
| 2026-09-07 12:10:35 CST | RECLAIM_PENDING_SET | 746.43 | n/a | 0.00 | 0.00 | Entry zone touched (price=746.43) but 4h close 746.31 < entry_high 747.76; waiting for reclaim. |
| 2026-09-07 16:10:35 CST | RECLAIM_PENDING_SET | 745.39 | n/a | 0.00 | 0.00 | Entry zone touched (price=745.39) but 4h close 743.87 < entry_high 747.76; waiting for reclaim. |
| 2026-09-07 20:07:02 CST | RECLAIM_PENDING_SET | 745.73 | n/a | 0.00 | 0.00 | Entry zone touched (price=745.73) but 4h close 744.95 < entry_high 747.76; waiting for reclaim. |
| 2026-09-08 00:13:07 CST | RECLAIM_PENDING_SET | 736.45 | n/a | 0.00 | 0.00 | Entry zone touched (price=736.45) but 4h close 734.60 < entry_high 747.76; waiting for reclaim. |
| 2026-09-08 04:10:12 CST | RECLAIM_PENDING_SET | 740.38 | n/a | 0.00 | 0.00 | Entry zone touched (price=740.38) but 4h close 741.90 < entry_high 747.76; waiting for reclaim. |
| 2026-09-08 08:10:08 CST | RECLAIM_PENDING_SET | 739.51 | n/a | 0.00 | 0.00 | Entry zone touched (price=739.51) but 4h close 739.98 < entry_high 747.76; waiting for reclaim. |
| 2026-09-08 12:10:27 CST | RECLAIM_PENDING_SET | 743.08 | n/a | 0.00 | 0.00 | Entry zone touched (price=743.08) but 4h close 742.91 < entry_high 747.76; waiting for reclaim. |
| 2026-09-09 00:10:03 CST | API_DELAY_SKIPPED | 756.52 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 04:10:05 CST | API_DELAY_SKIPPED | 756.52 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 08:10:03 CST | API_DELAY_SKIPPED | 756.52 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 12:10:02 CST | API_DELAY_SKIPPED | 756.52 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 16:10:03 CST | API_DELAY_SKIPPED | 756.52 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-10 00:10:24 CST | RECLAIM_PENDING_SET | 738.98 | n/a | 0.00 | 0.00 | Entry zone touched (price=738.98) but 4h close 739.11 < entry_high 747.76; waiting for reclaim. |
| 2026-09-10 04:10:09 CST | RECLAIM_PENDING_SET | 737.61 | n/a | 0.00 | 0.00 | Entry zone touched (price=737.61) but 4h close 737.24 < entry_high 747.76; waiting for reclaim. |
| 2026-10-09 00:10:11 CST | RECLAIM_PENDING_SET | 730.83 | n/a | 0.00 | 0.00 | Entry zone touched (price=730.83) but 4h close 731.42 < entry_high 747.76; waiting for reclaim. |
| 2026-10-09 04:10:03 CST | API_DELAY_SKIPPED | 730.83 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-10-09 08:10:09 CST | RECLAIM_PENDING_SET | 736.32 | n/a | 0.00 | 0.00 | Entry zone touched (price=736.32) but 4h close 736.08 < entry_high 747.76; waiting for reclaim. |
| 2026-10-09 12:11:02 CST | RECLAIM_PENDING_SET | 741.76 | n/a | 0.00 | 0.00 | Entry zone touched (price=741.76) but 4h close 741.04 < entry_high 747.76; waiting for reclaim. |
| 2026-10-09 16:10:03 CST | API_DELAY_SKIPPED | 741.76 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-10-09 20:07:48 CST | RECLAIM_PENDING_SET | 743.14 | n/a | 0.00 | 0.00 | Entry zone touched (price=743.14) but 4h close 743.78 < entry_high 747.76; waiting for reclaim. |
| 2026-10-10 00:10:57 CST | RECLAIM_PENDING_SET | 740.98 | n/a | 0.00 | 0.00 | Entry zone touched (price=740.98) but 4h close 740.38 < entry_high 747.76; waiting for reclaim. |
| 2026-10-10 04:10:07 CST | RECLAIM_PENDING_SET | 738.83 | n/a | 0.00 | 0.00 | Entry zone touched (price=738.83) but 4h close 737.68 < entry_high 747.76; waiting for reclaim. |
| 2026-10-10 08:10:06 CST | RECLAIM_PENDING_SET | 742.42 | n/a | 0.00 | 0.00 | Entry zone touched (price=742.42) but 4h close 742.32 < entry_high 747.76; waiting for reclaim. |
| 2026-10-10 12:10:10 CST | RECLAIM_PENDING_SET | 746.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=746.01) but 4h close 745.33 < entry_high 747.76; waiting for reclaim. |
| 2026-10-11 12:10:07 CST | RECLAIM_PENDING_SET | 746.36 | n/a | 0.00 | 0.00 | Entry zone touched (price=746.36) but 4h close 745.28 < entry_high 747.76; waiting for reclaim. |
| 2026-10-11 16:10:07 CST | RECLAIM_PENDING_SET | 747.35 | n/a | 0.00 | 0.00 | Entry zone touched (price=747.35) but 4h close 747.20 < entry_high 747.76; waiting for reclaim. |
| 2026-10-13 00:10:05 CST | RECLAIM_PENDING_SET | 747.69 | n/a | 0.00 | 0.00 | Entry zone touched (price=747.69) but 4h close 745.96 < entry_high 747.76; waiting for reclaim. |
| 2026-10-13 08:10:05 CST | RECLAIM_PENDING_SET | 729.18 | n/a | 0.00 | 0.00 | Entry zone touched (price=729.18) but 4h close 732.91 < entry_high 747.76; waiting for reclaim. |
| 2026-10-13 12:10:06 CST | RECLAIM_PENDING_SET | 742.98 | n/a | 0.00 | 0.00 | Entry zone touched (price=742.98) but 4h close 743.22 < entry_high 747.76; waiting for reclaim. |
| 2026-10-13 16:10:07 CST | RECLAIM_PENDING_SET | 746.72 | n/a | 0.00 | 0.00 | Entry zone touched (price=746.72) but 4h close 745.59 < entry_high 747.76; waiting for reclaim. |
| 2026-10-13 20:06:37 CST | RECLAIM_PENDING_SET | 739.33 | n/a | 0.00 | 0.00 | Entry zone touched (price=739.33) but 4h close 739.44 < entry_high 747.76; waiting for reclaim. |
| 2026-10-14 00:10:09 CST | RECLAIM_PENDING_SET | 745.52 | n/a | 0.00 | 0.00 | Entry zone touched (price=745.52) but 4h close 743.93 < entry_high 747.76; waiting for reclaim. |
| 2026-10-14 04:10:08 CST | RECLAIM_PENDING_SET | 742.78 | n/a | 0.00 | 0.00 | Entry zone touched (price=742.78) but 4h close 742.23 < entry_high 747.76; waiting for reclaim. |
| 2026-10-14 08:10:06 CST | RECLAIM_PENDING_SET | 742.98 | n/a | 0.00 | 0.00 | Entry zone touched (price=742.98) but 4h close 741.72 < entry_high 747.76; waiting for reclaim. |
| 2026-10-14 12:10:08 CST | RECLAIM_PENDING_SET | 744.93 | n/a | 0.00 | 0.00 | Entry zone touched (price=744.93) but 4h close 745.00 < entry_high 747.76; waiting for reclaim. |
| 2026-10-14 16:10:07 CST | RECLAIM_PENDING_SET | 746.64 | n/a | 0.00 | 0.00 | Entry zone touched (price=746.64) but 4h close 743.16 < entry_high 747.76; waiting for reclaim. |
| 2026-10-14 20:06:43 CST | RECLAIM_PENDING_SET | 743.86 | n/a | 0.00 | 0.00 | Entry zone touched (price=743.86) but 4h close 742.64 < entry_high 747.76; waiting for reclaim. |
| 2026-10-15 00:10:09 CST | RECLAIM_PENDING_SET | 729.64 | n/a | 0.00 | 0.00 | Entry zone touched (price=729.64) but 4h close 728.80 < entry_high 747.76; waiting for reclaim. |
| 2026-10-15 04:10:06 CST | RECLAIM_PENDING_SET | 730.16 | n/a | 0.00 | 0.00 | Entry zone touched (price=730.16) but 4h close 729.72 < entry_high 747.76; waiting for reclaim. |
| 2026-10-15 08:10:05 CST | RECLAIM_PENDING_SET | 730.08 | n/a | 0.00 | 0.00 | Entry zone touched (price=730.08) but 4h close 730.56 < entry_high 747.76; waiting for reclaim. |
| 2026-10-15 12:10:05 CST | RECLAIM_PENDING_SET | 716.94 | n/a | 0.00 | 0.00 | Entry zone touched (price=716.94) but 4h close 715.66 < entry_high 747.76; waiting for reclaim. |
| 2026-10-15 16:10:07 CST | RECLAIM_PENDING_SET | 720.07 | n/a | 0.00 | 0.00 | Entry zone touched (price=720.07) but 4h close 721.14 < entry_high 747.76; waiting for reclaim. |
| 2026-10-15 20:06:53 CST | RECLAIM_PENDING_SET | 720.57 | n/a | 0.00 | 0.00 | Entry zone touched (price=720.57) but 4h close 720.87 < entry_high 747.76; waiting for reclaim. |
| 2026-10-16 00:10:07 CST | RECLAIM_PENDING_SET | 734.46 | n/a | 0.00 | 0.00 | Entry zone touched (price=734.46) but 4h close 733.83 < entry_high 747.76; waiting for reclaim. |
| 2026-10-16 04:10:05 CST | RECLAIM_PENDING_SET | 733.04 | n/a | 0.00 | 0.00 | Entry zone touched (price=733.04) but 4h close 733.09 < entry_high 747.76; waiting for reclaim. |
| 2026-10-16 08:10:05 CST | RECLAIM_PENDING_SET | 729.61 | n/a | 0.00 | 0.00 | Entry zone touched (price=729.61) but 4h close 729.66 < entry_high 747.76; waiting for reclaim. |
| 2026-10-16 12:10:05 CST | RECLAIM_PENDING_SET | 728.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=728.01) but 4h close 729.07 < entry_high 747.76; waiting for reclaim. |
| 2026-10-16 16:10:07 CST | RECLAIM_PENDING_SET | 731.17 | n/a | 0.00 | 0.00 | Entry zone touched (price=731.17) but 4h close 731.11 < entry_high 747.76; waiting for reclaim. |
| 2026-10-16 20:06:24 CST | RECLAIM_PENDING_SET | 730.85 | n/a | 0.00 | 0.00 | Entry zone touched (price=730.85) but 4h close 732.12 < entry_high 747.76; waiting for reclaim. |
| 2026-10-17 00:10:08 CST | RECLAIM_PENDING_SET | 724.59 | n/a | 0.00 | 0.00 | Entry zone touched (price=724.59) but 4h close 723.25 < entry_high 747.76; waiting for reclaim. |
| 2026-10-18 04:10:06 CST | RECLAIM_PENDING_SET | 718.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=718.01) but 4h close 717.72 < entry_high 747.76; waiting for reclaim. |
| 2026-10-18 08:10:04 CST | RECLAIM_PENDING_SET | 717.27 | n/a | 0.00 | 0.00 | Entry zone touched (price=717.27) but 4h close 718.02 < entry_high 747.76; waiting for reclaim. |
| 2026-10-18 12:10:05 CST | RECLAIM_PENDING_SET | 721.63 | n/a | 0.00 | 0.00 | Entry zone touched (price=721.63) but 4h close 722.51 < entry_high 747.76; waiting for reclaim. |
| 2026-10-18 16:10:15 CST | RECLAIM_PENDING_SET | 720.60 | n/a | 0.00 | 0.00 | Entry zone touched (price=720.60) but 4h close 720.87 < entry_high 747.76; waiting for reclaim. |
| 2026-10-19 00:10:06 CST | RECLAIM_PENDING_SET | 711.60 | n/a | 0.00 | 0.00 | Entry zone touched (price=711.60) but 4h close 713.03 < entry_high 747.76; waiting for reclaim. |
| 2026-10-19 04:10:05 CST | RECLAIM_PENDING_SET | 707.04 | n/a | 0.00 | 0.00 | Entry zone touched (price=707.04) but 4h close 706.80 < entry_high 747.76; waiting for reclaim. |
| 2026-10-19 08:10:04 CST | RECLAIM_PENDING_SET | 724.24 | n/a | 0.00 | 0.00 | Entry zone touched (price=724.24) but 4h close 723.36 < entry_high 747.76; waiting for reclaim. |
| 2026-10-19 12:10:06 CST | RECLAIM_PENDING_SET | 726.50 | n/a | 0.00 | 0.00 | Entry zone touched (price=726.50) but 4h close 726.55 < entry_high 747.76; waiting for reclaim. |
| 2026-10-19 16:10:05 CST | RECLAIM_PENDING_SET | 725.51 | n/a | 0.00 | 0.00 | Entry zone touched (price=725.51) but 4h close 726.85 < entry_high 747.76; waiting for reclaim. |
| 2026-10-19 20:06:04 CST | RECLAIM_PENDING_SET | 726.51 | n/a | 0.00 | 0.00 | Entry zone touched (price=726.51) but 4h close 725.88 < entry_high 747.76; waiting for reclaim. |
| 2026-10-20 00:10:08 CST | RECLAIM_PENDING_SET | 725.27 | n/a | 0.00 | 0.00 | Entry zone touched (price=725.27) but 4h close 724.77 < entry_high 747.76; waiting for reclaim. |
| 2026-10-20 16:10:07 CST | RECLAIM_PENDING_SET | 729.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=729.00) but 4h close 728.58 < entry_high 747.76; waiting for reclaim. |
| 2026-10-20 20:05:43 CST | RECLAIM_PENDING_SET | 728.97 | n/a | 0.00 | 0.00 | Entry zone touched (price=728.97) but 4h close 728.68 < entry_high 747.76; waiting for reclaim. |
| 2026-10-21 00:10:05 CST | RECLAIM_PENDING_SET | 734.61 | n/a | 0.00 | 0.00 | Entry zone touched (price=734.61) but 4h close 734.25 < entry_high 747.76; waiting for reclaim. |
| 2026-10-21 04:10:21 CST | RECLAIM_PENDING_SET | 739.55 | n/a | 0.00 | 0.00 | Entry zone touched (price=739.55) but 4h close 739.08 < entry_high 747.76; waiting for reclaim. |
| 2026-10-21 08:10:05 CST | RECLAIM_PENDING_SET | 742.59 | n/a | 0.00 | 0.00 | Entry zone touched (price=742.59) but 4h close 741.69 < entry_high 747.76; waiting for reclaim. |
| 2026-10-21 12:10:04 CST | RECLAIM_PENDING_SET | 741.85 | n/a | 0.00 | 0.00 | Entry zone touched (price=741.85) but 4h close 740.37 < entry_high 747.76; waiting for reclaim. |
| 2026-10-21 16:10:06 CST | RECLAIM_PENDING_SET | 746.45 | n/a | 0.00 | 0.00 | Entry zone touched (price=746.45) but 4h close 747.46 < entry_high 747.76; waiting for reclaim. |
| 2026-10-21 20:06:26 CST | RECLAIM_PENDING_SET | 746.35 | n/a | 0.00 | 0.00 | Entry zone touched (price=746.35) but 4h close 746.77 < entry_high 747.76; waiting for reclaim. |
| 2026-10-22 12:10:05 CST | RECLAIM_PENDING_SET | 742.36 | n/a | 0.00 | 0.00 | Entry zone touched (price=742.36) but 4h close 742.11 < entry_high 747.76; waiting for reclaim. |
| 2026-10-22 16:10:06 CST | RECLAIM_PENDING_SET | 735.15 | n/a | 0.00 | 0.00 | Entry zone touched (price=735.15) but 4h close 737.32 < entry_high 747.76; waiting for reclaim. |
| 2026-10-22 20:06:26 CST | RECLAIM_PENDING_SET | 732.92 | n/a | 0.00 | 0.00 | Entry zone touched (price=732.92) but 4h close 733.12 < entry_high 747.76; waiting for reclaim. |
| 2026-10-23 00:10:10 CST | RECLAIM_PENDING_SET | 732.09 | n/a | 0.00 | 0.00 | Entry zone touched (price=732.09) but 4h close 731.12 < entry_high 747.76; waiting for reclaim. |
| 2026-10-23 04:10:05 CST | RECLAIM_PENDING_SET | 731.70 | n/a | 0.00 | 0.00 | Entry zone touched (price=731.70) but 4h close 731.93 < entry_high 747.76; waiting for reclaim. |
| 2026-10-23 08:10:04 CST | RECLAIM_PENDING_SET | 730.49 | n/a | 0.00 | 0.00 | Entry zone touched (price=730.49) but 4h close 731.28 < entry_high 747.76; waiting for reclaim. |
| 2026-10-23 12:10:05 CST | RECLAIM_PENDING_SET | 739.10 | n/a | 0.00 | 0.00 | Entry zone touched (price=739.10) but 4h close 739.92 < entry_high 747.76; waiting for reclaim. |
| 2026-10-23 16:10:04 CST | RECLAIM_PENDING_SET | 746.10 | n/a | 0.00 | 0.00 | Entry zone touched (price=746.10) but 4h close 744.82 < entry_high 747.76; waiting for reclaim. |
| 2026-10-23 20:06:32 CST | RECLAIM_PENDING_SET | 747.31 | n/a | 0.00 | 0.00 | Entry zone touched (price=747.31) but 4h close 747.70 < entry_high 747.76; waiting for reclaim. |
| 2026-10-24 04:10:04 CST | RECLAIM_PENDING_SET | 742.36 | n/a | 0.00 | 0.00 | Entry zone touched (price=742.36) but 4h close 741.53 < entry_high 747.76; waiting for reclaim. |
| 2026-10-24 08:10:09 CST | RECLAIM_PENDING_SET | 738.93 | n/a | 0.00 | 0.00 | Entry zone touched (price=738.93) but 4h close 739.59 < entry_high 747.76; waiting for reclaim. |
| 2026-10-24 12:10:07 CST | RECLAIM_PENDING_SET | 740.18 | n/a | 0.00 | 0.00 | Entry zone touched (price=740.18) but 4h close 739.97 < entry_high 747.76; waiting for reclaim. |
| 2026-10-24 16:10:10 CST | RECLAIM_PENDING_SET | 735.64 | n/a | 0.00 | 0.00 | Entry zone touched (price=735.64) but 4h close 735.63 < entry_high 747.76; waiting for reclaim. |
| 2026-10-24 20:06:29 CST | RECLAIM_PENDING_SET | 731.38 | n/a | 0.00 | 0.00 | Entry zone touched (price=731.38) but 4h close 731.76 < entry_high 747.76; waiting for reclaim. |
| 2026-10-25 00:10:09 CST | RECLAIM_PENDING_SET | 720.98 | n/a | 0.00 | 0.00 | Entry zone touched (price=720.98) but 4h close 721.63 < entry_high 747.76; waiting for reclaim. |
| 2026-10-25 04:10:05 CST | RECLAIM_PENDING_SET | 731.64 | n/a | 0.00 | 0.00 | Entry zone touched (price=731.64) but 4h close 730.16 < entry_high 747.76; waiting for reclaim. |
| 2026-10-25 08:10:06 CST | RECLAIM_PENDING_SET | 739.59 | n/a | 0.00 | 0.00 | Entry zone touched (price=739.59) but 4h close 740.00 < entry_high 747.76; waiting for reclaim. |
| 2026-10-25 12:10:06 CST | RECLAIM_PENDING_SET | 747.03 | n/a | 0.00 | 0.00 | Entry zone touched (price=747.03) but 4h close 745.47 < entry_high 747.76; waiting for reclaim. |
| 2026-10-25 16:10:06 CST | RECLAIM_PENDING_SET | 743.50 | n/a | 0.00 | 0.00 | Entry zone touched (price=743.50) but 4h close 744.49 < entry_high 747.76; waiting for reclaim. |
| 2026-10-25 20:06:13 CST | RECLAIM_PENDING_SET | 742.36 | n/a | 0.00 | 0.00 | Entry zone touched (price=742.36) but 4h close 743.54 < entry_high 747.76; waiting for reclaim. |
| 2026-10-26 00:10:15 CST | RECLAIM_PENDING_SET | 742.81 | n/a | 0.00 | 0.00 | Entry zone touched (price=742.81) but 4h close 742.69 < entry_high 747.76; waiting for reclaim. |
| 2026-10-26 04:10:05 CST | RECLAIM_PENDING_SET | 742.07 | n/a | 0.00 | 0.00 | Entry zone touched (price=742.07) but 4h close 742.28 < entry_high 747.76; waiting for reclaim. |
| 2026-10-26 08:10:05 CST | RECLAIM_PENDING_SET | 739.06 | n/a | 0.00 | 0.00 | Entry zone touched (price=739.06) but 4h close 738.69 < entry_high 747.76; waiting for reclaim. |
| 2026-10-26 12:10:10 CST | RECLAIM_PENDING_SET | 738.14 | n/a | 0.00 | 0.00 | Entry zone touched (price=738.14) but 4h close 736.55 < entry_high 747.76; waiting for reclaim. |
| 2026-10-26 16:10:08 CST | RECLAIM_PENDING_SET | 734.73 | n/a | 0.00 | 0.00 | Entry zone touched (price=734.73) but 4h close 738.66 < entry_high 747.76; waiting for reclaim. |
| 2026-10-26 20:06:14 CST | RECLAIM_PENDING_SET | 742.77 | n/a | 0.00 | 0.00 | Entry zone touched (price=742.77) but 4h close 743.43 < entry_high 747.76; waiting for reclaim. |
| 2026-10-27 00:10:07 CST | RECLAIM_PENDING_SET | 743.68 | n/a | 0.00 | 0.00 | Entry zone touched (price=743.68) but 4h close 744.68 < entry_high 747.76; waiting for reclaim. |
| 2026-10-27 04:10:05 CST | RECLAIM_PENDING_SET | 742.63 | n/a | 0.00 | 0.00 | Entry zone touched (price=742.63) but 4h close 743.05 < entry_high 747.76; waiting for reclaim. |
| 2026-10-27 08:10:05 CST | RECLAIM_PENDING_SET | 744.74 | n/a | 0.00 | 0.00 | Entry zone touched (price=744.74) but 4h close 742.88 < entry_high 747.76; waiting for reclaim. |
| 2026-10-27 12:10:05 CST | RECLAIM_PENDING_SET | 739.08 | n/a | 0.00 | 0.00 | Entry zone touched (price=739.08) but 4h close 739.21 < entry_high 747.76; waiting for reclaim. |
| 2026-10-27 16:10:05 CST | RECLAIM_PENDING_SET | 736.83 | n/a | 0.00 | 0.00 | Entry zone touched (price=736.83) but 4h close 736.42 < entry_high 747.76; waiting for reclaim. |
| 2026-10-27 20:05:37 CST | RECLAIM_PENDING_SET | 739.58 | n/a | 0.00 | 0.00 | Entry zone touched (price=739.58) but 4h close 740.36 < entry_high 747.76; waiting for reclaim. |
| 2026-10-28 08:10:05 CST | RECLAIM_PENDING_SET | 743.31 | n/a | 0.00 | 0.00 | Entry zone touched (price=743.31) but 4h close 744.94 < entry_high 747.76; waiting for reclaim. |
| 2026-10-28 12:10:05 CST | RECLAIM_PENDING_SET | 746.40 | n/a | 0.00 | 0.00 | Entry zone touched (price=746.40) but 4h close 747.27 < entry_high 747.76; waiting for reclaim. |
| 2026-10-29 12:10:07 CST | RECLAIM_PENDING_SET | 745.79 | n/a | 0.00 | 0.00 | Entry zone touched (price=745.79) but 4h close 746.94 < entry_high 747.76; waiting for reclaim. |
| 2026-10-29 20:06:12 CST | RECLAIM_PENDING_SET | 739.47 | n/a | 0.00 | 0.00 | Entry zone touched (price=739.47) but 4h close 739.84 < entry_high 747.76; waiting for reclaim. |
| 2026-10-30 04:10:05 CST | RECLAIM_PENDING_SET | 738.98 | n/a | 0.00 | 0.00 | Entry zone touched (price=738.98) but 4h close 744.89 < entry_high 747.76; waiting for reclaim. |
| 2026-10-30 08:10:06 CST | RECLAIM_PENDING_SET | 696.03 | n/a | 0.00 | 0.00 | Entry zone touched (price=696.03) but 4h close 698.46 < entry_high 747.76; waiting for reclaim. |
| 2026-10-30 12:10:06 CST | RECLAIM_PENDING_SET | 717.14 | n/a | 0.00 | 0.00 | Entry zone touched (price=717.14) but 4h close 719.90 < entry_high 747.76; waiting for reclaim. |
| 2026-10-30 16:10:07 CST | RECLAIM_PENDING_SET | 706.52 | n/a | 0.00 | 0.00 | Entry zone touched (price=706.52) but 4h close 708.09 < entry_high 747.76; waiting for reclaim. |
| 2026-10-30 20:06:22 CST | RECLAIM_PENDING_SET | 700.09 | n/a | 0.00 | 0.00 | Entry zone touched (price=700.09) but 4h close 700.11 < entry_high 747.76; waiting for reclaim. |
| 2026-10-31 00:10:07 CST | RECLAIM_PENDING_SET | 701.50 | n/a | 0.00 | 0.00 | Entry zone touched (price=701.50) but 4h close 700.23 < entry_high 747.76; waiting for reclaim. |
| 2026-10-31 04:10:05 CST | RECLAIM_PENDING_SET | 701.30 | n/a | 0.00 | 0.00 | Entry zone touched (price=701.30) but 4h close 700.71 < entry_high 747.76; waiting for reclaim. |
| 2026-10-31 08:10:05 CST | RECLAIM_PENDING_SET | 707.69 | n/a | 0.00 | 0.00 | Entry zone touched (price=707.69) but 4h close 704.42 < entry_high 747.76; waiting for reclaim. |
| 2026-10-31 12:10:08 CST | RECLAIM_PENDING_SET | 703.82 | n/a | 0.00 | 0.00 | Entry zone touched (price=703.82) but 4h close 704.45 < entry_high 747.76; waiting for reclaim. |
| 2026-10-31 16:10:08 CST | RECLAIM_PENDING_SET | 700.27 | n/a | 0.00 | 0.00 | Entry zone touched (price=700.27) but 4h close 700.16 < entry_high 747.76; waiting for reclaim. |
| 2026-10-31 20:06:00 CST | RECLAIM_PENDING_SET | 704.94 | n/a | 0.00 | 0.00 | Entry zone touched (price=704.94) but 4h close 705.34 < entry_high 747.76; waiting for reclaim. |
| 2026-11-01 00:10:14 CST | RECLAIM_PENDING_SET | 705.79 | n/a | 0.00 | 0.00 | Entry zone touched (price=705.79) but 4h close 705.42 < entry_high 747.76; waiting for reclaim. |
| 2026-11-01 04:10:20 CST | RECLAIM_PENDING_SET | 706.87 | n/a | 0.00 | 0.00 | Entry zone touched (price=706.87) but 4h close 706.12 < entry_high 747.76; waiting for reclaim. |
| 2026-11-01 08:10:06 CST | RECLAIM_PENDING_SET | 703.59 | n/a | 0.00 | 0.00 | Entry zone touched (price=703.59) but 4h close 703.95 < entry_high 747.76; waiting for reclaim. |
| 2026-11-01 12:10:06 CST | RECLAIM_PENDING_SET | 703.14 | n/a | 0.00 | 0.00 | Entry zone touched (price=703.14) but 4h close 703.47 < entry_high 747.76; waiting for reclaim. |
| 2026-11-01 16:10:12 CST | RECLAIM_PENDING_SET | 706.66 | n/a | 0.00 | 0.00 | Entry zone touched (price=706.66) but 4h close 706.78 < entry_high 747.76; waiting for reclaim. |
| 2026-11-01 20:06:12 CST | RECLAIM_PENDING_SET | 714.79 | n/a | 0.00 | 0.00 | Entry zone touched (price=714.79) but 4h close 713.56 < entry_high 747.76; waiting for reclaim. |
| 2026-11-02 00:10:37 CST | RECLAIM_PENDING_SET | 713.85 | n/a | 0.00 | 0.00 | Entry zone touched (price=713.85) but 4h close 714.85 < entry_high 747.76; waiting for reclaim. |
| 2026-11-02 04:10:05 CST | RECLAIM_PENDING_SET | 708.93 | n/a | 0.00 | 0.00 | Entry zone touched (price=708.93) but 4h close 708.82 < entry_high 747.76; waiting for reclaim. |
| 2026-11-02 08:10:05 CST | RECLAIM_PENDING_SET | 712.29 | n/a | 0.00 | 0.00 | Entry zone touched (price=712.29) but 4h close 712.69 < entry_high 747.76; waiting for reclaim. |
| 2026-11-02 12:10:05 CST | RECLAIM_PENDING_SET | 714.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=714.00) but 4h close 714.39 < entry_high 747.76; waiting for reclaim. |
| 2026-11-02 16:10:09 CST | RECLAIM_PENDING_SET | 709.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=709.00) but 4h close 707.85 < entry_high 747.76; waiting for reclaim. |
| 2026-11-02 20:06:27 CST | RECLAIM_PENDING_SET | 704.79 | n/a | 0.00 | 0.00 | Entry zone touched (price=704.79) but 4h close 704.76 < entry_high 747.76; waiting for reclaim. |
| 2026-11-03 00:10:11 CST | RECLAIM_PENDING_SET | 701.58 | n/a | 0.00 | 0.00 | Entry zone touched (price=701.58) but 4h close 702.07 < entry_high 747.76; waiting for reclaim. |
| 2026-11-03 04:10:10 CST | RECLAIM_PENDING_SET | 697.61 | n/a | 0.00 | 0.00 | Entry zone touched (price=697.61) but 4h close 697.45 < entry_high 747.76; waiting for reclaim. |
| 2026-11-03 08:10:05 CST | RECLAIM_PENDING_SET | 698.85 | n/a | 0.00 | 0.00 | Entry zone touched (price=698.85) but 4h close 699.25 < entry_high 747.76; waiting for reclaim. |
| 2026-11-03 12:10:06 CST | RECLAIM_PENDING_SET | 696.66 | n/a | 0.00 | 0.00 | Entry zone touched (price=696.66) but 4h close 696.88 < entry_high 747.76; waiting for reclaim. |
| 2026-11-03 16:10:07 CST | RECLAIM_PENDING_SET | 693.11 | n/a | 0.00 | 0.00 | Entry zone touched (price=693.11) but 4h close 695.16 < entry_high 747.76; waiting for reclaim. |
| 2026-11-03 20:06:16 CST | RECLAIM_PENDING_SET | 697.20 | n/a | 0.00 | 0.00 | Entry zone touched (price=697.20) but 4h close 697.66 < entry_high 747.76; waiting for reclaim. |
| 2026-11-04 00:10:07 CST | RECLAIM_PENDING_SET | 699.88 | n/a | 0.00 | 0.00 | Entry zone touched (price=699.88) but 4h close 701.49 < entry_high 747.76; waiting for reclaim. |
| 2026-11-04 04:10:05 CST | RECLAIM_PENDING_SET | 697.96 | n/a | 0.00 | 0.00 | Entry zone touched (price=697.96) but 4h close 696.94 < entry_high 747.76; waiting for reclaim. |
| 2026-11-04 08:10:05 CST | RECLAIM_PENDING_SET | 699.23 | n/a | 0.00 | 0.00 | Entry zone touched (price=699.23) but 4h close 698.14 < entry_high 747.76; waiting for reclaim. |
| 2026-11-04 12:10:12 CST | RECLAIM_PENDING_SET | 689.37 | n/a | 0.00 | 0.00 | Entry zone touched (price=689.37) but 4h close 686.16 < entry_high 747.76; waiting for reclaim. |
| 2026-11-04 16:10:06 CST | RECLAIM_PENDING_SET | 704.82 | n/a | 0.00 | 0.00 | Entry zone touched (price=704.82) but 4h close 703.44 < entry_high 747.76; waiting for reclaim. |
| 2026-11-04 20:06:24 CST | RECLAIM_PENDING_SET | 700.89 | n/a | 0.00 | 0.00 | Entry zone touched (price=700.89) but 4h close 702.19 < entry_high 747.76; waiting for reclaim. |
| 2026-11-05 00:10:17 CST | RECLAIM_PENDING_SET | 719.20 | n/a | 0.00 | 0.00 | Entry zone touched (price=719.20) but 4h close 716.88 < entry_high 747.76; waiting for reclaim. |
| 2026-11-05 04:10:04 CST | RECLAIM_PENDING_SET | 715.73 | n/a | 0.00 | 0.00 | Entry zone touched (price=715.73) but 4h close 713.81 < entry_high 747.76; waiting for reclaim. |
| 2026-11-05 08:10:05 CST | RECLAIM_PENDING_SET | 720.49 | n/a | 0.00 | 0.00 | Entry zone touched (price=720.49) but 4h close 719.99 < entry_high 747.76; waiting for reclaim. |
| 2026-11-05 12:10:06 CST | RECLAIM_PENDING_SET | 714.37 | n/a | 0.00 | 0.00 | Entry zone touched (price=714.37) but 4h close 714.90 < entry_high 747.76; waiting for reclaim. |
| 2026-11-05 16:10:06 CST | RECLAIM_PENDING_SET | 713.34 | n/a | 0.00 | 0.00 | Entry zone touched (price=713.34) but 4h close 712.38 < entry_high 747.76; waiting for reclaim. |
| 2026-11-05 20:06:45 CST | RECLAIM_PENDING_SET | 713.88 | n/a | 0.00 | 0.00 | Entry zone touched (price=713.88) but 4h close 716.91 < entry_high 747.76; waiting for reclaim. |
| 2026-11-06 00:10:11 CST | RECLAIM_PENDING_SET | 690.84 | n/a | 0.00 | 0.00 | Entry zone touched (price=690.84) but 4h close 688.97 < entry_high 747.76; waiting for reclaim. |
| 2026-11-06 04:10:12 CST | RECLAIM_PENDING_SET | 691.72 | n/a | 0.00 | 0.00 | Entry zone touched (price=691.72) but 4h close 693.38 < entry_high 747.76; waiting for reclaim. |
| 2026-11-06 08:10:05 CST | RECLAIM_PENDING_SET | 691.75 | n/a | 0.00 | 0.00 | Entry zone touched (price=691.75) but 4h close 689.72 < entry_high 747.76; waiting for reclaim. |
| 2026-11-06 12:10:10 CST | RECLAIM_PENDING_SET | 693.05 | n/a | 0.00 | 0.00 | Entry zone touched (price=693.05) but 4h close 693.76 < entry_high 747.76; waiting for reclaim. |
| 2026-11-06 16:10:10 CST | RECLAIM_PENDING_SET | 689.53 | n/a | 0.00 | 0.00 | Entry zone touched (price=689.53) but 4h close 690.43 < entry_high 747.76; waiting for reclaim. |
| 2026-11-06 20:08:12 CST | RECLAIM_PENDING_SET | 697.34 | n/a | 0.00 | 0.00 | Entry zone touched (price=697.34) but 4h close 696.54 < entry_high 747.76; waiting for reclaim. |
| 2026-11-07 00:10:08 CST | RECLAIM_PENDING_SET | 694.87 | n/a | 0.00 | 0.00 | Entry zone touched (price=694.87) but 4h close 696.22 < entry_high 747.76; waiting for reclaim. |
| 2026-11-07 04:10:05 CST | RECLAIM_PENDING_SET | 694.50 | n/a | 0.00 | 0.00 | Entry zone touched (price=694.50) but 4h close 693.99 < entry_high 747.76; waiting for reclaim. |
| 2026-11-07 08:10:05 CST | RECLAIM_PENDING_SET | 694.20 | n/a | 0.00 | 0.00 | Entry zone touched (price=694.20) but 4h close 693.67 < entry_high 747.76; waiting for reclaim. |
| 2026-11-07 12:10:10 CST | RECLAIM_PENDING_SET | 694.14 | n/a | 0.00 | 0.00 | Entry zone touched (price=694.14) but 4h close 694.13 < entry_high 747.76; waiting for reclaim. |
| 2026-11-07 16:10:08 CST | RECLAIM_PENDING_SET | 695.10 | n/a | 0.00 | 0.00 | Entry zone touched (price=695.10) but 4h close 694.94 < entry_high 747.76; waiting for reclaim. |
| 2026-11-07 20:05:47 CST | RECLAIM_PENDING_SET | 694.45 | n/a | 0.00 | 0.00 | Entry zone touched (price=694.45) but 4h close 694.80 < entry_high 747.76; waiting for reclaim. |
| 2026-11-08 00:10:06 CST | RECLAIM_PENDING_SET | 694.33 | n/a | 0.00 | 0.00 | Entry zone touched (price=694.33) but 4h close 693.94 < entry_high 747.76; waiting for reclaim. |
| 2026-11-08 04:10:04 CST | RECLAIM_PENDING_SET | 697.25 | n/a | 0.00 | 0.00 | Entry zone touched (price=697.25) but 4h close 696.99 < entry_high 747.76; waiting for reclaim. |
| 2026-11-08 08:10:05 CST | RECLAIM_PENDING_SET | 696.29 | n/a | 0.00 | 0.00 | Entry zone touched (price=696.29) but 4h close 696.20 < entry_high 747.76; waiting for reclaim. |
| 2026-11-08 12:10:07 CST | RECLAIM_PENDING_SET | 696.68 | n/a | 0.00 | 0.00 | Entry zone touched (price=696.68) but 4h close 696.31 < entry_high 747.76; waiting for reclaim. |
| 2026-11-08 16:10:05 CST | RECLAIM_PENDING_SET | 700.39 | n/a | 0.00 | 0.00 | Entry zone touched (price=700.39) but 4h close 700.30 < entry_high 747.76; waiting for reclaim. |
| 2026-11-08 20:05:31 CST | RECLAIM_PENDING_SET | 698.99 | n/a | 0.00 | 0.00 | Entry zone touched (price=698.99) but 4h close 699.13 < entry_high 747.76; waiting for reclaim. |
| 2026-11-09 00:10:06 CST | RECLAIM_PENDING_SET | 698.21 | n/a | 0.00 | 0.00 | Entry zone touched (price=698.21) but 4h close 698.69 < entry_high 747.76; waiting for reclaim. |
| 2026-11-09 04:10:23 CST | RECLAIM_PENDING_SET | 697.72 | n/a | 0.00 | 0.00 | Entry zone touched (price=697.72) but 4h close 697.96 < entry_high 747.76; waiting for reclaim. |
| 2026-11-09 08:10:05 CST | RECLAIM_PENDING_SET | 686.05 | n/a | 0.00 | 0.00 | Entry zone touched (price=686.05) but 4h close 685.21 < entry_high 747.76; waiting for reclaim. |
| 2026-11-09 12:10:06 CST | RECLAIM_PENDING_SET | 689.13 | n/a | 0.00 | 0.00 | Entry zone touched (price=689.13) but 4h close 687.86 < entry_high 747.76; waiting for reclaim. |
| 2026-11-09 16:10:07 CST | RECLAIM_PENDING_SET | 677.07 | n/a | 0.00 | 0.00 | Entry zone touched (price=677.07) but 4h close 676.00 < entry_high 747.76; waiting for reclaim. |
| 2026-11-09 20:06:13 CST | RECLAIM_PENDING_SET | 685.25 | n/a | 0.00 | 0.00 | Entry zone touched (price=685.25) but 4h close 683.47 < entry_high 747.76; waiting for reclaim. |
| 2026-11-10 00:10:08 CST | RECLAIM_PENDING_SET | 689.15 | n/a | 0.00 | 0.00 | Entry zone touched (price=689.15) but 4h close 690.96 < entry_high 747.76; waiting for reclaim. |
| 2026-11-10 04:10:08 CST | RECLAIM_PENDING_SET | 688.68 | n/a | 0.00 | 0.00 | Entry zone touched (price=688.68) but 4h close 688.17 < entry_high 747.76; waiting for reclaim. |
| 2026-11-10 08:10:05 CST | RECLAIM_PENDING_SET | 692.39 | n/a | 0.00 | 0.00 | Entry zone touched (price=692.39) but 4h close 691.44 < entry_high 747.76; waiting for reclaim. |
| 2026-11-10 12:10:06 CST | RECLAIM_PENDING_SET | 689.43 | n/a | 0.00 | 0.00 | Entry zone touched (price=689.43) but 4h close 689.16 < entry_high 747.76; waiting for reclaim. |
| 2026-11-10 16:10:06 CST | RECLAIM_PENDING_SET | 690.32 | n/a | 0.00 | 0.00 | Entry zone touched (price=690.32) but 4h close 691.09 < entry_high 747.76; waiting for reclaim. |
| 2026-11-10 20:06:44 CST | RECLAIM_PENDING_SET | 688.15 | n/a | 0.00 | 0.00 | Entry zone touched (price=688.15) but 4h close 688.70 < entry_high 747.76; waiting for reclaim. |
| 2026-11-11 00:10:09 CST | RECLAIM_PENDING_SET | 677.60 | n/a | 0.00 | 0.00 | Entry zone touched (price=677.60) but 4h close 677.01 < entry_high 747.76; waiting for reclaim. |
| 2026-11-11 04:10:10 CST | RECLAIM_PENDING_SET | 674.58 | n/a | 0.00 | 0.00 | Entry zone touched (price=674.58) but 4h close 675.21 < entry_high 747.76; waiting for reclaim. |
| 2026-11-11 08:10:05 CST | RECLAIM_PENDING_SET | 680.40 | n/a | 0.00 | 0.00 | Entry zone touched (price=680.40) but 4h close 680.58 < entry_high 747.76; waiting for reclaim. |
| 2026-11-11 12:10:06 CST | RECLAIM_PENDING_SET | 683.48 | n/a | 0.00 | 0.00 | Entry zone touched (price=683.48) but 4h close 683.11 < entry_high 747.76; waiting for reclaim. |
| 2026-11-11 16:10:06 CST | RECLAIM_PENDING_SET | 681.98 | n/a | 0.00 | 0.00 | Entry zone touched (price=681.98) but 4h close 681.77 < entry_high 747.76; waiting for reclaim. |
| 2026-11-11 20:06:27 CST | RECLAIM_PENDING_SET | 679.67 | n/a | 0.00 | 0.00 | Entry zone touched (price=679.67) but 4h close 681.46 < entry_high 747.76; waiting for reclaim. |
| 2026-11-12 00:10:09 CST | RECLAIM_PENDING_SET | 685.17 | n/a | 0.00 | 0.00 | Entry zone touched (price=685.17) but 4h close 684.35 < entry_high 747.76; waiting for reclaim. |
| 2026-11-12 04:10:05 CST | RECLAIM_PENDING_SET | 686.42 | n/a | 0.00 | 0.00 | Entry zone touched (price=686.42) but 4h close 686.27 < entry_high 747.76; waiting for reclaim. |
| 2026-11-12 08:10:13 CST | RECLAIM_PENDING_SET | 678.94 | n/a | 0.00 | 0.00 | Entry zone touched (price=678.94) but 4h close 679.76 < entry_high 747.76; waiting for reclaim. |
| 2026-11-12 12:10:05 CST | RECLAIM_PENDING_SET | 678.38 | n/a | 0.00 | 0.00 | Entry zone touched (price=678.38) but 4h close 678.54 < entry_high 747.76; waiting for reclaim. |
| 2026-11-12 16:10:08 CST | RECLAIM_PENDING_SET | 674.55 | n/a | 0.00 | 0.00 | Entry zone touched (price=674.55) but 4h close 674.19 < entry_high 747.76; waiting for reclaim. |
| 2026-11-12 20:06:06 CST | RECLAIM_PENDING_SET | 664.32 | n/a | 0.00 | 0.00 | Entry zone touched (price=664.32) but 4h close 664.41 < entry_high 747.76; waiting for reclaim. |
| 2026-11-13 00:10:15 CST | RECLAIM_PENDING_SET | 658.76 | n/a | 0.00 | 0.00 | Entry zone touched (price=658.76) but 4h close 654.57 < entry_high 747.76; waiting for reclaim. |
| 2026-11-13 04:10:35 CST | RECLAIM_PENDING_SET | 655.47 | n/a | 0.00 | 0.00 | Entry zone touched (price=655.47) but 4h close 655.90 < entry_high 747.76; waiting for reclaim. |
| 2026-11-13 08:10:05 CST | RECLAIM_PENDING_SET | 657.76 | n/a | 0.00 | 0.00 | Entry zone touched (price=657.76) but 4h close 656.97 < entry_high 747.76; waiting for reclaim. |
| 2026-11-13 12:10:16 CST | RECLAIM_PENDING_SET | 634.98 | n/a | 0.00 | 0.00 | Entry zone touched (price=634.98) but 4h close 633.45 < entry_high 747.76; waiting for reclaim. |
| 2026-11-13 16:10:09 CST | RECLAIM_PENDING_SET | 630.03 | n/a | 0.00 | 0.00 | Entry zone touched (price=630.03) but 4h close 630.00 < entry_high 747.76; waiting for reclaim. |
| 2026-11-13 20:07:11 CST | RECLAIM_PENDING_SET | 639.35 | n/a | 0.00 | 0.00 | Entry zone touched (price=639.35) but 4h close 639.30 < entry_high 747.76; waiting for reclaim. |
| 2026-11-14 00:10:11 CST | RECLAIM_PENDING_SET | 633.17 | n/a | 0.00 | 0.00 | Entry zone touched (price=633.17) but 4h close 634.04 < entry_high 747.76; waiting for reclaim. |
| 2026-11-14 04:10:05 CST | RECLAIM_PENDING_SET | 638.83 | n/a | 0.00 | 0.00 | Entry zone touched (price=638.83) but 4h close 638.62 < entry_high 747.76; waiting for reclaim. |
| 2026-11-14 08:10:05 CST | RECLAIM_PENDING_SET | 631.72 | n/a | 0.00 | 0.00 | Entry zone touched (price=631.72) but 4h close 630.31 < entry_high 747.76; waiting for reclaim. |
| 2026-11-14 12:10:09 CST | RECLAIM_PENDING_SET | 615.33 | n/a | 0.00 | 0.00 | Entry zone touched (price=615.33) but 4h close 615.90 < entry_high 747.76; waiting for reclaim. |
| 2026-11-14 16:10:07 CST | RECLAIM_PENDING_SET | 616.90 | n/a | 0.00 | 0.00 | Entry zone touched (price=616.90) but 4h close 615.95 < entry_high 747.76; waiting for reclaim. |
| 2026-11-14 20:06:40 CST | RECLAIM_PENDING_SET | 616.20 | n/a | 0.00 | 0.00 | Entry zone touched (price=616.20) but 4h close 617.20 < entry_high 747.76; waiting for reclaim. |
| 2026-11-15 00:10:45 CST | RECLAIM_PENDING_SET | 592.20 | n/a | 0.00 | 0.00 | Entry zone touched (price=592.20) but 4h close 598.56 < entry_high 747.76; waiting for reclaim. |
| 2026-11-15 04:10:06 CST | RECLAIM_PENDING_SET | 589.71 | n/a | 0.00 | 0.00 | Entry zone touched (price=589.71) but 4h close 590.29 < entry_high 747.76; waiting for reclaim. |
| 2026-11-15 08:10:05 CST | RECLAIM_PENDING_SET | 581.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=581.00) but 4h close 581.90 < entry_high 747.76; waiting for reclaim. |
| 2026-11-15 12:10:05 CST | RECLAIM_PENDING_SET | 593.12 | n/a | 0.00 | 0.00 | Entry zone touched (price=593.12) but 4h close 594.32 < entry_high 747.76; waiting for reclaim. |
| 2026-11-15 16:10:07 CST | RECLAIM_PENDING_SET | 587.24 | n/a | 0.00 | 0.00 | Entry zone touched (price=587.24) but 4h close 586.78 < entry_high 747.76; waiting for reclaim. |
| 2026-11-15 20:07:06 CST | RECLAIM_PENDING_SET | 596.03 | n/a | 0.00 | 0.00 | Entry zone touched (price=596.03) but 4h close 595.87 < entry_high 747.76; waiting for reclaim. |
| 2026-11-16 00:10:08 CST | RECLAIM_PENDING_SET | 590.28 | n/a | 0.00 | 0.00 | Entry zone touched (price=590.28) but 4h close 590.59 < entry_high 747.76; waiting for reclaim. |
| 2026-11-16 04:11:23 CST | RECLAIM_PENDING_SET | 589.91 | n/a | 0.00 | 0.00 | Entry zone touched (price=589.91) but 4h close 591.49 < entry_high 747.76; waiting for reclaim. |
| 2026-11-16 08:10:03 CST | API_DELAY_SKIPPED | 589.91 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error _ssl.c:993: The handshake operation timed out> |
| 2026-11-16 12:10:39 CST | RECLAIM_PENDING_SET | 590.80 | n/a | 0.00 | 0.00 | Entry zone touched (price=590.80) but 4h close 594.14 < entry_high 747.76; waiting for reclaim. |
| 2026-11-16 16:10:13 CST | RECLAIM_PENDING_SET | 590.60 | n/a | 0.00 | 0.00 | Entry zone touched (price=590.60) but 4h close 592.81 < entry_high 747.76; waiting for reclaim. |
| 2026-11-16 20:07:07 CST | RECLAIM_PENDING_SET | 588.94 | n/a | 0.00 | 0.00 | Entry zone touched (price=588.94) but 4h close 589.93 < entry_high 747.76; waiting for reclaim. |
| 2026-11-17 00:10:11 CST | RECLAIM_PENDING_SET | 586.74 | n/a | 0.00 | 0.00 | Entry zone touched (price=586.74) but 4h close 587.09 < entry_high 747.76; waiting for reclaim. |
| 2026-11-17 04:10:05 CST | RECLAIM_PENDING_SET | 592.72 | n/a | 0.00 | 0.00 | Entry zone touched (price=592.72) but 4h close 592.28 < entry_high 747.76; waiting for reclaim. |
| 2026-11-17 08:10:06 CST | RECLAIM_PENDING_SET | 591.18 | n/a | 0.00 | 0.00 | Entry zone touched (price=591.18) but 4h close 591.23 < entry_high 747.76; waiting for reclaim. |
| 2026-11-17 12:10:05 CST | RECLAIM_PENDING_SET | 593.62 | n/a | 0.00 | 0.00 | Entry zone touched (price=593.62) but 4h close 594.48 < entry_high 747.76; waiting for reclaim. |
| 2026-11-17 16:10:03 CST | API_DELAY_SKIPPED | 593.62 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-11-17 20:10:06 CST | RECLAIM_PENDING_SET | 593.40 | n/a | 0.00 | 0.00 | Entry zone touched (price=593.40) but 4h close 594.59 < entry_high 747.76; waiting for reclaim. |
| 2026-11-18 00:10:09 CST | RECLAIM_PENDING_SET | 589.60 | n/a | 0.00 | 0.00 | Entry zone touched (price=589.60) but 4h close 587.61 < entry_high 747.76; waiting for reclaim. |
| 2026-11-18 04:10:05 CST | RECLAIM_PENDING_SET | 587.78 | n/a | 0.00 | 0.00 | Entry zone touched (price=587.78) but 4h close 587.91 < entry_high 747.76; waiting for reclaim. |
| 2026-11-18 08:10:06 CST | RECLAIM_PENDING_SET | 597.61 | n/a | 0.00 | 0.00 | Entry zone touched (price=597.61) but 4h close 597.47 < entry_high 747.76; waiting for reclaim. |
| 2026-11-18 12:10:06 CST | RECLAIM_PENDING_SET | 591.97 | n/a | 0.00 | 0.00 | Entry zone touched (price=591.97) but 4h close 591.81 < entry_high 747.76; waiting for reclaim. |
| 2026-11-18 16:10:48 CST | RECLAIM_PENDING_SET | 592.38 | n/a | 0.00 | 0.00 | Entry zone touched (price=592.38) but 4h close 593.73 < entry_high 747.76; waiting for reclaim. |
| 2026-11-18 20:08:39 CST | RECLAIM_PENDING_SET | 589.87 | n/a | 0.00 | 0.00 | Entry zone touched (price=589.87) but 4h close 589.80 < entry_high 747.76; waiting for reclaim. |
| 2026-11-19 00:10:08 CST | RECLAIM_PENDING_SET | 581.95 | n/a | 0.00 | 0.00 | Entry zone touched (price=581.95) but 4h close 582.37 < entry_high 747.76; waiting for reclaim. |
| 2026-11-19 04:10:05 CST | RECLAIM_PENDING_SET | 579.60 | n/a | 0.00 | 0.00 | Entry zone touched (price=579.60) but 4h close 579.07 < entry_high 747.76; waiting for reclaim. |
| 2026-11-19 08:10:06 CST | RECLAIM_PENDING_SET | 580.76 | n/a | 0.00 | 0.00 | Entry zone touched (price=580.76) but 4h close 582.71 < entry_high 747.76; waiting for reclaim. |
| 2026-11-19 12:10:37 CST | RECLAIM_PENDING_SET | 585.49 | n/a | 0.00 | 0.00 | Entry zone touched (price=585.49) but 4h close 584.05 < entry_high 747.76; waiting for reclaim. |
| 2026-11-19 16:10:07 CST | RECLAIM_PENDING_SET | 589.59 | n/a | 0.00 | 0.00 | Entry zone touched (price=589.59) but 4h close 589.73 < entry_high 747.76; waiting for reclaim. |
| 2026-11-19 20:06:40 CST | RECLAIM_PENDING_SET | 591.58 | n/a | 0.00 | 0.00 | Entry zone touched (price=591.58) but 4h close 592.49 < entry_high 747.76; waiting for reclaim. |
| 2026-11-20 00:10:07 CST | RECLAIM_PENDING_SET | 586.45 | n/a | 0.00 | 0.00 | Entry zone touched (price=586.45) but 4h close 586.52 < entry_high 747.76; waiting for reclaim. |
| 2026-11-20 04:10:05 CST | RECLAIM_PENDING_SET | 582.19 | n/a | 0.00 | 0.00 | Entry zone touched (price=582.19) but 4h close 582.86 < entry_high 747.76; waiting for reclaim. |
| 2026-11-20 08:10:05 CST | RECLAIM_PENDING_SET | 581.27 | n/a | 0.00 | 0.00 | Entry zone touched (price=581.27) but 4h close 580.25 < entry_high 747.76; waiting for reclaim. |
| 2026-11-20 12:10:05 CST | RECLAIM_PENDING_SET | 570.76 | n/a | 0.00 | 0.00 | Entry zone touched (price=570.76) but 4h close 574.96 < entry_high 747.76; waiting for reclaim. |
| 2026-11-20 16:10:06 CST | RECLAIM_PENDING_SET | 573.22 | n/a | 0.00 | 0.00 | Entry zone touched (price=573.22) but 4h close 572.02 < entry_high 747.76; waiting for reclaim. |
| 2026-11-20 20:06:24 CST | RECLAIM_PENDING_SET | 567.55 | n/a | 0.00 | 0.00 | Entry zone touched (price=567.55) but 4h close 570.24 < entry_high 747.76; waiting for reclaim. |
| 2026-11-21 00:10:05 CST | RECLAIM_PENDING_SET | 548.13 | n/a | 0.00 | 0.00 | Entry zone touched (price=548.13) but 4h close 546.75 < entry_high 747.76; waiting for reclaim. |
| 2026-11-22 17:32:07 CST | RECLAIM_PENDING_SET | 547.49 | n/a | 0.00 | 0.00 | Entry zone touched (price=547.49) but 4h close 540.72 < entry_high 747.76; waiting for reclaim. |
| 2026-11-22 20:06:00 CST | RECLAIM_PENDING_SET | 553.59 | n/a | 0.00 | 0.00 | Entry zone touched (price=553.59) but 4h close 552.94 < entry_high 747.76; waiting for reclaim. |
| 2026-11-23 21:07:25 CST | RECLAIM_PENDING_SET | 556.29 | n/a | 0.00 | 0.00 | Entry zone touched (price=556.29) but 4h close 556.69 < entry_high 747.76; waiting for reclaim. |
| 2026-11-24 00:10:03 CST | API_DELAY_SKIPPED | 556.29 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 04:10:02 CST | API_DELAY_SKIPPED | 556.29 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 08:10:02 CST | API_DELAY_SKIPPED | 556.29 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 12:10:02 CST | API_DELAY_SKIPPED | 556.29 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 16:10:02 CST | API_DELAY_SKIPPED | 556.29 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-25 00:10:23 CST | RECLAIM_PENDING_SET | 546.15 | n/a | 0.00 | 0.00 | Entry zone touched (price=546.15) but 4h close 546.00 < entry_high 747.76; waiting for reclaim. |
| 2026-11-25 20:10:31 CST | RECLAIM_PENDING_SET | 538.59 | n/a | 0.00 | 0.00 | Entry zone touched (price=538.59) but 4h close 538.94 < entry_high 747.76; waiting for reclaim. |
| 2026-11-26 00:10:28 CST | RECLAIM_PENDING_SET | 537.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=537.00) but 4h close 537.16 < entry_high 747.76; waiting for reclaim. |
| 2026-11-26 04:10:20 CST | RECLAIM_PENDING_SET | 551.90 | n/a | 0.00 | 0.00 | Entry zone touched (price=551.90) but 4h close 552.16 < entry_high 747.76; waiting for reclaim. |
| 2026-11-26 08:10:20 CST | RECLAIM_PENDING_SET | 555.24 | n/a | 0.00 | 0.00 | Entry zone touched (price=555.24) but 4h close 554.03 < entry_high 747.76; waiting for reclaim. |
| 2026-11-26 12:10:21 CST | RECLAIM_PENDING_SET | 559.62 | n/a | 0.00 | 0.00 | Entry zone touched (price=559.62) but 4h close 558.87 < entry_high 747.76; waiting for reclaim. |
| 2026-11-26 20:12:22 CST | RECLAIM_PENDING_SET | 551.95 | n/a | 0.00 | 0.00 | Entry zone touched (price=551.95) but 4h close 551.87 < entry_high 747.76; waiting for reclaim. |
| 2026-11-27 00:10:26 CST | RECLAIM_PENDING_SET | 551.90 | n/a | 0.00 | 0.00 | Entry zone touched (price=551.90) but 4h close 550.77 < entry_high 747.76; waiting for reclaim. |
| 2026-11-27 04:10:21 CST | RECLAIM_PENDING_SET | 555.75 | n/a | 0.00 | 0.00 | Entry zone touched (price=555.75) but 4h close 554.85 < entry_high 747.76; waiting for reclaim. |
| 2026-11-27 08:10:05 CST | RECLAIM_PENDING_SET | 554.16 | n/a | 0.00 | 0.00 | Entry zone touched (price=554.16) but 4h close 554.21 < entry_high 747.76; waiting for reclaim. |
| 2026-11-27 12:10:05 CST | RECLAIM_PENDING_SET | 562.57 | n/a | 0.00 | 0.00 | Entry zone touched (price=562.57) but 4h close 562.59 < entry_high 747.76; waiting for reclaim. |
| 2026-11-27 16:10:06 CST | RECLAIM_PENDING_SET | 566.42 | n/a | 0.00 | 0.00 | Entry zone touched (price=566.42) but 4h close 565.09 < entry_high 747.76; waiting for reclaim. |
| 2026-11-27 20:06:21 CST | RECLAIM_PENDING_SET | 563.82 | n/a | 0.00 | 0.00 | Entry zone touched (price=563.82) but 4h close 564.06 < entry_high 747.76; waiting for reclaim. |
| 2026-11-28 00:10:07 CST | RECLAIM_PENDING_SET | 553.99 | n/a | 0.00 | 0.00 | Entry zone touched (price=553.99) but 4h close 554.11 < entry_high 747.76; waiting for reclaim. |
| 2026-11-28 04:10:04 CST | RECLAIM_PENDING_SET | 553.53 | n/a | 0.00 | 0.00 | Entry zone touched (price=553.53) but 4h close 554.04 < entry_high 747.76; waiting for reclaim. |
| 2026-11-28 08:10:04 CST | RECLAIM_PENDING_SET | 555.67 | n/a | 0.00 | 0.00 | Entry zone touched (price=555.67) but 4h close 554.72 < entry_high 747.76; waiting for reclaim. |
| 2026-11-28 12:10:05 CST | RECLAIM_PENDING_SET | 555.62 | n/a | 0.00 | 0.00 | Entry zone touched (price=555.62) but 4h close 555.36 < entry_high 747.76; waiting for reclaim. |
| 2026-11-28 16:10:07 CST | RECLAIM_PENDING_SET | 552.09 | n/a | 0.00 | 0.00 | Entry zone touched (price=552.09) but 4h close 552.14 < entry_high 747.76; waiting for reclaim. |
| 2026-11-28 20:06:59 CST | RECLAIM_PENDING_SET | 550.36 | n/a | 0.00 | 0.00 | Entry zone touched (price=550.36) but 4h close 549.54 < entry_high 747.76; waiting for reclaim. |
| 2026-11-29 00:10:10 CST | RECLAIM_PENDING_SET | 552.22 | n/a | 0.00 | 0.00 | Entry zone touched (price=552.22) but 4h close 552.49 < entry_high 747.76; waiting for reclaim. |
| 2026-11-29 04:10:05 CST | RECLAIM_PENDING_SET | 550.42 | n/a | 0.00 | 0.00 | Entry zone touched (price=550.42) but 4h close 550.47 < entry_high 747.76; waiting for reclaim. |
| 2026-11-29 08:10:05 CST | RECLAIM_PENDING_SET | 552.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=552.01) but 4h close 552.27 < entry_high 747.76; waiting for reclaim. |
| 2026-11-29 12:10:06 CST | RECLAIM_PENDING_SET | 551.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=551.01) but 4h close 550.88 < entry_high 747.76; waiting for reclaim. |
| 2026-11-29 16:10:07 CST | RECLAIM_PENDING_SET | 551.24 | n/a | 0.00 | 0.00 | Entry zone touched (price=551.24) but 4h close 551.08 < entry_high 747.76; waiting for reclaim. |
| 2026-11-29 20:06:11 CST | RECLAIM_PENDING_SET | 547.21 | n/a | 0.00 | 0.00 | Entry zone touched (price=547.21) but 4h close 547.70 < entry_high 747.76; waiting for reclaim. |
| 2026-11-30 00:10:12 CST | RECLAIM_PENDING_SET | 551.44 | n/a | 0.00 | 0.00 | Entry zone touched (price=551.44) but 4h close 552.45 < entry_high 747.76; waiting for reclaim. |
| 2026-11-30 04:10:04 CST | RECLAIM_PENDING_SET | 558.20 | n/a | 0.00 | 0.00 | Entry zone touched (price=558.20) but 4h close 558.22 < entry_high 747.76; waiting for reclaim. |
| 2026-11-30 08:10:05 CST | RECLAIM_PENDING_SET | 556.02 | n/a | 0.00 | 0.00 | Entry zone touched (price=556.02) but 4h close 555.10 < entry_high 747.76; waiting for reclaim. |
| 2026-11-30 12:10:05 CST | RECLAIM_PENDING_SET | 558.34 | n/a | 0.00 | 0.00 | Entry zone touched (price=558.34) but 4h close 558.89 < entry_high 747.76; waiting for reclaim. |
| 2026-11-30 16:10:06 CST | RECLAIM_PENDING_SET | 555.06 | n/a | 0.00 | 0.00 | Entry zone touched (price=555.06) but 4h close 555.14 < entry_high 747.76; waiting for reclaim. |
| 2026-11-30 20:06:10 CST | RECLAIM_PENDING_SET | 551.27 | n/a | 0.00 | 0.00 | Entry zone touched (price=551.27) but 4h close 552.22 < entry_high 747.76; waiting for reclaim. |
| 2026-12-01 00:10:12 CST | RECLAIM_PENDING_SET | 551.05 | n/a | 0.00 | 0.00 | Entry zone touched (price=551.05) but 4h close 550.84 < entry_high 747.76; waiting for reclaim. |
| 2026-12-01 04:10:09 CST | RECLAIM_PENDING_SET | 545.45 | n/a | 0.00 | 0.00 | Entry zone touched (price=545.45) but 4h close 546.18 < entry_high 747.76; waiting for reclaim. |
| 2026-12-01 08:10:09 CST | RECLAIM_PENDING_SET | 553.51 | n/a | 0.00 | 0.00 | Entry zone touched (price=553.51) but 4h close 554.72 < entry_high 747.76; waiting for reclaim. |
| 2026-12-01 12:10:04 CST | RECLAIM_PENDING_SET | 565.53 | n/a | 0.00 | 0.00 | Entry zone touched (price=565.53) but 4h close 565.90 < entry_high 747.76; waiting for reclaim. |
| 2026-12-01 16:10:09 CST | RECLAIM_PENDING_SET | 562.75 | n/a | 0.00 | 0.00 | Entry zone touched (price=562.75) but 4h close 563.17 < entry_high 747.76; waiting for reclaim. |
| 2026-12-01 20:06:52 CST | RECLAIM_PENDING_SET | 564.89 | n/a | 0.00 | 0.00 | Entry zone touched (price=564.89) but 4h close 564.72 < entry_high 747.76; waiting for reclaim. |
| 2026-12-02 00:10:05 CST | RECLAIM_PENDING_SET | 563.25 | n/a | 0.00 | 0.00 | Entry zone touched (price=563.25) but 4h close 563.11 < entry_high 747.76; waiting for reclaim. |
| 2026-12-02 04:10:04 CST | RECLAIM_PENDING_SET | 562.29 | n/a | 0.00 | 0.00 | Entry zone touched (price=562.29) but 4h close 562.69 < entry_high 747.76; waiting for reclaim. |
| 2026-12-02 08:10:04 CST | RECLAIM_PENDING_SET | 567.37 | n/a | 0.00 | 0.00 | Entry zone touched (price=567.37) but 4h close 565.92 < entry_high 747.76; waiting for reclaim. |
| 2026-12-02 12:10:04 CST | RECLAIM_PENDING_SET | 565.64 | n/a | 0.00 | 0.00 | Entry zone touched (price=565.64) but 4h close 565.47 < entry_high 747.76; waiting for reclaim. |
| 2026-12-02 16:10:05 CST | RECLAIM_PENDING_SET | 571.45 | n/a | 0.00 | 0.00 | Entry zone touched (price=571.45) but 4h close 569.50 < entry_high 747.76; waiting for reclaim. |
| 2026-12-02 20:06:06 CST | RECLAIM_PENDING_SET | 564.91 | n/a | 0.00 | 0.00 | Entry zone touched (price=564.91) but 4h close 565.26 < entry_high 747.76; waiting for reclaim. |
| 2026-12-03 00:10:07 CST | RECLAIM_PENDING_SET | 563.50 | n/a | 0.00 | 0.00 | Entry zone touched (price=563.50) but 4h close 562.80 < entry_high 747.76; waiting for reclaim. |
| 2026-12-03 12:10:06 CST | RECLAIM_PENDING_SET | 562.57 | n/a | 0.00 | 0.00 | Entry zone touched (price=562.57) but 4h close 562.82 < entry_high 747.76; waiting for reclaim. |
| 2026-12-03 16:10:06 CST | RECLAIM_PENDING_SET | 536.55 | n/a | 0.00 | 0.00 | Entry zone touched (price=536.55) but 4h close 536.02 < entry_high 747.76; waiting for reclaim. |
| 2026-12-03 20:06:09 CST | RECLAIM_PENDING_SET | 508.69 | n/a | 0.00 | 0.00 | Entry zone touched (price=508.69) but 4h close 511.10 < entry_high 747.76; waiting for reclaim. |
| 2026-12-04 00:10:12 CST | RECLAIM_PENDING_SET | 527.55 | n/a | 0.00 | 0.00 | Entry zone touched (price=527.55) but 4h close 525.50 < entry_high 747.76; waiting for reclaim. |

### SUIUSDT `76b257687bae`

- 当前状态：`ARCHIVED`
- 来源扫描：`6da7db425dbd` rank 1

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-09-05 20:06:06 CST | PLAN_CREATED | 0.78590 | n/a | 0.00 | 0.00 | Imported rank 1 from scan 6da7db425dbd; entry zone 0.76708616-0.77871005. |
| 2026-09-06 20:13:07 CST | ARCHIVED | 0.79490 | n/a | 0.00 | 0.00 | Archived because scan 23537861af20 created a newer WATCHING plan for SUIUSDT. |

### SOLUSDT `d058835e1b0f`

- 当前状态：`STOPPED`
- 来源扫描：`637752924d13` rank 1

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-08-28 20:06:24 CST | PLAN_CREATED | 105.92 | n/a | 0.00 | 0.00 | Imported rank 1 from scan 637752924d13; entry zone 102.90071-104.59832. |
| 2026-09-03 20:17:47 CST | RECLAIM_PENDING_SET | 100.95 | n/a | 0.00 | 0.00 | Entry zone touched (price=100.95) but 4h close 100.81 < entry_high 104.60; waiting for reclaim. |
| 2026-09-04 00:10:04 CST | RECLAIM_CONFIRMED_ENTERED | 104.48 | 9.13 | 0.00 | 0.00 | Paper entry triggered at 104.48; quantity 9.1288769. |
| 2026-09-09 00:10:03 CST | API_DELAY_SKIPPED | 102.62 | 9.13 | 0.00 | -16.98 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 04:10:05 CST | API_DELAY_SKIPPED | 102.62 | 9.13 | 0.00 | -16.98 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 08:10:03 CST | API_DELAY_SKIPPED | 102.62 | 9.13 | 0.00 | -16.98 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 12:10:02 CST | API_DELAY_SKIPPED | 102.62 | 9.13 | 0.00 | -16.98 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 16:10:03 CST | API_DELAY_SKIPPED | 102.62 | 9.13 | 0.00 | -16.98 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-10-09 04:10:03 CST | API_DELAY_SKIPPED | 108.69 | 9.13 | 0.00 | 38.43 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-10-09 16:10:03 CST | API_DELAY_SKIPPED | 110.55 | 9.13 | 0.00 | 55.41 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-11-03 00:10:03 CST | STOPPED | 93.5258 | 9.13 | -100.00 | 0.00 | Stop loss hit at 93.52575. |

### BTCUSDT `5ff6dab72dfa`

- 当前状态：`STOPPED`
- 来源扫描：`637752924d13` rank 2

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-08-28 20:06:24 CST | PLAN_CREATED | 79,611.74 | n/a | 0.00 | 0.00 | Imported rank 2 from scan 637752924d13; entry zone 79333.435-79814.717. |
| 2026-08-28 20:06:29 CST | RECLAIM_PENDING_SET | 79,668.66 | n/a | 0.00 | 0.00 | Entry zone touched (price=79,668.66) but 4h close 79,604.13 < entry_high 79,814.72; waiting for reclaim. |
| 2026-09-03 20:17:48 CST | RECLAIM_PENDING_SET | 78,070.01 | n/a | 0.00 | 0.00 | Entry zone touched (price=78,070.01) but 4h close 77,948.39 < entry_high 79,814.72; waiting for reclaim. |
| 2026-09-05 00:12:09 CST | RECLAIM_PENDING_SET | 79,458.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=79,458.00) but 4h close 79,429.33 < entry_high 79,814.72; waiting for reclaim. |
| 2026-09-05 08:10:14 CST | RECLAIM_PENDING_SET | 79,649.99 | n/a | 0.00 | 0.00 | Entry zone touched (price=79,649.99) but 4h close 79,660.77 < entry_high 79,814.72; waiting for reclaim. |
| 2026-09-05 12:10:32 CST | RECLAIM_PENDING_SET | 79,547.28 | n/a | 0.00 | 0.00 | Entry zone touched (price=79,547.28) but 4h close 79,582.00 < entry_high 79,814.72; waiting for reclaim. |
| 2026-09-05 16:10:11 CST | RECLAIM_PENDING_SET | 79,645.29 | n/a | 0.00 | 0.00 | Entry zone touched (price=79,645.29) but 4h close 79,709.96 < entry_high 79,814.72; waiting for reclaim. |
| 2026-09-05 20:06:10 CST | RECLAIM_PENDING_SET | 79,654.20 | n/a | 0.00 | 0.00 | Entry zone touched (price=79,654.20) but 4h close 79,609.28 < entry_high 79,814.72; waiting for reclaim. |
| 2026-09-07 00:10:31 CST | RECLAIM_PENDING_SET | 79,631.20 | n/a | 0.00 | 0.00 | Entry zone touched (price=79,631.20) but 4h close 79,716.50 < entry_high 79,814.72; waiting for reclaim. |
| 2026-09-07 04:10:03 CST | RECLAIM_CONFIRMED_ENTERED | 79,776.60 | 0.03 | 0.00 | 0.00 | Paper entry triggered at 79776.6; quantity 0.030225098. |
| 2026-09-09 00:10:03 CST | API_DELAY_SKIPPED | 78,347.44 | 0.03 | 0.00 | -43.20 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 04:10:05 CST | API_DELAY_SKIPPED | 78,347.44 | 0.03 | 0.00 | -43.20 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 08:10:03 CST | API_DELAY_SKIPPED | 78,347.44 | 0.03 | 0.00 | -43.20 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 12:10:02 CST | API_DELAY_SKIPPED | 78,347.44 | 0.03 | 0.00 | -43.20 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 16:10:03 CST | API_DELAY_SKIPPED | 78,347.44 | 0.03 | 0.00 | -43.20 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-22 04:10:03 CST | TP1_EMA_TRAILING_ACTIVATED | 81,840.20 | 0.03 | 0.00 | 209.35 | EMA20 trailing stop activated at 81840.197. |
| 2026-09-22 04:10:03 CST | TP1_HIT | 85,786.05 | 0.03 | 0.00 | 209.35 | TP1 hit at 85786.045; trade remains open. |
| 2026-09-22 08:10:04 CST | TP1_EMA_TRAILING_RAISED | 82,383.23 | 0.03 | 0.00 | 198.57 | EMA20 trailing stop raised from 81840.197 to 82383.227. |
| 2026-09-22 12:10:06 CST | TP1_EMA_TRAILING_RAISED | 82,674.77 | 0.03 | 0.00 | 176.50 | EMA20 trailing stop raised from 82383.227 to 82674.768. |
| 2026-09-22 16:10:03 CST | TP1_EMA_TRAILING_RAISED | 82,883.83 | 0.03 | 0.00 | 172.93 | EMA20 trailing stop raised from 82674.768 to 82883.834. |
| 2026-09-22 20:07:07 CST | TP1_EMA_TRAILING_RAISED | 83,134.24 | 0.03 | 0.00 | 187.98 | EMA20 trailing stop raised from 82883.834 to 83134.239. |
| 2026-09-23 00:10:03 CST | TP1_EMA_TRAILING_RAISED | 83,335.13 | 0.03 | 0.00 | 196.20 | EMA20 trailing stop raised from 83134.239 to 83335.127. |
| 2026-09-23 04:10:03 CST | TP1_EMA_TRAILING_RAISED | 83,526.73 | 0.03 | 0.00 | 194.94 | EMA20 trailing stop raised from 83335.127 to 83526.727. |
| 2026-09-23 08:10:03 CST | TP1_EMA_TRAILING_RAISED | 83,737.26 | 0.03 | 0.00 | 195.20 | EMA20 trailing stop raised from 83526.727 to 83737.261. |
| 2026-09-23 12:10:05 CST | TP1_EMA_TRAILING_RAISED | 83,961.26 | 0.03 | 0.00 | 213.62 | EMA20 trailing stop raised from 83737.261 to 83961.259. |
| 2026-09-23 16:10:03 CST | TP1_EMA_TRAILING_RAISED | 84,112.48 | 0.03 | 0.00 | 193.95 | EMA20 trailing stop raised from 83961.259 to 84112.483. |
| 2026-09-23 20:06:31 CST | TP1_EMA_TRAILING_RAISED | 84,220.94 | 0.03 | 0.00 | 173.32 | EMA20 trailing stop raised from 84112.483 to 84220.943. |
| 2026-09-24 12:10:03 CST | EMA_TRAILING_STOPPED | 84,250.98 | 0.03 | 135.24 | 0.00 | EMA20 trailing stop hit at 84250.979. |
| 2026-09-24 12:10:03 CST | TP1_EMA_TRAILING_RAISED | 84,250.98 | 0.03 | 135.24 | 0.00 | EMA20 trailing stop raised from 84220.943 to 84250.979. |

### LINKUSDT `fb831c92566e`

- 当前状态：`WATCHING`
- 来源扫描：`637752924d13` rank 3

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-08-28 20:06:24 CST | PLAN_CREATED | 11.7830 | n/a | 0.00 | 0.00 | Imported rank 3 from scan 637752924d13; entry zone 11.671214-11.817168. |
| 2026-08-28 20:06:30 CST | RECLAIM_PENDING_SET | 11.7910 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.7910) but 4h close 11.7820 < entry_high 11.8172; waiting for reclaim. |
| 2026-09-03 20:17:49 CST | RECLAIM_PENDING_SET | 11.2960 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.2960) but 4h close 11.2720 < entry_high 11.8172; waiting for reclaim. |
| 2026-09-04 00:10:48 CST | RECLAIM_PENDING_SET | 11.7160 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.7160) but 4h close 11.7820 < entry_high 11.8172; waiting for reclaim. |
| 2026-09-05 00:12:40 CST | RECLAIM_PENDING_SET | 11.6670 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.6670) but 4h close 11.6570 < entry_high 11.8172; waiting for reclaim. |
| 2026-09-05 04:10:23 CST | RECLAIM_PENDING_SET | 11.7090 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.7090) but 4h close 11.7120 < entry_high 11.8172; waiting for reclaim. |
| 2026-09-05 08:10:14 CST | RECLAIM_PENDING_SET | 11.6210 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.6210) but 4h close 11.6320 < entry_high 11.8172; waiting for reclaim. |
| 2026-09-05 12:10:32 CST | RECLAIM_PENDING_SET | 11.6530 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.6530) but 4h close 11.6690 < entry_high 11.8172; waiting for reclaim. |
| 2026-09-05 16:10:11 CST | RECLAIM_PENDING_SET | 11.7280 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.7280) but 4h close 11.7420 < entry_high 11.8172; waiting for reclaim. |
| 2026-09-05 20:06:10 CST | RECLAIM_PENDING_SET | 11.7340 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.7340) but 4h close 11.7240 < entry_high 11.8172; waiting for reclaim. |
| 2026-09-09 00:10:03 CST | API_DELAY_SKIPPED | 12.6300 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 04:10:05 CST | API_DELAY_SKIPPED | 12.6300 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 08:10:03 CST | API_DELAY_SKIPPED | 12.6300 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 12:10:02 CST | API_DELAY_SKIPPED | 12.6300 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 16:10:03 CST | API_DELAY_SKIPPED | 12.6300 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-10-09 04:10:03 CST | API_DELAY_SKIPPED | 12.4140 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-10-09 16:10:03 CST | API_DELAY_SKIPPED | 12.8510 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-10-19 00:10:06 CST | RECLAIM_PENDING_SET | 11.7490 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.7490) but 4h close 11.7710 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-19 04:10:05 CST | RECLAIM_PENDING_SET | 11.5910 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.5910) but 4h close 11.5680 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-24 16:10:10 CST | RECLAIM_PENDING_SET | 11.6790 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.6790) but 4h close 11.7160 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-24 20:06:29 CST | RECLAIM_PENDING_SET | 11.5840 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.5840) but 4h close 11.6020 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-25 00:10:09 CST | RECLAIM_PENDING_SET | 11.3720 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.3720) but 4h close 11.3880 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-25 04:10:05 CST | RECLAIM_PENDING_SET | 11.5850 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.5850) but 4h close 11.5420 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-25 08:10:06 CST | RECLAIM_PENDING_SET | 11.6090 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.6090) but 4h close 11.6250 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-25 12:10:05 CST | RECLAIM_PENDING_SET | 11.5910 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.5910) but 4h close 11.5840 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-25 16:10:05 CST | RECLAIM_PENDING_SET | 11.3900 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.3900) but 4h close 11.4050 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-25 20:06:12 CST | RECLAIM_PENDING_SET | 11.4060 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.4060) but 4h close 11.4100 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-26 00:10:14 CST | RECLAIM_PENDING_SET | 11.4270 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.4270) but 4h close 11.4310 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-26 04:10:05 CST | RECLAIM_PENDING_SET | 11.4770 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.4770) but 4h close 11.4910 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-26 08:10:05 CST | RECLAIM_PENDING_SET | 11.4810 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.4810) but 4h close 11.4560 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-26 12:10:10 CST | RECLAIM_PENDING_SET | 11.3360 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.3360) but 4h close 11.3300 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-26 16:10:08 CST | RECLAIM_PENDING_SET | 11.3000 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.3000) but 4h close 11.3570 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-26 20:06:14 CST | RECLAIM_PENDING_SET | 11.4620 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.4620) but 4h close 11.4780 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-27 00:10:06 CST | RECLAIM_PENDING_SET | 11.5020 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.5020) but 4h close 11.5340 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-27 04:10:05 CST | RECLAIM_PENDING_SET | 11.3720 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.3720) but 4h close 11.3820 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-27 08:10:05 CST | RECLAIM_PENDING_SET | 11.4110 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.4110) but 4h close 11.4060 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-27 12:10:04 CST | RECLAIM_PENDING_SET | 11.3210 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.3210) but 4h close 11.3380 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-27 16:10:05 CST | RECLAIM_PENDING_SET | 11.3820 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.3820) but 4h close 11.3770 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-27 20:05:37 CST | RECLAIM_PENDING_SET | 11.3100 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.3100) but 4h close 11.3230 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-28 00:10:08 CST | RECLAIM_PENDING_SET | 11.4530 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.4530) but 4h close 11.4570 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-28 04:10:05 CST | RECLAIM_PENDING_SET | 11.4760 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.4760) but 4h close 11.4890 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-28 08:10:05 CST | RECLAIM_PENDING_SET | 11.5640 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.5640) but 4h close 11.5830 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-28 12:10:05 CST | RECLAIM_PENDING_SET | 11.7180 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.7180) but 4h close 11.7520 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-28 16:10:05 CST | RECLAIM_PENDING_SET | 11.7690 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.7690) but 4h close 11.7810 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-28 20:05:57 CST | RECLAIM_PENDING_SET | 11.7220 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.7220) but 4h close 11.7680 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-29 00:10:08 CST | RECLAIM_PENDING_SET | 11.5470 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.5470) but 4h close 11.5710 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-29 12:10:07 CST | RECLAIM_PENDING_SET | 11.3710 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.3710) but 4h close 11.4000 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-29 16:10:07 CST | RECLAIM_PENDING_SET | 11.3910 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.3910) but 4h close 11.3670 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-29 20:06:11 CST | RECLAIM_PENDING_SET | 11.5830 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.5830) but 4h close 11.6240 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-30 04:10:05 CST | RECLAIM_PENDING_SET | 11.4980 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.4980) but 4h close 11.6940 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-30 08:10:05 CST | RECLAIM_PENDING_SET | 10.5820 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.5820) but 4h close 10.6200 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-30 12:10:06 CST | RECLAIM_PENDING_SET | 10.9560 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.9560) but 4h close 10.9650 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-30 16:10:07 CST | RECLAIM_PENDING_SET | 11.0310 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.0310) but 4h close 11.0520 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-30 20:06:22 CST | RECLAIM_PENDING_SET | 11.0970 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.0970) but 4h close 11.0850 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-31 00:10:07 CST | RECLAIM_PENDING_SET | 11.1430 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.1430) but 4h close 11.0600 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-31 04:10:05 CST | RECLAIM_PENDING_SET | 11.1650 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.1650) but 4h close 11.1400 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-31 08:10:05 CST | RECLAIM_PENDING_SET | 11.5270 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.5270) but 4h close 11.4650 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-31 12:10:08 CST | RECLAIM_PENDING_SET | 11.4780 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.4780) but 4h close 11.4810 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-31 16:10:07 CST | RECLAIM_PENDING_SET | 11.3900 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.3900) but 4h close 11.3900 < entry_high 11.8172; waiting for reclaim. |
| 2026-10-31 20:06:00 CST | RECLAIM_PENDING_SET | 11.5180 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.5180) but 4h close 11.5200 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-01 00:10:12 CST | RECLAIM_PENDING_SET | 11.6080 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.6080) but 4h close 11.5850 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-01 08:10:05 CST | RECLAIM_PENDING_SET | 11.6990 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.6990) but 4h close 11.6700 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-01 12:10:06 CST | RECLAIM_PENDING_SET | 11.5050 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.5050) but 4h close 11.5790 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-01 16:10:11 CST | RECLAIM_PENDING_SET | 11.7830 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.7830) but 4h close 11.7940 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-01 20:06:12 CST | RECLAIM_PENDING_SET | 11.7200 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.7200) but 4h close 11.7440 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-02 00:10:36 CST | RECLAIM_PENDING_SET | 11.5760 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.5760) but 4h close 11.6110 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-02 04:10:04 CST | RECLAIM_PENDING_SET | 11.3900 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.3900) but 4h close 11.3800 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-02 08:10:05 CST | RECLAIM_PENDING_SET | 11.3660 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.3660) but 4h close 11.3920 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-02 12:10:05 CST | RECLAIM_PENDING_SET | 11.3540 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.3540) but 4h close 11.3550 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-02 16:10:06 CST | RECLAIM_PENDING_SET | 11.3260 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.3260) but 4h close 11.3260 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-02 20:06:27 CST | RECLAIM_PENDING_SET | 11.2950 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.2950) but 4h close 11.2830 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-03 00:10:11 CST | RECLAIM_PENDING_SET | 11.2010 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.2010) but 4h close 11.2390 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-03 04:10:10 CST | RECLAIM_PENDING_SET | 11.0960 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.0960) but 4h close 11.1020 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-03 08:10:05 CST | RECLAIM_PENDING_SET | 11.1400 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.1400) but 4h close 11.1280 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-03 12:10:06 CST | RECLAIM_PENDING_SET | 11.1320 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.1320) but 4h close 11.1290 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-03 16:10:06 CST | RECLAIM_PENDING_SET | 11.0990 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.0990) but 4h close 11.0960 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-03 20:06:15 CST | RECLAIM_PENDING_SET | 11.1530 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.1530) but 4h close 11.1450 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-04 00:10:06 CST | RECLAIM_PENDING_SET | 11.1380 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.1380) but 4h close 11.1540 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-04 04:10:04 CST | RECLAIM_PENDING_SET | 11.0680 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.0680) but 4h close 11.0510 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-04 08:10:05 CST | RECLAIM_PENDING_SET | 11.0350 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.0350) but 4h close 11.0280 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-04 12:10:11 CST | RECLAIM_PENDING_SET | 10.8270 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.8270) but 4h close 10.7700 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-04 16:10:06 CST | RECLAIM_PENDING_SET | 11.1860 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.1860) but 4h close 11.1250 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-04 20:06:24 CST | RECLAIM_PENDING_SET | 11.1620 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.1620) but 4h close 11.1710 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-05 00:10:16 CST | RECLAIM_PENDING_SET | 11.6920 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.6920) but 4h close 11.5990 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-05 04:10:04 CST | RECLAIM_PENDING_SET | 11.3970 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.3970) but 4h close 11.3510 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-05 08:10:04 CST | RECLAIM_PENDING_SET | 11.4280 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.4280) but 4h close 11.4480 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-05 12:10:06 CST | RECLAIM_PENDING_SET | 11.5300 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.5300) but 4h close 11.5510 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-05 16:10:05 CST | RECLAIM_PENDING_SET | 11.5620 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.5620) but 4h close 11.5300 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-05 20:06:45 CST | RECLAIM_PENDING_SET | 11.4950 | n/a | 0.00 | 0.00 | Entry zone touched (price=11.4950) but 4h close 11.5370 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-06 00:10:09 CST | RECLAIM_PENDING_SET | 10.7430 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.7430) but 4h close 10.7150 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-06 04:10:12 CST | RECLAIM_PENDING_SET | 10.8130 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.8130) but 4h close 10.8560 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-06 08:10:04 CST | RECLAIM_PENDING_SET | 10.7310 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.7310) but 4h close 10.6770 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-06 12:10:09 CST | RECLAIM_PENDING_SET | 10.7980 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.7980) but 4h close 10.8510 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-06 16:10:09 CST | RECLAIM_PENDING_SET | 10.7440 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.7440) but 4h close 10.7430 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-06 20:08:11 CST | RECLAIM_PENDING_SET | 10.9140 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.9140) but 4h close 10.8760 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-07 00:10:08 CST | RECLAIM_PENDING_SET | 10.9000 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.9000) but 4h close 10.9690 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-07 04:10:04 CST | RECLAIM_PENDING_SET | 10.8790 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.8790) but 4h close 10.8640 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-07 08:10:05 CST | RECLAIM_PENDING_SET | 10.8470 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.8470) but 4h close 10.8600 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-07 12:10:10 CST | RECLAIM_PENDING_SET | 10.7880 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.7880) but 4h close 10.7960 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-07 16:10:07 CST | RECLAIM_PENDING_SET | 10.8870 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.8870) but 4h close 10.8850 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-07 20:05:47 CST | RECLAIM_PENDING_SET | 10.8030 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.8030) but 4h close 10.8300 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-08 00:10:05 CST | RECLAIM_PENDING_SET | 10.8410 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.8410) but 4h close 10.8510 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-08 04:10:04 CST | RECLAIM_PENDING_SET | 10.8310 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.8310) but 4h close 10.8370 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-08 08:10:04 CST | RECLAIM_PENDING_SET | 10.8230 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.8230) but 4h close 10.8370 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-08 12:10:06 CST | RECLAIM_PENDING_SET | 10.7840 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.7840) but 4h close 10.7830 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-08 16:10:04 CST | RECLAIM_PENDING_SET | 10.7320 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.7320) but 4h close 10.7540 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-08 20:05:31 CST | RECLAIM_PENDING_SET | 10.7910 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.7910) but 4h close 10.7880 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-09 00:10:06 CST | RECLAIM_PENDING_SET | 10.7240 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.7240) but 4h close 10.7470 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-09 04:10:23 CST | RECLAIM_PENDING_SET | 10.6710 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.6710) but 4h close 10.6790 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-09 08:10:04 CST | RECLAIM_PENDING_SET | 10.4550 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.4550) but 4h close 10.4110 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-09 12:10:06 CST | RECLAIM_PENDING_SET | 10.6080 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.6080) but 4h close 10.5830 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-09 16:10:06 CST | RECLAIM_PENDING_SET | 10.2800 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.2800) but 4h close 10.2770 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-09 20:06:13 CST | RECLAIM_PENDING_SET | 10.5770 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.5770) but 4h close 10.5200 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-10 00:10:07 CST | RECLAIM_PENDING_SET | 10.7420 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.7420) but 4h close 10.7910 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-10 04:10:08 CST | RECLAIM_PENDING_SET | 10.6780 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.6780) but 4h close 10.6840 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-10 08:10:04 CST | RECLAIM_PENDING_SET | 10.6590 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.6590) but 4h close 10.6630 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-10 12:10:05 CST | RECLAIM_PENDING_SET | 10.5890 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.5890) but 4h close 10.5730 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-10 16:10:05 CST | RECLAIM_PENDING_SET | 10.6390 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.6390) but 4h close 10.6430 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-10 20:06:44 CST | RECLAIM_PENDING_SET | 10.4390 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.4390) but 4h close 10.4610 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-11 00:10:09 CST | RECLAIM_PENDING_SET | 10.2830 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.2830) but 4h close 10.2630 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-11 04:10:10 CST | RECLAIM_PENDING_SET | 10.2970 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.2970) but 4h close 10.3070 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-11 08:10:05 CST | RECLAIM_PENDING_SET | 10.3370 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.3370) but 4h close 10.2960 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-11 12:10:06 CST | RECLAIM_PENDING_SET | 10.3930 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.3930) but 4h close 10.3880 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-11 16:10:06 CST | RECLAIM_PENDING_SET | 10.3680 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.3680) but 4h close 10.3530 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-11 20:06:27 CST | RECLAIM_PENDING_SET | 10.3700 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.3700) but 4h close 10.3980 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-12 00:10:08 CST | RECLAIM_PENDING_SET | 10.5070 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.5070) but 4h close 10.4960 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-12 04:10:04 CST | RECLAIM_PENDING_SET | 10.4650 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.4650) but 4h close 10.4670 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-12 08:10:13 CST | RECLAIM_PENDING_SET | 10.1540 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.1540) but 4h close 10.1900 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-12 12:10:05 CST | RECLAIM_PENDING_SET | 10.1230 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.1230) but 4h close 10.1130 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-12 16:10:08 CST | RECLAIM_PENDING_SET | 10.1160 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.1160) but 4h close 10.1090 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-12 20:06:06 CST | RECLAIM_PENDING_SET | 9.9890 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.9890) but 4h close 10.0000 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-13 00:10:13 CST | RECLAIM_PENDING_SET | 10.0290 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.0290) but 4h close 9.9690 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-13 04:10:35 CST | RECLAIM_PENDING_SET | 10.0480 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.0480) but 4h close 10.0540 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-13 08:10:05 CST | RECLAIM_PENDING_SET | 10.1500 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.1500) but 4h close 10.1490 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-13 12:10:15 CST | RECLAIM_PENDING_SET | 9.7340 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.7340) but 4h close 9.7390 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-13 16:10:08 CST | RECLAIM_PENDING_SET | 9.9140 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.9140) but 4h close 9.8830 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-13 20:07:11 CST | RECLAIM_PENDING_SET | 10.0100 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.0100) but 4h close 10.0060 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-14 00:10:10 CST | RECLAIM_PENDING_SET | 9.9350 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.9350) but 4h close 9.9330 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-14 04:10:04 CST | RECLAIM_PENDING_SET | 10.0370 | n/a | 0.00 | 0.00 | Entry zone touched (price=10.0370) but 4h close 10.0370 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-14 08:10:04 CST | RECLAIM_PENDING_SET | 9.8800 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.8800) but 4h close 9.8580 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-14 12:10:08 CST | RECLAIM_PENDING_SET | 9.5890 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.5890) but 4h close 9.5610 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-14 16:10:06 CST | RECLAIM_PENDING_SET | 9.5830 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.5830) but 4h close 9.5700 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-14 20:06:39 CST | RECLAIM_PENDING_SET | 9.6170 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.6170) but 4h close 9.6160 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-15 00:10:43 CST | RECLAIM_PENDING_SET | 9.1650 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.1650) but 4h close 9.2790 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-15 04:10:06 CST | RECLAIM_PENDING_SET | 9.0550 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.0550) but 4h close 9.0710 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-15 08:10:05 CST | RECLAIM_PENDING_SET | 8.8570 | n/a | 0.00 | 0.00 | Entry zone touched (price=8.8570) but 4h close 8.8850 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-15 12:10:05 CST | RECLAIM_PENDING_SET | 9.1040 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.1040) but 4h close 9.1190 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-15 16:10:06 CST | RECLAIM_PENDING_SET | 9.0470 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.0470) but 4h close 9.0380 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-15 20:07:06 CST | RECLAIM_PENDING_SET | 9.2430 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.2430) but 4h close 9.2330 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-16 00:10:07 CST | RECLAIM_PENDING_SET | 9.1880 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.1880) but 4h close 9.2050 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-16 04:11:23 CST | RECLAIM_PENDING_SET | 9.1950 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.1950) but 4h close 9.2380 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-16 08:10:03 CST | API_DELAY_SKIPPED | 9.1950 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error _ssl.c:993: The handshake operation timed out> |
| 2026-11-16 12:10:39 CST | RECLAIM_PENDING_SET | 9.1700 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.1700) but 4h close 9.2150 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-16 16:10:10 CST | RECLAIM_PENDING_SET | 9.1390 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.1390) but 4h close 9.1690 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-16 20:07:07 CST | RECLAIM_PENDING_SET | 9.1230 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.1230) but 4h close 9.1560 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-17 00:10:10 CST | RECLAIM_PENDING_SET | 9.1240 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.1240) but 4h close 9.1290 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-17 04:10:04 CST | RECLAIM_PENDING_SET | 9.2190 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.2190) but 4h close 9.2040 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-17 08:10:05 CST | RECLAIM_PENDING_SET | 9.1330 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.1330) but 4h close 9.1420 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-17 12:10:05 CST | RECLAIM_PENDING_SET | 9.1850 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.1850) but 4h close 9.2030 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-17 16:10:03 CST | API_DELAY_SKIPPED | 9.1850 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-11-17 20:10:05 CST | RECLAIM_PENDING_SET | 9.2340 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.2340) but 4h close 9.2620 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-18 00:10:08 CST | RECLAIM_PENDING_SET | 9.1770 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.1770) but 4h close 9.1080 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-18 04:10:04 CST | RECLAIM_PENDING_SET | 9.1030 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.1030) but 4h close 9.1160 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-18 08:10:05 CST | RECLAIM_PENDING_SET | 9.3130 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.3130) but 4h close 9.3280 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-18 12:10:05 CST | RECLAIM_PENDING_SET | 9.2040 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.2040) but 4h close 9.2210 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-18 16:10:47 CST | RECLAIM_PENDING_SET | 9.2590 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.2590) but 4h close 9.2890 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-18 20:08:38 CST | RECLAIM_PENDING_SET | 9.1480 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.1480) but 4h close 9.1570 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-19 00:10:08 CST | RECLAIM_PENDING_SET | 9.0040 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.0040) but 4h close 9.0160 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-19 04:10:04 CST | RECLAIM_PENDING_SET | 9.0440 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.0440) but 4h close 9.0340 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-19 08:10:06 CST | RECLAIM_PENDING_SET | 9.0540 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.0540) but 4h close 9.0830 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-19 12:10:37 CST | RECLAIM_PENDING_SET | 9.1200 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.1200) but 4h close 9.1150 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-19 16:10:06 CST | RECLAIM_PENDING_SET | 9.1640 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.1640) but 4h close 9.1730 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-19 20:06:39 CST | RECLAIM_PENDING_SET | 9.2140 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.2140) but 4h close 9.2000 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-20 00:10:06 CST | RECLAIM_PENDING_SET | 9.0070 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.0070) but 4h close 9.0260 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-20 04:10:05 CST | RECLAIM_PENDING_SET | 9.0090 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.0090) but 4h close 9.0340 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-20 08:10:05 CST | RECLAIM_PENDING_SET | 9.0130 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.0130) but 4h close 9.0050 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-20 12:10:04 CST | RECLAIM_PENDING_SET | 8.8340 | n/a | 0.00 | 0.00 | Entry zone touched (price=8.8340) but 4h close 8.8910 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-20 16:10:05 CST | RECLAIM_PENDING_SET | 8.9000 | n/a | 0.00 | 0.00 | Entry zone touched (price=8.9000) but 4h close 8.8790 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-20 20:06:23 CST | RECLAIM_PENDING_SET | 8.7480 | n/a | 0.00 | 0.00 | Entry zone touched (price=8.7480) but 4h close 8.7900 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-21 00:10:04 CST | RECLAIM_PENDING_SET | 8.3820 | n/a | 0.00 | 0.00 | Entry zone touched (price=8.3820) but 4h close 8.3430 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-22 17:32:07 CST | RECLAIM_PENDING_SET | 8.6460 | n/a | 0.00 | 0.00 | Entry zone touched (price=8.6460) but 4h close 8.5670 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-22 20:06:00 CST | RECLAIM_PENDING_SET | 8.8220 | n/a | 0.00 | 0.00 | Entry zone touched (price=8.8220) but 4h close 8.8020 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-23 21:07:24 CST | RECLAIM_PENDING_SET | 8.9100 | n/a | 0.00 | 0.00 | Entry zone touched (price=8.9100) but 4h close 8.9520 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-24 00:10:03 CST | API_DELAY_SKIPPED | 8.9100 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 04:10:02 CST | API_DELAY_SKIPPED | 8.9100 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 08:10:02 CST | API_DELAY_SKIPPED | 8.9100 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 12:10:02 CST | API_DELAY_SKIPPED | 8.9100 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-24 16:10:02 CST | API_DELAY_SKIPPED | 8.9100 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-11-25 00:10:17 CST | RECLAIM_PENDING_SET | 8.7670 | n/a | 0.00 | 0.00 | Entry zone touched (price=8.7670) but 4h close 8.7550 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-25 20:10:25 CST | RECLAIM_PENDING_SET | 8.5990 | n/a | 0.00 | 0.00 | Entry zone touched (price=8.5990) but 4h close 8.6020 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-26 00:10:21 CST | RECLAIM_PENDING_SET | 8.6450 | n/a | 0.00 | 0.00 | Entry zone touched (price=8.6450) but 4h close 8.6460 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-26 04:10:14 CST | RECLAIM_PENDING_SET | 9.0690 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.0690) but 4h close 9.0810 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-26 08:10:14 CST | RECLAIM_PENDING_SET | 9.0940 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.0940) but 4h close 9.0560 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-26 12:10:16 CST | RECLAIM_PENDING_SET | 9.2170 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.2170) but 4h close 9.1980 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-26 20:12:17 CST | RECLAIM_PENDING_SET | 9.2510 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.2510) but 4h close 9.2300 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-27 00:10:20 CST | RECLAIM_PENDING_SET | 9.2070 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.2070) but 4h close 9.1890 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-27 04:10:15 CST | RECLAIM_PENDING_SET | 9.2680 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.2680) but 4h close 9.2690 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-27 08:10:04 CST | RECLAIM_PENDING_SET | 9.2950 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.2950) but 4h close 9.2780 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-27 12:10:04 CST | RECLAIM_PENDING_SET | 9.4900 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.4900) but 4h close 9.5010 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-27 16:10:06 CST | RECLAIM_PENDING_SET | 9.6110 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.6110) but 4h close 9.5990 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-27 20:06:20 CST | RECLAIM_PENDING_SET | 9.5310 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.5310) but 4h close 9.5300 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-28 00:10:07 CST | RECLAIM_PENDING_SET | 9.3130 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.3130) but 4h close 9.3240 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-28 04:10:04 CST | RECLAIM_PENDING_SET | 9.3750 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.3750) but 4h close 9.3770 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-28 08:10:04 CST | RECLAIM_PENDING_SET | 9.3740 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.3740) but 4h close 9.3750 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-28 12:10:05 CST | RECLAIM_PENDING_SET | 9.2490 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.2490) but 4h close 9.2390 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-28 16:10:06 CST | RECLAIM_PENDING_SET | 9.1720 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.1720) but 4h close 9.1830 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-28 20:06:58 CST | RECLAIM_PENDING_SET | 9.1690 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.1690) but 4h close 9.1440 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-29 00:10:09 CST | RECLAIM_PENDING_SET | 9.1410 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.1410) but 4h close 9.1500 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-29 04:10:05 CST | RECLAIM_PENDING_SET | 9.0290 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.0290) but 4h close 9.0390 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-29 08:10:04 CST | RECLAIM_PENDING_SET | 9.0380 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.0380) but 4h close 9.0460 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-29 12:10:05 CST | RECLAIM_PENDING_SET | 9.1360 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.1360) but 4h close 9.1340 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-29 16:10:06 CST | RECLAIM_PENDING_SET | 9.2780 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.2780) but 4h close 9.2610 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-29 20:06:11 CST | RECLAIM_PENDING_SET | 9.1530 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.1530) but 4h close 9.1550 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-30 00:10:12 CST | RECLAIM_PENDING_SET | 9.2630 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.2630) but 4h close 9.2500 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-30 04:10:04 CST | RECLAIM_PENDING_SET | 9.2750 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.2750) but 4h close 9.2800 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-30 08:10:04 CST | RECLAIM_PENDING_SET | 9.1420 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.1420) but 4h close 9.1560 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-30 12:10:05 CST | RECLAIM_PENDING_SET | 9.1880 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.1880) but 4h close 9.1880 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-30 16:10:06 CST | RECLAIM_PENDING_SET | 9.1010 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.1010) but 4h close 9.1050 < entry_high 11.8172; waiting for reclaim. |
| 2026-11-30 20:06:09 CST | RECLAIM_PENDING_SET | 9.0330 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.0330) but 4h close 9.0650 < entry_high 11.8172; waiting for reclaim. |
| 2026-12-01 00:10:10 CST | RECLAIM_PENDING_SET | 9.0200 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.0200) but 4h close 9.0010 < entry_high 11.8172; waiting for reclaim. |
| 2026-12-01 04:10:09 CST | RECLAIM_PENDING_SET | 9.0120 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.0120) but 4h close 8.9970 < entry_high 11.8172; waiting for reclaim. |
| 2026-12-01 08:10:08 CST | RECLAIM_PENDING_SET | 9.1900 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.1900) but 4h close 9.2110 < entry_high 11.8172; waiting for reclaim. |
| 2026-12-01 12:10:04 CST | RECLAIM_PENDING_SET | 9.3930 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.3930) but 4h close 9.4070 < entry_high 11.8172; waiting for reclaim. |
| 2026-12-01 16:10:07 CST | RECLAIM_PENDING_SET | 9.3410 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.3410) but 4h close 9.3670 < entry_high 11.8172; waiting for reclaim. |
| 2026-12-01 20:06:51 CST | RECLAIM_PENDING_SET | 9.2800 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.2800) but 4h close 9.2740 < entry_high 11.8172; waiting for reclaim. |
| 2026-12-02 00:10:05 CST | RECLAIM_PENDING_SET | 9.1940 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.1940) but 4h close 9.1860 < entry_high 11.8172; waiting for reclaim. |
| 2026-12-02 04:10:04 CST | RECLAIM_PENDING_SET | 9.1180 | n/a | 0.00 | 0.00 | Entry zone touched (price=9.1180) but 4h close 9.1340 < entry_high 11.8172; waiting for reclaim. |
| 2026-12-02 08:10:04 CST | RECLAIM_PENDING_SET | 8.8800 | n/a | 0.00 | 0.00 | Entry zone touched (price=8.8800) but 4h close 8.9100 < entry_high 11.8172; waiting for reclaim. |
| 2026-12-02 12:10:04 CST | RECLAIM_PENDING_SET | 8.9360 | n/a | 0.00 | 0.00 | Entry zone touched (price=8.9360) but 4h close 8.9120 < entry_high 11.8172; waiting for reclaim. |
| 2026-12-02 16:10:04 CST | RECLAIM_PENDING_SET | 8.9860 | n/a | 0.00 | 0.00 | Entry zone touched (price=8.9860) but 4h close 8.9320 < entry_high 11.8172; waiting for reclaim. |
| 2026-12-02 20:06:06 CST | RECLAIM_PENDING_SET | 8.9890 | n/a | 0.00 | 0.00 | Entry zone touched (price=8.9890) but 4h close 8.9780 < entry_high 11.8172; waiting for reclaim. |
| 2026-12-03 00:10:07 CST | RECLAIM_PENDING_SET | 8.9630 | n/a | 0.00 | 0.00 | Entry zone touched (price=8.9630) but 4h close 8.9630 < entry_high 11.8172; waiting for reclaim. |
| 2026-12-03 12:10:05 CST | RECLAIM_PENDING_SET | 8.9070 | n/a | 0.00 | 0.00 | Entry zone touched (price=8.9070) but 4h close 8.9050 < entry_high 11.8172; waiting for reclaim. |
| 2026-12-03 16:10:05 CST | RECLAIM_PENDING_SET | 8.5890 | n/a | 0.00 | 0.00 | Entry zone touched (price=8.5890) but 4h close 8.5730 < entry_high 11.8172; waiting for reclaim. |
| 2026-12-03 20:06:09 CST | RECLAIM_PENDING_SET | 8.3390 | n/a | 0.00 | 0.00 | Entry zone touched (price=8.3390) but 4h close 8.3500 < entry_high 11.8172; waiting for reclaim. |
| 2026-12-04 00:10:11 CST | RECLAIM_PENDING_SET | 8.7730 | n/a | 0.00 | 0.00 | Entry zone touched (price=8.7730) but 4h close 8.7630 < entry_high 11.8172; waiting for reclaim. |

### ETHUSDT `4f2f0f1fa0e7`

- 当前状态：`STOPPED`
- 来源扫描：`637752924d13` rank 4

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-08-28 20:06:24 CST | PLAN_CREATED | 2,505.00 | n/a | 0.00 | 0.00 | Imported rank 4 from scan 637752924d13; entry zone 2490.3307-2511.2475. |
| 2026-08-28 20:06:30 CST | RECLAIM_PENDING_SET | 2,506.51 | n/a | 0.00 | 0.00 | Entry zone touched (price=2,506.51) but 4h close 2,505.10 < entry_high 2,511.25; waiting for reclaim. |
| 2026-09-03 20:17:49 CST | RECLAIM_PENDING_SET | 2,410.88 | n/a | 0.00 | 0.00 | Entry zone touched (price=2,410.88) but 4h close 2,407.20 < entry_high 2,511.25; waiting for reclaim. |
| 2026-09-04 00:10:04 CST | RECLAIM_CONFIRMED_ENTERED | 2,500.89 | 0.82 | 0.00 | 0.00 | Paper entry triggered at 2500.89; quantity 0.81652916. |
| 2026-09-09 00:10:03 CST | API_DELAY_SKIPPED | 2,470.77 | 0.82 | 0.00 | -24.59 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 04:10:05 CST | API_DELAY_SKIPPED | 2,470.77 | 0.82 | 0.00 | -24.59 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 08:10:03 CST | API_DELAY_SKIPPED | 2,470.77 | 0.82 | 0.00 | -24.59 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 12:10:02 CST | API_DELAY_SKIPPED | 2,470.77 | 0.82 | 0.00 | -24.59 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 16:10:03 CST | API_DELAY_SKIPPED | 2,470.77 | 0.82 | 0.00 | -24.59 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-22 00:10:04 CST | TP1_EMA_TRAILING_ACTIVATED | 2,622.91 | 0.82 | 0.00 | 201.38 | EMA20 trailing stop activated at 2622.9135. |
| 2026-09-22 00:10:04 CST | TP1_HIT | 2,745.53 | 0.82 | 0.00 | 201.38 | TP1 hit at 2745.5265; trade remains open. |
| 2026-09-22 04:10:03 CST | TP1_EMA_TRAILING_RAISED | 2,638.05 | 0.82 | 0.00 | 220.10 | EMA20 trailing stop raised from 2622.9135 to 2638.0495. |
| 2026-09-22 08:10:04 CST | TP1_EMA_TRAILING_RAISED | 2,653.99 | 0.82 | 0.00 | 220.65 | EMA20 trailing stop raised from 2638.0495 to 2653.99. |
| 2026-09-22 12:10:06 CST | TP1_EMA_TRAILING_RAISED | 2,662.61 | 0.82 | 0.00 | 193.48 | EMA20 trailing stop raised from 2653.99 to 2662.6073. |
| 2026-09-22 16:10:03 CST | TP1_EMA_TRAILING_RAISED | 2,668.66 | 0.82 | 0.00 | 189.25 | EMA20 trailing stop raised from 2662.6073 to 2668.6612. |
| 2026-09-22 20:07:07 CST | TP1_EMA_TRAILING_RAISED | 2,675.73 | 0.82 | 0.00 | 199.52 | EMA20 trailing stop raised from 2668.6612 to 2675.7275. |
| 2026-09-23 00:10:03 CST | TP1_EMA_TRAILING_RAISED | 2,680.08 | 0.82 | 0.00 | 193.44 | EMA20 trailing stop raised from 2675.7275 to 2680.0756. |
| 2026-09-23 04:10:03 CST | TP1_EMA_TRAILING_RAISED | 2,684.71 | 0.82 | 0.00 | 203.76 | EMA20 trailing stop raised from 2680.0756 to 2684.712. |
| 2026-09-23 08:10:03 CST | TP1_EMA_TRAILING_RAISED | 2,690.64 | 0.82 | 0.00 | 205.41 | EMA20 trailing stop raised from 2684.712 to 2690.642. |
| 2026-09-23 12:10:05 CST | TP1_EMA_TRAILING_RAISED | 2,697.55 | 0.82 | 0.00 | 224.77 | EMA20 trailing stop raised from 2690.642 to 2697.5503. |
| 2026-09-23 16:10:03 CST | TP1_EMA_TRAILING_RAISED | 2,700.96 | 0.82 | 0.00 | 197.79 | EMA20 trailing stop raised from 2697.5503 to 2700.9638. |
| 2026-09-23 20:06:31 CST | TP1_EMA_TRAILING_RAISED | 2,702.34 | 0.82 | 0.00 | 182.47 | EMA20 trailing stop raised from 2700.9638 to 2702.3371. |
| 2026-09-24 00:10:05 CST | EMA_TRAILING_STOPPED | 2,702.34 | 0.82 | 164.49 | 0.00 | EMA20 trailing stop hit at 2702.3371. |

### ENAUSDT `f5274549c775`

- 当前状态：`ARCHIVED`
- 来源扫描：`05233b4f12a0` rank 1

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-08-27 20:07:42 CST | PLAN_CREATED | 0.14730 | n/a | 0.00 | 0.00 | Imported rank 1 from scan 05233b4f12a0; entry zone 0.14727305-0.1477419. |
| 2026-08-27 20:07:47 CST | RECLAIM_PENDING_SET | 0.14710 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.14710) but 4h close 0.14770 < entry_high 0.14774; waiting for reclaim. |
| 2026-09-06 20:13:07 CST | ARCHIVED | 0.17410 | n/a | 0.00 | 0.00 | Archived because scan 23537861af20 created a newer WATCHING plan for ENAUSDT. |

### ETHUSDT `172fa3911e40`

- 当前状态：`ARCHIVED`
- 来源扫描：`05233b4f12a0` rank 2

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-08-27 20:07:42 CST | PLAN_CREATED | 2,502.40 | n/a | 0.00 | 0.00 | Imported rank 2 from scan 05233b4f12a0; entry zone 2475.46-2496.0359. |
| 2026-08-28 12:10:09 CST | RECLAIM_PENDING_SET | 2,481.56 | n/a | 0.00 | 0.00 | Entry zone touched (price=2,481.56) but 4h close 2,489.92 < entry_high 2,496.04; waiting for reclaim. |
| 2026-08-28 20:06:24 CST | ARCHIVED | 2,499.13 | n/a | 0.00 | 0.00 | Archived because scan 637752924d13 created a newer WATCHING plan for ETHUSDT. |

### BNBUSDT `d6075516aea8`

- 当前状态：`STOPPED`
- 来源扫描：`05233b4f12a0` rank 3

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-08-27 20:07:42 CST | ENTERED | 706.50 | 3.47 | 0.00 | 0.00 | Paper entry triggered at 706.5; quantity 3.4698126. |
| 2026-08-27 20:07:42 CST | PLAN_CREATED | 707.02 | n/a | 0.00 | 0.00 | Imported rank 3 from scan 05233b4f12a0; entry zone 701.97004-706.52041. |
| 2026-09-06 09:36:06 CST | TP1_EMA_TRAILING_ACTIVATED | 727.66 | 3.47 | 0.00 | 206.28 | EMA20 trailing stop activated at 727.65551. |
| 2026-09-06 09:36:06 CST | TP1_HIT | 757.38 | 3.47 | 0.00 | 206.28 | TP1 hit at 757.37568; trade remains open. |
| 2026-09-06 12:10:04 CST | TP1_EMA_TRAILING_RAISED | 730.75 | 3.47 | 0.00 | 202.15 | EMA20 trailing stop raised from 727.65551 to 730.7508. |
| 2026-09-06 16:10:02 CST | TP1_EMA_TRAILING_RAISED | 732.28 | 3.47 | 0.00 | 174.15 | EMA20 trailing stop raised from 730.7508 to 732.28361. |
| 2026-09-06 20:13:07 CST | TP1_EMA_TRAILING_RAISED | 734.11 | 3.47 | 0.00 | 178.42 | EMA20 trailing stop raised from 732.28361 to 734.11296. |
| 2026-09-07 00:10:03 CST | TP1_EMA_TRAILING_RAISED | 734.97 | 3.47 | 0.00 | 134.73 | EMA20 trailing stop raised from 734.11296 to 734.96791. |
| 2026-09-07 04:10:03 CST | TP1_EMA_TRAILING_RAISED | 736.38 | 3.47 | 0.00 | 149.41 | EMA20 trailing stop raised from 734.96791 to 736.38281. |
| 2026-09-07 08:10:03 CST | TP1_EMA_TRAILING_RAISED | 738.45 | 3.47 | 0.00 | 168.56 | EMA20 trailing stop raised from 736.38281 to 738.45185. |
| 2026-09-07 12:10:04 CST | TP1_EMA_TRAILING_RAISED | 739.73 | 3.47 | 0.00 | 138.55 | EMA20 trailing stop raised from 738.45185 to 739.7279. |
| 2026-09-07 16:10:02 CST | TP1_EMA_TRAILING_RAISED | 741.05 | 3.47 | 0.00 | 134.94 | EMA20 trailing stop raised from 739.7279 to 741.05186. |
| 2026-09-07 20:06:52 CST | TP1_EMA_TRAILING_RAISED | 741.96 | 3.47 | 0.00 | 136.12 | EMA20 trailing stop raised from 741.05186 to 741.95716. |
| 2026-09-08 00:10:03 CST | EMA_TRAILING_STOPPED | 741.96 | 3.47 | 123.03 | 0.00 | EMA20 trailing stop hit at 741.95716. |

### PEPEUSDT `6602caabf17a`

- 当前状态：`STOPPED`
- 来源扫描：`05233b4f12a0` rank 4

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-08-27 20:07:42 CST | PLAN_CREATED | 3.92e-06 | n/a | 0.00 | 0.00 | Imported rank 4 from scan 05233b4f12a0; entry zone 3.8806586e-06-3.93176e-06. |
| 2026-08-27 20:07:49 CST | RECLAIM_PENDING_SET | 3.93e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.93e-06) but 4h close 3.91e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-08-28 00:10:20 CST | RECLAIM_PENDING_SET | 3.92e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.92e-06) but 4h close 3.92e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-08-28 04:10:08 CST | RECLAIM_PENDING_SET | 3.91e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.91e-06) but 4h close 3.92e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-08-28 08:10:07 CST | RECLAIM_PENDING_SET | 3.86e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.86e-06) but 4h close 3.9e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-08-28 12:10:10 CST | RECLAIM_PENDING_SET | 3.8e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.8e-06) but 4h close 3.81e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-08-28 16:10:13 CST | RECLAIM_PENDING_SET | 3.8e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.8e-06) but 4h close 3.79e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-08-28 20:06:29 CST | RECLAIM_PENDING_SET | 3.8e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.8e-06) but 4h close 3.8e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-09-03 20:17:46 CST | RECLAIM_PENDING_SET | 3.49e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.49e-06) but 4h close 3.49e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-09-04 00:10:43 CST | RECLAIM_PENDING_SET | 3.83e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.83e-06) but 4h close 3.86e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-09-04 04:10:05 CST | RECLAIM_PENDING_SET | 3.79e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.79e-06) but 4h close 3.8e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-09-04 08:10:05 CST | RECLAIM_PENDING_SET | 3.71e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.71e-06) but 4h close 3.71e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-09-04 12:10:25 CST | RECLAIM_PENDING_SET | 3.66e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.66e-06) but 4h close 3.67e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-09-04 16:10:31 CST | RECLAIM_PENDING_SET | 3.63e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.63e-06) but 4h close 3.63e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-09-05 00:11:27 CST | RECLAIM_PENDING_SET | 3.53e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.53e-06) but 4h close 3.53e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-09-05 04:10:21 CST | RECLAIM_PENDING_SET | 3.58e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.58e-06) but 4h close 3.59e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-09-05 08:10:13 CST | RECLAIM_PENDING_SET | 3.52e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.52e-06) but 4h close 3.53e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-09-05 12:10:28 CST | RECLAIM_PENDING_SET | 3.46e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.46e-06) but 4h close 3.46e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-09-05 16:10:10 CST | RECLAIM_PENDING_SET | 3.51e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.51e-06) but 4h close 3.52e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-09-05 20:06:09 CST | RECLAIM_PENDING_SET | 3.52e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.52e-06) but 4h close 3.53e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-09-06 09:36:27 CST | RECLAIM_PENDING_SET | 3.63e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.63e-06) but 4h close 3.61e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-09-06 12:10:20 CST | RECLAIM_PENDING_SET | 3.64e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.64e-06) but 4h close 3.67e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-09-06 16:10:07 CST | RECLAIM_PENDING_SET | 3.64e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.64e-06) but 4h close 3.64e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-09-06 20:14:44 CST | RECLAIM_PENDING_SET | 3.64e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.64e-06) but 4h close 3.64e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-09-07 00:10:30 CST | RECLAIM_PENDING_SET | 3.58e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.58e-06) but 4h close 3.58e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-09-07 04:10:06 CST | RECLAIM_PENDING_SET | 3.59e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.59e-06) but 4h close 3.6e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-09-07 08:10:09 CST | RECLAIM_PENDING_SET | 3.65e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.65e-06) but 4h close 3.65e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-09-07 12:10:29 CST | RECLAIM_PENDING_SET | 3.58e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.58e-06) but 4h close 3.58e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-09-07 16:10:32 CST | RECLAIM_PENDING_SET | 3.58e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.58e-06) but 4h close 3.57e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-09-07 20:07:00 CST | RECLAIM_PENDING_SET | 3.62e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.62e-06) but 4h close 3.6e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-09-08 00:13:03 CST | RECLAIM_PENDING_SET | 3.59e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.59e-06) but 4h close 3.56e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-09-08 04:10:09 CST | RECLAIM_PENDING_SET | 3.62e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.62e-06) but 4h close 3.63e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-09-08 08:10:06 CST | RECLAIM_PENDING_SET | 3.62e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.62e-06) but 4h close 3.63e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-09-08 12:10:23 CST | RECLAIM_PENDING_SET | 3.6e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.6e-06) but 4h close 3.61e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-09-08 16:10:23 CST | RECLAIM_PENDING_SET | 3.59e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.59e-06) but 4h close 3.6e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-09-09 00:10:03 CST | API_DELAY_SKIPPED | 3.59e-06 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 04:10:05 CST | API_DELAY_SKIPPED | 3.59e-06 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 08:10:03 CST | API_DELAY_SKIPPED | 3.59e-06 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 12:10:02 CST | API_DELAY_SKIPPED | 3.59e-06 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 16:10:03 CST | API_DELAY_SKIPPED | 3.59e-06 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-10 00:10:19 CST | RECLAIM_PENDING_SET | 3.58e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.58e-06) but 4h close 3.6e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-09-10 04:10:07 CST | RECLAIM_PENDING_SET | 3.53e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.53e-06) but 4h close 3.53e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-10-09 00:10:10 CST | RECLAIM_PENDING_SET | 3.77e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.77e-06) but 4h close 3.75e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-10-09 04:10:03 CST | API_DELAY_SKIPPED | 3.77e-06 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-10-09 08:10:07 CST | RECLAIM_PENDING_SET | 3.83e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.83e-06) but 4h close 3.83e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-10-09 12:10:03 CST | API_DELAY_SKIPPED | 3.92e-06 | n/a | 0.00 | 0.00 | 4h kline unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-10-09 16:10:03 CST | API_DELAY_SKIPPED | 3.83e-06 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-10-09 20:07:46 CST | RECLAIM_PENDING_SET | 3.93e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.93e-06) but 4h close 3.93e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-10-10 00:10:55 CST | RECLAIM_PENDING_SET | 3.91e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.91e-06) but 4h close 3.9e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-10-10 04:10:06 CST | RECLAIM_PENDING_SET | 3.92e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.92e-06) but 4h close 3.91e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-10-13 08:10:05 CST | RECLAIM_PENDING_SET | 3.88e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.88e-06) but 4h close 3.92e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-10-15 12:10:05 CST | RECLAIM_PENDING_SET | 3.93e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.93e-06) but 4h close 3.91e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-10-15 20:06:53 CST | RECLAIM_PENDING_SET | 3.93e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.93e-06) but 4h close 3.93e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-10-18 04:10:05 CST | RECLAIM_PENDING_SET | 3.92e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.92e-06) but 4h close 3.93e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-10-18 08:10:04 CST | RECLAIM_PENDING_SET | 3.87e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.87e-06) but 4h close 3.88e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-10-18 12:10:05 CST | RECLAIM_PENDING_SET | 3.9e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.9e-06) but 4h close 3.92e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-10-18 16:10:15 CST | RECLAIM_PENDING_SET | 3.87e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.87e-06) but 4h close 3.87e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-10-19 00:10:05 CST | RECLAIM_PENDING_SET | 3.83e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.83e-06) but 4h close 3.85e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-10-19 04:10:04 CST | RECLAIM_PENDING_SET | 3.8e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.8e-06) but 4h close 3.79e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-11-15 04:10:04 CST | RECLAIM_PENDING_SET | 3.93e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.93e-06) but 4h close 3.92e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-11-15 08:10:04 CST | RECLAIM_PENDING_SET | 3.85e-06 | n/a | 0.00 | 0.00 | Entry zone touched (price=3.85e-06) but 4h close 3.89e-06 < entry_high 3.93176e-06; waiting for reclaim. |
| 2026-11-15 12:10:03 CST | RECLAIM_CONFIRMED_ENTERED | 3.92e-06 | 307,929,176.29 | 0.00 | 0.00 | Paper entry triggered at 3.92e-06; quantity 3.0792918e+08. |
| 2026-11-16 08:10:03 CST | API_DELAY_SKIPPED | 3.87e-06 | 307,929,176.29 | 0.00 | -15.40 | 24h ticker unavailable; state update skipped: URLError: <urlopen error _ssl.c:993: The handshake operation timed out> |
| 2026-11-17 16:10:03 CST | API_DELAY_SKIPPED | 3.94e-06 | 307,929,176.29 | 0.00 | 6.16 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-11-20 12:10:03 CST | STOPPED | 3.59525e-06 | 307,929,176.29 | -100.00 | 0.00 | Stop loss hit at 3.59525e-06. |

### ZROUSDT `67ed9d733634`

- 当前状态：`STOPPED`
- 来源扫描：`6d047ae7c4f5` rank 1

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-08-26 20:06:38 CST | PLAN_CREATED | 1.1690 | n/a | 0.00 | 0.00 | Imported rank 1 from scan 6d047ae7c4f5; entry zone 1.1497189-1.172507. |
| 2026-08-26 20:06:43 CST | RECLAIM_PENDING_SET | 1.1680 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1680) but 4h close 1.1700 < entry_high 1.1725; waiting for reclaim. |
| 2026-08-27 00:10:26 CST | RECLAIM_PENDING_SET | 1.1310 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1310) but 4h close 1.1270 < entry_high 1.1725; waiting for reclaim. |
| 2026-08-27 04:10:10 CST | RECLAIM_PENDING_SET | 1.1280 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1280) but 4h close 1.1260 < entry_high 1.1725; waiting for reclaim. |
| 2026-08-27 08:10:08 CST | RECLAIM_PENDING_SET | 1.1660 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1660) but 4h close 1.1710 < entry_high 1.1725; waiting for reclaim. |
| 2026-08-27 12:10:10 CST | RECLAIM_PENDING_SET | 1.1610 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1610) but 4h close 1.1650 < entry_high 1.1725; waiting for reclaim. |
| 2026-08-27 16:10:03 CST | API_DELAY_SKIPPED | 1.1610 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-08-28 12:10:09 CST | RECLAIM_PENDING_SET | 1.1320 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1320) but 4h close 1.1430 < entry_high 1.1725; waiting for reclaim. |
| 2026-08-28 16:10:12 CST | RECLAIM_PENDING_SET | 1.1570 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1570) but 4h close 1.1490 < entry_high 1.1725; waiting for reclaim. |
| 2026-08-28 20:06:28 CST | RECLAIM_PENDING_SET | 1.1420 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1420) but 4h close 1.1390 < entry_high 1.1725; waiting for reclaim. |
| 2026-09-03 20:17:44 CST | RECLAIM_PENDING_SET | 1.0620 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0620) but 4h close 1.0540 < entry_high 1.1725; waiting for reclaim. |
| 2026-09-04 00:10:40 CST | RECLAIM_PENDING_SET | 1.1110 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1110) but 4h close 1.1160 < entry_high 1.1725; waiting for reclaim. |
| 2026-09-04 04:10:05 CST | RECLAIM_PENDING_SET | 1.1120 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1120) but 4h close 1.1090 < entry_high 1.1725; waiting for reclaim. |
| 2026-09-04 08:10:04 CST | RECLAIM_PENDING_SET | 1.1160 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1160) but 4h close 1.1290 < entry_high 1.1725; waiting for reclaim. |
| 2026-09-04 12:10:23 CST | RECLAIM_PENDING_SET | 1.1270 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1270) but 4h close 1.1380 < entry_high 1.1725; waiting for reclaim. |
| 2026-09-04 16:10:29 CST | RECLAIM_PENDING_SET | 1.1190 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1190) but 4h close 1.1160 < entry_high 1.1725; waiting for reclaim. |
| 2026-09-05 00:11:04 CST | RECLAIM_PENDING_SET | 1.0590 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0590) but 4h close 1.0550 < entry_high 1.1725; waiting for reclaim. |
| 2026-09-05 04:10:20 CST | RECLAIM_PENDING_SET | 1.0590 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0590) but 4h close 1.0590 < entry_high 1.1725; waiting for reclaim. |
| 2026-09-05 08:10:12 CST | RECLAIM_PENDING_SET | 1.0400 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0400) but 4h close 1.0370 < entry_high 1.1725; waiting for reclaim. |
| 2026-09-05 12:10:27 CST | RECLAIM_PENDING_SET | 1.0320 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0320) but 4h close 1.0340 < entry_high 1.1725; waiting for reclaim. |
| 2026-09-05 16:10:07 CST | RECLAIM_PENDING_SET | 1.0540 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0540) but 4h close 1.0530 < entry_high 1.1725; waiting for reclaim. |
| 2026-09-05 20:06:09 CST | RECLAIM_PENDING_SET | 1.0470 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0470) but 4h close 1.0480 < entry_high 1.1725; waiting for reclaim. |
| 2026-09-06 09:36:25 CST | RECLAIM_PENDING_SET | 1.0830 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0830) but 4h close 1.0610 < entry_high 1.1725; waiting for reclaim. |
| 2026-09-06 12:10:19 CST | RECLAIM_PENDING_SET | 1.0760 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0760) but 4h close 1.0720 < entry_high 1.1725; waiting for reclaim. |
| 2026-09-06 16:10:06 CST | RECLAIM_PENDING_SET | 1.0700 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0700) but 4h close 1.0740 < entry_high 1.1725; waiting for reclaim. |
| 2026-09-06 20:14:43 CST | RECLAIM_PENDING_SET | 1.1040 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1040) but 4h close 1.1030 < entry_high 1.1725; waiting for reclaim. |
| 2026-09-07 00:10:28 CST | RECLAIM_PENDING_SET | 1.0940 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0940) but 4h close 1.1080 < entry_high 1.1725; waiting for reclaim. |
| 2026-09-07 04:10:05 CST | RECLAIM_PENDING_SET | 1.0920 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0920) but 4h close 1.0910 < entry_high 1.1725; waiting for reclaim. |
| 2026-09-07 08:10:08 CST | RECLAIM_PENDING_SET | 1.1050 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1050) but 4h close 1.1050 < entry_high 1.1725; waiting for reclaim. |
| 2026-09-07 12:10:26 CST | RECLAIM_PENDING_SET | 1.0810 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.0810) but 4h close 1.0800 < entry_high 1.1725; waiting for reclaim. |
| 2026-09-07 16:10:30 CST | RECLAIM_PENDING_SET | 1.1240 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1240) but 4h close 1.1160 < entry_high 1.1725; waiting for reclaim. |
| 2026-09-08 00:13:00 CST | RECLAIM_PENDING_SET | 1.1260 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1260) but 4h close 1.1140 < entry_high 1.1725; waiting for reclaim. |
| 2026-09-08 04:10:08 CST | RECLAIM_PENDING_SET | 1.1280 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1280) but 4h close 1.1320 < entry_high 1.1725; waiting for reclaim. |
| 2026-09-08 08:10:06 CST | RECLAIM_PENDING_SET | 1.1340 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1340) but 4h close 1.1370 < entry_high 1.1725; waiting for reclaim. |
| 2026-09-08 12:10:23 CST | RECLAIM_PENDING_SET | 1.1400 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1400) but 4h close 1.1280 < entry_high 1.1725; waiting for reclaim. |
| 2026-09-08 16:10:23 CST | RECLAIM_PENDING_SET | 1.1200 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1200) but 4h close 1.1310 < entry_high 1.1725; waiting for reclaim. |
| 2026-09-09 00:10:03 CST | API_DELAY_SKIPPED | 1.1200 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 04:10:05 CST | API_DELAY_SKIPPED | 1.1200 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 08:10:03 CST | API_DELAY_SKIPPED | 1.1200 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 12:10:02 CST | API_DELAY_SKIPPED | 1.1200 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 16:10:03 CST | API_DELAY_SKIPPED | 1.1200 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-10 00:10:18 CST | RECLAIM_PENDING_SET | 1.1300 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1300) but 4h close 1.1390 < entry_high 1.1725; waiting for reclaim. |
| 2026-09-10 04:10:07 CST | RECLAIM_PENDING_SET | 1.1200 | n/a | 0.00 | 0.00 | Entry zone touched (price=1.1200) but 4h close 1.1180 < entry_high 1.1725; waiting for reclaim. |
| 2026-09-22 04:10:03 CST | RECLAIM_CONFIRMED_ENTERED | 1.1720 | 696.09 | 0.00 | 0.00 | Paper entry triggered at 1.172; quantity 696.08799. |
| 2026-09-23 12:10:05 CST | TP1_EMA_TRAILING_ACTIVATED | 1.2187 | 696.09 | 0.00 | 178.20 | EMA20 trailing stop activated at 1.2187073. |
| 2026-09-23 12:10:05 CST | TP1_HIT | 1.4267 | 696.09 | 0.00 | 178.20 | TP1 hit at 1.4266588; trade remains open. |
| 2026-09-23 16:10:03 CST | TP1_EMA_TRAILING_RAISED | 1.2354 | 696.09 | 0.00 | 187.94 | EMA20 trailing stop raised from 1.2187073 to 1.2354414. |
| 2026-09-23 20:06:31 CST | TP1_EMA_TRAILING_RAISED | 1.2527 | 696.09 | 0.00 | 210.91 | EMA20 trailing stop raised from 1.2354414 to 1.2527068. |
| 2026-09-24 00:10:05 CST | TP1_EMA_TRAILING_RAISED | 1.2637 | 696.09 | 0.00 | 218.57 | EMA20 trailing stop raised from 1.2527068 to 1.2636897. |
| 2026-09-24 04:10:06 CST | TP1_EMA_TRAILING_RAISED | 1.2835 | 696.09 | 0.00 | 242.93 | EMA20 trailing stop raised from 1.2636897 to 1.2835048. |
| 2026-09-24 08:10:04 CST | TP1_EMA_TRAILING_RAISED | 1.2997 | 696.09 | 0.00 | 238.76 | EMA20 trailing stop raised from 1.2835048 to 1.2996656. |
| 2026-09-24 12:10:03 CST | TP1_EMA_TRAILING_RAISED | 1.3179 | 696.09 | 0.00 | 256.86 | EMA20 trailing stop raised from 1.2996656 to 1.3179285. |
| 2026-10-09 00:10:03 CST | EMA_TRAILING_STOPPED | 2.0939 | 696.09 | 641.70 | 0.00 | EMA20 trailing stop hit at 2.0938614. |
| 2026-10-09 00:10:03 CST | TP1_EMA_TRAILING_RAISED | 2.0939 | 696.09 | 641.70 | 0.00 | EMA20 trailing stop raised from 1.3179285 to 2.0938614. |

### BNBUSDT `39a6ae4b393e`

- 当前状态：`ARCHIVED`
- 来源扫描：`6d047ae7c4f5` rank 2

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-08-26 20:06:38 CST | PLAN_CREATED | 702.64 | n/a | 0.00 | 0.00 | Imported rank 2 from scan 6d047ae7c4f5; entry zone 698.39591-704.5854. |
| 2026-08-26 20:06:44 CST | RECLAIM_PENDING_SET | 701.91 | n/a | 0.00 | 0.00 | Entry zone touched (price=701.91) but 4h close 702.15 < entry_high 704.59; waiting for reclaim. |
| 2026-08-27 00:10:27 CST | RECLAIM_PENDING_SET | 697.66 | n/a | 0.00 | 0.00 | Entry zone touched (price=697.66) but 4h close 697.00 < entry_high 704.59; waiting for reclaim. |
| 2026-08-27 04:10:11 CST | RECLAIM_PENDING_SET | 700.10 | n/a | 0.00 | 0.00 | Entry zone touched (price=700.10) but 4h close 699.53 < entry_high 704.59; waiting for reclaim. |
| 2026-08-27 12:10:11 CST | RECLAIM_PENDING_SET | 703.16 | n/a | 0.00 | 0.00 | Entry zone touched (price=703.16) but 4h close 703.34 < entry_high 704.59; waiting for reclaim. |
| 2026-08-27 16:10:03 CST | API_DELAY_SKIPPED | 703.16 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-08-27 20:07:42 CST | ARCHIVED | 703.16 | n/a | 0.00 | 0.00 | Archived because scan 05233b4f12a0 created a newer WATCHING plan for BNBUSDT. |

### SOLUSDT `c8d6065215ab`

- 当前状态：`ARCHIVED`
- 来源扫描：`1480a9add8c9` rank 1

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-08-25 20:06:50 CST | PLAN_CREATED | 98.4300 | n/a | 0.00 | 0.00 | Imported rank 1 from scan 1480a9add8c9; entry zone 95.956443-97.511413. |
| 2026-08-26 08:10:08 CST | RECLAIM_PENDING_SET | 96.3900 | n/a | 0.00 | 0.00 | Entry zone touched (price=96.3900) but 4h close 96.6000 < entry_high 97.5114; waiting for reclaim. |
| 2026-08-26 12:10:14 CST | RECLAIM_PENDING_SET | 97.1700 | n/a | 0.00 | 0.00 | Entry zone touched (price=97.1700) but 4h close 97.0600 < entry_high 97.5114; waiting for reclaim. |
| 2026-08-26 16:10:11 CST | RECLAIM_PENDING_SET | 97.2400 | n/a | 0.00 | 0.00 | Entry zone touched (price=97.2400) but 4h close 96.9500 < entry_high 97.5114; waiting for reclaim. |
| 2026-08-26 20:06:43 CST | RECLAIM_PENDING_SET | 96.6800 | n/a | 0.00 | 0.00 | Entry zone touched (price=96.6800) but 4h close 97.0300 < entry_high 97.5114; waiting for reclaim. |
| 2026-08-27 00:10:24 CST | RECLAIM_PENDING_SET | 95.9900 | n/a | 0.00 | 0.00 | Entry zone touched (price=95.9900) but 4h close 95.9400 < entry_high 97.5114; waiting for reclaim. |
| 2026-08-27 04:10:10 CST | RECLAIM_PENDING_SET | 96.8700 | n/a | 0.00 | 0.00 | Entry zone touched (price=96.8700) but 4h close 96.8000 < entry_high 97.5114; waiting for reclaim. |
| 2026-08-27 16:10:03 CST | API_DELAY_SKIPPED | 101.28 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-08-28 20:06:24 CST | ARCHIVED | 106.58 | n/a | 0.00 | 0.00 | Archived because scan 637752924d13 created a newer WATCHING plan for SOLUSDT. |

### BTCUSDT `b7c8dda9f475`

- 当前状态：`ARCHIVED`
- 来源扫描：`1480a9add8c9` rank 2

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-08-25 20:06:50 CST | PLAN_CREATED | 78,948.47 | n/a | 0.00 | 0.00 | Imported rank 2 from scan 1480a9add8c9; entry zone 77913.357-78613.806. |
| 2026-08-26 08:10:09 CST | RECLAIM_PENDING_SET | 78,324.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=78,324.00) but 4h close 78,539.14 < entry_high 78,613.81; waiting for reclaim. |
| 2026-08-26 20:06:43 CST | RECLAIM_PENDING_SET | 78,373.00 | n/a | 0.00 | 0.00 | Entry zone touched (price=78,373.00) but 4h close 78,487.26 < entry_high 78,613.81; waiting for reclaim. |
| 2026-08-27 00:10:25 CST | RECLAIM_PENDING_SET | 78,132.51 | n/a | 0.00 | 0.00 | Entry zone touched (price=78,132.51) but 4h close 78,011.65 < entry_high 78,613.81; waiting for reclaim. |
| 2026-08-27 04:10:10 CST | RECLAIM_PENDING_SET | 78,476.13 | n/a | 0.00 | 0.00 | Entry zone touched (price=78,476.13) but 4h close 78,475.49 < entry_high 78,613.81; waiting for reclaim. |
| 2026-08-27 16:10:03 CST | API_DELAY_SKIPPED | 78,874.81 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-08-28 20:06:24 CST | ARCHIVED | 79,818.65 | n/a | 0.00 | 0.00 | Archived because scan 637752924d13 created a newer WATCHING plan for BTCUSDT. |

### UNIUSDT `ecdc3e95f224`

- 当前状态：`CLOSED`
- 来源扫描：`ed103f737b70` rank 1

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-08-24 20:07:11 CST | ENTERED | 4.3370 | 153.81 | 0.00 | 0.00 | Paper entry triggered at 4.337; quantity 153.81184. |
| 2026-08-24 20:07:11 CST | PLAN_CREATED | 4.3500 | n/a | 0.00 | 0.00 | Imported rank 1 from scan ed103f737b70; entry zone 4.2379437-4.3573847. |
| 2026-08-25 16:10:03 CST | API_DELAY_SKIPPED | 4.3700 | 153.81 | 0.00 | 5.08 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-08-27 16:10:03 CST | API_DELAY_SKIPPED | 4.4000 | 153.81 | 0.00 | 9.69 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-03 20:17:21 CST | TP2_HIT | 6.1301 | 153.81 | 275.80 | 0.00 | TP2 hit at 6.1300919; trade closed. |

### ETHUSDT `bffd2fdd7e2b`

- 当前状态：`CLOSED`
- 来源扫描：`ed103f737b70` rank 2

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-08-24 20:07:11 CST | PLAN_CREATED | 2,486.44 | n/a | 0.00 | 0.00 | Imported rank 2 from scan ed103f737b70; entry zone 2413.8618-2441.0322. |
| 2026-08-25 16:10:03 CST | API_DELAY_SKIPPED | 2,498.99 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-08-26 08:10:04 CST | ENTERED | 2,436.56 | 0.86 | 0.00 | 0.00 | Paper entry triggered at 2436.56; quantity 0.86069149. |
| 2026-08-27 16:10:03 CST | API_DELAY_SKIPPED | 2,494.50 | 0.86 | 0.00 | 49.87 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 00:10:03 CST | API_DELAY_SKIPPED | 2,470.77 | 0.86 | 0.00 | 29.44 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 04:10:05 CST | API_DELAY_SKIPPED | 2,470.77 | 0.86 | 0.00 | 29.44 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 08:10:03 CST | API_DELAY_SKIPPED | 2,470.77 | 0.86 | 0.00 | 29.44 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 12:10:02 CST | API_DELAY_SKIPPED | 2,470.77 | 0.86 | 0.00 | 29.44 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 16:10:03 CST | API_DELAY_SKIPPED | 2,470.77 | 0.86 | 0.00 | 29.44 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-22 00:10:04 CST | TP1_EMA_TRAILING_ACTIVATED | 2,622.91 | 0.86 | 0.00 | 267.64 | EMA20 trailing stop activated at 2622.9135. |
| 2026-09-22 00:10:04 CST | TP1_HIT | 2,641.59 | 0.86 | 0.00 | 267.64 | TP1 hit at 2641.5922; trade remains open. |
| 2026-09-22 04:10:03 CST | TP1_EMA_TRAILING_RAISED | 2,638.05 | 0.86 | 268.63 | 0.00 | EMA20 trailing stop raised from 2622.9135 to 2638.0495. |
| 2026-09-22 04:10:03 CST | TP2_HIT | 2,748.66 | 0.86 | 268.63 | 0.00 | TP2 hit at 2748.6648; trade closed. |

### TAOUSDT `0a265e9f2163`

- 当前状态：`CLOSED`
- 来源扫描：`ed103f737b70` rank 3

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-08-24 20:07:11 CST | PLAN_CREATED | 237.20 | n/a | 0.00 | 0.00 | Imported rank 3 from scan ed103f737b70; entry zone 228.60382-234.16753. |
| 2026-08-25 16:10:03 CST | API_DELAY_SKIPPED | 240.70 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-08-26 04:10:07 CST | RECLAIM_PENDING_SET | 232.50 | n/a | 0.00 | 0.00 | Entry zone touched (price=232.50) but 4h close 232.70 < entry_high 234.17; waiting for reclaim. |
| 2026-08-26 08:10:08 CST | RECLAIM_PENDING_SET | 228.90 | n/a | 0.00 | 0.00 | Entry zone touched (price=228.90) but 4h close 229.40 < entry_high 234.17; waiting for reclaim. |
| 2026-08-26 20:06:38 CST | RECLAIM_CONFIRMED_ENTERED | 233.70 | 4.36 | 0.00 | 0.00 | Paper entry triggered at 233.7; quantity 4.3649062. |
| 2026-08-27 16:10:03 CST | API_DELAY_SKIPPED | 239.20 | 4.36 | 0.00 | 24.01 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 00:10:03 CST | API_DELAY_SKIPPED | 253.20 | 4.36 | 0.00 | 85.12 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 04:10:05 CST | API_DELAY_SKIPPED | 253.20 | 4.36 | 0.00 | 85.12 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 08:10:03 CST | API_DELAY_SKIPPED | 253.20 | 4.36 | 0.00 | 85.12 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 12:10:02 CST | API_DELAY_SKIPPED | 253.20 | 4.36 | 0.00 | 85.12 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 16:10:03 CST | API_DELAY_SKIPPED | 253.20 | 4.36 | 0.00 | 85.12 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-22 00:10:04 CST | TP1_EMA_TRAILING_ACTIVATED | 261.50 | 4.36 | 0.00 | 236.58 | EMA20 trailing stop activated at 261.4993. |
| 2026-09-22 00:10:04 CST | TP1_HIT | 272.58 | 4.36 | 0.00 | 236.58 | TP1 hit at 272.57703; trade remains open. |
| 2026-09-22 04:10:03 CST | TP1_EMA_TRAILING_RAISED | 266.09 | 4.36 | 259.59 | 0.00 | EMA20 trailing stop raised from 261.4993 to 266.088. |
| 2026-09-22 04:10:03 CST | TP2_HIT | 293.17 | 4.36 | 259.59 | 0.00 | TP2 hit at 293.1727; trade closed. |

### SOLUSDT `eb16fbac349f`

- 当前状态：`ARCHIVED`
- 来源扫描：`ed103f737b70` rank 4

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-08-24 20:07:11 CST | PLAN_CREATED | 95.4800 | n/a | 0.00 | 0.00 | Imported rank 4 from scan ed103f737b70; entry zone 93.111547-94.447696. |
| 2026-08-25 16:10:03 CST | API_DELAY_SKIPPED | 101.34 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-08-25 20:06:50 CST | ARCHIVED | 101.34 | n/a | 0.00 | 0.00 | Archived because scan 1480a9add8c9 created a newer WATCHING plan for SOLUSDT. |

### BTCUSDT `34a7cc973d13`

- 当前状态：`ARCHIVED`
- 来源扫描：`ed103f737b70` rank 5

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-08-24 20:07:11 CST | PLAN_CREATED | 78,202.00 | n/a | 0.00 | 0.00 | Imported rank 5 from scan ed103f737b70; entry zone 76527.522-76994.942. |
| 2026-08-25 16:10:03 CST | API_DELAY_SKIPPED | 80,446.70 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-08-25 20:06:50 CST | ARCHIVED | 80,446.70 | n/a | 0.00 | 0.00 | Archived because scan 1480a9add8c9 created a newer WATCHING plan for BTCUSDT. |

### SOLUSDT `437840b57a9c`

- 当前状态：`ARCHIVED`
- 来源扫描：`320bc0bceb6a` rank 1

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-08-23 20:06:31 CST | PLAN_CREATED | 94.4500 | n/a | 0.00 | 0.00 | Imported rank 1 from scan 320bc0bceb6a; entry zone 91.336765-93.629956. |
| 2026-08-24 20:07:11 CST | ARCHIVED | 94.1700 | n/a | 0.00 | 0.00 | Archived because scan ed103f737b70 created a newer WATCHING plan for SOLUSDT. |

### ETHUSDT `68c9b5939b7c`

- 当前状态：`ARCHIVED`
- 来源扫描：`320bc0bceb6a` rank 2

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-08-23 20:06:31 CST | PLAN_CREATED | 2,427.53 | n/a | 0.00 | 0.00 | Imported rank 2 from scan 320bc0bceb6a; entry zone 2366.6754-2402.3945. |
| 2026-08-24 20:07:11 CST | ARCHIVED | 2,454.13 | n/a | 0.00 | 0.00 | Archived because scan ed103f737b70 created a newer WATCHING plan for ETHUSDT. |

### BTCUSDT `18afb7a2eddf`

- 当前状态：`ARCHIVED`
- 来源扫描：`320bc0bceb6a` rank 3

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-08-23 20:06:31 CST | PLAN_CREATED | 77,195.09 | n/a | 0.00 | 0.00 | Imported rank 3 from scan 320bc0bceb6a; entry zone 75422.107-76154.559. |
| 2026-08-24 20:07:11 CST | ARCHIVED | 77,342.00 | n/a | 0.00 | 0.00 | Archived because scan ed103f737b70 created a newer WATCHING plan for BTCUSDT. |

### TRXUSDT `56474a1c8879`

- 当前状态：`STOPPED`
- 来源扫描：`2ee5c0fa058f` rank 1

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-08-21 20:07:17 CST | PLAN_CREATED | 0.34010 | n/a | 0.00 | 0.00 | Imported rank 1 from scan 2ee5c0fa058f; entry zone 0.33687782-0.33763041. |
| 2026-08-25 16:10:03 CST | API_DELAY_SKIPPED | 0.34450 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-08-26 08:10:07 CST | RECLAIM_PENDING_SET | 0.33560 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33560) but 4h close 0.33630 < entry_high 0.33763; waiting for reclaim. |
| 2026-08-26 16:10:10 CST | RECLAIM_PENDING_SET | 0.33740 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33740) but 4h close 0.33720 < entry_high 0.33763; waiting for reclaim. |
| 2026-08-26 20:06:41 CST | RECLAIM_PENDING_SET | 0.33570 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33570) but 4h close 0.33560 < entry_high 0.33763; waiting for reclaim. |
| 2026-08-27 00:10:18 CST | RECLAIM_PENDING_SET | 0.33470 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33470) but 4h close 0.33460 < entry_high 0.33763; waiting for reclaim. |
| 2026-08-27 04:10:08 CST | RECLAIM_PENDING_SET | 0.33580 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33580) but 4h close 0.33580 < entry_high 0.33763; waiting for reclaim. |
| 2026-08-27 08:10:06 CST | RECLAIM_PENDING_SET | 0.33590 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33590) but 4h close 0.33600 < entry_high 0.33763; waiting for reclaim. |
| 2026-08-27 12:10:07 CST | RECLAIM_PENDING_SET | 0.33430 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33430) but 4h close 0.33440 < entry_high 0.33763; waiting for reclaim. |
| 2026-08-27 16:10:03 CST | API_DELAY_SKIPPED | 0.33430 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-08-27 20:07:45 CST | RECLAIM_PENDING_SET | 0.33710 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33710) but 4h close 0.33680 < entry_high 0.33763; waiting for reclaim. |
| 2026-08-28 08:10:03 CST | RECLAIM_CONFIRMED_ENTERED | 0.33750 | 9,196.25 | 0.00 | 0.00 | Paper entry triggered at 0.3375; quantity 9196.2479. |
| 2026-09-09 00:10:03 CST | API_DELAY_SKIPPED | 0.33810 | 9,196.25 | 0.00 | 5.52 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 04:10:05 CST | API_DELAY_SKIPPED | 0.33810 | 9,196.25 | 0.00 | 5.52 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 08:10:03 CST | API_DELAY_SKIPPED | 0.33810 | 9,196.25 | 0.00 | 5.52 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 12:10:02 CST | API_DELAY_SKIPPED | 0.33810 | 9,196.25 | 0.00 | 5.52 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 16:10:03 CST | API_DELAY_SKIPPED | 0.33810 | 9,196.25 | 0.00 | 5.52 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-10-09 04:10:03 CST | API_DELAY_SKIPPED | 0.33300 | 9,196.25 | 0.00 | -41.38 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-10-09 12:10:03 CST | API_DELAY_SKIPPED | 0.33220 | 9,196.25 | 0.00 | -44.14 | 4h kline unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-10-09 16:10:03 CST | API_DELAY_SKIPPED | 0.33270 | 9,196.25 | 0.00 | -44.14 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-10-30 08:10:03 CST | TP1_EMA_TRAILING_ACTIVATED | 0.33750 | 9,196.25 | 0.00 | 207.84 | EMA20 trailing stop activated at 0.3375. |
| 2026-10-30 08:10:03 CST | TP1_HIT | 0.35851 | 9,196.25 | 0.00 | 207.84 | TP1 hit at 0.35851035; trade remains open. |
| 2026-10-30 16:10:03 CST | EMA_TRAILING_STOPPED | 0.33750 | 9,196.25 | 0.00 | 0.00 | EMA20 trailing stop hit at 0.3375. |

### TRXUSDT `0629b2ffa602`

- 当前状态：`ARCHIVED`
- 来源扫描：`6a84e67a5013` rank 1

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-08-20 20:07:43 CST | PLAN_CREATED | 0.33730 | n/a | 0.00 | 0.00 | Imported rank 1 from scan 6a84e67a5013; entry zone 0.33427602-0.3348138. |
| 2026-08-21 20:07:17 CST | ARCHIVED | 0.33910 | n/a | 0.00 | 0.00 | Archived because scan 2ee5c0fa058f created a newer WATCHING plan for TRXUSDT. |

### ETHUSDT `fd7033e6abc6`

- 当前状态：`ARCHIVED`
- 来源扫描：`110604e1204a` rank 1

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-08-19 20:06:47 CST | PLAN_CREATED | 1,922.86 | n/a | 0.00 | 0.00 | Imported rank 1 from scan 110604e1204a; entry zone 1910.6153-1917.3912. |
| 2026-08-23 20:06:31 CST | ARCHIVED | 2,411.62 | n/a | 0.00 | 0.00 | Archived because scan 320bc0bceb6a created a newer WATCHING plan for ETHUSDT. |

### BTCUSDT `7b4d014fe7e2`

- 当前状态：`ARCHIVED`
- 来源扫描：`110604e1204a` rank 2

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-08-19 20:06:47 CST | PLAN_CREATED | 64,481.81 | n/a | 0.00 | 0.00 | Imported rank 2 from scan 110604e1204a; entry zone 64260.667-64428.494. |
| 2026-08-23 20:06:31 CST | ARCHIVED | 76,267.73 | n/a | 0.00 | 0.00 | Archived because scan 320bc0bceb6a created a newer WATCHING plan for BTCUSDT. |

### SOLUSDT `6c424aa918fb`

- 当前状态：`ARCHIVED`
- 来源扫描：`110604e1204a` rank 3

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-08-19 20:06:47 CST | PLAN_CREATED | 77.4700 | n/a | 0.00 | 0.00 | Imported rank 3 from scan 110604e1204a; entry zone 76.631137-76.941181. |
| 2026-08-23 20:06:31 CST | ARCHIVED | 92.9600 | n/a | 0.00 | 0.00 | Archived because scan 320bc0bceb6a created a newer WATCHING plan for SOLUSDT. |

### SOLUSDT `4a9a6cbaad0e`

- 当前状态：`ARCHIVED`
- 来源扫描：`741093cc2c86` rank 1

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-08-18 20:06:23 CST | PLAN_CREATED | 76.4700 | n/a | 0.00 | 0.00 | Imported rank 1 from scan 741093cc2c86; entry zone 75.944653-76.280567. |
| 2026-08-19 20:06:47 CST | ARCHIVED | 77.0900 | n/a | 0.00 | 0.00 | Archived because scan 110604e1204a created a newer WATCHING plan for SOLUSDT. |

### BTCUSDT `6360f05a90ec`

- 当前状态：`ARCHIVED`
- 来源扫描：`741093cc2c86` rank 2

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-08-18 20:06:23 CST | PLAN_CREATED | 64,342.23 | n/a | 0.00 | 0.00 | Imported rank 2 from scan 741093cc2c86; entry zone 64038.622-64184.644. |
| 2026-08-19 20:06:47 CST | ARCHIVED | 64,293.10 | n/a | 0.00 | 0.00 | Archived because scan 110604e1204a created a newer WATCHING plan for BTCUSDT. |

### ETHUSDT `ac939ee74e2c`

- 当前状态：`ARCHIVED`
- 来源扫描：`d889ad7bd72e` rank 1

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-08-17 20:05:55 CST | PLAN_CREATED | 1,904.37 | n/a | 0.00 | 0.00 | Imported rank 1 from scan d889ad7bd72e; entry zone 1893.4206-1896.8374. |
| 2026-08-18 12:10:06 CST | RECLAIM_PENDING_SET | 1,894.02 | n/a | 0.00 | 0.00 | Entry zone touched (price=1,894.02) but 4h close 1,894.69 < entry_high 1,896.84; waiting for reclaim. |
| 2026-08-18 16:10:05 CST | API_DELAY_SKIPPED | 1,894.02 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-08-19 20:06:47 CST | ARCHIVED | 1,916.67 | n/a | 0.00 | 0.00 | Archived because scan 110604e1204a created a newer WATCHING plan for ETHUSDT. |

### ZECUSDT `bf97525097f3`

- 当前状态：`STOPPED`
- 来源扫描：`7a562bac13ec` rank 1

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-06-03 20:11:39 CST | WATCHLIST_ADDED | 599.60 | n/a | 0.00 | 0.00 | Imported rank 1 from scan 7a562bac13ec; entry zone 578.56138-600.19857. |
| 2026-06-03 20:11:45 CST | ENTERED | 597.81 | 1.27 | 0.00 | 0.00 | Paper entry triggered at 597.81; quantity 1.2650237. |
| 2026-06-11 11:36:50 CST | STOPPED | 518.76 | 1.27 | -100.00 | 0.00 | Stop loss hit at 518.7601. |

### WLDUSDT `616e1bbfd4c6`

- 当前状态：`STOPPED`
- 来源扫描：`7a562bac13ec` rank 2

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-06-03 20:11:39 CST | WATCHLIST_ADDED | 0.49690 | n/a | 0.00 | 0.00 | Imported rank 2 from scan 7a562bac13ec; entry zone 0.43070929-0.46769821. |
| 2026-06-11 11:36:50 CST | ENTERED | 0.45830 | 707.09 | 0.00 | 0.00 | Paper entry triggered at 0.4583; quantity 707.08606. |
| 2026-07-29 12:10:05 CST | STOPPED | 0.31687 | 707.09 | -100.00 | 0.00 | Stop loss hit at 0.3168745. |

### NEARUSDT `86dd0c09db92`

- 当前状态：`INVALIDATED`
- 来源扫描：`7a562bac13ec` rank 3

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-06-03 20:11:39 CST | WATCHLIST_ADDED | 2.9580 | n/a | 0.00 | 0.00 | Imported rank 3 from scan 7a562bac13ec; entry zone 2.6609857-2.8269643. |
| 2026-06-11 11:36:50 CST | INVALIDATED | 1.9710 | n/a | 0.00 | 0.00 | Plan invalidated before entry: current price is below stop loss. |

### ONDOUSDT `9734a33dea2e`

- 当前状态：`STOPPED`
- 来源扫描：`7a562bac13ec` rank 4

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-06-03 20:11:39 CST | WATCHLIST_ADDED | 0.41690 | n/a | 0.00 | 0.00 | Imported rank 4 from scan 7a562bac13ec; entry zone 0.394505-0.41156786. |
| 2026-06-11 20:47:37 CST | RECLAIM_PENDING | 0.34570 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34570) but 4h close 0.34910 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-11 23:06:26 CST | RECLAIM_PENDING | 0.34620 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34620) but 4h close 0.34910 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-12 20:06:50 CST | RECLAIM_PENDING | 0.36700 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36700) but 4h close 0.36620 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-13 20:06:37 CST | RECLAIM_PENDING_SET | 0.36720 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36720) but 4h close 0.36720 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-14 20:06:28 CST | RECLAIM_PENDING_SET | 0.35550 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.35550) but 4h close 0.35650 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-15 20:06:35 CST | RECLAIM_PENDING_SET | 0.38070 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38070) but 4h close 0.38320 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-16 20:06:52 CST | RECLAIM_PENDING_SET | 0.38400 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38400) but 4h close 0.38470 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-18 20:07:19 CST | RECLAIM_PENDING_SET | 0.36080 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36080) but 4h close 0.36230 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-19 00:10:07 CST | RECLAIM_PENDING_SET | 0.36030 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36030) but 4h close 0.35640 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-19 04:10:05 CST | RECLAIM_PENDING_SET | 0.35920 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.35920) but 4h close 0.35710 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-19 08:10:07 CST | RECLAIM_PENDING_SET | 0.36450 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36450) but 4h close 0.36640 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-19 12:10:09 CST | RECLAIM_PENDING_SET | 0.35930 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.35930) but 4h close 0.35800 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-19 16:10:07 CST | RECLAIM_PENDING_SET | 0.35020 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.35020) but 4h close 0.34910 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-19 20:07:10 CST | RECLAIM_PENDING_SET | 0.34870 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34870) but 4h close 0.34870 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-20 00:10:12 CST | RECLAIM_PENDING_SET | 0.35390 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.35390) but 4h close 0.35490 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-20 04:10:04 CST | RECLAIM_PENDING_SET | 0.35030 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.35030) but 4h close 0.34960 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-20 08:10:05 CST | RECLAIM_PENDING_SET | 0.35420 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.35420) but 4h close 0.35570 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-20 12:10:06 CST | RECLAIM_PENDING_SET | 0.34940 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34940) but 4h close 0.35010 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-20 16:10:08 CST | RECLAIM_PENDING_SET | 0.35030 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.35030) but 4h close 0.35050 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-20 20:07:11 CST | RECLAIM_PENDING_SET | 0.34860 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34860) but 4h close 0.34790 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-21 00:10:28 CST | RECLAIM_PENDING_SET | 0.34250 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34250) but 4h close 0.34440 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-21 04:10:04 CST | RECLAIM_PENDING_SET | 0.33880 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33880) but 4h close 0.33890 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-21 08:10:04 CST | RECLAIM_PENDING_SET | 0.34220 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34220) but 4h close 0.34360 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-21 12:10:07 CST | RECLAIM_PENDING_SET | 0.34040 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34040) but 4h close 0.34030 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-21 16:10:07 CST | RECLAIM_PENDING_SET | 0.33870 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33870) but 4h close 0.33880 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-21 20:07:11 CST | RECLAIM_PENDING_SET | 0.33780 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33780) but 4h close 0.33700 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-22 00:10:11 CST | RECLAIM_PENDING_SET | 0.34150 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34150) but 4h close 0.34170 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-22 04:10:05 CST | RECLAIM_PENDING_SET | 0.34000 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34000) but 4h close 0.34050 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-22 08:10:04 CST | RECLAIM_PENDING_SET | 0.33250 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33250) but 4h close 0.32980 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-22 12:10:06 CST | RECLAIM_PENDING_SET | 0.33460 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33460) but 4h close 0.33360 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-22 16:10:07 CST | RECLAIM_PENDING_SET | 0.33750 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33750) but 4h close 0.33750 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-22 20:07:12 CST | RECLAIM_PENDING_SET | 0.34000 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34000) but 4h close 0.33940 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-23 00:10:08 CST | RECLAIM_PENDING_SET | 0.33200 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33200) but 4h close 0.33310 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-23 04:10:05 CST | RECLAIM_PENDING_SET | 0.33200 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33200) but 4h close 0.33080 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-23 08:10:05 CST | RECLAIM_PENDING_SET | 0.32830 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32830) but 4h close 0.32910 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-23 12:10:06 CST | RECLAIM_PENDING_SET | 0.32440 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32440) but 4h close 0.32480 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-23 16:10:09 CST | RECLAIM_PENDING_SET | 0.31670 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31670) but 4h close 0.31450 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-23 20:07:47 CST | RECLAIM_PENDING_SET | 0.31340 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31340) but 4h close 0.31360 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-24 00:10:21 CST | RECLAIM_PENDING_SET | 0.31260 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31260) but 4h close 0.31100 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-24 04:10:05 CST | RECLAIM_PENDING_SET | 0.31440 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31440) but 4h close 0.31160 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-24 08:10:05 CST | RECLAIM_PENDING_SET | 0.31540 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31540) but 4h close 0.31480 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-24 12:10:05 CST | RECLAIM_PENDING_SET | 0.30870 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.30870) but 4h close 0.30920 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-24 16:10:08 CST | RECLAIM_PENDING_SET | 0.30820 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.30820) but 4h close 0.30730 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-24 20:06:32 CST | RECLAIM_PENDING_SET | 0.30810 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.30810) but 4h close 0.30700 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-25 00:10:10 CST | RECLAIM_PENDING_SET | 0.30040 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.30040) but 4h close 0.29840 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-25 04:10:05 CST | RECLAIM_PENDING_SET | 0.30620 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.30620) but 4h close 0.30190 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-25 08:10:05 CST | RECLAIM_PENDING_SET | 0.31700 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31700) but 4h close 0.31450 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-25 12:10:09 CST | RECLAIM_PENDING_SET | 0.31510 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31510) but 4h close 0.31510 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-25 20:08:44 CST | RECLAIM_PENDING_SET | 0.31240 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31240) but 4h close 0.31280 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-26 00:10:08 CST | RECLAIM_PENDING_SET | 0.31290 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31290) but 4h close 0.30900 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-26 04:10:05 CST | RECLAIM_PENDING_SET | 0.30760 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.30760) but 4h close 0.30680 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-26 08:10:05 CST | RECLAIM_PENDING_SET | 0.31560 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31560) but 4h close 0.31410 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-26 12:10:06 CST | RECLAIM_PENDING_SET | 0.30870 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.30870) but 4h close 0.30920 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-26 16:10:10 CST | RECLAIM_PENDING_SET | 0.31500 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31500) but 4h close 0.31730 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-26 20:06:27 CST | RECLAIM_PENDING_SET | 0.30810 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.30810) but 4h close 0.30670 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-27 00:10:09 CST | RECLAIM_PENDING_SET | 0.31540 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31540) but 4h close 0.31540 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-27 04:10:06 CST | RECLAIM_PENDING_SET | 0.31900 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31900) but 4h close 0.31740 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-27 08:10:05 CST | RECLAIM_PENDING_SET | 0.31780 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31780) but 4h close 0.31720 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-27 12:10:09 CST | RECLAIM_PENDING_SET | 0.32210 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32210) but 4h close 0.32120 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-27 16:10:08 CST | RECLAIM_PENDING_SET | 0.31850 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31850) but 4h close 0.31940 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-27 20:06:37 CST | RECLAIM_PENDING_SET | 0.31830 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31830) but 4h close 0.31820 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-28 00:10:11 CST | RECLAIM_PENDING_SET | 0.31890 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31890) but 4h close 0.31910 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-28 04:10:05 CST | RECLAIM_PENDING_SET | 0.31250 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31250) but 4h close 0.31200 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-28 08:10:05 CST | RECLAIM_PENDING_SET | 0.31220 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31220) but 4h close 0.31110 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-28 12:10:05 CST | RECLAIM_PENDING_SET | 0.30970 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.30970) but 4h close 0.31040 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-28 16:10:08 CST | RECLAIM_PENDING_SET | 0.30990 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.30990) but 4h close 0.31070 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-28 20:05:59 CST | RECLAIM_PENDING_SET | 0.31000 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31000) but 4h close 0.31000 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-29 00:10:12 CST | RECLAIM_PENDING_SET | 0.30850 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.30850) but 4h close 0.30850 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-29 04:10:05 CST | RECLAIM_PENDING_SET | 0.30710 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.30710) but 4h close 0.30750 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-29 08:10:05 CST | RECLAIM_PENDING_SET | 0.30840 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.30840) but 4h close 0.30980 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-29 12:10:08 CST | RECLAIM_PENDING_SET | 0.31150 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31150) but 4h close 0.31250 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-29 16:10:06 CST | RECLAIM_PENDING_SET | 0.31240 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31240) but 4h close 0.31160 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-29 20:06:29 CST | RECLAIM_PENDING_SET | 0.31420 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31420) but 4h close 0.31110 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-30 00:10:11 CST | RECLAIM_PENDING_SET | 0.31240 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31240) but 4h close 0.31220 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-30 04:10:06 CST | RECLAIM_PENDING_SET | 0.31980 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31980) but 4h close 0.31970 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-30 08:10:06 CST | RECLAIM_PENDING_SET | 0.31610 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31610) but 4h close 0.31740 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-30 12:10:09 CST | RECLAIM_PENDING_SET | 0.31130 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31130) but 4h close 0.31220 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-30 16:10:07 CST | RECLAIM_PENDING_SET | 0.31330 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31330) but 4h close 0.31430 < entry_high 0.41157; waiting for reclaim. |
| 2026-06-30 20:06:47 CST | RECLAIM_PENDING_SET | 0.30830 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.30830) but 4h close 0.30900 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-01 00:10:10 CST | RECLAIM_PENDING_SET | 0.30990 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.30990) but 4h close 0.30890 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-01 04:10:05 CST | RECLAIM_PENDING_SET | 0.31290 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31290) but 4h close 0.31200 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-01 08:10:05 CST | RECLAIM_PENDING_SET | 0.30880 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.30880) but 4h close 0.30840 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-01 12:10:07 CST | RECLAIM_PENDING_SET | 0.31550 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31550) but 4h close 0.31480 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-01 16:10:09 CST | RECLAIM_PENDING_SET | 0.31030 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31030) but 4h close 0.31150 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-01 20:06:39 CST | RECLAIM_PENDING_SET | 0.30980 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.30980) but 4h close 0.31060 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-02 00:10:10 CST | RECLAIM_PENDING_SET | 0.32060 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32060) but 4h close 0.32070 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-02 04:10:05 CST | RECLAIM_PENDING_SET | 0.31780 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31780) but 4h close 0.31830 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-02 08:10:05 CST | RECLAIM_PENDING_SET | 0.32450 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32450) but 4h close 0.32470 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-02 12:10:09 CST | RECLAIM_PENDING_SET | 0.33230 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33230) but 4h close 0.33370 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-02 16:10:07 CST | RECLAIM_PENDING_SET | 0.33210 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33210) but 4h close 0.33080 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-02 20:07:02 CST | RECLAIM_PENDING_SET | 0.33470 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33470) but 4h close 0.33410 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-03 00:10:08 CST | RECLAIM_PENDING_SET | 0.33380 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33380) but 4h close 0.33300 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-03 04:10:05 CST | RECLAIM_PENDING_SET | 0.33140 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33140) but 4h close 0.33130 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-03 08:10:05 CST | RECLAIM_PENDING_SET | 0.32790 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32790) but 4h close 0.32840 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-03 12:10:06 CST | RECLAIM_PENDING_SET | 0.33040 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33040) but 4h close 0.33180 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-03 16:10:06 CST | RECLAIM_PENDING_SET | 0.33030 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33030) but 4h close 0.33060 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-03 20:06:10 CST | RECLAIM_PENDING_SET | 0.33420 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33420) but 4h close 0.33390 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-04 00:10:08 CST | RECLAIM_PENDING_SET | 0.33210 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33210) but 4h close 0.33220 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-04 04:10:06 CST | RECLAIM_PENDING_SET | 0.33620 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33620) but 4h close 0.33530 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-04 08:10:05 CST | RECLAIM_PENDING_SET | 0.33500 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33500) but 4h close 0.33410 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-04 12:10:08 CST | RECLAIM_PENDING_SET | 0.33630 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33630) but 4h close 0.33600 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-04 16:10:07 CST | RECLAIM_PENDING_SET | 0.33310 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33310) but 4h close 0.33280 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-04 20:06:18 CST | RECLAIM_PENDING_SET | 0.33210 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33210) but 4h close 0.33160 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-05 04:10:08 CST | RECLAIM_PENDING_SET | 0.34000 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34000) but 4h close 0.33990 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-05 08:10:05 CST | RECLAIM_PENDING_SET | 0.33390 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33390) but 4h close 0.33580 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-05 12:10:06 CST | RECLAIM_PENDING_SET | 0.32770 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32770) but 4h close 0.32720 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-08 00:10:08 CST | RECLAIM_PENDING_SET | 0.33540 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33540) but 4h close 0.33700 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-08 04:10:06 CST | RECLAIM_PENDING_SET | 0.33100 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33100) but 4h close 0.33150 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-08 08:10:05 CST | RECLAIM_PENDING_SET | 0.32930 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32930) but 4h close 0.32780 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-08 12:10:05 CST | RECLAIM_PENDING_SET | 0.32710 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32710) but 4h close 0.32780 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-08 16:10:23 CST | RECLAIM_PENDING_SET | 0.32210 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32210) but 4h close 0.32090 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-08 20:06:22 CST | RECLAIM_PENDING_SET | 0.32020 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32020) but 4h close 0.31960 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-09 00:10:12 CST | RECLAIM_PENDING_SET | 0.31340 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31340) but 4h close 0.31160 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-09 04:10:05 CST | RECLAIM_PENDING_SET | 0.31500 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31500) but 4h close 0.31520 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-09 08:10:04 CST | RECLAIM_PENDING_SET | 0.31510 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31510) but 4h close 0.31600 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-09 12:10:05 CST | RECLAIM_PENDING_SET | 0.31400 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31400) but 4h close 0.31340 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-09 16:10:33 CST | RECLAIM_PENDING_SET | 0.31880 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31880) but 4h close 0.31910 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-09 20:06:06 CST | RECLAIM_PENDING_SET | 0.31710 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31710) but 4h close 0.31810 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-10 00:10:11 CST | RECLAIM_PENDING_SET | 0.31710 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31710) but 4h close 0.31700 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-10 04:10:05 CST | RECLAIM_PENDING_SET | 0.31810 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31810) but 4h close 0.31850 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-10 08:10:05 CST | RECLAIM_PENDING_SET | 0.31610 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31610) but 4h close 0.31670 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-10 12:10:12 CST | RECLAIM_PENDING_SET | 0.32090 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32090) but 4h close 0.32060 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-10 16:10:16 CST | RECLAIM_PENDING_SET | 0.32090 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32090) but 4h close 0.32100 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-10 20:05:56 CST | RECLAIM_PENDING_SET | 0.32670 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32670) but 4h close 0.32720 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-11 00:10:13 CST | RECLAIM_PENDING_SET | 0.32610 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32610) but 4h close 0.32640 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-11 04:10:05 CST | RECLAIM_PENDING_SET | 0.32650 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32650) but 4h close 0.32650 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-11 08:10:05 CST | RECLAIM_PENDING_SET | 0.32870 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32870) but 4h close 0.32840 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-11 22:27:23 CST | RECLAIM_PENDING_SET | 0.33610 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33610) but 4h close 0.33370 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-12 00:10:20 CST | RECLAIM_PENDING_SET | 0.33280 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33280) but 4h close 0.33440 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-12 04:10:04 CST | RECLAIM_PENDING_SET | 0.33520 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33520) but 4h close 0.33480 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-12 08:10:05 CST | RECLAIM_PENDING_SET | 0.32300 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32300) but 4h close 0.32420 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-12 12:10:07 CST | RECLAIM_PENDING_SET | 0.32670 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32670) but 4h close 0.32630 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-12 16:10:10 CST | RECLAIM_PENDING_SET | 0.32720 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32720) but 4h close 0.32570 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-12 20:05:54 CST | RECLAIM_PENDING_SET | 0.32920 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32920) but 4h close 0.32870 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-13 00:10:12 CST | RECLAIM_PENDING_SET | 0.32860 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32860) but 4h close 0.32760 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-13 04:10:04 CST | RECLAIM_PENDING_SET | 0.32560 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32560) but 4h close 0.32710 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-13 08:10:04 CST | RECLAIM_PENDING_SET | 0.32530 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32530) but 4h close 0.32290 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-13 12:10:08 CST | RECLAIM_PENDING_SET | 0.31700 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31700) but 4h close 0.31660 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-13 16:11:22 CST | RECLAIM_PENDING_SET | 0.31940 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31940) but 4h close 0.31900 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-13 20:07:34 CST | RECLAIM_PENDING_SET | 0.31800 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31800) but 4h close 0.31850 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-14 00:10:11 CST | RECLAIM_PENDING_SET | 0.31630 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31630) but 4h close 0.31590 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-14 04:10:05 CST | RECLAIM_PENDING_SET | 0.31270 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31270) but 4h close 0.31330 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-14 08:10:04 CST | RECLAIM_PENDING_SET | 0.30950 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.30950) but 4h close 0.31090 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-14 12:10:04 CST | RECLAIM_PENDING_SET | 0.30710 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.30710) but 4h close 0.30620 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-14 16:10:04 CST | RECLAIM_PENDING_SET | 0.30730 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.30730) but 4h close 0.30780 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-14 20:06:09 CST | RECLAIM_PENDING_SET | 0.30710 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.30710) but 4h close 0.30800 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-15 00:10:12 CST | RECLAIM_PENDING_SET | 0.31670 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31670) but 4h close 0.31550 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-15 04:10:05 CST | RECLAIM_PENDING_SET | 0.31490 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31490) but 4h close 0.31530 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-15 08:10:04 CST | RECLAIM_PENDING_SET | 0.31570 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31570) but 4h close 0.31490 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-15 12:10:12 CST | RECLAIM_PENDING_SET | 0.32250 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32250) but 4h close 0.32220 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-15 16:10:31 CST | RECLAIM_PENDING_SET | 0.31730 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.31730) but 4h close 0.31820 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-15 20:06:14 CST | RECLAIM_PENDING_SET | 0.32300 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32300) but 4h close 0.32310 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-16 00:10:15 CST | RECLAIM_PENDING_SET | 0.33160 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33160) but 4h close 0.33340 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-16 04:10:06 CST | RECLAIM_PENDING_SET | 0.34790 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34790) but 4h close 0.33390 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-16 08:10:05 CST | RECLAIM_PENDING_SET | 0.36700 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36700) but 4h close 0.36510 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-16 12:10:07 CST | RECLAIM_PENDING_SET | 0.36430 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36430) but 4h close 0.36820 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-16 16:10:09 CST | RECLAIM_PENDING_SET | 0.37020 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37020) but 4h close 0.37070 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-16 20:06:19 CST | RECLAIM_PENDING_SET | 0.37370 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37370) but 4h close 0.37440 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-17 00:10:11 CST | RECLAIM_PENDING_SET | 0.38290 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38290) but 4h close 0.38420 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-17 04:10:05 CST | RECLAIM_PENDING_SET | 0.37750 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37750) but 4h close 0.37590 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-17 08:10:05 CST | RECLAIM_PENDING_SET | 0.36440 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36440) but 4h close 0.36390 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-17 12:10:07 CST | RECLAIM_PENDING_SET | 0.36930 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36930) but 4h close 0.36800 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-17 16:10:09 CST | RECLAIM_PENDING_SET | 0.36480 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36480) but 4h close 0.36420 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-17 20:06:35 CST | RECLAIM_PENDING_SET | 0.38130 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38130) but 4h close 0.38040 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-18 00:10:15 CST | RECLAIM_PENDING_SET | 0.37590 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37590) but 4h close 0.37800 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-18 04:10:05 CST | RECLAIM_PENDING_SET | 0.37310 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37310) but 4h close 0.37540 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-18 08:10:04 CST | RECLAIM_PENDING_SET | 0.37180 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37180) but 4h close 0.37310 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-18 12:10:06 CST | RECLAIM_PENDING_SET | 0.37600 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37600) but 4h close 0.37810 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-18 16:10:04 CST | RECLAIM_PENDING_SET | 0.36680 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36680) but 4h close 0.36670 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-18 20:05:42 CST | RECLAIM_PENDING_SET | 0.34540 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34540) but 4h close 0.34400 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-19 00:10:08 CST | RECLAIM_PENDING_SET | 0.33900 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33900) but 4h close 0.34000 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-19 04:10:04 CST | RECLAIM_PENDING_SET | 0.34960 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34960) but 4h close 0.34840 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-19 08:10:04 CST | RECLAIM_PENDING_SET | 0.34540 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34540) but 4h close 0.34700 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-19 12:10:04 CST | RECLAIM_PENDING_SET | 0.34230 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34230) but 4h close 0.34280 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-19 16:10:05 CST | RECLAIM_PENDING_SET | 0.35030 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.35030) but 4h close 0.35100 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-19 20:05:40 CST | RECLAIM_PENDING_SET | 0.35120 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.35120) but 4h close 0.35310 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-20 00:10:05 CST | RECLAIM_PENDING_SET | 0.34680 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34680) but 4h close 0.34800 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-20 04:10:04 CST | RECLAIM_PENDING_SET | 0.34890 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34890) but 4h close 0.34750 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-20 08:10:04 CST | RECLAIM_PENDING_SET | 0.34750 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34750) but 4h close 0.34560 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-20 12:10:05 CST | RECLAIM_PENDING_SET | 0.34510 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34510) but 4h close 0.34610 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-20 16:10:11 CST | RECLAIM_PENDING_SET | 0.34250 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34250) but 4h close 0.34290 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-20 20:05:58 CST | RECLAIM_PENDING_SET | 0.35220 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.35220) but 4h close 0.35400 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-21 00:10:44 CST | RECLAIM_PENDING_SET | 0.35440 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.35440) but 4h close 0.35310 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-21 04:10:06 CST | RECLAIM_PENDING_SET | 0.35530 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.35530) but 4h close 0.35630 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-21 08:10:05 CST | RECLAIM_PENDING_SET | 0.35810 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.35810) but 4h close 0.35830 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-21 12:10:07 CST | RECLAIM_PENDING_SET | 0.36240 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36240) but 4h close 0.36360 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-21 16:10:54 CST | RECLAIM_PENDING_SET | 0.39130 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.39130) but 4h close 0.39060 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-21 20:06:17 CST | RECLAIM_PENDING_SET | 0.40260 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40260) but 4h close 0.40110 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-22 04:10:04 CST | RECLAIM_PENDING_SET | 0.40180 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40180) but 4h close 0.40130 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-22 08:10:05 CST | RECLAIM_PENDING_SET | 0.40420 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40420) but 4h close 0.40170 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-22 12:10:10 CST | RECLAIM_PENDING_SET | 0.40000 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40000) but 4h close 0.39670 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-22 16:10:16 CST | RECLAIM_PENDING_SET | 0.40230 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40230) but 4h close 0.40000 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-22 20:05:50 CST | RECLAIM_PENDING_SET | 0.40720 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40720) but 4h close 0.41040 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-23 12:10:08 CST | RECLAIM_PENDING_SET | 0.40870 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40870) but 4h close 0.40990 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-23 16:10:18 CST | RECLAIM_PENDING_SET | 0.40630 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40630) but 4h close 0.40500 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-23 20:05:53 CST | RECLAIM_PENDING_SET | 0.40190 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40190) but 4h close 0.40380 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-24 00:10:09 CST | RECLAIM_PENDING_SET | 0.40050 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40050) but 4h close 0.40080 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-24 04:10:07 CST | RECLAIM_PENDING_SET | 0.40250 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40250) but 4h close 0.40100 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-24 08:10:05 CST | RECLAIM_PENDING_SET | 0.40050 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40050) but 4h close 0.40140 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-24 12:10:07 CST | RECLAIM_PENDING_SET | 0.40500 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40500) but 4h close 0.40460 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-24 16:10:07 CST | RECLAIM_PENDING_SET | 0.39910 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.39910) but 4h close 0.40080 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-24 20:06:01 CST | RECLAIM_PENDING_SET | 0.39360 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.39360) but 4h close 0.39350 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-25 00:10:38 CST | RECLAIM_PENDING_SET | 0.39450 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.39450) but 4h close 0.39390 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-25 04:10:05 CST | RECLAIM_PENDING_SET | 0.38880 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38880) but 4h close 0.38960 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-25 08:10:05 CST | RECLAIM_PENDING_SET | 0.38120 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38120) but 4h close 0.38370 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-25 12:10:07 CST | RECLAIM_PENDING_SET | 0.37610 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37610) but 4h close 0.37520 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-25 16:10:06 CST | RECLAIM_PENDING_SET | 0.37670 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37670) but 4h close 0.37700 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-25 20:05:50 CST | RECLAIM_PENDING_SET | 0.38050 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38050) but 4h close 0.38020 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-26 00:10:06 CST | RECLAIM_PENDING_SET | 0.38100 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38100) but 4h close 0.38130 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-26 04:10:04 CST | RECLAIM_PENDING_SET | 0.38290 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38290) but 4h close 0.38300 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-26 08:10:05 CST | RECLAIM_PENDING_SET | 0.37880 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37880) but 4h close 0.37830 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-26 12:10:05 CST | RECLAIM_PENDING_SET | 0.38400 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38400) but 4h close 0.38500 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-26 16:10:06 CST | RECLAIM_PENDING_SET | 0.38660 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38660) but 4h close 0.38750 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-26 20:06:28 CST | RECLAIM_PENDING_SET | 0.38590 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38590) but 4h close 0.38450 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-27 00:10:11 CST | RECLAIM_PENDING_SET | 0.40150 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40150) but 4h close 0.39590 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-27 04:10:05 CST | RECLAIM_PENDING_SET | 0.40010 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40010) but 4h close 0.40030 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-27 08:10:05 CST | RECLAIM_PENDING_SET | 0.40360 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40360) but 4h close 0.40510 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-27 12:10:06 CST | RECLAIM_PENDING_SET | 0.40450 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40450) but 4h close 0.40570 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-27 20:05:56 CST | RECLAIM_PENDING_SET | 0.40720 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40720) but 4h close 0.40590 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-28 00:10:07 CST | RECLAIM_PENDING_SET | 0.40210 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40210) but 4h close 0.40310 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-28 04:10:05 CST | RECLAIM_PENDING_SET | 0.40280 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40280) but 4h close 0.40450 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-28 08:10:05 CST | RECLAIM_PENDING_SET | 0.39460 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.39460) but 4h close 0.39420 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-28 12:10:06 CST | RECLAIM_PENDING_SET | 0.39220 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.39220) but 4h close 0.39210 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-28 16:10:06 CST | RECLAIM_PENDING_SET | 0.38990 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38990) but 4h close 0.39020 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-28 20:06:20 CST | RECLAIM_PENDING_SET | 0.38930 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38930) but 4h close 0.38950 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-29 00:10:10 CST | RECLAIM_PENDING_SET | 0.41030 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.41030) but 4h close 0.41000 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-29 04:10:05 CST | RECLAIM_PENDING_SET | 0.40380 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40380) but 4h close 0.40610 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-29 08:10:06 CST | RECLAIM_PENDING_SET | 0.40720 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40720) but 4h close 0.40620 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-29 12:10:06 CST | RECLAIM_PENDING_SET | 0.39590 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.39590) but 4h close 0.39420 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-29 16:10:56 CST | API_DELAY_SKIPPED | 0.40420 | n/a | 0.00 | 0.00 | 4h kline unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-07-29 20:06:35 CST | RECLAIM_PENDING_SET | 0.40090 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40090) but 4h close 0.40400 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-30 00:10:09 CST | RECLAIM_PENDING_SET | 0.39180 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.39180) but 4h close 0.39360 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-30 04:10:04 CST | RECLAIM_PENDING_SET | 0.39510 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.39510) but 4h close 0.39830 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-30 08:10:04 CST | RECLAIM_PENDING_SET | 0.40450 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40450) but 4h close 0.40380 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-30 12:10:05 CST | RECLAIM_PENDING_SET | 0.40310 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40310) but 4h close 0.40270 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-31 00:10:02 CST | API_DELAY_SKIPPED | 0.42330 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-07-31 04:10:02 CST | API_DELAY_SKIPPED | 0.42330 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-07-31 08:10:02 CST | API_DELAY_SKIPPED | 0.42330 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-07-31 12:10:04 CST | RECLAIM_PENDING_SET | 0.40740 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40740) but 4h close 0.40800 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-31 16:10:04 CST | RECLAIM_PENDING_SET | 0.40490 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40490) but 4h close 0.40440 < entry_high 0.41157; waiting for reclaim. |
| 2026-07-31 20:08:33 CST | RECLAIM_PENDING_SET | 0.40160 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40160) but 4h close 0.40230 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-01 00:10:05 CST | RECLAIM_PENDING_SET | 0.39910 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.39910) but 4h close 0.39820 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-01 04:10:04 CST | RECLAIM_PENDING_SET | 0.39700 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.39700) but 4h close 0.39670 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-01 08:10:04 CST | RECLAIM_PENDING_SET | 0.39150 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.39150) but 4h close 0.39020 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-01 12:10:06 CST | RECLAIM_PENDING_SET | 0.39270 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.39270) but 4h close 0.39210 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-01 16:10:08 CST | RECLAIM_PENDING_SET | 0.38560 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38560) but 4h close 0.38640 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-01 20:05:41 CST | RECLAIM_PENDING_SET | 0.38630 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38630) but 4h close 0.38550 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-02 00:10:21 CST | RECLAIM_PENDING_SET | 0.38680 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38680) but 4h close 0.38770 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-02 04:10:04 CST | RECLAIM_PENDING_SET | 0.37800 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37800) but 4h close 0.37850 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-02 08:10:04 CST | RECLAIM_PENDING_SET | 0.38090 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38090) but 4h close 0.38000 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-02 12:10:04 CST | RECLAIM_PENDING_SET | 0.39320 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.39320) but 4h close 0.39430 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-02 16:10:04 CST | RECLAIM_PENDING_SET | 0.39090 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.39090) but 4h close 0.39200 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-02 20:05:57 CST | RECLAIM_PENDING_SET | 0.38450 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38450) but 4h close 0.38480 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-03 00:10:02 CST | API_DELAY_SKIPPED | 0.38450 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-08-03 04:10:02 CST | API_DELAY_SKIPPED | 0.38450 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-08-03 08:10:03 CST | API_DELAY_SKIPPED | 0.38450 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-08-03 12:10:04 CST | API_DELAY_SKIPPED | 0.38450 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-08-03 16:10:02 CST | API_DELAY_SKIPPED | 0.38450 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-08-04 00:10:02 CST | API_DELAY_SKIPPED | 0.38450 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-08-04 04:10:02 CST | API_DELAY_SKIPPED | 0.38450 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-08-04 08:10:02 CST | API_DELAY_SKIPPED | 0.38450 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-08-04 12:10:04 CST | API_DELAY_SKIPPED | 0.38450 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-08-04 16:10:02 CST | API_DELAY_SKIPPED | 0.38450 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-08-05 22:23:44 CST | RECLAIM_PENDING_SET | 0.38160 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38160) but 4h close 0.38400 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-06 00:10:03 CST | API_DELAY_SKIPPED | 0.38160 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-08-06 04:10:01 CST | API_DELAY_SKIPPED | 0.38160 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-08-06 08:10:03 CST | API_DELAY_SKIPPED | 0.38160 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-08-06 12:10:02 CST | API_DELAY_SKIPPED | 0.38160 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-08-06 16:10:02 CST | API_DELAY_SKIPPED | 0.38160 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-08-07 00:10:02 CST | API_DELAY_SKIPPED | 0.38160 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-08-07 04:10:02 CST | API_DELAY_SKIPPED | 0.38160 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-08-07 08:10:03 CST | API_DELAY_SKIPPED | 0.38160 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-08-07 12:10:02 CST | API_DELAY_SKIPPED | 0.38160 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: HTTPError: HTTP Error 451:  |
| 2026-08-07 16:10:02 CST | API_DELAY_SKIPPED | 0.38160 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-08-08 00:10:03 CST | API_DELAY_SKIPPED | 0.38160 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-08-08 04:10:02 CST | API_DELAY_SKIPPED | 0.38160 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-08-08 08:10:02 CST | API_DELAY_SKIPPED | 0.38160 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-08-08 12:10:02 CST | API_DELAY_SKIPPED | 0.38160 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-08-08 16:10:03 CST | API_DELAY_SKIPPED | 0.38160 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-08-09 00:10:02 CST | API_DELAY_SKIPPED | 0.38160 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-08-09 04:10:02 CST | API_DELAY_SKIPPED | 0.38160 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-08-09 08:10:02 CST | API_DELAY_SKIPPED | 0.38160 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-08-09 12:10:02 CST | API_DELAY_SKIPPED | 0.38160 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-08-09 16:10:03 CST | API_DELAY_SKIPPED | 0.38160 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-08-09 20:06:00 CST | RECLAIM_PENDING_SET | 0.34760 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34760) but 4h close 0.34800 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-10 00:10:21 CST | RECLAIM_PENDING_SET | 0.35350 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.35350) but 4h close 0.35420 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-10 04:10:06 CST | RECLAIM_PENDING_SET | 0.35240 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.35240) but 4h close 0.35190 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-10 08:10:07 CST | RECLAIM_PENDING_SET | 0.35090 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.35090) but 4h close 0.34840 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-10 12:10:05 CST | RECLAIM_PENDING_SET | 0.34940 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34940) but 4h close 0.34850 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-10 16:10:17 CST | RECLAIM_PENDING_SET | 0.35250 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.35250) but 4h close 0.35250 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-10 20:06:48 CST | RECLAIM_PENDING_SET | 0.35300 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.35300) but 4h close 0.35400 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-11 00:10:12 CST | RECLAIM_PENDING_SET | 0.34750 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34750) but 4h close 0.34710 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-11 04:10:05 CST | RECLAIM_PENDING_SET | 0.34550 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34550) but 4h close 0.34480 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-11 08:10:05 CST | RECLAIM_PENDING_SET | 0.33730 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33730) but 4h close 0.34000 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-11 12:10:05 CST | RECLAIM_PENDING_SET | 0.33970 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33970) but 4h close 0.33990 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-11 16:10:42 CST | RECLAIM_PENDING_SET | 0.33770 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33770) but 4h close 0.33740 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-11 20:06:26 CST | RECLAIM_PENDING_SET | 0.33920 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33920) but 4h close 0.33980 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-12 00:10:10 CST | RECLAIM_PENDING_SET | 0.33360 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33360) but 4h close 0.33330 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-12 04:10:05 CST | RECLAIM_PENDING_SET | 0.33770 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33770) but 4h close 0.33610 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-12 08:10:05 CST | RECLAIM_PENDING_SET | 0.33580 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33580) but 4h close 0.33600 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-13 00:10:09 CST | RECLAIM_PENDING_SET | 0.33400 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33400) but 4h close 0.33470 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-13 04:10:04 CST | RECLAIM_PENDING_SET | 0.33130 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33130) but 4h close 0.33070 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-13 08:10:05 CST | RECLAIM_PENDING_SET | 0.33290 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33290) but 4h close 0.33050 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-13 12:10:06 CST | RECLAIM_PENDING_SET | 0.33550 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33550) but 4h close 0.33480 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-13 16:10:07 CST | RECLAIM_PENDING_SET | 0.33460 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33460) but 4h close 0.33480 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-13 20:06:26 CST | RECLAIM_PENDING_SET | 0.33260 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33260) but 4h close 0.33250 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-14 00:10:09 CST | RECLAIM_PENDING_SET | 0.33380 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33380) but 4h close 0.33480 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-14 04:10:06 CST | RECLAIM_PENDING_SET | 0.33340 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33340) but 4h close 0.33330 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-14 08:10:07 CST | RECLAIM_PENDING_SET | 0.33470 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33470) but 4h close 0.33500 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-14 12:10:09 CST | RECLAIM_PENDING_SET | 0.33210 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33210) but 4h close 0.33070 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-14 16:11:22 CST | RECLAIM_PENDING_SET | 0.33130 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33130) but 4h close 0.33120 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-14 20:06:09 CST | RECLAIM_PENDING_SET | 0.32660 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32660) but 4h close 0.32680 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-15 00:10:09 CST | RECLAIM_PENDING_SET | 0.32720 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32720) but 4h close 0.32720 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-15 04:10:11 CST | RECLAIM_PENDING_SET | 0.32460 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32460) but 4h close 0.32410 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-15 08:10:05 CST | RECLAIM_PENDING_SET | 0.32770 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32770) but 4h close 0.32730 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-15 12:10:14 CST | RECLAIM_PENDING_SET | 0.33010 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33010) but 4h close 0.33050 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-15 16:10:08 CST | RECLAIM_PENDING_SET | 0.32620 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32620) but 4h close 0.32630 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-15 20:06:01 CST | RECLAIM_PENDING_SET | 0.32570 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32570) but 4h close 0.32600 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-16 00:10:06 CST | RECLAIM_PENDING_SET | 0.32710 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32710) but 4h close 0.32710 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-16 04:10:05 CST | RECLAIM_PENDING_SET | 0.32550 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32550) but 4h close 0.32560 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-16 08:10:05 CST | RECLAIM_PENDING_SET | 0.32400 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32400) but 4h close 0.32350 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-16 12:10:06 CST | RECLAIM_PENDING_SET | 0.32500 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32500) but 4h close 0.32480 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-16 16:10:07 CST | RECLAIM_PENDING_SET | 0.32430 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32430) but 4h close 0.32430 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-16 20:05:56 CST | RECLAIM_PENDING_SET | 0.32620 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32620) but 4h close 0.32620 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-17 00:10:07 CST | RECLAIM_PENDING_SET | 0.33260 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33260) but 4h close 0.33280 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-17 04:10:09 CST | RECLAIM_PENDING_SET | 0.33190 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33190) but 4h close 0.33200 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-17 08:10:05 CST | RECLAIM_PENDING_SET | 0.33090 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33090) but 4h close 0.33050 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-17 12:10:08 CST | RECLAIM_PENDING_SET | 0.33440 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33440) but 4h close 0.33380 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-17 16:10:12 CST | RECLAIM_PENDING_SET | 0.33660 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33660) but 4h close 0.33830 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-17 20:05:57 CST | RECLAIM_PENDING_SET | 0.34060 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34060) but 4h close 0.34100 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-18 00:10:10 CST | RECLAIM_PENDING_SET | 0.33800 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33800) but 4h close 0.33870 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-18 04:10:05 CST | RECLAIM_PENDING_SET | 0.33230 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33230) but 4h close 0.33310 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-18 08:10:06 CST | RECLAIM_PENDING_SET | 0.33540 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33540) but 4h close 0.33640 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-18 12:10:05 CST | RECLAIM_PENDING_SET | 0.33060 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33060) but 4h close 0.33040 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-18 16:10:05 CST | API_DELAY_SKIPPED | 0.33060 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-08-18 20:06:24 CST | RECLAIM_PENDING_SET | 0.33170 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33170) but 4h close 0.33150 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-19 00:10:19 CST | RECLAIM_PENDING_SET | 0.33320 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33320) but 4h close 0.33390 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-19 04:10:06 CST | RECLAIM_PENDING_SET | 0.33080 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.33080) but 4h close 0.33080 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-19 08:10:06 CST | RECLAIM_PENDING_SET | 0.32520 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32520) but 4h close 0.32630 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-19 12:10:07 CST | RECLAIM_PENDING_SET | 0.32490 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32490) but 4h close 0.32570 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-19 16:10:10 CST | RECLAIM_PENDING_SET | 0.32420 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32420) but 4h close 0.32450 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-19 20:06:51 CST | RECLAIM_PENDING_SET | 0.32540 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.32540) but 4h close 0.32590 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-20 00:10:13 CST | RECLAIM_PENDING_SET | 0.34030 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34030) but 4h close 0.34030 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-20 04:10:07 CST | RECLAIM_PENDING_SET | 0.34200 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34200) but 4h close 0.34120 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-20 08:10:06 CST | RECLAIM_PENDING_SET | 0.34710 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34710) but 4h close 0.34720 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-20 12:10:12 CST | RECLAIM_PENDING_SET | 0.34320 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34320) but 4h close 0.34200 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-20 16:10:08 CST | RECLAIM_PENDING_SET | 0.34590 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34590) but 4h close 0.34360 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-20 20:07:46 CST | RECLAIM_PENDING_SET | 0.35100 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.35100) but 4h close 0.35340 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-21 00:10:11 CST | RECLAIM_PENDING_SET | 0.35720 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.35720) but 4h close 0.35700 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-21 04:10:05 CST | RECLAIM_PENDING_SET | 0.34710 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.34710) but 4h close 0.34740 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-21 08:10:05 CST | RECLAIM_PENDING_SET | 0.35620 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.35620) but 4h close 0.35560 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-21 12:10:06 CST | RECLAIM_PENDING_SET | 0.36370 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36370) but 4h close 0.36400 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-21 16:10:15 CST | RECLAIM_PENDING_SET | 0.37460 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37460) but 4h close 0.37400 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-21 20:07:19 CST | RECLAIM_PENDING_SET | 0.37440 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37440) but 4h close 0.37220 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-22 00:10:12 CST | RECLAIM_PENDING_SET | 0.40550 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40550) but 4h close 0.39960 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-22 04:10:06 CST | RECLAIM_PENDING_SET | 0.38180 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38180) but 4h close 0.37910 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-22 08:10:06 CST | RECLAIM_PENDING_SET | 0.39580 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.39580) but 4h close 0.39680 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-22 16:10:07 CST | RECLAIM_PENDING_SET | 0.38190 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38190) but 4h close 0.38410 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-22 20:06:54 CST | RECLAIM_PENDING_SET | 0.37090 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37090) but 4h close 0.37070 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-23 00:10:15 CST | RECLAIM_PENDING_SET | 0.36760 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36760) but 4h close 0.36820 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-23 04:10:07 CST | RECLAIM_PENDING_SET | 0.37590 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37590) but 4h close 0.37380 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-23 08:10:06 CST | RECLAIM_PENDING_SET | 0.36490 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36490) but 4h close 0.36360 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-23 12:10:06 CST | RECLAIM_PENDING_SET | 0.35470 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.35470) but 4h close 0.35600 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-23 16:10:07 CST | RECLAIM_PENDING_SET | 0.36020 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36020) but 4h close 0.35730 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-23 20:06:33 CST | RECLAIM_PENDING_SET | 0.36860 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36860) but 4h close 0.37020 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-24 00:10:07 CST | RECLAIM_PENDING_SET | 0.38820 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38820) but 4h close 0.38440 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-24 04:10:07 CST | RECLAIM_PENDING_SET | 0.38100 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38100) but 4h close 0.38110 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-24 08:10:06 CST | RECLAIM_PENDING_SET | 0.38050 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38050) but 4h close 0.38270 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-24 12:10:08 CST | RECLAIM_PENDING_SET | 0.37120 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37120) but 4h close 0.36950 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-24 16:10:07 CST | RECLAIM_PENDING_SET | 0.37460 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37460) but 4h close 0.37330 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-24 20:07:13 CST | RECLAIM_PENDING_SET | 0.37940 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37940) but 4h close 0.38110 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-25 00:10:06 CST | RECLAIM_PENDING_SET | 0.37830 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37830) but 4h close 0.37680 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-25 04:10:06 CST | RECLAIM_PENDING_SET | 0.38440 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38440) but 4h close 0.38190 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-25 08:10:06 CST | RECLAIM_PENDING_SET | 0.38060 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38060) but 4h close 0.38190 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-25 12:10:09 CST | RECLAIM_PENDING_SET | 0.39190 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.39190) but 4h close 0.39170 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-25 16:10:03 CST | API_DELAY_SKIPPED | 0.39190 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-08-25 20:06:52 CST | RECLAIM_PENDING_SET | 0.37600 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37600) but 4h close 0.37780 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-26 00:10:11 CST | RECLAIM_PENDING_SET | 0.37170 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37170) but 4h close 0.37340 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-26 04:10:06 CST | RECLAIM_PENDING_SET | 0.36910 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36910) but 4h close 0.36910 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-26 08:10:06 CST | RECLAIM_PENDING_SET | 0.36290 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36290) but 4h close 0.36390 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-26 12:10:06 CST | RECLAIM_PENDING_SET | 0.36770 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36770) but 4h close 0.36700 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-26 16:10:09 CST | RECLAIM_PENDING_SET | 0.36740 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36740) but 4h close 0.36670 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-26 20:06:40 CST | RECLAIM_PENDING_SET | 0.36480 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36480) but 4h close 0.36570 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-27 00:10:17 CST | RECLAIM_PENDING_SET | 0.36000 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36000) but 4h close 0.35900 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-27 04:10:08 CST | RECLAIM_PENDING_SET | 0.36400 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36400) but 4h close 0.36450 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-27 08:10:05 CST | RECLAIM_PENDING_SET | 0.37580 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37580) but 4h close 0.37460 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-27 12:10:06 CST | RECLAIM_PENDING_SET | 0.37090 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37090) but 4h close 0.37040 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-27 16:10:03 CST | API_DELAY_SKIPPED | 0.37090 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-08-27 20:07:44 CST | RECLAIM_PENDING_SET | 0.37320 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37320) but 4h close 0.37290 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-28 00:10:14 CST | RECLAIM_PENDING_SET | 0.37940 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37940) but 4h close 0.37880 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-28 04:10:06 CST | RECLAIM_PENDING_SET | 0.37410 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37410) but 4h close 0.37510 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-28 08:10:05 CST | RECLAIM_PENDING_SET | 0.37550 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37550) but 4h close 0.37710 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-28 12:10:06 CST | RECLAIM_PENDING_SET | 0.36780 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36780) but 4h close 0.37040 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-28 16:10:07 CST | RECLAIM_PENDING_SET | 0.36900 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36900) but 4h close 0.36810 < entry_high 0.41157; waiting for reclaim. |
| 2026-08-28 20:06:26 CST | RECLAIM_PENDING_SET | 0.36850 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36850) but 4h close 0.36780 < entry_high 0.41157; waiting for reclaim. |
| 2026-09-03 20:17:37 CST | RECLAIM_PENDING_SET | 0.35610 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.35610) but 4h close 0.35510 < entry_high 0.41157; waiting for reclaim. |
| 2026-09-04 00:10:35 CST | RECLAIM_PENDING_SET | 0.36790 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36790) but 4h close 0.37120 < entry_high 0.41157; waiting for reclaim. |
| 2026-09-04 04:10:03 CST | RECLAIM_PENDING_SET | 0.36750 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36750) but 4h close 0.36740 < entry_high 0.41157; waiting for reclaim. |
| 2026-09-04 08:10:03 CST | RECLAIM_PENDING_SET | 0.36300 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36300) but 4h close 0.36300 < entry_high 0.41157; waiting for reclaim. |
| 2026-09-04 12:10:19 CST | RECLAIM_PENDING_SET | 0.36330 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36330) but 4h close 0.36340 < entry_high 0.41157; waiting for reclaim. |
| 2026-09-04 16:10:25 CST | RECLAIM_PENDING_SET | 0.36200 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36200) but 4h close 0.36110 < entry_high 0.41157; waiting for reclaim. |
| 2026-09-05 00:10:57 CST | RECLAIM_PENDING_SET | 0.35420 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.35420) but 4h close 0.35380 < entry_high 0.41157; waiting for reclaim. |
| 2026-09-05 04:10:16 CST | RECLAIM_PENDING_SET | 0.35830 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.35830) but 4h close 0.35830 < entry_high 0.41157; waiting for reclaim. |
| 2026-09-05 08:10:10 CST | RECLAIM_PENDING_SET | 0.35830 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.35830) but 4h close 0.35760 < entry_high 0.41157; waiting for reclaim. |
| 2026-09-05 12:10:23 CST | RECLAIM_PENDING_SET | 0.36600 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36600) but 4h close 0.36740 < entry_high 0.41157; waiting for reclaim. |
| 2026-09-05 16:10:05 CST | RECLAIM_PENDING_SET | 0.36930 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36930) but 4h close 0.36970 < entry_high 0.41157; waiting for reclaim. |
| 2026-09-05 20:06:07 CST | RECLAIM_PENDING_SET | 0.36990 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36990) but 4h close 0.36940 < entry_high 0.41157; waiting for reclaim. |
| 2026-09-06 09:36:22 CST | RECLAIM_PENDING_SET | 0.37720 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37720) but 4h close 0.37010 < entry_high 0.41157; waiting for reclaim. |
| 2026-09-06 12:10:13 CST | RECLAIM_PENDING_SET | 0.37530 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37530) but 4h close 0.37660 < entry_high 0.41157; waiting for reclaim. |
| 2026-09-06 16:10:04 CST | RECLAIM_PENDING_SET | 0.37500 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37500) but 4h close 0.37570 < entry_high 0.41157; waiting for reclaim. |
| 2026-09-06 20:14:37 CST | RECLAIM_PENDING_SET | 0.38020 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38020) but 4h close 0.37990 < entry_high 0.41157; waiting for reclaim. |
| 2026-09-07 00:10:24 CST | RECLAIM_PENDING_SET | 0.37360 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37360) but 4h close 0.37430 < entry_high 0.41157; waiting for reclaim. |
| 2026-09-07 04:10:04 CST | RECLAIM_PENDING_SET | 0.37740 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37740) but 4h close 0.37760 < entry_high 0.41157; waiting for reclaim. |
| 2026-09-07 08:10:06 CST | RECLAIM_PENDING_SET | 0.38780 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38780) but 4h close 0.38760 < entry_high 0.41157; waiting for reclaim. |
| 2026-09-07 12:10:21 CST | RECLAIM_PENDING_SET | 0.38320 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38320) but 4h close 0.38130 < entry_high 0.41157; waiting for reclaim. |
| 2026-09-07 16:10:27 CST | RECLAIM_PENDING_SET | 0.38610 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38610) but 4h close 0.38200 < entry_high 0.41157; waiting for reclaim. |
| 2026-09-07 20:06:57 CST | RECLAIM_PENDING_SET | 0.38700 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38700) but 4h close 0.38480 < entry_high 0.41157; waiting for reclaim. |
| 2026-09-08 00:12:58 CST | RECLAIM_PENDING_SET | 0.38230 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38230) but 4h close 0.37840 < entry_high 0.41157; waiting for reclaim. |
| 2026-09-08 04:10:07 CST | RECLAIM_PENDING_SET | 0.38500 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38500) but 4h close 0.38730 < entry_high 0.41157; waiting for reclaim. |
| 2026-09-08 08:10:04 CST | RECLAIM_PENDING_SET | 0.38320 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.38320) but 4h close 0.38380 < entry_high 0.41157; waiting for reclaim. |
| 2026-09-08 12:10:21 CST | RECLAIM_PENDING_SET | 0.37880 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37880) but 4h close 0.37940 < entry_high 0.41157; waiting for reclaim. |
| 2026-09-08 16:10:20 CST | RECLAIM_PENDING_SET | 0.37480 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.37480) but 4h close 0.37610 < entry_high 0.41157; waiting for reclaim. |
| 2026-09-09 00:10:03 CST | API_DELAY_SKIPPED | 0.37480 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 04:10:05 CST | API_DELAY_SKIPPED | 0.37480 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 08:10:03 CST | API_DELAY_SKIPPED | 0.37480 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 12:10:02 CST | API_DELAY_SKIPPED | 0.37480 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-09 16:10:03 CST | API_DELAY_SKIPPED | 0.37480 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-09-10 00:10:16 CST | RECLAIM_PENDING_SET | 0.36850 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36850) but 4h close 0.36910 < entry_high 0.41157; waiting for reclaim. |
| 2026-09-10 04:10:05 CST | RECLAIM_PENDING_SET | 0.36580 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.36580) but 4h close 0.36500 < entry_high 0.41157; waiting for reclaim. |
| 2026-10-09 04:10:03 CST | API_DELAY_SKIPPED | 0.44750 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-10-09 16:10:03 CST | API_DELAY_SKIPPED | 0.47740 | n/a | 0.00 | 0.00 | 24h ticker unavailable; state update skipped: URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1010)> |
| 2026-10-24 16:10:07 CST | RECLAIM_PENDING_SET | 0.40870 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40870) but 4h close 0.40860 < entry_high 0.41157; waiting for reclaim. |
| 2026-10-24 20:06:27 CST | RECLAIM_PENDING_SET | 0.40810 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40810) but 4h close 0.40780 < entry_high 0.41157; waiting for reclaim. |
| 2026-10-25 00:10:06 CST | RECLAIM_PENDING_SET | 0.40140 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40140) but 4h close 0.40160 < entry_high 0.41157; waiting for reclaim. |
| 2026-10-25 04:10:04 CST | RECLAIM_PENDING_SET | 0.40700 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40700) but 4h close 0.40560 < entry_high 0.41157; waiting for reclaim. |
| 2026-10-25 08:10:04 CST | RECLAIM_PENDING_SET | 0.40990 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40990) but 4h close 0.40990 < entry_high 0.41157; waiting for reclaim. |
| 2026-10-25 12:10:04 CST | RECLAIM_PENDING_SET | 0.40980 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40980) but 4h close 0.41000 < entry_high 0.41157; waiting for reclaim. |
| 2026-10-25 16:10:04 CST | RECLAIM_PENDING_SET | 0.40370 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40370) but 4h close 0.40470 < entry_high 0.41157; waiting for reclaim. |
| 2026-10-25 20:06:11 CST | RECLAIM_PENDING_SET | 0.40400 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40400) but 4h close 0.40440 < entry_high 0.41157; waiting for reclaim. |
| 2026-10-26 00:10:09 CST | RECLAIM_PENDING_SET | 0.40600 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40600) but 4h close 0.40620 < entry_high 0.41157; waiting for reclaim. |
| 2026-10-26 04:10:04 CST | RECLAIM_PENDING_SET | 0.40800 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40800) but 4h close 0.40870 < entry_high 0.41157; waiting for reclaim. |
| 2026-10-26 08:10:04 CST | RECLAIM_PENDING_SET | 0.40880 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40880) but 4h close 0.40770 < entry_high 0.41157; waiting for reclaim. |
| 2026-10-26 12:10:09 CST | RECLAIM_PENDING_SET | 0.40300 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40300) but 4h close 0.40270 < entry_high 0.41157; waiting for reclaim. |
| 2026-10-26 16:10:05 CST | RECLAIM_PENDING_SET | 0.40050 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40050) but 4h close 0.40190 < entry_high 0.41157; waiting for reclaim. |
| 2026-10-27 12:10:03 CST | RECLAIM_PENDING_SET | 0.40620 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40620) but 4h close 0.40710 < entry_high 0.41157; waiting for reclaim. |
| 2026-10-27 16:10:04 CST | RECLAIM_PENDING_SET | 0.41010 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.41010) but 4h close 0.40970 < entry_high 0.41157; waiting for reclaim. |
| 2026-10-27 20:05:36 CST | RECLAIM_PENDING_SET | 0.40740 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40740) but 4h close 0.40790 < entry_high 0.41157; waiting for reclaim. |
| 2026-10-29 12:10:06 CST | RECLAIM_PENDING_SET | 0.40460 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40460) but 4h close 0.40550 < entry_high 0.41157; waiting for reclaim. |
| 2026-10-29 16:10:05 CST | RECLAIM_PENDING_SET | 0.40650 | n/a | 0.00 | 0.00 | Entry zone touched (price=0.40650) but 4h close 0.40520 < entry_high 0.41157; waiting for reclaim. |
| 2026-10-29 20:06:08 CST | RECLAIM_CONFIRMED_ENTERED | 0.41080 | 1,382.09 | 0.00 | 0.00 | Paper entry triggered at 0.4108; quantity 1382.0936. |
| 2026-11-13 12:10:04 CST | STOPPED | 0.33845 | 1,382.09 | -100.00 | 0.00 | Stop loss hit at 0.338446. |

### PORTALUSDT `4a445771b4fd`

- 当前状态：`INVALIDATED`
- 来源扫描：`7a562bac13ec` rank 5

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-06-03 20:11:39 CST | WATCHLIST_ADDED | 0.02503 | n/a | 0.00 | 0.00 | Imported rank 5 from scan 7a562bac13ec; entry zone 0.021045357-0.022741223. |
| 2026-06-11 11:36:50 CST | INVALIDATED | 0.01492 | n/a | 0.00 | 0.00 | Plan invalidated before entry: current price is below stop loss. |

### NEARUSDT `fcbf85c001a3`

- 当前状态：`ARCHIVED`
- 来源扫描：`c2d8a8204b8a` rank 1

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-05-19 23:37:15 CST | WATCHLIST_ADDED | 1.6210 | n/a | 0.00 | 0.00 | Imported rank 1 from scan c2d8a8204b8a; entry zone 1.5680499-1.5998701. |
| 2026-06-03 20:11:39 CST | ARCHIVED | 2.8880 | n/a | 0.00 | 0.00 | Archived because scan 7a562bac13ec created a newer WATCHING plan for NEARUSDT. |

### ZECUSDT `bca28ae77b59`

- 当前状态：`ARCHIVED`
- 来源扫描：`c2d8a8204b8a` rank 2

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-05-19 23:37:15 CST | WATCHLIST_ADDED | 564.51 | n/a | 0.00 | 0.00 | Imported rank 2 from scan c2d8a8204b8a; entry zone 543.6375-559.54036. |
| 2026-06-03 20:11:39 CST | ARCHIVED | 593.25 | n/a | 0.00 | 0.00 | Archived because scan 7a562bac13ec created a newer WATCHING plan for ZECUSDT. |

### ONDOUSDT `b044885db771`

- 当前状态：`ARCHIVED`
- 来源扫描：`c2d8a8204b8a` rank 3

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-05-19 23:37:15 CST | WATCHLIST_ADDED | 0.36380 | n/a | 0.00 | 0.00 | Imported rank 3 from scan c2d8a8204b8a; entry zone 0.36410617-0.3648914. |
| 2026-06-03 20:11:39 CST | ARCHIVED | 0.41270 | n/a | 0.00 | 0.00 | Archived because scan 7a562bac13ec created a newer WATCHING plan for ONDOUSDT. |

### TRXUSDT `a60457e724a8`

- 当前状态：`INVALIDATED`
- 来源扫描：`c2d8a8204b8a` rank 4

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-05-19 23:37:15 CST | WATCHLIST_ADDED | 0.35450 | n/a | 0.00 | 0.00 | Imported rank 4 from scan c2d8a8204b8a; entry zone 0.3535056-0.354325. |
| 2026-06-03 19:55:38 CST | INVALIDATED | 0.33220 | n/a | 0.00 | 0.00 | Plan invalidated before entry: current price is below stop loss. |

### TONUSDT `136c277b7ecb`

- 当前状态：`STOPPED`
- 来源扫描：`c2d8a8204b8a` rank 5

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-05-19 23:37:15 CST | WATCHLIST_ADDED | 1.9770 | n/a | 0.00 | 0.00 | Imported rank 5 from scan c2d8a8204b8a; entry zone 1.9697346-1.982931. |
| 2026-05-19 23:37:17 CST | ENTERED | 1.9770 | 685.47 | 0.00 | 0.00 | Paper entry triggered at 1.977; quantity 685.47143. |
| 2026-06-11 11:36:50 CST | STOPPED | 1.8311 | 685.47 | -100.00 | 0.00 | Stop loss hit at 1.831115. |

### NEARUSDT `37c396de0f99`

- 当前状态：`ARCHIVED`
- 来源扫描：`5e1db9afc001` rank 1

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-05-19 23:25:16 CST | WATCHLIST_ADDED | 1.6110 | n/a | 0.00 | 0.00 | Imported rank 1 from scan 5e1db9afc001; entry zone 1.5670956-1.5989177. |
| 2026-05-19 23:37:15 CST | ARCHIVED | 1.6080 | n/a | 0.00 | 0.00 | Archived because scan c2d8a8204b8a created a newer WATCHING plan for NEARUSDT. |

### ZECUSDT `7492d02b3365`

- 当前状态：`ARCHIVED`
- 来源扫描：`5e1db9afc001` rank 2

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-05-19 23:25:16 CST | WATCHLIST_ADDED | 557.92 | n/a | 0.00 | 0.00 | Imported rank 2 from scan 5e1db9afc001; entry zone 542.75017-555.58184. |
| 2026-05-19 23:37:15 CST | ARCHIVED | 557.63 | n/a | 0.00 | 0.00 | Archived because scan c2d8a8204b8a created a newer WATCHING plan for ZECUSDT. |

### ONDOUSDT `5d1c3b7ddf56`

- 当前状态：`STOPPED`
- 来源扫描：`5e1db9afc001` rank 3

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-05-19 23:25:16 CST | WATCHLIST_ADDED | 0.36160 | n/a | 0.00 | 0.00 | Imported rank 3 from scan 5e1db9afc001; entry zone 0.35389662-0.3626848. |
| 2026-05-19 23:25:22 CST | ENTERED | 0.36110 | 3,039.70 | 0.00 | 0.00 | Paper entry triggered at 0.3611; quantity 3039.6985. |
| 2026-06-23 12:10:05 CST | STOPPED | 0.32820 | 3,039.70 | -100.00 | 0.00 | Stop loss hit at 0.328202. |

### TRXUSDT `d5f1ac1e39b8`

- 当前状态：`ARCHIVED`
- 来源扫描：`5e1db9afc001` rank 4

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-05-19 23:25:16 CST | WATCHLIST_ADDED | 0.35470 | n/a | 0.00 | 0.00 | Imported rank 4 from scan 5e1db9afc001; entry zone 0.3535056-0.354325. |
| 2026-05-19 23:37:15 CST | ARCHIVED | 0.35470 | n/a | 0.00 | 0.00 | Archived because scan c2d8a8204b8a created a newer WATCHING plan for TRXUSDT. |

### TONUSDT `19feb0407108`

- 当前状态：`ARCHIVED`
- 来源扫描：`5e1db9afc001` rank 5

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-05-19 23:25:16 CST | WATCHLIST_ADDED | 1.9580 | n/a | 0.00 | 0.00 | Imported rank 5 from scan 5e1db9afc001; entry zone 1.87415-1.9380357. |
| 2026-05-19 23:37:15 CST | ARCHIVED | 1.9570 | n/a | 0.00 | 0.00 | Archived because scan c2d8a8204b8a created a newer WATCHING plan for TONUSDT. |

### NEARUSDT `06b59e5772f3`

- 当前状态：`ARCHIVED`
- 来源扫描：`a0af416b7052` rank 1

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-05-19 23:14:11 CST | WATCHLIST_ADDED | 1.6190 | n/a | 0.00 | 0.00 | Imported rank 1 from scan a0af416b7052; entry zone 1.5678591-1.5996796. |
| 2026-05-19 23:25:16 CST | ARCHIVED | 1.6200 | n/a | 0.00 | 0.00 | Archived because scan 5e1db9afc001 created a newer WATCHING plan for NEARUSDT. |

### ZECUSDT `3b1d9db16481`

- 当前状态：`ARCHIVED`
- 来源扫描：`a0af416b7052` rank 2

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-05-19 23:14:11 CST | WATCHLIST_ADDED | 557.63 | n/a | 0.00 | 0.00 | Imported rank 2 from scan a0af416b7052; entry zone 542.72823-555.55994. |
| 2026-05-19 23:25:16 CST | ARCHIVED | 558.04 | n/a | 0.00 | 0.00 | Archived because scan 5e1db9afc001 created a newer WATCHING plan for ZECUSDT. |

### ONDOUSDT `2ed171ff8ada`

- 当前状态：`STOPPED`
- 来源扫描：`a0af416b7052` rank 3

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-05-19 23:14:11 CST | WATCHLIST_ADDED | 0.36200 | n/a | 0.00 | 0.00 | Imported rank 3 from scan a0af416b7052; entry zone 0.35394433-0.363086. |
| 2026-05-19 23:14:20 CST | ENTERED | 0.36190 | 2,967.54 | 0.00 | 0.00 | Paper entry triggered at 0.3619; quantity 2967.5352. |
| 2026-06-23 12:10:05 CST | STOPPED | 0.32820 | 2,967.54 | -100.00 | 0.00 | Stop loss hit at 0.328202. |

### TRXUSDT `f9ef653b0a17`

- 当前状态：`ARCHIVED`
- 来源扫描：`a0af416b7052` rank 4

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-05-19 23:14:11 CST | WATCHLIST_ADDED | 0.35460 | n/a | 0.00 | 0.00 | Imported rank 4 from scan a0af416b7052; entry zone 0.3535056-0.354325. |
| 2026-05-19 23:25:16 CST | ARCHIVED | 0.35460 | n/a | 0.00 | 0.00 | Archived because scan 5e1db9afc001 created a newer WATCHING plan for TRXUSDT. |

### TONUSDT `195cc3f0d481`

- 当前状态：`STOPPED`
- 来源扫描：`a0af416b7052` rank 5

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-05-19 23:14:11 CST | WATCHLIST_ADDED | 1.9710 | n/a | 0.00 | 0.00 | Imported rank 5 from scan a0af416b7052; entry zone 1.969162-1.976913. |
| 2026-05-19 23:14:20 CST | ENTERED | 1.9710 | 714.87 | 0.00 | 0.00 | Paper entry triggered at 1.971; quantity 714.87293. |
| 2026-06-11 11:36:50 CST | STOPPED | 1.8311 | 714.87 | -100.00 | 0.00 | Stop loss hit at 1.831115. |

### ZECUSDT `1b124f8886a4`

- 当前状态：`STOPPED`
- 来源扫描：`644f2c98e0a5` rank 1

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-05-19 22:53:38 CST | WATCHLIST_ADDED | 555.32 | 1.54 | 0.00 | 2.20 | Backfilled event: trade existed before event logging was enabled. |
| 2026-05-19 22:53:44 CST | ENTERED | 553.89 | 1.54 | 0.00 | 2.20 | Backfilled event: trade was already entered before event logging was enabled. |
| 2026-06-11 11:36:50 CST | STOPPED | 489.02 | 1.54 | -100.00 | 0.00 | Stop loss hit at 489.02295. |

### NEARUSDT `65381ba94662`

- 当前状态：`ARCHIVED`
- 来源扫描：`644f2c98e0a5` rank 2

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-05-19 22:53:38 CST | WATCHLIST_ADDED | 1.6160 | n/a | 0.00 | 0.00 | Backfilled event: trade existed before event logging was enabled. |
| 2026-05-19 23:25:16 CST | ARCHIVED | 1.6200 | n/a | 0.00 | 0.00 | Archived because scan 5e1db9afc001 created a newer WATCHING plan for NEARUSDT. |

### ONDOUSDT `e6573e503a1b`

- 当前状态：`ARCHIVED`
- 来源扫描：`644f2c98e0a5` rank 3

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-05-19 22:53:38 CST | WATCHLIST_ADDED | 0.36070 | n/a | 0.00 | 0.00 | Backfilled event: trade existed before event logging was enabled. |
| 2026-05-19 23:25:16 CST | ARCHIVED | 0.36190 | n/a | 0.00 | 0.00 | Archived because scan 5e1db9afc001 created a newer WATCHING plan for ONDOUSDT. |

### TRXUSDT `482fc18a8c7a`

- 当前状态：`ARCHIVED`
- 来源扫描：`644f2c98e0a5` rank 4

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-05-19 22:53:38 CST | WATCHLIST_ADDED | 0.35430 | n/a | 0.00 | 0.00 | Backfilled event: trade existed before event logging was enabled. |
| 2026-05-19 23:25:16 CST | ARCHIVED | 0.35460 | n/a | 0.00 | 0.00 | Archived because scan 5e1db9afc001 created a newer WATCHING plan for TRXUSDT. |

### TONUSDT `da78b42d2554`

- 当前状态：`STOPPED`
- 来源扫描：`644f2c98e0a5` rank 5

| Time | Event | Price | Qty | Realized | Unrealized | Message |
|---|---|---:|---:|---:|---:|---|
| 2026-05-19 22:53:38 CST | WATCHLIST_ADDED | 1.9660 | n/a | 0.00 | 0.00 | Backfilled event: trade existed before event logging was enabled. |
| 2026-05-19 23:14:20 CST | ENTERED | 1.9710 | 714.87 | 0.00 | 0.00 | Paper entry triggered at 1.971; quantity 714.87293. |
| 2026-06-11 11:36:50 CST | STOPPED | 1.8311 | 714.87 | -100.00 | 0.00 | Stop loss hit at 1.831115. |


## 状态说明

- `WATCHING`：计划已加入模拟盘，等待价格进入入场区间。
- `ENTERED`：价格触发入场区，已模拟买入。
- `TP1_HIT`：已触发第一止盈，继续跟踪第二止盈。
- `STOPPED`：入场后触发止损。
- `CLOSED`：触发 TP2 后模拟平仓。
- `INVALIDATED`：尚未入场就跌破止损，计划失效。
- `ARCHIVED`：尚未入场的旧计划被同币种新计划替换。
