# 独立前向 shadow 状态

执行口径：每个 4h 档的一次 ticker 采样；不模拟常驻保护单。controls_paper=false。

incumbent 与 ATR 0.35 为同义线，不重复计数。GAP_AFFECTED/CONFIG_CHANGED 的金额仅供诊断，不属于可信组合成绩。paired_terminal 含未入场终态；paired_closed_trades 才是两线都入场并退出。

工程接入与自然运行验收分开；当前不据此判断 ATR 收益有效。

```json
{
  "account": "demo",
  "controls_paper": false,
  "execution": "sampled_quote_v1",
  "research_incumbent_alias": "atr_reclaim_0_35_shadow",
  "epochs": [
    {
      "epoch_id": "0cb1e94cbf934b77b97abbd597e6ae52",
      "started_at": "2026-10-09T08:10:03Z",
      "updated_at": "2026-10-09T16:10:49Z",
      "status": "CONFIG_CHANGED",
      "reason": "policy_or_code_changed",
      "lines": {
        "atr_reclaim_0_35_shadow": {
          "opportunities": 0,
          "entered": 0,
          "closed_trades": 0,
          "open": 0,
          "censored": 0,
          "cash": 10000.0,
          "equity": 10000.0,
          "fees": 0,
          "closed_net_pnl": 0,
          "quality_counts": {
            "CLEAN": 0,
            "DEGRADED": 0
          }
        },
        "reference_baseline": {
          "opportunities": 0,
          "entered": 0,
          "closed_trades": 0,
          "open": 0,
          "censored": 0,
          "cash": 10000.0,
          "equity": 10000.0,
          "fees": 0,
          "closed_net_pnl": 0,
          "quality_counts": {
            "CLEAN": 0,
            "DEGRADED": 0
          }
        }
      },
      "paired_terminal": 0,
      "paired_closed_trades": 0
    },
    {
      "epoch_id": "bd62d1bac7e248d6adaa9ee26ef87a59",
      "started_at": "2026-10-09T16:10:49Z",
      "updated_at": "2026-10-17T20:10:18Z",
      "status": "GAP_AFFECTED",
      "reason": "ValueError: missing_or_out_of_order_4h_slot",
      "lines": {
        "atr_reclaim_0_35_shadow": {
          "opportunities": 0,
          "entered": 0,
          "closed_trades": 0,
          "open": 0,
          "censored": 0,
          "cash": 10000.0,
          "equity": 10000.0,
          "fees": 0,
          "closed_net_pnl": 0,
          "quality_counts": {
            "CLEAN": 0,
            "DEGRADED": 0
          }
        },
        "reference_baseline": {
          "opportunities": 0,
          "entered": 0,
          "closed_trades": 0,
          "open": 0,
          "censored": 0,
          "cash": 10000.0,
          "equity": 10000.0,
          "fees": 0,
          "closed_net_pnl": 0,
          "quality_counts": {
            "CLEAN": 0,
            "DEGRADED": 0
          }
        }
      },
      "paired_terminal": 0,
      "paired_closed_trades": 0
    },
    {
      "epoch_id": "0eda0f9b3f82404fa605487720116901",
      "started_at": "2026-10-18T00:10:02Z",
      "updated_at": "2026-10-18T16:10:19Z",
      "status": "GAP_AFFECTED",
      "reason": "ValueError: missing_or_out_of_order_4h_slot",
      "lines": {
        "atr_reclaim_0_35_shadow": {
          "opportunities": 0,
          "entered": 0,
          "closed_trades": 0,
          "open": 0,
          "censored": 0,
          "cash": 10000.0,
          "equity": 10000.0,
          "fees": 0,
          "closed_net_pnl": 0,
          "quality_counts": {
            "CLEAN": 0,
            "DEGRADED": 0
          }
        },
        "reference_baseline": {
          "opportunities": 0,
          "entered": 0,
          "closed_trades": 0,
          "open": 0,
          "censored": 0,
          "cash": 10000.0,
          "equity": 10000.0,
          "fees": 0,
          "closed_net_pnl": 0,
          "quality_counts": {
            "CLEAN": 0,
            "DEGRADED": 0
          }
        }
      },
      "paired_terminal": 0,
      "paired_closed_trades": 0
    },
    {
      "epoch_id": "80b8c2f67ba3409b80cf4d82ebab5c2e",
      "started_at": "2026-10-18T20:10:03Z",
      "updated_at": "2026-10-20T08:10:34Z",
      "status": "GAP_AFFECTED",
      "reason": "ValueError: missing_or_out_of_order_4h_slot",
      "lines": {
        "atr_reclaim_0_35_shadow": {
          "opportunities": 0,
          "entered": 0,
          "closed_trades": 0,
          "open": 0,
          "censored": 0,
          "cash": 10000.0,
          "equity": 10000.0,
          "fees": 0,
          "closed_net_pnl": 0,
          "quality_counts": {
            "CLEAN": 0,
            "DEGRADED": 0
          }
        },
        "reference_baseline": {
          "opportunities": 0,
          "entered": 0,
          "closed_trades": 0,
          "open": 0,
          "censored": 0,
          "cash": 10000.0,
          "equity": 10000.0,
          "fees": 0,
          "closed_net_pnl": 0,
          "quality_counts": {
            "CLEAN": 0,
            "DEGRADED": 0
          }
        }
      },
      "paired_terminal": 0,
      "paired_closed_trades": 0
    },
    {
      "epoch_id": "74376053b9994be5b6841996fa244096",
      "started_at": "2026-10-20T12:05:01Z",
      "updated_at": "2026-10-26T20:10:15Z",
      "status": "GAP_AFFECTED",
      "reason": "ValueError: stale_or_future_quote:BTCUSDT",
      "lines": {
        "atr_reclaim_0_35_shadow": {
          "opportunities": 3,
          "entered": 0,
          "closed_trades": 0,
          "open": 2,
          "censored": 2,
          "cash": 10000.0,
          "equity": 10000.0,
          "fees": 0.0,
          "closed_net_pnl": 0,
          "quality_counts": {
            "CLEAN": 0,
            "DEGRADED": 3
          }
        },
        "reference_baseline": {
          "opportunities": 3,
          "entered": 0,
          "closed_trades": 0,
          "open": 2,
          "censored": 2,
          "cash": 10000.0,
          "equity": 10000.0,
          "fees": 0.0,
          "closed_net_pnl": 0,
          "quality_counts": {
            "CLEAN": 0,
            "DEGRADED": 3
          }
        }
      },
      "paired_terminal": 0,
      "paired_closed_trades": 0
    },
    {
      "epoch_id": "ad856778ef5844b99b6f1cf8920c5958",
      "started_at": "2026-10-27T00:10:03Z",
      "updated_at": "2026-11-15T20:06:41Z",
      "status": "GAP_AFFECTED",
      "reason": "ValueError: missing_or_out_of_order_4h_slot",
      "lines": {
        "atr_reclaim_0_35_shadow": {
          "opportunities": 0,
          "entered": 0,
          "closed_trades": 0,
          "open": 0,
          "censored": 0,
          "cash": 10000.0,
          "equity": 10000.0,
          "fees": 0,
          "closed_net_pnl": 0,
          "quality_counts": {
            "CLEAN": 0,
            "DEGRADED": 0
          }
        },
        "reference_baseline": {
          "opportunities": 0,
          "entered": 0,
          "closed_trades": 0,
          "open": 0,
          "censored": 0,
          "cash": 10000.0,
          "equity": 10000.0,
          "fees": 0,
          "closed_net_pnl": 0,
          "quality_counts": {
            "CLEAN": 0,
            "DEGRADED": 0
          }
        }
      },
      "paired_terminal": 0,
      "paired_closed_trades": 0
    },
    {
      "epoch_id": "f2f0973e64a9484780182211e48ce82b",
      "started_at": "2026-11-15T20:11:17Z",
      "updated_at": "2026-11-22T09:32:27Z",
      "status": "GAP_AFFECTED",
      "reason": "ValueError: missing_or_out_of_order_4h_slot",
      "lines": {
        "atr_reclaim_0_35_shadow": {
          "opportunities": 0,
          "entered": 0,
          "closed_trades": 0,
          "open": 0,
          "censored": 0,
          "cash": 10000.0,
          "equity": 10000.0,
          "fees": 0,
          "closed_net_pnl": 0,
          "quality_counts": {
            "CLEAN": 0,
            "DEGRADED": 0
          }
        },
        "reference_baseline": {
          "opportunities": 0,
          "entered": 0,
          "closed_trades": 0,
          "open": 0,
          "censored": 0,
          "cash": 10000.0,
          "equity": 10000.0,
          "fees": 0,
          "closed_net_pnl": 0,
          "quality_counts": {
            "CLEAN": 0,
            "DEGRADED": 0
          }
        }
      },
      "paired_terminal": 0,
      "paired_closed_trades": 0
    },
    {
      "epoch_id": "b66f71458ad046bd834eb6ccbdc84078",
      "started_at": "2026-11-22T12:05:04Z",
      "updated_at": "2026-11-23T13:13:06Z",
      "status": "GAP_AFFECTED",
      "reason": "ValueError: missing_or_out_of_order_4h_slot",
      "lines": {
        "atr_reclaim_0_35_shadow": {
          "opportunities": 0,
          "entered": 0,
          "closed_trades": 0,
          "open": 0,
          "censored": 0,
          "cash": 10000.0,
          "equity": 10000.0,
          "fees": 0,
          "closed_net_pnl": 0,
          "quality_counts": {
            "CLEAN": 0,
            "DEGRADED": 0
          }
        },
        "reference_baseline": {
          "opportunities": 0,
          "entered": 0,
          "closed_trades": 0,
          "open": 0,
          "censored": 0,
          "cash": 10000.0,
          "equity": 10000.0,
          "fees": 0,
          "closed_net_pnl": 0,
          "quality_counts": {
            "CLEAN": 0,
            "DEGRADED": 0
          }
        }
      },
      "paired_terminal": 0,
      "paired_closed_trades": 0
    },
    {
      "epoch_id": "f0ab90937ee0479c8f56e55077261e15",
      "started_at": "2026-11-23T16:10:03Z",
      "updated_at": "2026-11-24T16:14:07Z",
      "status": "GAP_AFFECTED",
      "reason": "ValueError: missing_or_out_of_order_4h_slot",
      "lines": {
        "atr_reclaim_0_35_shadow": {
          "opportunities": 0,
          "entered": 0,
          "closed_trades": 0,
          "open": 0,
          "censored": 0,
          "cash": 10000.0,
          "equity": 10000.0,
          "fees": 0,
          "closed_net_pnl": 0,
          "quality_counts": {
            "CLEAN": 0,
            "DEGRADED": 0
          }
        },
        "reference_baseline": {
          "opportunities": 0,
          "entered": 0,
          "closed_trades": 0,
          "open": 0,
          "censored": 0,
          "cash": 10000.0,
          "equity": 10000.0,
          "fees": 0,
          "closed_net_pnl": 0,
          "quality_counts": {
            "CLEAN": 0,
            "DEGRADED": 0
          }
        }
      },
      "paired_terminal": 0,
      "paired_closed_trades": 0
    },
    {
      "epoch_id": "f2ecd48fc89244639fc0deaf5a7c9f9f",
      "started_at": "2026-11-25T12:05:03Z",
      "updated_at": "2026-11-26T12:15:52Z",
      "status": "GAP_AFFECTED",
      "reason": "ValueError: missing_or_out_of_order_4h_slot",
      "lines": {
        "atr_reclaim_0_35_shadow": {
          "opportunities": 0,
          "entered": 0,
          "closed_trades": 0,
          "open": 0,
          "censored": 0,
          "cash": 10000.0,
          "equity": 10000.0,
          "fees": 0,
          "closed_net_pnl": 0,
          "quality_counts": {
            "CLEAN": 0,
            "DEGRADED": 0
          }
        },
        "reference_baseline": {
          "opportunities": 0,
          "entered": 0,
          "closed_trades": 0,
          "open": 0,
          "censored": 0,
          "cash": 10000.0,
          "equity": 10000.0,
          "fees": 0,
          "closed_net_pnl": 0,
          "quality_counts": {
            "CLEAN": 0,
            "DEGRADED": 0
          }
        }
      },
      "paired_terminal": 0,
      "paired_closed_trades": 0
    },
    {
      "epoch_id": "6c110bfed177464391298ee42c855991",
      "started_at": "2026-11-26T16:10:03Z",
      "updated_at": "2026-12-03T04:10:18Z",
      "status": "GAP_AFFECTED",
      "reason": "ValueError: missing_or_out_of_order_4h_slot",
      "lines": {
        "atr_reclaim_0_35_shadow": {
          "opportunities": 0,
          "entered": 0,
          "closed_trades": 0,
          "open": 0,
          "censored": 0,
          "cash": 10000.0,
          "equity": 10000.0,
          "fees": 0,
          "closed_net_pnl": 0,
          "quality_counts": {
            "CLEAN": 0,
            "DEGRADED": 0
          }
        },
        "reference_baseline": {
          "opportunities": 0,
          "entered": 0,
          "closed_trades": 0,
          "open": 0,
          "censored": 0,
          "cash": 10000.0,
          "equity": 10000.0,
          "fees": 0,
          "closed_net_pnl": 0,
          "quality_counts": {
            "CLEAN": 0,
            "DEGRADED": 0
          }
        }
      },
      "paired_terminal": 0,
      "paired_closed_trades": 0
    },
    {
      "epoch_id": "c08e4514450f4550b14c8b392a0ecc87",
      "started_at": "2026-12-03T08:10:02Z",
      "updated_at": "2026-12-03T08:10:22Z",
      "status": "ACTIVE",
      "reason": null,
      "lines": {
        "atr_reclaim_0_35_shadow": {
          "opportunities": 0,
          "entered": 0,
          "closed_trades": 0,
          "open": 0,
          "censored": 0,
          "cash": 10000.0,
          "equity": 10000.0,
          "fees": 0,
          "closed_net_pnl": 0,
          "quality_counts": {
            "CLEAN": 0,
            "DEGRADED": 0
          }
        },
        "reference_baseline": {
          "opportunities": 0,
          "entered": 0,
          "closed_trades": 0,
          "open": 0,
          "censored": 0,
          "cash": 10000.0,
          "equity": 10000.0,
          "fees": 0,
          "closed_net_pnl": 0,
          "quality_counts": {
            "CLEAN": 0,
            "DEGRADED": 0
          }
        }
      },
      "paired_terminal": 0,
      "paired_closed_trades": 0
    }
  ],
  "verdict": "insufficient_paired_forward_evidence"
}
```
