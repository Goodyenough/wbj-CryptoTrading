# 2026-12-03 旧研究封存入口

封存时间：2026-12-03 23:33 +08:00。用户授权收尾旧方向，为全新研究方向保留可追溯基线。

## 封存结论

已建立研究与执行工具，多个具体候选未取得采用资格；尚未证明扣足成本后稳定盈利的简单规则。旧结果不构成新方向的自动实验授权。生产策略参数和Windows调度保持原状；这里封存研究历史，不代表停止自然采集，也不代表所有工程待办均完成。

## 两条独立历史

- 主工作目录：`D:\OneDrive - whut.edu.cn\文档\CryptoTradingPorjects`；分支 `main`；封存前提交 `19c808d`。旧系统、B/C20/D6/RT1及退出研究，以 `handoff.md`、`SYSTEM_OVERVIEW.md`、`EXPERIMENT_LEDGER.md` 和 `reports/2026-10-15/decision_audit_existing_evidence_v1.md` 为入口。
- 独立研究目录：`C:\Users\wbjun\Documents\Codex\2026-11-23\cha-j-n\work\cryptotrading-zec-study`；分支 `research/zec-momentum-preholdout-20261123`；封存前提交 `32b082e`。ZEC四组短线规则为负；后续48H首次突破旧年份复核同样被否决。保留分支，不合并到生产。
- 最后一次已运行而未归档的报告：研究分支 `reports/2026-11-25/short_trend_48h_recheck/attempt_01/report.md`。本次只读取既有产物，不下载行情、不重跑策略、不搜索参数。

## 最后回测的两层说明

白话：固定48H突破规则没有表现出足以抵消成本的方向优势。净盈利率不能当成真实账户胜率，尚未评估合法下单、保证金及单仓账户表现。

技术证据：BTC/ETH/SOL，2024–2025已知历史，normal/primary共2057事件，净盈利率42.39%，平均净R=-0.1022，PF=0.688；相对随机方向配对ΔR=-0.0050，一周区间[-0.0353,0.0243]。stress平均净R=-0.2022、PF=0.460。ZEC探索727事件、normal平均净R=-0.0320、PF=0.897。原报告裁决 `REJECT_FIXED_EVENT_SPEC`，keep/revert/retest对应 `revert`；只否决具体固定规格，不外推否定整个趋势方向。事件可重叠，不相加作账户收益。历史数据边界事件保留，不声称过去零暴露。

## 独立数据备份

- 路径：`C:\Users\wbjun\Documents\CryptoTradingArchives\20261203_233139`。
- SQLite采用在线backup，备份文件 `crypto_trading.db`，`PRAGMA integrity_check=ok`。
- 已备份 research_snapshots、short_trend_archive_cache、zec-usdm-archives、runtime_logs，以及Obsidian项目目录根层Markdown笔记。
- 逐文件大小及SHA256见 `reports/2026-12-03/archive_manifest.json`；备份目录内另有同源 `manifest.json`。清单不含其自身，也不含后来追加的交付包和更新后记忆。
- 数据库、日志和缓存不纳入Git；运行日志可能含私有信息，仅留本地备份。备份在本机另一目录/卷，尚不是异地或离线灾备；不假定OneDrive同步成功。
- 备份为该时点快照；自然调度继续后数据库与报告可能更新，不算封存丢失。

## 新方向的起点

旧研究不再自动续调。历史TODO保留追溯，其中未完成项不自动列为新方向优先级；新方向的目标、单一问题、研究路线位置、事实/观察/假设/决定及验收标准待用户明确。此封存不启封新行情，不修改生产参数。

## 恢复

用Git远端分支或备份中的Git bundle恢复代码历史；数据按清单校验SHA256后，在独立目录打开备份。不要直接覆盖仍运行的数据库。需要历史输入时复制research_snapshots或研究缓存。Obsidian更新后副本另存于备份 `final_memory/`。
