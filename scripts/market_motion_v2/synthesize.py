"""M4 synthesis from frozen descriptive CSVs; no market requests or new experiments."""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

from .run import P, csv_write, fmt, save, sha


def read(output, name):
    with (output / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def synthesize(output):
    summary = json.loads((output / "summary.json").read_text(encoding="utf-8"))["summary"]
    def select(symbol, direction, amplitude=">=1%", q=.5):
        return next(r for r in summary if r["symbol"] == symbol and r["reversal_pct"] == q
                    and r["direction"] == direction and r["amplitude_type"] == "cumulative"
                    and r["amplitude_group"] == amplitude)
    def pct(value):
        return "—" if value is None else f"{value * 100:.2f}%"
    def primary(rows):
        return [r for r in rows if r["reversal_pct"] == "0.5" and r["amplitude_type"] == "cumulative"
                and r["amplitude_group"] == ">=1%"]
    trimmed, blocks, releases = read(output, "trimmed.csv"), read(output, "blocks.csv"), read(output, "release.csv")
    fixed = read(output, "fixed_efficiency.csv")
    lines = ["# 四币市场运动规律：V2第一阶段综合报告（M4）", "",
        "## 先看结论", "",
        "**H1在本样本与已登记DC口径下得到支持；H2尚不能成立为交易结论；H3呈现明确的频率/速度差异，但没有证明哪一个币更容易顺势赚钱。**", "",
        "- **H1：多数识别出的波段在8小时内结束。** 主口径中，四币≥1%波段的上/下行次数占比分别均超过96%；0.3%和1.0%敏感性下仍超过50%，幅度加权结论也同向。这不意味着所有宏观趋势都在8小时内结束，反转阈值本来就会切分较长运动。",
        "- **H2：ETH的波段较BTC短，但不是四币中最短，也不是没有较大幅度波段。** 主口径≥1%上/下行中位43/44分钟，≥2%为54/56分钟。尚未定义实际确认方法，不能判断确认后净利润不足，更不能把原因直接归给ETH。",
        "- **H3：ZEC较ETH有更多、更快的较大波段；SOL的差异温和。** ZEC的速度也意味着事后极值开始15分钟后，多数≥1%波段已结束。固定时间窗口效率没有像按波段切分的效率那样拉开差距，故不将ZEC称为“更好交易”。SOL部分分段/方向的效率优势会反转。",
        "- **当前保留ETH作核心对照，ZEC和SOL是不同市场运动特征的对照，不做最终选币排名。** 这是一轮市场画像，不是策略验证。M4完成后停止，等待用户审阅。", "",
        "## 数据与方法", "",
        "BTC、ETH、ZEC、SOL的Binance USD-M官方归档，UTC [2025-10-03,2026-01-01)，每币129,600分钟，共518,400根。12份月度ZIP均核对官方SHA256；未填补行情。3/5/15/30/60/240分钟只做完整桶聚合，没有进行周期适配研究。",
        "使用1m close Directional Change。主反转0.5%，敏感性0.3%/1.0%。所有核心统计来自events.csv同一事件清单；极值起止时间与事后反转确认时间分列。完整波段用于主统计，首尾删失保留为独立行。次数按实际终点UTC日归属，90天含零日。",
        "“≥1%”等为累计门槛；互斥区间另见summary.csv和duration.csv。累计门槛之间不能相加。图表中的上涨和下跌始终分开。", "",
        "## H1与R01/R02：频率、持续时间与8小时占比", "",
        "下表主q=0.5%；幅度均为至少1%。时间是实际极值到实际极值，不是可提前知道的持仓时间。", "",
        "|币种|方向|完整波段数|日均次数|持续中位(min)|P90(min)|≤8h次数占比|≤8h幅度加权|",
        "|---|---|---:|---:|---:|---:|---:|---:|"]
    for symbol in P["symbols"]:
        for direction in ("up", "down"):
            r = select(symbol, direction)
            lines.append(f"|{symbol}|{direction}|{r['count']}|{fmt(r['per_day'])}|{fmt(r['duration_p50'],1)}|{fmt(r['duration_p90'],1)}|{pct(r['under8h_fraction'])}|{pct(r['amplitude_weighted_under8h'])}|")
    lines += ["", "较大波段单独比较，防止把大量小波段的短时结论外推：", "",
              "|币种|方向|幅度门槛|波段数|日均次数|持续中位(min)|≤8h次数占比|",
              "|---|---|---|---:|---:|---:|---:|"]
    for symbol in P["symbols"]:
        for direction in ("up", "down"):
            for amplitude in (">=2%", ">=3%", ">=5%"):
                r = select(symbol, direction, amplitude)
                lines.append(f"|{symbol}|{direction}|{amplitude}|{r['count']}|{fmt(r['per_day'])}|{fmt(r['duration_p50'],1)}|{pct(r['under8h_fraction'])}|")
    lines += ["", "反转阈值敏感性（仍为≥1%波段）：", "",
              "|币种|方向|q=0.3%中位时长/≤8h|q=0.5%中位时长/≤8h|q=1.0%中位时长/≤8h|",
              "|---|---|---|---|---|"]
    for symbol in P["symbols"]:
        for direction in ("up", "down"):
            cells = [f"{fmt(select(symbol,direction,q=q)['duration_p50'],1)}min / {pct(select(symbol,direction,q=q)['under8h_fraction'])}" for q in (.3,.5,1.)]
            lines.append(f"|{symbol}|{direction}|" + "|".join(cells) + "|")
    lines += ["", "阈值变大时波段更少、更长，BTC差异尤明显；因此保留H1为本定义下的样本内支持，不宣称得到普适的8小时规律。较大幅度或互斥组存在小样本，表中保留原始数量，不因比例好看隐藏分母。", "",
        "## R03：连续性与切段效应", "",
        "主q=0.5%、≥1%波段的路径效率中位数：", "",
        "|币种|上涨效率|下跌效率|固定15min效率|固定60min效率|固定240min效率|",
        "|---|---:|---:|---:|---:|---:|"]
    for symbol in P["symbols"]:
        f = [next(r for r in fixed if r["symbol"] == symbol and r["horizon_minutes"] == str(h)) for h in (15,60,240)]
        lines.append(f"|{symbol}|{fmt(select(symbol,'up')['path_efficiency_p50'],3)}|{fmt(select(symbol,'down')['path_efficiency_p50'],3)}|" + "|".join(fmt(float(r["p50"]),3) for r in f) + "|")
    lines += ["", "ZEC按波段计算的效率更高，但其波段更短，在固定时间内并没有数量级更强的方向效率。这与固定百分比切段在高波动币上更频繁截断路径有关，不能将该效率差直接解释成更容易顺势持有。",
        "内部最大回撤、中位/P90反向偏移及反向连续运动次数保存在events.csv；主q下完整波段内部回撤基本受0.5%边界限制。该分布不能证明任何止损安全，也不能独立证明币种更优。", "",
        "## R05与H2：幅度释放的时间结构", "",
        "仍以主q、≥1%波段为例；50%/75%是第一次到达，不保证此后保持。", "",
        "|币种|方向|首次完成50%中位(min)|首次完成75%中位(min)|开始15min时仍未结束占比|全部波段15min释放中位|仍存续者15min释放中位|",
        "|---|---|---:|---:|---:|---:|---:|"]
    for symbol in P["symbols"]:
        for direction in ("up", "down"):
            r = select(symbol,direction)
            rr = [v for v in primary(releases) if v["symbol"] == symbol and v["direction"] == direction and v["horizon_minutes"] == "15"]
            all_r, active_r = (next(v for v in rr if v["scope"] == scope) for scope in ("all", "still_active"))
            lines.append(f"|{symbol}|{direction}|{fmt(r['first50_p50'],1)}|{fmt(r['first75_p50'],1)}|{pct(float(all_r['still_active_fraction']))}|{pct(float(all_r['release_p50']))}|{pct(float(active_r['release_p50']))}|")
    lines += ["", "固定时刻到来前波段已结束者按100%释放、0剩余处理；仍存续者单列分母，完整5/15/30/60/120/240分钟结果见release.csv。终点后的价格从未加入本波段计算。没有开展R08的5/10/15/30/45/60/120分钟确认延迟实验。这里是R05的释放测量，不是假想入场收益。",
        "ETH确实在几十分钟内释放相当部分幅度，但ZEC/SOL并不提供更宽松的观察时间。ETH每天仍有约1.46个≥2%上涨波段、1.56个≥2%下跌波段，不能简单说它缺少波幅。是否“有效”、确认要多久、成本后能否获利，本阶段没有定义和检验。H2的实际交易因果解释记证据不足。", "",
        "## R06：稳定性、极端日与H3", "",
        "主q≥1%波段，按实际终点分入三个连续30日块；并列剔除每币收盘振幅最高3日及所有与这些日重叠的波段。剔除后日均分母为87天，不是只从分子删除而仍除90。", "",
        "|币种|方向|前30日日均|中30日日均|后30日日均|去极端日后日均|原始日均|次数最多3日占比|最长连续零波段日|",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|"]
    for symbol in P["symbols"]:
        for direction in ("up", "down"):
            b = [r for r in primary(blocks) if r["symbol"] == symbol and r["direction"] == direction]
            b.sort(key=lambda r:int(r["block"]))
            t = next(r for r in primary(trimmed) if r["symbol"] == symbol and r["direction"] == direction)
            r = select(symbol,direction)
            lines.append(f"|{symbol}|{direction}|" + "|".join(fmt(float(v["events_per_day"])) for v in b) + f"|{fmt(float(t['events_per_retained_day']))}|{fmt(r['per_day'])}|{pct(r['top3_days_count_share'])}|{r['longest_zero_days']}|")
    lines += ["", "ZEC的较高频率并非只靠3个极端日，但最后30天≥1%日均降到约20个/方向，前两块约48–53个；不能由90天均值推断未来稳定不变。SOL相对ETH的波段频率优势在本样本方向一致，但按波段效率优势并非所有方向/时间块都保持。例如最后30天下行效率SOL约0.378、ETH约0.403。",
        "因此H3只支持具体特征差异：ZEC更活跃也更快，SOL频率略高且时间更紧。它们是否更适合人的执行速度、交易成本和真实确认规则，本轮未验证。", "",
        "## M2核对与证据限制", "",
        "- 每币主q选首/中/末、最长、最大幅度完整波段，去重共20段。Codex逐图目视核对极值、方向、反转边界及确认时刻；另对全部完整事件做独立首穿越/极值/邻接审计。见VISUAL_REVIEW.md及audit.csv。目视核对不是独立人类复核，图和清单保留供用户审阅。",
        "- 首尾不完整段见events.csv的status列，不计入主统计；没有把样本外未知尾部当成已结束。90天仍可能低估特别长波段的重要性。",
        "- 历史年份已有使用史，不是独立样本验证；四币与90天不能代表全市场或所有状态。1m close不包含分钟柱内极值路径。",
        "- 历史价差、深度和完整合约身份unknown，成交档案存在不等于实际交易资格证明；本轮没有成本/收益/组合计算。",
        "- 不使用成交价高低比较币种，不选择表现最好的反转参数；0.3/0.5/1.0%全量保留。固定时间效率使用重叠窗口，只作描述，不把129,000个窗口当独立统计样本。", "",
        "## 文件索引与复现", "",
        "- events.csv：统一基础事件与释放/路径字段；summary.csv：累计/互斥幅度统计；duration.csv：九档持续时间。",
        "- daily.csv / weekly.csv / blocks.csv / trimmed.csv：含零日、首尾不满周、三30日块及极端日压力诊断。",
        "- release.csv / fixed_efficiency.csv：全部及仍存续分母、25/50/75/90%首次时间另见事件/summary。",
        "- BTCUSDT_report.md、ETHUSDT_report.md、ZECUSDT_report.md、SOLUSDT_report.md：四币报告和图表。",
        "- data_quality.json / input_manifest.json / pre_analysis_manifest.json：质量、官方归档hash与首次运行前实现指纹。",
        "- charts_initial/保存最初图；可读性修正只调整分组坐标，未改统计，见visualization_manifest.json。", "",
        "```powershell", '$env:PYTHONPATH = (Join-Path $PWD "scripts")',
        '.\\.venv\\Scripts\\python.exe -m market_motion_v2.run analyze --cache data/intraday_universe_cache --output reports/2026-12-04/market_motion_v2',
        "```", "",
        "复现会重写输出，应先复制至新目录并连同M1的input_manifest.json保存原结果；不要覆盖首次产物。运行需要requirements.txt所列研究依赖。", "",
        "## 裁决与停止", "",
        "**keep：保留本次描述性成果与数据口径；H1为条件性样本内支持，H2实际交易解释证据不足，H3为特征差异/交易适配不足。** 不升级策略，不淘汰ETH，不制定交易信号。M1–M4已完成，后续R04、R07–R10及策略开发全部停止，等待用户审阅。"]
    (output / "REPORT.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    csv_write(output / "comparison_primary.csv", [r for r in summary if r["reversal_pct"] == .5 and r["amplitude_type"] == "cumulative"])
    evidence = dict(H1="sample_conditional_support", H2="trading_causality_not_tested_insufficient",
                    H3="specific_feature_differences_not_trading_superiority", scope="M1-M4 only",
                    next_action="STOP_WAIT_USER_REVIEW", production_changed=False)
    save(output / "DECISION.json", evidence)
    print(json.dumps(evidence, ensure_ascii=False))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output", type=Path, required=True)
    args = p.parse_args()
    synthesize(args.output)
