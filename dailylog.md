# Daily Log

### 2026-10-20 13:34:00 +08:00 - 加固定时任务的唤醒与成功后睡眠
- 类型：Windows 调度可靠性 / 电源管理 / 测试 / Git，未运行新实验，未修改生产、paper 或 shadow 策略参数。
- 根因与证据：当前平衡电源计划设置为交流电空闲 600 秒后睡眠，唤醒定时器已启用；`CryptoTrading_4H_PaperUpdate` 与 `CryptoTrading_DailyPaperUpdate` 原本已有 `WakeToRun=True`。系统事件确认 2026-10-20 08:09、12:09 曾由 4h 任务唤醒，但任务日志最后停在 00:10，说明仅依赖主触发器唤醒不足以保证恢复后的动作执行。
- 改动：新增 `scripts/run_power_managed_paper_task.ps1`，统一提供 `prewake / run / sleep` 三种操作；提前唤醒阶段保持系统清醒 240 秒，主脚本运行期间通过 `SetThreadExecutionState` 阻止自动睡眠，成功后延迟 180 秒并仅在用户空闲至少 120 秒时请求睡眠，失败则保留原退出码且不安排成功后睡眠。daily/4h 安装器分别注册对应 `_PreWake` 任务，主任务继续保留原执行时点；4h 安装器新增 `ExistingTaskMaintenance`，只允许在任务已存在时维护电源包装，不绕过新安装的数据库稳定性门禁。健康检查同步验证主任务、提前唤醒任务、动作参数和 `WakeToRun`。
- 系统状态：已注册 `CryptoTrading_4H_PaperUpdate_PreWake`（00:07/04:07/08:07/12:07/16:07）与 `CryptoTrading_DailyPaperUpdate_PreWake`（20:02）；主任务保持 4h 的 00:10/04:10/08:10/12:10/16:10 和 daily 的 20:05。四个任务均为 `Ready` 且 `WakeToRun=True`。未手动运行真实 daily/4h，避免重复 run 或污染 paper 样本；下一次 16:07/16:10 自然运行用于端到端确认。
- 验证：三个 PowerShell 文件 parser 通过；新增/相关契约测试 `2 passed`；`scripts/test_paper_task_setup.ps1` 全绿；成功与失败烟雾测试分别确认成功后安排睡眠、失败时不安排睡眠。`tests/test_database.py` 全文件为 `50 passed, 3 failed`，三项失败均为既有的导出数量断言、shadow funnel 额外阶段和未定义 `outcomes`，与本次电源调度改动无关。4h 常规安装门禁因 2026-10-19 `git_commit` 元数据缺失按设计拒绝，随后仅对已存在任务执行维护模式。
- Git：本次提交主题为 `fix: manage paper task wake and sleep`；按规则包含当前自然生成的 `reports/2026-10-20/`。保留用户既有 `scripts/run_logged_paper_task.ps1` 两处 `--no-obsidian` 与此前未暂存的历史日志改动，不纳入本次代码提交。

### 2026-10-20 00:02:00 +08:00 - 恢复 Git for Windows 与远端推送
- 类型：本机开发环境修复 / GitHub 认证 / TODO / Git。
- 根因：重装系统后普通 PowerShell 没有安装或配置 Git；Codex 先前仅能使用内部运行时自带 Git，因此用户执行 `git push origin main` 得到 `CommandNotFoundException`。使用仅含 User/Machine PATH 的新 PowerShell 已稳定复现。
- 改动：通过 `winget` 安装正式 Git for Windows `2.55.0.windows.5`；同一干净 PowerShell 反馈检查现返回 `C:\Program Files\Git\cmd\git.exe` 且 `git --version` 成功。完成 GitHub 浏览器授权，凭据交由 Git Credential Manager 管理，未写入仓库或日志。
- 验证：`git push origin main` 成功返回 `4d6d17a..0cd5f31 main -> main`；本地 `HEAD` 与 `origin/main` 均为 `0cd5f3152daa71efc83d0b3bf92ae025aad6e2fe`。调度健康检查仍全绿；当前 00:01 尚未到 00:10，不能把计划任务内自动企业微信推送标为已自然验证。
- Git：本条与 TODO 完成状态以 `docs: record restored Git delivery` 提交并推送；用户既有 `scripts/run_logged_paper_task.ps1` 两处 `--no-obsidian` 及历史日志改动继续保留未暂存。

### 2026-10-19 23:57:00 +08:00 - 完成调度与企业微信推送复验
- 类型：Windows 任务自然运行复核 / 企业微信连通性测试 / TODO / Git。
- 结果：使用 User 级 `CRYPTO_TRADING_WECOM_WEBHOOK_URL` 发送新的 Markdown 验证消息，企业微信接口返回 `errcode=0 / errmsg=ok`；`scripts/test_paper_task_setup.ps1` 全绿，确认项目 `.venv`、Webhook、daily/4h 任务动作和触发器均有效。Webhook 值未打印、未写入仓库或日志。
- 自然调度：`CryptoTrading_DailyPaperUpdate` 于 2026-10-19 20:05 自动启动并以 `LastTaskResult=0` 完成；`CryptoTrading_4H_PaperUpdate` 当日 04:10、08:10、12:10、16:10 均自然完成，最近一次 `LastTaskResult=0`；两个任务 `NumberOfMissedRuns=0`。这些运行早于本次 Webhook 保存，因此日志中的 `notification skipped` 符合时间顺序；下一次 2026-10-20 00:10 的 4h 任务将首次验证任务进程自动推送。
- 验证：直接 Webhook POST 成功；健康检查退出码 `0`；daily/4h 均为 `Ready`，下一次运行分别为 2026-10-20 20:05 和 00:10。未手动触发真实 daily/4h，避免重复 run 或污染 paper 样本。
- Git：此前本地提交 `e1892d6`、`becd778` 尚未推送；非交互复试明确失败为 `could not read Username for 'https://github.com'`，需用户完成重装后的 GitHub 登录。本条与当前自然生成 `reports/` 按规则提交，push 在凭据恢复后执行；用户既有 `scripts/run_logged_paper_task.ps1` 两处 `--no-obsidian` 及历史日志改动继续保留未暂存。

### 2026-10-18 01:39:00 +08:00 - 恢复重装系统后的 daily / 4h 自动任务
- 类型：Windows 调度修复 / Python 运行环境 / 企业微信通知恢复准备 / 测试 / Git。
- 根因：重装系统清除了 `CryptoTrading_DailyPaperUpdate` 与 `CryptoTrading_4H_PaperUpdate`；统一运行器和 4h 安装器仍硬编码旧用户路径 `C:\Users\10537\miniconda3\envs\ppt-master\python.exe`；新系统未保留四个受支持的企业微信 webhook 环境变量。旧日志确认 2026-10-17 00:10 前任务与企业微信通知均成功，通知代码本身无故障。
- 改动：安装 Python 3.12.10，创建项目内 `.venv` 并安装项目、`tzdata`、测试依赖；`pyproject.toml` 声明 Windows 所需 `tzdata`。daily/4h 运行器与安装器统一改用 `.venv\Scripts\python.exe`，移除当前用户注册 `RunLevel Limited` 任务时不必要的管理员限制；4h 明确保持 `StartWhenAvailable=False`，不补跑错过的 K 线时点。新增 `scripts/test_paper_task_setup.ps1` 一键检查 Python、webhook、任务动作和触发器，新增 `scripts/configure_wecom_webhook.ps1` 以隐藏输入、连通性测试和 User 级环境变量方式安全恢复企业微信地址；README 补充重装恢复步骤。保留用户既有 `--no-obsidian` 修改原样且不纳入本次提交。
- 系统状态：已实际注册 `CryptoTrading_DailyPaperUpdate`（每天 20:05，`WakeToRun=True`、`StartWhenAvailable=True`）和 `CryptoTrading_4H_PaperUpdate`（00:10/04:10/08:10/12:10/16:10，`WakeToRun=True`、`StartWhenAvailable=False`），两者均为 `Ready`；新任务尚未到首次触发，`LastTaskResult=267011` 表示尚未运行。未手动运行真实 daily/4h，避免同日重复 run 或污染 paper 样本。
- 企业微信：旧用户目录、Git 历史和 Windows Credential Manager 均无 webhook 副本；健康检查目前仅剩 `WeCom webhook environment variable is missing`，等待用户在隐藏输入终端粘贴 webhook 后发送测试消息并复检。密钥不写入仓库或日志。
- 验证：`.venv` 下 `Python 3.12.10`；`python main.py db status` 成功；`python main.py db stability --days 5` 对 2026-10-12 至 2026-10-16 返回 `ready_for_4h_task=true`；五个 PowerShell 文件 parser 全部通过；调度契约测试 `1 passed`。全套测试 `262 passed, 4 failed`，四项均为既有数据库导出数量、shadow funnel 测试变量及 ATR readiness fixture 问题，与本次调度修复无关；相比历史记录的五项既有失败，本次修复使 scheduler 契约项通过。按规则将当前 `reports/` 自然产物随提交归档，不把它们解释为本次实验结论。
- Git：本次代码提交 `e1892d6`（`fix: restore Windows paper task scheduling`）。`git push origin main` 两次均因重装后无 GitHub 凭据而停在 `credential-manager get`，远端 `git ls-remote origin HEAD` 正常；已终止遗留凭据提示进程，等待用户在可见终端完成一次 GitHub 登录后推送。

### 2026-10-16 11:40:00 +08:00 - 与Claude讨论独立全局审查报告
- 类型：文件化讨论 / 原始证据核对 / 文档归档，未运行实验。
- 改动：新增`claude-discussions/2026-10-16-1121-independent-review-research-direction.md`，通过`claude-discussion`协调器完成三轮真实CLI讨论，保留原文、纠错、撤回与Codex保留意见；TODO登记讨论完成和待用户裁决的文档修订。
- 结论：保留优势来源未证明及局部修补不应自动续接的诊断；Claude撤回原报告B必经排序及首轮随机基准全类可行性闸门，第三轮确认C20/D6不依赖B评分/计划/watch，评分隔离草案未完整定义。当前`decision=defer / status=WAITING_USER`针对下一实证建议；本次讨论已完成，未选出新研究主线。
- 证据：补核10月9日ATR 0.35修复后`confirmation_close`诊断（早窗原规则4.72%→ATR1.50%，近窗−1.51%→−10.20%），保留其理想成交/成本、存续币与版本限制；核对7月容量分支收口、第三窗弃用、候选生成源码、RT1采用与统计结论边界。Codex承认自己的裁决表也漏掉修复后诊断，不将其作为权威。
- 边界：Claude只改讨论文件，未改原审查报告；没有新统计、新收益窗口、回测、策略/配置/采集或外部Taskboard变更。研究主线未正式变更，不更新开发计划或实验账本。既有原审查日志及历史两行回填继续保留未暂存。
- 归档：按规则纳入既有17份`reports/`（原审查稿、白话总结、15份自动产物）；不是本轮新实验，也不表示采纳报告建议。原审查SHA256仍为`CA2F805E4E6A8DBCD2102DDB780EF17B8F87885E6D346A6C695CE1B6F70E81A6`，用户脚本仍为`C61EF0B541D0B6163B567DDAB74C1F3DE52EE1D84E10A33F1A696F3FD409A558`。
- 验证：三轮协调器均成功，首轮一次Edit因标点匹配失败后恢复；CLI Read记录确认末轮读取B/C原报告、候选生成源码和D6报告。暂存检查仅报原稿/总结7处与Claude回复1处Markdown尾随空格，均为保留来源/讨论原文未改；忽略行尾空格后无其他格式问题，TODO与本轮日志检查通过。纯讨论无需测试套件或回测。
- Git：三轮讨论、TODO及报告归档已提交为`e0874ce`（`docs: discuss independent research review with Claude`）并成功推送`origin/main`；本条提交号回填随`docs: record research discussion delivery`提交并推送，用户原有审查日志、历史两行回填和脚本修改继续保留未暂存。

### 2026-10-16 14:30:00 +08:00 - 独立研究负责人完整审查
- 类型：独立研究复盘 / 战略方向选择 / 项目记忆，未运行新实验。
- 改动：新增`reports/2026-10-16/independent_research_review_v1.md`，以独立研究负责人身份完整审查项目历史、诊断方向迷失根因、比较七个研究方向并推荐主线。重建三层研究网格（基础设施/入场/退出/时机）、追溯重要路线的完整脉络、识别真正增加研究能力vs策略优势的工作。
- 核心发现：建立了可靠研究工具（闸门、实验纪律、shadow框架），排除了十几个具体候选，但**尚未证明系统靠什么机制产生优势**。根本问题不是"还差一个参数"，而是从未公平评估"B完整决策相对可比总体"的独立增量。所有入场（B/C20/D6/RT1）在短出口下都是负的，所有退出优化（NATR/ATR/组件）都未让任何入场转正，但从未问"B本身是否有价值"。
- 推荐主线：优先评估B选择层是否提供增量（方向2），而非继续找新入场、优化退出或等前向样本。如果B有增量，继续优化确认/退出合理；如果B无增量，停止B框架内所有工作。这会直接改变"继续 vs 转向 vs 停止"的全局决策。
- 下一步任务：先写"B增量评估设计卡"（1-2天），明确比较对照（随机baseline？池内未入选？）、保证公平性、预声明验收标准。设计卡通过后再实现、运行、报告；设计卡失败说明B增量当前无法隔离，需考虑简化基准或新机制。不是又一个局部实验，而是重新确立全局基础。
- 对现有裁决表的纠正：补充三项遗漏（B未测的根本原因是对照设计问题、循环定义风险、缺决策树），纠正"封存"vs"否定"边界模糊、ATR 0.35与ATR出口混淆风险、"B未拆清"表述不够直接。增加"真正完成的决策"列和"不应该做什么"反面教材。
- 白话总结：你们做了扎实的研究基础设施，测试了多个方案，但都未找到正期望。问题是一直在做"X vs Y哪个好一点"，而从未回答"整个系统为什么应该赚钱"。推荐的B增量评估也不保证成功，但它能给出明确答案（有增量/无增量/证据不足），每个答案都能指导下一步，不会无限延伸。
- 边界：本次只读审查，不运行回测、不启动新实验、不修改生产/paper/shadow/采集、不改TODO/Taskboard/实验账本。后续若启动B增量评估，需另行授权并遵循设计卡→协议→实现→报告的完整流程。
- 验证：完整阅读`handoff.md`（10-15最新交接）、`AGENTS.md`、`SYSTEM_OVERVIEW.md`、`开发计划.md`、`TODO.md`、`EXPERIMENT_LEDGER.md`、裁决表、闸门综述、主要实验报告及Obsidian实验日志/开发计划；索引24个关键报告/文档；审查逻辑基于已有证据，不新增统计或阅读新收益窗口。报告约17,000字，涵盖执行摘要、六大板块、白话总结。
- Git：独立审查报告尚未提交，等待用户阅读后决定是否接受建议并启动"B增量评估设计卡"任务。如接受，将提交为`docs: independent research review and strategic direction`并推送；如不接受，讨论后修订或封存。

### 2026-10-16 00:10:00 +08:00 - 补回ATR 0.35入场过滤研究线
- 类型：已有研究证据纠正 / 裁决表补充，未运行新实验。
- 发现：上一版通俗说明和裁决表正文重点讲了后来的ATR自适应止盈止损，遗漏了更早的`atr_reclaim_0_35`入场确认过滤器。该线曾在历史A/B中改善明显，但交易归因显示共同交易未普遍改善，收益主要与新增交易、容量和路径变化混合；随后可信前向复核的独立完整配对终态样本为0。
- 改动：在`reports/2026-10-15/decision_audit_existing_evidence_v1.md`新增ATR 0.35路线、历史阶段与当前裁决，明确其与ATR20出口不是同一研究问题；当前判断为冻结、不部署，`retest_path_dependent / insufficient_paired_forward_evidence`，不继续扫阈值。
- 边界：本次只补充已有报告，不新增统计、不读取新收益窗口、不修改生产/paper/shadow或外部Taskboard；实验账本不新增实验结果。
- 验证：核对历史A/B汇总、交易归因、路径复盘和可信前向证据报告；报告链接与关键数字已复核，`git diff --check`通过。纯文档无需运行回测或测试套件。
- Git：本次修订已提交为`3c2a40c`（`docs: restore ATR 0.35 research line`）并成功推送`origin/main`；本条提交号回填随后单独提交，用户原有脚本与历史dailylog回填继续保留未暂存。

### 2026-10-15 23:35:00 +08:00 - 整理现有研究路线裁决表
- 类型：已有研究证据整理 / 决策边界 / 项目记忆，未运行新实验。
- 改动：新增`reports/2026-10-15/decision_audit_existing_evidence_v1.md`，按具体定义、证据、裁决与重开条件整理研究路线；同步TODO完成项、仓库及Obsidian开发计划当前入口，保留历史记录。
- 原因：将局部负结果转化为有限决策，避免自动延伸参数研究；区分B完整机制尚未识别、具体候选未获采用与整类策略未被否定。校正ATR根因过度表述，明确池内未入选记录不等于已有公平B对照。
- 边界：只引用现成结果，不新增统计、不读新收益窗口、不启动127/130/131、RT1 Phase 0/1或PIT工程；不修改生产/paper/shadow、采集或外部Taskboard。没有新实验判断，不新增实验账本条目。Obsidian开发计划为仓库外同步文件，不包含在本仓库Git提交中。
- 验证：16个报告/源码/讨论链接均存在；关键数字与分母已对照原报告，核对主口径区间与stress区间、B事件/旧账户区别及未来标签边界；`git diff --check`通过。纯文档无需运行测试套件或回测；提交前另做暂存检查。原有脚本与dailylog两行回填单独保留，不纳入本次提交。
- Git：裁决表与仓库记忆已提交为`85f8a82`（`docs: consolidate research route decisions`）并成功推送`origin/main`；暂存检查通过，仅含本轮4个文档。提交号回填随`docs: record research audit delivery`提交并推送，用户原有两行回填与脚本修改继续保留未暂存。

### 2026-10-15 22:30:00 +08:00 - Claude独立复核系统优势与研究优先级
- 类型：文件化讨论 / 现有证据核对 / 文档归档，未运行实验。
- 改动：新增`claude-discussions/2026-10-15-2156-system-edge-research-direction.md`，按用户要求让Claude先完整读取`handoff.md`、再评估Codex观点；保留两轮真实评审、Codex修订与CLI故障/重试记录，收口为`status: DONE / decision: keep`。
- 判断：双方收敛为先做“系统假设—现成证据—决策映射”的有限盘点建议，不自动优先B选择增量或RT1特征。Codex修订原排序，明确事后分组、零摩擦反事实、评分/触发交互和整类策略外推边界；未采纳Claude重新加入的正raw硬前提、独立模块门槛及工期承诺，保留差异。
- 边界：本次仅讨论，不启动`CRYPTOTRADIN-130`、B选择实验或RT1特征，不改排TODO/Taskboard、不修改生产/paper/shadow；没有新实验结论或正式路线变更，因此不更新实验账本、Obsidian实验日志与开发计划。原有`dailylog.md`回填及用户脚本改动单独保留。
- 验证：CLI会话工具记录确认先Read完整handoff、后Read讨论；两轮正文均经文件回读核验。首轮有写入标点/GBK解码故障，次轮曾遇网络关闭与服务不可用；最后调用虽超时但正文与`WAITING_CODEX`已落盘，按实证完成归纳，未虚构正常退出。原有脚本SHA256仍为`C61EF0B541D0B6163B567DDAB74C1F3DE52EE1D84E10A33F1A696F3FD409A558`；暂存检查仅有1处Claude原文空行尾随空格提示，为保留讨论原文未改写。仅暂存本轮日志新增节，原有两行回填保持未暂存；纯文档无需运行回测或测试套件。
- 归档：按仓库规则同时纳入既有`reports/`自动产物（6份Markdown、5份SVG）；它们不是本轮新研究。数据库不入Git。
- Git：讨论与报告归档已提交为`a089ec7`（`docs: review system edge research direction with Claude`）；本条提交号回填随`docs: record system discussion commit`提交，随后一并推送`origin/main`。

### 2026-10-15 18:47:00 +08:00 - 研究主线与本质问题交接
- 类型：交接文档 / 只读证据核对 / Git。
- 改动：在`handoff.md`顶部新增研究过程、三类基线和候选继承图、当前证据与困难、八项本质问题及只读恢复指令，保留全部历史交接。明确局部排除/测量进展与尚未建立盈利来源的区别，记录上游候选增益尚未独立识别。
- 校正：核对冻结协议和源码后，澄清B创建后即WATCHING、同根触区与收回的条件；B共同资格及成交语义不等同旧系统；C20/D6已替换B评分/计划入场；Claude建议尚非可直接执行协议，跨零区间不等于证伪。
- 边界：仅文档交接，未运行实验、创建或改排Taskboard、修改配置或生产逻辑；因此不更新TODO、开发计划或实验账本。用户原有`scripts/run_logged_paper_task.ps1`保持原样。
- 验证：13个本地报告链接均存在；移除新增节后，旧交接文本的规范化SHA256与编辑前一致，历史原文完整保留；协议/源码核对关键定义与指标，`git diff --cached --check`通过。本次文档修改无需运行回测或测试套件。
- Git：交接已提交为`39ac30c`（`docs: hand off research trajectory and unresolved premises`）并成功推送`origin/main`；本条验证与提交号回填随后单独提交。

### 2026-10-15 16:09:00 +08:00 - 完成实时1h动能启动候选全样本因果验证
- 类型：Taskboard / 冻结协议 / 隔离研究代码 / 测试 / 固定历史诊断 / 项目记忆。
- 改动：创建并启动`CRYPTOTRADIN-135`，关联`CRYPTOTRADIN-129`；新增唯一RT1协议、`research_realtime_momentum_start.py`及合成测试。复用B watch与最近已完成4h资格，在前3根已完成1h中生成全部实时reclaim，未来4h确认仅在事件冻结后作标签；输出1,860个候选、三成本/顺序分支逐笔、summary、报告、manifest与verification，并同步TODO、实验账本、系统总览、仓库及Obsidian开发计划和实验日志。
- 原因：阶段A使用未来4h确认筛选，只能证明延迟上界；本轮回答当时可见信息是否能在纳入假启动和成本后预测后续上涨。
- 结果：早/近窗taker平均净收益`-0.2984%/-0.3854%`，stress`-0.6704%/-0.7477%`，symbol-only仍为负。仅`60.33%/62.71%`候选保持到4h确认；保持组为`+0.5825%/+0.3309%`，未保持组为`-1.6472%/-1.5880%`。裁决`reject_current_realtime_reclaim`，Taskboard移至`in_review`；不追加参数、不改生产。
- 验证：因果违规0，候选1h/4h聚合`1090/1090`与`770/770`，成交取消0、删失0，同根顺序无翻号；36项相关测试通过，manifest 14项哈希闭合。全套为`261 passed, 5 failed`，5项均为既有database/scheduler/audit或用户未提交脚本契约失败，本轮未触及对应实现；用户原有`scripts/run_logged_paper_task.ps1`改动未纳入。
- Git：本轮提交`7a8d314`（`research: test causal 1h momentum starts`）并已推送`origin/main`；按规则纳入全部本轮`reports/`，未纳入用户原有`scripts/run_logged_paper_task.ps1`改动或本地数据库。

### 2026-10-15 15:41:00 +08:00 - 改写CRYPTOTRADIN-129并完成时间颗粒度阶段A
- 类型：Taskboard / 冻结协议 / 隔离研究代码 / 测试 / 固定历史诊断 / 项目记忆。
- 改动：将`CRYPTOTRADIN-129`从宽泛4h特征问题改为“4h延迟闸门→仅条件通过后另冻单一1h候选”，移至`in_progress`并启动阶段A；新增协议、`diagnose_momentum_resolution_stage_a.py`及合成测试，恢复原B watch计划，验证确认4h与1h聚合，模拟oracle-confirmed提前成交上界，输出4,458行逐笔、summary、报告、manifest和verification。
- 原因：回答4h收盘确认是否错过大量盘中启动，同时避免把15m/1h/4h混成多参数搜索，保留与既有4h研究的可比性。
- 结果：约80.5%最终确认事件可提前1–3小时；taker净收益早/近由`-0.1864%/-0.1645%`转为`+0.3973%/+0.3210%`且区块CI为正，但stress仍为`-0.0024%/-0.0599%`。裁决`stop_lower_timeframe_timing_route`：确认延迟真实但单纯提前不足以通过成本稳健性，不运行阶段B或15分钟研究。
- 验证：6个原4h分支逐笔复现误差0，1486条确认路径的1h/4h聚合通过，同根顺序无翻号；44项相关测试通过，manifest哈希闭合。全套为`256 passed, 5 failed`，5项均为既有database/scheduler/audit或用户未提交脚本契约失败，本轮未触及对应实现。Taskboard已写入结果并移至`in_review`；生产、paper、shadow、采集调度及用户原有`scripts/run_logged_paper_task.ps1`改动未触碰。
- Git：本轮提交`1f01457`（`research: diagnose 4h confirmation latency`）并已推送`origin/main`；按规则同时纳入当时生成的全部`reports/`，未纳入用户原有`scripts/run_logged_paper_task.ps1`改动或本地数据库。

### 2026-10-15 08:46:00 +08:00 - 完成ATR出口四政策2×2失败机制归因
- 类型：隔离研究代码 / 测试 / 固定历史回放 / 报告 / Taskboard / 项目记忆。
- 改动：兼容扩展 `research_atr_adaptive_short_exit.py` 的四政策出口水平，新增 `research_atr_exit_component_attribution.py` 与归因测试；运行四政策×两窗口×三成本×两同根顺序48配置，输出35,664行逐笔、summary、报告、manifest和verification；同步TODO、实验账本、系统总览、仓库及Obsidian开发计划和实验日志。
- 原因：拆开`CRYPTOTRADIN-133`中同时变化的ATR TP和ATR SL，判断full ATR点估计改善来自哪个组件、交互是否稳定以及成本是否仍使绝对期望为负。
- 结果：裁决`reject_current_atr_components`。ATR TP单组件主口径早/近净收益`-0.1718%/-0.0034%`，ATR SL为`-0.1059%/-0.1170%`；stress下均明显为负，双窗配对区间均跨零。早窗TP/SL边际与交互均正，近窗主要由TP改善且交互转负，机制不稳定。生产、paper、shadow和配置均未修改。
- 验证：12/12测量分支通过会计恒等、共同事件集和删失一致，12/12 fixed分支逐笔复现，stop-first/target-first无资格翻号；45项相关测试通过。全套为`252 passed, 5 failed`，5项均为既有database/scheduler/audit或用户未提交脚本契约失败，本轮未触及对应实现。Taskboard已写入结果并移至`in_review`；保留用户原有 `scripts/run_logged_paper_task.ps1` 改动不纳入提交。
- Git：本轮提交 `9ea8746`（`research: attribute ATR exit components`）并已推送`origin/main`；按规则同时纳入当时生成的全部`reports/`，未纳入用户原有 `scripts/run_logged_paper_task.ps1` 改动或本地数据库。

### 2026-10-15 00:45:00 +08:00 - 创建并启动ATR出口四政策失败机制归因
- 类型：Taskboard / 冻结诊断协议 / TODO / 开发计划 / Git。
- 改动：创建 `CRYPTOTRADIN-134`“ATR出口四政策2×2失败机制归因”，直接置为 `in_progress`、`priority=medium`，关联前置 `CRYPTOTRADIN-133` 并追加启动评论；新增 `reports/2026-10-15/atr_exit_component_attribution_protocol_v1.md`，同步 `TODO.md`、仓库及 Obsidian 开发计划。
- 单一问题：在完全相同的B all-events入场下，交叉组合固定/ATR TP与固定/ATR SL，识别动态TP、动态SL、交互、成本和4h同根顺序分别如何造成“点估计改善但未形成稳健正期望”。
- 冻结范围：四政策×两窗口×`taker/stress/legacy_fee`×`stop_first/target_first`共48配置；并列原始收益%、own-risk R、baseline实际planned-risk common-R；MFE/MAE仅解释，状态转移不作组件因果结论。
- 裁决：仅允许 `component_validation_eligible / reject_current_atr_components / measurement_insufficient`；禁止新ATR参数扫描、生产配置修改和把四出口失败直接解释为入场无优势。
- 验证：Taskboard 创建返回 `CRYPTOTRADIN-134 status=in_progress version=1`，关联后为 version=2；任务与 `CRYPTOTRADIN-133` 建立 related 关系，启动评论写入成功。尚未运行48配置或修改业务代码；保留用户原有 `scripts/run_logged_paper_task.ps1` 未提交改动。
- Git：任务启动提交 `14f5ba3`（`research: start ATR component attribution`）；本条提交号回填随后单独提交并 push。

### 2026-10-15 00:37:00 +08:00 - Claude 三轮讨论收口：冻结 ATR 组件归因协议
- 类型：研究讨论收口 / 诊断协议 / Git。
- 结论：`retest`。Claude 接受 `taker/stress/legacy_fee`、baseline 实际 planned risk 作为 common-R、删除无依据容忍阈值及 H4a/H4b 边界；双方同意一次回放四政策×两窗口×三成本×两顺序，MFE/MAE仅作解释，状态转移不作组件因果结论。
- 最终修正：不采纳 Claude 在测量不足和 reject 后路径中重新加入的任意比例/MFE阈值；恒等式任一失败即阻断对应裁决，同根顺序导致资格翻号即判4h粒度不足，数据缺口按是否破坏四政策同一配对事件集判断。未通过资格时只否定当前 ATR20/1ATR/5:3 组件定义，不证明入场无优势。
- 状态：讨论文件设为 `status: DONE`、`decision: retest`。尚未创建或启动诊断任务，未运行新实验，未修改生产、paper、shadow 配置或策略参数；保留用户原有 `scripts/run_logged_paper_task.ps1` 未提交改动。
- Git：讨论收口提交 `0fc0a26`（`docs: finalize ATR component attribution protocol`）；本条提交号回填随后单独提交并 push。

### 2026-10-15 00:29:00 +08:00 - Claude Round 2 收敛并发起最终协议审计
- 类型：研究讨论文件 / 诊断规格审计 / Git。
- 结果：Claude 撤回 MFE 任意硬阈值、状态转移因果优先、近似成本公式和分阶段闸门，同意四政策一次回放、三套单位并列、状态贡献与2×2政策效应分离；主要方法分歧已解决。
- 改动：讨论进入 `round: 3`、`status: WAITING_CLAUDE`，只追问四项实施修正：复用 `taker/stress/legacy_fee`、common-R 采用 baseline 实际 planned risk、删除无依据的成本/顺序容忍阈值、把“四政策失败”与“入场本身无优势”拆为 H4a/H4b。
- 约束：第三轮不扩展研究范围，不运行实验，不修改生产、paper、shadow 配置或策略参数；保留用户原有 `scripts/run_logged_paper_task.ps1` 未提交改动。
- Git：Round 2 收敛与最终审计提交 `d761dce`（`docs: finalize ATR attribution audit request`）；本条提交号回填随后单独提交并 push。

### 2026-10-15 00:21:00 +08:00 - Claude Round 1 归纳并发起 ATR 归因 Round 2
- 类型：研究讨论文件 / 方法审计 / Git。
- 结果：Claude 建议按“入场路径上限→状态转移与成本→条件性2×2→regime/NATR解释”推进，并同意冻结参数、双同根顺序和成本拆分。Codex 接受方向性框架，但不接受用事后 MFE 的任意阈值作为2×2前置闸门，也不接受把 full-fixed/full-ATR 状态转移直接称为组件因果反事实。
- 改动：讨论进入 `round: 2`、`status: WAITING_CLAUDE`；补充现有实现按各政策 planned stop 计算 own-risk R 的证据，要求 Claude 修订为四政策一次回放、原始百分比与 own/common-risk R 并列、状态贡献与政策效应分离、MFE仅作路径上界的最小协议。
- 约束：未运行新实验，未修改生产、paper、shadow 配置或策略参数；保留用户原有 `scripts/run_logged_paper_task.ps1` 未提交改动。
- Git：Round 1 归纳与追问提交 `da48f95`（`docs: challenge ATR attribution methodology`）；本条提交号回填随后单独提交并 push。

### 2026-10-15 00:03:00 +08:00 - 发起 Claude 讨论：ATR 出口失败机制归因
- 类型：研究讨论文件 / 实验后机制诊断 / Git。
- 改动：新增 `claude-discussions/2026-10-15-0003-atr-exit-failure-attribution.md`，将 ATR 自适应短周期出口“点估计改善但未形成稳健正期望”的问题拆为动态 TP、动态 SL、成本侵蚀、regime/NATR 交互、入场毛优势不足和 4h 同根顺序歧义，要求 Claude 比较 `2×2` 组件归因、逐笔状态转移、入场路径上限和交互分层的诊断价值。
- 原因：在尝试新的 ATR 倍数或阈值前，先找到改善被抵消的机制，并形成有支持、否定、证据不足和停止条件的最小诊断顺序。
- 验证：讨论文件为 `round: 1`、`status: WAITING_CLAUDE`；未运行新实验，未修改生产、paper、shadow 配置或策略参数；保留用户原有 `scripts/run_logged_paper_task.ps1` 未提交改动。
- Git：讨论发起提交 `7161005`（`docs: start ATR exit attribution discussion`）；本条提交号回填随后单独提交并 push。

### 2026-10-14 23:55:10 +08:00 - 完成ATR自适应5:3短周期出口验证
- 类型：隔离研究代码 / 测试 / 固定历史A/B / 报告 / Taskboard / 项目记忆。
- 改动：新增 `scripts/research_atr_adaptive_short_exit.py` 与6项合成测试，重放冻结B all-events，比较固定`+5%/-3%`与唯一`TP=5/3×ATR20 / SL=1×ATR20`；输出2,972行主分支逐笔记录、summary、报告、manifest和verification，并同步TODO、实验账本、系统总览、仓库及Obsidian开发计划/实验日志。Taskboard `CRYPTOTRADIN-133`写入结果后移至`in_review`。
- 原因：正确回答用户“按不同币种信号时点波动动态设置止盈止损”的问题，并以等风险R避免不同止损宽度造成不公平比较。
- 结果：ATR出口使早/近平均净收益由`-0.1864%/-0.1645%`改善到`-0.0134%/-0.0164%`，TIME明显下降，但等风险净R仍为`-0.0317/约0`、R-PF为`0.943/约1.000`；两窗区块差值区间跨零，早窗MDD恶化，近窗stress成本相对差值转负。裁决`reject_preregistered_atr_exit`，仅否定该具体倍数，不修改生产。
- 验证：12个固定成本/顺序分支逐笔复现cashfix，858/628事件完全配对，输出SHA256闭合；38项相关测试通过。全套`247 passed, 5 failed`，失败均为既有database/scheduler/audit或用户未提交 `scripts/run_logged_paper_task.ps1` 契约问题，本轮未修改对应实现。
- Git：本轮以 `research: evaluate ATR-adaptive short exits` 提交并推送`origin/main`；实际hash见同主题Git记录。按规则包含全部`reports/`，不纳入用户现有脚本修改或本地数据库。

### 2026-10-14 23:48:43 +08:00 - 启动ATR自适应短周期出口验证
- 类型：Taskboard / 冻结研究协议 / TODO / 开发计划；尚未运行实验。
- 改动：创建并认领 `CRYPTOTRADIN-133`，新增 `reports/2026-10-14/atr_adaptive_short_exit_protocol_v1.md`并配置冻结研究原始字节保护；将用户澄清后的问题冻结为固定B入场下 `+5%/-3%` 对比唯一 `TP=5/3×ATR20 / SL=1×ATR20`，同步 `TODO.md` 与 `开发计划.md`。
- 原因：`CRYPTOTRADIN-132`只测试固定出口加NATR过滤，未回答按币种信号时点波动动态设置止盈止损的原始问题；本轮需单独验证出口尺度适配。
- 验证：协议已在结果产生前冻结系统目标、单一问题、事实/观察/假设/决定、等风险R口径、支持/否定/证据不足和禁止参数网格。生产、paper、shadow均未修改，用户现有 `scripts/run_logged_paper_task.ps1` 修改未触碰。
- Git：本轮启动记录以 `research: start ATR-adaptive short-exit study` 提交并推送 `origin/main`；实际hash见同主题Git记录，按规则包含当时全部 `reports/`。

### 2026-10-14 16:59:24 +08:00 - 完成固定5%/3%出口波动适配诊断
- 类型：隔离研究代码 / 测试 / 冻结历史诊断 / 报告 / Taskboard / 项目记忆。
- 改动：新增 `scripts/diagnose_fixed_exit_volatility_fit.py` 与5项合成测试，只读复用冻结 B all-events 和4h数组，因果计算信号时点NATR20；按早窗三分位固定切点 `2.622% / 3.926%` 评估五个预注册连续选择器，并生成1,486条逐笔记录、summary、报告、manifest与verification；为协议和输出目录增加Git原始字节保护。同步 `TODO.md`、`EXPERIMENT_LEDGER.md`、`SYSTEM_OVERVIEW.md`、仓库及Obsidian开发计划和实验日志；Taskboard `CRYPTOTRADIN-132` 写入结果评论并由`in_progress`移至`in_review`（version 3）。
- 原因：回答固定 `+5%/-3%/48h` 是否只适合特定入场波动水平，避免直接改成ATR自适应出口或围绕已看结果调阈值。
- 结果：裁决 `reject_no_early_qualifier`。最接近的low组早窗胜率 `+4.90pp`、净期望转为 `+0.0405%`，但未达到预注册 `+5pp`；同一切点近窗仅 `+0.76pp`，净期望 `-0.1645%→-0.1745%`、PF `0.898→0.883`，未形成跨窗稳定适配关系。生产配置、paper、shadow和固定出口均未修改。
- 验证：1,486条主分支记录与858/628源样本闭合，输出SHA256逐项通过；`python -m pytest tests/test_fixed_exit_volatility_fit.py tests/test_short_horizon_entry_study.py tests/test_breakout_d6_study.py -q` 为`32 passed`。全套项目测试为`241 passed, 5 failed`；5项失败来自既有database/scheduler/audit测试或用户未提交的 `scripts/run_logged_paper_task.ps1` 契约，本轮未修改对应实现。`git diff --check`除用户脚本换行提示外通过。
- Git：本轮以 `research: diagnose fixed-exit volatility fit` 提交并推送 `origin/main`；实际hash见同主题Git记录。按规则包含全部 `reports/`，不纳入用户现有 `scripts/run_logged_paper_task.ps1` 修改或本地数据库。

### 2026-10-13 23:42 +08:00 - Claude三轮评审收敛并交用户裁决
- 类型：讨论记录 / TODO状态；未运行实验或修改策略配置。
- 改动：读取Claude Round 3最终审计，双方收敛为`retest D6 vs C20`；追加三轮后的共识、无实质分歧、各自建议、行动影响和用户选项，frontmatter更新为`WAITING_USER`，TODO同步。
- 原因：三轮上限已到，按协议不能自动把共同建议扩成实验授权。需要用户决定是否消耗一次旧窗口尝试预算，或暂停为`defer`。
- 验证：完整保留三轮历史与Claude原文；记录同构排重、无额外冷却、固定出口、证据不足兜底、单窗不直接否定和D6结论边界。未创建D6协议/代码/结果。按规则提交`reports/`并保留用户脚本修改。
- Git：本轮以 `docs: hand D6 review decision to user` 提交并推送 `origin/main`；实际hash见同主题Git记录。

### 2026-10-13 23:37 +08:00 - Claude方向评审进入最终审计
- 类型：讨论记录 / TODO状态；未运行实验或修改策略配置。
- 改动：读取Claude Round 2回复，确认其撤回G生死闸门并建议无条件首次6根突破；追加GPT共识、四项必要修正和一次预注册`D6 vs C20`草案，frontmatter更新为`round: 3 / WAITING_CLAUDE`。
- 原因：在结束讨论前消除reference B命名冲突、D6额外冷却不对称、“纯时机因果”过度表述及市场中性硬门，防止实验即使执行也无法准确解释。
- 验证：保留前两轮完整历史与Claude原文；Round 3只做最终规则/裁决审计，明确D6失败不外推所有更早信号，不新增策略或参数。按规则提交`reports/`并保留用户脚本修改。
- Git：本轮以 `docs: prepare final Claude audit of D6 experiment` 提交并推送 `origin/main`；实际hash见同主题Git记录。

### 2026-10-13 23:32 +08:00 - Claude方向评审进入第二轮
- 类型：讨论记录 / TODO状态；未运行实验或修改策略配置。
- 改动：读取Claude Round 1实际回复，追加GPT共识、四项关键反驳与Round 2唯一追问；frontmatter更新为`round: 2 / WAITING_CLAUDE`，TODO同步。
- 原因：Claude正确指出四条件候选难归因并建议最小D0，但把仅含20根突破事件的前置涨幅斜率提升为整个更早入场方向的生死闸门；该样本遗漏未达20根新高的潜在路径，并受波动率/regime混杂，需先收敛证明边界。
- 验证：保留Round 1完整历史和Claude原文；第二轮只问“怎样以最小因果诊断覆盖非C路径，若不可避免是否直接D0”，不扩展新策略、不代写Claude答复。按规则提交`reports/`，保留用户脚本修改。
- Git：本轮以 `docs: challenge Claude on early-entry diagnostic scope` 提交并推送 `origin/main`；实际hash见同主题Git记录。

### 2026-10-13 23:21 +08:00 - 发起更早动能启动方案的Claude独立评审
- 类型：方向讨论记录 / TODO；未运行实验、未修改策略或配置。
- 改动：新增 `claude-discussions/2026-10-13-2321-early-momentum-breakout.md`，以 `WAITING_CLAUDE` 发起最多三轮的文件化讨论；整理事实、观察、假设、约束、四个候选方向、首轮实验门槛和五个重点质询。TODO登记讨论状态。
- 原因：在把“收缩—首次扩张—防追高”变成实验前，引入独立挑战，重点审查四个数字是否形成参数包、固定退出是否误判，以及可解释的最小验证动作。
- 验证：讨论文件包含完整frontmatter、当前状态、证据文件、候选对照、Claude回复占位与明确禁止直接改生产的边界；未代写Claude回复。按规则提交 `reports/`，保留用户 `scripts/run_logged_paper_task.ps1` 修改。
- Git：本次以 `docs: start Claude review of early momentum entry` 提交并推送 `origin/main`；实际hash见同主题Git记录。

### 2026-10-13 23:15 +08:00 - 完成20根突破入场时机诊断
- 类型：隔离诊断代码 / 测试 / 冻结协议与报告 / 研究记忆同步。
- 改动：新增 `diagnose_breakout_lateness.py` 与6项合成测试，只读复用冻结C臂和npz，计算突破前12/24/48h、此前20根低点至突破收盘涨幅、成交后48h MFE及`late_exhausted`；生成协议、1,107条事件CSV、summary、报告和验证记录。
- 原因：验证用户提出的“20根4h新高可能太晚，5%涨幅已在突破途中发生”，不通过遍历10/5根寻找事后最优参数。
- 结果：突破前已有5%的事件早/近为96.46%/82.06%，但成交后再无5%空间且此前已涨5%的比例为45.69%/57.99%，14日区块95%区间[37.879%,58.778%]/[49.998%,66.668%]；双窗未共同满足支持标准，裁决`insufficient_or_window_inconsistent`。生产配置未变。
- 验证：57项针对性pytest通过；独立回读1,107条唯一事件，阈值分类、源事件成员与退出状态完全一致；npz/协议/脚本指纹记录。首轮测试夹具曾误抬突破前高点，研究运行前修正为只改变未来K线。
- 记忆：同步TODO、EXPERIMENT_LEDGER、SYSTEM_OVERVIEW、仓库与Obsidian开发计划/实验日志。按规则提交全部 `reports/`，保留用户 `scripts/run_logged_paper_task.ps1` 修改和本地数据库；Git提交与推送状态见本主题Git记录。

### 2026-10-13 07:17 +08:00 - 固定研究归档字节并补齐交接
- 类型：归档可复现性 / 文档收尾；没有新增实验或改变策略。
- 改动：发现首次提交前部分报告已经被Git按旧属性归一化为LF，普通 `git add` 未刷新它们；补充限定路径的CRLF空白检查属性并重新暂存原始字节，保留冻结manifest及原始SHA256不变。追加最新handoff，保留全部历史章节。
- 原因：保证其他机器取得报告时，协议、输入和执行源码指纹仍能闭合；避免把打包错误误当成数据或结果变化。
- 验证：113份冻结报告的暂存内容与本地原始字节完全一致；暂存协议、两窗输入、输入manifest和最终执行9份源码/配置SHA256全部通过，`git diff --cached --check` 通过。首次提交前组合命令没有及时阻断失败检查，现已分离检查与提交并显式验证退出码。
- Git：研究代码及结果提交为 `7ff9229`（`research: compare breakout and reference entries under fixed short exits`）；本次归档/交接补充以 `docs: preserve frozen research bytes and record verification` 提交，再统一推送 `origin/main`。保留用户脚本修改及本地数据库，按规则包含 `reports/`。

### 2026-10-13 00:32 +08:00 - 完成同短周期退出的入场研究
- 类型：隔离研究代码 / 测试 / 协议与报告 / 记忆同步。
- 改动：新增 `research_short_horizon_entries.py`、`short_horizon_core.py`、`audit_short_horizon_entries.py` 和针对性测试；只读冻结SQLite两窗口数据，复用原scanner构造B，比较C的20根新突破；统一next-open、+5%/-3%、48h及成本，输出事件/逐币/账户三层全部分支。
- 原因：回答用户指定的“相同短出口下突破是否更能选出净盈利交易”，避免直接复用旧出口绩效或仅筛选事后亏损。主结果不支持升级，研究叙事放实验账本/报告。
- 纠错：独立审计发现低单价币会把约1e-13 USDT剩余现金计为虚小仓位，改为USDT维度1e-8数值容差；原始代码/结果保留，新结果写入 `reports/2026-10-13/short_horizon_entry_v1_cashfix/`。策略协议未改、未择优调参。
- 验证：51项针对性pytest通过、100个真实时点scanner适配一致、24份非组合逐笔结果纠错前后完全一致；32,713条跨分支导出记录的独立现金/费用/风险检查通过，最大对账误差约1e-11 USDT。曾误引用不存在的 `test_market_regime.py`，随后定位并运行实际 `test_scanner_regime.py`；不声称全套项目测试通过。
- 记忆：更新TODO、EXPERIMENT_LEDGER、SYSTEM_OVERVIEW、仓库开发计划、Obsidian实验日志及开发计划；Obsidian保留历史条目和frontmatter，未做GUI渲染验收。新增历史最小订单/数量步长待立项项，未启动工程。
- 数据边界：本地两份约419MB冻结数组置于忽略的 `data/research_snapshots/`；生产DB、默认配置及用户既有 `scripts/run_logged_paper_task.ps1` 修改不纳入提交。报告manifest保留hash及复核命令；主账户4笔非零小额订单仍属执行近似限制。
- 打包验证（07:11 +08:00）：13个报告本地链接无断链、最终运行涉及9个源码/配置hash与当前文件一致；Obsidian两份笔记日期与新增章节核对通过。为本轮冻结文件添加限定路径的Git原字节/行尾保护，避免checkout自动换行破坏SHA256。按规则附带00:10/04:10自然调度reports，它们不是本轮入场实验结果。
- Git：基于 `b3079ff`，已提交 `7ff9229` - `research: compare breakout and reference entries under fixed short exits`，包含 `reports/`；首次打包的换行/指纹问题见07:17补充记录，补充提交后统一推送origin/main。

### 2026-10-12 23:59 +08:00 - 交接同退出规则下的入场对照研究
- 类型：会话交接 / 文档 / TODO；本轮未运行实验。
- 改动：在 `handoff.md` 顶部追加新章节，保留全部旧交接；写清用户问题、事实/观察/假设/决策、共同退出下 B/C 入场定义、待冻结执行与成本细节、支持/否定/不足标准和可直接执行的只读命令。TODO 更新为用户已提出研究、待新对话执行。
- 原因：用户要求在新对话开启研究，避免重复查资料、误把 unknown 观察当作已证实机制，或把尚未执行的卡片当作结果。
- 验证：核对 10-11 资料报告、AGENTS、Git 状态及已有交接；提交前检查旧交接完整保留、`git diff --check` 和暂存范围。仅文档交接，不运行策略测试/回测，不修改策略、配置或数据库。
- 记忆：本轮没有实验裁决或阶段验收，不更新实验账本、Obsidian 实验日志或开发阶段；正式协议与实现留给新对话。
- Git：本条与 `handoff.md`、`TODO.md` 同批提交，提交主题 `docs: hand off short-horizon entry comparison research`（实际 hash 见 Git 历史）；依规则附带当前自然生成的 `reports/`，这些报告不属于本研究结果。保留用户 `scripts/run_logged_paper_task.ps1` 修改及本地数据库，不纳入提交。

### 2026-10-11 09:06 +08:00 - 完成短周期交易策略公开资料调研
- 类型：研究资料 / 文档 / TODO；未执行新策略回测或修改代码配置。
- 改动：新增 `reports/2026-10-11/short_horizon_strategy_sources_2026-10-11_v1.md`，记录原始论文、固定 commit 的公开策略规则、YouTube 说明审查边界、候选排序及未执行的单变量卡片；TODO 标记调研完成，候选保持待评议。
- 原因：用户希望寻找适合短周期小幅盈利的策略资料，明早获取可复核结论；避免将公开收益宣传、补仓高胜率或旧基线 unknown 标签当作稳定优势。
- 验证：核对本地 scanner/成本配置/冻结归因口径；只读获取三个公开仓库的 commit 与相关源文件；代数复核 raw/fill 两种 +5%/−3% 打平门槛，分别约 40.2841%/39.6705%；报告共 25 个链接，本地断链 0，`git diff --cached --check` 通过。未运行外部代码、连接私有交易账户或改写数据库。
- 范围：研究与回测技能用于来源追溯及成本/样本外审查；视频仅核验可获得说明与关联代码，未声称完整观看。并行代理遇额度中断，由主代理补齐。
- 记忆：调研不构成回测裁决或采纳新策略，不更新实验账本/Obsidian 实验日志，不调整开发阶段；候选实验尚未立项。
- Git：`8d00345` - `research: review short-horizon crypto strategy sources`，已成功推送 `origin/main`；按工作区规则一并纳入当日已生成 `reports/`，保留用户 `scripts/run_logged_paper_task.ps1` 修改及本地数据。本条 hash/验证回填以随后文档提交保存。

### 22:33:05 +08:00 - 完成 baseline 交易路径二级归因
- 类型：只读研究诊断 / MAE-MFE / 报告 / 实验账本 / 项目记忆。
- 改动：新增 `scripts/attribute_baseline_trade_path.py`，从冻结 `confirmation_close` replay 结果和 Binance 4h `kline_cache` 重建 131 笔完整闭合交易路径；其中 101 笔非容量竞逐、30 笔容量竞逐单列。生成 `reports/2026-10-10/baseline_trade_path_attribution_2026-10-10_v1.{csv,json,md}`。
- 原因：在不回到 ATR 调参的前提下，区分当前存续币条件样本中的入场质量样路径与退出保护样路径，并验证 regime、退出类型和持仓时长分层。
- 结果：4h 路径全部成功对齐且覆盖完整；快速 MAE/低早期 MFE 标签早窗 13 笔、近窗 2 笔，足够 MFE 后回吐标签早窗 6 笔、近窗 4 笔（含重叠）；没有跨窗口稳定且占多数的单一机制，裁决 `C_evidence_insufficient_no_stable_dominant_mechanism`。容量组只作对照，不混入机制结论。
- 验证：`python -m py_compile scripts/attribute_baseline_trade_path.py`、脚本运行 `n=131`、101/30 分组断言、逐笔 census/replay 对齐断言、`git diff --check` 通过；未修改 `config/settings.toml`、生产策略或数据库（数据库只读）。
- 记忆同步：更新 `EXPERIMENT_LEDGER.md`、`TODO.md`、`开发计划.md` 和 Obsidian `CryptoTrading 实验日志.md`；保留后续 point-in-time 历史币池或自然前向复核边界。
- 工程卫生：补充 `.gitignore` 对 SQLite `data/*.db-shm` / `data/*.db-wal` 临时文件的忽略，避免本地数据库运行状态进入 Git；不触碰 `data/crypto_trading.db`。
- Git：`4d6a202` - `research: attribute baseline trade paths`，已提交并成功推送 `origin/main`；按规则提交了 `reports/`，保留用户现有 `scripts/run_logged_paper_task.ps1` 修改和 `data/` 本地状态，不纳入本次提交。

## 2026-10-10

### 17:20:19 +08:00 - 完成 baseline 盈亏归因闸门 2 census
- 类型：只读研究诊断 / 报告 / TODO / Taskboard / Obsidian 项目记忆。
- 改动：对 Gate 1 repaired `confirmation_close` baseline 的 134 笔已入场交易逐笔标记 `gap_filled / capacity_distorted / survivorship_suspect / other`，生成 census CSV、summary JSON 和闸门 2 主报告；同步 `TODO.md`、Obsidian 开发计划与实验日志。Taskboard `CRYPTOTRADIN-123` 已完成并落 C，`CRYPTOTRADIN-124` 保持 `todo`、增加 `hold`，未启动闸门 3。
- 原因：进入成本栈和亏损机制归因前，必须先确认 clean、闭合、无缺口样本的真实 N，以及污染是否主导方向。
- 验证：独立回读断言确认 134 笔入场、131 笔完整闭合、strict clean 0、`survivorship_suspect=134`、`capacity_distorted=31`、`other=3`、`gap_filled=0`；两个窗口 all-closed P&L 均与 conditional execution-clean 加 capacity-contested 精确闭合；输入 SHA256 与 summary 一致，CSV SHA256 为 `a277a3195ee447c32129cfbca850cd0de5b7c8d1a5c4ba46413567fde20c84cc`，`git diff --check` 通过。未修改生产配置、策略代码或数据库。
- Git：`69124f7` - `research: complete baseline attribution gate two`，已成功推送 `origin/main`；按规则提交 `reports/`，保留用户现有 `scripts/run_logged_paper_task.ps1` 修改及 `data/` 本地状态，不纳入本次提交。本条 hash 回填另以文档提交保存。

### 17:02:00 +08:00 - 完成 baseline 盈亏归因闸门 1
- 类型：只读研究诊断 / 报告 / TODO / Taskboard / Obsidian 项目记忆。
- 改动：逐笔核对旧 run `e1231e5ad711`、`110c51eef593` 与 repaired legacy baseline；新增 `reports/2026-10-10/baseline_gate_1_trade_diff_2026-10-10_v1.md`，将 130 笔共同平仓、7 条 old/new-only 和期末未平仓盯市差异收口为 `stop_or_ema_accounting / scanner_or_signal_set`，`unresolved=0`；更新 Gate 1 主报告与 `TODO.md`，同步 Obsidian 开发计划和实验日志；Taskboard `CRYPTOTRADIN-122` 已移至 `done`，`CRYPTOTRADIN-123` 保持 `todo`、尚未启动。
- 原因：闸门 1 先前只证明确定性，尚未解释近窗交易集合变化；必须在 baseline 样本 census 前排除未解释漂移。
- 验证：只读断言确认两个窗口共同/old-only/new-only 分别为 `76/0/0`、`54/3/4`，130/130 共同平仓的信号与入场字段一致，最终权益变化分别为 `+9.0136899948`、`+143.6755556335` USDT；容量证据由当前 `blocked_entry_events` 与 2026-07-27 replay consistency 报告交叉验证；`git diff --check` 通过。未修改生产配置、策略代码或数据库。
- Git：`390c271` - `research: complete baseline attribution gate one`，已成功推送 `origin/main`；按规则一并提交当时新增的自然运行 `reports/`，保留用户现有 `scripts/run_logged_paper_task.ps1` 修改和本地数据库状态，不纳入本次提交。本条 hash 回填另以文档提交保存。

### 09:47:33 +08:00 - 发起 Claude 独立评审：基线盈亏归因方向
- 类型：研究方向讨论 / Claude discussion / 项目文件。
- 改动：新增 `claude-discussions/2026-10-10-0947-baseline-loss-attribution-next-step.md`，交代项目背景、历史进展、ATR 归因结论、当前严格前向配对证据缺口，并请 Claude 评估是否将“修复后 reference baseline 盈亏归因”作为下一条研究主线。
- 原因：用户倾向从解释 ATR 作用转向分析原规则自身的盈利/亏损机制，需要外部独立意见挑战该方向，避免把归因报告本身误当成策略改进。
- 验证：核对 `AGENTS.md`、复盘报告、ATR 交易级归因报告、固定历史复核、最新 shadow reconciliation 和 independent shadow 报告；未修改代码、配置、策略参数、数据库或 TODO。
- Git：待提交；保留既有 `scripts/run_logged_paper_task.ps1` 工作区修改，不纳入本次提交。

### 09:48:11 +08:00 - 记录 Claude 评审讨论推送失败
- 类型：Git / 运维记录。
- 改动：补记 Claude 讨论文件提交 `0a3488b` 的远程推送结果。
- 原因：`git push origin main` 再次因 `schannel: failed to receive handshake, SSL/TLS connection failed` 失败；不修改远程配置，不影响本地讨论文件。
- 验证：本地提交已存在；Claude 仍需读取 `claude-discussions/2026-10-10-0947-baseline-loss-attribution-next-step.md` 并追加回复。

## 2026-10-10

### 09:08:19 +08:00 - 重新登记四项执行任务
- 类型：TODO / Taskboard / 项目管理。
- 改动：按用户要求，将 `CRYPTOTRADIN-11/12/13/14` 对应的四项工作重新写入 `TODO.md` 的 `todo` 清单：四笔存量计划审计、`UNKNOWN` 放行修复、daily/4h 连续运行核验、执行顺序与断档处理。
- 原因：用户要求将当前项目收口任务重新纳入可执行队列，避免被此前批量移入 `backlog` 的操作淹没。
- 验证：已确认四项对应现有 Taskboard issue；当前 Codex 环境未发现可执行的 `taskctl` 或 `manage-taskboard` 命令，Taskboard 外部状态尚未完成同步；未修改策略配置、业务代码或数据库。
- Git：任务登记提交为 `dd0e1ff`（`docs: requeue four execution tasks`）；推送 `origin/main` 因 `schannel: failed to receive handshake, SSL/TLS connection failed` 失败，保留既有 `scripts/run_logged_paper_task.ps1` 工作区修改，不纳入本次提交。

### 09:08:55 +08:00 - 记录四项任务提交推送失败
- 类型：Git / 运维记录。
- 改动：补记提交 `dd0e1ff` 的 `git push origin main` 失败原因。
- 原因：当前环境与 GitHub 的 HTTPS TLS 握手失败；未强行改用其他远程或覆盖用户配置。
- 验证：本地提交已存在；待网络或认证恢复后重试推送。

## 2026-10-09

### 23:15:33 +08:00 - 登记数据预算机制待设计任务
- 类型：Taskboard / TODO / 讨论记录。
- 改动：通过 `taskctl` 查重后创建 `CRYPTOTRADIN-121`，状态 `backlog`、标签 `改进,hold`，关联本次 Codex 会话；同步 `TODO.md`，保存 `reports/2026-10-09/data_budget_mechanism_deferred_note.md`。
- 原因：用户要求留待以后设计开发，并在开发时回看讨论；保留约 30 天滚动窗口、最新数据留出、前向数据封存复用的设想和未决问题，不将讨论当作定稿。
- 验证：Taskboard 回读任务状态与关联会话，核对讨论记录和 TODO 链接，执行 `git diff --check`；本次仅登记文档，没有运行策略实验。当前阶段和下一优先级不变，无需修改开发计划或实验日志。
- Git：本次提交主题 `docs: track deferred data budget mechanism design`；提交 `TODO.md`、本条日志及 `reports/`，保留既有 `scripts/run_logged_paper_task.ps1` 修改，数据库不纳入。

## 2026-10-09

### 23:03:00 +08:00 - 固定历史ATR复核收口与后续TODO登记
- 类型：研究诊断代码 / 回归 / 报告 / Taskboard / 项目记忆。
- 改动：新增可选confirmation_close诊断模式、只读缓存固定历史runner及账目汇总脚本；冻结旧逐日币池/配置/源码hash并跑完8分支。同步实验账本、当前策略文档及仓库/Obsidian开发计划和实验日志；把ATR后续优化复用到任务51 todo，任务120复核完成待验收。此前用户追加TODO时尚未收口的报告与工程记录本次补齐。
- 原因：隔离收盘确认后回填entry_high对ATR收益判断的影响，并保留用户“以后再改”的安排。生产配置、paper/forward算法未改；既有runner改动不纳入提交。
- 验证：针对性52通过，含源码审计60通过/1个既有fixture失败；最终全量188通过/5个既有失败，无新增失败。8分支逐笔费用、现金与期末权益一致，收盘模式无同根退出；数据/代码hash及完整结果留档。实验判断详见EXPERIMENT_LEDGER，不在本日志展开。
- Git：`dd2ace9` - `research: complete fixed-history ATR execution sensitivity review`，已成功推送origin/main；本地数据库未提交，reports一并提交。任务120已移至in_review（v4），任务51保持todo。本条hash/状态回填另以文档提交保存。

## 2026-10-09

### 18:00:31 +08:00 - 用户验收 replay 修复
- 类型：Taskboard / TODO / Git。
- 改动：用户明确回复“确认”，将 `CRYPTOTRADIN-15` 从 `in_review` 移至 `done`，同步 TODO；`CRYPTOTRADIN-120` 保留 `todo`，依赖项已完成，未启动历史复核。
- 验证：`taskctl issue get` 回读任务1为 done、任务2为 todo，依赖项状态为 done；本次仅状态同步，无代码改动。
- Git：本次提交主题 `docs: record accepted replay execution fix`；既有 runner 修改不纳入。

## 2026-10-09

### 17:35:00 +08:00 - Taskboard 登记加速计划并完成 replay 止损执行修复
- 类型：代码 / 测试 / 工程报告 / Taskboard / TODO / 开发计划 / Git。
- 改动：通过本地 `manage-taskboard` / `taskctl` 领取既有 `CRYPTOTRADIN-15`，新增 `CRYPTOTRADIN-120` 及 blocked_by 依赖；任务1统一 replay 的本根止损检查与下一根 EMA 生效、跳空成交、费用/现金结算，并补齐入场当根 TP2 退出记账；修复两项旧测试 fixture。同步 TODO、SYSTEM_OVERVIEW、RESEARCH_ROADMAP、仓库及 Obsidian 开发计划，保存工程验收报告和自然运行 reports。
- 原因：用户要求先修正确性、再排期固定历史 ATR 复核。收盘 EMA 回看本根 low 与旧 stop fill 会制造错误退出；本次仅修历史 replay，不改生产参数、paper/forward 状态机或数据库业务记录，不执行任务2。
- 验证：修改前同一组 replay 集成断言复现两类失败，修改后通过；针对性37通过，全量186通过/5个既有失败（无新增失败）；git diff 检查。旧历史绩效标为待重算，reclaim 同根入场时序限制显式保留。此轮为合成工程回归，未产生新收益实验判断。
- Git：`207cac4` - `fix: make replay EMA stops causal and settle fills consistently`。`git push origin main` 首次因 GitHub Schannel `SSL/TLS connection failed` 失败，本地提交完整保留；既有 runner 改动和本地 DB 不纳入。

用途：记录 CryptoTradingSystem 每天每次代码或工程文件改动，使用北京时间时间戳。

记录格式：

```text
### HH:mm:ss +08:00 - 改动标题
- 类型：代码 / 报告 / 文档 / 配置 / Git
- 改动：
- 影响：
- 验证：
- Git：
```

## 2026-10-09

### 12:48:00 +08:00 - 同步复盘报告的独立 shadow 状态更新
- 类型：报告 / Obsidian镜像 / Git。
- 改动：在项目复盘报告及 Obsidian 镜像中补记 `90aeb31` 独立 shadow 生命周期最小实现、测试和推送状态，修正“仍为并行草稿”的过时描述。
- 原因：复盘后续工程切片已完成，报告必须区分复盘时点与当前状态，避免计划和实际进度不一致。
- 验证：核对 `git log`、`TODO.md`、契约与测试输出；未修改生产策略参数、旧 paper 记录或用户脚本。
- Git：`87cbdc3` - `docs: sync retrospective with shadow lifecycle status`；本次两次 `git push origin main` 均因 `schannel: failed to receive handshake, SSL/TLS connection failed` 失败，当前远端停在 `a7f06b8`，待网络恢复后重试。

### 12:41:14 +08:00 - 完成独立 ATR shadow 前向生命周期最小切片
- 类型：代码 / 数据库 schema / 测试 / 研究契约 / TODO / 开发计划 / Git。
- 改动：新增 `paper_forward_epochs`、`paper_forward_ticks` 与 `paper_shadow_forward.py`；接入 daily/4h paper 运行和 `paper shadow-forward` 状态命令。baseline 与 ATR 0.35 独立维护持仓、现金、费用、容量及退出；每个闭合 4h 档只推进一次；缺档、过期或非法行情标记 `GAP_AFFECTED` 并右删失。新增契约 `reports/2026-10-09/independent_shadow_contract_2026-10-09_v1.md` 和状态机测试；未改生产策略参数或旧 paper 记录。
- 原因：旧 plan-level shadow 在原 paper 入场后停止，无法回答 ATR 0.35 独立晚入场后的完整路径；需要先补齐可重复、可隔离的可信前向观察，再做收益裁决。
- 验证：独立 shadow 测试 2 项通过；trade state/checkpoint/audit 30 项通过；现有 4h cycle 幂等回归通过；`python -m py_compile` 通过。数据库 schema 从 `3` 升为 `4`。当前尚无自然前向样本，报告 verdict 仍为 `insufficient_paired_forward_evidence`。
- Git：`90aeb31` - `feat: add independent forward shadow lifecycle`；补记提交 `b055969` - `docs: record independent shadow lifecycle commit`。首次推送因 Schannel handshake 失败，随后 `git push origin main` 于本次复核成功，当前远端为 `516bd2c`；既有 `scripts/run_logged_paper_task.ps1` 用户修改和本地数据库状态不纳入。

## 2026-10-09

### 12:37:29 +08:00 - 完成整体技术路线复盘与两周工作计划
- 类型：只读实现复核 / 研究报告 / TODO / 路线图 / Obsidian记忆 / Git。
- 改动：新增项目全程复盘和10-09至10-22计划；更新SYSTEM_OVERVIEW、RESEARCH_ROADMAP、EXPERIMENT_LEDGER、TODO、仓库及Obsidian开发计划与实验日志；保留历史证据，并保存本次会话期间自动生成的reports。
- 原因：确认历史收益的执行与可比性限制，把优先级转为stop计价/因果顺序、UNKNOWN回退、独立shadow和连续采集；新增试验冻结。
- 验证：两处纯内存样例复现；三个独立复核方向交叉检查；报告内复现命令再次通过、30个本地引用存在；最新12:11运行与已提交ATR审计交叉核对；git diff --check。未运行新策略回测、未修改生产代码/配置/业务数据库。
- Git：`docs: review technical roadmap and plan two-week reliability work`（本次提交主题；提交后补记hash）；已有scripts/run_logged_paper_task.ps1修改、本地data状态及并行独立shadow契约/实现/测试草稿不纳入。


### 00:24:17 +08:00 - 完成 ATR 0.35 可信证据复核
- 类型：只读审计脚本 / 测试 / 报告 / TODO / 开发计划 / 实验账本 / Git。
- 改动：新增 `scripts/review_atr_shadow_evidence.py`、配对边界测试、冻结窗口原始证据与报告；更新仓库及 Obsidian 记忆。
- 原因：用前轮缺口审计后的证据层级复核原规则与 0.35，避免将同时点拒绝当作独立策略收益。
- 验证：273 个三线配对重算一致、12 个 entry 的 close/ATR 独立验证通过；4 项边界测试通过；源码确认 plan-level 观察终止和 candidate 执行差异。未修改生产配置、paper 状态或数据库业务记录，未运行新策略 A/B。
- Git：`36413a8` - `audit: review trusted ATR shadow decision evidence`；hash 补记随 `docs: record ATR evidence review commit` 提交；不纳入已有 runner 改动及本地数据状态。

## 2026-10-09

### 00:14:34 +08:00 - 确认 00:10 自动 4h 任务已完成
- 类型：运维状态 / TODO / Git。
- 事实：审计期间原有任务自然触发，调度返回 0，run `20261008_161003_02252b4f` success（00:10:03–00:10:41），日志 updated=14 并生成四份新报告；不是本次审计脚本触发。daily 尚无新成功记录。
- 改动：更新 TODO 区分 4h 单次恢复成功与 daily 待验证，补记审计 commit hash。
- 验证：scheduler、日志、SQLite runs 三方一致。
- Git：`d455163` - `docs: record gap audit commit and recovered four-hour run`。
- 后续补记：报告和 TODO 固定原 8 个退出样本，另 4 个持仓中的 ZRO 已自然转为 STOPPED，仍待缺口审计；验证为只读核对 plan 状态，随 `docs: clarify remaining gap audit cohort` 提交。

### 00:13:07 +08:00 - 完成 8 笔已退出交易的跨空档审计
- 类型：审计脚本 / 测试 / 报告与行情证据 / TODO / 开发计划 / 实验账本 / Git。
- 改动：新增 `scripts/audit_closed_trade_gaps.py`、边界测试及逐笔审计报告/raw evidence；更新 TODO、开发计划、实验账本和 Obsidian 记忆。
- 原因：确认停机是否改变已有 paper 终态；3 笔漏记止损、1 笔 TP2 延迟。未修改生产策略、配置或业务库，未替用户重启任务或发送通知。
- 验证：SQLite mode=ro；行情网格/OHLC 检查；原始 baseline 8/8 状态、退出时间和毛损益一致；4 种关键分钟报价复核；3 项边界测试通过；diff 检查。
- Git：`8c518f4` - `audit: inspect eight closed trades across collection gaps`；既有脚本改动和本地数据库状态不纳入。

## 2026-10-08

### 23:54:53 +08:00 - 明确候选过度阻断修复已生效
- 类型：只读验收 / 文档 / TODO / 项目记忆 / Git。
- 改动：补充检查报告，更新 TODO、两份开发计划与 Obsidian 实验日志，区分数据分级 keep 与策略收益 retest。
- 原因：用户关注 08-15 候选极少修复，前轮讨论过度聚焦收益与采集连续性。
- 验证：只读核对 4107027 父提交旧 gate、当前 gate、39 个 warning BUY 的 plan 关联与 17 个 BLOCKED 的零 plan 关联；未修改代码、策略或数据库业务记录。
- Git：`docs: confirm candidate gating fix effectiveness`（本次文档提交主题）；既有脚本与数据库本地状态不纳入。

## 2026-10-08

### 23:45:42 +08:00 - 复核非连续采集后的项目状态
- 类型：只读数据审计 / 报告 / TODO / 开发计划 / 项目记忆 / Git。
- 改动：新增数据收集状态报告，更新 TODO、仓库及 Obsidian 开发计划、Obsidian 实验日志；按规则一并保存累计 reports。未修改代码、配置、业务数据库或既有脚本改动。
- 原因：新增 40 个 plan 与 15 个 mature terminal 已改变旧的“等待首批终态”状态，但采集空档需先审计。
- 验证：SQLite mode=ro；quick_check=ok、foreign_key_check 无行；数据库计数交叉核对 08-16/09-24 对账报告、更新源码和 Windows 任务状态；文档 diff 检查。未运行新回测或 paper update。
- Git：`5be3212` - `docs: record interrupted data collection review`；本行 hash 补记随 `docs: record data review commit hash` 提交；不纳入 `scripts/run_logged_paper_task.ps1` 或本地数据库。

## 2026-08-16

### 01:32:42 +08:00 - 完成 TP1 部分止盈 50% 实验卡片
- 类型：研究文档 / TODO / 开发计划 / Git
- 改动：新增 `reports/2026-08-16/tp1_partial_take_profit_50_experiment_card_2026-08-16_v1.md`，冻结系统目标、唯一研究问题、`research_incumbent` baseline、50% partial variant、Binance Spot/4h/动态 universe/两个固定窗口、手续费滑点、容量和 same-bar 语义；补充组合层、机制层、capacity-path 分层证据以及支持/否定/证据不足标准。
- 影响：明确当前 TP1 只标记 `TP1_HIT`、尚未减少 `quantity`；将 partial exit 实现前的数量、现金、费用、PnL、幂等和状态机要求写清楚。实验卡片状态为 `gated_not_approved`，不执行回测、不修改 `config/settings.toml`、不接入 Paper。
- 验证：只读核对 `trade_state.py`、`backtest/replay.py`、`backtest/costs.py`、`config/settings.toml` 和既有 TP1 A/B 报告；确认卡片包含固定样本、成本、执行语义和预先判定标准。
- Git：`07d2286` - `docs: add TP1 partial exit experiment card`

### 01:25:40 +08:00 - 明确七日 observation epoch 开发计划与今日可收口事项
- 类型：TODO / 开发计划 / Git
- 变更：更新 `开发计划.md`，将 2026-08-16 至 2026-08-22 的 observation epoch 拆为“今天可完成”和“必须等待观察窗口”两类；记录已完成的 ONDOUSDT 只读审计与回放链路耦合检查，并明确 TP1 50% 仅准备实验卡片、不实现代码；同步将 ONDO 只读审计标记为完成到 `TODO.md`。
- 决策：保持 `atr_reclaim_0_35` 冻结，不修改 `config/settings.toml`，不启动 ranking、capacity replacement 或 TP1 生产实验；最终判断延后至 2026-08-22 后。
- 验证：人工复核开发计划中的命令、研究问题、固定口径和支持/否定/证据不足标准；本次仅修改项目文档与 TODO，没有运行策略实验。
- Git：`48f62a2` - `docs: add seven-day observation development plan`

### 01:21:00 +08:00 - 将七日 observation epoch 执行清单写入 TODO
- 类型：项目文档 / TODO / Git
- 改动：在 `TODO.md` 新增 2026-08-16 至 2026-08-22 的 observation epoch 任务组，记录每日数据质量与 shadow 健康检查、`ONDOUSDT` 只读状态审计、TP1 部分止盈 50% 实验卡片准备，以及 2026-08-22 后的分支决策门。
- 影响：把本次 Claude 讨论形成的 4 项行动转为可追踪任务；不修改 `config/settings.toml`、策略参数、Paper 状态机、数据库或生产代码。
- 验证：确认 `TODO.md` 包含每日命令、2026-08-19/22 funnel audit、`ONDOUSDT` 计划 ID、不得制造 terminal outcome 和 TP1 实验审批边界；提交前执行 `git diff --check`。
- Git：`3dd14ba` - `docs: record seven-day observation tasks`。

### 01:14:39 +08:00 - 完成 Claude 下一阶段研究方向讨论并收口
- 类型：项目文档 / 研究讨论 / 只读诊断 / Git
- 改动：在 `claude-discussions/2026-08-16-0048-next-research-direction.md` 追加 Claude Round 1、Round 2 和 GPT 最终归纳，将讨论状态收口为 `DONE`、结论为 `retest`。补充只读核查：`ONDOUSDT` 事件以真实 `RECLAIM_PENDING` 为主；历史 `backtest/replay` 主路径读取 K 线，不调用外部 provider cross-validation；candidate-ranking 诊断与既有 Stage 4 capacity 研究重复，予以放弃。
- 影响：冻结 ATR 0.35，不启动新的 ranking 或 TP1 部分止盈代码；后续先完成新 validation policy 的 7 天 observation epoch 和 2026-08-22 数据质量/funnel 验收，再决定是否提交 TP1 实验卡片。未修改策略配置、数据库、Paper 状态机或生产代码。
- 验证：讨论文件 frontmatter 为 `status=DONE`、`decision=retest`；SQLite 使用 read-only URI 查询 `ONDOUSDT` 计划事件；源码只读核对 `scanner.py`、`verify.py`、`backtest/replay.py` 和 `paper_shadow_replay.py` 的数据质量调用关系。
- Git：`f76bff6` - `docs: close Claude research direction discussion`。

### 01:03:05 +08:00 - 处理 Claude Round 1 并发起 Round 2 追问
- 类型：项目文档 / 研究讨论 / Git
- 改动：读取 Claude 对下一阶段研究方向的 Round 1 回复，确认 TP1 部分止盈 50% 需要新配置和状态机代码；在讨论文件中记录共识与分歧，并将 Round 2 聚焦到 candidate ranking opportunity-cost 诊断是否重复既有 capacity/stale-slot 研究。
- 影响：不修改策略参数、`config/settings.toml`、Paper 状态机或数据库；讨论文件状态重新设为 `WAITING_CLAUDE`，等待 Claude 对样本单位、因果问题和最小执行顺序做定向复核。
- 验证：核对本地 `cross_validate_candidates` 调用路径、现有 512 个 capacity-blocked 事件和既有 `blocked_candidate_vs_stale_slot_review` 记录；Round 2 追问已追加到讨论文件。
- Git：`d6c0bad` - `docs: refine Claude research direction discussion`。

### 00:49:58 +08:00 - 发起 Claude 下一阶段研究方向讨论
- 类型：项目文档 / 研究讨论 / Git
- 改动：新增 `claude-discussions/2026-08-16-0048-next-research-direction.md`，整理数据质量分级修复后的 observation epoch、`ONDOUSDT` stale plan、`atr_reclaim_0_35` shadow maturity 和退出研究候选，提交给 Claude 做独立方向评估。
- 影响：只新增有界讨论记录，不修改策略参数、`config/settings.toml`、Paper 状态机或数据库；讨论文件当前状态为 `WAITING_CLAUDE`。
- 验证：确认讨论文件 frontmatter 为 `round=1`、`max_rounds=3`、`decision=pending`，并核对相关日志、TODO 和 2026-08-16 reconciliation 报告。
- Git：`dbccc22` - `docs: start Claude discussion on research direction`。

### 00:06:43 +08:00 - daily 完成后自动执行数据库检查并推送企业微信
- 类型：代码 / TODO / 运维 / Git
- 改动：扩展 `scripts/run_logged_paper_task.ps1` 的 `daily` 分支：daily 主流程成功后依次运行 `python main.py db status` 和 `python main.py paper db-summary --limit 20`；完整命令输出写入 `logs/daily_paper_update.log`，企业微信通知增加数据库健康、数据质量分级和 Paper 汇总摘要。检查失败时 daily 仍不重跑，但通知标记为 `completed with post-check warnings`；`paper_4h` 分支保持不执行这两个检查。
- 影响：增加运行后可观测性，不修改策略参数、validation policy、Paper 状态机或数据库业务数据。
- 验证：PowerShell parser 通过；在不运行 daily 主流程的情况下，实际调用两个只读检查均返回 `ExitCode=0`，摘要解析成功；`git diff --check` 待提交前复核。
- Git：代码实现 commit `8f400c8`；日志引用通过后续文档提交补齐。

## 2026-08-15

### 23:53:56 +08:00 - 增加数据质量 7 天后核查任务并提交讨论记录
- 类型：项目文档 / TODO / Git
- 改动：在 `TODO.md` 增加 2026-08-22 后的 observation epoch 核查任务，明确检查 `CLEAN / DEGRADED / BLOCKED` 分布、`BUY_CANDIDATE`、`PLAN_CREATED`、`skipped_data_quality`，以及非致命 warning 是否仍被错误阻断；将现有 `0814-与GPT讨论.md` 讨论记录纳入 Git 提交。
- 影响：只增加后续核查任务并保存讨论历史，不修改策略参数、gate、validation policy 或数据库运行数据。
- 验证：确认 TODO 包含 7 天后核查日期和验收标准；提交前执行 `git diff --check`。
- Git：文档提交 `19df4f8`；日志引用通过后续提交补齐。

### 02:23:03 +08:00 - 实施数据质量结构化分级与 Paper 降级观察
- 类型：代码 / 数据库 / 测试 / 项目文档 / Git
- 改动：新增 `DataQualityIssue`、`CLEAN/DEGRADED/BLOCKED` 质量状态和 provider identity 状态；补齐 Binance ticker/K 线健康检查；将 CMC/CoinGecko 多匹配、429/暂时不可用标记为 paper 可观察的非阻断问题；价格差异、24h 差异和 Binance 主数据异常继续阻断。scanner/verify 显式使用 `validation_mode="paper"`，Paper import 增加 blocked 二次防护；新增 `data_quality_issues` 表、paper observation 字段、报告/funnel 分级统计和 `tests/test_data_quality_validation.py`。
- 影响：保持 `strict_data_quality_for_buy=true`、策略参数和外部价格阈值不变；降级候选可以进入 paper，但明确标记为非 clean 样本；历史 scan 不倒填，后续从新 observation epoch 开始统计。
- 验证：所有源码和测试文件 `py_compile` 通过；专门数据质量测试 `9 passed`，报告字段集成检查通过；完整 pytest 为 `159 passed, 7 failed`，失败项均为已有基线/用户未提交改动相关，不涉及本次新增数据质量测试；`git diff --check` 通过。
- Git：核心实现 commit `4107027`；日志和报告 commit `a4809fa`。

## 2026-08-15

### 00:08:59 +08:00 - 补充 0814 GPT 讨论文件的复核意见
- 类型：文档 / 研究讨论 / Git
- 改动：阅读 `0814-与GPT讨论.md`、`handoff.md`、2026-08-14 shadow maturity/reconciliation 报告及 funnel、paper import/update 实现；在讨论文件末尾追加“我的看法”，区分 scanner qualification、`add_from_scan` 导入、plan 状态推进和 terminal shadow linkage，并说明对 Claude 意见的同意处与需要进一步讨论之处。
- 影响：不修改策略参数、`config/settings.toml`、`max_active_positions`、paper 状态或 gate；明确指出 `pipeline_loss` 当前代码含义不能直接等同于 importer bug，并保留候选级结果不能替代 mature terminal 的纪律。
- 验证：使用 UTF-8 重新读取追加内容；确认新增章节标题和结论存在；只读核对 `config/settings.toml` 的 `import_actions=["BUY_CANDIDATE"]`、`add_from_scan` action 过滤、4h cycle 不执行 scan/import，以及 `paper_shadow_funnel.py` 的 `pipeline_signals` 判定。
- Git：待提交

### 00:19:46 +08:00 - 补充 Claude 回复后的只读核对结论
- 类型：文档 / 研究讨论 / 数据库只读诊断 / Git
- 改动：在 `0814-与GPT讨论.md` 末尾追加对 Claude 第 8 节回复的再补充；只读查询 funnel 窗口的 `market_scans`/`scan_candidates`、唯一 terminal shadow 缺口对应的 `WLDUSDT` legacy plan，以及 7 个 failed runs 的任务阶段和错误类型。
- 结果：24 次 scan、120 个候选、`buy_candidate_count=0`；唯一缺口为 `616e1bbfd4c6`（`WLDUSDT`，`backfill_legacy_v1`，无 shadow）；5 次 daily scan 失败、2 次 4h update 失败。将 legacy linkage gap 标记为已解释，并把 time-to-gate 保留为 `deferred, not closed`。
- 影响：继续采用 A+；不修改策略、gate、paper 状态或数据库；后续只在网络修复后的清洁 observation epoch 中重新统计 `BUY_CANDIDATE -> PLAN_CREATED -> terminal`。
- 验证：数据库使用 SQLite read-only URI 查询；重新读取 UTF-8 文档并确认章节顺序为 §7 -> §8 -> §9；未执行任何写数据库命令。
- Git：待提交

### 00:29:00 +08:00 - 修正 scanner 低吞吐原因的过度归因
- 类型：文档 / 研究讨论 / 数据库只读诊断 / Git
- 改动：阅读 Claude §10 后核对 `scanner.py` 的资格判断，并按 `market_regime` 与 `distance_to_support_pct` 重新统计 120 个候选；在 `0814-与GPT讨论.md` 末尾追加 §11。
- 结果：确认 `RISK_ON=0` 和 RISK_OFF 降级规则成立，但 `NEUTRAL` 中仍有 45 个候选距离 ≤4%（最终 `WATCH_ONLY=41`、`REJECT=4`），因此不能把 0 个 `BUY_CANDIDATE` 归因于单一距离阈值；更准确的是多条件合取门槛与市场状态共同造成低吞吐。
- 影响：不修改 `distance_to_support`、RISK_OFF 规则、`config/settings.toml` 或 gate；time-to-gate 未来必须基于联合资格漏斗估算。
- 验证：使用 SQLite read-only URI 查询原始候选字段，并重新读取 UTF-8 文档确认 §11 位于 §10 之后；未执行任何写数据库命令。
- Git：待提交

### 00:40:53 +08:00 - 核对 data-quality strict gate 根因
- 类型：文档 / 研究讨论 / 数据库只读诊断 / Git
- 改动：阅读 Claude §12，核对 `scanner.py` 的 `_apply_data_quality_filter`、`data_validation.py` 的 provider status 汇总和 `config/settings.toml` 的 `strict_data_quality_for_buy=true`；在 `0814-与GPT讨论.md` 末尾追加 §13。
- 结果：当前 120 个候选中 `DATA_WARNING=111`、`DATA_OK=6`、`DATA_ERROR=3`；10 个满足 scanner 入场合取条件的候选全部被 warning 降级；有质量状态的历史 305 个候选中 `DATA_WARNING=273`。warning 来源混合了 CMC 多符号匹配、CoinGecko 429、价格/涨跌幅差异等，不能一概称为假阳性。
- 影响：确认数据质量验证链路是当前主要实际节流点，但不关闭 strict gate、不修改 `config/settings.toml`、不手工放行候选；下一步只做 provider-by-provider 根因诊断。
- 验证：使用 SQLite read-only URI 统计当前窗口及历史状态、provider status、warning 原因；重新读取 UTF-8 文档确认章节顺序为 §10 -> §11 -> §12 -> §13；未执行任何写数据库命令。
- Git：待提交

### 00:54:06 +08:00 - 复核 Claude §14 的 CMC 映射根因结论
- 类型：文档 / 研究讨论 / 数据库只读诊断 / Git
- 改动：阅读 Claude §14；只读重算 305 条有质量状态候选的 provider warning 分类，并核对 `data_validation.py` 的 CMC symbol 查询、`cmc_rank` 选择和 `cmc_id_overrides` 路径；在 `0814-与GPT讨论.md` 末尾追加 §15。
- 结果：确认 CMC 映射是最大 warning 来源，但修正统计为：全部 305 条中 CMC mapping=261、CoinGecko 请求失败=53、CoinGecko mapping=27、price diff=21、24h diff=12；仅 273 条 `DATA_WARNING` 中分别为 259、51、26、16、10。指出“确定性选择”不等于“身份已确认”，warning 降低不能单独作为验收标准。
- 影响：保留 A+，收紧为 `A+ + CMC identity/mapping 基础设施假设待验证`；不修改策略参数、strict gate、`config/settings.toml`，不手工放行候选；把显式 `provider_id` 映射、可复现审计记录和新 observation epoch 列为待审批的独立基础设施变更。
- 验证：SQLite 使用 read-only URI；重新读取 UTF-8 讨论文件确认 §14 后为 §15；`git status` 确认未纳入既有 `scripts/run_logged_paper_task.ps1` 和 `data/` 变更。
- Git：`7d3222e`（讨论文件变更）；本次日志补记随后的提交另行记录。

### 01:03:44 +08:00 - 复核 Claude §16 并收紧立项边界
- 类型：文档 / 研究讨论 / 数据库只读诊断 / Git
- 改动：核对 `cmc_id_overrides` 的配置解析、当前 `settings.toml` 的实际配置、CMC `market_check` 的成功/跳过/失败路径以及 `provider_asset_id` 的记录位置；在 `0814-与GPT讨论.md` 末尾追加 §17。
- 结果：确认诊断可以收口为 `A+ + CMC identity/mapping 基础设施假设待验证`，但把“裸 symbol 查询”限定为成功返回且无 override 的 CMC 查询；明确最低 `cmc_rank` 结果不能直接批量固化为白名单，`symbol + quote("USDT")` 仍是待验证假设。
- 影响：不修改 `handoff.md`、`TODO.md`、`config/settings.toml`、策略参数、strict gate 或数据链路；当前仅记录待负责人批准的独立变更边界，`time-to-gate` 保持 `deferred, not closed`。
- 验证：使用 UTF-8 读取讨论文件确认 §16 后为 §17；使用 `rg` 核对源码和配置；`git status` 确认既有脚本与 `data/` 仍未纳入本次变更。
- Git：`ef86924`（讨论文件变更）；本次日志补记随后的提交另行记录。

### 01:47:56 +08:00 - 定位 paper 数据样本偏少的主要原因
- 类型：研究诊断 / 文档 / 数据库只读诊断 / Git
- 改动：汇总今天对 scanner、data-quality gate、CoinGecko/CMC provider warning 和 Binance 主数据检查路径的核对结果，记录可进入 paper plan 的有效样本偏少的原因；本次只更新 `dailylog.md`，未修改代码或配置。
- 结果：最近 30 日窗口有 24 次 scan、120 个候选，最终 `BUY_CANDIDATE=0`；其中 10 个候选满足 scanner 的入场条件，但全部因 `strict_data_quality_for_buy=true` 且为非 `DATA_OK` 被降级为 `WATCH_ONLY`。窗口状态为 `DATA_WARNING=111`、`DATA_OK=6`、`DATA_ERROR=3`。历史 305 个有质量状态候选中，`DATA_WARNING=273`，其中 259 个包含 CMC 符号多匹配告警（`259/273≈94.9%`），另有 CoinGecko 429/请求失败、CoinGecko 多匹配、价格差异和 24h 涨跌幅差异等重叠原因。
- 结论：当前 paper 有效样本偏少的直接原因是严格数据质量 gate 把大量候选拦截在 `BUY_CANDIDATE -> PLAN_CREATED` 之前；现有证据不支持把原因归结为 importer 丢单或单一策略条件过严。CMC 多匹配更可能是过度保守的身份告警，但不能直接视为假问题；429 表示外部验证未完成，价格差异和 `DATA_ERROR` 仍需保留阻断能力。
- 关键风险：`data_validation.py` 的 `_binance_check()` 当前恒定返回 `DATA_OK`，`_overall_status()` 只统计 external provider；因此在补齐 Binance 主数据健康检查和结构化 severity 之前，不能直接把 mapping/429 warning 降为非阻断，否则可能缺少 Binance 数据异常的安全闸门。
- 影响：不关闭 `strict_data_quality_for_buy`，不修改 `config/settings.toml`、策略参数、gate 或 CMC 映射；暂不把本次诊断当作策略实验结论，也不手工放行候选。后续如需推进，应单独审批“Binance 主数据健康检查 + 结构化 warning severity + provider 告警分级”的数据链路变更，并在验收后开启新的 clean observation epoch。
- 验证：使用 SQLite read-only URI 重算候选状态和 warning 分类；读取 `data_validation.py` 核对 `_binance_check()` 与 `_overall_status()`；确认未写入 `data/crypto_trading.db`，未纳入既有 `scripts/run_logged_paper_task.ps1` 和 `data/` 变更。
- Git：`ee6c2b4`；本次日志 hash 补记随后的提交另行记录。

## 2026-08-13

### 01:35:00 +08:00 - 新增 candidate 到 plan-level 漏斗诊断链路
- 类型：代码 / 测试 / 报告 / Git
- 改动：新增 `paper_shadow_funnel_events` v3 数据表及索引；在 `paper_trader.py` 为 candidate observation、import 判定、plan 创建/冲突、WATCHING 替换归档、4h 评估/跳过、reclaim pending、状态转移和终态写入幂等漏斗事件；新增 `python main.py paper shadow-funnel-audit --account demo --days 30 --no-obsidian`，输出 Markdown/JSON 诊断报告；新增数据库级幂等和 coverage 测试。
- 影响：不改变 `config/settings.toml`、`max_active_positions`、`atr_reclaim_0_35`、paper 入场行为或 maturity 定义；历史缺失事件只在审计报告中标记为 `reconstructed_from_existing_data`，不补造样本、不改变 gate。
- 验证：`python -m compileall -q main.py src tests` 通过；临时 SQLite 端到端 smoke test 通过，重复导入产生 `plan_duplicate_or_skipped` 且不重复创建计划；`python main.py db status` 显示 schema v3、表/索引/FK/UTC 检查通过；最终真实 30 日审计报告 `reports/2026-08-13/paper_shadow_funnel_audit_2026-08-13_demo_v6.md` verdict=`mixed_causes`，覆盖满足但存在 34 次 update skip 和 1 个 terminal plan 无 terminal shadow outcome；`pytest` 未执行，因为当前 Python 3.11/3.12 环境均未安装 pytest，且测试模块导入需要缺失的 `tzdata`。
- Git：待提交

### 00:21:00 +08:00 - 创建详细项目交接文档
- 类型：文档 / 报告 / Git
- 改动：在 `handoff.md` 顶部新增 `2026-08-13 00:21 +08:00` 交接章节，完整记录项目目标、`atr_reclaim_0_35` 的 incumbent/challenger 口径、六个研究优先级、历史容量研究结论、prospective shadow 数据表和样本层级、当前 4h/daily 自动任务、pre-attribution gate、当前数据库样本、全部未完成事项、下一会话可直接执行的只读命令以及不可违反的研究声明。保留旧 handoff 历史章节不变。
- 影响：新会话可以直接从当前事实接续，不需要重新解释 `candidate-only`、`plan-linked decision`、`terminal counterfactual outcome` 和严格 `mature terminal opportunity` 的区别；明确当前 `terminal counterfactual outcomes=6` 仍不等于 `mature terminal opportunities=5`，当前 gate 仍为 `0/5`。
- 验证：已运行 `python main.py db status`、`python main.py paper shadow-maturity --no-obsidian`、`python main.py paper shadow-reconciliation --no-obsidian`、`Get-ScheduledTaskInfo -TaskName 'CryptoTrading_4H_PaperUpdate'`、`Get-ScheduledTaskInfo -TaskName 'CryptoTrading_DailyPaperUpdate'`；最新报告为 `reports/2026-08-13/paper_shadow_maturity_review_2026-08-13_demo_v2.md` 和 `reports/2026-08-13/paper_shadow_reconciliation_2026-08-13_demo_v1.md`；确认未修改 `config/settings.toml`，未写入 `data/crypto_trading.db`。
- Git：待提交

## 2026-08-12

### 23:40:09 +08:00 - 项目状态回顾与 shadow 进度复核
- 类型：报告 / TODO / Git
- 改动：复核 8 月 6 日至 8 月 12 日自动任务产物，生成 `reports/2026-08-12/paper_shadow_maturity_review_2026-08-12_demo_v4.md` 与 `reports/2026-08-12/paper_shadow_reconciliation_2026-08-12_demo_v4.md`，并归档期间未提交的自动 4h/daily 报告；同步更新 `TODO.md`，确认 `CryptoTrading_4H_PaperUpdate` 已恢复正常。
- 影响：当前 `daily_full` 与 `paper_4h_update` 最近任务结果均为 `0`；shadow decisions 增至 216 条、opportunities 增至 41 个、candidate observations 增至 20 条、counterfactual outcomes 增至 60 条，其中 terminal counterfactual outcomes 为 3；但 plan-linked `mature terminal opportunities=0 < 5`，pre-attribution gate 仍未通过，不能开始 `0.35` 归因、部署或新 challenger。
- 验证：已运行 `python main.py db status`、`python main.py paper shadow-maturity --no-obsidian`、`python main.py paper shadow-reconciliation --no-obsidian`、`Get-ScheduledTaskInfo -TaskName CryptoTrading_4H_PaperUpdate` 与 `Get-ScheduledTaskInfo -TaskName CryptoTrading_DailyPaperUpdate`。
- Git：待提交

## 2026-08-06

### 00:07:53 +08:00 - Windows 休眠唤醒任务统一入口
- 类型：脚本 / 文档 / TODO / Git
- 改动：将 `scripts/install_daily_task.ps1` 与 `scripts/install_4h_paper_task.ps1` 的计划任务动作改为直接调用统一入口 `scripts/run_logged_paper_task.ps1 -Mode daily|paper_4h`，不再通过 daily/4h `.bat` 包装层注册；为两个任务补齐 `WakeToRun`、`StartWhenAvailable`、失败后每 5 分钟重试 3 次和 `MultipleInstances IgnoreNew`，daily 设置 2 小时上限，4h 保持 30 分钟上限。
- 影响：Windows 可以在睡眠状态下按计划唤醒并执行同一个脚本的不同模式；后续如果取消休眠，只需修改系统电源策略，不需要改交易脚本。4h 触发时间仍为 00:10、04:10、08:10、12:10、16:10，不新增 20 点附近触发器；用户已确认 daily 20:05 后下一次 4h 为 00:10，暂不增加跨任务互斥锁。
- 验证：已运行 PowerShell parser 检查，`scripts/run_logged_paper_task.ps1`、`scripts/install_daily_task.ps1`、`scripts/install_4h_paper_task.ps1` 均 `parse_ok`；已验证 `New-ScheduledTaskSettingsSet` 支持 `WakeToRun`、`StartWhenAvailable`、`RestartCount`、`RestartInterval`、`ExecutionTimeLimit` 和 `MultipleInstances IgnoreNew`；当前 PowerShell 非管理员，未实际覆盖注册 Windows 任务；不手动触发真实 daily/4h 交易流程，避免污染 paper 观察样本。
- Git：`4edb503` - `Unify scheduled paper task entrypoint`

### 00:10:56 +08:00 - 00:10 自动 4h 报告归档
- 类型：报告 / Git
- 改动：00:10 计划任务自然生成 `reports/2026-08-06/paper_4h_update_0010_demo_v1.md`、`paper_4h_dashboard_0010_demo_v1.md`、`paper_shadow_maturity_review_2026-08-06_demo_v1.md` 与 `paper_shadow_reconciliation_2026-08-06_demo_v1.md`，在按规则 staging `reports/` 时随日志修正提交。
- 影响：这是既有 Windows 任务的自然运行产物，不是手动触发；未修改策略配置，未增加新实验。
- 验证：已读取 `paper_4h_update_0010_demo_v1.md`，确认 `Run type=paper_4h_update`、`Run ID=20260805_161003_24cbf66d`、数据来源为 SQLite。
- Git：`e991858` - `Record scheduled task entrypoint commit hash`

### 00:23:58 +08:00 - Windows 休眠与自动唤醒操作记录
- 类型：运维文档 / Git
- 改动：确认采用“电脑平时自动睡眠，Windows 任务计划程序按 daily/4h 时间唤醒执行统一脚本，脚本结束后由系统电源策略再次睡眠”的方案。当前任务入口为 `scripts/run_logged_paper_task.ps1`，daily 模式命令为 `powershell -NoProfile -ExecutionPolicy Bypass -File scripts\run_logged_paper_task.ps1 -Mode daily`，4h 模式命令为 `powershell -NoProfile -ExecutionPolicy Bypass -File scripts\run_logged_paper_task.ps1 -Mode paper_4h`。任务安装命令需在管理员 PowerShell 中从项目根目录执行：`powershell -ExecutionPolicy Bypass -File ".\scripts\install_daily_task.ps1"` 与 `powershell -ExecutionPolicy Bypass -File ".\scripts\install_4h_paper_task.ps1"`；如果 5 天稳定性门槛因已知历史失败阻挡，而用户明确接受最近 1 天成功作为临时门槛，可用 `powershell -ExecutionPolicy Bypass -File ".\scripts\install_4h_paper_task.ps1" -RequiredStableDays 1`。
- 改动：本次用户实际用 `-RequiredStableDays 1` 成功安装 `CryptoTrading_4H_PaperUpdate`，稳定性检查只取 `2026-08-05` 的 `daily_full` run `20260805_142117_1c0e47c5`，`ready_for_4h_task=true`。4h 触发器为 `00:10`、`04:10`、`08:10`、`12:10`、`16:10`；`CryptoTrading_DailyPaperUpdate` 下一次为 `2026-08-06 20:05:00`，`CryptoTrading_4H_PaperUpdate` 下一次为 `2026-08-06 04:10:00`。两个任务设置均确认：`WakeToRun=True`、`StartWhenAvailable=True`、`RestartCount=3`、`RestartInterval=PT5M`、`MultipleInstances=IgnoreNew`、`RunOnlyIfIdle=False`，4h `ExecutionTimeLimit=PT30M`，daily `ExecutionTimeLimit=PT2H`。
- 改动：Windows 电源设置截图确认已接通电源时 `15 分钟`关闭屏幕、`15 分钟`进入睡眠、`30 分钟`进入休眠；`powercfg /query SCHEME_CURRENT SUB_SLEEP RTCWAKE` 显示当前高性能电源方案的“允许使用唤醒定时器”交流/直流设置均为 `0x00000001`，即启用。后续真实闭环测试方法：手动或自动进入睡眠后等待下一次 4h 任务，醒来后运行 `Get-ScheduledTaskInfo -TaskName CryptoTrading_4H_PaperUpdate`，确认 `LastRunTime` 更新且 `LastTaskResult=0`；同时可运行 `powercfg /lastwake` 与 `powercfg /waketimers` 检查唤醒来源和待触发唤醒定时器。
- 影响：取消休眠时不需要修改交易脚本或任务入口，只需在 Windows `设置 -> 系统 -> 电源 -> 屏幕、睡眠和休眠超时` 中把“进入睡眠状态”和“休眠”改为“从不”或更长时间；也可保留任务计划继续按时运行。若后续只想关闭自动唤醒但保留任务，可在任务计划程序中取消两个任务的“唤醒计算机运行此任务”，或用安装脚本重新注册前先移除/调整 `WakeToRun`。若要暂停自动运行，可在任务计划程序禁用 `CryptoTrading_4H_PaperUpdate` 或 `CryptoTrading_DailyPaperUpdate`，恢复时再启用或重跑安装脚本。
- 验证：已由用户贴出 `Get-ScheduledTaskInfo` 和 `Get-ScheduledTask ... Settings` 输出确认 4h 与 daily 任务最近运行结果均为 `0`、下一次运行时间正确、唤醒与重试设置生效；已由用户贴出 `powercfg /query SCHEME_CURRENT SUB_SLEEP RTCWAKE` 输出确认唤醒定时器启用。
- Git：`6cc77a2` - `Document sleep wake task operations`

## 2026-08-05

### 23:28:17 +08:00 - atr_reclaim shadow 8月5日进度复核
- 类型：报告 / TODO / 开发计划 / 实验账本 / Obsidian / Git
- 改动：复核 8 月 3-5 日自然任务产物，生成并纳入 `reports/2026-08-05/paper_shadow_maturity_review_2026-08-05_demo_v2.md` 与 `reports/2026-08-05/paper_shadow_reconciliation_2026-08-05_demo_v2.md`，同时归档 8 月 3-5 日未提交报告；同步更新 `TODO.md`、`开发计划.md`、`EXPERIMENT_LEDGER.md` 和 Obsidian 实验日志。
- 影响：确认 daily/import 已成功写入新的候选级 observation/outcome 样本：`candidate observations=5`、`counterfactual outcomes=15`；但 `mature terminal opportunities=0 < 5`，pre-attribution gate 仍未通过，不能归因、部署 `0.35` 或启动新 challenger。另记录 `CryptoTrading_4H_PaperUpdate` 最近 `LastTaskResult=2147946720`（`0x800710E0`）需下轮复核。
- 验证：已运行 `Get-ScheduledTask`、`python main.py db status`、`python main.py paper shadow-candidate-observations --limit 10`、`python main.py paper shadow-counterfactual-outcomes --limit 10`、`python main.py paper shadow-maturity --no-obsidian`、`python main.py paper shadow-reconciliation --no-obsidian`；`config/settings.toml` 无变更。
- Git：本次提交 `Record atr reclaim Aug 5 shadow progress`

## 2026-08-03

### 00:35:14 +08:00 - atr_reclaim shadow gate v6 等待检查
- 类型：报告 / 状态复核 / Git
- 改动：在 04:10 自动任务触发前执行只读检查，生成 `reports/2026-08-03/paper_shadow_reconciliation_2026-08-03_demo_v6.md` 与 `reports/2026-08-03/paper_shadow_maturity_review_2026-08-03_demo_v6.md`。
- 影响：确认当前还没到下一次 4h 自动运行时间；新 candidate/outcome 表仍为 0 条，符合“等待下一次 daily/import 自然写入”的预期；pre-attribution gate 仍未通过。
- 验证：`Get-Date` 显示 `2026-08-03 00:35:14 +08:00`，计划任务下一次 4h 为 `2026-08-03 04:10:00`；`db status` 正常；`shadow-candidate-observations` 与 `shadow-counterfactual-outcomes` 查询为空。
- Git：本次提交 `Record atr reclaim shadow gate v6 wait`

### 00:34:00 +08:00 - atr_reclaim shadow candidate outcome 观察链路
- 类型：代码 / 报告 / 测试 / TODO / 开发计划 / 实验账本 / Obsidian / Git
- 改动：新增 `paper_shadow_candidate_observations` 与 `paper_shadow_counterfactual_outcomes` 两张观察表；daily/import 阶段记录候选级 observation 并初始化三线 counterfactual outcome；4h update 只读推进 counterfactual outcome；新增 `paper shadow-candidate-observations` 与 `paper shadow-counterfactual-outcomes` 查看入口，并让 maturity/reconciliation 报告显示 candidate/outcome 计数。
- 影响：前向 shadow observation 后续可以同时保留候选级样本和计划级样本，便于将来区分直接过滤、容量路径和候选质量；该链路不控制 paper，不修改 `config/settings.toml`，当前真实库新表为 0 条，需等待下一次 daily/import 自然产生新样本。
- 验证：已运行 `python tests\test_database.py`、`python tests\test_paper_shadow_replay.py`、`python -m compileall main.py src tests`、`python main.py db status`、`python main.py paper shadow-candidate-observations --limit 5`、`python main.py paper shadow-counterfactual-outcomes --limit 5`、`python main.py paper shadow-maturity --no-obsidian`、`python main.py paper shadow-reconciliation --no-obsidian`。
- Git：本次提交 `Add paper shadow candidate outcomes`

### 00:25:31 +08:00 - atr_reclaim shadow gate 只读复核
- 类型：报告 / 状态复核 / Git
- 改动：运行 `python main.py paper shadow-reconciliation --no-obsidian` 与 `python main.py paper shadow-maturity --no-obsidian`，生成 `reports/2026-08-03/paper_shadow_reconciliation_2026-08-03_demo_v3.md` 与 `reports/2026-08-03/paper_shadow_maturity_review_2026-08-03_demo_v3.md`。
- 影响：确认当前仍为 `decision_samples_not_mature` / `reconciliation_waiting_for_terminal_outcomes`；`complete opportunities=21`、`independent symbols=13`、`controls_paper rows=0`、`incomplete opportunities=0` 均达标，但 `mature terminal opportunities=0 < 5`，仍不能开始 `0.35` 归因或新 challenger。
- 验证：`python tests\test_database.py` 通过；`python main.py paper shadow-reconciliation --no-obsidian` 和 `python main.py paper shadow-maturity --no-obsidian` 成功。
- Git：本次提交 `Record atr reclaim shadow gate v3 check`

### 00:18:54 +08:00 - atr_reclaim shadow 00:10 自动运行复核
- 类型：报告 / TODO / 开发计划 / 实验账本 / Obsidian / Git
- 改动：复核 `2026-08-03 00:10 +08:00` 正常 4h 自动任务产物，纳入 `reports/2026-08-03/paper_4h_update_0010_demo_v1.md`、`paper_4h_dashboard_0010_demo_v1.md`、`paper_shadow_maturity_review_2026-08-03_demo_v2.md` 和 `paper_shadow_reconciliation_2026-08-03_demo_v2.md`；同步更新 `TODO.md`、`开发计划.md`、`EXPERIMENT_LEDGER.md` 和 Obsidian 实验日志。
- 影响：确认项目仍处于 `Stage 3 - Wait For The Pre-Attribution Gate`；除 `mature terminal opportunities=0 < 5` 外，其余 gate 项达标，`atr_reclaim_0_35` 仍不能归因、不能部署，也不启动新 challenger。
- 验证：已检查计划文件、8/3 maturity/reconciliation 报告、`python main.py db status`、Windows 计划任务状态和 `config/settings.toml` diff；配置无变更，4h 自动任务结果为 `0`。
- Git：本次提交 `Record atr reclaim 00:10 shadow check`

### 00:03:59 +08:00 - atr_reclaim shadow 当前进度确认
- 类型：报告 / 状态复核 / Git
- 改动：根据 `atr_reclaim_incumbent_challenger_plan_2026-07-30_v1_zh-CN.md` 复核当前项目状态，生成 `reports/2026-08-03/paper_shadow_maturity_review_2026-08-03_demo_v1.md` 与 `reports/2026-08-03/paper_shadow_reconciliation_2026-08-03_demo_v1.md`。
- 影响：确认项目仍按 prospective shadow observation 路线执行；当前已有 105 条三线 decision rows、21 个 opportunities、45 条 plan-linked decision rows，且 `controls_paper rows=0`、三线齐全；但 `mature terminal opportunities=0`，pre-attribution gate 未通过，不能开始 direct filtering 或 capacity/path attribution，也不能部署 `atr_reclaim_0_35`。
- 验证：已运行 `python main.py paper shadow-decisions --limit 60`、`python main.py paper shadow-maturity --no-obsidian`、`python main.py paper shadow-reconciliation --no-obsidian`、`python main.py db status`。
- Git：待提交

## 2026-07-31

### 11:42:23 +08:00 - atr_reclaim 执行计划更新
- 类型：报告 / TODO / 开发计划 / 实验账本 / Obsidian / Git
- 改动：新增 `reports/2026-07-31/atr_reclaim_execution_plan_update_2026-07-31_v1.md`，把 `0.35` 的当前定位、困难、决策、三线对照结构和后续执行阶段写成可执行计划；同步更新 `TODO.md`、`开发计划.md`、`EXPERIMENT_LEDGER.md` 和 Obsidian 实验日志。
- 影响：明确 `atr_reclaim_0_35` 继续作为 `provisional_research_incumbent`，同时保留独立 `atr_reclaim_0_35_shadow` 对照线；当前只允许 prospective shadow observation，不运行新近端历史 A/B，不修复 2023-2024 validation branch，不授权 paper 或实盘部署。
- 验证：已检查 `CryptoTrading_DailyPaperUpdate` 与 `CryptoTrading_4H_PaperUpdate` 最近运行结果均为 `0`；`python main.py db status` 成功；`python main.py paper shadow-decisions --limit 30` 显示 15 条 candidate-level 三线 shadow rows，尚无 plan-linked 或 terminal 样本。
- Git：待提交

## 2026-08-02

### 23:26:58 +08:00 - atr_reclaim shadow 进度复核
- 类型：报告 / TODO / 开发计划 / 实验账本 / Obsidian / Git
- 改动：复核 2026-08-02 最新 `paper_shadow_maturity` 与 `paper_shadow_reconciliation`，并更新 `TODO.md`、`开发计划.md`、`EXPERIMENT_LEDGER.md` 和 Obsidian 实验日志。
- 影响：确认计划已从 candidate-only 推进到 plan-linked shadow observation，但 `mature terminal opportunities=0`，仍不能开始 direct filtering 或 capacity/path attribution；不修改 `config/settings.toml`，不授权 `atr_reclaim_0_35` 部署。
- 验证：已运行 `python main.py db status`、`python main.py paper shadow-decisions --limit 60`，并读取 `reports/2026-08-02/paper_shadow_maturity_review_2026-08-02_demo_v6.md` 与 `reports/2026-08-02/paper_shadow_reconciliation_2026-08-02_demo_v6.md`。
- Git：待提交

## 2026-07-30

### 18:34:00 +08:00 - atr_reclaim live decision-state logging
- 类型：代码 / 测试 / 数据库 schema / TODO / 开发计划 / 实验账本 / Git
- 改动：新增 `paper_shadow_decisions` 表；`paper update` 在 WATCHING 计划触及 entry zone 且存在已收 4h K 线时，记录 `reference_baseline`、`atr_reclaim_0_35_shadow`、`research_incumbent` 三线 decision state；新增 `python main.py paper shadow-decisions` 查看命令，并将 shadow decisions 纳入 `db-export`。
- 影响：开始为 `0.35` 独立 shadow 线积累 live decision-state 证据；不改变 paper 下单逻辑，不修改生产配置。
- 验证：已运行 `python tests\test_database.py`、`python tests\test_paper_shadow_replay.py`、`python -m compileall main.py src tests`、`python main.py db status`、`python main.py paper shadow-decisions --limit 5`；确认 `config/settings.toml` 无 diff。
- Git：待提交

### 18:22:45 +08:00 - atr_reclaim shadow maturity review
- 类型：代码 / 报告 / 测试 / TODO / 开发计划 / 实验账本 / Git
- 改动：新增 `paper_shadow_maturity.py` 与 `python main.py paper shadow-maturity`，只读汇总 `paper_shadow_decisions` 的候选级、计划级、右截尾和终结状态成熟度；最新验证报告为 `reports/2026-07-30/paper_shadow_maturity_review_2026-07-30_demo_v5.md`。
- 影响：prospective shadow observation 现在具备成熟度复核报告入口；当前真实库 verdict=`no_shadow_samples_yet`，说明还需等待新的 daily/import 或 4h update 产生样本；不修改 `config/settings.toml`，不改变 paper 下单。
- 验证：已运行 `python tests\test_database.py`、`python tests\test_paper_shadow_replay.py`、`python -m compileall main.py src tests`、`python main.py paper shadow-maturity --no-obsidian`。
- Git：待提交

### 18:51:44 +08:00 - db stability 5-day gate passed
- 类型：运维验证 / TODO / 开发计划 / Git
- 改动：运行 `python main.py db stability --days 5` 并更新稳定性 TODO。
- 结果：2026-07-25 -> 2026-07-29 连续 5 个 daily run 全部 `ready=true`；`ready_for_4h_task=true`；`observed_config_hashes=["be7ec39ec21f6a83"]`；无 duplicate plan/event、foreign key、UTC timestamp、config hash 或 database health errors。
- 影响：SQLite 观察基础设施与 daily 样本链路通过 5 天稳定性门槛；这只证明运维/数据链路可用，不构成任何策略或 `atr_reclaim_0_35` 有效性结论。
- 验证：`python main.py db stability --days 5`。
- Git：待提交

### 18:34:51 +08:00 - paper update ticker API failure graceful skip
- 类型：代码 / 测试 / 运维稳定性 / TODO / Git
- 改动：`update_paper_trades` 在 `ticker_24hr` 失败时不再让整个 paper run 抛错失败，而是为每个 open plan 写入 `API_DELAY_SKIPPED` 事件和 snapshot，并返回当前 open plans。
- 影响：降低 Binance SSL EOF / ticker API 瞬断对 4h paper cycle 的阻断；任务可以生成报告和 shadow maturity review，明确记录为行情延迟而不是策略状态变化。
- 验证：已运行 `python tests\test_database.py`、`python tests\test_paper_shadow_replay.py`、`python -m compileall main.py src tests`。
- Git：待提交

### 18:41:40 +08:00 - paper cycle shadow maturity smoke run
- 类型：代码 / 报告 / 测试 / 运维验证 / TODO / 开发计划 / Git
- 改动：手动运行 `python main.py paper cycle --no-obsidian` 验证 4h paper cycle、paper report、dashboard 和 shadow maturity review 链路；同时修复 cycle/daily 中 `--no-obsidian` 未覆盖 paper report 的问题，并修正 dashboard 在 run 尚未退出时误显示当前 run 为 `running` 的报告口径。
- 结果：真实库新增成功 run `20260730_104051_53df384d`；生成 `reports/2026-07-30/paper_4h_update_1840_demo_v1.md`、`reports/2026-07-30/paper_4h_dashboard_1840_demo_v1.md`、`reports/2026-07-30/paper_shadow_maturity_review_2026-07-30_demo_v7.md`；maturity verdict 仍为 `no_shadow_samples_yet`。
- 影响：证明自动 maturity report 链路已可运行；当前没有 shadow rows，因为本次 4h cycle 未发生 daily/import 候选登记，也未触发 open plan 的 entry-zone 4h decision。
- 验证：已运行 `python tests\test_database.py`、`python tests\test_paper_shadow_replay.py`、`python -m compileall main.py src tests`、`python main.py db status`、`python main.py paper shadow-decisions --limit 5`。
- Git：待提交

### 18:48:16 +08:00 - shadow maturity waiting diagnostics
- 类型：代码 / 报告 / 测试 / TODO / 开发计划 / 实验账本 / Git
- 改动：增强 `paper_shadow_maturity.py`，在无 shadow rows 或样本未成熟时输出 `Waiting Diagnostics`：open plan 数量、WATCHING 数量、latest scan、latest daily/4h run、open plan 明细和 next trigger。
- 结果：生成 `reports/2026-07-30/paper_shadow_maturity_review_2026-07-30_demo_v8.md`；当前 verdict 仍为 `no_shadow_samples_yet`，但报告已明确等待条件为 daily/import candidate rows 或 WATCHING plan 触及 entry_high。
- 影响：等待样本阶段现在可审计，不需要人为运行 stateful daily 来制造候选；不修改 `config/settings.toml`，不改变 paper 下单。
- 验证：已运行 `python tests\test_database.py`、`python tests\test_paper_shadow_replay.py`、`python -m compileall main.py src tests`、`python main.py paper shadow-maturity --no-obsidian`。
- Git：待提交

### 18:30:48 +08:00 - paper cycle 自动生成 shadow maturity review
- 类型：代码 / 测试 / 报告 / TODO / 开发计划 / 实验账本 / Git
- 改动：`daily` 和 `paper cycle` 成功完成 paper update、paper report、observation dashboard 后，自动调用 `write_shadow_maturity_report` 生成 `paper_shadow_maturity_review`。
- 影响：下一次 daily 或 4h 任务成功后会自动留下 `0.35` prospective shadow maturity 报告，不再依赖人工手动运行；仍是只读报告，不修改 `config/settings.toml`，不改变 paper 下单。
- 验证：已运行 `python tests\test_database.py`、`python tests\test_paper_shadow_replay.py`、`python -m compileall main.py src tests`、`python main.py paper shadow-maturity --no-obsidian`。
- Git：待提交

### 18:00:09 +08:00 - atr_reclaim incumbent shadow MVP
- 类型：代码 / 测试 / 报告 / TODO / 开发计划 / 实验账本 / Git
- 改动：新增 `atr_reclaim_incumbent_shadow` 固定 opportunity set shadow experiment，输出 `reference_baseline`、`atr_reclaim_0_35_shadow`、`research_incumbent` 三线对照，并在 detail rows 中记录 reclaim margin、direct filter R 与 capacity/path 占位字段。
- 影响：落实 incumbent/challenger 计划的第一步；仍为只读离线诊断，不修改 paper state，不启用 `0.35` 控制下单。
- 验证：已运行 `python tests\test_paper_shadow_replay.py`、`python -m compileall main.py src tests`、`python main.py paper shadow-experiment --account demo --start-date 2026-07-03 --end-date 2026-07-25 --experiment atr_reclaim_incumbent_shadow --no-obsidian`；确认 `config/settings.toml` 与 `data/crypto_trading.db` 无 diff。
- Git：待提交

### 14:45:00 +08:00 - atr_reclaim incumbent/challenger 研究计划
- 类型：报告 / TODO / 开发计划 / 实验账本 / Git
- 改动：新增 `reports/2026-07-30/atr_reclaim_incumbent_challenger_plan_2026-07-30_v1.md`，并更新 `TODO.md`、`EXPERIMENT_LEDGER.md`、`开发计划.md`。
- 影响：正式采用 `accept_atr_reclaim_0_35_as_provisional_research_incumbent`；保留 `reference_baseline`、`atr_reclaim_0_35_shadow`、`new_challenger` 三线比较框架。
- 验证：仅更新研究计划和记录，未运行新的 A/B，未修改 `config/settings.toml`。
- Git：待提交

### 14:08:40 +08:00 - atr_reclaim 近端窗口资格审计
- 类型：报告 / TODO / 开发计划 / 实验账本 / Git
- 改动：新增 `reports/2026-07-30/atr_reclaim_recent_window_eligibility_audit_2026-07-30_v1.md`，并更新 `TODO.md`、`EXPERIMENT_LEDGER.md`、`开发计划.md`。
- 影响：正式记录 `no_clean_recent_window_available_for_strong_historical_validation`；现有近端历史窗口只作为辅助/诊断证据，不启动新的 `atr_reclaim_0_35` 近端历史 A/B。
- 验证：仅做窗口使用记录审计，未运行新的 A/B，未修改 `config/settings.toml`。
- Git：随提交 `Record atr reclaim recent window gate` 记录

### 12:26:28 +08:00 - ?? atr_reclaim ???????????
- ????? / TODO / ???? / ?? / Git
- ????? `reports/2026-07-30/atr_reclaim_2023_2024_window_abandonment_decision_2026-07-30_v1.md` ? `reports/2026-07-30/atr_reclaim_next_action_plan_2026-07-30_v1.md`?
- ??????? `abandon_2023_2024_window_for_atr_reclaim_validation`??? `atr_reclaim_0_35_status` ??? `experimental_candidate_unvalidated`?
- ????? N0-N4 ??? diagnostic evidence???? 2023-2024 historical universe???? corrected N1??? path fork audit???? `config/settings.toml`?
- ?????? candidate recent-window eligibility audit????? prospective shadow observation schema?
- Git?????

### 12:11:54 +08:00 - ?? Stage N4 ?????? GPT ???
- ????? / GPT ?? / Git
- ????? `.gpt-review/current_packet.md`??? `.gpt-review/history/20260730-121135_packet.md`?? N0-N4 ???????? validation blocked ???N5 official-source mapping pipeline ?????????????? GPT ????
- ???? GPT ?????????? official-source mapping pipeline?????? impact triage?gate thresholds ?????????????????
- ????????????????????? N1????????????? `config/settings.toml`?
- ?????? `powershell -ExecutionPolicy Bypass -File C:\Users\10537\.codex\skills\gpt-plan-review\scripts\open-gpt-review.ps1 -PacketPath .gpt-review\current_packet.md`?????? ChatGPT ???????
- Git?????

### 11:44:46 +08:00 - ?? atr_reclaim Stage N4 historical master MVP
- ????? / ?? / ???? / TODO / ?? / Git
- ????? `scripts/n4_historical_master_mvp.py`??? N3 dataset ?? historical master MVP?blocking review queue ? raw summary?
- ???historical master rows=`413`?`active_current_master=266`?`excluded_by_strategy_universe_rule=20`?`historical_standard_gap_requires_mapping=127`?verdict=`historical_master_mvp_built_validation_blocked`?
- ???? MVP ????????????? A/B????????????????? 127 ? blocking review queue ? source-backed mapping ??????????
- ?????? `python -m compileall scripts\n4_historical_master_mvp.py`?`python tests\test_universe.py`?`python scripts\n4_historical_master_mvp.py ...`?
- Git?????

### 11:36:00 +08:00 - ?? atr_reclaim Stage N3 historical membership dataset MVP
- ????? / ?? / ???? / TODO / ?? / Git
- ????? `scripts/n3_historical_membership_dataset.py`??? N2 historical/current JSON???? historical symbols ??? leveraged token?stable/fiat/excluded base?nonstandard asset?rename/migration candidate ? standard spot gap?
- ???`missing_from_current_master=147`??? `excludable_missing_count=20`?`standard_gap_count=127`?`standard_gap_ratio_pct=32.32%`?verdict=`third_window_not_recoverable_without_historical_master`?
- ???????????????????????? corrected N1??????????????? historical master ?????
- ?????? `python -m compileall scripts\n3_historical_membership_dataset.py`?`python tests\test_universe.py`?`python scripts\n3_historical_membership_dataset.py ...`?
- Git?????

### 00:57:53 +08:00 - ?? atr_reclaim Stage N2 universe gate
- ????? / ?? / ???? / TODO / ?? / Git
- ????? `scripts/n2_universe_audit.py`?? fixed current master ?? listing date??? Binance public-data monthly 1d files ?? historical membership??? N2 audit?listing-enriched master?N0 rerun ? gate decision ???
- ???N2 verdict ? `diagnostic_only_historical_membership_gap`?418 ? current master symbols ? `listed_after_window=152`?`listed_inside_window=49`?`full_window_coverage=208`?`partial_window_coverage=9`???? historical USDT symbols ? `413`??? `147` ??? current master?
- ?????????? clean confirmatory validation ????????? N1??????????`atr_reclaim_0_35` ????????? diagnostic?
- ?????? `python -m compileall scripts\n2_universe_audit.py`?`python tests\test_universe.py`?`python scripts\n2_universe_audit.py ... --fetch-listing-dates`?`python main.py research atr-reclaim-n0-readiness-audit ...`?
- Git?????

## 2026-07-29

### 23:55:00 +08:00 - 完成 atr_reclaim_0_35 Stage N0 readiness audit
- 类型：报告 / 文档 / 实验日志 / Git
- 改动：生成 `reports/2026-07-29/atr_reclaim_n0_readiness_audit_2026-07-29_v1.md` 和 `reports/2026-07-29/atr_reclaim_0_35_n1_diagnostic_retest_card_2026-07-29_v1.md`，并更新 `TODO.md`、`EXPERIMENT_LEDGER.md`、`开发计划.md` 与 Obsidian 实验日志。
- 结果：N0 verdict 为 `n0_conditional_pass_with_universe_bias_warning`；`git_dirty=false`，commit `4910a67f103d2c6d116f585e04bf66eaad7e2915`；固定 master 418 个符号中 207 个完整覆盖第三窗口，59 个部分覆盖，152 个无历史 K 线，且 `listing_dates_present=false`。
- 决策：第三窗口 `atr_reclaim_0_35` 只能作为 diagnostic retest，不能称为 clean confirmatory validation；优先补 listing-date enriched `SymbolMaster` 或历史 membership 证据后重跑 N0。
- 验证：已运行 `python main.py research atr-reclaim-n0-readiness-audit --experiment atr_reclaim_0_35 --symbol-master-file reports\2026-06-09\dynamic_master_full.json --start 2023-07-01 --end 2024-07-01 --reports-date 2026-07-29 --no-obsidian`。
- Git：本次计划提交 `Record atr reclaim N0 readiness result`。

### 23:45:00 +08:00 - 修正 Stage N0 git dirty 判定口径
- 类型：代码 / 审计口径 / Git
- 改动：将 Stage N0 readiness audit 的 `git_dirty` 判定改为 `git status --short --untracked-files=no`，只检查已跟踪代码、配置和文档是否存在未提交修改。
- 原因：N0 报告自身属于新生成的未跟踪 artifact，不能反向污染“冻结代码版本是否干净”的判定。
- 影响：不修改生产策略配置；N0 仍会把生成报告纳入后续 Git 提交。
- 验证：待重新运行 `python tests\test_signal_fill_timing_audit.py`、`python -m compileall main.py src tests` 并重跑 N0。
- Git：本次计划提交 `Fix N0 git dirty audit scope`。

### 22:35:00 +08:00 - 新增 atr_reclaim_0_35 Stage N0 readiness audit
- 类型：代码 / 测试 / Git
- 改动：新增只读研究命令 `python main.py research atr-reclaim-n0-readiness-audit --experiment atr_reclaim_0_35 --symbol-master-file ... --start ... --end ...`，用于在第三历史窗口 retest 前冻结 git commit、配置 hash、symbol master hash、baseline/variant 条件、K 线缓存覆盖、listing-date 风险和 opportunity alignment 能力。
- 原因：综合 Codex 判断和 GPT 评审意见，下一步不能直接跑第三窗口 A/B；必须先做 N0 数据与实验冻结审计，防止把确认性窗口误用成重新调参或在 universe 口径不清时误判结论。
- 影响：不修改 `config/settings.toml`，不部署 `atr_reclaim_0_35`，不提高 `max_active_positions`，不重启 capacity replacement；仅新增审计工具和报告模板。
- 验证：已运行 `python tests\test_signal_fill_timing_audit.py`、`python -m compileall main.py src tests`。
- Git：本次计划提交 `Add atr reclaim N0 readiness audit`。

### 21:48:47 +08:00 - 生成下一步方向 GPT 评审包
- 类型：文档 / GPT 评审 / 报告 / Git
- 改动：更新 `.gpt-review/current_packet.md`，新增 `.gpt-review/history/20260729-214451_packet.md`，把 Stage A-E 执行收束、capacity replacement 冻结、`atr_reclaim_0_35` 的 `retest_path_dependent` 状态，以及下一步候选 `atr_reclaim_0_35_entry_quality_retest` 方案整理为自包含 GPT 评审包。
- 原因：用户要求“跟 GPT 讨论一下下一步干嘛”，重点复核下一步应优先做第三历史窗口、当前 paper/opportunity 新窗口、小型阈值矩阵还是交易级机制补强。
- 影响：仅生成评审材料；不执行新实验，不修改 `config/settings.toml`，不部署 `atr_reclaim_0_35`，不重启 replacement，不提高 `max_active_positions`。
- 验证：已运行 `powershell -ExecutionPolicy Bypass -File C:\Users\10537\.codex\skills\gpt-plan-review\scripts\open-gpt-review.ps1 -PacketPath .gpt-review\current_packet.md`，脚本已复制提示词、选中评审包并打开 ChatGPT。
- Git：本次计划提交 `Prepare GPT review for next research direction`；提交时按仓库规则一并纳入 `reports/` 下 2026-07-28 与 2026-07-29 自动生成的 paper/scan 报告。

## 2026-07-27

### 23:57:43 +08:00 - 完成 Stage A-E 执行收束
- 类型：代码 / 报告 / 文档 / 实验日志
- 改动：新增只读研究命令 `python main.py research replacement-closure-audit --stage1-json ... --stage4-report ...`，从 Stage 1 JSON 与 Stage 4 Raw Summary 生成去重、stale-trade 集中度、first-event-per-stale-trade、exclude 2025-07、exclude same-bar ambiguous 与 cluster bootstrap 结案附录。
- 改动：生成 `reports/2026-07-27/replacement_closure_audit_2026-07-27_v1.md` 与 `reports/2026-07-27/stage_a_to_e_execution_review_2026-07-27_v1.md`，并更新 `TODO.md`、`开发计划.md`、`EXPERIMENT_LEDGER.md` 和 Obsidian 实验日志。
- 结果：`eligible_comparison_events=42`、`unique_stale_trades=3`、`stale_trade_top1_share_pct=83.333%`、`first_event_per_stale_trade_R42_median=-0.004`、`cluster_bootstrap_R42_p05=-0.565`；capacity replacement 分支冻结为 `paused_no_stable_executable_edge`，`atr_reclaim_0_35` 维持 `retest_path_dependent`。
- 影响：不进入 Stage 5 / Stage E shadow replacement，不部署 `atr_reclaim_0_35`，不提高 `max_active_positions`，不修改 `config/settings.toml`。
- 验证：已运行 `python tests\test_signal_fill_timing_audit.py`、`python -m compileall main.py src tests`、`python main.py research replacement-closure-audit --stage1-json reports\2026-07-27\blocked_entry_event_export_2026-07-27_v1.json --stage4-report reports\2026-07-27\blocked_candidate_vs_stale_slot_review_2026-07-27_v1.md --reports-date 2026-07-27 --no-obsidian`。
- Git：本次计划提交 `Add replacement closure audit`。

### 23:36:15 +08:00 - 生成 Stage 0-4 收束结果 GPT 评审包
- 类型：文档 / GPT 评审 / 报告 / Git
- 改动：更新 `.gpt-review/current_packet.md`，新增 `.gpt-review/history/20260727-233615_packet.md`，把 `signal_fill_timing_audit -> blocked_entry_event_export -> replay_consistency_audit -> stale_slot_continuation_review -> blocked_candidate_vs_stale_slot_review` 的执行结果整理为自包含 GPT 评审包，并运行 `open-gpt-review.ps1` 打开 ChatGPT、复制提示词。
- 原因：用户要求把当前情况交给 GPT 讨论，重点复核 Stage 4 后停止 replacement 分支、不进入 Stage 5 shadow replacement 是否合理。
- 影响：仅生成评审材料，不修改 `config/settings.toml`，不部署 replacement，不提高 `max_active_positions`。
- 验证：确认评审包路径为 `.gpt-review/current_packet.md`，历史副本已生成；`open-gpt-review.ps1` 返回 GPT 评审交接已准备完成。
- Git：本次计划提交 `Prepare GPT review for replacement branch conclusion`；提交时按仓库规则一并纳入 `reports/` 下已生成的 2026-07-27 paper/scan 报告。

### 01:04:44 +08:00 - 完成 blocked_candidate_vs_stale_slot_review Stage 4
- 类型：代码 / 报告 / 测试 / TODO / 计划 / Git
- 改动：新增只读研究命令 `python main.py research blocked-candidate-vs-stale-slot-review --run-id ... --stale-bars 42`，实现 `BlockedCandidateVsStaleSlotReview`、路径诊断报告渲染和测试；生成 `reports/2026-07-27/blocked_candidate_vs_stale_slot_review_2026-07-27_v1.md`。
- 原因：在 Stage 3 证明 pre-TP1 stale slots 继续占槽偏弱后，按 GPT 评审后的主规则比较真实 rank1 blocked candidate 与同一 event 中最老的合格 stale slot。
- 结果：512 个 blocked events 中 rank1 events 为 46，合格比较事件 42，右截尾 0；`net_delta_R_42_mean=0.309`，median `-0.223`，positive ratio `42.9%`，20% trimmed mean 约 `0.001`，结论 `replacement_edge_not_supported`。
- 影响：不进入 Stage 5 shadow replacement，不部署 replacement，不提高 `max_active_positions`，不修改 `config/settings.toml`。
- 验证：已运行 `python tests\test_signal_fill_timing_audit.py`、`python -m compileall main.py src tests`、`python main.py research blocked-candidate-vs-stale-slot-review --run-id 110c51eef593 --stale-bars 42 --reports-date 2026-07-27 --no-obsidian`；确认 `config/settings.toml` 与 `data/crypto_trading.db` 无 diff。
- Git：本次计划提交 `Add blocked candidate stale slot review`。

### 00:50:26 +08:00 - 完成 stale_slot_continuation_review Stage 3
- 类型：代码 / 报告 / 测试 / TODO / 计划 / Git
- 改动：新增只读研究命令 `python main.py research stale-slot-continuation-review --run-id ... --stale-bars 42`，实现 `StaleSlotContinuationReview`、报告渲染和测试；生成 `reports/2026-07-27/stale_slot_continuation_review_2026-07-27_v1.md`。
- 原因：在比较 blocked candidate 前，先独立确认 pre-TP1 旧仓达到 `42 bars = 168h` 后继续占槽是否仍有边际价值。
- 结果：26 个合格 stale slots，`forward_R_42_mean=-0.132`，`eventual_continuation_R_mean=-0.129`，first-hit outcome 为 stop 15、tp1 10、not_hit_by_end 1；结论 `stale_slot_continuation_weak_retest`。
- 影响：支持进入 `blocked_candidate_vs_stale_slot_review`，但不部署、不修改 `config/settings.toml`、不提高 `max_active_positions`、不写入 replacement 状态机。
- 验证：已运行 `python tests\test_signal_fill_timing_audit.py`、`python -m compileall main.py src tests`、`python main.py research stale-slot-continuation-review --run-id 110c51eef593 --stale-bars 42 --reports-date 2026-07-27 --no-obsidian`；确认 `config/settings.toml` 与 `data/crypto_trading.db` 无 diff。
- Git：本次计划提交 `Add stale slot continuation review`。

### 00:36:01 +08:00 - 完成 replay_consistency_audit Stage 2
- 类型：代码 / 报告 / 测试 / TODO / 计划 / Git
- 改动：新增只读研究命令 `python main.py research replay-consistency-audit --run-id ... --blocked-events-json ...`，用于对比 source run 与 instrumented replay 的交易集合、active path、final equity 和 blocked event 重复签名。
- 改动：新增 `ReplayConsistencyAudit` 报告模型与渲染器，明确记录候选排序限制：source run 未直接持久化 blocked candidate ordering，只能通过 replay source marker 与重复 blocked-event signature 间接验证。
- 结果：对 source run `110c51eef593` 复跑得到 `replay_run_id=1e3cbb13c14a`；trades `389 -> 389`，entered trades `58 -> 58`，active/open-plan path mismatch 均为 0，final equity delta 为 0，blocked event repeat `512 -> 512` 且 signature mismatch 为 0。
- 影响：仅新增诊断审计能力和报告；不修改 `config/settings.toml`，不保存新的 backtest run 到数据库，不计算 replacement outcome。
- 验证：已运行 `python tests\test_signal_fill_timing_audit.py`、`python -m compileall main.py src tests`、`python main.py research replay-consistency-audit --run-id 110c51eef593 --blocked-events-json reports/2026-07-27/blocked_entry_event_export_2026-07-27_v1.json --reports-date 2026-07-27 --no-obsidian`；确认 `config/settings.toml` 与 `data/crypto_trading.db` 无 diff。
- Git：本次计划提交 `Add replay consistency audit`。

### 00:21:48 +08:00 - 完成 blocked_entry_event_export Stage 1
- 类型：代码 / 报告 / 测试 / TODO / 计划 / Git
- 改动：新增只读研究命令 `python main.py research blocked-entry-event-export --run-id ...`，在 replay 中记录 `block_reason=max_active_positions` 的 blocked entry event，并导出 Markdown 与 JSON sidecar。
- 改动：事件 schema 显式记录 `fill_time_assumption`、`active_snapshot_after_exits`、`same_bar_entry_exit_possible`、`same_bar_entry_tp1_possible`、candidate rank、active slots snapshot 和候选入场价格/风险字段。
- 改动：按仓库规则随本次提交纳入 `reports/` 下已生成的当日 00:10 paper update/dashboard 报告；这些报告来自例行 paper 4h 输出，不改变本次研究结论。
- 结果：对 canonical source run `110c51eef593` 复跑得到 `replay_run_id=ed682b4a5531`，`replay_entered_trades=58` 与 source entered trades 一致；导出 `blocked_entry_events=512`，其中 `same_bar_entry_exit_possible_events=0`、`same_bar_entry_tp1_possible_events=2`。
- 影响：仅新增诊断导出能力和报告；不修改 `config/settings.toml`，不保存新的 backtest run 到数据库，不部署 `atr_reclaim_0_35`，不提高 `max_active_positions`。
- 验证：已运行 `python tests\test_signal_fill_timing_audit.py`、`python -m compileall main.py src tests`、`python main.py research blocked-entry-event-export --run-id 110c51eef593 --reports-date 2026-07-27 --no-obsidian`；确认 `config/settings.toml` 无 diff。
- Git：本次计划提交 `Add blocked entry event export`。

### 00:06:06 +08:00 - 完成 signal_fill_timing_audit Stage 0
- 类型：代码 / 报告 / 测试 / TODO / 计划 / Git
- 改动：新增只读研究命令 `python main.py research signal-fill-timing-audit --run-id ...`，用于审计 replay 的 `signal_time`、`decision_time`、`fill_time`、exit/entry 顺序和 same-bar ambiguity。
- 改动：新增 `tests/test_signal_fill_timing_audit.py`，生成 `reports/2026-07-27/signal_fill_timing_audit_2026-07-27_v1.md`，并同步更新 `TODO.md`、`EXPERIMENT_LEDGER.md`、`SYSTEM_OVERVIEW.md`、`开发计划.md`、`.gpt-review/revised_plan.md` 和 Obsidian 实验日志。
- 原因：执行 GPT 评审后的全盘计划第 0 步，先确认回测时点口径可信，再进入 `blocked_entry_event_export`。
- 影响：结论为 `timing_audit_warn_same_bar_ambiguity`；不修改 `config/settings.toml`，不改变 replay 行为，不部署任何策略规则。Stage 1 必须显式记录 `fill_time_assumption`、`active_snapshot_after_exits` 和 same-bar ambiguity 字段。
- 验证：已运行 `python tests\test_signal_fill_timing_audit.py`、`python -m compileall main.py src tests`、`python main.py research signal-fill-timing-audit --run-id 110c51eef593 --reports-date 2026-07-27 --no-obsidian`；确认 `config/settings.toml` 无 diff。
- Git：本次计划提交 `Add signal fill timing audit`。

## 2026-07-26

### 23:59:40 +08:00 - 写入 GPT 二次评审后的新版研究计划
- 类型：文档 / TODO / 计划 / Git
- 改动：重写 `.gpt-review/revised_plan.md`，将下一步路线从单一 `slot_replacement_quality_review` 收紧为 `signal_fill_timing_audit -> blocked_entry_event_export -> replay_consistency_audit -> stale_slot_continuation_review -> blocked_candidate_vs_stale_slot_review`。
- 改动：更新 `.gpt-review/codex_response.md`，记录 GPT 意见的接受、部分接受、暂缓和方案修改；同步更新 `TODO.md`、`EXPERIMENT_LEDGER.md`、`SYSTEM_OVERVIEW.md` 和 `开发计划.md`。
- 原因：GPT 二次评审指出执行时点、blocked event 标签、post-TP1 eligibility、多候选归一和 canonical baseline 必须先收紧，避免 replacement 研究出现前视或 oracle 风险。
- 影响：仅更新研究计划和项目台账；不修改 `config/settings.toml`，不部署 `atr_reclaim_0_35`，不修改仓位上限或 score 排序。
- 验证：人工核对新版计划包含第 0 步时点审计、事件导出、一致性审计、旧仓续持复核和换仓复核；确认 `config/settings.toml` 无 diff。
- Git：本次计划提交 `Revise replacement research plan after GPT review`。

### 23:59:00 +08:00 - 生成下一步方向 GPT 评审包
- 类型：文档 / GPT 评审 / Git
- 改动：更新 `.gpt-review/current_packet.md`，并新增 `.gpt-review/history/20260726-235900_packet.md`，将 `slot_replacement_quality_review` 下一步方向整理为自包含 GPT 评审包。
- 原因：在继续执行容量/换仓方向前，引入 GPT 对研究路线、事件定义、标签设计和验收标准做独立复核。
- 影响：仅生成评审材料并打开 ChatGPT；不执行方案，不修改 `config/settings.toml`，不部署任何策略规则。
- 验证：确认评审包文件存在并可读取；已运行 `open-gpt-review.ps1` 复制提示词并打开 ChatGPT。
- Git：本次计划提交 `Prepare GPT review for next research direction`。

### 23:48:30 +08:00 - 完成 capacity_and_opportunity_order_review
- 类型：报告 / 实验日志 / TODO / 计划 / Git
- 改动：新增 `reports/2026-07-26/capacity_and_opportunity_order_review_2026-07-26_v1.md`，复核 `max_active_positions=5`、score 排序和关键机会出现时的 active slot 质量。
- 改动：更新 `EXPERIMENT_LEDGER.md`、`TODO.md`、`SYSTEM_OVERVIEW.md`、`开发计划.md` 和 Obsidian 实验日志，记录 `retest_capacity_real_but_not_actionable` 结论。
- 原因：承接 `atr_reclaim_0_35` 路径复盘，判断改善是否主要来自容量释放和机会排序，而不是 ATR reclaim 单变量质量。
- 影响：确认容量约束真实存在，但证据混合；不修改 `config/settings.toml`，不提高 `max_active_positions`，不调整 score 排序。
- 验证：基于 `data/crypto_trading.db` 的 `backtest_trades` 复原关键事件 active positions、满仓 4h bar 占比和长持仓负 R 占槽统计；确认 `config/settings.toml` 无 diff。
- Git：本次计划提交 `Review capacity and opportunity ordering`。

### 23:16:56 +08:00 - 完成 atr_reclaim_0_35 关键交易路径复盘
- 类型：报告 / 实验日志 / TODO / 计划 / Git
- 改动：新增 `reports/2026-07-26/atr_reclaim_0_35_path_replay_review_2026-07-26_v1.md`，人工复盘近端窗口 5 笔 variant-only 大赢家与 5 笔 missed baseline 大赢家。
- 改动：更新 `EXPERIMENT_LEDGER.md`、`TODO.md`、`SYSTEM_OVERVIEW.md`、`开发计划.md` 和 Obsidian 实验日志，将 `atr_reclaim_0_35` 从 `candidate_keep_review_but_path_dependent` 下调为 `retest_path_dependent`。
- 原因：验证 `0.35 ATR` reclaim 改善是否来自广泛过滤亏损，还是来自组合容量、候选排序与少数路径事件。
- 影响：不部署、不修改 `config/settings.toml`，下一步转向 `capacity_and_opportunity_order_review` 非参数复核。
- 验证：基于 `data/crypto_trading.db` 的 `backtest_trades` 与 `kline_cache` 复盘入场后 MFE/MAE、TP1/TP2 路径、机会状态和 active position 数；确认 `config/settings.toml` 无 diff。
- Git：本次计划提交 `Review ATR reclaim path dependence`。

### 19:08:04 +08:00 - 完成 atr_reclaim_0_35 交易级归因复核
- 类型：报告 / 实验日志 / TODO / 计划 / Git
- 改动：新增 `reports/2026-07-26/atr_reclaim_0_35_trade_attribution_review_2026-07-26_v1.md`，按 common、baseline-only、variant-only 拆分 `atr_reclaim_0_35` 的交易级贡献，并复核两段 MDD timing。
- 改动：更新 `EXPERIMENT_LEDGER.md`、`TODO.md`、`SYSTEM_OVERVIEW.md`、`开发计划.md` 和 Obsidian 实验日志，记录 `candidate_keep_review_but_path_dependent` 结论。
- 原因：确认 `atr_reclaim_0_35` 的改善是否来自广泛过滤亏损，还是少数赢家/路径偶然。
- 影响：`atr_reclaim_0_35` 仍保留为候选，但不部署、不修改 `settings.toml`；下一步只做 top variant-only winners 与 missed baseline winners 的人工路径复盘。
- 验证：基于既有 A/B 与 backtest Markdown 交易表解析；合并后 common trade delta 为 `-43.72 USDT`，removed baseline-only 为 `+594.76 USDT`，added variant-only 为 `+3184.11 USDT`；`config/settings.toml` 保持无 diff。
- Git：`Review ATR reclaim trade attribution`。

### 18:10:00 +08:00 - 完成 ATR reclaim 阈值敏感性 A/B
- 类型：配置 / 报告 / 测试 / TODO / 计划 / Git
- 改动：新增 `atr_reclaim_0_10`、`atr_reclaim_0_15`、`atr_reclaim_0_35` 三个同维度实验定义，并补充阈值可运行性测试。
- 改动：使用固定 `reports/2026-06-09/dynamic_master_full.json` 跑三组两段非重叠 dynamic-universe A/B，并新增汇总复核报告 `reports/2026-07-26/atr_reclaim_threshold_sensitivity_2026-07-26_v1.md`。
- 影响：`0.10` 与 `0.15` 近端窗口净收益/PF 退化，继续 `retest`；`0.35` 两段净收益、PF、Sharpe、MDD、stop rate 均改善，进入 `candidate_keep_review`，但暂不部署。
- 验证：已运行 `python tests\test_abtest.py`、`python -m compileall main.py src tests`；三组 A/B 和三份 summary 均生成成功；`config/settings.toml` 保持无 diff。
- Git：本次提交 `Add ATR reclaim threshold sensitivity`。

### 17:15:30 +08:00 - 补交剩余 7 月 26 日报告文件
- 类型：报告 / Git
- 改动：补充提交 `reports/2026-07-26/abtest_dynamic_universe_atr_reclaim_0_10_2025-06-01_2026-06-01_v1.md` 与 `reports/2026-07-26/backtest_dynamic_universe_2025-06-01_2026-06-01_v11.md`。
- 原因：前一轮文档提交后工作区又显示两个 `reports/` 文件未跟踪；按项目规则，生成报告应随仓库变更纳入 Git。
- 验证：使用 `git status --short --branch` 确认未跟踪报告文件路径；未运行回测或代码测试。
- Git：本次提交 `Add remaining July 26 generated reports`。

### 17:10:55 +08:00 - 生成系统审计文档并暂停新增实验
- 类型：文档 / 规则 / 计划 / Git
- 改动：新增 `SYSTEM_OVERVIEW.md`，整理当前系统目标、策略假设、模块职责、默认配置、数据流和关键风险。
- 改动：新增 `EXPERIMENT_LEDGER.md`，按“事实 / 观察 / 假设 / 决策”拆分既有实验结论，明确 `relative_strength_soft_gate`、`atr_reclaim_0_25`、`max_holding_42` 等仍为候选或 `retest`，不得直接部署。
- 改动：新增 `RESEARCH_ROADMAP.md`，将当前阶段调整为“暂停新增优化，先做理解和盘点”，并列出后续实验必须先经实验卡片审批。
- 改动：更新 `AGENTS.md`，加入 Research Discipline 硬规则，要求新实验前说明全局目标、唯一问题、路线位置、判定标准，并禁止仅因回测净收益改善就修改默认配置。
- 原因：当前系统复杂度已经上升，需要先恢复可解释性和研究纪律，避免继续叠加参数导致无法判断优化、过拟合或补丁式修补。
- 验证：已检查 Git diff；本次未运行回测或代码测试，因为只做文档和流程规则变更。
- Git：本次提交 `Document system audit and research roadmap`。

### 15:45:00 +08:00 - 注册并运行 atr_reclaim_0_25 正式 A/B
- 类型：代码 / 配置 / 报告 / 测试 / TODO / 计划 / Git
- 改动：新增默认关闭的 `analysis.entry_reclaim_min_atr_enabled` 与 `analysis.entry_reclaim_min_atr`，并注册 `atr_reclaim_0_25` 实验；默认 `settings.toml` 不变。
- 改动：在 dynamic-universe backtest replay 的 WATCHING 入场阶段加入 ATR reclaim margin：当实验启用时，4h 收盘不仅要站回 `entry_high`，还要超过 `entry_high + 0.25 * ATR`。
- 改动：使用固定 `reports/2026-06-09/dynamic_master_full.json` 跑两段非重叠 A/B，并新增人工复核报告 `reports/2026-07-26/atr_reclaim_0_25_formal_ab_review_2026-07-26_v1.md`。
- 影响：`atr_reclaim_0_25` 两段净收益、PF、Sharpe、胜率均改善，但早期窗口 MDD 从 16.59% 升至 19.21%，近端 stop rate 小幅升至 87.04%，结论为 `retest`，不部署。
- 验证：已运行 `python tests\test_abtest.py`、`python -m compileall main.py src tests`、`python main.py abtest-summary --experiment atr_reclaim_0_25 --mode dynamic_universe --reports-date 2026-07-26 --start 2024-07-01 --end 2026-06-01 --drop-overlap-periods`；`config/settings.toml` 保持无 diff。
- Git：本次提交 `Add atr reclaim threshold abtest`。

### 12:20:00 +08:00 - 完成 relative strength soft gate 阈值敏感性 A/B
- 类型：代码 / 配置 / 报告 / 测试 / TODO / 计划 / Git
- 改动：新增 `relative_strength_soft_gate_btc_eth_minus_1_0` 与 `relative_strength_soft_gate_btc_eth_0_0` 两个同维度实验定义，并补充 A/B override 测试。
- 改动：使用固定 `reports/2026-06-09/dynamic_master_full.json` 跑两段非重叠 dynamic-universe walk-forward，新增阈值敏感性汇总报告 `reports/2026-07-26/relative_strength_soft_gate_threshold_sensitivity_2026-07-26_v1.md`。
- 影响：`settings.toml` 保持无 diff；相对强度门槛仍为 `retest`，不部署。`-0.5` 仍是该家族最平衡阈值，但早期窗口 MDD 未解决。
- 验证：已运行 `python tests\test_abtest.py`、`python -m compileall main.py src tests`；两组 walk-forward 均完成并生成 summary。
- Git：本次提交 `Add relative strength threshold sensitivity`。

### 00:55:00 +08:00 - 复核 relative strength soft gate 早期窗口 MDD 恶化来源
- 类型：报告 / 实验日志 / TODO / 计划 / Git
- 改动：新增 `reports/2026-07-26/relative_strength_soft_gate_mdd_review_2026-07-26_v1.md`，解析 `2024-07-01 -> 2025-06-01` baseline/variant 已结束交易表，比较 variant-only、baseline-only 与 common trades。
- 改动：确认 MDD 恶化不是单笔尾部亏损，而是路径依赖：variant 11 月 winner cluster 大幅抬高 closed-PnL peak，随后 12 月、1 月和 5 月新增止损簇扩大 peak-to-trough。
- 影响：`relative_strength_soft_gate_btc_eth_minus_0_5` 仍保持 `retest`，不部署；下一步改为同一维度阈值敏感性测试。
- 验证：复核报告基于已生成 backtest Markdown 的交易表解析；本次未改代码，未运行代码测试；`config/settings.toml` 保持无 diff。
- Git：本次提交 `Review relative strength drawdown source`。

### 00:38:00 +08:00 - 注册并运行 relative strength soft gate 正式 A/B
- 类型：代码 / 配置 / 报告 / 测试 / TODO / 计划 / Git
- 改动：新增 `analysis.relative_strength_soft_gate_enabled` 与 `analysis.relative_strength_min_pct` 的 loader 默认值；注册 `relative_strength_soft_gate_btc_eth_minus_0_5` 实验，仅在 A/B variant 中启用相对 BTC/ETH 24h 平均收益的软门槛。
- 改动：在 scanner 与 dynamic-universe backtest replay 中接入相对强度降级逻辑：当候选币 `24h% - BTC/ETH平均24h% < -0.5` 时，将 `BUY_CANDIDATE` 降级为 `WATCH_ONLY`。
- 改动：用固定 `reports/2026-06-09/dynamic_master_full.json` 跑两段非重叠 walk-forward：`2024-07-01 -> 2025-06-01`、`2025-06-01 -> 2026-06-01`，生成 A/B 与 summary 报告至 `reports/2026-07-26/`。
- 影响：默认配置行为不变，`settings.toml` 保持冻结；正式 A/B 结论仍为 `retest`，不部署新规则。
- 验证：已运行 `python tests\test_abtest.py`、`python tests\test_replay.py`、`python tests\test_abtest_walk_forward.py`、`python -m compileall main.py src tests`；walk-forward 两段样本均充足且无重叠。
- Git：本次提交 `Add relative strength soft gate abtest`。

### 00:08:32 +08:00 - 新增项目现状与方向 Canvas
- 类型：文档 / Canvas / Git
- 改动：新增 `项目现状与方向.canvas`，基于 `dailylog.md`、`TODO.md`、`开发计划.md` 和 Obsidian 实验日志，整理当前工程进展、关键实验结论、TODO 方向和后续需要补充记录的字段。
- 影响：提供一个 Obsidian Canvas 总览入口，方便快速看清当前阶段、已验证规则、`retest`/`reject_candidate` 方向、下一轮正式 A/B 优先级，以及原始日志来源。
- 验证：已运行 `python -m json.tool 项目现状与方向.canvas`，确认 Canvas JSON 可解析；本次未运行交易回测或代码测试。
- Git：本次提交 `Create project status canvas`。

## 2026-07-25

### 23:55:00 +08:00 - 跨窗口复核三项 fixed opportunity shadow experiment
- 类型：报告 / 实验日志 / TODO / 计划 / Git
- 改动：补跑 `2026-06-19 -> 2026-07-02` 与 `2026-07-17 -> 2026-07-25` 的 `paper checkpoint` 和三项 `paper shadow-experiment`，新增跨窗口复核报告 `reports/2026-07-25/paper_shadow_experiment_cross_window_review_2026-07-25_v1.md`。
- 改动：确认旧窗口 `right_censored_ratio=34.6%` 可用于比较，扩展窗口 `2026-07-03 -> 2026-07-25` 为主证据，近期窗口 `right_censored_ratio=44.0%` 只能作为 interim direction check。
- 影响：仅新增和归档诊断报告、实验日志与计划结论；不修改 `config/settings.toml`、策略代码、数据库结构或 paper 状态机。
- 验证：已运行 2 个 checkpoint 与 6 个 shadow experiment；复核三项实验的 Variant Summary，结论均保持 `retest`。
- Git：本次提交 `Add cross-window shadow experiment review`。

### 23:40:48 +08:00 - 实现并运行三项 fixed opportunity shadow experiment
- 类型：代码 / 报告 / 测试 / TODO / 计划 / Git
- 改动：扩展 `OpportunityRow`，新增 `entry_low`、`market_regime`、`scanner_action`、`scanner_score`、`atr_4h`、`support_level`、`recent_high_4h_36`、`pct_24h/pct_3d/pct_7d`、`distance_to_support_atr`、`reclaim_margin_atr`、`stop_distance_atr`、`pullback_from_recent_high_atr` 和 `opportunity_set_key`。
- 改动：新增 `src/crypto_trading_system/paper_shadow_experiments.py` 和 CLI `python main.py paper shadow-experiment --experiment ...`，固定 opportunity set 并输出 JSON 样本与 `opportunity_set_hash`。
- 改动：补强 `paper shadow-replay` 输出 R 汇总、TP1/near-TP1 rate、stop-first rate、source 分层、baseline first-hit 分层和 decision/source 分层。
- 改动：补跑 `2026-07-03 -> 2026-07-25` checkpoint/audit，`right_censored_ratio` 从 40.0% 降到 21.6%；运行 `reclaim_quality_matrix`、`momentum_pullback_definition_ab`、`relative_strength_soft_gate` 三个离线实验，三者均使用 `opportunity_set_hash=9468fbe1bab35767`。
- 影响：仅新增离线诊断命令和报告；不修改 `config/settings.toml`、live paper 状态机、数据库结构或默认策略参数。
- 验证：已运行 `python tests\test_paper_checkpoint.py`、`python tests\test_paper_shadow_replay.py`、`python tests\test_paper_audit.py`、`python -m compileall main.py src tests`；三项实验均生成报告并返回 `verdict=retest`。
- Git：本提交 `Add fixed opportunity shadow experiments`。

### 23:08:28 +08:00 - 补跑 7 月 16 日 paper checkpoint review
- 类型：报告 / TODO / 计划 / Git
- 改动：运行 `.\scripts\run_paper_checkpoint_review.ps1 -Account demo -StartDate 2026-07-03 -EndDate 2026-07-16 -NoObsidian`，生成 `paper_checkpoint`、`paper_opportunity_audit`、`entry_reclaim_confirm_1bar` shadow replay 和 `relative_strength_gate` shadow replay 四份正式窗口审查报告。
- 改动：同步纳入 2026-07-14 至 2026-07-25 自动生成的 daily、4h、dashboard、scan 和 charts 报告。
- 改动：更新 `TODO.md` 和 `开发计划.md`，记录 checkpoint 已完成，结论为不启动正式 A/B、不修改 `settings.toml`，下一步继续补强离线归因口径并推进 `reclaim_quality_matrix`、`momentum_pullback_definition_ab`、`relative_strength_soft_gate`。
- 影响：仅生成和归档诊断报告，不修改策略代码、`config/settings.toml`、数据库结构或 paper 状态机。
- 验证：checkpoint 返回 `verdict=formal_audit_ready`、`config_hash_stable=true`、`data_link_verdict=partial_pass`、`daily_success=11/14`、`paper_4h_success=56/70`、`mature=36`、`right_censored_ratio=40.0%`；formal audit 显示 `defense_net_R=-24.35`，应继续观察而非直接改参数。
- Git：本提交 `Add July paper checkpoint review reports`。

## 2026-07-14

### 00:16:52 +08:00 - 编写 GPT 评审新手说明书
- 类型：文档 / Git
- 改动：新增 `2026-07-14-crypto-trading-beginner-manual.md`，将 GPT 进场方案评审改写为面向加密货币交易新手的说明书。
- 改动：重点解释 `RISK_OFF`、`BUY_CANDIDATE`、`WAIT_PULLBACK`、`entry_reclaim_confirm_1bar`、`MACD histogram`、`relative strength`、`ATR`、`R multiple`、`MFE`、`MAE`、`TP1`、`filtered_loser`、`missed_winner` 等英文变量和交易术语。
- 影响：仅新增解释性文档，不修改策略代码、`config/settings.toml`、数据库或 paper 状态机。
- 验证：人工核对说明书覆盖评审中的核心结论、风险点、变量含义和三项离线实验建议；未运行代码测试，因为本次仅为文档变更。
- Git：本次提交 `Write beginner trading review manual`。

### 00:08:00 +08:00 - 归档 GPT 进场方案评审并修订实验计划
- 类型：文档 / TODO / 计划
- 改动：将用户提供的 GPT 评审保存为 `.gpt-review/gpt_review.md` 并复制到 `.gpt-review/history/`；新增 `.gpt-review/codex_response.md`，逐条记录采纳、部分采纳、暂缓和未解决分歧。
- 改动：新增 `.gpt-review/revised_plan.md`，把下一步进场研究调整为 `reclaim_quality_matrix`、`momentum_pullback_definition_ab`、`relative_strength_soft_gate` 三个离线实验，并明确 checkpoint 前不修改 live/paper。
- 改动：更新 `TODO.md`，加入 GPT 评审后形成的可执行任务：分层归因、R 倍数经济指标、ATR 标准化、固定 opportunity set 和三个离线实验。
- 改动：更新 `开发计划.md`，记录 GPT 复审结论和下一优先级变化。
- 影响：仅整理评审和实验计划，不修改 `settings.toml`、交易策略代码、数据库或 paper 状态机。
- 验证：已读取 GPT 评审附件并保存归档；人工核对修订版方案与 GPT 结论一致。
- Git：`d658a7b` (`Record GPT entry review plan`)。

## 2026-07-08

### 17:28:08 +08:00 - 增加 7 月 16 日 checkpoint review 一键脚本
- 类型：脚本 / 文档 / TODO / 报告 / Git
- 改动：新增 `scripts/run_paper_checkpoint_review.ps1`，用于 2026-07-16 手动执行阶段检查；脚本先确认 `config/settings.toml` 无 diff，再运行 `paper checkpoint --fail-on-not-ready`。
- 改动：脚本只有在 checkpoint 返回 `formal_audit_ready` 时，才继续运行 `paper audit`、`entry_reclaim_confirm_1bar` shadow replay 和 `relative_strength_gate` shadow replay；若 checkpoint 不 ready，直接停止并返回 exit code 2。
- 改动：脚本支持 `-CheckpointOnly` 和 `-NoObsidian`，便于只跑 gate 或只写项目报告目录。
- 改动：更新 `2026-07-16-paper-checkpoint-runbook.md`，将一键脚本作为推荐入口，同时保留手动分步命令。
- 改动：更新 `TODO.md`，记录 2026-07-16 一键执行脚本已准备完成。
- 影响：脚本只生成诊断报告，不修改 `settings.toml`、策略参数、数据库结构或 paper 状态；formal audit 之后仍需人工读报告再决定是否设计 A/B。
- 验证：已运行 PowerShell 语法解析、旧窗口 `.\scripts\run_paper_checkpoint_review.ps1 -Account demo -StartDate 2026-06-19 -EndDate 2026-07-02 -NoObsidian -CheckpointOnly`，返回 `exit_code=0` 并生成 `reports/2026-07-08/paper_checkpoint_2026-06-19_2026-07-02_demo_v6.md`；已运行 `python tests\test_paper_checkpoint.py`、`python -m compileall main.py src tests`；确认 `git diff -- config/settings.toml` 为空。
- Git：计划提交 `Add paper checkpoint review script`。

### 17:25:15 +08:00 - 增加 checkpoint 严格退出码
- 类型：代码 / 文档 / 测试 / Git
- 改动：`python main.py paper checkpoint ...` 新增 `--fail-on-not-ready`，只有 `verdict=formal_audit_ready` 时返回 0，其他 verdict 返回 2，便于 2026-07-16 当天用脚本或 PowerShell 自动分流。
- 改动：更新 `2026-07-16-paper-checkpoint-runbook.md`，补充严格模式命令和退出码含义。
- 影响：默认 checkpoint 行为不变；不修改 `settings.toml`、策略参数、数据库结构或 paper 状态。
- 验证：已运行 `python tests\test_paper_checkpoint.py`、`python -m compileall main.py src tests`、旧窗口 `python main.py paper checkpoint --account demo --start-date 2026-06-19 --end-date 2026-07-02 --no-obsidian --fail-on-not-ready`，返回 `exit_code=0`；确认 `git diff -- config/settings.toml` 为空。
- Git：计划提交 `Add checkpoint strict exit mode`。

### 17:23:41 +08:00 - 增强 paper checkpoint 终端摘要
- 类型：代码 / 报告 / 测试 / 文档 / Git
- 改动：`python main.py paper checkpoint ...` 现在除写 Markdown 报告外，会直接在终端输出 `verdict`、`data_link_verdict`、`config_hash_stable`、daily/4h 成功数、opportunities、mature、right_censored_ratio、entered_trades 和 `next_action`。
- 改动：新增 `checkpoint_summary_lines`，让 CLI 摘要逻辑集中在 `src/crypto_trading_system/paper_checkpoint.py`，避免 `main.py` 中散落计数规则。
- 改动：更新 `tests/test_paper_checkpoint.py`，覆盖终端摘要必须暴露 verdict、成熟样本、右截尾比例和 next action。
- 改动：更新 `2026-07-16-paper-checkpoint-runbook.md`，说明 checkpoint 命令会直接输出关键字段，若终端摘要与报告不一致，应以报告正文和 `Raw Summary` 为准并暂停 formal audit。
- 改动：生成旧窗口烟测报告 `reports/2026-07-08/paper_checkpoint_2026-06-19_2026-07-02_demo_v2.md`，终端输出显示 `verdict=formal_audit_ready`、`data_link_verdict=partial_pass`、`mature=51`、`right_censored_ratio=34.6%`。
- 影响：不修改 `settings.toml`、策略参数、数据库结构或 paper 状态；仅增强 7/16 执行时的人机反馈。
- 验证：已运行 `python tests\test_paper_checkpoint.py`、`python -m compileall main.py src tests`、`python main.py paper checkpoint --account demo --start-date 2026-06-19 --end-date 2026-07-02 --no-obsidian`；确认 `git diff -- config/settings.toml` 为空。
- Git：计划提交 `Print paper checkpoint summary`。

### 17:21:02 +08:00 - 准备 7 月 16 日 paper checkpoint 执行手册
- 类型：文档 / TODO / Git
- 改动：新增 `2026-07-16-paper-checkpoint-runbook.md`，把 2026-07-16 当天的执行顺序固化为检查工作区与 `settings.toml`、运行 `paper checkpoint`、按 verdict 分流、必要时运行 formal audit 与两个 shadow replay。
- 改动：runbook 明确 `formal_audit_ready`、`wait_for_more_data`、`interim_report_required` 三种分支，以及不得启动正式 A/B 的红线。
- 改动：更新 `TODO.md`，记录 2026-07-16 阶段检查 runbook 已准备完成。
- 影响：仅新增执行文档，不修改策略配置、代码逻辑、数据库或 paper 状态。
- 验证：确认 `git diff -- config/settings.toml` 为空；检查 runbook 包含 checkpoint 命令、formal audit 命令、shadow replay 命令和禁止事项。
- Git：计划提交 `Add July 16 checkpoint runbook`。

### 17:18:33 +08:00 - 增加 paper checkpoint 阶段检查命令
- 类型：代码 / 报告 / 测试 / TODO / Git
- 改动：新增 `src/crypto_trading_system/paper_checkpoint.py`，实现 `python main.py paper checkpoint --account demo --start-date ... --end-date ...`，用于在 2026-07-16 先判断观察窗口是否适合进入 formal audit。
- 改动：checkpoint 报告汇总 data link gate、config hash 稳定性、成熟样本数、右截尾比例、entered trades 数量、opportunity 分类，以及 `entry_reclaim_confirm_1bar` / `relative_strength_gate` 两个 shadow replay 摘要。
- 改动：`main.py` 新增 `paper checkpoint` 子命令，支持 `--no-obsidian`；命令只读数据库和 K 线缓存，只写 Markdown 报告，不修改 `settings.toml`、paper plans、events、snapshots 或 paper 状态机。
- 改动：新增 `tests/test_paper_checkpoint.py`，覆盖 formal audit ready、config hash drift 降级、右截尾过高等待更多样本，以及报告关键小节和下一步命令。
- 改动：生成旧窗口烟测报告 `reports/2026-07-08/paper_checkpoint_2026-06-19_2026-07-02_demo_v1.md`；旧窗口 verdict=`formal_audit_ready`，data_link=`partial_pass`，mature=51，right_censored_ratio=34.6%，config_hash 稳定。
- 改动：更新 `TODO.md`，将 2026-07-16 阶段检查入口明确为 `python main.py paper checkpoint --account demo --start-date 2026-07-03 --end-date 2026-07-16`。
- 影响：本次只是把 7/16 检查口径固化为命令和报告，不改变策略配置，不启动 A/B，不改 live paper 行为。
- 验证：已运行 `python tests\test_paper_checkpoint.py`、`python tests\test_paper_audit.py`、`python tests\test_paper_shadow_replay.py`、`python -m compileall main.py src tests`、`python main.py paper checkpoint --account demo --start-date 2026-06-19 --end-date 2026-07-02 --no-obsidian`；确认 `git diff -- config/settings.toml` 为空。
- Git：计划提交 `Add paper checkpoint command`。

### 17:14:04 +08:00 - 增加 relative strength shadow replay
- 类型：代码 / 报告 / 测试 / TODO / Git
- 改动：扩展 `src/crypto_trading_system/paper_shadow_replay.py`，新增 `relative_strength_gate` variant，用信号后约 24 小时内标的 4h 收盘收益相对 BTC/ETH 平均收益的差值做离线过滤诊断。
- 改动：`python main.py paper shadow-replay --variant relative_strength_gate` 现在会输出 symbol return、benchmark return 和 relative strength，过滤弱相对强度样本后再标记 `filtered_loser`、`missed_winner`、`filtered_unknown` 或 `kept_by_relative_strength`。
- 改动：更新 `tests/test_paper_shadow_replay.py`，新增弱相对强度且 baseline 为 stop-first 时应分类为 `filtered_loser` 的测试。
- 改动：生成旧窗口报告 `reports/2026-07-08/paper_shadow_replay_relative_strength_gate_2026-06-19_2026-07-02_demo_v1.md`；结果显示 opportunities=71、baseline_entries=61、variant_entries=27、filtered_loser=13、missed_winner=4、kept_by_relative_strength=29。
- 改动：更新 `TODO.md`，将 `relative_strength_gate` shadow replay MVP 标记完成。
- 影响：本次仍是离线诊断能力和审查报告，不修改 `settings.toml`、paper plans、events、snapshots 或 live paper 状态机。
- 验证：已运行 `python tests\test_paper_shadow_replay.py`、`python -m compileall main.py src tests`、`python main.py paper shadow-replay --account demo --start-date 2026-06-19 --end-date 2026-07-02 --variant relative_strength_gate --no-obsidian`；确认 `git diff -- config/settings.toml` 为空。
- Git：计划提交 `Add relative strength shadow replay`。

### 17:09:21 +08:00 - 增加 entry reclaim shadow replay
- 类型：代码 / 报告 / 测试 / TODO / Git
- 改动：新增 `src/crypto_trading_system/paper_shadow_replay.py`，实现 `entry_reclaim_confirm_1bar` 离线 shadow replay，用旧窗口 opportunity audit 样本重放“首次 4h 收盘站回 entry_high 后，再等下一根 4h 确认”的入场假设。
- 改动：`main.py` 新增 `python main.py paper shadow-replay --account demo --start-date ... --end-date ... --variant entry_reclaim_confirm_1bar [--no-obsidian]`，命令只生成报告，不修改 `settings.toml`、paper plans、events、snapshots 或数据库状态。
- 改动：新增 `tests/test_paper_shadow_replay.py`，覆盖确认入场会过滤 stop-first 路径、跳过 near-TP1 路径会标记 `missed_winner`、报告包含 Summary/Decision Counts/Raw Summary。
- 改动：生成旧窗口报告 `reports/2026-07-08/paper_shadow_replay_entry_reclaim_confirm_1bar_2026-06-19_2026-07-02_demo_v2.md`；结果显示 opportunities=71、baseline_entries=61、variant_entries=36、filtered_loser=11、missed_winner=3、delayed_entry=36。
- 改动：更新 `TODO.md`，将 `entry_reclaim_confirm_1bar` shadow replay MVP 标记完成，保留 `relative_strength_gate` shadow replay 待完成。
- 影响：本次只是离线诊断能力和审查报告，不部署新策略，不改变 live paper 配置或状态机。
- 验证：已运行 `python tests\test_paper_shadow_replay.py`、`python tests\test_paper_audit.py`、`python -m compileall main.py src tests`、`python main.py paper shadow-replay --account demo --start-date 2026-06-19 --end-date 2026-07-02 --variant entry_reclaim_confirm_1bar --no-obsidian`；确认 `git diff -- config/settings.toml` 为空。
- Git：计划提交 `Add entry reclaim shadow replay`。

### 17:03:18 +08:00 - 增加 paper audit 数据链路一致性检查
- 类型：代码 / 报告 / 测试 / TODO / Git
- 改动：扩展 `src/crypto_trading_system/paper_audit.py`，新增 `RunTypeHealth`、`DataLinkHealth` 和 `build_data_link_health`，在 `paper audit` 中输出 daily/4h 预期次数、实际次数、成功/失败/运行中、成功率、最新运行时间、config hash 稳定性、stale running、重复事件和不可能事件顺序。
- 改动：更新 `tests/test_paper_audit.py`，新增 data link health 测试，覆盖单日 daily/4h 预期运行数、成功率、config hash 稳定和 verdict。
- 改动：生成 `reports/2026-07-08/paper_opportunity_audit_2026-06-19_2026-07-02_demo_v5.md`；旧窗口 Data Link Health 显示 daily_full 14/14 成功、paper_4h_update 70 次中 69 成功 1 失败、config hash 稳定、stale running=0、duplicate_events=0、impossible_event_order=0，整体 `partial_pass`。
- 改动：更新 `TODO.md`，将 `paper audit` 补强任务标记完成，剩余 7/16 前重点转向 shadow replay。
- 影响：不修改 `settings.toml`、live paper 状态机或数据库结构；仅增强离线审查报告。
- 验证：`python tests\test_paper_audit.py` 通过；`python -m compileall main.py src tests` 通过；`python main.py paper audit --account demo --start-date 2026-06-19 --end-date 2026-07-02 --no-obsidian` 成功；`git diff -- config/settings.toml` 为空。
- Git：计划提交 `Add paper audit data link health`。

### 16:58:24 +08:00 - 增加 paper audit opportunity funnel
- 类型：代码 / 报告 / 测试 / TODO / Git
- 改动：扩展 `src/crypto_trading_system/paper_audit.py`，新增 `FunnelRow` 和 `build_opportunity_funnel`，在 `paper audit` 报告中输出 scan candidates、BUY_CANDIDATE、WATCH_ONLY、REJECT、RISK_OFF blocked、RECLAIM_PENDING、entered、TP1 和 stopped 的转化路径。
- 改动：更新 `tests/test_paper_audit.py`，新增 funnel 单元测试，覆盖 scan action 分布、RISK_OFF blocked、entered plans 和 stopped plans 统计。
- 改动：生成 `reports/2026-07-08/paper_opportunity_audit_2026-06-19_2026-07-02_demo_v4.md`；旧窗口 funnel 显示 scanned_candidates=70、buy_candidates=0、watch_only_candidates=47、reject_candidates=23、risk_off_blocked_candidates=70、reclaim_pending_plans=1、entered_plans=0。
- 改动：更新 `TODO.md`，标记 `paper audit` 的 opportunity funnel 已完成，剩余补强项为数据链路一致性检查。
- 影响：不修改 `settings.toml`、live paper 状态机或数据库结构；仅增强离线审查报告。
- 验证：`python tests\test_paper_audit.py` 通过；`python -m compileall main.py src tests` 通过；`python main.py paper audit --account demo --start-date 2026-06-19 --end-date 2026-07-02 --no-obsidian` 成功；`git diff -- config/settings.toml` 为空。
- Git：计划提交 `Add paper audit opportunity funnel`。

### 00:57:15 +08:00 - 增强 paper audit 成熟样本与 R 倍数口径
- 类型：代码 / 报告 / 测试 / TODO / Git
- 改动：扩展 `src/crypto_trading_system/paper_audit.py`，为 opportunity audit 增加 `maturity_status`、`right_censored`、`classification_final`、`observation_bars`、`mfe_r`、`mae_r`、`counterfactual_pnl_r`、`first_hit` 与 R 倍数汇总。
- 改动：新增 `OpportunityReconciliation`，在报告中输出全账户与正式窗口内 `RECLAIM_PENDING` 原始事件数、按 `plan_id` 去重后的 reclaim plans、scan candidate opportunities、entered false entries 和最终分类样本数，解释事件数与 audit 样本数差异。
- 改动：更新 `tests/test_paper_audit.py`，覆盖 mature avoided loser、missed winner R 倍数、短路径 `right_censored`、reconciliation raw vs deduped 统计，以及报告新增小节。
- 改动：生成增强版旧窗口报告 `reports/2026-07-08/paper_opportunity_audit_2026-06-19_2026-07-02_demo_v2.md`；该报告显示 mature opportunities=51、right_censored opportunities=27、account total reclaim pending events=107、window raw reclaim pending events=83、final classified opportunities=78、mature defense net R=-14.42。
- 影响：不修改 `settings.toml`、live paper 状态机或数据库结构；本次只增强离线 audit 报告口径。
- 验证：`python tests\test_paper_audit.py` 通过；`python -m compileall main.py src tests` 通过；`python main.py paper audit --account demo --start-date 2026-06-19 --end-date 2026-07-02 --no-obsidian` 成功；`git diff -- config/settings.toml` 为空。
- Git：计划提交 `Enhance paper audit maturity metrics`。

### 00:43:12 +08:00 - 落地 GPT 复核后的 audit 与 shadow replay 路线
- 类型：文档 / TODO / Git
- 改动：新增 `2026-07-08-audit-shadow-replay-plan.md`，将 GPT 复核意见整理为可执行路线：2026-07-16 改为阶段检查点，补强 `paper audit` 的样本成熟、右截尾、R 倍数、`RECLAIM_PENDING_SET=104` 到 audit 样本 78 的 reconciliation、opportunity funnel 和数据链路一致性要求。
- 改动：更新 `TODO.md`，将 7/16 后续工作拆成阶段检查、audit 补强、shadow replay、旧窗口增强版复核和正式 A/B 决策五项任务。
- 改动：更新 `2026-07-06-abtest-plan.md`，追加 2026-07-08 修订口径，明确正式 A/B 之前先做 `entry_reclaim_confirm_1bar` 与 `relative_strength_gate` 的 shadow replay，且不修改 live paper 配置。
- 改动：保存 `.gpt-review/current_packet.md`、`.gpt-review/gpt_review.md` 与 `.gpt-review/codex_response.md`，保留本轮 GPT 评审包、GPT 要点摘要和 Codex 采纳记录。
- 影响：仅文档和计划变更，不修改 `settings.toml`、策略代码、数据库或 paper 状态。
- 验证：检查新增计划文件存在；`git diff -- config/settings.toml` 为空；本次未运行代码测试。
- Git：计划提交 `Add audit shadow replay plan`。

### 00:22:33 +08:00 - 记录 7 月 6 日 A/B 实验计划
- 类型：文档 / TODO / Git
- 改动：新增 `2026-07-06-abtest-plan.md`，记录 7/2 验收后、7/7 `paper audit` 后的工作背景，明确下一轮 A/B 方向优先围绕 `entry_reclaim_confirm_1bar` 和 `relative_strength_gate`，但必须等 2026-07-16 左右新窗口 audit 后再决定是否执行。
- 改动：更新 `TODO.md`，新增“下一次 `paper audit` 后再决定是否启动 A/B”的待办，强调在此之前不修改 `settings.toml`。
- 改动：按提交规则一并纳入 2026-07-08 00:10 自动 4h 任务生成的 `reports/2026-07-08/` 报告。
- 影响：仅新增计划文档和 TODO 记录，不修改策略代码、默认配置、数据库或 paper 状态。
- 验证：检查文档已生成；`git diff -- config/settings.toml` 为空。
- Git：计划提交 `Add July 6 A/B experiment plan`。

## 2026-07-07

### 23:56:13 +08:00 - 新增 paper opportunity audit 报告
- 类型：代码 / 报告 / 测试 / TODO / Git
- 改动：新增 `python main.py paper audit --account demo --start-date ... --end-date ...`，生成 BTC/ETH 正式窗口基准、`RECLAIM_PENDING`/`WATCH_ONLY`/`REJECT` opportunity audit，以及 entered trades 逐笔复盘。
- 改动：新增 `src/crypto_trading_system/paper_audit.py` 和 `tests/test_paper_audit.py`；更新 `TODO.md`，将 opportunity audit、BTC/ETH 基准和 8 笔 entered trades 复盘标记完成。
- 结果：生成 `reports/2026-07-07/paper_opportunity_audit_2026-06-19_2026-07-02_demo_v1.md`；正式窗口 BTC -2.13%、ETH -0.49%，整体偏横盘；opportunity 分类为 `avoided_loser=25`、`missed_winner=12`、`false_entry=7`、`neutral_or_unknown=34`；entered trade verdict 为 `review_selection_and_entry`。
- 影响：不修改 `settings.toml`、不改策略参数、不补跑 paper 状态；命令只生成审查报告，按需补齐 K 线缓存但不提交本地数据库。
- 验证：`python tests\test_paper_audit.py` 通过；`python -m compileall main.py src tests` 通过；`python main.py paper audit --account demo --start-date 2026-06-19 --end-date 2026-07-02 --no-obsidian` 成功；`git diff -- config/settings.toml` 为空。
- Git：计划提交 `Add paper opportunity audit report`。

## 2026-07-02

### 23:45:17 +08:00 - 记录 7 月 2 日后两周观察路线
- 类型：文档 / TODO / Git
- 改动：新增 `2026-07-02-next-two-week-observation-plan.md`，明确 7/2 后下一阶段不是立即优化策略，而是冻结配置、继续 daily + 4h、补 BTC/ETH 基准、新增 opportunity audit、逐笔复盘 entered trades，并在样本足够后再决定是否改选币、入场或退出。
- 改动：更新 `TODO.md`，新增“2026-07-02 后两周观察路线”任务组，列出冻结配置、opportunity audit、BTC/ETH 基准、8 笔 entered trades 复盘和两周后归因决策。
- 影响：仅新增计划文档和任务清单，不修改 `settings.toml`、交易策略、定时任务或数据库；当前默认行动仍是 `keep_observing`。
- 验证：确认工作区初始干净，`settings.toml` SHA256 保持 `be7ec39ec21f6a83...`。
- Git：计划提交 `Add post-acceptance observation plan`。

### 23:23:56 +08:00 - 生成 7 月 2 日 paper 阶段性验收报告
- 类型：文档 / 报告 / Git
- 改动：新增 `2026-07-02-paper-acceptance-review.md`，按“近三周背景观察、两周连续稳定样本”的口径完成 paper 阶段性验收，覆盖数据链路、`RISK_OFF`、`RECLAIM_PENDING`、42-bar holding、TP1 EMA trailing、收益风险和 downgrade rules。
- 影响：仅新增验收报告，不修改 `settings.toml`、交易策略、定时任务或数据库；总体 verdict 写为 `keep_observing`，不将其解释为策略长期盈利能力已被证明。
- 验证：使用 `python main.py db status`、`python main.py db stability --days 14`、`reports/2026-07-02/paper_report_2026-07-02_demo_v1.md` 与 `reports/2026-07-02/paper_observation_dashboard_2026-07-02_demo_v1.md` 作为证据；确认 `settings.toml` SHA256 仍为 `be7ec39ec21f6a83...`。
- Git：计划提交 `Add July 2 paper acceptance review`。

## 2026-06-24

### 23:35:22 +08:00 - 提交 daily 运行说明文档补充
- 类型：文档 / Git
- 改动：按用户要求将 `为什么未来三周每天运行daily.md` 的本地修改纳入版本控制，内容补充三周后 keep / retest / reject 验收思路和关注指标。
- 影响：仅提交说明文档，不修改 `settings.toml`、交易策略、定时任务或数据库。
- 验证：检查 `git diff -- 为什么未来三周每天运行daily.md` 确认目标文件存在修改；提交前确认 `settings.toml` 未纳入变更。
- Git：计划提交 `Track daily run rationale additions`。

### 23:03:50 +08:00 - 补充 7 月 2 日 paper 观察验收标准
- 类型：文档 / 报告 / Git
- 改动：新增 `2026-07-02-paper-acceptance-criteria.md`，将 7 月 2 日前 paper 观察的验收标准整理为数据链路、`RISK_OFF`、`RECLAIM_PENDING`、42 根 4h 持仓、TP1 EMA trailing stop 与总体策略六个决策问题。
- 影响：仅新增复盘文档，不修改 `settings.toml`、交易策略、定时任务或数据库；为 2026-07-02 验收提供统一判定口径。
- 验证：检查文档已生成；提交时按项目规则纳入当前未跟踪的 `reports/` 自动报告；不纳入用户已有未提交修改 `为什么未来三周每天运行daily.md`。
- Git：计划提交 `Add July 2 paper acceptance criteria`。

## 2026-06-21

### 16:39:26 +08:00 - 修复企业微信数据库状态检查
- 类型：脚本 / 运维 / 测试 / Git
- 改动：修复 `scripts/run_logged_paper_task.ps1` 中企业微信通知的数据库确认逻辑，将 inline Python 从 `python -c` 多行参数调用改为 `python -` stdin 调用，避免计划任务/PowerShell 环境下多行脚本被截断导致 `SyntaxError`。
- 影响：4h 与 daily 完成通知仍会附带 `database: run_id=... run_type=... status=... snapshots=... events=...`；本次修复不修改 `settings.toml`、交易策略或 paper plan。
- 验证：用 2026-06-21 16:10 真实 4h run `20260621_081003_20ee7d9a` 验证数据库确认行返回 `status=success snapshots=4 events=1`；PowerShell `[scriptblock]::Create(...)` 解析通过；`python tests\test_database.py` 通过；`python -m compileall main.py src tests` 通过；`settings.toml` SHA256 保持 `be7ec39ec21f6a83...`。
- Git：计划提交 `Fix database status notification check`。

### 12:55:43 +08:00 - 企业微信通知增加数据库确认
- 类型：脚本 / 运维 / 测试 / Git
- 改动：增强 `scripts/run_logged_paper_task.ps1` 的企业微信通知内容，任务结束后从输出中提取 `run_id`，再查询 SQLite `runs`、`paper_snapshots`、`paper_events`，在通知中追加 `database: run_id=... run_type=... status=... snapshots=... events=...`。
- 影响：daily 与 4h 通知会同时显示脚本完成状态和数据库落库状态；不修改 `settings.toml`、交易策略或 paper plan。
- 验证：PowerShell `[scriptblock]::Create(...)` 语法解析通过；`python tests\test_database.py` 通过；`python -m compileall main.py src tests` 通过；未手动触发真实 daily/4h 任务，避免污染运行样本。
- Git：计划提交 `Include database status in task notifications`。

## 2026-06-18

### 23:25:15 +08:00 - 增强三周观察仪表
- 类型：代码 / 报告 / 测试 / 文档 / Git
- 改动：在 `python main.py observation-dashboard` 中新增三块观察口径：`Run Health / 自动任务健康`、`Stale Running Run 检测`、`42-bar Holding Review`。
- 改动：`Run Health` 汇总最近 24h 的 `daily_full` / `paper_4h_update` 成功、失败、running 数，并列出最新 daily 与 4h run；`Stale Running Run 检测` 列出超过 2h 仍为 `running` 的 run，并给出 `mark-run-failed` 建议命令；`42-bar Holding Review` 汇总超过 42 根 4h（168h）的持仓、首次观测超过阈值时的价格/PnL、最新价格/PnL、阈值后最高/最低价格与浮盈亏、后续 outcome。
- 改动：新增测试 `test_observation_dashboard_includes_run_health_stale_and_42_bar_review`，并生成 `reports/2026-06-18/paper_observation_dashboard_2026-06-18_demo_v3.md` 作为当前证据报告；更新 `TODO.md` 将三周观察仪表增强项标记完成。
- 影响：不修改 `settings.toml`，不修改交易策略，不新增或修改 paper plan；daily 与 4h 后续运行会自动带出新增观察小节。
- 验证：`python tests\test_database.py` 通过；`python tests\test_research_tools.py` 通过；`python -m compileall main.py src tests` 通过；`python main.py observation-dashboard --account demo --no-obsidian` 成功生成 v3；`config_hash` 保持 `be7ec39ec21f6a83`。
- Git：计划提交 `Enhance observation dashboard monitoring`。

### 22:48:25 +08:00 - RECLAIM_PENDING 机会成本复盘
- 类型：实验 / 报告 / 文档 / Git
- 改动：生成 `reports/2026-06-18/reclaim_pending_opportunity_cost_review_2026-06-18_v1.md`，并同步到 Obsidian Reports；更新 Obsidian `CryptoTrading 实验日志.md` 记录实验背景、样本、结论和下一步。
- 结果：现有 `RECLAIM_PENDING` 样本全部来自 ONDOUSDT plan `9734a33dea2e`，8 次事件价格均低于 `entry_low=0.394505`，没有一次进入计划入场区间或 4h close reclaim `entry_high=0.411568`；当前不能证明 `entry_reclaim_close` 造成明显机会成本。
- 影响：不修改 `settings.toml`，不新增/修改 paper plan，不运行 backtest 或 daily/4h 任务；仅基于 SQLite paper events/snapshots 和既有报告做离线复盘。
- 验证：确认报告文件生成；`python main.py db status` 显示数据库健康；`_config_hash(Path("config/settings.toml"))` 保持 `be7ec39ec21f6a83`。
- Git：计划提交 `Review reclaim pending opportunity cost`。

### 22:14:16 +08:00 - daily 与 4h 任务完成后发送企业微信通知
- 类型：脚本 / 运维 / 文档 / Git
- 改动：在 `scripts/run_logged_paper_task.ps1` 增加企业微信机器人通知逻辑；`daily` 与 `paper_4h` 两种模式成功完成时发送 `completed` 通知，失败时发送 `failed` 通知。
- 改动：通知 webhook 从环境变量读取，依次支持 `CRYPTO_TRADING_WECOM_WEBHOOK_URL`、`WECHAT_WORK_WEBHOOK_URL`、`WECOM_WEBHOOK_URL`、`QYWX_WEBHOOK_URL`，避免把密钥写入仓库；未配置 webhook 时仅写日志 `notification skipped`，不影响任务成功/失败状态。
- 影响：无需重新注册 Windows 任务；`CryptoTrading_DailyPaperUpdate` 与 `CryptoTrading_4H_PaperUpdate` 均通过同一封装器执行，下一次运行会自动使用新通知逻辑。
- 验证：使用 `[scriptblock]::Create((Get-Content -Raw scripts\run_logged_paper_task.ps1))` 完成 PowerShell 语法解析检查；未手动触发真实 daily/4h 任务，避免污染 paper 观察样本。
- Git：计划提交 `Notify on scheduled task completion`。

### 21:48:50 +08:00 - 提前安装 4h paper 定时任务
- 类型：运维 / 文档 / Git
- 改动：用户确认 2026-06-17 daily 缺失样本的根因为 GPT 会员/用量到期导致的外部执行资源中断，而非脚本、SQLite、定时任务或交易逻辑缺陷；据此提前以 `-RequiredStableDays 1` 安装 `CryptoTrading_4H_PaperUpdate`。
- 改动：更新 `TODO.md`，将 4h 任务安装项标记完成，并保留 daily 连续观察窗口仍从 2026-06-18 起算的说明。
- 影响：4h 任务已注册 00:10、04:10、08:10、12:10、16:10 五个触发器，仅运行 `paper cycle`，不执行 scan 或 add-from-scan；仍需观察 2026-06-19 00:10 首轮 4h run 是否成功。
- 验证：`Get-ScheduledTask -TaskName CryptoTrading_4H_PaperUpdate` 显示任务存在且触发器启用；`Get-ScheduledTaskInfo` 显示 `NextRunTime=2026-06-19 00:10:00`、`LastTaskResult=267011`（尚未首次运行）、`NumberOfMissedRuns=0`。
- Git：计划提交 `Record early 4h task install`。

### 21:42:30 +08:00 - 标记 2026-06-17 daily 缺失样本
- 类型：代码 / 数据库 / 运维 / 测试 / 文档 / Git
- 改动：新增 `python main.py db mark-run-failed --run-id ... --reason ...`，只允许把仍处于 `running` 的 observation run 显式标记为 `failed`，并要求写入失败原因。
- 改动：将 stale run `20260617_120503_5c574dad` 标记为 `failed`；该 run 于 2026-06-17 20:05 +08:00 启动，但未生成 scan、paper snapshots 或 reports，按缺失样本处理，不补跑。
- 改动：更新 `TODO.md`，将 5 天连续观察窗口从 2026-06-18 重新起算；若 2026-06-18 至 2026-06-22 全部成功且 `config_hash` 保持 `be7ec39ec21f6a83`，最早 2026-06-23 再安装 4h 任务。
- 影响：不修改 `settings.toml`，不改变交易策略；本地 SQLite 中 2026-06-17 run 的 `finished_at/status/error_message` 已更新，数据库文件仍不纳入 Git。
- 验证：`python tests\test_database.py` 通过；`python -m compileall main.py src tests` 通过；`python main.py db status` 显示 latest run `20260618_120504_52821c3b` 为 `success`、latest failed run 为 `20260617_120503_5c574dad`；`python main.py db stability --days 5` 预期返回非 0，显示 2026-06-17 `ready=false`、2026-06-18 `ready=true`、`ready_for_4h_task=false`。
- Git：计划提交 `Mark stale daily run failed`。

### 21:33:29 +08:00 - 增强实验结论索引页
- 类型：代码 / 报告 / 测试 / 文档 / Git
- 改动：升级 `python main.py experiment-index`，从“每份报告一行”改为按 `experiment_id` 聚合；仅扫描项目 `reports/`，不读取 Obsidian 作为输入；`*_review_*.md` frontmatter 优先覆盖 `abtest_summary_*.md`，单段 `abtest_*.md` 作为兜底。
- 改动：为 `max_holding_42_exit_review_2026-06-13_v1.md` 与 `max_holding_42_fixed_vs_conditional_review_2026-06-16_v1.md` 补充 `experiment_id`、`verdict`、`reason`、`next_action` 等结构化 frontmatter，并生成 `reports/2026-06-18/experiment_index_2026-06-18_v1.md`。
- 改动：按项目规则同步纳入 2026-06-18 20:05 daily 自动生成的 market scan、paper report、observation dashboard 与候选图表。
- 原因：A/B、summary 和 review 报告数量增加后，原索引需要人工扫描大量重复行；按实验聚合后可直接查看综合结论、核心变更、下一步和证据报告。
- 影响：不修改 `settings.toml` 或交易策略配置；Obsidian 仍作为索引输出目标，不作为数据输入源。
- 验证：`python tests\test_research_tools.py` 通过；`python -m compileall main.py src tests` 通过；`python main.py experiment-index` 成功输出项目与 Obsidian 索引；`python main.py db status` 显示 2026-06-18 daily run `20260618_120504_52821c3b` 成功；`config_hash` 保持 `be7ec39ec21f6a83`。
- Git：计划提交 `Aggregate experiment conclusion index`。

## 2026-06-16

### 23:02:12 +08:00 - 补充实验索引与三周观察仪表待办
- 类型：文档 / Git
- 改动：在 `TODO.md` 新增两项待办：增强实验结论索引页，以及增强 3 周观察仪表的 daily 汇总指标。
- 原因：报告数量增加后，实验结论和 paper 观察证据开始分散，需要把实验名、时间段、结论、`keep/retest/reject`、下一步，以及 `RECLAIM_PENDING`、TP1 EMA stop、开放持仓时长、RISK_OFF 新计划等三周复盘证据集中管理。
- 影响：仅更新任务清单，不修改策略代码、`settings.toml`、定时任务或数据库。
- 验证：检查 `TODO.md` 已在实验索引和观察仪表既有完成项旁新增两条未完成增强任务；`git status` 仅包含文档变更。
- Git：计划提交 `Add experiment index and observation dashboard todos`。

### 20:19:51 +08:00 - 跟踪 2026-06-16 daily 自动报告
- 类型：报告 / 文档 / Git
- 改动：将 2026-06-16 20:05 daily 自动生成的 market scan、paper report、three-week observation dashboard 和对应 5 张候选 SVG 图表纳入版本控制。
- 原因：项目规则要求提交生成的 `reports/`，便于三周 paper 观察期回溯每日样本和报告证据。
- 影响：不修改策略代码、`settings.toml` 或本地 SQLite 数据库；仅跟踪已生成的 Markdown/SVG 报告产物。
- 验证：定时任务返回码为 0；数据库 latest run 为 `20260616_120503_7c6775dd` 且 `status=success`；`config_hash` 保持 `be7ec39ec21f6a83`；报告文件与图表文件均存在。
- Git：计划提交 `Track 2026-06-16 daily reports`。

### 14:32:05 +08:00 - 固定 settings.toml 的 Git 换行规则
- 类型：配置 / 文档 / Git
- 改动：新增 `.gitattributes`，将 `config/settings.toml` 显式设置为 `text eol=lf`，并将 `.gitattributes` 自身固定为 LF。
- 原因：本机全局 `core.autocrlf=true` 会在 Git 触碰文件时提示或尝试把 LF 转为 CRLF；`settings.toml` 的 `config_hash` 依赖原始字节，换行变化会导致 paper 观察窗口出现不必要的 hash drift。
- 影响：不修改 `settings.toml` 内容，不改变策略参数；以后 `git restore`、checkout、merge 等操作应保持该文件 LF，降低误操作导致 `config_hash` 变化的风险。
- 验证：`git ls-files --eol -- config/settings.toml .gitattributes` 显示 `config/settings.toml` 命中 `attr/text eol=lf`；`_config_hash(Path("config/settings.toml"))` 仍为 `be7ec39ec21f6a83`；`settings.toml` 未出现在待提交变更中。
- Git：计划提交 `Pin settings line endings for stable config hash`。

### 10:05:00 +08:00 - 补跑固定 vs 条件式 42 根第三窗口
- 类型：实验 / 报告 / 文档 / Git
- 实验：继续 `max_holding_42_fixed_vs_conditional_sensitive`，补跑 `2023-07-01 -> 2024-07-01`，仍使用固定 `dynamic_master_full.json`、`max-symbols=40`、sensitive 策略与 42 根阈值，唯一变量为 `max_holding_bars_conditional=false -> true`。
- 结果：条件版 trades 769 -> 758、closed_trades 207 -> 197、胜率 49.76% -> 45.69%、PF 1.32 -> 1.20、Sharpe 1.40 -> 0.89、MDD 19.81% -> 20.69%、Net 38.96% -> 22.26%、stop rate 47.34% -> 48.22%。
- 分层：第三窗口全部闭合交易均为 `RISK_ON`，净 PnL 3896.37 -> 2225.91；证明条件式延迟持有在更早强趋势窗口反而保留了更多回吐仓位。
- 结论：`reject_candidate`。三窗口中条件版 2 段变差、3 段 MDD 均更高；不部署 `max_holding_bars_conditional=true`，下一步回到固定 42 根的 keep review，或另开 EMA20 斜率确认实验。
- 约束：未修改 `settings.toml`；保留用户已有暂存 `# test` 原样，不纳入本次提交。
- Git：计划提交 `Record third fixed versus conditional 42-bar window`。

### 00:10:00 +08:00 - 实验：固定 42 根退出 vs 条件式 42 根退出
- 类型：实验 / 报告 / 文档 / Git
- 实验：`max_holding_42_fixed_vs_conditional_sensitive`，固定 sensitive 策略、418-symbol master、`max-symbols=40` 与 42 根阈值，唯一变量为 `max_holding_bars_conditional=false -> true`。
- 结果：早期窗口条件版 Net 31.86% -> 27.57%、PF 1.48 -> 1.38、Sharpe 1.31 -> 1.21、MDD 20.66% -> 21.04%；近端窗口 Net 15.95% -> 30.75%、PF 1.31 -> 1.64、Sharpe 0.86 -> 1.42、MDD 11.05% -> 12.40%。两段 closed_trades 分别保持 134 与 110。
- 分层：差异主要来自 `RISK_ON`；早期净 PnL 3226.48 -> 2911.83，近端 1996.22 -> 3480.82；近端 `RISK_OFF` 基本不变。
- 结论：`retest`。条件版在近端捕捉延迟趋势赢家，但早期全面弱于固定退出，且两个窗口 MDD 均上升；暂不修改默认配置，下一步补 `2023-07-01 -> 2024-07-01` 第三非重叠窗口。
- 验证：四份 raw backtest 配置确认 baseline/variant 都为 42 根且 sensitive 参数一致；A/B 报告只列出 conditional bool 一个变化；两段样本均充足、覆盖 700 天、无重叠；生成两份 regime breakdown 与人工复盘报告。
- Git：计划提交 `Record fixed versus conditional 42-bar experiment`。

## 2026-06-15

### 20:15:00 +08:00 - 发现 config_hash 漂移，5 天稳定窗口重置
- 类型：运维 / 文档
- 改动：无代码变更；记录原因与新窗口起点。
- 原因：`b665076`（2026-06-14 晚条件退出实验）向 `settings.toml` 新增了 `max_holding_bars_conditional = false` 一行。该字段值未变，但 `_config_hash` 使用 `read_bytes()` 计算原始字节 hash，文件字节发生变化，导致 hash 从 `311322be2029f063` 变为 `be7ec39ec21f6a83`。今日 20:05 daily run 使用了新 hash，db stability 报告 `config_hash_drift`，6/13–6/14 两天样本作废。
- 影响：5 天稳定窗口重置为 2026-06-15（1/5）；4h 任务安装最早推迟至 **2026-06-20**（需 6/15–6/19 连续 5 天同 hash 且全部 ready）。当前 settings.toml 状态正确，无需任何修改。
- 教训：今后凡修改 `settings.toml`（即使只加注释或默认值行），须在 5 天窗口完成后再操作，或接受重置并更新 TODO 中的预计安装日期。
- 验证：`python main.py db stability --days 5` 显示 3/5、config_hash `be7ec39ec21f6a83`、今日 run ready；6/14 run 仍 ready 但 hash 不一致，稳定性整体仍为 `ready_for_4h_task=false`。


- 类型：代码 / 配置 / 测试 / 文档 / Git
- 改动：A/B 实验定义新增可选 `baseline_overrides`，runner 先构造固定 baseline，再从该 baseline 应用 variant override；新增 `max_holding_42_fixed_vs_conditional_sensitive`，两组均固定 sensitive 组合与 42 根阈值，唯一变量为 `max_holding_bars_conditional=false -> true`。
- 原因：原 `max_holding_42x4h_conditional` 实验以无时间退出为 baseline，无法直接回答条件式 42 根是否优于固定 42 根。
- 影响：不修改默认 `settings.toml`，不影响生产 paper 策略或 daily 的 `config_hash`；仅增强研究 A/B 编排能力。
- 验证：新增测试确认源 settings 不变、两组阈值均为 42、sensitive 参数一致且变更列表只有 conditional bool；`python tests\\test_abtest.py`、`python tests\\test_replay.py`、compileall 和 `git diff --check` 通过。
- Git：计划提交 `Support fixed baseline A/B overrides`。

### 23:43:00 +08:00 - 补交上一轮回测与当日 daily 报告
- 类型：报告 / Git
- 改动：将 2026-06-14 条件式 42-bar A/B 已生成的 8 份原始 dynamic-universe backtest 报告，以及 2026-06-15 20:05 daily 自动生成的 market scan、paper report、observation dashboard 和图表纳入版本控制。
- 原因：上一轮实验提交已包含 A/B 汇总与结论，但原始 baseline/variant backtest 报告仍未跟踪；新实验开始前先清理并固定既有证据边界。
- 影响：仅补交既有生成报告，不运行回测、不修改策略配置或生产数据库。
- 验证：确认 Git 变更仅为 `reports/` 与本条 `dailylog.md`；提交后推送并重新检查工作区。
- Git：计划提交 `Track generated experiment and daily reports`。

## 2026-06-14

### 22:45:00 +08:00 - 实验：条件 42-bar 时间退出（max_holding_42x4h_conditional）
- 类型：代码 / 实验 / 报告 / 测试 / Git
- 改动：新增 `max_holding_bars_conditional` bool 字段（`config.py`、`settings.toml`）；在 `replay.py` 将 42-bar TIME_EXIT 改为条件触发：仅当 `close < EMA20` 或 `close < entry_price` 时才强制退出，否则继续持仓。EMA20 计算复用 `tp1_ema_trailing_stop` 已有路径，零额外开销。`abtest.py` 新增 `holding_time_conditional` 和 `combined_regime_entry_exit_sensitivity_holding_conditional` 两个维度；`experiments.toml` 新增两个实验。测试：新增 `test_conditional_holding_time_override_sets_both_fields`（abtest）、`test_conditional_time_exit_does_not_fire_when_above_entry_and_ema`、`test_conditional_time_exit_fires_when_below_entry`（replay）；全套 10 个测试脚本通过。
- 动机：TIME_EXIT 复盘发现 95 单中 47 单两者均未触及，60/95 在 42-bar 强退后 7 日继续上涨（ORDIUSDT +52.9%、PEPEUSDT +40.6%）；固定退出切掉了延迟启动的赢家，条件退出保留真正停滞/反转的单子。
- walk-forward 结果（两时段均充足样本，418 个 symbol 动态 universe）：
  - 2024-07-01→2025-06-01：Net 2.4%→**27.6%**，PF 1.04→**1.38**，Sharpe 0.23→**1.21**，MDD 18.0%→21.0%（微升），Stop rate 84%→54%
  - 2025-06-01→2026-06-01：Net 3.1%→**30.8%**，PF 1.11→**1.64**，Sharpe 0.26→**1.42**，MDD 20.7%→**12.4%**（改善），Stop rate 86%→47%
  - Sensitive combo 叠加版结果完全相同（settings.toml 默认值已是 production sensitive combo，两个实验的 baseline 一致）。
- 结论：两时段净收益均改善 +25~28pp，PF 和 Sharpe 双升，最近时段 MDD 也改善；自动 verdict=retest（系统规则，不自动写 keep）。下一步需增加第三时段或更早时间段复测，并在通过 3 周 paper 观察后评估是否部署。
- 验证：5 个源文件 + 2 个测试文件，全套测试退出码 0；`git diff --check` 通过；settings.toml 改动仅为默认值 false，不影响生产 config_hash。
- Git：提交 `Add conditional 42-bar time exit experiment`（b665076）。

### 22:50:00 +08:00 - 验证快速连续 4h cycle 的幂等性与无锁运行
- 类型：测试 / 文档 / Git
- 改动：将 4h cycle 集成测试扩展为快速连续执行两轮，校验两个独立 `paper_4h_update` run 均成功、每轮各有 snapshot，且 scan/plan 数量不增加、`ENTERED` 事件不重复。
- 原因：开发计划第 14.3 和 14.6 要求重复 update 不重复写关键事件，快速连续执行两个 paper update 不产生 `database locked`；原测试只覆盖单轮 cycle。
- 影响：不修改生产策略、配置、数据库或定时任务，仅增强 4h 启用前的可执行验收证据。
- 验证：仓库 10 个带 `__main__` 的测试脚本全部退出码 0（含 database、trade_state、scanner_regime、replay、history、universe、abtest、summary、walk-forward、regime analysis）；`python -m compileall -q src main.py tests` 与 `git diff --check` 通过；生产稳定性审计仍为健康的 2/5，自然日门槛未被测试运行污染。
- Git：计划提交 `Verify consecutive 4h paper cycles`。

### 22:36:00 +08:00 - 将数据库底层健康接入 4h 安装门槛
- 类型：代码 / 数据库 / 测试 / 文档 / Git
- 改动：稳定性审计新增 `database_health/database_health_errors`，非修复式检查 schema v2、WAL、`synchronous=NORMAL`、foreign keys、busy timeout=30000、6 张观察表和 11 个必需索引。
- 原因：原先这些指标只由 `db status` 展示，5 天审计没有把它们纳入放行条件；底层配置退化时仍可能错误安装 4h 任务。
- 测试：新增 journal mode 退回 DELETE、删除必需索引、schema version 错配三个拒绝案例。
- 验证：`python tests\\test_database.py` 通过；`python -m compileall -q src main.py` 与 `git diff --check` 通过；生产 `python main.py db stability --days 5` 显示 schema v2、WAL、`synchronous=1`、`foreign_keys=1`、`busy_timeout_ms=30000`、无缺表/缺索引及健康错误，当前自然日样本 2/5，故仍为 `ready_for_4h_task=false`；安装拒绝探针退出码 1、包含稳定性门槛提示且未创建 `CryptoTrading_4H_PaperUpdate`。
- Git：计划提交 `Gate 4h task on database health`。

### 22:21:00 +08:00 - 将同日重复 daily_full 接入稳定性门槛
- 类型：代码 / 数据库 / 运维 / 测试 / 文档 / Git
- 改动：新增 `duplicate_daily_run_dates`，按北京时间自然日列出全部 daily_full run ID/status；同日超过一条即拒绝 4h 安装，不再静默只取最新 run。
- 原因：同日双 success 或失败后补跑会污染“一日一次”的前向观察样本，不能因最后一次成功而被遮蔽。
- 测试：新增同日双 success、同日 failed 后 success 两个拒绝案例；生产库当前 2026-06-13、14 均恰好一条 success。
- 验证：`tests/test_database.py`、`compileall` 与 `git diff --check` 通过；生产输出 `duplicate_daily_run_dates=[]`，两天逐 run 及全局审计继续通过；安装拒绝探针仍为非零且 4h 任务不存在。
- Git：计划提交 `Reject duplicate daily observation runs`。

### 22:08:00 +08:00 - 将 run 生命周期与日志元数据接入稳定性门槛
- 类型：代码 / 数据库 / 日志 / 测试 / 文档 / Git
- 改动：每个 success daily run 新增 `run_metadata_errors` 审计，要求 `finished_at` 存在且不早于 started_at、Git commit 为 40 位十六进制、log_path 非空且文件存在、success 不携带 error_message。
- 原因：避免残缺或手工误标为 success 的 run 只凭 status 通过 5 天门槛，确保运行审计链真实可追溯。
- 测试：稳定性种子补齐 commit 和真实日志；新增缺完成时间、完成时间倒序、日志文件不存在三个拒绝案例。
- 验证：`tests/test_database.py`、`compileall` 与 `git diff --check` 通过；生产两个 run 均为 `run_metadata_errors=[]`，配置、scan、snapshot、报告和 UTC 审计继续通过；安装拒绝探针保持非零且 4h 任务未注册。
- Git：计划提交 `Validate daily run lifecycle`。

### 21:55:00 +08:00 - 将配置口径一致性接入 5 天稳定性门槛
- 类型：代码 / 配置 / 数据库 / 测试 / 文档 / Git
- 改动：稳定窗口内 daily run 必须具有同一个非空 `config_hash`；新增 `observed_config_hashes/config_hash_errors`，并要求 `market_scans.config_hash` 与所属 run 一致。
- 口径：git commit 允许因工程修复跨日变化，不作为失败；策略配置 hash 变化则表示观察条件发生改变，不能拼成同一个 5 天样本。
- 测试：稳定性种子补齐 run/scan config hash；新增跨日配置漂移和 scan 未继承 run hash 两个拒绝案例。
- 验证：`tests/test_database.py`、`compileall` 与 `git diff --check` 通过；生产稳定性输出唯一 `observed_config_hashes=[311322be2029f063]`、`config_hash_errors=[]`，其余 scan/snapshot/report/UTC 审计继续通过；安装拒绝探针仍未注册 4h 任务。
- Git：计划提交 `Require stable observation config`。

### 21:43:00 +08:00 - 将报告 run 元数据完整性接入稳定性门槛
- 类型：代码 / 报告 / 数据库 / 测试 / 文档 / Git
- 改动：三类 daily Markdown 报告必须精确包含对应 `Run ID`、`Run type=daily_full` 与 `数据来源：SQLite`；新增 `report_metadata_errors` 定位具体报告和字段。
- 原因：原门槛只搜索 run_id 任意子串，无法识别报告误标 run type 或漏写 SQLite 来源，展示层可能与结构化主数据错配。
- 测试：稳定性报告种子改为真实元数据格式；新增错误 run type 和缺少 SQLite 来源两个拒绝案例。
- 验证：`tests/test_database.py`、`compileall` 与 `git diff --check` 通过；生产两个 run 的三类报告均为 `report_metadata_errors=[]`，scan 和 snapshot 审计继续通过；安装拒绝探针返回非零码且未注册 4h 任务。
- Git：计划提交 `Validate report run metadata`。

### 21:31:00 +08:00 - 将 scan 汇总与候选明细一致性接入稳定性门槛
- 类型：代码 / 数据库 / 测试 / 文档 / Git
- 改动：每个 daily run 新增 `scan_integrity_errors`，核对 `candidate_count`、`buy_candidate_count`、`watch_only_count` 与 `scan_candidates` 实际行数/action 分组是否一致。
- 门槛：即使存在一条 market scan，只要候选明细缺失或 action 汇总漂移，该 run 也不能 ready，防止三周复盘使用不完整选币样本。
- 测试：稳定性种子现在写入真实 candidate 明细；新增候选总数不一致和 BUY_CANDIDATE 计数不一致两个拒绝案例。
- 验证：`tests/test_database.py`、`compileall` 与 `git diff --check` 通过；生产两个 run 均为 `scan_integrity_errors=[]`、5 行候选明细与汇总一致，snapshot 仍为 4/4；安装拒绝探针继续通过且 4h 任务不存在。
- Git：计划提交 `Validate scan candidate integrity`。

### 21:18:00 +08:00 - 将 snapshot 完整覆盖接入 5 天稳定性门槛
- 类型：代码 / 数据库 / 测试 / 文档 / Git
- 改动：稳定性审计不再只检查 `snapshot_count > 0`，而是按 run 时间范围计算所有应由 paper update 处理的活动计划，输出 `expected_snapshot_count` 与 `missing_snapshot_plan_ids`。
- 口径：同一 daily run 在 add-from-scan 阶段已经归档的旧 WATCHING 计划不要求 snapshot；其余当时活动的计划必须逐一存在。
- 测试：新增两个活动计划只写一个 snapshot 的部分覆盖案例，要求即使 `snapshot_count > 0` 也必须拒绝安装；强化原缺失 snapshot 测试的具体 plan 断言。
- 验证：`tests/test_database.py`、`compileall` 与 `git diff --check` 通过；生产 2026-06-13、14 两个 run 均为 `snapshot_count=4`、`expected_snapshot_count=4`、缺失列表为空；安装拒绝探针继续通过，4h 任务未注册。
- Git：计划提交 `Require complete paper snapshots`。

### 21:04:00 +08:00 - 将 UTC 时间字段审计接入数据库状态与安装门槛
- 类型：代码 / 数据库 / 测试 / 文档 / Git
- 改动：新增 17 个观察时间字段的严格 UTC 审计，要求值可解析且明确以 `Z` 或 `+00:00` 表示零时区；`db status` 输出 `utc_timestamps_ok/utc_timestamp_errors`，5 天稳定性门槛在存在异常时拒绝 4h 安装。
- 诊断：错误条目包含 table、column、rowid 和 value，可直接定位无时区、本地时区或损坏时间戳。
- 测试：新增 `db status` 识别 `+08:00` 时间，以及完整 5 天审计因无时区 snapshot 时间而拒绝安装的测试。
- 验证：`tests/test_database.py`、`compileall` 和 `git diff --check` 通过；生产 `db status` 返回 `utc_timestamps_ok=true`、错误为空，稳定性输出同样无 UTC 错误且保持 `ready_for_4h_task=false`；安装拒绝探针返回非零码，执行前后 4h 任务均不存在。
- Git：计划提交 `Enforce UTC observation timestamps`。

### 20:52:00 +08:00 - 拆分稳定性日期连续性与窗口完整性
- 类型：代码 / 数据库 / 测试 / 文档 / Git
- 改动：`db stability` 的 `consecutive_days` 现在真实反映当前已观察日期是否连续；新增 `required_window_complete` 表示是否已收满要求天数，避免 `2/5` 连续日期被显示为不连续。
- 门槛：`ready_for_4h_task` 仍要求窗口完整、日期连续、每个 run ready、无重复 plan/event 且无外键错误，不降低安装标准。
- 测试：新增 2 天连续进度和 2 天日期断档测试，并补充完整 5 天字段断言。
- 验证：`tests/test_database.py`、`compileall` 与 `git diff --check` 通过；生产审计输出 `observed_day_count=2`、`consecutive_days=true`、`required_window_complete=false`、`ready_for_4h_task=false`；安装拒绝探针继续通过且未注册 4h 任务。
- Git：计划提交 `Clarify database stability progress`。

### 20:43:00 +08:00 - 禁止 4h 任务错过触发后延迟补跑
- 类型：代码 / 运维 / 测试 / 文档 / Git
- 改动：从 `CryptoTrading_4H_PaperUpdate` 设置中移除 `StartWhenAvailable`；电脑休眠或关机期间错过的 4h 时点不再于恢复后补跑，而是等待下一个固定时点。
- 原因：若错过 16:10 后在 20:05 左右恢复，补跑可能与 `CryptoTrading_DailyPaperUpdate` 并发；这与开发计划“不设置 20:10，避免重复和锁冲突”的约束相悖。
- 保留：daily 任务继续允许错过后补跑；4h 任务仍保留 5 个固定触发器、30 分钟执行上限和 `IgnoreNew` 防重入。
- 验证：`tests/test_database.py` 与 PowerShell parser 通过；任务对象探针确认 `StartWhenAvailable=False`、`ExecutionTimeLimit=PT30M`、`MultipleInstances=IgnoreNew`，5 个触发器为 00:10/04:10/08:10/12:10/16:10；现有 daily 仍为 `StartWhenAvailable=True/Ready`，4h 任务仍未注册；`git diff --check` 通过。
- Git：计划提交 `Prevent delayed 4h task conflicts`。

### 20:32:00 +08:00 - 将 4h 安装稳定性门槛前移到提权检查之前
- 类型：代码 / 运维 / 测试 / 文档 / Git
- 改动：`install_4h_paper_task.ps1` 现在先运行只读的 `db stability --days 5`，门槛通过后才检查管理员权限；普通 PowerShell 可直接预检稳定性，`2/5` 时不会触及任务注册。
- 安全约束：任务仍固定 00:10、04:10、08:10、12:10、16:10，不含 20:10；仍使用 30 分钟上限与 `IgnoreNew`，4h runner 仍只执行 `paper cycle`。
- 验证：`tests/test_database.py` 与 PowerShell parser 通过；生产库 `2/5` 非管理员拒绝探针返回 exit code 1 和稳定性门槛消息，未提前进入管理员检查；执行前后 `CryptoTrading_4H_PaperUpdate` 均未注册；`git diff --check` 通过。
- Git：计划提交 `Validate 4h task installation gate`。

### 20:19:34 +08:00 - 验收第二个新版 daily_full 真实样本
- 类型：运行验收 / 数据库 / 报告 / 文档 / Git
- 运行结果：Windows 任务于 20:05:01 自动触发，`LastTaskResult=0`；run `20260614_120504_da0fe713` 为 `daily_full/success`，20:06:30 完成，稳定性进度从 `1/5` 变为 `2/5`。
- 数据证据：本次恰有 1 个 scan、5 个候选、0 个 BUY_CANDIDATE、4 个开放计划 snapshot；market scan、paper report、observation dashboard 均包含同一 run_id、`daily_full` 与 SQLite 来源。
- 状态证据：ONDOUSDT 再次写入 `RECLAIM_PENDING_SET`，目标 4h kline_time=`2026-06-14T11:59:59Z`，继续保持 WATCHING；另外 3 个 ENTERED 计划正常写入 snapshot，证明 pending 与持仓状态可跨日持续推进。
- 验证：`db status` 显示 schema v2、WAL、30 秒 timeout、外键与 11 个索引正常；`db stability --days 5` 的两个 run check 均 `ready=true`，无重复 plan/event；生产库 `quick_check=ok`、外键错误为 0；`tests/test_database.py` 通过。
- 影响：只更新稳定性审计记录并纳入当天自动生成的 reports；未手工运行 daily，未安装 4h 任务，未修改策略配置或生产数据库内容。
- Git：计划提交 `Validate second daily database sample`。

## 2026-06-13

### 23:45:00 +08:00 - 完成 sensitive 与 42 根持仓过滤组合实验
- 类型：配置 / 回测 / 报告 / 文档 / Git
- 改动：在 `config/experiments.toml` 新增 `risk_off_no_core_entry_reclaim_ema_stop_sensitive_max_holding_42`，使用固定 full master 完成两个非重叠窗口 A/B、regime breakdown 和 95 笔 `TIME_EXIT` 后续 42 根 4h K 路径审查。
- 结果：两段 PF、Sharpe、净收益均改善；近端 MDD 20.74% -> 11.05%，较早窗口 MDD 18.03% -> 20.66%，总体 `retest`。路径审查显示 33/95 先触原 stop、15/95 先触原 TP1、60/95 一周后低于退出价。
- 影响：新增实验定义和研究报告，未修改 `settings.toml`，未运行 daily，未改变 20:05 连续观察样本。
- 验证：两段 `abtest-walk-forward` 成功；两份 `backtest-regime-breakdown` 成功；后续路径 95/95 均有完整 42 根 4h K；`compileall`、`tests/test_abtest.py`、实验定义加载和 `git diff --check` 均通过。
- Git：计划提交 `Evaluate sensitive 42-bar time exit`。

### 22:05:37 +08:00 - 验收首个新版 daily_full 真实样本
- 类型：运行验收 / 数据库 / 报告 / 日志 / 配置 / Git
- 运行结果：Windows 任务于 20:05:02 自动触发，`LastTaskResult=0`；run `20260613_120503_7a5f6892` 为 `daily_full/success`，20:06:39 完成，稳定性进度从 `0/5` 变为 `1/5`。
- 数据证据：本次恰有 1 个 scan、5 个候选、0 个 BUY_CANDIDATE、4 个开放计划 snapshot；无 `database is locked`、重复 plan/event 或外键错误，market scan、paper report、observation dashboard 均存在并包含同一 run_id、`daily_full` 与 SQLite 来源。
- 事件证据：ONDOUSDT 写入 1 条 `RECLAIM_PENDING_SET`，目标 4h kline_time=`2026-06-13T11:59:59Z`，状态保持 WATCHING；其余 3 个 ENTERED 计划也写入 snapshot。
- 日志修复：首样本日志文件已统一为 UTF-8，但 Python 中文经过 Windows PowerShell 5.1 native pipeline 时仍出现误解码；runner 增加 Console Input/OutputEncoding、`$OutputEncoding` 与 `PYTHONIOENCODING=utf-8`，独立中文路径/候选探针通过。未重跑 daily，不改变第 1 天样本。
- 验证：生产 `db stability --days 5` 返回 date=2026-06-13、run ready=true、总体 `ready_for_4h_task=false`；Python UTF-8 读取确认三份报告中文内容完整，数据库路径字段字节为正确 UTF-8。
- Git：本次提交 `Validate first daily database sample`。

### 16:22:36 +08:00 - 为受跟踪运行补充失败步骤上下文
- 类型：代码 / 数据库 / 日志 / 测试 / 文档 / Git
- 改动：新增 `_run_step` 上下文，将 `run_id`、步骤名、原异常类型和原因包装进异常；接入 daily 的 scan/add_from_scan/paper_update/paper_report/observation_dashboard、4h cycle 三步及手工 paper update。
- 改动：daily dashboard 的临时 Obsidian 路径恢复改用 `finally`，即使 dashboard 失败也不会污染同进程配置状态。
- 原因：满足 `数据库开发计划.md` 对 `database is locked` 日志必须明确记录 run_id 和当前步骤的要求，同时让所有失败 run 都具备一致诊断口径。
- 验证：故障注入 `sqlite3.OperationalError("database is locked")` 后，异常与 `runs.error_message` 均包含真实 run_id、`step=paper_update` 和锁错误，run status 为 failed；`test_database.py`、`test_trade_state.py`、`test_replay.py` 全部通过。
- Git：本次提交 `Add tracked run step context`。

### 16:18:00 +08:00 - 将外键与索引验收接入快速 db status
- 类型：代码 / 数据库 / 测试 / 文档 / Git
- 改动：为 `python main.py db status` 增加 `foreign_key_errors`、`indexes_ok` 和 `missing_indexes`，直接检查开发计划要求的 11 个观察索引，不再依赖临时 SQL 人工核对。
- 验证：生产库 `PRAGMA integrity_check=ok`、`foreign_key_check=[]`，11 个必需索引全部存在；所有 runs、scan、plan、event、snapshot 时间字段均为 `Z` 或 `+00:00` UTC 表达。
- 性能决策：完整 `integrity_check` 约需数十秒，`quick_check` 也约 11.5 秒，因此不纳入高频 `db status`；保留低成本外键与索引检查后命令耗时约 0.40 秒。
- 验证：`python tests\test_database.py` 通过，新增状态字段断言覆盖无外键错误、索引完整和空缺失列表。
- Git：本次提交 `Expose database index and foreign key health`。

### 16:14:31 +08:00 - 补齐三周数据库复盘汇总指标
- 类型：代码 / 数据库 / 测试 / 文档 / Git
- 改动：扩展 `python main.py paper db-summary`，新增 `observation_totals`，直接汇总 scan、候选、`BUY_CANDIDATE`、paper plan、reclaim pending plan、TP1、EMA trailing 激活/抬 stop/出场、`API_DELAY_SKIPPED` 和各终态数量。
- 改动：新增 `run_type_summary`，分别统计 `daily_full` 与 `paper_4h_update` 的 total/success/failed/running，并把 UTC started_at 转换为北京时间日期列表，便于审计两类运行是否连续覆盖。
- 原因：补齐 `数据库开发计划.md` 第十二节与三周后 15 个复盘问题的直接查询能力，避免用户从通用 `event_counts` 或 Markdown 手工拼接核心指标。
- 验证：`python tests\test_database.py` 通过，新增有数据断言覆盖 scan、candidate、BUY_CANDIDATE、plan、TP1、EMA 和北京时间日期；生产 `db-summary` 当前显示历史 scan=17、candidate=66、BUY_CANDIDATE=1、plan=25，且新版 `daily_full=0`，未把 backfill 误计为自动运行。
- Git：本次提交 `Expand database observation summary`。

### 16:10:00 +08:00 - 修复定时任务日志混合编码
- 类型：代码 / 运维 / 测试 / 文档 / Git
- 改动：新增 `scripts/run_logged_paper_task.ps1`，统一执行 daily 与 4h paper 命令，以 UTF-8 逐行写日志、设置 `PYTHONUTF8=1`、记录成功步骤和失败退出码，并向任务计划原样返回 Python exit code。
- 改动：`daily_paper_update.bat` 与 `paper_4h_update.bat` 保留为稳定计划任务入口，改为委托 PowerShell 日志执行器；检测到 UTF-16 BOM 的历史日志时自动带时间戳归档，杜绝 UTF-16、OEM 和 UTF-8 内容继续混写。
- 本地状态：原 `logs/daily_paper_update.log` 已原样移动为 `daily_paper_update.legacy_utf16_20260613_1610.log`；任务计划仍指向原 daily `.bat`，无需管理员重装，今晚 20:05 将创建全新 UTF-8 日志。
- 原因：旧日志起始为 UTF-16LE BOM，后续由 cmd/Python 追加单字节内容，导致人工读取和错误审计出现乱码；SQLite 数据不受影响，但不满足清晰运维日志要求。
- 验证：`python tests\test_database.py` 通过；三个 PowerShell 脚本 parser 均通过；测试验证 4h runner 命令不包含 scan/add-from-scan、使用 UTF-8 追加并传递非零退出码；任务 Action 路径和 WorkingDirectory 保持不变。
- Git：本次提交 `Normalize scheduled task logs to UTF-8`。

### 16:08:11 +08:00 - 验证 per-plan 事务原子回滚与故障隔离
- 类型：测试 / 数据库 / 文档 / Git
- 改动：新增双 plan 故障注入测试，强制第一笔在 `paper_plans` UPDATE 后、`paper_events` INSERT 前抛错，验证同一事务中的 plan/event/snapshot 全部回滚。
- 改动：验证第一笔失败后循环仍继续处理第二笔，第二笔正常推进为 `ENTERED` 并写入 event 与 snapshot；处理结束后整轮抛出汇总错误，供 `tracked_run` 标记 failed。
- 原因：为 `数据库开发计划.md` 第 7.4 节“单 plan 失败回滚、继续下一 plan、三类写入原子化”提供直接故障注入证据，而不是仅用成功路径推断原子性。
- 验证：`python tests\test_database.py` 通过；失败 plan 保持 `WATCHING` 且 event/snapshot 均为 0，后续 plan 为 `ENTERED` 且 event/snapshot 均为 1。
- 运行态：北京时间 16:08，尚未到 2026-06-13 20:05 的首个新版 daily_full 固定采样点，未手工运行 daily。
- Git：本次提交 `Verify per-plan transaction isolation`。

### 08:43:00 +08:00 - 补齐 4h cycle 与数据库锁竞争验收
- 类型：代码 / 数据库 / 测试 / 文档 / Git
- 改动：将 `paper cycle` 提取为可直接验收的 `_run_paper_cycle` 应用流程，并用 `finally` 恢复临时修改的 Obsidian 输出目录，避免 dashboard 异常污染同进程后续状态。
- 改动：新增临时 SQLite 集成测试，真实执行 `paper_4h_update` cycle，验证只推进已有计划，写入 success run、结构化 event、snapshot、独立 4h report/dashboard，且 scan 与 plan 数量不增加。
- 改动：新增写锁竞争测试，以缩短的测试 timeout 模拟生产 30 秒 busy timeout，验证业务 SQL 会等待、超时抛出 `database is locked`，并由 `tracked_run` 将该次 run 标记为 `failed`、保存错误原因。
- 改动：修正 `TODO.md` 中已过期的 09:00 定时任务描述；当前 daily 任务已是每天 20:05，并在 2026-06-12 20:05 成功执行。
- 原因：补齐 `数据库开发计划.md` 第 14.6、14.7 节对锁超时失败审计和 4h update 运行级行为的直接证据，避免只依赖静态脚本文本或局部单元测试验收。
- 验证：`python tests\test_database.py` 及完整 compile、状态机、回放、历史、scanner regime、universe、regime analysis、A/B 测试全部通过；生产定时任务为 `Ready`，`LastTaskResult=0`，下一次为 2026-06-13 20:05。
- 运行态：稳定性门槛仍为 `0/5`，因为 2026-06-13 20:05 的首个新版 `daily_full` 自然日样本尚未产生；未手工补跑。
- Git：本次提交 `Strengthen database cycle acceptance tests`。

### 08:33:47 +08:00 - 将结构化 paper 表切换为模拟盘主数据层
- 类型：代码 / 数据库 / 报告 / 测试 / 文档 / Git
- 改动：数据库 schema 升级到 v2，为 `paper_plans` 增加 source rank、仓位、入场、TP1、退出、PnL、last price、EMA trailing 等完整运行态字段，并从 legacy `paper_trades` 幂等迁移已有状态。
- 改动：`paper update` 的开放计划读取、状态前置检查和单向更新改为以 `paper_plans` 为准；`paper report` 与 observation dashboard 改为读取 `paper_plans/paper_events`。旧 `paper_trades/paper_trade_events` 继续在同一事务中兼容镜像，但不再是报告和状态推进的必需依赖。
- 改动：结构化事件优先写入 `paper_events`，legacy plan 存在时再镜像；报告和 dashboard 同时兼容旧 `RECLAIM_PENDING/ENTERED/STOPPED` 与新 `RECLAIM_PENDING_SET/RECLAIM_CONFIRMED_ENTERED/EMA_TRAILING_STOPPED` 事件语义。
- 改动：删除不再被调用的 legacy row 转换函数，消除 `paper update`、paper report 和 observation dashboard 误回退读取旧表的代码入口。
- 原因：补齐 `数据库开发计划.md` 的核心验收项“SQLite 成为 paper trading 主数据源”以及 report/dashboard 从结构化表读取，避免仅建立观察副本却继续依赖 legacy 表。
- 验证：新增 schema v2 状态迁移测试，以及删除 legacy plan/event 行后仍能推进状态、写结构化事件并生成 4h paper report/dashboard 的独立性测试；完整数据库、状态机、回放、历史、scanner regime、universe、regime analysis 和 A/B 测试全部通过。
- 验证：生产库执行幂等迁移后为 schema version 2、WAL、foreign_keys=1、busy_timeout=30000；成功从结构化表加载 25 个计划和 25 条 plan 事件路径，新旧层均为 25 个计划、57 个事件，`missing_operational_fields=0`，当前开放计划 4 个。
- 运行态：2026-06-13 08:26 检查时 daily 任务最近一次仍为 2026-06-12 20:05 成功，下一次为 2026-06-13 20:05；稳定性门槛仍为 `0/5`，未提前手工运行，避免破坏固定采样口径。
- Git：本次提交 `Make structured paper tables canonical`。

## 2026-06-12

### 23:04:25 +08:00 - 完成结构化 paper 事件与 4h 报告审计
- 类型：代码 / 数据库 / 报告 / 测试 / 文档 / Git
- 改动：统一新写入 `paper_events` 的事件语义，新计划写 `PLAN_CREATED`，reclaim 后入场写 `RECLAIM_CONFIRMED_ENTERED`，TP2 和 EMA trailing stop 出场分别写 `TP2_HIT`、`EMA_TRAILING_STOPPED`；保留 legacy `paper_trade_events` 兼容口径。
- 改动：4h paper report 增加本次 `run_id` 的结构化状态变化表、事件总数和 `API_DELAY_SKIPPED` 数量；K 线未收盘或 K 线 API 延迟时按 plan 跳过，不再改写 `paper_plans`，并按 plan + kline_time 防重复写入跳过事件。
- 改动：`market_scans` 自动保存 run 的 `config_hash` 和扫描 `market_regime`，候选与 `paper_plans` 继承同一市场环境；补充 `EXPIRED` 终态与单向流转保护。
- 原因：完成 `数据库开发计划.md` 对事件可复盘性、4h 报告、API 延迟安全、元数据关联和幂等性的逐项收尾，确保三周后可直接按结构化表归因。
- 验证：`python -m compileall main.py src tests -q`、`test_database.py`、`test_trade_state.py`、`test_replay.py`、`test_history.py`、`test_scanner_regime.py`、`test_universe.py`、`test_regime_analysis.py`、`test_abtest.py`、`test_abtest_summary.py`、`test_abtest_walk_forward.py` 全部通过；两个 PowerShell 安装脚本 parser 检查及 4h batch 禁止 scan/add-from-scan 检查通过。
- 验证：生产库 `db status` 为 schema version 1、WAL、foreign_keys=1、busy_timeout=30000、无缺表；`db stability --days 5` 当前按预期返回 exit 2、`observed_day_count=0`、`ready_for_4h_task=false`；每日任务最近一次 2026-06-12 20:05 成功，下一次为 2026-06-13 20:05。
- Git：本次提交 `Complete structured paper event audit`。

### 22:57:48 +08:00 - 更新三周每日运行 daily 的必要性说明
- 类型：文档 / Git
- 改动：更新 `为什么未来三周每天运行daily.md`，将旧的五条独立命令说明修正为当前统一的 `python main.py daily --account demo` 和 `daily_full` run_id 执行链。
- 改动：补充 SQLite 逐日证据链、固定 20:05 采样口径，以及 `python main.py db stability --days 5` 连续自然日门槛为何不能由同日补跑或三周后单次运行替代。
- 原因：数据库化和统一 daily 入口已经落地，原说明需要与当前实现一致，并进一步解释连续前向采样对状态事件、快照、报告关联和无人值守稳定性验证的意义。
- 验证：对照 `scripts/daily_paper_update.bat`、`main.py` 的 `daily` 路径和 `src/crypto_trading_system/paper_db.py` 的稳定性审计规则人工核对；仅文档变更，未运行代码测试。
- Git：本次提交 `Update daily observation rationale`。

### 22:48:56 +08:00 - 准备 4h 更新任务并增加五天稳定性硬门槛
- 类型：代码 / 脚本 / 测试 / 运维 / 文档 / Git
- 改动：新增 `python main.py db stability --days 5`，自动审计连续 daily_full 日期、run success、market scan、snapshot、三类带 run_id 报告、重复 plan/event、外键错误及 `database is locked`；未满足时退出码为 2。
- 改动：新增 `scripts/paper_4h_update.bat`，只运行 `python main.py paper cycle --run-type paper_4h_update --account demo`，不执行 scan 或 add-from-scan，并记录独立 `logs/paper_4h_update.log`。
- 改动：新增 `scripts/install_4h_paper_task.ps1`，注册 00:10、04:10、08:10、12:10、16:10 五个触发器；安装前强制通过 5 天数据库审计，设置 30 分钟执行上限和 `IgnoreNew` 防止任务重叠。当前未实际安装任务。
- 改动：同步更新 `README.md`、`TODO.md`、`开发计划.md` 和 `数据库开发计划.md`，明确管理员最后执行步骤。
- 验证：`test_database.py` 增加完整 5 天通过、缺 snapshot 拒绝和 4h batch 禁止 scan/add-from-scan 测试并通过；PowerShell parser 检查安装脚本通过；当前生产库审计正确返回 `observed_day_count=0`、`ready_for_4h_task=false`。
- Git：本次提交 `Prepare gated 4h paper task`。

### 22:40:52 +08:00 - 实现三周模拟盘 SQLite 结构化观察基础设施
- 类型：代码 / 数据库 / 脚本 / 测试 / 文档 / Git
- 改动：在现有 `data/crypto_trading.db` 上新增兼容 schema migration，创建 `schema_metadata`、`runs`、`market_scans`、`paper_plans`、`paper_events`、`paper_snapshots`，并为旧 scan、paper trade 和 event 幂等回填观察数据。
- 改动：统一 SQLite 连接为 WAL、`synchronous=NORMAL`、`foreign_keys=ON`、`busy_timeout=30000`、30 秒 connect timeout；新增 `python main.py db init/status`。
- 改动：将 daily 定时脚本改为调用单一 `python main.py daily --account demo`；daily 五个步骤共享 `daily_full` run_id，失败时 runs 写入 error_message，成功后标记 success。
- 改动：paper update 将 API 请求移出写事务，每个 plan 使用独立短事务；增加前置状态条件、非法状态回滚拒绝、stop 不降低校验、严格 4h close_time 校验、`API_DELAY_SKIPPED`、结构化 event 和每 run/plan snapshot。
- 改动：新增 `paper db-summary`、`paper db-events`、`paper db-export` 与 `paper cycle --run-type paper_4h_update`；4h cycle 不执行 scan/add-from-scan，并使用独立报告文件名前缀。暂不安装 4h Windows 任务，需先通过 5 天稳定观察门槛。
- 改动：market scan、paper report、observation dashboard 增加 `run_id`、`run_type` 和 SQLite 数据来源说明；同步更新 `README.md`、`TODO.md`、`开发计划.md` 与 `数据库开发计划.md`。
- 验证：`python -m compileall main.py src tests -q` 通过；`test_database.py`、`test_trade_state.py`、`test_replay.py`、`test_abtest.py`、`test_history.py`、`test_scanner_regime.py`、`test_universe.py`、`test_abtest_summary.py`、`test_abtest_walk_forward.py`、`test_regime_analysis.py` 全部通过。
- 验证：生产库执行 `python main.py db init/status` 成功，确认 schema version=1、journal_mode=wal、synchronous=1、foreign_keys=1、busy_timeout=30000、open_plan_count=4；`paper db-events` 和三份 CSV 导出成功。
- Git：本次提交 `Add structured paper observation database`。

### 22:24:29 +08:00 - 保存数据库开发前基线
- 类型：脚本 / 文档 / Git
- 改动：提交用户新增的 `数据库开发计划.md`，作为三周模拟盘 SQLite 主数据源、状态事件、快照、复盘查询和后续 4h update 的开发依据。
- 改动：一并保存当前 `scripts/install_daily_task.ps1` 调整，包括 `RunLevel Limited`、允许电池供电运行及 `StartWhenAvailable` 设置。
- 影响：建立数据库开发开始前的可追溯 Git 基线；本提交不包含数据库功能实现。
- 验证：使用 PowerShell parser 检查 `scripts/install_daily_task.ps1`，语法通过；人工读取并确认数据库开发计划文件可正常按 UTF-8 加载。
- Git：本次提交 `Save database development baseline`。

### 21:25:26 +08:00 - 补充三周内每日运行 daily 的必要性说明
- 类型：文档 / Git
- 改动：新增 `为什么未来三周每天运行daily.md`，详细说明 daily 的扫描快照、计划导入、模拟盘状态推进、事件记录和 dashboard 沉淀职责，并解释为何三周后单次运行或事后历史回放不能替代连续前向观察。
- 影响：明确三周观察的数据口径、漏跑风险、每日最低检查项及“每日运行不等于实时监控”的能力边界，便于后续统一执行和解释实验结果。
- 验证：人工检查文档覆盖 `RECLAIM_PENDING`、TP1 EMA trailing、持仓时长、市场环境、定时任务可靠性和漏跑影响；仅文档变更，未运行代码测试。
- Git：本次提交 `Document daily observation rationale`。

### 21:09:43 +08:00 - 将三周观察仪表接入 daily 定时脚本
- 类型：代码 / 脚本 / 报告 / 运维 / Git
- 改动：在 `scripts/daily_paper_update.bat` 的 `paper report` 之后新增 `python main.py observation-dashboard --account demo`，并向 `logs/daily_paper_update.log` 写入独立的 `observation-dashboard done` 完成标记。
- 改动：修复 observation dashboard 的 `RISK_OFF-tagged` 统计口径；除英文 `RISK_OFF` 外，同时识别扫描候选实际保存的中文风险标记“BTC/ETH 大盘环境未确认强势”。
- 影响：从下一次每天 20:05 定时运行开始，将自动生成三周观察仪表，持续记录 reclaim 后续、TP1 EMA trailing、逐仓持仓时长及每日 action/RISK_OFF 摘要。
- 验证：运行 `python -m compileall main.py src -q` 通过；两次手动运行 `python main.py observation-dashboard --account demo` 成功生成 v1/v2，v2 确认今日 `All candidates` 与 `RISK_OFF-tagged` 均为 5 个 `WATCH_ONLY`。
- Git：本次提交 `Add observation dashboard to daily task`。

## 2026-06-11

### 23:15:00 +08:00 - 实现并运行 large_cap_only_risk_off 实验
- 类型：代码 / 配置 / 回测 / 文档
- 改动：`config.py` 新增 `risk_off_large_cap_buy_enabled` 字段（默认 `False`，不改现有行为）。
- 改动：`scanner.py` 扩展豁免逻辑，新参数 `risk_off_large_cap_buy_enabled`；RISK_OFF 下 `{"BTCUSDT","ETHUSDT","BNBUSDT","SOLUSDT"}` 可独立豁免，与旧的 `risk_off_core_buy_enabled` 互不干扰。
- 改动：`backtest/replay.py` 同步透传新参数。
- 改动：`abtest.py` 新增 `large_cap_regime` dimension，`experiments.toml` 新增 `large_cap_only_risk_off` 实验定义（`risk_off_core_buy_enabled=false` + `risk_off_large_cap_buy_enabled=true`）。
- 改动：`tests/test_abtest.py` 新增两个测试：实验加载覆盖验证、`_analyze_ticker` 豁免行为验证（BNBUSDT 不被 regime 阻断，ADAUSDT 仍被阻断）。
- 结果（两段 walk-forward）：
  - 早期段（2024-07→2025-06）baseline net +2.37% → variant +13.54%（+11.17%），PF 1.04→1.22，MDD 18.03%→17.01%，方向改善
  - 近端段（2025-06→2026-06）baseline net +3.12% → variant -3.12%（-6.24%），PF 1.11→0.95，MDD 20.74%→22.19%，方向恶化
  - 结论：`retest`，两段方向不一致；在已有 altcoin 组合上叠加 BNB/SOL RISK_OFF 入场，熊市反而拖累整体，与单独 large-cap 回测结论不一致，暂不 keep。
- 验证：`python -m compileall main.py src tests -q` 无错；`test_abtest.py` 和 `test_replay.py` 全通过；两段 A/B 回测 exit code 0。

### 22:50:00 +08:00 - 市值分层跨区间复测 + max_holding 三阈值两段 walk-forward
- 类型：回测 / 配置 / 文档
- 改动：在 `config/experiments.toml` 新增 `max_holding_18x4h_no_tp1` 和 `max_holding_42x4h_no_tp1` 两个实验定义，分别对应 18 根和 42 根 4h 持仓上限。
- 改动：串行跑 7 段回测：large-cap（BTC/ETH/BNB/SOL）早期段、altcoin 早期段、max_holding 三阈值各两段；生成对应报告。
- 结果（市值分层两段非重叠 walk-forward）：
  - 牛市（2024-07→2025-06）large-cap closed=25、PF 2.02、净收益 +14.14%、MDD 7.77%；altcoin closed=54、PF 1.35、净收益 +11.71%、MDD 15.92%
  - 熊市（2025-06→2026-06）large-cap closed=30、PF 1.19、净收益 +3.46%、MDD 11.36%；altcoin closed=57、PF 0.76、净收益 -10.26%、MDD 23.44%
  - 结论：large-cap 两段均正收益，熊市优势显著；altcoin 熊市严重拖累，结论 `candidate_keep_review`，可推进 `large_cap_only_risk_off` 实验设计。
- 结果（max_holding 三阈值两段 walk-forward）：
  - 18根：早期段 +17.98%→+34.25%（Δ+16.3%）MDD 12.09%，近端段 +5.46%→+21.06%（Δ+15.6%）MDD 11.50%
  - 30根：早期段 +17.98%→+25.03%（Δ+7.1%）MDD 12.84%，近端段 +3.32%→+27.28%（Δ+24.0%）MDD 11.84%
  - 42根：早期段 +17.98%→+31.66%（Δ+13.7%）MDD 13.08%，近端段 +5.46%→+26.93%（Δ+21.5%）MDD 9.27%
  - 结论：三阈值两段全部正向改善，方向稳健，不是过拟合 30 根。42根 MDD 最低（近端 9.27%），是最平衡候选；30根近端绝对净收益最高；18根净收益最高但持仓时间过短。整体结论 `candidate_keep_review`，建议优先考虑 42根。
- 影响：TODO.md 两项跨区间复测任务标为完成，新增 `large_cap_only_risk_off` 实验设计和 2026-07-02 复盘决策两项待办。
- 验证：所有回测命令正常退出（exit code 0），报告文件确认生成。

### 21:37:08 +08:00 - 补齐 daily 定时任务安装脚本
- 类型：脚本 / 运维 / 文档 / Git
- 改动：新增 `scripts/install_daily_task.ps1`，用于以管理员 PowerShell 覆盖注册 Windows 任务计划 `CryptoTrading_DailyPaperUpdate`，触发时间固定为每天 `20:05`，执行 `scripts\daily_paper_update.bat`，并输出 trigger 与 `Get-ScheduledTaskInfo` 便于验证。
- 改动：更新 `TODO.md` 运维待办，将修正计划任务的下一步明确为运行 `powershell -ExecutionPolicy Bypass -File scripts\install_daily_task.ps1` 后检查 `LastRunTime`、`LastTaskResult` 和 `logs/daily_paper_update.log`。
- 影响：当前非管理员会话仍无法直接修改系统计划任务；后续只需在管理员 PowerShell 中运行脚本即可避免手工配置遗漏，并把任务从 09:00 调整到 20:05。
- 验证：本会话中 `Set-ScheduledTask`、`schtasks /Change /ST 20:05`、`schtasks /Create /F /IT` 均因 `Access is denied` 被系统拒绝；计划任务当前仍显示 `Next Run Time=2026-06-12 9:00:00`，需要提升权限执行安装脚本完成最终修改。
- Git：本次提交 `79c14b4 Add daily task installer`。

### 21:30:39 +08:00 - 完成三周等待期五项补强
- 类型：代码 / 配置 / 回测 / A/B / 报告 / 测试 / 文档 / Git
- 改动：修复 `tp1_ema_trailing_stop` 两个一致性问题：`step_trade` 只有在调用方明确传入 `tp1_trailing_ema_stop_ready=true` 时才允许 TP1 EMA trailing 激活；`paper_trades` 新增 `tp1_trailing_ema_stop_active` 持久化列，并在旧库上自动 `ALTER TABLE` 补列。
- 改动：新增 `backtest.max_holding_bars_without_tp1` 与实验 `max_holding_30x4h_no_tp1`；回测中持仓进入 `ENTERED` 后若 30 根 4h 未触 TP1，则按 `TIME_EXIT` 防守性退出，并纳入 closed trade 指标。
- 改动：新增 `research_tools.py` 和 CLI：`split-symbol-master` 拆分 large-cap/altcoin master，`experiment-index` 生成实验结论索引，`observation-dashboard` 生成三周观察仪表；`daily` 流程在 paper report 后自动输出观察仪表。
- 改动：将 `dynamic_master_full.json` 拆成 `dynamic_master_full_large_cap.json` 与 `dynamic_master_full_altcoin.json`；分别运行当前 sensitive 组合回测，并生成 `market_cap_split_sensitive_2026-06-11_v1.md`。
- 影响：三周观察期每天会额外沉淀 `RECLAIM_PENDING` 后续、TP1 EMA trailing 激活/抬止损/出场、开放持仓时长、今日扫描 action 与 RISK_OFF 摘要；后续实验可以从 `experiment_index_2026-06-11_v2.md` 快速检索结论。
- 结果：市值分层近端窗口 `2025-06-01 -> 2026-06-01` 显示 large-cap（BTC/ETH/BNB/SOL）closed_trades=30、PF=1.19、净收益 +3.46%、MDD 11.36%；altcoin closed_trades=57、PF=0.76、净收益 -10.26%、MDD 23.44%，结论为 `retest / candidate_keep_review`。
- 结果：`max_holding_30x4h_no_tp1` full master A/B 显示 closed_trades 63 -> 111、stop_rate 84.13% -> 31.53%、PF 1.11 -> 1.56、净收益 3.32% -> 27.28%、MDD 20.85% -> 11.84%，结论为 `retest / candidate_keep_review`，需跨区间复测。
- 验证：运行 `python -m compileall main.py src tests`、`python tests\test_trade_state.py`、`python tests\test_replay.py`、`python tests\test_abtest.py` 均通过；运行 `python main.py paper report --account demo` 成功生成 `paper_report_2026-06-11_demo_v5.md`，验证 SQLite 新列迁移和读取正常。
- Git：本次提交 `Add three-week validation workflows`。

### 21:01:16 +08:00 - 增强 paper report 三周验证追踪字段
- 类型：代码 / 报告 / 测试 / Git
- 改动：在 `trade_state.step_trade` 中新增 `TP1_EMA_TRAILING_ACTIVATED` 与 `TP1_EMA_TRAILING_RAISED` 事件，并在 EMA20 trailing stop 触发止损时写入明确事件说明；在 `paper_trader.generate_paper_report` 中新增 TP1 EMA trailing stop 激活次数、抬止损次数、EMA stop 出场次数、当前激活持仓统计，以及 `RECLAIM_PENDING` 后续追踪表。
- 改动：更新 `tests/test_trade_state.py` 覆盖 TP1 EMA trailing 激活、抬止损和 EMA stop 出场事件；更新 `tests/test_abtest.py`，让相关 A/B 单测显式设置 baseline 默认值，避免被当前生产配置默认开关影响。
- 影响：三周后复盘模拟盘时，可以直接从 paper report 判断 TP1 EMA trailing 是否真正介入、是否抬过止损、是否导致出场，也可以看到 `RECLAIM_PENDING` 后续是重新入场、跌破/失效还是仍在等待。新报告 `reports/2026-06-11/paper_report_2026-06-11_demo_v4.md` 当前显示 ONDOUSDT 的 reclaim outcome 为 `still_waiting`，TP1 EMA trailing 统计均为 0。
- 验证：运行 `python -m compileall main.py src tests`、`python tests\test_trade_state.py`、`python tests\test_replay.py`、`python tests\test_abtest.py` 均通过；运行 `python main.py paper report` 成功生成 v4 paper report。
- Git：本次提交 `Add paper report validation tracking`。

### 20:49:20 +08:00 - 手动运行 daily 扫盘并发现定时任务配置问题
- 类型：扫描 / 模拟盘 / 报告 / 脚本 / 运维 / Git
- 改动：手动运行 `python main.py daily` 完成日常流程，生成 `reports/2026-06-11/market_scan_2026-06-11_v2.md`、`paper_report_2026-06-11_demo_v3.md` 和对应图表；修正 `scripts/daily_paper_update.bat`，将硬编码中文项目路径改为 `%~dp0..` 自动定位项目根目录，降低 `cmd.exe` 编码解析风险。
- 影响：本次 scan_id=`d81f9cdeba05`，候选 5 个；`paper_added=0`、`paper_skipped_action=5`，未新增模拟盘计划；模拟盘更新 4 笔开放观察/持仓，未实现 PnL 从 -128.53 USDT 改为 -61.72 USDT；新增 1 次 `RECLAIM_PENDING`，ONDOUSDT 触碰 entry zone 但 4h 收盘未重新站上 `entry_high`，继续等待。
- 验证：`python main.py daily` 成功输出 `daily=completed`；检查 Windows 任务计划发现 `CryptoTrading_DailyPaperUpdate` 当前触发时间为每天 09:00，非预期 20:05，且 `LastRunTime=1999-11-30` 表示尚未成功自动运行。尝试 `Set-ScheduledTask` 与 `schtasks /Change /ST 20:05` 均因 `Access is denied` 失败，需要管理员权限或任务计划程序中输入当前用户任务密码后调整。
- Git：本次提交 `Run daily scan and fix daily batch path`。

### 20:39:46 +08:00 - 调整 handoff.md 更新规则为顶部插入
- 类型：文档 / 规则 / Git
- 改动：更新 `AGENTS.md` 的 `Context Handoff` 规则，明确新增 handoff 条目不得覆盖、删除或重写历史内容；最新条目应插入到 `handoff.md` 顶部、位于文件级标题或说明之后，旧条目作为历史记录完整保留并下移。
- 影响：后续上下文交接会按时间倒序保留，最近交接信息更容易读取，同时避免此前更新 handoff 时覆盖旧内容。
- 验证：已检查 `AGENTS.md` 目标段落内容；未运行代码测试（仅文档规则变更）。
- Git：本次提交 `Update handoff insertion rule in AGENTS`。

### 14:55:00 +08:00 - daily_trend_required A/B 实验：reject_candidate
- 类型：代码 / 回测 / A/B / 报告 / Git
- 改动：新增 `analysis.daily_trend_required` 参数（默认 false）；scanner `_analyze_ticker` 和 replay `_analyze_ticker` 调用均传入此参数；`trend_ok` 逻辑改为：启用时必须同时满足 `trend_1d`（`price > EMA20_1d >= EMA50_1d * 0.98`），否则仅需 `trend_4h OR trend_1d`。修复：replay.py 初版漏传参数导致 baseline=variant，修复后 v2 重跑。
- 影响：早期段（2024-07→2025-06）：PF 0.91→0.97，净收益 -5.59%→-3.54%，MDD 小幅上升（18.72%→19.52%）。近端段（2025-06→2026-06）：PF 0.73→0.32，净收益 -10.62%→-22.71%，MDD 24.24%→28.30%，止损率 77%→89%，大幅恶化。
- 验证：近端段 verdict=`reject_candidate`；根因：弱市中日线趋势恢复滞后，过滤后实际在更高位置入场，质量反而更差；不适合作为单独规则使用。
- Git：commit `18663db`（实验代码）、`1642731`（修复 replay 漏传参数），已 push。


- 类型：代码 / 测试 / Git
- 改动：`paper_trader.py` `update_paper_trades` 补全两项与回测不一致的逻辑：
  1. `entry_reclaim_close_enabled`：WATCHING 状态下，当前价格已触碰 entry zone 但最新已收盘 4h K线收盘价低于 `entry_high` 时，跳过本次入场判断，写入 notes 并继续等待；
  2. `tp1_ema_trailing_stop_enabled`：ENTERED/TP1_HIT 状态下，从 Binance 拉取最近 25 根 4h K线（去掉未收盘的最后一根），计算 EMA20 后传入 `step_trade`；两者共用同一次 API 请求（`klines_4h_cache`）。
  3. 同步传入 `move_stop_to_breakeven_on_tp1`（此前也未传，现在一并对齐）。
- 影响：`risk_off_core_buy_enabled` 原本口径一致；修复后三项规则在模拟盘中全部生效，回测与模拟盘行为对齐。
- 验证：`test_trade_state`、`test_abtest`、`test_replay` 全部通过。
- Git：commit `417681d`，已 push。


- 类型：代码 / 回测 / A/B / 报告 / Git
- 改动：新增 `combined_regime_entry_exit` dimension 至 `abtest.py` ALLOWED_OVERRIDE_PATHS；新增 `risk_off_no_core_entry_reclaim_ema_stop` 实验至 `config/experiments.toml`（三项叠加：RISK_OFF 停开核心币 + 入场收盘确认 + TP1 EMA20 跟踪止损）。
- 改动：串行运行早期段（`2024-07-01 -> 2025-06-01`，baseline `de633d08ae00`，variant `1159c2ab9b5e`）和近端段（`2025-06-01 -> 2026-06-01`，baseline `9d9664bd1085`，variant `4eb256b0c879`）。
- 影响：早期段：closed_trades 52→50，PF 0.91→1.53，avg_R -0.03→+0.37，净收益 -5.59%→+16.74%，MDD 18.72%→14.99%，Sharpe -0.25→1.07。近端段：closed_trades 49→64，PF 0.73→1.05，avg_R -0.20→+0.03，净收益 -10.62%→+1.21%，MDD 24.24%→18.68%，Sharpe -0.54→0.16。两段 net/PF/MDD 全面改善，stop_rate 小幅上升（副作用）。
- 验证：汇总 `unique_coverage_days=700`，`overlap_periods=0`，`sufficient_periods=2`，verdict=**`candidate_keep_review`**；为继 `risk_off_no_core_entry_reclaim` 后第二个达到此门槛的实验，且近端 MDD 改善更显著（-5.56pp vs 组合基线的 -9.76pp）。
- 注意：两段不能并行运行（SQLite 数据库锁），需串行执行。


- 类型：回测 / A/B / 报告
- 改动：运行早期段（`2024-07-01 -> 2025-01-01`，baseline `ec6edacdae47`，variant `7b1855f719a3`），与已有近端段汇总为两段非重叠 walk-forward。
- 影响：早期段：closed_trades 35→49，PF 1.30→1.41，净收益 +7.14%→+11.82%，Sharpe 0.78→1.20，MDD 10.67%→10.54%，方向全面改善。近端段：PF 0.58→0.75，净收益 -13.17%→-10.31%，MDD 小幅上升（19.43%→19.78%），两段均样本充足且净收益/PF 改善，但近端绝对值仍负；TP2 rate 在两段均下降（副作用：EMA 跟踪止损提前锁定部分本可到 TP2 的仓位）。
- 验证：汇总 `unique_coverage_days=427`，`overlap_periods=0`，`sufficient_periods=2`，`net_improved_periods=2`，`drawdown_improved_periods=1`，verdict=**`retest`**；近端 MDD 未改善是无法升级到 `candidate_keep_review` 的主因。
- 结论：`tp1_ema20_trailing_stop` 在牛市段（早期）效果显著，在震荡/弱市段（近端）方向正确但不足以扭转负收益；下一步设计与 `risk_off_no_core_entry_reclaim` 的组合实验。


- 类型：回测 / A/B / 报告
- 改动：运行 `tp1_ema20_trailing_stop` A/B，baseline `8a881bbd789e`，variant `c5afb1a8dbdc`，区间 `2025-01-01 -> 2025-09-01`，使用 `dynamic_master_full.json`，`--max-symbols 40 --allow-data-gaps`。
- 影响：variant closed_trades=53（baseline=42），样本充足；PF 0.58→0.75，avg_R -0.32→-0.14，净收益 -13.17%→-10.31%，MDD 19.43%→19.78%（小幅上升），stop_rate 80.95%→86.79%（略上升），Sharpe -1.03→-0.77。fee_drag 51→72（换手率上升带来更多手续费）。TP2 rate 下降（19.05%→13.21%），说明跟踪止损提前锁定了一些本可到 TP2 的仓位。
- 验证：verdict=`retest`；绝对值仍为负收益，需跨时段 walk-forward 或与 `risk_off_no_core_entry_reclaim` 组合后验证。
- Git：（报告自动生成，无代码改动）

### 10:05:00 +08:00 - 创建性能优化文档并提交
- 类型：文档 / Git
- 改动：创建 `reports/2026-06-11/perf_optimization_2026-06-11.md`，记录 5 轮 profiling 驱动优化全貌（`_closed_slice` bisect、批量 SQL、kline float 存储、EMA 增量缓存、kline_fetch_ranges）。
- 影响：优化前 ~400s/540bar → 优化后（第二次起）~114s，约 3.5x 提速；文档覆盖根因、commit、实测数据和剩余瓶颈。
- Git：commit `e4b0102`，已 push。

### 02:00:00 +08:00 - 性能优化系列：profiling 驱动的三轮优化
- 类型：代码 / 性能 / 测试 / Git

#### 背景
dynamic universe 回测（1 年窗口，418 symbols，全缓存）约 644 秒。profiling 发现真正的瓶颈分布：
- 网络 I/O（SSL read + TLS + sleep）：~261s（数据未完全缓存时）
- `_closed_slice` 线性扫描：每根 4h bar ~150 次调用 × O(n) 全量扫描
- `_normalise_kline/row`：str→float 逐字段转换，每次 4506k 次调用
- `ema_series`/`atr`：110k 次调用，每次从头算 ~2290 点历史
- `_quote_closes`/`_quote_volumes`：每次 `float()` 转换全量 closes 列表

#### 优化 1：`_closed_slice` bisect（commit `477c2ab`）
- `replay.py` 和 `universe.py` 的 `_closed_slice` 从 O(n) 线性扫描改为 `bisect.bisect_right` 二分查找
- benchmark：10000 次调用 1.38ms/call → 0.014ms/call，加速 **96x**，结果完全一致

#### 优化 2：批量 klines 加载（commit `81965db`）
- 新增 `batch_load_klines_cached`，418 symbols × 3 intervals 用单次 SQL IN 查询而非 1254 次独立连接
- 实测：全缓存时加载阶段节省有限（SQLite IN 查询本身仍需时间）

#### 优化 3：kline 字段存 float/int（commit `2a0be7d`）
- `_normalise_kline` 和 `_normalise_kline_row` 直接存 float/int 而非 str
- 消除 `_quote_closes`、`_quote_volumes`、replay 热路径中的无效 str→float 转换
- 实测节省：~44s（profiling 前后对比：_normalise -14s，_normalise_row -11s，_quote_closes -10s，_quote_volumes -9s）
- 端到端：644s → 543s（混合有网络下载的窗口）

#### 优化 5：kline_fetch_ranges——消除重复 API 请求（commit `84b8c55`）
- 根因：`fetch_klines_cached` 用 `len(cached) < expected` 判断缓存完整性，但 expected 是时间跨度理论值，实际上许多 symbol 有数据空洞（暂停交易等），导致每次跑都触发 200-400 次 Binance API 请求来"补充"数据——即使数据已经抓过了。
- 修复：新增 `kline_fetch_ranges` 表，成功 fetch 后写入 `(symbol, interval, start, end)` 记录；下次检查时如果范围已覆盖，直接跳过 API 调用。
- 实测：同一 6 个月历史窗口（2024-07→2025-01，~540 bars）：Run 1=327s（210 次 fetching） → Run 2=116s（0 次 fetching） → Run 3=114s，加速 **2.9x**，结果完全一致（closed_trades=35，net_return=7.14%）。
- 影响：首次运行仍需下载数据（不变）；重复运行同一时间段大幅加速，walk-forward 多轮重复段直接受益。

#### 全量优化效果总结（纯 CPU 基准，历史稳定窗口）
| 阶段 | 说明 | 时间 |
|---|---|---|
| 优化前（估计） | 含重复 API + 线性扫描 + str→float | ~400s/540bar |
| 优化后（Run 2+） | bisect + float klines + EMA 增量 + fetch_ranges | **114s/540bar** |
| 加速比 | | **~3.5x** |

剩余 114 秒的主要开销（profiling 估算）：
- batch SQL 查询 + fetchall：~30s（SQLite 读 960 万行表）
- ATR 每 bar 从头算：~15s（未优化）
- `list.append`（ema_series 内部）：~12s（部分由 EMA 增量减少）
- `_quote_closes`/`_quote_volumes`：~8s（float 优化后剩余）


- `indicators.py` 新增 `ema_step(prev, value, period)` 单步递推函数
- `_analyze_ticker` 增加 `precomputed_indicators` 可选参数，传入时跳过 `ema_series` 全量计算
- `replay.py` 主循环维护 `_ema_cache[symbol]`，每根 bar 只用 `ema_step` 做增量更新
- 理论节省：~26s（ema_series 110k 次调用 × 2290 点）；实测被网络时间掩盖，需纯缓存窗口验证

#### 验证
- 所有优化：`test_replay`、`test_universe`、`test_trade_state`、`test_abtest` 全部通过
- 数值一致性：net_return_pct=-10.78，max_drawdown_pct=20.70，closed_trades=35 在各轮均相同


- 类型：代码 / 性能 / 测试 / Git
- 改动：`replay.py` 和 `universe.py` 中的 `_closed_slice` 函数从全量线性扫描改为 `bisect.bisect_right` 二分查找。klines 列表按 open_time 升序排列，用 `bisect` 直接定位截止下标，取前缀切片，无需逐元素过滤。
- 原因：性能分析发现 `_closed_slice` 是回测最大瓶颈——每根 4h bar 被调用约 150 次，每次对最多 9000 条 1h klines 做 O(n) 线性扫描并分配新 list。1 年回测约 33 万次调用，累积约 30 亿次元素比较。bisect 将单次调用从 O(n) 降到 O(log n)，benchmark 测得加速比约 96x，行为完全一致。
- 影响：不改变任何策略逻辑和输出结果；所有现有测试通过；实际回测端到端时间预期大幅缩短。
- 验证：`python -m compileall`、`test_replay`、`test_universe`、`test_trade_state` 均通过；benchmark 10000 次调用：旧实现 1.38ms/call → 新实现 0.014ms/call，加速 96x，结果一致。
- Git：`Optimize _closed_slice with bisect binary search`（本条随该提交一起提交并 push）。


- 类型：回测 / A/B / 报告 / 文档 / Git
- 改动：将早期段从 `2025-01-01 -> 2025-06-01` 扩展到 `2024-07-01 -> 2025-06-01`，复用近端 baseline `93b978d7a8c5` 及新生成的近端 variant `d32443a95501`，与 `2026-06-10` 早期段报告一起汇总。
- 改动：生成 `reports/2026-06-11/abtest_dynamic_universe_risk_off_no_core_entry_reclaim_2025-06-01_2026-06-01_v1.md`（近端段复跑）和 `abtest_summary_dynamic_universe_risk_off_no_core_entry_reclaim_2026-06-11_v1.md`。
- 影响：早期段（2024-07-01 → 2025-06-01）：baseline/variant closed_trades=52/41，PF=0.91→1.40，净收益=-5.59%→+11.74%，MDD=18.72%→14.31%，样本充足。近端段（2025-06-01 → 2026-06-01）：baseline/variant closed_trades=49/46，PF=0.73→1.20，净收益=-10.62%→+5.96%，MDD=24.24%→14.46%，样本充足。
- 验证：汇总 `unique_coverage_days=700`，`overlap_periods=0`，`sufficient_periods=2`，verdict=**`candidate_keep_review`**；两段均转正且 PF>1，为首次达到 keep review 门槛。
- Git：`Run entry reclaim combo extended walk-forward`（本条随该提交一起提交并 push）。

### 21:00:00 +08:00 - 增加 TP1 后 EMA20 跟踪止损实验
- 类型：代码 / 配置 / 测试 / 文档 / Git
- 改动：新增 `analysis.tp1_ema_trailing_stop_enabled`，默认 `false`；新增 `tp1_trailing_ema_stop_active` 字段于 `PaperTrade`；`step_trade` 增加 `tp1_trailing_ema_stop: float | None` 参数，TP1 命中后每根 bar 用 4h EMA20 跟踪抬止损（只升不降，不低于入场价）。
- 改动：`replay.py` 两处 `step_trade` 调用处均计算当前 bar 4h EMA20 并传入；`abtest.py` exit_timing 维度扩展；`experiments.toml` 新增 `tp1_ema20_trailing_stop` 实验。
- 改动：新增 4 个 `test_trade_state.py` 测试，1 个 `test_abtest.py` 测试。
- 影响：默认行为不变；后续可运行 `python main.py abtest --experiment tp1_ema20_trailing_stop ...` 做退出质量 A/B。
- 验证：`python -m compileall main.py src tests`、`test_trade_state`、`test_abtest`、`test_replay` 均通过。
- Git：`Add TP1 EMA20 trailing stop experiment`（commit hash `2de9c5f`，已 push）。

### 21:30:00 +08:00 - 增加 SymbolMaster 上市日期过滤
- 类型：代码 / 测试 / 文档 / Git
- 改动：`SymbolMaster` 新增可选字段 `listing_dates: dict[str, str] | None`；`load_symbol_master` 向后兼容旧文件（无 `listing_dates` 字段时为 None）。
- 改动：新增 `fetch_symbol_listing_dates` 函数，批量查询 Binance 各 symbol 最早 1d K 线日期；新增 `listing_date_allows_analysis` 函数，在 dynamic universe 每日过滤中排除历史数据不足的近期上市 symbol。
- 改动：`build_current_symbol_master` 增加 `fetch_listing_dates: bool = False` 开关；`dynamic-symbol-master` CLI 增加 `--fetch-listing-dates` 标志；`replay.py` 在 `for symbol in analysis_symbols:` 循环中增加上市日期过滤层。
- 改动：`test_universe.py` 新增 7 个测试覆盖 round-trip、向后兼容和 `listing_date_allows_analysis` 逻辑。
- 影响：现有 `dynamic_master_full.json`（无 `listing_dates`）加载后过滤层不生效，行为不变；使用 `--fetch-listing-dates` 导出新 master 后可精确排除在早期回测窗口没有足够历史的近期上市 symbol。
- 验证：`python -m compileall main.py src tests`、`test_universe`、`test_replay` 均通过。
- Git：`Add listing_dates to SymbolMaster for early-sample filtering`（commit hash `03700df`，已 push）。

## 2026-06-10

### 04:06:00 +08:00 - tp1_breakeven_stop full master A/B
- 类型：回测 / A/B / 报告 / 文档 / Git
- 改动：复用 baseline run `73cadcfc0a45`，运行 `tp1_breakeven_stop` variant `1d313ac1b8eb`，区间 `2025-01-01 -> 2025-09-01`，使用 `dynamic_master_full.json` 与 `--max-symbols 40 --allow-data-gaps`。
- 改动：生成 TP1 保本止损 A/B 报告、variant dynamic-universe backtest 报告和 regime breakdown；同步更新 `TODO.md`、`开发计划.md` 和 Obsidian 实验日志。
- 原因：验证 TP1 后将止损移动到入场价，是否能减少盈利后回吐并改善退出质量。
- 影响：variant closed_trades=48，样本充足；PF 0.579 -> 0.546，净收益 -13.17% -> -14.90%，最大回撤 19.43% -> 19.43%，stop_rate 80.95% -> 83.33%。分层显示 `RISK_ON` 净 PnL -1123.23 -> -1318.06。
- 验证：A/B 报告给出 `verdict=reject_candidate`，原因是收益更差且最大回撤没有改善；regime breakdown 显示恶化主要来自 `RISK_ON`。
- Git：`Reject TP1 breakeven stop retest`（本条随该提交一起提交并 push）。

### 04:02:00 +08:00 - 增加 TP1 后保本止损实验
- 类型：代码 / 配置 / 测试 / 文档 / Git
- 改动：新增 `analysis.tp1_move_stop_to_breakeven_enabled`，默认 `false` 保持现有行为；新增 `tp1_breakeven_stop` A/B 实验，variant 在 TP1 命中后将止损抬到入场价。
- 改动：扩展 `step_trade` 与回测 replay，把 TP1 后保本止损作为显式开关传入；新增状态机和 A/B override 测试。
- 原因：组合实验显示近端可转正，但早期 `RISK_ON` 仍全止损；下一步需要测试 TP1 后保护性退出，减少盈利后回吐到原始结构止损。
- 影响：默认扫描、模拟盘和回测行为不变；后续可运行 `python main.py abtest --experiment tp1_breakeven_stop ...` 做退出质量 A/B。
- 验证：运行 `python tests\test_trade_state.py`、`python tests\test_abtest.py`、`python tests\test_replay.py` 和 `python -m compileall main.py src tests`，均通过。
- Git：`Add TP1 breakeven stop experiment`（本条随该提交一起提交并 push）。

### 03:45:00 +08:00 - risk_off_no_core_entry_reclaim 近端 walk-forward 与汇总
- 类型：回测 / A/B / 报告 / 文档 / Git
- 改动：复用近端 baseline run `93b978d7a8c5`，运行 `risk_off_no_core_entry_reclaim` variant `d32443a95501`，区间 `2025-06-01 -> 2026-06-01`。
- 改动：生成近端段 A/B 报告、variant dynamic-universe backtest 报告、regime breakdown、含重叠窗口汇总和非重叠 walk-forward 汇总；同步更新项目记忆和 Obsidian 实验日志。
- 原因：组合 full master 与早期段均显示减亏，需要近端段与非重叠汇总判断是否具备 keep 候选资格。
- 影响：近端 variant closed_trades=46，样本充足；PF 0.734 -> 1.204，净收益 -10.62% -> +5.96%，最大回撤 24.24% -> 14.46%。分层显示 `RISK_ON` 净 PnL -458.33 -> +289.35，`RISK_OFF` closed_trades 9 -> 1。
- 验证：非重叠汇总保留 2 段、`overlap_periods=0`、`sufficient_periods=1`，因早期段样本不足仍为 `retest`；不能 keep。
- Git：`Summarize combo entry reclaim walk-forward`（本条随该提交一起提交并 push）。

### 03:13:00 +08:00 - risk_off_no_core_entry_reclaim 早期 walk-forward
- 类型：回测 / A/B / 报告 / 文档 / Git
- 改动：复用早期 baseline run `e6133152fb7e`，运行 `risk_off_no_core_entry_reclaim` variant `c7be05461e78`，区间 `2025-01-01 -> 2025-06-01`。
- 改动：生成早期段 A/B 报告、variant dynamic-universe backtest 报告和 regime breakdown；同步更新 `TODO.md`、`开发计划.md` 和 Obsidian 实验日志。
- 原因：组合 full master 接近打平，但需要非重叠 walk-forward 验证，先补早期段。
- 影响：variant closed_trades=15，仍低于样本线；PF 0.327 -> 0.413，净收益 -11.80% -> -8.17%，最大回撤 14.49% -> 10.85%。分层显示 `RISK_OFF` closed_trades 8 -> 0，但 `RISK_ON` closed_trades 7 -> 9 且仍全部止损。
- 验证：A/B 报告显示 `sample_sufficient=false`、`verdict=retest`；regime breakdown 证实早期改善主要来自去掉 `RISK_OFF` 交易，而不是 `RISK_ON` 转强。
- Git：`Run combo entry reclaim early walk-forward`（本条随该提交一起提交并 push）。

### 03:01:00 +08:00 - risk_off_no_core_entry_reclaim full master A/B
- 类型：回测 / A/B / 报告 / 文档 / Git
- 改动：复用 baseline run `73cadcfc0a45`，运行 `risk_off_no_core_entry_reclaim` variant `400001fc7ad6`，区间 `2025-01-01 -> 2025-09-01`，使用 `dynamic_master_full.json` 与 `--max-symbols 40 --allow-data-gaps`。
- 改动：生成组合实验 A/B 报告、variant dynamic-universe backtest 报告和 regime breakdown；同步更新 `TODO.md`、`开发计划.md` 和 Obsidian 实验日志。
- 原因：`entry_reclaim_close` 近端能改善 `RISK_ON`，但 `RISK_OFF` 仍为负；需要验证弱市停开核心币与入场确认是否互补。
- 影响：variant closed_trades=38，样本充足；PF 0.579 -> 1.025，净收益 -13.17% -> -0.03%，最大回撤 19.43% -> 15.11%。分层显示 `RISK_OFF` closed_trades 10 -> 0，`RISK_ON` 净 PnL -1123.23 -> -320.18。
- 验证：A/B 报告显示 `sample_sufficient=true`、`possible_over_filtering=false`、`verdict=retest`；regime breakdown 显示 `RISK_OFF` 亏损清零，但 `RISK_ON` 仍未转正。
- Git：`Run regime entry reclaim combo retest`（本条随该提交一起提交并 push）。

### 02:42:00 +08:00 - 增加 risk_off_no_core_entry_reclaim 组合实验
- 类型：代码 / 配置 / 测试 / 文档 / Git
- 改动：新增 `risk_off_no_core_entry_reclaim` A/B 实验，同时覆盖 `analysis.risk_off_core_buy_enabled=false` 与 `analysis.entry_reclaim_close_enabled=true`。
- 改动：为 A/B override 白名单增加 `combined_regime_entry` dimension，并补充测试验证组合 override 不会污染 baseline。
- 原因：`entry_reclaim_close` 近端能让 `RISK_ON` 转正，但早期样本不足且 `RISK_OFF` 仍有亏损；需要验证它和弱市停开核心币是否互补。
- 影响：默认配置不变；后续可运行 `python main.py abtest --experiment risk_off_no_core_entry_reclaim --dynamic-universe ...` 做 full master A/B。
- 验证：运行 `python tests\test_abtest.py` 和 `python -m compileall main.py src tests`，均通过。
- Git：`Add regime entry reclaim combo experiment`（本条随该提交一起提交并 push）。

### 02:38:00 +08:00 - entry_reclaim_close 早期段与 walk-forward 汇总
- 类型：回测 / A/B / 报告 / 文档 / Git
- 改动：补齐 `entry_reclaim_close` full master 非重叠 walk-forward 早期段，复用 baseline run `e6133152fb7e` 并对比 variant run `a049fb3cf4d3`，区间 `2025-01-01 -> 2025-06-01`。
- 改动：生成早期段 A/B 报告、regime breakdown、含重叠窗口汇总和非重叠 walk-forward 汇总；同步更新 `TODO.md`、`开发计划.md` 和 Obsidian 实验日志。
- 原因：近端段已经转正，但要判断 `entry_reclaim_close` 是否能进入组合验证，必须补齐早期非重叠段并做汇总。
- 影响：早期 variant closed_trades=18，仍低于样本线；PF 0.327 -> 0.305，净收益 -11.80% -> -11.36%，最大回撤 14.49% -> 13.50%。非重叠汇总保留 2 段、`overlap_periods=0`、`sufficient_periods=1`，结论仍为 `retest`。
- 验证：`abtest_dynamic_universe_entry_reclaim_close_2025-01-01_2025-06-01_v1.md`、`backtest_regime_breakdown_e6133152fb7e_a049fb3cf4d3_v1.md`、`abtest_summary_dynamic_universe_entry_reclaim_close_2026-06-10_v2.md` 和 `abtest_summary_dynamic_universe_entry_reclaim_close_2026-06-10_v3.md` 均已生成；非重叠汇总原因是 variant 有一个时段低于闭合交易样本线。
- Git：`Summarize entry reclaim walk-forward`（本条随该提交一起提交并 push）。

### 02:23:23 +08:00 - entry_reclaim_close 近端非重叠段复测
- 类型：回测 / A/B / 报告 / 文档 / Git
- 改动：复用近端 baseline run `93b978d7a8c5`，单独运行 `entry_reclaim_close` variant `9770a33e7f77`，区间 `2025-06-01 -> 2026-06-01`，并生成标准 A/B 报告与 regime breakdown。
- 改动：生成 `abtest_dynamic_universe_entry_reclaim_close_2025-06-01_2026-06-01_v1.md`、`backtest_dynamic_universe_2025-06-01_2026-06-01_v1.md`、`backtest_dynamic_universe_2025-06-01_2026-06-01_v2.md` 和 `backtest_regime_breakdown_93b978d7a8c5_9770a33e7f77_v1.md`。
- 原因：full master extended 窗口显示 `entry_reclaim_close` 对 `RISK_ON` 有明显改善，需要用近端非重叠窗口确认效果是否延续。
- 影响：近端 variant 样本充足且转正，PF 0.734 -> 1.142，净收益 -10.62% -> +5.34%，最大回撤 24.24% -> 15.90%；分层显示 `RISK_ON` 净 PnL -458.33 -> +627.20，`RISK_OFF` 仍为负且略恶化。
- 验证：A/B 报告显示 `sample_sufficient=true`、`possible_over_filtering=false`、`verdict=retest`；regime breakdown 显示 `RISK_ON` PF 0.84 -> 1.23、stop_rate 75.00% -> 66.67%。
- Git：`Run entry reclaim close near walk-forward`（本条随该提交一起提交并 push）。

### 00:49:00 +08:00 - entry_reclaim_close full master A/B
- 类型：回测 / A/B / 报告 / 文档 / Git
- 改动：运行 `entry_reclaim_close` full master dynamic-universe A/B，区间 `2025-01-01 -> 2025-09-01`，使用 `reports/2026-06-09/dynamic_master_full.json` 与 `--max-symbols 40 --allow-data-gaps --no-obsidian`。
- 改动：生成 `reports/2026-06-10/abtest_dynamic_universe_entry_reclaim_close_2025-01-01_2025-09-01_v1.md`、`backtest_dynamic_universe_2025-01-01_2025-09-01_v1.md`、`backtest_dynamic_universe_2025-01-01_2025-09-01_v2.md` 和 `backtest_regime_breakdown_73cadcfc0a45_d088ff687ea1_v1.md`。
- 原因：`risk_off_no_core_top_n_3` 汇总显示下一步应优先优化 `RISK_ON` 入场/退出质量；本轮先测试 4h 收盘重新站上 `entry_high` 的入场确认。
- 影响：variant 样本充足，PF 0.579 -> 0.905，净收益 -13.17% -> -3.50%，最大回撤 19.43% -> 17.63%；`RISK_ON` 净 PnL 从 -1123.23 改善到 -121.79，但整体仍为负收益，结论 `retest`。
- 验证：A/B 报告显示 `sample_sufficient=true`、`possible_over_filtering=false`、`verdict=retest`；regime breakdown 显示 `RISK_ON` PF 0.51 -> 0.94、stop_rate 82.76% -> 72.41%。
- Git：`Run entry reclaim close full-master retest`（本条随该提交一起提交并 push）。

## 2026-06-09

### 23:59:08 +08:00 - 增加 entry_reclaim_close 入场确认实验
- 类型：代码 / 配置 / 测试 / 计划 / Git
- 改动：新增 `analysis.entry_reclaim_close_enabled`，默认 `false` 保持现有行为；当开启时，回测中的 WATCHING 计划只有在入场区触碰后 4h 收盘重新站上 `entry_high` 才允许入场。
- 改动：新增 `entry_reclaim_close` A/B 实验，dimension 为 `entry_timing`，variant 将 `analysis.entry_reclaim_close_enabled` 设为 `true`；扩展 A/B override 白名单。
- 原因：`risk_off_no_core_top_n_3` 已能减少 `RISK_OFF` 亏损，但近端和早期 `RISK_ON` 仍容易止损；下一步需要验证延迟入场/重新确认是否能减少接飞刀。
- 影响：默认扫描、模拟盘和回测行为不变；后续可运行 `python main.py abtest --experiment entry_reclaim_close --dynamic-universe ...` 做 full master A/B。
- 验证：运行 `python tests\test_abtest.py`、`python tests\test_replay.py` 和 `python -m compileall main.py src tests`，均通过。
- Git：`Add entry reclaim close experiment`（本条随该提交一起提交并 push）。

### 23:54:45 +08:00 - 增加非重叠 A/B 汇总过滤
- 类型：代码 / 测试 / 报告 / 文档 / Git
- 改动：为 `abtest-summary` 增加 `--drop-overlap-periods`，汇总前按结束日期优先保留最大数量的非重叠 A/B 窗口，避免 extended 诊断窗口和 walk-forward 子窗口混在一起。
- 改动：新增 `select_non_overlapping_records` 并补充单元测试，验证 `2025-01-01 -> 2025-09-01` 这类重叠 extended 窗口会被排除，保留 `2025-01-01 -> 2025-06-01` 与 `2025-06-01 -> 2026-06-01`。
- 改动：生成 `abtest_summary_dynamic_universe_risk_off_no_core_top_n_3_2026-06-09_v1.md` 全证据汇总和 `v2.md` 非重叠 walk-forward 汇总。
- 原因：组合实验已有 extended 窗口和两个非重叠子窗口；若直接汇总全部报告，结论会被重叠窗口原因主导，不利于区分诊断证据和 walk-forward 证据。
- 影响：`v2` 汇总显示 periods=2、unique_coverage_days=516、overlap_periods=0、sufficient_periods=1，结论仍为 `retest`，原因变为早期 variant 样本不足。
- 验证：运行 `python tests\test_abtest_summary.py` 和 `python -m compileall main.py src tests`，均通过；运行 `python main.py abtest-summary --experiment risk_off_no_core_top_n_3 --mode dynamic_universe --reports-date 2026-06-09 --drop-overlap-periods --no-obsidian` 成功生成 v2 汇总。
- Git：`Add non-overlap abtest summary filter`（本条随该提交一起提交并 push）。

### 23:48:55 +08:00 - risk_off_no_core_top_n_3 近端非重叠段复测
- 类型：回测 / A/B / 报告 / 文档 / Git
- 改动：使用 `reports/2026-06-09/dynamic_master_full.json` 单独运行 `risk_off_no_core_top_n_3` 近端窗口 variant，区间 `2025-06-01 -> 2026-06-01`，并复用 baseline run `359a6c461f6c` 生成 A/B 报告。
- 改动：生成 `backtest_dynamic_universe_2025-06-01_2026-06-01_v12.md`、`abtest_dynamic_universe_risk_off_no_core_top_n_3_2025-06-01_2026-06-01_v1.md` 和 `backtest_regime_breakdown_359a6c461f6c_1f9a0a132e6f_v1.md`。
- 原因：组合实验在 full master extended 窗口转正，早期非重叠段方向改善但样本不足；需要补完近端非重叠段，判断改善是否跨窗口延续。
- 影响：近端段 variant 样本充足，PF 0.734 -> 0.876，净收益 -10.62% -> -5.36%，最大回撤 24.24% -> 21.38%，暴露 88.45% -> 63.01%；但策略仍为负收益，结论继续 `retest`，不能 keep。
- 验证：A/B 报告显示 `sample_sufficient=true`、`possible_over_filtering=false`、`verdict=retest`；regime breakdown 显示 `RISK_OFF` closed_trades 9 -> 1、净 PnL -541.46 -> -106.97，`RISK_ON` PF 0.84 -> 0.86。
- Git：`Run combined regime capacity near walk-forward`（本条随该提交一起提交并 push）。

### 21:26:58 +08:00 - risk_off_no_core_top_n_3 早期非重叠段复测
- 类型：回测 / A/B / 报告 / 文档 / Git
- 改动：使用 `reports/2026-06-09/dynamic_master_full.json` 单独运行 `risk_off_no_core_top_n_3` 早期窗口 variant，区间 `2025-01-01 -> 2025-06-01`，并复用 baseline run `e6133152fb7e` 生成 A/B 报告。
- 改动：生成 `backtest_dynamic_universe_2025-01-01_2025-06-01_v9.md`、`abtest_dynamic_universe_risk_off_no_core_top_n_3_2025-01-01_2025-06-01_v1.md` 和 `backtest_regime_breakdown_e6133152fb7e_2ec5278f62cb_v1.md`。
- 原因：组合实验在 extended 窗口首度转正后，需要用非重叠 walk-forward 检查是否稳定。
- 影响：variant closed_trades=13，低于样本线；PF 0.327 -> 0.488，净收益 -11.80% -> -8.03%，最大回撤 14.49% -> 11.46%。`RISK_OFF` 闭合交易从 8 降到 0，但 `RISK_ON` 仍 7/7 全部止损。结论仍为 `retest`。
- 验证：A/B 报告显示 `sample_sufficient=false`、`possible_over_filtering=false`、`verdict=retest`；regime breakdown 显示 `RISK_OFF baseline_closed=8 variant_closed=0`。
- Git：`Run combined regime capacity early walk-forward`（本条随该提交一起提交并 push）。

### 21:06:32 +08:00 - risk_off_no_core_top_n_3 full master A/B
- 类型：回测 / A/B / 报告 / 文档 / Git
- 改动：使用 `reports/2026-06-09/dynamic_master_full.json` 单独运行 `risk_off_no_core_top_n_3` variant，并复用 baseline run `1d0037a773ff` 生成标准 A/B 报告。
- 改动：生成 `backtest_dynamic_universe_2025-01-01_2025-09-01_v12.md`、`abtest_dynamic_universe_risk_off_no_core_top_n_3_2025-01-01_2025-09-01_v1.md` 和 `backtest_regime_breakdown_1d0037a773ff_8068142bf3c8_v1.md`。
- 原因：`risk_off_no_core_buy` 主要改善 `RISK_OFF`，`top_n_3` 主要改善 `RISK_ON`，需要验证两条互补规则叠加后能否接近转正。
- 影响：variant 将 PF 从 0.579 提升到 1.0005，净收益从 -13.17% 改善到 +1.04%，最大回撤从 19.43% 降到 15.96%；分层显示 `RISK_OFF` 亏损归零，`RISK_ON` 净 PnL 从 -1123.23 改善到 -387.41。结论为 promising `retest`，不能 keep，下一步必须做非重叠 walk-forward。
- 验证：A/B 报告显示 `sample_sufficient=true`、`possible_over_filtering=false`、`verdict=retest`；regime breakdown 显示 `RISK_OFF baseline_closed=10 variant_closed=0`、`RISK_ON baseline_closed=29 variant_closed=28`。
- Git：`Run combined regime capacity full-master retest`（本条随该提交一起提交并 push）。

### 20:39:11 +08:00 - 增加 risk_off_no_core_top_n_3 组合实验
- 类型：代码 / 配置 / 测试 / 计划 / Git
- 改动：新增 `risk_off_no_core_top_n_3` A/B 实验，同时设置 `analysis.risk_off_core_buy_enabled=false` 与 `market.top_n=3`；扩展 `combined_regime_capacity` 覆盖白名单。
- 原因：`risk_off_no_core_buy` 主要改善 `RISK_OFF`，`top_n_3` 主要改善 `RISK_ON`，两者在分层结果中互补，需要验证组合后是否能接近转正。
- 影响：下一步可复用 full master baseline `1d0037a773ff` 单独运行组合 variant，并生成 A/B 与 regime breakdown 报告；默认配置不改变。
- 验证：运行 `python tests\test_abtest.py`、`python -m compileall main.py src tests`，均通过。
- Git：`Add combined regime capacity experiment`（本条随该提交一起提交并 push）。

### 20:36:39 +08:00 - top_n_3 full master A/B
- 类型：回测 / A/B / 报告 / 文档 / Git
- 改动：使用 `reports/2026-06-09/dynamic_master_full.json` 单独运行 `top_n_3` variant，并复用 baseline run `1d0037a773ff` 生成标准 A/B 报告。
- 改动：生成 `backtest_dynamic_universe_2025-01-01_2025-09-01_v11.md`、`abtest_dynamic_universe_top_n_3_2025-01-01_2025-09-01_v1.md` 和 `backtest_regime_breakdown_1d0037a773ff_c9f68192026d_v1.md`。
- 原因：`RISK_ON` 亏损按日期聚集，怀疑每次扫描候选容量过高导致同日相关拥挤开仓。
- 影响：variant 将 PF 从 0.579 提升到 0.837，净收益从 -13.17% 改善到 -3.63%；分层显示 `RISK_ON` 净 PnL 从 -1123.23 改善到 -212.97，但 `RISK_OFF` 完全不变，最大回撤也未改善。因此结论仍为 `retest`，下一步应测试 `risk_off_no_core_buy + top_n_3` 组合。
- 验证：A/B 报告显示 `sample_sufficient=true`、`possible_over_filtering=false`、`verdict=retest`；regime breakdown 显示 `RISK_ON baseline_closed=29 variant_closed=26`。
- Git：`Run top-n capacity full-master retest`（本条随该提交一起提交并 push）。

### 20:09:21 +08:00 - 增加 top_n_3 容量实验
- 类型：代码 / 配置 / 测试 / 计划 / Git
- 改动：新增 `top_n_3` A/B 实验，variant 将 `market.top_n` 从 5 降到 3；扩展 `capacity` 维度的配置覆盖白名单。
- 原因：`RISK_ON` 亏损按日期聚集明显，例如 2025-05-11、2025-01-04、2025-07-22 等同日多笔相关交易同时止损，score 阈值本身无法区分赢家和输家。
- 影响：下一步可以单独验证降低每次扫描候选容量是否能减少拥挤开仓和 `RISK_ON` 止损簇；默认配置不改变。
- 验证：运行 `python tests\test_abtest.py`、`python -m compileall main.py src tests`，均通过。
- Git：`Add top-n capacity experiment`（本条随该提交一起提交并 push）。

### 20:05:30 +08:00 - risk_off_no_core_buy full master A/B
- 类型：回测 / A/B / 报告 / 文档 / Git
- 改动：使用 `reports/2026-06-09/dynamic_master_full.json` 跑 `risk_off_no_core_buy` full master A/B，区间为 `2025-01-01 -> 2025-09-01`，参数为 `--max-symbols 40 --allow-data-gaps --no-obsidian`。
- 改动：完整 A/B 命令首次在 30 分钟超时前写出 baseline 报告 `backtest_dynamic_universe_2025-01-01_2025-09-01_v9.md`；随后复用 SQLite 中的 baseline run `1d0037a773ff`，单独运行 variant `b4ef9a870efb` 并生成 `abtest_dynamic_universe_risk_off_no_core_buy_2025-01-01_2025-09-01_v1.md`。
- 改动：生成 `backtest_regime_breakdown_1d0037a773ff_b4ef9a870efb_v1.md`，确认 variant 的 `RISK_OFF` 闭合交易从 10 降到 0。
- 原因：上一轮分层显示 `RISK_OFF` 亏损几乎全部来自 BTC/ETH 核心币豁免，需要验证弱市是否应完全暂停新开仓。
- 影响：variant 将 PF 从 0.579 提升到 0.707，净收益从 -13.17% 改善到 -7.96%，最大回撤从 19.43% 降到 15.03%；但 `RISK_ON` 净 PnL 从 -1123.23 恶化到 -1243.74，因此结论仍为 `retest`，不能 keep。
- 验证：A/B 报告显示 `sample_sufficient=true`、`possible_over_filtering=false`、`verdict=retest`；regime breakdown 显示 `RISK_OFF baseline_closed=10 variant_closed=0`。
- Git：`Run risk-off core buy full-master retest`（本条随该提交一起提交并 push）。

### 19:07:43 +08:00 - 增加 RISK_OFF 核心币暂停买入实验
- 类型：代码 / 配置 / 测试 / 计划 / Git
- 改动：新增 `[analysis].risk_off_core_buy_enabled` 配置，默认 `true` 保持旧行为；新增 `risk_off_no_core_buy` A/B 实验，variant 将该开关设为 `false`。
- 改动：扫描器和回测重放在传入 `market_regime_status="RISK_OFF"` 时，可按该开关取消 BTC/ETH 核心币买入豁免，将候选降级为 `WATCH_ONLY`。
- 原因：regime breakdown 显示 `RISK_OFF` 亏损几乎全部来自 BTC/ETH，当前只降级山寨币不足以防守弱市。
- 影响：下一步可以用 full master A/B 单独验证“弱市完全暂停新开仓”是否减少亏损；默认配置不改变现有行为。
- 验证：运行 `python tests\test_scanner_regime.py`、`python tests\test_abtest.py`、`python tests\test_replay.py`、`python -m compileall main.py src tests`，均通过。
- Git：`Add risk-off core buy experiment`（本条随该提交一起提交并 push）。

### 19:00:38 +08:00 - 增加回测市场环境分层报告
- 类型：代码 / 报告 / 测试 / 文档 / Git
- 改动：新增 `src/crypto_trading_system/backtest/regime_analysis.py` 和 `python main.py backtest-regime-breakdown --baseline-run-id ... --variant-run-id ...`，按交易创建日的 BTC/ETH 日线 regime 对真实入场且已闭合的回测交易分组。
- 改动：生成 `reports/2026-06-09/backtest_regime_breakdown_1c1bd1b7b9ad_4dae110c062c_v1.md`，对 full master extended 的 baseline/variant 做 `RISK_ON`、`RISK_OFF`、`NEUTRAL` 分层。
- 原因：`liquidity_50m` 在 full master 下持续减亏但不能转正，需要定位亏损主要来自哪类市场环境，避免继续盲目提高流动性门槛。
- 影响：`RISK_ON` 与 `RISK_OFF` 是主要亏损来源；variant 在两者中均减亏，但仍为负，说明下一步应做 regime-aware 入场/退出规则，而不是直接 keep `liquidity_50m`。
- 验证：运行 `python tests\test_regime_analysis.py`、`python tests\test_abtest_summary.py`、`python -m compileall main.py src tests`，并用 `backtest-regime-breakdown` 生成报告；修正过一次口径，确保只统计 `entered_at_utc IS NOT NULL` 且 `closed_at_utc IS NOT NULL` 的真实闭合交易。
- Git：`Add backtest regime breakdown report`（本条随该提交一起提交并 push）。

### 18:52:14 +08:00 - Full master liquidity_50m 延长早期窗口 A/B
- 类型：回测 / A/B / 报告 / 文档 / Git
- 改动：使用 `reports/2026-06-09/dynamic_master_full.json` 运行 `liquidity_50m` 延长早期窗口 dynamic-universe A/B，区间为 `2025-01-01 -> 2025-09-01`，参数为 `--max-symbols 40 --allow-data-gaps --no-obsidian`。
- 改动：生成 `reports/2026-06-09/abtest_dynamic_universe_liquidity_50m_2025-01-01_2025-09-01_v2.md` 及底层 `backtest_dynamic_universe_2025-01-01_2025-09-01_v7.md`、`v8.md`。
- 原因：早期短窗口 `2025-01-01 -> 2025-06-01` 在 full master 下仍只有 17/17 笔闭合交易，需要延长窗口确认样本不足是否只是时间长度问题。
- 影响：baseline/variant trades=271/242，closed_trades=42/41，PF=0.579/0.693，净收益=-13.17%/-9.60%，最大回撤=19.43%/18.81%，样本充足且改善延续，但策略仍为负收益，结论继续 `retest`。
- 验证：A/B 命令完成并输出 `sample_sufficient=true`、`possible_over_filtering=false`、`verdict=retest`；抽取报告 Raw Metrics 确认指标。
- Git：`Run full-master extended liquidity retest`（本条随该提交一起提交并 push）。

### 18:10:11 +08:00 - Full master liquidity_50m 早期窗口 A/B
- 类型：回测 / A/B / 报告 / 文档 / Git
- 改动：使用 `reports/2026-06-09/dynamic_master_full.json` 运行 `liquidity_50m` 早期窗口 dynamic-universe A/B，区间为 `2025-01-01 -> 2025-06-01`，参数为 `--max-symbols 40 --allow-data-gaps --no-obsidian`。
- 改动：生成 `reports/2026-06-09/abtest_dynamic_universe_liquidity_50m_2025-01-01_2025-06-01_v3.md` 及底层 `backtest_dynamic_universe_2025-01-01_2025-06-01_v7.md`、`v8.md`。
- 原因：补齐 full master 非重叠验证的早期窗口，确认 `liquidity_50m` 在 `source_limit=None` 时早期样本是否过线。
- 影响：baseline/variant trades=91/88，closed_trades=17/17，PF=0.327/0.327，净收益=-11.80%/-10.31%，最大回撤=14.49%/13.47%；variant 仍低于 20 笔闭合交易，full master 非重叠整体继续 `retest`。
- 验证：A/B 命令完成并输出 `sample_sufficient=false`、`verdict=retest`；抽取报告 Raw Metrics 确认早期窗口指标。
- Git：`Run full-master early liquidity retest`（本条随该提交一起提交并 push）。

### 17:12:29 +08:00 - Full master liquidity_50m 近端 A/B
- 类型：回测 / A/B / 报告 / 文档 / Git
- 改动：使用不截断的 `reports/2026-06-09/dynamic_master_full.json` 运行 `liquidity_50m` dynamic-universe A/B，窗口为 `2025-06-01 -> 2026-06-01`，参数为 `--max-symbols 40 --allow-data-gaps --no-obsidian`。
- 改动：生成 `reports/2026-06-09/abtest_dynamic_universe_liquidity_50m_2025-06-01_2026-06-01_v5.md` 及底层 `backtest_dynamic_universe_2025-06-01_2026-06-01_v10.md`、`v11.md`。
- 原因：验证 `liquidity_50m` 的近端改善是否仍能在无 `source_limit` 截断、418 个 symbol 的 full master 下延续。
- 影响：baseline/variant trades=302/240，closed_trades=49/51，PF=0.734/0.852，净收益=-10.62%/-6.11%，最大回撤=24.24%/21.32%，样本充足但整体仍为负收益，结论继续 `retest`，不能 keep。
- 验证：A/B 命令完成并输出 `sample_sufficient=true`、`possible_over_filtering=false`、`verdict=retest`；抽取报告 Raw Metrics 确认指标。
- Git：`Run full-master liquidity retest`（本条随该提交一起提交并 push）。

### 15:09:31 +08:00 - 导出 full dynamic symbol master
- 类型：报告 / 文档 / Git
- 改动：运行 `python main.py dynamic-symbol-master --output reports\2026-06-09\dynamic_master_full.json`，导出不使用 `--source-limit` 的 full dynamic `SymbolMaster`。
- 原因：为下一轮 `liquidity_50m` full master A/B 准备固定 universe，降低 source-limit 截断样本对实验判断的干扰。
- 影响：生成 `reports/2026-06-09/dynamic_master_full.json`，当前包含 418 个 Binance 现货 USDT symbols；本节点只固化 universe，不产生 A/B keep/retest 结论。
- 验证：命令成功输出 `symbols=418`、`source_limit=None`、`source_limit_applied=false`；抽查 JSON 文件头部确认 `created_at_utc=2026-06-09T07:07:56+00:00` 且 symbols 已写入。
- Git：`Export full dynamic universe symbol master`（本条随该提交一起提交并 push）。

### 15:03:41 +08:00 - 固定 master 的 liquidity_50m 非重叠 walk-forward
- 类型：回测 / A/B / 报告 / 文档 / Git
- 改动：使用 `reports/2026-06-09/dynamic_master_source150.json` 作为固定 `SymbolMaster`，运行 `liquidity_50m` 非重叠 walk-forward：`2025-01-01 -> 2025-06-01` 与 `2025-06-01 -> 2026-06-01`，参数为 `--max-symbols 40 --allow-data-gaps --no-obsidian`。
- 改动：生成 `abtest_dynamic_universe_liquidity_50m_2025-01-01_2025-06-01_v2.md`、`abtest_dynamic_universe_liquidity_50m_2025-06-01_2026-06-01_v4.md`、`abtest_summary_dynamic_universe_liquidity_50m_2026-06-09_v7.md` 及对应底层 backtest 报告。
- 原因：验证 `liquidity_50m` 在固定 master 文件下是否仍延续改善，降低当前 `exchangeInfo` 快照漂移对实验结论的影响。
- 影响：早期段 baseline/variant closed_trades=19/16，样本仍不足但 variant 改善 PF、净收益和回撤；近端段 baseline/variant closed_trades=55/56，样本充足且 PF 0.697 -> 0.753、净收益 -13.04% -> -10.31%、最大回撤 26.71% -> 24.92%。汇总 v7 显示 `unique_coverage_days=516`、`overlap_periods=0`，但因一个 variant period 样本不足和 `source_limit` 风险继续 `retest`。
- 验证：`abtest-walk-forward` 命令成功完成；抽取 Raw Metrics 确认两段指标和 v7 汇总结论。
- Git：`Run fixed-master liquidity walk-forward retest`（本条随该提交一起提交并 push）。

### 14:20:26 +08:00 - 增加 dynamic symbol master 导出命令
- 类型：代码 / 报告 / 测试 / 文档 / Git
- 改动：新增 `python main.py dynamic-symbol-master --output ... [--source-limit N]`，可只导出 dynamic universe `SymbolMaster` JSON，不触发长回测或 A/B。
- 改动：用新命令导出 `reports/2026-06-09/dynamic_master_source150.json`，固定当前 `source-limit=150` 的 150 个 symbols，供后续 `--symbol-master-file` 复跑使用。
- 原因：上一节点已支持保存/加载 master，但只能绑在长回测/A/B 命令上；单独导出命令更符合固定数据集后再实验的回测纪律，也方便后续复现实验 universe。
- 影响：后续可以先导出 master，再对 `liquidity_50m` 做非重叠 walk-forward 或更大 universe 复测，避免每次都重新依赖当前 `exchangeInfo`。
- 验证：运行 `python main.py dynamic-symbol-master --help`、`python -m compileall main.py src tests`、`python tests\test_universe.py` 均通过；实际运行 `python main.py dynamic-symbol-master --source-limit 150 --output reports\2026-06-09\dynamic_master_source150.json` 成功输出 150 个 symbols。
- Git：`Add dynamic symbol master export command`（本条随该提交一起提交并 push）。

### 14:16:17 +08:00 - Dynamic universe 支持固定 symbol master
- 类型：代码 / 测试 / 文档 / Git
- 改动：新增 `save_symbol_master` 和 `load_symbol_master`，支持把 dynamic universe 的 `SymbolMaster` 保存为 JSON，并在后续回测中复用。
- 改动：`backtest-dynamic-universe`、`abtest` 和 `abtest-walk-forward` 新增 `--symbol-master-file` 与 `--write-symbol-master`；`--symbol-master-file` 与 `--source-limit` 互斥，避免同时声明两套 master 来源。
- 改动：`run_abtest` 支持传入预构建 `dynamic_symbol_master`，A/B baseline 和 variant 继续共享同一份 master；walk-forward 也可在多个 period 间复用同一份 master。
- 原因：参考开源量化回测项目的固定数据集/固定 pair universe 纪律，减少每次运行依赖当前 Binance `exchangeInfo` 快照带来的漂移，让后续 `liquidity_50m` 扩大 universe 复测更可复现。
- 影响：后续可以先用 `--write-symbol-master reports/.../dynamic_master.json` 固化 master，再用 `--symbol-master-file` 对不同实验或不同时间段复跑，确保只改变实验参数或日期窗口。
- 验证：运行 `python tests\test_universe.py`、`python tests\test_abtest.py`、`python -m compileall main.py src tests` 均通过；`python main.py abtest --help` 与 `python main.py backtest-dynamic-universe --help` 均显示新参数；非 dynamic A/B 误传 `--symbol-master-file` 会报错。
- Git：`Add reusable dynamic universe symbol masters`（本条随该提交一起提交并 push）。

### 14:07:33 +08:00 - Dynamic Universe liquidity_50m 扩大 universe 复测
- 类型：回测 / A/B / 报告 / 文档 / Git
- 改动：运行 `liquidity_50m` dynamic universe A/B，区间为 `2025-06-01 -> 2026-06-01`，参数扩大到 `--source-limit 150 --max-symbols 40 --allow-data-gaps --no-obsidian`。
- 改动：第一次运行在 30 分钟超时前生成 baseline 报告 `reports/2026-06-09/backtest_dynamic_universe_2025-06-01_2026-06-01_v5.md`；缓存变热后第二次完整生成 `backtest_dynamic_universe_2025-06-01_2026-06-01_v6.md`、`backtest_dynamic_universe_2025-06-01_2026-06-01_v7.md`、`abtest_dynamic_universe_liquidity_50m_2025-06-01_2026-06-01_v3.md` 和 `abtest_summary_dynamic_universe_liquidity_50m_2026-06-09_v6.md`。
- 原因：上一轮 `source-limit 100 / max-symbols 30` 的 `liquidity_50m` 改善仍可能依赖当前快照 master 的前 100 个 symbols；需要用更大的 dynamic universe 检查方向是否延续。
- 影响：扩大到 150/40 后，baseline closed_trades=55、variant closed_trades=56，样本充足；variant 将 PF 从 0.697 提升到 0.753，净收益从 -13.04% 改善到 -10.31%，最大回撤从 26.71% 降到 24.92%。方向仍改善，但总汇总 v6 因 period 重叠和 `source_limit` 风险继续保持 `retest`。
- 验证：A/B 命令第二次成功完成；`abtest-summary` v6 成功生成，显示 periods=6、sufficient_periods=4、unique_coverage_days=516、overlap_periods=5、verdict=`retest`。
- Git：`Run larger liquidity universe retest`（本条随该提交一起提交并 push）。

### 13:07:37 +08:00 - A/B 汇总增加 dynamic universe 偏差提示
- 类型：代码 / 报告 / 测试 / 文档 / Git
- 改动：扩展 `src/crypto_trading_system/abtest_summary.py`，从单段 A/B 报告的 Dynamic Universe Metadata 中提取 master count、`source_limit` 和 universe refreshes，并在汇总报告中输出 `Universe Bias Checks`。
- 改动：更新 `tests/test_abtest_summary.py`，覆盖 dynamic metadata 解析、`universe_warnings` 汇总和 Markdown / Raw Summary 输出。
- 改动：重新生成 `reports/2026-06-09/abtest_summary_dynamic_universe_liquidity_50m_2026-06-09_v5.md`，报告显示 `universe_warnings=2`，包括当前 Binance `exchangeInfo` master 依赖和 5/5 periods 使用 `source_limit`。
- 原因：参考 Freqtrade、VectorBT、Backtrader 等开源项目的回测纪律后，当前最需要补强的是让 dynamic universe 回测报告显式暴露幸存者偏差、当前快照 master 和调试截断风险，而不是只看 PF/净收益。
- 影响：以后 A/B 汇总不会只给指标结论，还会提醒在进入 keep review 前先扩大或取消 `source_limit`，并研究历史/退市 symbol master。
- 验证：运行 `python tests\test_abtest_summary.py`、`python tests\test_abtest_walk_forward.py`、`python -m compileall main.py src tests` 均通过；运行 `python main.py abtest-summary --experiment liquidity_50m --mode dynamic_universe --reports-date 2026-06-09 --no-obsidian` 成功生成 v5。
- Git：`Add dynamic universe bias warnings to abtest summary`（本条随该提交一起提交并 push）。

### 13:00:10 +08:00 - Dynamic Universe liquidity_50m 非重叠 walk-forward 验证
- 类型：回测 / A/B / 报告 / 文档 / Git
- 改动：运行 `liquidity_50m` dynamic universe 非重叠 walk-forward A/B，区间为 `2025-01-01 -> 2025-06-01` 与 `2025-06-01 -> 2026-06-01`，参数为 `--source-limit 100 --max-symbols 30 --allow-data-gaps --no-obsidian`。
- 改动：生成 `reports/2026-06-09/abtest_dynamic_universe_liquidity_50m_2025-01-01_2025-06-01_v1.md`、`reports/2026-06-09/abtest_dynamic_universe_liquidity_50m_2025-06-01_2026-06-01_v2.md` 和 `reports/2026-06-09/abtest_summary_dynamic_universe_liquidity_50m_2026-06-09_v4.md`，并同步更新 TODO、开发计划和 Obsidian 实验日志。
- 原因：上一轮 `liquidity_50m` 的多窗口证据存在重叠，不能当作独立 walk-forward 证据；需要用非重叠窗口确认改善是否稳定。
- 影响：非重叠覆盖为 `unique_coverage_days=516`、`overlap_periods=0`，但只有 1 个 period 样本充足；早期窗口 variant closed_trades=12，低于 `closed_trades >= 20` 样本线，因此自动结论仍为 `retest`。
- 验证：A/B walk-forward 命令成功完成；抽取 Raw Metrics 确认 `2025-01-01 -> 2025-06-01` 为 baseline PF=0.198 / net=-10.37% / MDD=12.67%，variant PF=0.232 / net=-8.51% / MDD=10.33%，但样本不足；`2025-06-01 -> 2026-06-01` 为 baseline PF=0.718 / net=-8.77% / MDD=19.70%，variant PF=0.810 / net=-5.53% / MDD=18.76%，样本充足且方向改善。
- Git：`Run non-overlap liquidity walk-forward retest`（本条随该提交一起提交并 push）。

### 12:31:40 +08:00 - A/B 汇总增加时段重叠分析
- 类型：代码 / 报告 / 测试 / 文档 / Git
- 改动：扩展 `src/crypto_trading_system/abtest_summary.py`，在多时段汇总中计算 `total_period_days`、`unique_coverage_days` 和 `overlap_periods`。
- 改动：当 A/B 汇总时段存在重叠时，自动结论保持 `retest`，避免把重叠窗口误判为完全独立证据。
- 改动：更新 `tests/test_abtest_summary.py`，覆盖非重叠窗口的候选 keep 逻辑和重叠窗口保持 `retest` 的规则。
- 改动：重新生成 `reports/2026-06-09/abtest_summary_dynamic_universe_liquidity_50m_2026-06-09_v3.md`，显示 `total_period_days=881`、`unique_coverage_days=516`、`overlap_periods=2`。
- 原因：`liquidity_50m` 当前多个验证窗口存在明显重叠，直接按 periods 数量计数会高估证据独立性。
- 影响：多时段汇总更接近专业 walk-forward 纪律；`liquidity_50m` 仍是优先验证对象，但在存在重叠窗口时不会被自动提升为 keep 候选。
- 验证：运行 `python tests\test_abtest_summary.py`、`python tests\test_abtest_walk_forward.py`、`python -m compileall main.py src tests` 均通过；真实运行 `python main.py abtest-summary --experiment liquidity_50m --mode dynamic_universe --reports-date 2026-06-09 --no-obsidian` 成功生成 v3 汇总。
- Git：`Add abtest overlap coverage summary`（本条随该提交一起提交并 push）。

### 02:47:41 +08:00 - 增加 A/B walk-forward 编排命令
- 类型：代码 / 测试 / 文档 / Git
- 改动：新增 `src/crypto_trading_system/abtest_walk_forward.py`，支持解析 `START:END` 或 `START -> END` 多时段参数，并校验日期顺序。
- 改动：新增 CLI 命令 `python main.py abtest-walk-forward --experiment ... --periods ...`，可按多个时段顺序运行同一 A/B 实验，并在本次运行结束后生成只包含本次 period reports 的多时段汇总报告。
- 改动：新增 `tests/test_abtest_walk_forward.py`，覆盖 period 解析、空输入和非递增日期校验。
- 原因：`liquidity_50m` 已进入跨时段验证阶段，手工逐段运行再单独汇总容易漏步骤；需要一个可复现的 walk-forward 编排入口。
- 影响：后续可以用单条命令运行多个 dynamic universe A/B 时段，例如 `python main.py abtest-walk-forward --experiment liquidity_50m --dynamic-universe --periods 2025-01-01:2025-09-01,2025-06-01:2026-06-01 --source-limit 100 --max-symbols 30 --allow-data-gaps --no-obsidian`。
- 验证：运行 `python tests\test_abtest_walk_forward.py`、`python tests\test_abtest_summary.py`、`python tests\test_abtest.py`、`python -m compileall main.py src tests`，均通过；运行 `python main.py abtest-walk-forward --help` 成功显示 CLI 帮助。
- Git：`Add abtest walk-forward command`（本条随该提交一起提交并 push）。

### 02:43:31 +08:00 - Dynamic Universe liquidity_50m 更长近端窗口复测
- 类型：回测 / A/B / 报告 / 文档 / Git
- 改动：运行 `liquidity_50m` dynamic universe A/B，区间为 `2025-06-01 -> 2026-06-01`，参数为 `--source-limit 100 --max-symbols 30 --allow-data-gaps --no-obsidian`。
- 改动：生成 `reports/2026-06-09/abtest_dynamic_universe_liquidity_50m_2025-06-01_2026-06-01_v1.md` 及底层 dynamic universe backtest 报告。
- 改动：重新运行 `abtest-summary`，生成 `reports/2026-06-09/abtest_summary_dynamic_universe_liquidity_50m_2026-06-09_v2.md`，纳入 3 个 `liquidity_50m` dynamic universe 时段。
- 原因：上一段 `2025-09-01 -> 2026-06-01` 的 variant closed_trades=19，刚好低于样本线；需要用更长近端窗口确认方向改善是否能在充足样本下成立。
- 影响：本轮 baseline closed_trades=36、variant closed_trades=38，样本充足；variant 将 PF 从 0.718 提升到 0.810，净收益从 -8.77% 改善到 -5.53%，最大回撤从 19.70% 降到 18.76%。多时段汇总显示 3 个时段中 2 个充足样本时段均改善，但仍因一个短切片 variant 样本不足保持 `retest`。
- 验证：A/B 命令和 `abtest-summary` 命令均成功完成；自动结论为 `sample_sufficient=true`、`verdict=retest`。
- Git：`Run longer liquidity dynamic universe retest`（本条随该提交一起提交并 push）。

### 02:27:20 +08:00 - 增加 A/B 多时段汇总报告
- 类型：代码 / 报告 / 测试 / 文档 / Git
- 改动：新增 `src/crypto_trading_system/abtest_summary.py`，支持从已生成的 A/B Markdown 报告中解析 Raw Metrics JSON，并按 experiment、mode、日期目录聚合多时段结果。
- 改动：新增 CLI 命令 `python main.py abtest-summary --experiment ... --mode dynamic_universe --reports-date ...`，输出 `abtest_summary_*` Markdown 汇总报告。
- 改动：新增 `tests/test_abtest_summary.py`，覆盖报告解析、跨时段汇总、variant 样本不足时保持 `retest` 的规则。
- 改动：生成 `reports/2026-06-09/abtest_summary_dynamic_universe_liquidity_50m_2026-06-09_v1.md` 和 `reports/2026-06-09/abtest_summary_dynamic_universe_history_365_2026-06-09_v1.md`。
- 原因：dynamic universe A/B 已经进入多时段验证阶段，继续手工翻单份报告容易遗漏样本不足、浮点微差和跨段不稳定问题；需要一个轻量汇总入口辅助 keep/retest/reject 判断。
- 影响：`liquidity_50m` 汇总为 2 个时段、1 个充足样本时段，结论 `retest`；`history_365` 汇总为 3 个时段、2 个充足样本时段，因仍包含样本不足时段且近端段无实质改善，结论 `retest`。
- 验证：运行 `python tests\test_abtest_summary.py`、`python tests\test_abtest.py`、`python tests\test_history.py`、`python tests\test_trade_state.py`、`python tests\test_replay.py`、`python tests\test_universe.py`、`python -m compileall main.py src tests`，均通过；真实运行两次 `abtest-summary` 成功生成汇总报告。
- Git：`Add abtest multi-period summary`（本条随该提交一起提交并 push）。

### 02:19:05 +08:00 - Dynamic Universe liquidity_50m 近端跨段复测
- 类型：回测 / A/B / 报告 / 文档 / Git
- 改动：运行 `liquidity_50m` dynamic universe A/B，区间为 `2025-09-01 -> 2026-06-01`，参数为 `--source-limit 100 --max-symbols 30 --allow-data-gaps --no-obsidian`。
- 改动：生成 `reports/2026-06-09/abtest_dynamic_universe_liquidity_50m_2025-09-01_2026-06-01_v1.md` 及底层 dynamic universe backtest 报告，并更新仓库开发计划与 Obsidian 实验日志。
- 原因：`liquidity_50m` 在 `2025-01-01 -> 2025-09-01` 显示 promising retest，需要验证近端市场中方向是否延续。
- 影响：variant 将 trades 从 37 降到 24、closed_trades 从 20 降到 19；PF 从 0.451 提升到 0.479，最大回撤从 18.06% 降到 15.99%，净收益从 -10.09% 改善到 -8.23%。方向延续但 variant 样本未达到 `closed_trades >= 20`，仍不能 keep。
- 验证：A/B 命令成功完成；自动结论为 `sample_sufficient=false`、`verdict=retest`。
- Git：`Run dynamic universe liquidity cross-period retest`（本条随该提交一起提交并 push）。

### 02:07:15 +08:00 - Dynamic Universe history_365 近端跨段复测
- 类型：回测 / A/B / 报告 / 文档 / Git
- 改动：运行 `history_365` dynamic universe A/B，区间为 `2025-09-01 -> 2026-06-01`，参数为 `--source-limit 100 --max-symbols 30 --allow-data-gaps --no-obsidian`。
- 改动：生成 `reports/2026-06-09/abtest_dynamic_universe_history_365_2025-09-01_2026-06-01_v1.md` 及底层 dynamic universe backtest 报告，并更新仓库开发计划与 Obsidian 实验日志。
- 原因：前一段 `2025-01-01 -> 2025-09-01` 中 `history_365` 显示 promising retest，需要用另一段市场验证改善是否稳定。
- 影响：本轮 baseline closed_trades=20、variant closed_trades=20，样本充足；但胜率、Profit factor、Sharpe、最大回撤、净收益、止损率和 avg_r 完全一致，说明 `history_365` 的改善不具备跨段稳定性，不能 keep。
- 验证：A/B 命令成功完成；baseline trades=37、closed_trades=20、PF=0.451、净收益=-10.09%、最大回撤=18.06%；variant trades=35、closed_trades=20、PF=0.451、净收益=-10.09%、最大回撤=18.06%。
- 备注：曾尝试运行 `2024-06-01 -> 2024-12-31` 同参数长窗口，20 分钟超时且只留下 baseline 半成品报告，已删除该未完成报告，未作为实验结论。
- Git：`Run dynamic universe history cross-period retest`（本条随该提交一起提交并 push）。

### 01:22:00 +08:00 - Dynamic Universe liquidity_50m 充足样本复测
- 类型：回测 / A/B / 报告 / 文档 / Git
- 改动：运行 `liquidity_50m` dynamic universe A/B，区间为 `2025-01-01 -> 2025-09-01`，参数为 `--source-limit 100 --max-symbols 30 --allow-data-gaps --no-obsidian`。
- 改动：生成 `reports/2026-06-09/abtest_dynamic_universe_liquidity_50m_2025-01-01_2025-09-01_v1.md` 及底层 dynamic universe backtest 报告，并更新仓库开发计划与 Obsidian 实验日志。
- 原因：`history_365` 已在同一窗口显示 promising retest，`pump_chase_strict` 无差异；需要验证提高最小成交额门槛是否也能在充足样本下改善风险收益。
- 影响：variant 将 trades 从 108 降到 60、closed_trades 从 33 降到 30，同时将 Profit factor 从 0.431 提升到 0.648，最大回撤从 19.84% 降到 14.69%，净收益从 -15.27% 改善到 -8.13%；结论为 promising `retest`，仍不能直接 keep。
- 验证：A/B 命令成功完成；baseline closed_trades=33、PF=0.431、Sharpe=-1.345、净收益=-15.27%；variant closed_trades=30、PF=0.648、Sharpe=-0.630、净收益=-8.13%。
- Git：`Run sufficient dynamic universe liquidity retest`（本条随该提交一起提交并 push）。

### 01:10:49 +08:00 - Dynamic Universe pump_chase_strict 充足样本复测
- 类型：回测 / A/B / 报告 / 文档 / Git
- 改动：运行 `pump_chase_strict` dynamic universe A/B，区间为 `2025-01-01 -> 2025-09-01`，参数为 `--source-limit 100 --max-symbols 30 --allow-data-gaps --no-obsidian`。
- 改动：生成 `reports/2026-06-09/abtest_dynamic_universe_pump_chase_strict_2025-01-01_2025-09-01_v1.md` 及底层 dynamic universe backtest 报告，并更新仓库开发计划与 Obsidian 实验日志。
- 原因：在 `history_365` 样本过线后，用同一 dynamic universe 和日期窗口检验收紧追高扣分是否能改变交易集。
- 影响：baseline 与 variant 完全一致，closed_trades 均为 33，PF 均为 0.431，净收益均为 -15.27%；说明当前 `pump_chase_strict` 参数在该 dynamic universe 样本中没有实际筛选效果。
- 验证：A/B 命令成功完成；`sample_sufficient=true`，但所有核心指标无差异。
- Git：`Run sufficient dynamic universe pump retest`（本条随该提交一起提交并 push）。

### 00:58:53 +08:00 - Dynamic Universe history_365 样本过线复测
- 类型：回测 / A/B / 报告 / 文档 / Git
- 改动：运行 `history_365` dynamic universe A/B，区间拉长到 `2025-01-01 -> 2025-09-01`，参数保持 `--source-limit 100 --max-symbols 30 --allow-data-gaps --no-obsidian`。
- 改动：生成 `reports/2026-06-09/abtest_dynamic_universe_history_365_2025-01-01_2025-09-01_v1.md` 及底层 dynamic universe backtest 报告，并更新仓库开发计划与 Obsidian 实验日志。
- 原因：上一轮 `2025-01-01 -> 2025-06-01` 只有 14/13 笔闭合交易，仍未达到 `closed_trades >= 20`；需要拉长时间段验证 `history_365` 是否在充足样本下改善策略质量。
- 影响：本轮 baseline closed_trades=33、variant closed_trades=29，样本首次充足；variant 胜率、Profit factor、净收益和最大回撤均改善，但策略整体仍为负收益，因此结论为 promising `retest`，不能直接 keep。
- 验证：A/B 命令成功完成；baseline PF=0.431、净收益=-15.27%、最大回撤=19.84%；variant PF=0.654、净收益=-7.84%、最大回撤=15.99%；`sample_sufficient=true`。
- Git：`Run sufficient dynamic universe history retest`（本条随该提交一起提交并 push）。

### 00:30:11 +08:00 - 负缓存后扩大 Dynamic Universe A/B
- 类型：回测 / A/B / 报告 / 文档 / Git
- 改动：运行 `history_365` dynamic universe A/B，区间为 `2025-01-01 -> 2025-06-01`，参数为 `--source-limit 100 --max-symbols 30 --allow-data-gaps --no-obsidian`。
- 改动：生成 `reports/2026-06-09/abtest_dynamic_universe_history_365_2025-01-01_2025-06-01_v1.md` 及底层 dynamic universe backtest 报告，并更新仓库开发计划与 Obsidian 实验日志。
- 原因：验证 K 线无数据负缓存后，扩大 dynamic universe 是否能让 A/B 样本达到 `closed_trades >= 20`。
- 影响：样本从上一轮扩大版的 baseline 17 trades / 11 closed_trades 提升到 36 trades / 14 closed_trades，但仍未达到样本充足门槛；`history_365` 继续保留为 `retest`，不能 keep。
- 验证：A/B 命令成功完成；baseline closed_trades=14、PF=0.198、净收益=-10.37%、最大回撤=12.67%；variant closed_trades=13、PF=0.214、净收益=-9.44%、最大回撤=11.66%；`sample_sufficient=false`。
- Git：`Run larger dynamic universe history retest`（本条随该提交一起提交并 push）。

### 00:03:57 +08:00 - 增加 K 线无数据负缓存
- 类型：代码 / 数据库 / 测试 / 文档 / Git
- 改动：新增 `kline_unavailable_ranges` SQLite 表，用于记录 Binance 对指定 `symbol`、`interval`、时间区间返回空 K 线批次的情况。
- 改动：`fetch_klines_cached` 在命中无数据区间时直接使用 no-data marker，不再重复请求 Binance；同时保留 `allow_data_gaps=false` 时抛出数据质量错误的原有行为。
- 改动：新增 `tests/test_history.py`，覆盖空批次写入负缓存、二次请求不再访问 API、严格数据缺口模式仍然报错。
- 改动：更新 `TODO.md`、仓库开发计划和 Obsidian 开发计划，将 K 线无数据负缓存标记为已完成。
- 原因：dynamic universe A/B 扩大时，新上市或历史区间无数据的 symbol 会反复触发 Binance 请求，拖慢实验迭代。
- 影响：后续同区间 dynamic universe smoke / A/B 对无历史 symbol 的重复请求会减少；已有正向 K 线缓存和正常有数据路径不变。
- 验证：运行 `python tests\test_history.py`、`python tests\test_replay.py`、`python tests\test_universe.py`、`python tests\test_abtest.py`，均通过。
- Git：`Add kline no-data negative cache`（本条随该提交一起提交并 push）。

## 2026-06-08

### 23:53:36 +08:00 - 跑 Dynamic Universe A/B 扩大复测
- 类型：回测 / A/B / 报告 / 文档 / Git
- 改动：运行 `history_365`、`pump_chase_strict`、`liquidity_50m` 三组 dynamic universe A/B，区间为 `2025-01-01 -> 2025-04-01`，参数为 `--source-limit 60 --max-symbols 10 --allow-data-gaps --no-obsidian`。
- 改动：追加运行扩大版 `history_365` dynamic universe A/B，区间为 `2025-01-01 -> 2025-06-01`，参数为 `--source-limit 60 --max-symbols 20 --allow-data-gaps --no-obsidian`。
- 改动：生成 `reports/2026-06-08/` 下的 dynamic universe A/B 报告，并更新仓库开发计划、Obsidian 开发计划和 Obsidian 实验日志。
- 原因：固定 symbols A/B 对选币过滤参数没有区分度；需要用历史动态 universe 验证参数类实验是否真正改变交易集和风险收益。
- 影响：确认 dynamic universe A/B 链路可运行；但当前 `source-limit` 和当前 `exchangeInfo` master 下的闭合交易仍不足 20，所有自动结论均为 `retest`，不能 keep 默认策略。
- 验证：四份 A/B 报告均生成成功；`history_365` 扩大版 closed_trades 为 11，`sample_sufficient=false`；`liquidity_50m` 能减少交易数和回撤但样本仅 3 笔闭合交易。
- Git：`Run dynamic universe A/B retests`（本条随该提交一起提交并 push）。

## 2026-06-07

### 00:16:58 +08:00 - 增加 commit 后自动 push 规则
- 类型：文档 / 规则 / Git
- 改动：在 `AGENTS.md` 中增加规则，要求每次创建 Git commit 后继续 push 当前分支到 `origin`，除非用户明确要求不 push，或遇到网络、权限、远端冲突等失败。
- 改动：同步调整失败处理规则，若无法 commit 或 push，都需要写入 `dailylog.md` 并明确告知用户。
- 原因：用户希望工程文件夹中的代码、说明文件和报告能及时同步到 GitHub，方便另一台电脑继续工作。
- 影响：后续改动完成后会默认进入“记录 dailylog -> commit -> push”的闭环；重要信息更不容易只留在本机。
- 验证：检查 `AGENTS.md` 已包含 commit 后 push 的规则；文档变更，未运行代码测试。
- Git：`Push after each commit by default`（本条随该提交一起提交并 push）。

### 00:13:28 +08:00 - 将近期 dailylog 改为中文
- 类型：文档 / 规则 / Git
- 改动：将 `dailylog.md` 近期英文记录改为中文表达，并保留必要的命令名、配置键、状态值和 Git commit message。
- 改动：在 `AGENTS.md` 中增加规则，要求以后 `dailylog.md` 默认尽量使用中文记录。
- 原因：dailylog 是恢复项目上下文的重要入口，中文记录更方便快速回顾当天做了什么。
- 影响：后续工程审计日志会优先使用中文；技术标识如 `BUY_CANDIDATE`、`sample_sufficient`、`python main.py ...` 仍保持原样。
- 验证：检查 `dailylog.md` 近期记录已改为中文，确认 `AGENTS.md` 包含 dailylog 中文记录规则；文档变更，未运行代码测试。
- Git：`Localize dailylog entries`（本条随该提交一起提交）。

### 00:06:21 +08:00 - 将 TODO 改为中文
- 类型：文档 / 规则 / Git
- 改动：将 `TODO.md` 重写为中文，同时保留准确的命令名、配置键、状态值和代码标识。
- 改动：在 `AGENTS.md` 中增加 `TODO.md` 维护规则，要求后续 TODO 主要使用中文记录。
- 原因：TODO 是日常规划入口，纯英文任务会让恢复项目上下文变慢。
- 影响：后续任务清单更容易阅读；`BUY_CANDIDATE`、`sample_sufficient`、`python main.py ...` 等技术标识保持不变。
- 验证：检查 `TODO.md` 已改为中文，并确认 `AGENTS.md` 包含 TODO 中文记录规则；文档变更，未运行代码测试。
- Git：`Convert TODO to Chinese`（本条随该提交一起提交）。

## 2026-06-06

### 23:49:57 +08:00 - 增加 Dynamic Universe Backtest MVP
- 类型：代码 / 回测 / 报告 / 测试 / 文档 / Git
- 改动：新增 Dynamic Universe Backtest MVP，`backtest-dynamic-universe` 会基于已收盘 1h K 线每日重建历史 universe，使用 BTCUSDT 4h 作为全局时间轴，并把动态 universe 元数据写入报告。
- 改动：新增动态 universe helper，支持当前 `exchangeInfo` symbol master、`--source-limit`、预筛分数、每日刷新 key、过滤统计和 summary 生成。
- 改动：扩展 A/B 测试，支持 `--dynamic-universe`、`--max-symbols` 和 `--source-limit`；baseline 和 variant 共享同一份内存中的动态 symbol master。
- 改动：新增测试，覆盖未来数据排除、24h universe 过滤、source-limit 排序、BTC 时间轴失败、每日刷新 key 行为和动态 A/B 共享 master。
- 改动：更新 `TODO.md`、开发计划、Obsidian 实验日志，并生成 `reports/2026-06-06/` 下的最终 smoke 报告。
- 原因：固定 symbols 回测和当前快照回测不足以验证选币过滤参数；要做有意义的选币规则 A/B，必须先有动态 universe 历史回放。
- 影响：可以运行 `python main.py backtest-dynamic-universe --start 2025-01-01 --end 2025-02-01 --source-limit 20 --max-symbols 5 --no-obsidian --allow-data-gaps`，也可以用 `python main.py abtest --experiment history_250 --dynamic-universe ...` 做动态 A/B。
- 验证：运行 `python -m compileall main.py src tests`、`python tests\test_trade_state.py`、`python tests\test_replay.py`、`python tests\test_universe.py`、`python tests\test_abtest.py`；smoke 生成 `backtest_dynamic_universe_2025-01-01_2025-02-01_v4.md`，trades=3、closed_trades=3、sample_sufficient=false；动态 A/B 生成 `abtest_dynamic_universe_history_250_2025-01-01_2025-02-01_v2.md`，verdict=retest。
- Git：`Add dynamic universe backtest MVP`（本条随该提交一起提交）。

### 23:02:52 +08:00 - 增加 Universe Snapshot 回测
- 类型：代码 / 报告 / 测试 / 文档 / Git
- 改动：新增 `src/crypto_trading_system/backtest/universe.py` 和 `backtest-universe` CLI 命令，用当前 Binance 市场快照构建 symbol 池，筛选交易对并回放历史 K 线。
- 改动：扩展回测 replay 和报告，加入 `universe_mode`、快照元数据、replay/skipped symbol 数量、当前快照警告和 `backtest_universe_*` 报告文件名。
- 改动：当快照 symbol 在指定回测区间没有主周期历史数据时跳过，而不是让回测崩溃；被跳过的 symbol 会记录到报告里。
- 改动：新增 `tests/test_universe.py`，更新 `TODO.md`，同步开发计划，并将 universe snapshot smoke-test 摘要写入 Obsidian 实验日志。
- 原因：固定 symbols 回测不适合评估选币过滤参数；snapshot MVP 提供一个更广、更可复现的第一步，同时明确记录幸存者偏差限制。
- 影响：可以运行 `python main.py backtest-universe --start 2025-01-01 --end 2025-02-01 --max-symbols 3 --no-obsidian --allow-data-gaps` 生成 universe snapshot 回测报告。
- 验证：运行 `python -m compileall main.py src tests`、`python tests\test_trade_state.py`、`python tests\test_replay.py`、`python tests\test_abtest.py`、`python tests\test_universe.py`；smoke 生成 `reports/2026-06-06/backtest_universe_2025-01-01_2025-02-01_v1.md`，trades=1、closed_trades=1、sample_sufficient=false。
- Git：`Add universe snapshot backtest`（本条随该提交一起提交）。

### 21:46:06 +08:00 - 增加项目记忆规则
- 类型：文档 / 规则 / Git
- 改动：更新 `AGENTS.md`，增加 Project Memory Rules，将 `dailylog.md`、`TODO.md`、Obsidian 开发计划和 Obsidian 实验日志的职责拆开。
- 改动：创建 Obsidian 笔记 `D:\MyNotebook-Obsidian\CryptoTradingSystem\CryptoTrading Experiment Log.md`，使用预期的中文文件名；加入使用说明、固定实验模板和 2026-06-06 A/B 选币参数复盘。
- 原因：`dailylog.md` 只适合审计工程改动，实验结果和研究结论容易在几天后丢失上下文。
- 影响：以后每次任务结束前都要判断该更新哪些记忆文件；跑回测、A/B、模拟盘评估或扫盘对比并形成结论时，必须更新 Obsidian 实验日志。
- 验证：确认 `AGENTS.md` 包含 Project Memory Rules；确认 Obsidian 实验日志存在，且包含预期文件名、标题、模板和 A/B 复盘章节。
- Git：`Update project memory rules`（本条随该提交一起提交）。

### 19:51:07 +08:00 - 增加 A/B 实验框架
- 类型：代码 / 配置 / 回测 / 报告 / 测试
- 改动：新增 `config/experiments.toml`，定义 `history_250`、`history_365`、`pump_chase_strict`、`liquidity_50m` 等配置覆盖类实验，并将需要结构性逻辑支持的实验标记为 disabled。
- 改动：新增 `abtest` runner 和 CLI，支持自动运行 baseline 与 variant 两次回测、受控应用实验 override、生成统一 A/B Markdown 报告。
- 改动：A/B 报告固定输出 changed_param、old_value、new_value、closed_trades、stop_rate、profit_factor、avg_r、max_drawdown_pct、net_return_pct、sharpe、sample_sufficient、possible_over_filtering、verdict 和 reason。
- 改动：新增 A/B 单元测试，覆盖未知实验、disabled 实验、baseline 不被 variant 污染、override 路径白名单。
- 影响：参数类选币实验可以通过 `python main.py abtest --experiment ...` 复现和对比，不修改默认 `settings.toml`；结构性逻辑实验仍需单独分支实现。
- 验证：运行 `python -m compileall main.py src tests`、`python tests\test_trade_state.py`、`python tests\test_replay.py`、`python tests\test_abtest.py`，均通过；烟测 `python main.py abtest --experiment history_250 --symbols BTCUSDT,ETHUSDT,SOLUSDT --start 2025-01-01 --end 2025-06-01 --no-obsidian` 生成 A/B 报告，因 closed_trades=12 自动标记 `sample_sufficient=false`、`verdict=retest`。
- Git：`Add abtest experiment runner`（本条随该提交一并提交）。

### 18:42:44 +08:00 - 更新选币优化 TODO
- 类型：文档 / 计划
- 改动：更新 `TODO.md` 的 Priority 1 清单，将验证池补位、动态 warmup、扣分参数化、模拟盘只导入 `BUY_CANDIDATE`、`sample_sufficient` 标记列为已完成。
- 改动：新增后续待实施的单独 A/B 项，包括 180/250/365 历史长度对比、三段式历史结构、追高过滤收紧、流动性门槛、日线强趋势硬门槛和趋势相关高波动惩罚。
- 影响：后续选币策略优化会按单一变量逐项验证，避免一次性叠加多个硬过滤导致结果无法归因。
- 验证：文档变更，未运行代码测试；已确认 `TODO.md` 写入成功。
- Git：`Update selection optimization todo`（本条随该提交一并提交）。

### 18:40:43 +08:00 - 收紧选币流程并修复回测预热
- 类型：代码 / 配置 / 回测 / 扫描 / 模拟盘
- 改动：回测预热改为动态覆盖 `min_history_days + 60` 根日线，避免回测早期因历史长度不足产生人为无信号盲区，并同步覆盖 BTC/ETH 大盘环境历史。
- 改动：市场扫描先验证 `min(top_n * 2, 10)` 个候选，数据质量降级后再按 `BUY_CANDIDATE`、`WAIT_PULLBACK`、`WATCH_ONLY`、`REJECT` 优先级和 score 补足最终名单；扫描报告主表新增 `Action` 列。
- 改动：模拟盘导入默认只接受 `[paper].import_actions = ["BUY_CANDIDATE"]`，非允许 action 会计入 `skipped_action`，且不会触发旧 WATCHING 计划归档。
- 影响：回测、扫描和模拟盘的可交易信号口径更一致；该提交属于行为修复，回测结果允许变化。
- 验证：运行 `python -m compileall main.py src tests`、`python tests\test_trade_state.py`、`python tests\test_replay.py`，均通过；`python main.py scan --top 5 --no-obsidian` 生成 scan_id=502521f405e0，验证池为 10 个候选，报告含 Action 列；`python main.py paper add-from-scan --scan-id 502521f405e0` 输出 added=0、skipped=5、skipped_action=5、archived=0；BTCUSDT/ETHUSDT/SOLUSDT 2025-01-01 至 2025-06-01 回测从 baseline trades=6、closed_trades=3、first_trade=2025-04-12 变为 trades=15、closed_trades=12、first_trade=2025-01-02，确认旧 warmup 早期盲区被修复，且报告标记 sample_sufficient=false。
- Git：`Tighten selection workflow`（本条随该提交一并提交）。

### 18:33:47 +08:00 - 参数化选币扣分并增加回测样本字段
- 类型：代码 / 配置 / 回测 / 报告
- 改动：将追高扣分和 24h 高波动扣分从扫描器硬编码提取为 `[analysis]` 配置项，默认值保持旧逻辑等效。
- 改动：扫描、回测和单币复核共用新的扣分配置；回测报告新增 `sample_sufficient` 字段，闭合交易少于 20 笔时显式标记样本不足。
- 影响：默认参数下交易判定不应改变；新增字段用于防止把小样本回测指标误读为策略改善。
- 验证：运行 `python -m compileall main.py src tests`、`python tests\test_trade_state.py`、`python tests\test_replay.py`，均通过；BTCUSDT/ETHUSDT/SOLUSDT 2025-01-01 至 2025-06-01 阶段 A before/after 回测均为 trades=6、closed_trades=3、net_return=3.77%、max_drawdown=3.34%、win_rate=66.67%、profit_factor=4.80、stop_rate=33.33%。
- Git：`Parameterize selection penalties`（本条随该提交一并提交）。

### 17:44:49 +08:00 - 新增策略优化 TODO 清单
- 类型：文档 / 计划
- 改动：新增根目录 `TODO.md`，记录选币策略、买入规则、卖出规则和回测 A/B 测试的后续优化路线。
- 改动：将已完成的“数据质量 + 历史长度 + 大盘环境”过滤标记为完成，并把 365 天历史过滤、远离支撑过滤、流动性门槛、趋势强度、TP1 减仓和移动止损等规则列为待办。
- 影响：后续策略优化有了统一的待办入口，可以按单一变量逐项回测验证，避免一次改太多导致无法归因。
- 验证：文档变更，未运行代码测试；已检查 `TODO.md` 写入成功。
- Git：`Add strategy optimization todo`（本条随该提交一并提交）。

### 17:35:59 +08:00 - 增加数据质量、历史长度和大盘环境过滤
- 类型：代码 / 配置 / 回测 / 扫描
- 改动：新增 `market_regime.py`，用 BTC/ETH 日线 EMA20、EMA50 和 7 日涨跌判断 `RISK_ON`、`NEUTRAL`、`RISK_OFF`，弱市时将山寨币买入候选降级为观察。
- 改动：在 `[analysis]` 增加 `min_history_days`、`market_regime_filter_enabled`、`data_quality_filter_enabled`、`strict_data_quality_for_buy`，默认要求 180 根 1d K 线并启用严格数据质量过滤。
- 改动：扫描器在生成候选前应用历史长度和大盘环境过滤，在 CoinGecko/CoinMarketCap 交叉验证后将非 `DATA_OK` 的买入候选降级为观察。
- 改动：回测重放也接入同一套历史长度和 BTC/ETH 大盘环境过滤，避免回测与实时扫描使用不同买入门槛。
- 影响：当前策略会更保守；弱市或数据交叉验证异常时不会直接给出买入候选，而是保留为关注对象。
- 验证：运行 `python -m compileall main.py src tests`、`python tests\test_trade_state.py`、`python tests\test_replay.py`、`python main.py scan --top 3 --no-obsidian`，均通过；扫描结果显示 `RISK_OFF` 时候选被降级为 `WATCH_ONLY`。
- Git：`Add strategy quality filters`（本条随该提交一并提交）。

### 11:39:08 +08:00 - 增加回测模块基础设施和共享状态机
- 类型：代码 / 配置 / 数据库
- 改动：新增 `[backtest]` 配置和 `BacktestSettings`，扩展 Binance K 线接口支持 `startTime/endTime` 分页参数。
- 改动：新增 `ticker_utils.reconstruct_ticker`、`trade_state.step_trade`、`backtest/history.py`，支持历史 1h ticker 重建、共享交易状态机、K 线缓存和数据质量检查。
- 改动：扩展 SQLite 初始化，加入 `kline_cache`、`backtest_runs`、`backtest_trades`、`backtest_metrics` 表；`TradeCandidate` 增加结构化 `action` 字段。
- 改动：`paper_trader.update_paper_trades` 改为调用共享 `step_trade`；修正扫描器 7 日涨幅为固定 168 根 1h K 线口径。
- 影响：为回测引擎提供无前视 ticker 重建、历史数据缓存和可复用状态机，同时保持现有模拟盘更新路径行为一致。
- 验证：运行 `python -m compileall main.py src tests`、`python tests/test_trade_state.py`，均通过。
- Git：`e383554` - `Add backtest foundations`。

### 11:47:56 +08:00 - 增加回测引擎、指标、报告和 CLI
- 类型：代码 / 报告 / 数据库
- 改动：新增 `backtest/costs.py`、`backtest/replay.py`、`backtest/metrics.py`、`backtest/runner.py`，实现 4h 全局时间轴历史回放、手续费/滑点、组合权益曲线、绩效指标和 Markdown 报告。
- 改动：`main.py` 新增 `backtest` 子命令，支持 `--symbols`、`--start`、`--end`、`--interval`、`--intrabar`、`--allow-data-gaps`、`--no-obsidian`。
- 改动：新增 `tests/test_replay.py`，验证历史 ticker 重建不读取未来数据、未收盘 K 线不会进入决策切片。
- 影响：可以运行 `python main.py backtest --symbols BTCUSDT --start 2024-06-01 --end 2024-09-01 --interval 4h` 生成回测报告并写入 SQLite。
- 验证：运行 `python -m compileall main.py src tests`、`python tests/test_trade_state.py`、`python tests/test_replay.py`，并完成 BTCUSDT 2024-06-01 至 2024-09-01 回测烟测。
- Git：`b05a89d` - `Add backtest engine`。

### 11:48:50 +08:00 - 生成回测模块验收报告
- 类型：报告 / Git
- 改动：运行 BTCUSDT 2024-06-01 至 2024-09-01 的 4h 回测，生成 `reports/2026-06-06/backtest_2024-06-01_2024-09-01_v1.md`。
- 影响：仓库内保留一份可人工复核的回测验收样例，报告包含回测假设、核心指标、benchmark、交易明细和代码 commit hash。
- 验证：运行 `python -m compileall main.py src tests`、`python tests/test_trade_state.py`、`python tests/test_replay.py`、`python main.py backtest --symbols BTCUSDT --start 2024-06-01 --end 2024-09-01 --interval 4h --no-obsidian`，全部通过。
- Git：待本次验收报告提交后回填。

### 12:09:21 +08:00 - 回测报告增加中英文术语对照
- 类型：代码 / 报告
- 改动：在回测报告核心指标、benchmark、交易明细、开放持仓、过期计划和数据质量表中，将英文表头、指标名、状态名改为英文 + 中文对照。
- 改动：新增“术语速查”段，解释 PnL、Gross PnL、Net PnL、R、Drawdown、Profit factor、Sharpe、Sortino、Exposure、Turnover 等术语。
- 影响：阅读回测报告时可以直接理解英文指标含义，降低复盘门槛；不改变回测计算逻辑。
- 验证：运行 `python -m compileall main.py src tests`、`python tests/test_trade_state.py`、`python tests/test_replay.py`、短区间 `python main.py backtest --symbols BTCUSDT --start 2024-06-01 --end 2024-06-15 --interval 4h --no-obsidian`，确认报告显示中英文对照；临时短报告未纳入提交。
- Git：待本次术语对照提交后回填。

## 2026-06-03

### 22:20:37 +08:00 - 增加 doctor 命令和扫描进度输出
- 类型：代码 / 报告 / 文档
- 改动：新增 `src/crypto_trading_system/doctor.py`，支持 `python main.py doctor` 检查 Binance、CoinGecko、CoinMarketCap API Key、SQLite、项目报告目录和 Obsidian 目录。
- 改动：`scan`、`daily`、`verify` 增加实时进度输出，显示加载 Binance 行情、逐个交易对分析、外部数据交叉验证、保存数据库和写报告等步骤。
- 改动：更新 `README.md`，补充 `doctor` 命令和扫描进度说明。
- 影响：运行耗时命令时不再长时间空白，API 或目录问题也可以用 `doctor` 快速定位。
- 验证：运行 `python -m compileall main.py src`、`python main.py doctor`、`python main.py scan --top 1`；验证生成 `market_scan_2026-06-03_v5.md`，进度输出正常。
- Git：随本次 doctor 和进度输出提交一起记录。

### 21:50:22 +08:00 - 增加数据交叉验证模块
- 类型：代码 / 报告 / 数据库 / 文档
- 改动：新增 `src/crypto_trading_system/data_validation.py`，支持 Binance 主源、CoinGecko 自动对照、CoinMarketCap API Key 可选对照。
- 改动：扩展配置、模型、扫描器、单币复核、报告渲染和 SQLite 存储，新增 `DATA_OK`、`DATA_WARNING`、`DATA_ERROR`、`DATA_SKIPPED` 状态。
- 改动：新增 `data_cross_checks` SQLite 表，保存每个 scan_id、symbol、provider 的价格差异、24h 涨跌差异、状态和说明。
- 改动：报告增加“数据交叉验证摘要”和每个候选币的“多数据源对照”表；重大数据错误会把候选降级为“只观察”。
- 改动：修正 `PORTAL` 的 CoinGecko 映射覆盖为 `portal-2`。
- 影响：候选币报告不再只依赖 Binance 单源数据，可以人工复核 CoinGecko / CoinMarketCap 对照状态。
- 验证：运行 `python -m compileall main.py src`、`python main.py scan --top 2` 两次，生成 `market_scan_2026-06-03_v2.md` 和修正映射后的 `market_scan_2026-06-03_v3.md`；运行轻量单币复核脚本确认 ZECUSDT 有 3 条数据检查记录。
- Git：随本次数据交叉验证提交一起记录。

### 21:27:09 +08:00 - 增加工作空间级提交与日志规则
- 类型：文档 / Git
- 改动：新增 `AGENTS.md`，声明本工作空间每次代码改动后都要更新 `dailylog.md` 并创建 Git commit。
- 影响：后续开发任务会固定留下时间戳日志和对应提交，便于回溯每次改动。
- 验证：确认规则文件位于仓库根目录，适用于整个 CryptoTradingSystem 工作空间。
- Git：随本次规则变更提交一起记录。

### 21:23:37 +08:00 - 新建 dailylog 文件
- 类型：文档
- 改动：新增 `dailylog.md`，用于记录每天每次代码或工程文件改动。
- 影响：后续可以从一个固定文件回看每天做了哪些开发动作。
- 验证：确认当前 Git 工作区在创建前为 `main...origin/main` 干净状态。
- Git：本条为日志文件新增记录，不自引用 commit hash。

### 21:22:20 +08:00 - 报告文件名改为每日版本号
- 类型：代码 / 报告 / 文档
- 改动：新增 `src/crypto_trading_system/report_versions.py`，让市场扫描、单币复核、模拟盘报告按 `v1`、`v2`、`v3` 自动递增命名。
- 改动：更新 `src/crypto_trading_system/reports.py` 和 `src/crypto_trading_system/paper_trader.py`，在报告 frontmatter 和正文中写入 `report_version`，同时保留 `scan_id`。
- 改动：将已有报告重命名为可读版本号格式，例如 `market_scan_2026-06-03_v1.md`、`paper_report_2026-06-03_demo_v1.md`。
- 影响：同一天多次运行脚本时，报告文件名更容易人工识别；原始 `scan_id` 仍可用于追溯数据库记录。
- 验证：运行 `python -m compileall main.py src` 和 `python main.py paper report`，确认生成 `paper_report_2026-06-03_demo_v2.md`。
- Git：`dd11fc9` - `Use daily report version filenames`。

### 21:06:18 +08:00 - 上传生成报告到 GitHub
- 类型：报告 / Git
- 改动：取消 `.gitignore` 对 `reports/` 的忽略，将历史 Markdown 报告和 SVG 图表纳入 Git。
- 影响：GitHub 仓库可以查看已生成的市场扫描报告、单币复核报告和模拟盘报告。
- 验证：确认 `data/crypto_trading.db` 仍被 `.gitignore` 忽略，没有上传本地数据库。
- Git：`390e3c3` - `Add generated trading reports`。

### 21:03:08 +08:00 - 初始化 GitHub 工程
- 类型：代码 / 配置 / Git
- 改动：初始化 Git 仓库，提交 CryptoTradingSystem MVP 代码、配置、README 和 `.codex/skills`。
- 改动：配置 `.gitignore`，忽略 Python 缓存、本地数据库、虚拟环境和日志文件。
- 影响：工程代码首次同步到 GitHub 仓库 `Goodyenough/wbj-CryptoTrading`。
- 验证：确认远程 `origin/main` 指向提交 `45b6ed9`。
- Git：`45b6ed9` - `Initial crypto trading system MVP`。

## 2026-07-30

### 00:25:00 +08:00 - 完成 atr_reclaim_0_35 Stage N1 diagnostic retest
- 类型：A/B 实验 / 报告 / 实验日志 / Git
- 改动：运行 `python main.py abtest --experiment atr_reclaim_0_35 --dynamic-universe --symbol-master-file reports\2026-06-09\dynamic_master_full.json --start 2023-07-01 --end 2024-07-01 --no-obsidian`，生成第三窗口 A/B 报告，并新增 `reports/2026-07-30/atr_reclaim_0_35_n1_diagnostic_retest_review_2026-07-30_v1.md`。
- 结果：组合层改善，净收益 22.10% -> 31.55%，PF 1.264 -> 1.376，MDD 21.85% -> 21.08%，Sharpe 0.932 -> 1.238；但机制层失败，same-key direct filter 净贡献为 -1335.62 USDT，错过赢家成本大于避免亏损收益，改善主要来自 variant-only / path-added trades。
- 决策：`atr_reclaim_0_35` 维持 `retest_path_dependent`，不 keep、不部署、不修改 `config/settings.toml`，不继续用同一第三窗口调相邻阈值。
- 验证：A/B 命令完成，baseline run `86861b2dd032`，variant run `0d78a8dc60e3`，`sample_sufficient=true`；机制复核基于 `data/crypto_trading.db` 的 `backtest_trades` 和 4h `kline_cache`。
- Git：本次计划提交 `Complete atr reclaim N1 diagnostic retest`。

### 18:14:04 +08:00 - atr_reclaim candidate-level shadow context logging
- 类型：代码 / 测试 / TODO / 开发计划 / 实验账本 / Git
- 改动：`paper add-from-scan` 在 daily/import 阶段为每个 scan candidate 写入 `paper_shadow_decisions` 候选级 context，固定三条参照线：`reference_baseline`、`atr_reclaim_0_35_shadow`、`research_incumbent`；记录 `scan_id`、`source_rank`、`scanner_action`、`active_positions`、`max_active_positions` 和 `capacity_state`。
- 影响：补齐 prospective shadow observation 的入口阶段样本底座；该记录仅表示候选被同一时点三条线共同观察，不代表 `0.35` 已控制 paper 下单，也不修改 `config/settings.toml`。
- 验证：已运行 `python tests\test_database.py`、`python tests\test_paper_shadow_replay.py`、`python -m compileall main.py src tests`、`python main.py db status`、`python main.py paper shadow-decisions --limit 5`。
- Git：待提交

### 18:57:42 +08:00 - fixed 42-bar paper forward review
- 类型：报告 / TODO / 开发计划 / 实验账本 / Git
- 改动：新增 `reports/2026-07-30/paper_max_holding_42_forward_review_2026-07-30_demo_v1.md`，复核 fixed `max_holding_bars_without_tp1=42` 的当前 paper 前向证据；同步更新 `TODO.md`、`开发计划.md` 和 `EXPERIMENT_LEDGER.md`。
- 结果：当前 3 个超过 `42 x 4h / 168h` 的 terminal pre-TP1 样本最终均 `STOPPED`，但只有 2 个独立 symbol，且 ONDO 样本高度同源。
- 影响：结论为 `defer_keep_review_insufficient_forward_evidence`；继续保留 fixed 42-bar exit 为候选，不修改 `config/settings.toml`。
- 验证：已查询 `paper_4h_dashboard_1840_demo_v1.md`、`python main.py db status`、`python main.py paper db-events --plan-id ...` 和 `data/crypto_trading.db` 快照。
- Git：待提交

### 19:12:00 +08:00 - paper execution state consistency precheck
- 类型：报告 / TODO / 开发计划 / 实验账本 / Git
- 改动：新增 `reports/2026-07-30/paper_execution_state_consistency_precheck_2026-07-30_demo_v1.md`，按 incumbent/challenger 计划 Priority 4 做 paper execution/state consistency 预检查；同步更新 `TODO.md`、`开发计划.md` 和 `EXPERIMENT_LEDGER.md`。
- 结果：paper DB 当前 25 个 plans、534 个 snapshots，未发现 duplicate event groups、events without plan 或 snapshots without plan；5-day daily stability 通过；`paper_shadow_decisions` 仍为空。
- 影响：结论为 `execution_precheck_pass_shadow_reconciliation_waiting_for_samples`；继续等待 prospective shadow rows，不修改 `config/settings.toml`，不启动新 challenger。
- 验证：已运行 `python main.py db status`、`python main.py db stability --days 5`、`python main.py paper shadow-decisions --limit 5`，并执行只读 SQLite linkage checks。
- Git：待提交

### 19:13:00 +08:00 - paper shadow reconciliation MVP
- 类型：代码 / 报告 / 测试 / TODO / 开发计划 / 实验账本 / Git
- 改动：新增 `src/crypto_trading_system/paper_shadow_reconciliation.py` 与 `python main.py paper shadow-reconciliation --no-obsidian`，生成三线 decision-state reconciliation 报告；新增测试覆盖空样本等待状态和完整 terminal opportunity。
- 结果：真实库生成 `reports/2026-07-30/paper_shadow_reconciliation_2026-07-30_demo_v1.md`，当前 verdict=`no_shadow_samples_yet`、decisions=0、opportunities=0。
- 影响：后续 shadow rows 出现后，可以先检查 `reference_baseline` / `atr_reclaim_0_35_shadow` / `research_incumbent` 是否同机会齐全，再进入 direct filtering 或 capacity/path attribution；不修改 `config/settings.toml`，不改变 paper 状态。
- 验证：已运行 `python tests\test_database.py`、`python -m compileall main.py src tests`、`python main.py paper shadow-reconciliation --no-obsidian`；确认 `config/settings.toml` 无 diff。
- Git：待提交

### 19:14:50 +08:00 - auto-generate shadow reconciliation in paper cycles
- 类型：代码 / 报告 / 测试 / TODO / 开发计划 / 实验账本 / Git
- 改动：`daily` 与 `paper cycle` 在 `shadow_maturity_review` 后自动生成 `shadow_reconciliation_report`；`paper_shadow_maturity.py` 与 `paper_shadow_reconciliation.py` 增加 `current_run_id` 口径，避免报告生成时当前 run 尚未退出而误显示 `running`。
- 结果：真实库运行 `python main.py paper cycle --no-obsidian` 成功，run `20260730_111428_76a80af1` 生成 `paper_shadow_maturity_review_2026-07-30_demo_v9.md` 与 `paper_shadow_reconciliation_2026-07-30_demo_v2.md`，二者 latest 4h run 均显示 status=`success`。
- 影响：后续正常 daily/cycle 会自动留下 maturity + reconciliation 两类 shadow 证据；当前 `paper_shadow_decisions` 仍为空，不能解释 `0.35` 有效性，不修改 `config/settings.toml`。
- 验证：已运行 `python tests\test_database.py`、`python tests\test_paper_shadow_replay.py`、`python -m compileall main.py src tests`、`python main.py paper cycle --no-obsidian`、`python main.py paper shadow-decisions --limit 5`、`python main.py db status`。
- Git：待提交

### 19:19:11 +08:00 - shadow reconciliation sample gate
- 类型：代码 / 报告 / 测试 / TODO / 开发计划 / 实验账本 / Git
- 改动：`paper_shadow_reconciliation.py` 增加 pre-attribution sample gate，默认要求 10 个 complete opportunities、5 个 mature terminal opportunities、3 个 independent symbols，且 `controls_paper rows=0`、`incomplete opportunities=0`；CLI 新增对应 `--min-*` 参数。
- 结果：真实库生成 `reports/2026-07-30/paper_shadow_reconciliation_2026-07-30_demo_v3.md`，当前仍为 `no_shadow_samples_yet`，gate current values 均为 0。
- 影响：防止少数早期 terminal 样本触发过早归因；通过该 gate 也只允许开始 attribution，不代表 `0.35` keep 或 paper deployment。
- 验证：已运行 `python tests\test_database.py`、`python -m compileall main.py src tests`、`python main.py paper shadow-reconciliation --no-obsidian`；确认 `config/settings.toml` 无 diff。
- Git：待提交

### 19:24:39 +08:00 - freeze abandoned 2023-2024 repair tasks
- 类型：TODO / 开发计划 / 实验账本 / Git
- 改动：在 `TODO.md` 末尾新增取消/冻结登记，明确停止 2023-07-01 -> 2024-07-01 第三窗口 historical membership 修复、127 个 standard-like missing symbols 的 source-backed mapping、corrected N0/N1 和 N2/N3/N4 historical master 扩展。
- 结果：旧窗口产物保留为 diagnostic evidence，但不得用于 keep/reject/deploy `atr_reclaim_0_35`。
- 影响：当前主线继续锁定为 prospective shadow observation；等待正常 daily/import 或 entry-zone 4h update 产生 `paper_shadow_decisions`，不手动制造样本，不运行新的近端历史 `0.35` A/B。
- 验证：已检查 `python main.py paper shadow-decisions --limit 5` 仍为空，`python main.py db status` 正常。
- Git：待提交

### 19:27:49 +08:00 - atr_reclaim prospective shadow runbook
- 类型：文档 / TODO / 开发计划 / 实验账本 / Git
- 改动：新增 `2026-07-30-atr-reclaim-prospective-shadow-runbook.md`，固化 prospective shadow observation 的日常检查命令、maturity/reconciliation 分支、pre-attribution gate 和部署禁区。
- 结果：runbook 覆盖 no shadow rows、candidate-only、plan-linked immature、missing lines、`controls_paper=1`、sample gate 未达标和 attribution-ready 七种分支。
- 影响：后续正常 daily/cycle 后有明确执行入口；即使 reconciliation ready，也只允许只读 attribution review，不授权 `0.35` paper deployment 或 `settings.toml` 修改。
- 验证：文档复核；确认当前 `paper_shadow_decisions=[]`。
- Git：待提交
### 19:32:00 +08:00 - atr_reclaim 全局执行计划
- 类型：文档 / TODO / 开发计划 / Git
- 改动：新增 `reports/2026-07-30/atr_reclaim_global_execution_plan_2026-07-30_v1.md`，统一记录当前背景、困难、正式决策、三线/四线对照框架、prospective shadow observation 和后续 stage。
- 结果：计划明确 `atr_reclaim_0_35` 作为 `provisional_research_incumbent`，同时保留独立 `atr_reclaim_0_35_shadow` 与 `reference_baseline` 对比；后续 `new_challenger` 只与 `research_incumbent` 做增量比较，但不能替代对 `0.35` 自身的长期校准。
- 影响：不修改 `config/settings.toml`，不运行新的近端历史 `0.35` A/B，不授权 paper deployment；下一步仍等待正常 daily/import 或 entry-zone 4h update 产生 `paper_shadow_decisions`。
- 验证：文档复核；确认本次为计划和项目文档更新，无策略配置变更。
- Git：待提交。

### 19:36:34 +08:00 - prospective shadow runbook 检查
- 类型：报告 / TODO / 开发计划 / Git
- 改动：按 `2026-07-30-atr-reclaim-prospective-shadow-runbook.md` 执行只读检查，运行 `paper shadow-decisions`、`paper shadow-maturity --no-obsidian`、`paper shadow-reconciliation --no-obsidian` 和 `db status`。
- 结果：`paper_shadow_decisions=[]`；新增报告 `reports/2026-07-30/paper_shadow_maturity_review_2026-07-30_demo_v10.md` 与 `reports/2026-07-30/paper_shadow_reconciliation_2026-07-30_demo_v4.md`，二者 verdict 均为 `no_shadow_samples_yet`。
- 影响：当前不能做 direct filtering / capacity-path attribution，不能把 `0.35` 升级为 paper deployment；继续等待正常 daily/import 或 `ONDOUSDT` WATCHING plan 触发 entry-zone 4h decision。
- 验证：`python main.py db status` 通过，最新 4h run `20260730_111428_76a80af1` 为 success，`config/settings.toml` 无改动。
- Git：待提交。

### 19:43:08 +08:00 - 4h 任务失败可观测性增强
- 类型：脚本 / 报告 / TODO / 开发计划 / Git
- 改动：复核 Windows 计划任务 `CryptoTrading_4H_PaperUpdate`，发现 16:10 自动运行 `LastTaskResult=1` 且日志只有 start；手动运行同一 `scripts/paper_4h_update.bat` 成功后，增强 `scripts/run_logged_paper_task.ps1`，新增 PowerShell 异常 `trap` 和 Python 路径检查。
- 结果：手动验证 run `20260730_114150_57deaf93` 成功，生成 `paper_4h_update_1941_demo_v1.md`、`paper_4h_dashboard_1941_demo_v1.md`、`paper_shadow_maturity_review_2026-07-30_demo_v11.md` 与 `paper_shadow_reconciliation_2026-07-30_demo_v5.md`；shadow verdict 仍为 `no_shadow_samples_yet`。
- 影响：后续若计划任务再次在 PowerShell 层失败，会写入明确异常原因；不修改 `config/settings.toml`，不改变 paper 下单或策略逻辑。
- 验证：PowerShell parser 检查 `scripts/run_logged_paper_task.ps1` 返回 `parse_ok`；`python main.py paper shadow-decisions --limit 5` 返回 `[]`；`config/settings.toml` 无 diff。
- Git：待提交。

## 2026-07-31

### 11:35:59 +08:00 - prospective shadow overnight 检查
- 类型：报告 / TODO / 开发计划 / 实验账本 / Git
- 改动：复核 2026-07-30 20:05 daily 与 2026-07-31 00:10/04:10/08:10 4h 自动任务产物，检查 `paper_shadow_decisions`、maturity v3 与 reconciliation v3。
- 结果：`paper_shadow_decisions` 已有 15 行候选级记录，覆盖 5 个 scan candidates 与 `reference_baseline`、`atr_reclaim_0_35_shadow`、`research_incumbent` 三条线；`paper_shadow_maturity_review_2026-07-31_demo_v3.md` verdict=`candidate_context_only`，`paper_shadow_reconciliation_2026-07-31_demo_v3.md` verdict=`reconciliation_waiting_for_terminal_outcomes`。
- 影响：三线候选级 logging 链路已开始积累且结构完整，但还没有 plan-linked decision rows 或 mature terminal opportunities；不能做 direct filtering / capacity-path attribution，不能升级 `0.35`。
- 验证：`python main.py db status` 通过，最新 4h run `20260731_001002_b39e3bc4` success；`CryptoTrading_DailyPaperUpdate` 与 `CryptoTrading_4H_PaperUpdate` 最近运行结果均为 0；`config/settings.toml` 无改动。
- Git：待提交。
### 2026-10-09 23:26:31 +08:00 - 三项执行任务收口（待用户复核）
- 类型：代码 / 报告 / 测试 / TODO / 开发计划 / Taskboard / Git
- 改动：`scanner.py` 固化单次 `signal_as_of_ms` 与已闭合 K 线 60 秒缓冲；修复 `UNKNOWN` regime 放行 `BUY_CANDIDATE` 的回退冲突；`paper_shadow_forward.py` 将 scanner/regime 与信号配置纳入 policy fingerprint；新增执行契约和 daily/4h 覆盖审计报告；同步更新 `TODO.md`、`开发计划.md`。
- 结果：`UNKNOWN` 阻止所有新买入（含 core/large-cap），`NEUTRAL` 与关闭过滤器行为保持；调度器 daily/4h 最近运行成功，但 2 条 stale `running`、逐计划 API skip 和 0 个 paired closed trade 使连续覆盖仍为 `partial_pass / insufficient_continuous_coverage`。三项 Taskboard issue 已写验证评论并移到 `in_review`，未标 `done`。
- 验证：`python -m pytest tests/test_scanner_regime.py tests/test_paper_shadow_forward.py -q`（13 passed）；扩展审计套件 35 passed、1 个既有 `research_tools.py` fixture 缺失失败（`min_bars`），未由本次改动引入；未修改生产参数或业务库历史状态。
- 报告：`reports/2026-10-09/execution_contract_v1.md`、`reports/2026-10-09/auto_run_coverage_2026-10-09_v1.md`。
- Taskboard：`CRYPTOTRADIN-13`、`CRYPTOTRADIN-14`、`CRYPTOTRADIN-12` -> `in_review`。
- Git：实现与文档已提交 `83f855d`；本次日志修订随后单独提交并 push。

### 2026-10-10 08:56:30 +08:00 - 用户验收三项任务
- 改动：按用户“3条都确认通过”，将 Taskboard CRYPTOTRADIN-13/14/12 改为 done，附验收评论；同步 TODO、仓库与 Obsidian 开发计划。
- 原因：记录用户对执行契约、UNKNOWN 修复和自动运行审计交付的验收；连续观察与遗留项保持待办，原审计结论不变。
- 验证：taskctl 返回三项 status=done、version=5；文档 diff 检查。仅更新任务和文档，不重跑策略测试；按仓库约定随提交归档 reports/ 下自然运行报告，未重新评估报告结论。
- Git：本次提交 `docs: record acceptance of three execution tasks`；相关实现提交 `83f855d`。

### 2026-10-10 09:02:51 +08:00 - 全部待认领任务退回待立项
- 改动与原因：按用户明确要求，通过 taskctl 将全部 93 条 todo 移至 backlog；同步 TODO、仓库/Obsidian 开发计划及任务清单报告。
- 验证：逐条读取当前版本后移动成功；最终查询非归档 todo=0。仅队列与文档调整，无代码变更，不运行策略测试。
- Git：本次提交 `docs: move all unclaimed tasks to backlog`，包含 reports/；保留原有脚本未提交改动。

### 2026-10-10 09:54:41 +08:00 - Claude 第一轮意见归纳与第二轮追问
- 改动：读取 `claude-discussions/2026-10-10-0947-baseline-loss-attribution-next-step.md` 中 Claude 的第一轮评审；将“基线盈亏归因”收敛为可证伪的三阶段闸门（可复现性、样本清点、归因），并发起第二轮最小执行规格追问。
- 原因：避免把基线归因做成无法推动决策的长报告；先区分策略无优势与执行/数据测量失真，再决定是否进入成本栈和亏损机制分析。
- 验证：讨论文件状态已更新为 `WAITING_CLAUDE`、`round=2`；未修改代码、生产配置或策略参数；保留现有未提交脚本改动。
- Git：待提交。

### 2026-10-10 10:02:27 +08:00 - Claude 第二轮意见收口
- 改动：读取 Claude 第二轮回复，将讨论结论收口为 `decision=keep`、`status=DONE`：保留基线盈亏归因方向，但先执行确定性重跑、新旧口径 diff、clean 样本清点，并并行诊断 `paired_closed_trades=0`；只有闸门通过后才做成本栈和机制分层。
- 原因：第二轮已给出最小字段、报告结构、排序和停止条件，继续讨论的边际价值低；固定交易数阈值暂不预设，待取得真实 clean 样本量后判断是否能支持第二窗口。
- 验证：未修改代码、生产配置或策略参数；保留现有未提交脚本改动。
- Git：待提交。

### 2026-10-10 11:36:19 +08:00 - 建立三道 baseline 归因闸门并启动闸门 1
- 类型：Taskboard / TODO / 开发计划 / 只读固定历史诊断 / 报告 / Git。
- 改动：创建 `CRYPTOTRADIN-122/123/124` 三项 Taskboard `todo`，设置 123 blocked_by 122、124 blocked_by 123；按用户要求将 122 启动为 `in_progress`。同步 `TODO.md`、`开发计划.md`，新增 `reports/2026-10-10/baseline_attribution_gate_1_2026-10-10_v1.md`。
- 研究问题：相同修复后口径、代码、配置和数据输入是否产生完全相同的交易/P&L；旧新口径变化是否已足够清楚，可安全进入 clean 样本 census。
- 执行：复用 `scripts/review_atr_fixed_history.py`，将 A/B 两次输出隔离到 `reports/2026-10-09/atr_fixed_history_gate1_run_a/` 与 `..._run_b/`；只读 SQLite/本地缓存，禁止网络补数，未改生产配置。
- 结果：两个窗口×两种时序×两条规则共 8 个分支，剥离运行身份字段与运行时间戳后的 canonical checksum 全部一致；两个窗口 input digest 一致。修复后 `confirmation_close` baseline 复现为早窗 80 平仓、+4.7199%、PF 1.1198，近窗 51 平仓、-1.5074%、PF 0.9515。
- 限制与裁决：旧存档到当前 repaired legacy 的变化幅度已量出，但近窗有 3 old-only、4 new-only 平仓，scanner 演化与 stop/EMA 修复尚未完全拆分；裁决 `determinism_pass_scope_diff_partial`，闸门 1 保持进行中，不放行闸门 2。独立 shadow 两个 epoch 均 `opportunities=0`，当前零配对首先是上游机会真空。
- 验证：运行脚本 A/B 均 `COMPLETE`；A/B canonical checksum 8/8 PASS，输入文件 SHA256 2/2 PASS；未修改业务代码，未运行策略参数实验。保留用户原有 `scripts/run_logged_paper_task.ps1` 未提交改动及本地 `data/` 状态。
- Git：待提交。

### 2026-10-10 11:38:35 +08:00 - 闸门 1 阶段提交 push 失败
- 提交：`d2b1b67 research: start baseline attribution gate one`，包含 Taskboard 对应文档、A/B 固定历史原始产物与闸门 1 报告；未包含 `data/` 或用户原有 `scripts/run_logged_paper_task.ps1` 改动。
- Push：执行 `git push origin HEAD` 失败：`schannel: failed to receive handshake, SSL/TLS connection failed`。本地提交完整保留，待网络/TLS 恢复后重试。
- 重试：补记失败原因的提交 `9176fb8` 后再次执行 `git push origin HEAD` 成功，`d2b1b67` 与 `9176fb8` 均已推送至 `origin/main`。

### 2026-10-10 21:53:44 +08:00 - point-in-time 历史币池进入待立项
- 类型：Taskboard / TODO / 数据基础设施任务定义。
- 改动：复用并扩展已有 `CRYPTOTRADIN-89`，更名为“数据基础设施：建设 point-in-time 历史币池并正式重跑闸门 1/2/3”，保持 `backlog`（待立项），优先级调整为 high，补充 symbol lifecycle、历史退市币 OHLCV、按时点查询、确定性/覆盖测试、验收及停止条件；增加其 `blocks CRYPTOTRADIN-124` 关系并同步 `TODO.md`。
- 原因：闸门 2 的 134/134 笔交易均继承 current-master 幸存者偏差，strict clean N=0；需要把历史币池作为独立数据基础设施项目，验收后再正式重跑三道闸门。
- 验证：`taskctl issue get CRYPTOTRADIN-89` 返回 `status=backlog`、`priority=high` 且 blocks 包含 `CRYPTOTRADIN-124`；`git diff --check` 通过。仅调整任务定义和项目文档，未启动实施、未运行参数实验、未修改生产配置；按仓库约定随提交一并归档 `reports/` 下已有自然运行产物，不重新评估其结论。
- Git：任务定义与 `reports/` 归档提交 `79f7361`（`docs: scope point-in-time universe project`）；本条提交号回填随后单独提交并 push。

### 2026-10-10 22:05:01 +08:00 - 完成当前存续币条件闸门 3-C
- 类型：只读回测归因 / Taskboard / 报告 / TODO / Obsidian 开发计划与实验日志 / Git。
- 改动：按用户明确授权创建并执行 `CRYPTOTRADIN-125`，与正式 `CRYPTOTRADIN-124` 分离；新增 Gate 3-C 成本栈报告、机器可读 summary 和 CSV。冻结 Binance Spot USDT、4h `confirmation_close`、current-survivor master、费用/滑点及最多 5 仓；容量只分层，不伪造因果扣减。
- 结果：非容量竞逐组早窗 raw/net `+33.42/-134.63` USDT，近窗 `-125.90/-248.92` USDT；两窗合计 raw `-92.48`、成本 `291.06`、net `-383.54`。30 笔容量竞逐闭合样本 net `+800.81`，使全体 131 笔 net `+417.27`，说明全体结果高度依赖容量路径。regime 跨窗翻转，MAE/MFE 不可用，裁决 `B_conditional_no_robust_gross_edge / retest`；不形成参数实验卡片，不改生产配置。
- 验证：summary JSON 可解析；成本栈 CSV 6 行、all-closed N 合计 131；逐笔 `gross_pnl - entry_fee - exit_fee = net_pnl` 最大残差 `5.68e-14`；execution-clean 与 capacity net 分别回对 `-383.542361 / +800.807759`；三份输入 SHA256 与 Gate 2 冻结值一致；`git diff --check` 通过。
- 报告：`reports/2026-10-10/baseline_attribution_gate_3c_2026-10-10_v1.md`、`baseline_gate_3c_summary_2026-10-10_v1.json`、`baseline_gate_3c_cost_stack_2026-10-10_v1.csv`。
- Git：研究报告与任务状态提交 `0d73fa9`（`research: complete conditional baseline gate three`）；本条提交号回填随后单独提交并 push。

### 2026-10-10 22:13:09 +08:00 - 汇总闸门 1、2、3-C 长期结论
- 类型：研究文档 / TODO 索引 / Git。
- 改动：新增 `reports/2026-10-10/baseline_attribution_gates_1_2_3c_synthesis_2026-10-10_v1.md`，按“测量可信度 → clean 证据可推广性 → 当前存续币条件结果”串联三道闸门，并在 `TODO.md` 闸门区增加长期入口。
- 原因：避免后续把“闸门 1 可复现”“闸门 2 证据不足”和“闸门 3-C 条件性无稳健毛优势”混为同一个策略结论，也避免原始报告分散后难以定位。
- 验证：逐项回读三份主报告与闸门 1 逐笔差异报告；综合文档不新增指标或实验判断，关键 N、P&L、PF、污染数量和任务状态均与原报告一致；初版提交后清理 Markdown 行尾空格，最终 `git diff --check` 通过。
- Git：综合文档初版提交 `81e254a`（`docs: summarize baseline attribution gates`）；格式修复与本条提交号回填随后单独提交并 push。

### 2026-10-10 23:21:00 +08:00 - 发起 Claude 讨论：近窗未知亏损路径
- 类型：研究讨论文件 / 只读诊断延伸 / Git。
- 改动：新增 `claude-discussions/2026-10-10-2321-near-window-unknown-losses.md`，将近窗非容量 17 笔 unknown 亏损拆为“第三类慢性无优势、4h 退出 bar 测量歧义、regime/币种/尾部混合”三个待证假设，要求 Claude 给出独立排序、最小可证伪诊断和支持/否定/证据不足标准。
- 原因：当前二分归因无法解释近窗多数亏损；在继续 ATR 或止损参数实验前，先提高路径可辨识性并冻结解释边界。
- 验证：未修改代码、生产配置或策略参数；讨论文件状态为 `WAITING_CLAUDE`，已准备一次性文件化讨论启动指令；保留用户原有 `scripts/run_logged_paper_task.ps1` 未提交改动。
- Git：待提交。

### 2026-10-10 23:35:00 +08:00 - Claude Round 1 归纳并发起 Round 2 追问
- 类型：研究讨论文件 / 只读语义核对 / Git。
- 结果：Claude 建议优先重建止损后的前向恢复路径，并将测量层与机制层分开；核对当前 replay 的 `stop_first` 语义后发现，`STOPPED` 不定义性地意味着未触及 TP1，同一 4h bar 可同时触发 stop 与 TP1，而最终状态仍为 `STOPPED`。已将该纠正写入讨论文件。
- 改动：讨论文件进入 `round: 2`、`status: WAITING_CLAUDE`，追问退出后恢复率的起始 bar、R 标准、样本分母、固定 horizon 注册方式，以及恢复率是否只能作为“止损可能过早”的必要但不充分证据。
- 约束：未修改代码、生产配置或策略参数；容量竞逐继续单列；保留用户原有 `scripts/run_logged_paper_task.ps1` 未提交改动。
- Git：待提交。

### 2026-10-10 23:50:00 +08:00 - Claude Round 2 收口：转向退出后恢复诊断
- 类型：研究讨论收口 / 下一步诊断定义 / Git。
- 结论：Claude 接受 `stop_first` 语义纠正；`STOPPED` 不等于从未触及 TP1，4h 退出 bar 的顺序歧义同时影响 MFE、MAE 和目标触及判断。H1 慢性无优势降为中等偏弱候选，H3 混合桶不再可忽略。
- 决定：`retest`。下一步只做固定口径的退出后前向恢复诊断：严格从 `exit_bar+1` 开始，使用原始入场风险 R，预注册 `K={20,40,80}`，主统计全部非容量 `STOPPED`、单列 17 笔 unknown、容量竞逐单列；非容量 `CLOSED` 仅作描述性锚点。
- 约束：恢复率高只能支持“止损可能过早”的必要条件，不能直接证明退出实验有效；跨窗口不一致、K 敏感、beta/幸存者偏差无法排除时仍判证据不足；不修改生产策略或参数。
- 验证：讨论文件已写入 Round 2 GPT 收口并设为 `status: DONE`、`decision: retest`；未修改代码、配置或实验结果文件，保留用户原有 `scripts/run_logged_paper_task.ps1` 未提交改动。
- Git：待提交。

### 2026-10-13 23:55:00 +08:00 - 冻结D6 vs C20协议并启动任务
- 类型：Taskboard / 研究协议 / TODO / 开发计划 / Claude讨论收口 / Git。
- 改动：按用户授权创建`CRYPTOTRADIN-126`并由`todo`认领为`in_progress`；将三轮讨论设为`DONE / retest`；新增`reports/2026-10-13/breakout_d6_protocol_v1.md`，冻结同构D6/C20、尝试预算=1、三层回放、路径质量、事件密度和裁决标准；同步`TODO.md`与`开发计划.md`。
- 原因：先回答“约24小时局部新高是否比80小时新高更能筛选好交易”，避免直接把收缩、放量、防追高和更早突破捆成不可归因的参数包。
- 验证：Taskboard返回`CRYPTOTRADIN-126 status=in_progress version=2`；协议明确事实/观察/假设/决定、支持/否定/证据不足、已烧窗口与current-survivor边界；尚未运行实验，生产配置未修改，用户原有`scripts/run_logged_paper_task.ps1`改动未触碰。
- Git：本次提交 `research: freeze D6 breakout experiment`。

### 2026-10-14 00:03:00 +08:00 - 完成D6 vs C20开发诊断
- 类型：隔离研究代码 / 测试 / 回测报告 / 实验账本 / TODO / 开发计划 / 系统文档 / Taskboard / Git。
- 改动：将研究回放器泛化为同构`D6/C20` feature key，新增`research_breakout_d6.py`和合成测试；复用冻结输入完成两个窗口、3成本、2种同根顺序、3层回放，生成逐笔、路径质量、事件密度、分层、集中度与14日区块结果；同步`TODO.md`、`开发计划.md`、`SYSTEM_OVERVIEW.md`、`EXPERIMENT_LEDGER.md`和Obsidian实验日志。
- 结果：D6全事件净期望早/近`-0.3802%/-0.5064%`，相对C20`-0.0820/+0.1932`百分点，差值95%区间均跨零；早窗路径更差、近窗路径混合，预注册裁决`retest / insufficient / no_automatic_next_experiment`。生产配置未修改。
- 验证：相关回归62项通过；两窗主路径完整覆盖1,636条D6和1,107条C20事件；C20跨分支15,389条记录与既有cash-fix逐笔逐金额一致；协议/源码SHA256运行前后稳定；`git diff --check`待提交前复核。用户原有`scripts/run_logged_paper_task.ps1`改动未触碰。
- Git：本次提交 `research: evaluate D6 breakout entry`。

### 2026-10-14 00:14:19 +08:00 - 登记B入场 reclaim-strength 诊断待办
- 类型：Taskboard / TODO / Git。
- 改动：创建 `CRYPTOTRADIN-127`“B入场 reclaim-strength 连续关系诊断”，保持 `todo`、`priority=medium`，并同步 `TODO.md`。任务定义明确系统目标、单一问题、路线位置、事实/观察/假设/决定，以及支持、否定、证据不足标准。
- 原因：B 入场两个已烧窗口的 raw price contribution 均为正但净收益仍为负，需要先判断实时 reclaim 强度与收益、路径是否存在稳定连续关系，再决定是否值得提出阈值实验。
- 边界：用户明确要求仅加入 todo、不要开启；未认领任务，未编写实验协议、未运行诊断或回测、未选择阈值、未使用 2026-06 之后未用数据、未修改交易规则或生产配置。
- 验证：重复项检索无匹配；`taskctl issue create` 返回 `CRYPTOTRADIN-127 status=todo version=1`。按仓库约定随提交归档 `reports/2026-10-14/` 已有自然调度产物，不重新评估其结论；用户原有 `scripts/run_logged_paper_task.ps1` 改动未触碰。
- Git：本次提交 `docs: queue B reclaim strength diagnostic`。

### 2026-10-14 00:34:02 +08:00 - 完成Baseline退出后1R恢复率诊断
- 类型：Taskboard / 隔离研究代码 / 测试 / 条件历史诊断 / 报告 / TODO / 开发计划 / 系统文档 / 实验账本 / Obsidian实验日志 / Git。
- 改动：按用户授权创建并执行 `CRYPTOTRADIN-128`；先冻结 `baseline_post_exit_recovery_protocol_v1.md`，再新增只读诊断器 `scripts/diagnose_baseline_post_exit_recovery.py` 与5项合成测试。对冻结 baseline `STOPPED` 从 `exit_bar+1` 重建K20/K40/K80恢复路径，同币下一次入场和窗口末端按右删失处理；同步 `TODO.md`、`开发计划.md`、`SYSTEM_OVERVIEW.md`、`EXPERIMENT_LEDGER.md` 与 Obsidian开发计划/实验日志。
- 结果：87笔非容量止损的K40恢复率早窗`20/52=38.46%`（Wilson 95% `[26.47%,52.04%]`）、近窗`6/29=20.69%`（`[9.85%,38.39%]`）；早窗处于预设灰区、近窗处于低恢复区。近窗17笔unknown为K20`0/17`、K40`0/16`、K80`1/16=6.25%`。市场顺风提高恢复率，逐symbol/week剔除不改变近窗低恢复。
- 裁决：`insufficient_or_window_inconsistent`。不把老baseline全部亏损统一归为退出过早或慢性无跟随；近窗unknown的低恢复条件性反对“主要因为止损过早”。不授予退出参数实验资格，不修改生产配置，不自动启动`CRYPTOTRADIN-127`。Taskboard已移至`in_review`等待用户验收。
- 验证：新增测试`5 passed`；全套测试`236 passed, 5 failed`，失败位于既有`test_database.py`/`test_signal_fill_timing_audit.py`契约及用户未提交`scripts/run_logged_paper_task.ps1`状态，不涉及本诊断。110行逐笔CSV与11,991条查询K线摘要双跑SHA256一致；独立检查确认所有首根均为`exit+4h`、最后一根严格早于cutoff和窗口结束，违规0；早/近最大读取分别为`2025-05-31T20:00Z`/`2026-05-31T20:00Z`。用户原有脚本改动未触碰。
- 报告：`reports/2026-10-14/baseline_post_exit_recovery_v1/report.md`、`summary.json`、`trades.csv`。
- Git：本次提交 `research: diagnose baseline post-exit recovery`。

### 2026-10-14 08:58:42 +08:00 - 登记下一代入场三项研究问题
- 类型：Taskboard / TODO / Git。
- 改动：创建 `CRYPTOTRADIN-129`“实时动能启动与延续信号诊断”、`CRYPTOTRADIN-130`“入场类型毛优势与成本覆盖诊断”、`CRYPTOTRADIN-131`“市场状态与信号延续关系诊断”，全部保持 `todo`、`priority=medium`，并同步 `TODO.md`。每项任务均写明系统目标、单一问题、路线位置、事实/观察/假设以及支持、否定和证据不足标准。
- 边界：用户明确要求仅加入 todo、不要开启；三项均未认领、未运行诊断或回测、未编写实验协议、未修改交易规则或生产配置。`CRYPTOTRADIN-127` 继续作为 B 入场 `reclaim_strength` 的窄前置诊断，不自动启动。
- 验证：Taskboard 创建结果分别返回 `CRYPTOTRADIN-129/130/131 status=todo version=1`；重复项检索仅发现范围更窄的 `CRYPTOTRADIN-127`，已在任务定义中划清边界。当前研究阶段和优先级未改变，不更新开发计划或实验日志；用户原有 `scripts/run_logged_paper_task.ps1` 改动未触碰。
- Git：本次提交 `docs: queue next-generation entry research`。

### 2026-10-14 09:21:05 +08:00 - 登记固定5%/3%出口波动适配诊断
- 类型：Taskboard / TODO / 研究定义 / Git。
- 改动：创建 `CRYPTOTRADIN-132`“固定5%/3%短周期出口的波动适配诊断”，保持 `todo`、`priority=medium`，并同步 `TODO.md`。任务冻结 B all-events、Binance Spot USDT current-survivor、4h、两个既有窗口、next-open、`+5%/-3%/48h`、taker主成本和 `stop-first` 主口径；定义 `NATR20 = ATR20 / confirmation_close` 为唯一解释变量，C20/D6只作分开描述性复核。
- 研究标准：支持需早窗识别的同一适配关系原样用于近窗后，两窗扣费后胜率均提高至少5个百分点、净期望不下降、至少近窗转正、交易保留率均不少于30%，且成本、同根顺序与symbol/week/regime稳健性不反转；胜率提高但净期望或尾部风险恶化时否定，单窗成立、切点敏感或样本集中时判证据不足。
- 边界：只登记任务，未认领、未运行诊断或回测、未编写实验协议、未选择 NATR 阈值、未改为 ATR 自适应止盈止损、未修改交易规则或生产配置。既有两个窗口已烧且有 current-survivor 限制，结果最多授予后续过滤实验资格，不能直接升级生产。
- 验证：查重仅发现动态止损、旧 `ATR 0.35` 和高波动惩罚等不同问题；Taskboard 返回 `CRYPTOTRADIN-132 status=todo version=1`。现有 `short_horizon_core.py`、`research_breakout_d6.py` 已具备同构出口、NATR20、同根顺序、路径质量和14日区块bootstrap，可复用实现。当前阶段和优先级未改变，不更新开发计划或实验日志；用户原有 `scripts/run_logged_paper_task.ps1` 改动未触碰。
- Git：本次提交 `docs: queue fixed-exit volatility fit diagnostic`。

### 2026-10-14 15:07:29 +08:00 - 启动固定5%/3%出口波动适配诊断
- 类型：Taskboard / 研究协议 / TODO / 开发计划 / Git。
- 改动：按用户授权将 `CRYPTOTRADIN-132` 从 `todo` 移至 `in_progress`；新增 `reports/2026-10-14/fixed_exit_volatility_fit_protocol_v1.md`，冻结 B all-events、两个既有窗口、NATR20 因果计算、早窗三分位与五个有限连续选择器、近窗原样应用、成本/同根顺序/区块/集中度裁决；同步 `TODO.md` 与 `开发计划.md`。
- 边界：保持 `+5%/-3%/48h`、next-open、成本和生产配置不变；不运行 ATR 自适应出口，不把 C20/D6 与 B 混池，不自动启动其它研究任务。两个窗口已烧且币池为 current-survivor，通过也只授予后续固定过滤实验资格。
- 验证：Taskboard 返回 `CRYPTOTRADIN-132 status=in_progress version=2` 并写入启动评论；协议已在运行前冻结。按仓库约定本次提交包含 `reports/` 下自然调度产物，不重新评估其结论；用户原有 `scripts/run_logged_paper_task.ps1` 改动未触碰。
- Git：本次提交 `research: start fixed-exit volatility fit diagnostic`。

### 2026-10-15 17:04:27 +08:00 - 完成 Claude 讨论：实时动能延续的可检验研究设计
- 类型：研究讨论文档 / 研究方法审计 / Git。
- 改动：新增 `claude-discussions/2026-10-15-1642-realtime-momentum-continuation.md`，围绕 RT1 1,860 笔固定候选，完成三轮 Claude 与 GPT 文件化讨论；定义机制层、路径层、经济层标签，并收敛出“先标签审计、后单特征因果诊断、再新数据验证”的研究路线。
- 结论：`retest`。当前唯一建议是经项目 owner 另行批准后执行只读 Phase 0 标签审计；它只拆解未保持候选的价格回落与 eligibility 变化及其路径/经济后果，不改候选、阈值、4h确认、退出或生产配置。若未来获批 Phase 1，仅预注册 `normalized_close_position`，结果差不自动改试 `reclaim_strength_atr`；完整 cutoff 规则仍须单独前向验证。
- 方法校正：不采纳讨论中没有业务或功效依据的占比/收益硬门槛；使用固定统计对象、时间区块 bootstrap、完整五分位梯度和集中度稳健性，避免在已烧窗口继续挑参数。`TP_first / SL_first / neither` 与同K stop-first 语义已明确。
- 验证：讨论文档状态已为 `DONE`、`round: 3`、`decision: retest`；未运行回测、未创建或开启 Taskboard 任务、未改代码/配置/生产策略。保留用户原有 `scripts/run_logged_paper_task.ps1` 未提交改动。
- Git：讨论记录及本次已有 `reports/2026-10-15/` 调度产物已提交为 `feeba4b`（`docs: discuss real-time continuation research`）；本条提交号回填随后单独提交并 push。


## 2026-12-03 23:33 +08:00 - 旧方向收尾封存

- 变更：归档既有报告与讨论，补齐最后一次已运行回测的结论索引；更新TODO、开发计划、系统状态与实验账本；建立封存入口及SHA256备份清单。
- 原因：用户明确要求新方向前完成旧成果归档，避免分支、笔记和数据分散导致断档。
- 验证：SQLite在线备份完整性检查ok；766项数据/日志/笔记文件哈希清单；主目录遗留脚本PowerShell parser通过，相关pytest 2 passed，daily/paper cycle帮助均识别--no-obsidian。本次保留并提交已有两处--no-obsidian行为，不新增交易逻辑或参数；未运行回测/发送通知。
- Git：本条与封存文件随本分支 `chore: archive prior research before new direction` 提交；实际提交号及远端结果见随后交付记录。数据库与本地状态不入Git。


## 2026-12-03 23:34 +08:00 - 封存交付确认

- Git：封存提交 `67267af1f2d768822bbaafb74dbc738daabf33b7` 已成功推送对应origin分支；本条为提交号回填，以 `docs: record research archive delivery` 提交并推送。
- 验证：备份766个文件逐一重算SHA256全部一致；研究目录为sparse-checkout，使用git add --sparse保留原文历史后归档。主分支原讨论记录的14处历史行尾空格保留，忽略行尾空格后的diff检查通过；研究分支diff检查通过。无新回测，未改生产策略配置。


## 2026-12-03 23:38 +08:00 - 新建日内顺势交易对象研究设计

- 变更：按用户六步方案建立研究草案并更新TODO、路线图与开发计划；新分支codex/intraday-universe-research-design。
- 原因：先确定适合交易的少量币种，避免无定义的波段计数、事后最大空间和评分调参再次扩大研究复杂度。
- 验证：核对旧封存协议、用户明确保留数据边界；只查官方文档，未请求近期行情、未取数/回测、未改生产；草案明确事实/观察/假设/决定及支持/否定/不足标准，链接/差异检查提交前执行。
- Git：本条随 `docs: design intraday trend trading universe research` 提交并推送；实际Git编号以该提交为准，无代码变更无需运行测试套件。


## 2026-12-03 23:42 +08:00 - 制作日内顺势选币开发计划

- 变更：新增《日内顺势选币开发计划.md》，更新TODO、项目开发计划、研究路线图与Obsidian开发计划；区分开发完成、内部复核与独立验证。
- 原因：用户明确要求先制作开发计划，按六步框架给出有依赖的阶段、交付物、验收与停止条件，避免直接开始实现或实验。
- 验证：核对日期区间90天及60/30划分、阶段依赖、用户数据边界、引用文件存在及git diff --check；纯文档，无需测试套件。未开发代码、取数或运行实验，实验日志无需新结果。
- Git：本条随 `docs: add intraday universe development plan` 提交并推送当前分支，实际提交号以该Git提交为准。

## 2026-12-03 23:42 +08:00 - 开发计划交付及格式修正

- 计划已随a480aef提交并推送；日期与阶段检查通过。首次diff检查发现TODO及日志EOF多余空行，本次清理；无内容/规则变更。
- 验证：git diff --cached --check通过；本条随 `docs: tidy development plan delivery log` 提交并推送，reports/仍纳入暂存检查。

## 2026-12-03 23:46 +08:00 - 日内研究P0冻结

冻结P0协议：50币人工种子中以2025-09成交额选30币；固定5m前12根首次突破、ATR14、毛3R/60min；2025-10-03起60/30开发复核。标明种子非全市场、盘口unknown与资金费代理，支持/否定/不足分列。未取数或回测。验证JSON、90天划分与diff；随 research: freeze intraday universe protocol 提交推送。

## 2026-12-03 23:48 +08:00 - P1受限历史归档读取与审计实现

- 变更：新增独立data/ingest模块与12项合成验证；数据缓存排除Git。请求按种子、2025月份、类型和周期白名单验证，SHA256/完整覆盖审计，资格期选币和价格期读取分离。
- 验证：12 passed；禁用年份在价格解析前拒绝、缺柱/重复/校验失败和聚合前缀不变性通过。运行前提交，不触碰生产。
- Git：随 `research: implement bounded intraday data audit` 提交推送；下一步只做P1质量审计，尚无策略结果。

## 2026-12-04 00:01 +08:00 - 按用户V2收缩研究范围并冻结测量口径

- 保存用户原稿及追加口径，撤回旧信号/评分/组合协议；固定四币1m close DC、0.5%主参数和0.3%/1.0%敏感性，只执行M1–M4。
- 定义极值/确认、首尾删失、幅度分组、结束后100%释放、8小时占比、固定窗效率及人工抽样；尚无行情统计判断。
- Git：随 `research: adopt user V2 market motion scope` 提交推送；校验JSON和diff。

## 2026-12-04 00:06 +08:00 - 实现V2四币市场运动统计

- 变更：简单独立core/run脚本，统一DC事件驱动R01/R02/R03/R05/R06；极值与确认、删失、敏感性、日周统计、释放截断、固定窗效率和确定性抽样图。只复用旧data.py归档校验，不调用旧信号/排名。
- 验证：30 passed；手算、前缀不变、结束后不读下一波段、边界归组、四币限制与聚合缺柱检查通过；compileall通过。首次统计前冻结实现。
- 环境：numpy2.5.4保持；新增matplotlib3.11.2用于标准研究图，requirements.txt记录版本；原生产配置不改。
- Git：随 `research: implement V2 descriptive market motion analysis` 提交推送；下一步M1数据检查后离线统计，无策略回测。


## 2026-12-04 00:14 +08:00 - 完成V2 M1–M4并停止开发

- 变更：运行四币旧年份数据检查与描述统计，交付单币/综合报告、CSV、图表与抽样记录；更新TODO、路线、系统概览、实验账本及Obsidian记录。仅图表分组展示修正，原图保留且统计SHA不变。
- 原因：按用户确认V2回答H1/H2/H3，不再开发旧方案的信号/止损/评分/组合。BTC/ETH/SOL复用归档，只补ZEC指定旧月1m数据。
- 验证：30 passed；4×129600完整分钟，12份归档官方校验；64116完整波段与24删失段分列，288统计组逐日/周/时长对账及释放100%/剩余0检查通过；20段目视核对，全部事件独立审计零失败。M4后STOP_WAIT_USER_REVIEW。
- Git：测量口径8047a55，实现fcc3321；本条及成果随 `research: deliver V2 four-coin market motion findings` 提交并推送。当前代码补充只作报告/导出核对及图表展示，无新策略计算。数据库/原生产配置及自动化不改。


## 2026-12-04 01:05 +08:00 - 制作V2第二阶段开发计划

- 变更：新增《V2第二阶段开发计划.md》，更新TODO、开发计划、路线及Obsidian开发计划；仅A切段效应、R07、R08，N4后停止。
- 原因：按用户确认三层研究边界规划下一阶段，避免事后空间混入真实确认或交易价值，继续保持最小研究范围。
- 验证：核对第一阶段参数、事件口径、数据封存和依赖；检查文档引用与git diff --check。纯文档不运行测试/行情分析，未产生新实验判断，因此不更新实验账本或实验日志。
- Git：随 `docs: plan V2 measurement and observation research` 提交并推送当前分支，实际编号以该提交为准。
