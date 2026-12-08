#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Diagrams for ai_for_chips.md.

Figures carry no title: the slide title provides it.

    python3 ai_for_chips_figures.py     # writes ai_for_chips_assets/*.svg and *.png
"""

from __future__ import annotations

import math
import os
import shutil
import subprocess

W = 1600
FONT = "'Hiragino Sans GB','PingFang SC','Heiti SC','Noto Sans CJK SC',sans-serif"
MONO = "'Menlo','SF Mono','Courier New',monospace"

INK = "#1F2937"
MUTED = "#6B7280"
LINE = "#E5E7EB"
SOFT = "#F8FAFC"
WHITE = "#FFFFFF"
GRAY = "#9CA3AF"

BLUE, BLUE_BG = "#2563EB", "#EFF6FF"
TEAL, TEAL_BG = "#0D9488", "#F0FDFA"
AMBER, AMBER_BG = "#D97706", "#FFFBEB"
RED, RED_BG = "#DC2626", "#FEF2F2"
PURPLE, PURPLE_BG = "#7C3AED", "#F5F3FF"

COLORS = {"blue": BLUE, "teal": TEAL, "amber": AMBER, "red": RED, "purple": PURPLE, "gray": GRAY}
BGS = {"blue": BLUE_BG, "teal": TEAL_BG, "amber": AMBER_BG, "red": RED_BG, "purple": PURPLE_BG, "gray": SOFT}


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def svg_open(h: int) -> str:
    markers = "".join(
        f'<marker id="arr-{n}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" '
        f'orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="{c}"/></marker>'
        for n, c in COLORS.items()
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}">\n'
        f"<defs>{markers}</defs>\n"
        f'<rect width="{W}" height="{h}" fill="{WHITE}"/>\n'
    )


def text(x, y, s, size=24, weight="normal", fill=INK, anchor="middle", font=FONT) -> str:
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{esc(s)}</text>'
    )


def stack(cx, cy, items, anchor="middle") -> str:
    """Vertically centre a list of (text, size, weight, color) lines on cy."""
    gaps = [size * 1.5 for _, size, _, _ in items]
    total = sum(gaps) - gaps[-1] * 0.5 - gaps[0] * 0.5
    y = cy - total / 2
    out = []
    for i, (s, size, weight, color) in enumerate(items):
        out.append(text(cx, y + size * 0.36, s, size=size, weight=weight, fill=color, anchor=anchor))
        if i + 1 < len(items):
            y += (gaps[i] + gaps[i + 1]) / 2
    return "\n".join(out)


def rect(x, y, w, h, rx=16, fill=WHITE, stroke=LINE, sw=2, dash=None) -> str:
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>'
    )


def circle(cx, cy, r, fill=WHITE, stroke=LINE, sw=2) -> str:
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def path(pts, color="gray", sw=3, dash=None, both=False, head=True) -> str:
    d = f' stroke-dasharray="{dash}"' if dash else ""
    start = f' marker-start="url(#arr-{color})"' if both else ""
    end = f' marker-end="url(#arr-{color})"' if head else ""
    p = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    return (
        f'<path d="{p}" fill="none" stroke="{COLORS[color]}" stroke-width="{sw}" stroke-linecap="round" '
        f'stroke-linejoin="round"{d}{start}{end}/>'
    )


def arrow(x1, y1, x2, y2, color="gray", sw=3, dash=None, both=False) -> str:
    return path([(x1, y1), (x2, y2)], color=color, sw=sw, dash=dash, both=both)


def card(cx, cy, w, h, title, sub=None, color="blue", kicker=None, title_size=28, sub_size=20, bg=None) -> str:
    out = [rect(cx - w / 2, cy - h / 2, w, h, rx=18, fill=bg or BGS[color], stroke=COLORS[color], sw=2)]
    items = []
    if kicker:
        items.append((kicker, 18, "bold", COLORS[color]))
    items.append((title, title_size, "bold", INK))
    for s in ([sub] if isinstance(sub, str) else (sub or [])):
        items.append((s, sub_size, "normal", MUTED))
    out.append(stack(cx, cy, items))
    return "\n".join(out)


def label(cx, cy, s, color=MUTED, size=17, weight="bold", pad=10) -> str:
    """Text on a white plate, for labels that sit on top of a line."""
    w = sum(1.0 if ord(ch) >= 0x2E80 else 0.56 for ch in s) * size + pad * 2
    h = size * 1.7
    return "\n".join([
        f'<rect x="{cx - w / 2:.1f}" y="{cy - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{WHITE}"/>',
        text(cx, cy + size * 0.36, s, size=size, weight=weight, fill=color),
    ])


def pill(cx, cy, s, color="red", size=15, pad=18) -> str:
    w = sum(1.0 if ord(ch) >= 0x2E80 else 0.56 for ch in s) * size + pad * 2
    h = size * 2
    return "\n".join([
        rect(cx - w / 2, cy - h / 2, w, h, rx=h / 2, fill=BGS[color], stroke=COLORS[color], sw=1.5),
        text(cx, cy + size * 0.36, s, size=size, weight="bold", fill=COLORS[color]),
    ])


def ellipse_arc(cx, cy, rx, ry, a0, a1, boxes, pad=16):
    def inside(x, y):
        return any(bx - pad <= x <= bx + bw + pad and by - pad <= y <= by + bh + pad for bx, by, bw, bh in boxes)

    pts = []
    steps = 240
    for i in range(steps + 1):
        a = math.radians(a0 + (a1 - a0) * i / steps)
        x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)
        if not inside(x, y):
            pts.append((x, y))
    return pts


# ---------------------------------------------------------------------------
# 1. The scientific loop and its counterpart in chip design.


def fig_science_chip():
    h = 640
    out = [svg_open(h)]
    xs = [400, 730, 1060, 1390]
    cw, ch = 292, 124
    r1, r2 = 200, 440
    mid = (r1 + r2) / 2
    rows = [
        (r1, "科学研究", [
            ("猜想", "冒险的一跃", "blue"),
            ("理论", "推出可检验的预测", "purple"),
            ("干实验", "仿真 · 筛掉错的", "teal"),
            ("湿实验", "测量 · 最终判定", "amber"),
        ]),
        (r2, "芯片设计", [
            ("设计方案", "架构 · RTL · 版图", "blue"),
            ("规格与预期", "契约 · 性能模型 · PPA 目标", "purple"),
            ("EDA 仿真与签核", "仿真 · STA · DRC / LVS", "teal"),
            ("流片与硅测量", "shuttle · bring-up · ATE", "amber"),
        ]),
    ]
    for x in xs:
        out.append(path([(x, r1 + ch / 2 + 8), (x, r2 - ch / 2 - 8)], color="gray", sw=2, dash="6 8", head=False))
    for y, name, cards in rows:
        out.append(stack(124, y, [(name, 34, "bold", INK)]))
        for i, (t, sub, c) in enumerate(cards):
            out.append(card(xs[i], y, cw, ch, t, sub, color=c))
            if i + 1 < len(cards):
                # The step from dry to wet experiment is a gate.
                c = "amber" if i == 2 else "gray"
                out.append(arrow(xs[i] + cw / 2 + 6, y, xs[i + 1] - cw / 2 - 9, y, color=c))

    # Two feedback loops per row: the small one closes at the dry experiment,
    # the big one at the wet experiment. Rows are mirrored (side = -1 above, +1 below).
    def loops(edge, side, small, big):
        for src, dx, off, color, s in ((2, 50, 56, "teal", small), (3, -50, 112, "amber", big)):
            x0, x1, y = xs[src], xs[0] + dx, edge + side * off
            out.append(path([(x0, edge + side * 8), (x0, y), (x1, y), (x1, edge + side * 12)], color=color))
            out.append(label((x0 + x1) / 2, y, s, color=COLORS[color], size=21))

    loops(r1 - ch / 2, -1, "小闭环：干实验筛掉错的猜想，结果回流修正",
          "大闭环：通过了干实验的才做湿实验，测量值与阴性结果回流")
    loops(r2 + ch / 2, 1, "小闭环：仿真与签核的报告、违例回流，修正方案",
          "大闭环：通过了签核的才流片，硅测量回流，修正方案与模型")

    gx = (xs[2] + xs[3]) / 2
    out.append(path([(gx, r1 + 12), (gx, r2 - 12)], color="amber", sw=2, dash="4 7", head=False))
    out.append(pill(gx, mid, "通过了干实验，才进入湿实验", color="amber", size=19))
    out.append(label((xs[0] + xs[1]) / 2, mid, "同一套纠错闭环", color=MUTED, size=21))
    out.append("</svg>\n")
    return "\n".join(out), h


# ---------------------------------------------------------------------------
# 2. The small loop inside one stage.


def fig_small_loop():
    h = 650
    out = [svg_open(h)]
    cx, cy, rx, ry = 800, 326, 570, 240
    angles = [-90, -18, 54, 126, 198]
    nodes = [
        ("提案", "一轮只验证一个假设", "blue"),
        ("执行", "EDA 工具 · 智能体自写的程序", "teal"),
        ("测量", "时序 · 面积 · 功耗 · 覆盖率", "teal"),
        ("判定", "对照验收标准，判据在环外", "red"),
        ("记录", "接受或拒绝，都写回规格", "purple"),
    ]
    size = (340, 124)
    boxes = []
    for a in angles:
        x = cx + rx * math.cos(math.radians(a))
        y = cy + ry * math.sin(math.radians(a))
        boxes.append((x - size[0] / 2, y - size[1] / 2, size[0], size[1]))
    for i in range(len(angles)):
        a0, a1 = angles[i], angles[(i + 1) % len(angles)]
        if a1 <= a0:
            a1 += 360
        out.append(path(ellipse_arc(cx, cy, rx, ry, a0, a1, boxes), color=nodes[i][2], sw=3.5))
    for (bx, by, bw, bh), (t, sub, c) in zip(boxes, nodes):
        out.append(card(bx + bw / 2, by + bh / 2, bw, bh, t, sub, color=c, title_size=30))
    out.append(circle(cx, cy + 24, 150, fill=SOFT, stroke=LINE))
    out.append(stack(cx, cy + 24, [
        ("差距", 38, "bold", INK),
        ("= 目标 − 测量", 23, "bold", BLUE),
        ("", 8, "normal", MUTED),
        ("EDA 报告指出", 19, "normal", MUTED),
        ("差在哪里、差多少", 19, "normal", MUTED),
    ]))
    out.append("</svg>\n")
    return "\n".join(out), h


# ---------------------------------------------------------------------------
# 3. Small loops inside each stage, big loops across stages.


def loop_icon(cx, cy, r, color):
    pts = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in range(-60, 241, 12)]
    return path(pts, color=color, sw=3)


def fig_nested_loops():
    h = 660
    out = [svg_open(h)]
    stages = ["规格与架构", "RTL 设计", "功能验证", "逻辑综合", "物理设计", "签核", "流片与硅测量"]
    xs = [130 + i * 223.3 for i in range(7)]
    cy, cw, ch = 176, 196, 92
    for i, (x, s) in enumerate(zip(xs, stages)):
        c = "amber" if i == 6 else "blue"
        out.append(card(x, cy, cw, ch, s, color=c, title_size=25))
        out.append(loop_icon(x, cy - ch / 2 - 36, 18, c))
        if i + 1 < len(stages):
            out.append(arrow(x + cw / 2 + 3, cy, xs[i + 1] - cw / 2 - 7, cy, color="gray", sw=2.5))
    out.append(text(xs[0] - cw / 2, 50, "每个环节上方的圆环：环节内的小闭环", size=21, fill=MUTED, anchor="start"))

    bottom = cy + ch / 2

    def big(src, sx, dst, dx, level, color, s):
        x0, x1 = xs[src] + sx, xs[dst] + dx
        out.append(path([(x0, bottom + 6), (x0, level), (x1, level), (x1, bottom + 12)], color=color, sw=3.5))
        out.append(label((x0 + x1) / 2, level, s, color=COLORS[color], size=21))

    big(3, -46, 0, 50, 328, "blue", "前端环：微架构与 RTL，秒到分钟")
    big(5, -42, 3, 46, 328, "teal", "后端环：冻结的网表，分钟到小时")
    big(5, 42, 0, 0, 438, "amber", "端到端环：用布线后的真实数字校准前端的估计，小时到天")
    big(6, 0, 0, -50, 548, "red", "硅闭环（湿实验）：用测量校准模型、PDK 假设与规格，以月计")
    out.append(text(xs[6] + cw / 2, 50, "签核之前都是干实验，流片与硅测量是湿实验", size=21, fill=MUTED, anchor="end"))
    out.append(text(xs[6] + cw / 2, 630, "跨环节的大闭环：下游的结果回到上游", size=21, fill=MUTED, anchor="end"))
    out.append("</svg>\n")
    return "\n".join(out), h


# ---------------------------------------------------------------------------
# 4. Foundation model, harness and skill.


def fig_model_harness_skill():
    h = 740
    out = [svg_open(h)]
    cw, chh = 500, 150
    mx, my = 800, 110
    hx, hy = 290, 610
    sx, sy = 1310, 610
    out.append(card(mx, my, cw, chh, "基础模型", "理解工作区 · 推理 · 写代码", color="blue", kicker="能力", title_size=34))
    out.append(pill(mx + cw / 2 - 86, my - chh / 2, "长期的关键", color="red", size=18))
    out.append(card(hx, hy, cw, chh, "Harness", "调用工具 · 过门 · 测量 · 记录 · 权限", color="teal", kicker="纪律", title_size=34))
    out.append(card(sx, sy, cw, chh, "Skill", "某类任务的做法 · 已知的坑 · 必过的检查", color="amber", kicker="经验", title_size=34))

    top, bot = my + chh / 2, hy - chh / 2
    # model <-> harness
    out.append(arrow(mx - 200, top + 10, hx + 30, bot - 12, color="blue", sw=3.5))
    out.append(arrow(hx + 86, bot - 10, mx - 144, top + 12, color="teal", sw=3.5))
    out.append(text(388, 318, "每一步的判断", size=22, weight="bold", fill=BLUE, anchor="end"))
    out.append(text(388, 354, "过了门的轨迹回流训练", size=22, weight="bold", fill=TEAL, anchor="end"))
    # model <-> skill
    out.append(arrow(mx + 200, top + 10, sx - 30, bot - 12, color="blue", sw=3.5))
    out.append(arrow(sx - 86, bot - 10, mx + 144, top + 12, color="amber", sw=3.5))
    out.append(text(1212, 318, "模型变强，skill 变薄", size=22, weight="bold", fill=BLUE, anchor="start"))
    out.append(text(1212, 354, "补上模型缺的领域做法", size=22, weight="bold", fill=AMBER, anchor="start"))
    # harness <-> skill
    out.append(arrow(sx - cw / 2 - 10, sy - 24, hx + cw / 2 + 12, sy - 24, color="amber", sw=3.5))
    out.append(arrow(hx + cw / 2 + 10, sy + 24, sx - cw / 2 - 12, sy + 24, color="teal", sw=3.5))
    out.append(text(800, sy - 42, "按需加载", size=22, weight="bold", fill=AMBER))
    out.append(text(800, sy + 62, "验证过的做法沉淀为 skill", size=22, weight="bold", fill=TEAL))

    out.append(circle(800, 372, 128, fill=SOFT, stroke=LINE))
    out.append(stack(800, 372, [
        ("上限由模型决定", 26, "bold", INK),
        ("", 6, "normal", MUTED),
        ("harness 与 skill", 19, "normal", MUTED),
        ("放大今天的模型", 19, "normal", MUTED),
    ]))
    out.append("</svg>\n")
    return "\n".join(out), h


# ---------------------------------------------------------------------------
# 5. What one design entry should carry, and what sits underneath it.


def fig_design_data():
    h = 520
    out = [svg_open(h)]
    items = [
        ("规格文档", ["NDF", "架构说明"], "purple"),
        ("设计代码", ["RTL", "pyCircuit"], "blue"),
        ("约束", ["SDC · UPF", "TDC"], "blue"),
        ("测试与模型", ["测试平台", "黄金模型"], "teal"),
        ("仿真报告", ["覆盖率", "失败用例"], "teal"),
        ("实现报告", ["综合", "布局布线"], "amber"),
        ("签核报告", ["STA · DRC", "LVS · EM/IR"], "amber"),
    ]
    cw, chh = 200, 160
    xs = [116 + i * 228 for i in range(7)]
    cy = 96
    for i, (x, (t, sub, c)) in enumerate(zip(xs, items)):
        out.append(card(x, cy, cw, chh, t, sub, color=c, title_size=26, sub_size=19))
        if i + 1 < len(items):
            out.append(arrow(x + cw / 2 + 3, cy, xs[i + 1] - cw / 2 - 7, cy, color="gray", sw=2.5))
    x0, x1 = xs[0] - cw / 2, xs[-1] + cw / 2
    out.append(rect(x0, 214, x1 - x0, 124, rx=18, fill=RED_BG, stroke=RED))
    out.append(stack((x0 + x1) / 2, 276, [
        ("过程记录", 27, "bold", INK),
        ("每一次修改 · 它的测量结果 · 接受或拒绝的理由 · 失败与阴性结果", 21, "normal", MUTED),
    ]))
    out.append(rect(x0, 372, x1 - x0, 124, rx=18, fill=SOFT, stroke=GRAY))
    out.append(stack((x0 + x1) / 2, 434, [
        ("工艺与工具的语言", 27, "bold", INK),
        ("PDK · DRC / LVS 规则 · 单元库 · 约束格式 · 报告格式 · 工具脚本", 21, "normal", MUTED),
    ]))
    out.append("</svg>\n")
    return "\n".join(out), h


# ---------------------------------------------------------------------------
# 6. One requirement of the NoW NDF, from intent to executable check.


def clause(x, y, w, h, cid, title, body, meta, color, tag=None):
    out = [rect(x, y, w, h, rx=14, fill=BGS[color], stroke=COLORS[color])]
    out.append(text(x + 18, y + 36, cid, size=21, weight="bold", fill=COLORS[color], anchor="start", font=MONO))
    if tag:
        out.append(text(x + w - 18, y + 36, tag, size=18, weight="bold", fill=MUTED, anchor="end"))
    out.append(text(x + 18, y + 72, title, size=23, weight="bold", fill=INK, anchor="start"))
    yy = y + 104
    for s in body:
        out.append(text(x + 18, yy, s, size=18, fill=INK, anchor="start"))
        yy += 27
    out.append(text(x + 18, y + h - 16, meta, size=15, fill=MUTED, anchor="start", font=MONO))
    return "\n".join(out)


def fig_ndf_chain():
    h = 656
    out = [svg_open(h)]
    cw, chh = 350, 186
    xs = [10, 420, 830, 1240]
    y = 234
    out.append(clause(xs[0], y, cw, chh, "N0-000", "NoW0 的意图",
                      ["reticle 内 128 个 tile 之间的", "2D ring 网络，走 M4–M9"],
                      "kind=arch refines=CHR-000", "purple", tag="L0 意图"))
    out.append(clause(xs[1], y, cw, chh, "N0-RLY-003", "NoW0 的 relay",
                      ["每一段线 MUST 不超过 0.8 mm；", "station 之间 MUST 由 relay 接力"],
                      "kind=req refines=N0-000", "blue", tag="L1 契约"))
    out.append(clause(xs[2], y, cw, chh, "N0-NODE-010", "NoW0 的 node lattice",
                      ["线 MUST 在这些坐标处被终结", "或重发：station 与 relay 的位置"],
                      "kind=req refines=N0-RLY-003", "teal", tag="L2 机制"))
    out.append(clause(xs[3], y, cw, chh, "VER-LEN-001", "每一段不超过 0.8 mm",
                      ["相邻 node 的距离 MUST 都", "不超过 0.8 mm；由模型测试检查"],
                      "kind=verif verifies=N0-RLY-003,…", "amber", tag="L3 检查"))
    for i in range(3):
        out.append(arrow(xs[i] + cw + 5, y + chh / 2, xs[i + 1] - 9, y + chh / 2, color="gray"))
        out.append(text((xs[i] + cw + xs[i + 1]) / 2, y + chh / 2 - 16, "细化" if i < 2 else "验证", size=16,
                        weight="bold", fill=MUTED))

    # decision above the contract, open question below it
    dw, dh = 520, 152
    dx = xs[1] + cw / 2 - dw / 2
    out.append(clause(dx, 14, dw, dh, "D-0003", "决策：NoW0 改走 M4–M9，每段 ≤ 0.8 mm",
                      ["背景 · 决定 · 后果，以及它影响哪些条款"], "kind=decision affects=N0-RLY-003,…", "gray"))
    out.append(arrow(xs[1] + cw / 2, 14 + dh + 6, xs[1] + cw / 2, y - 10, color="gray"))
    qy = 490
    out.append(clause(dx, qy, dw, dh, "Q-016", "开放问题：NoW0 relay 的类型与时延",
                      ["无时钟的 repeater，还是带寄存器的 retimer？"], "kind=question blocks=N0-RLY-003,…", "red"))
    out.append(arrow(xs[1] + cw / 2, qy - 6, xs[1] + cw / 2, y + chh + 10, color="red", dash="7 7"))

    # the gate
    gw = 420
    gx = xs[3] + cw - gw
    out.append(rect(gx, qy, gw, dh, rx=14, fill=SOFT, stroke=GRAY))
    out.append(text(gx + 18, qy + 36, "ndf_check.py", size=21, weight="bold", fill=INK, anchor="start", font=MONO))
    out.append(text(gx + 18, qy + 72, "门：lint · coverage · trace", size=23, weight="bold", fill=INK, anchor="start"))
    out.append(text(gx + 18, qy + 104, "列出没有验收检查的 must 条款", size=18, fill=INK, anchor="start"))
    out.append(arrow(xs[3] + cw / 2, qy - 6, xs[3] + cw / 2, y + chh + 10, color="gray"))
    out.append("</svg>\n")
    return "\n".join(out), h


# ---------------------------------------------------------------------------
# 7. NDF as the hub of agentic chip design.


def fig_ndf_core():
    h = 640
    out = [svg_open(h)]
    hx, hy, hw, hh = 800, 320, 430, 244
    out.append(rect(hx - hw / 2, hy - hh / 2, hw, hh, rx=24, fill=PURPLE_BG, stroke=PURPLE, sw=3))
    out.append(stack(hx, hy, [
        ("NDF 规范树", 40, "bold", INK),
        ("", 8, "normal", MUTED),
        ("目标 · 契约 · 约束 · 验收标准", 22, "normal", MUTED),
        ("决策记录 · 开放问题", 22, "normal", MUTED),
        ("", 8, "normal", MUTED),
        ("条款 ID 稳定，历史在 Git 里", 20, "bold", PURPLE),
    ]))
    cw, chh = 384, 124
    lx, rx_ = 200, 1400
    rows = [86, 320, 554]
    left = [
        ("人", "定目标 · 批准自由度 · 签字", "blue", "意图与决策写成条款"),
        ("Harness 与智能体", "按条款领任务，照条款干活", "teal", "结论写回"),
        ("资产库", "IP 包与 skill", "amber", "每项资产自带 NDF"),
    ]
    right = [
        ("基础模型", "上下文有限，会遗忘", "blue", "长程任务的外部记忆"),
        ("EDA 工具与检查", "仿真 · 等价检查 · 签核", "teal", "验收条款是门"),
        ("训练数据", "轨迹 · 报告 · 决策", "amber", "条款 ID 标注每条轨迹"),
    ]
    for col, x, sgn in ((left, lx, 1), (right, rx_, -1)):
        for (t, sub, c, lab), y in zip(col, rows):
            out.append(card(x, y, cw, chh, t, sub, color=c))
            x_card = x + sgn * (cw / 2 + 8)
            x_hub = hx - sgn * (hw / 2 + 10)
            if y == hy:
                out.append(path([(x_card, y), (x_hub, y)], color="gray", both=True))
                out.append(text((x_card + x_hub) / 2, y - 18, lab, size=19, weight="bold", fill=MUTED))
            else:
                xv = hx - sgn * 110
                y_hub = hy + (-1 if y < hy else 1) * (hh / 2 + 10)
                out.append(path([(x_card, y), (xv, y), (xv, y_hub)], color="gray", both=True))
                out.append(text((x_card + xv) / 2, y - 18, lab, size=19, weight="bold", fill=MUTED))
    out.append("</svg>\n")
    return "\n".join(out), h


FIGURES = {
    "science_chip_loop": fig_science_chip,
    "small_loop": fig_small_loop,
    "nested_loops": fig_nested_loops,
    "model_harness_skill": fig_model_harness_skill,
    "design_data": fig_design_data,
    "ndf_chain": fig_ndf_chain,
    "ndf_core": fig_ndf_core,
}


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.path.join(here, "ai_for_chips_assets")
    os.makedirs(out_dir, exist_ok=True)
    renderer = shutil.which("rsvg-convert")
    if not renderer:
        raise SystemExit("rsvg-convert not found: the PNGs cannot be rendered")
    for name, fn in FIGURES.items():
        content, h = fn()
        svg = os.path.join(out_dir, name + ".svg")
        with open(svg, "w", encoding="utf-8") as f:
            f.write(content)
        png = os.path.join(out_dir, name + ".png")
        subprocess.run([renderer, "-w", str(W * 2), "-h", str(h * 2), "-o", png, svg], check=True)
        print("wrote", os.path.relpath(png, here))


if __name__ == "__main__":
    main()
