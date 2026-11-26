"""Build HSBI_CM_Topic2_AI_Integration.pptx from deck.py (python-pptx only)."""
import re
from pathlib import Path

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

import deck

HERE = Path(__file__).parent
OUT = HERE / "HSBI_CM_Topic2_AI_Integration.pptx"

# PM-Agent's own colours (README badges) so slides and screenshots match.
GREEN, GREEN_T, AMBER, AMBER_T = "23654C", "E3EFE9", "9C5B22", "F6EBDD"
INK, MUTED, LINE, WHITE, PALE = "1F2A27", "5B6B66", "C9D6D0", "FFFFFF", "D7E6DF"
# Meaning colours, same on every slide: problem red, solution green, open question blue.
RED, RED_T, BLUE, BLUE_T = "B42318", "FBE9E7", "1F5AA6", "E6EEF8"
HL = {"!": (RED, "FFB4A9"), "+": (GREEN, "B8EBCF"), "?": (BLUE, "BFD6FF")}  # (on light, on dark)
BAR = {"P": ("PROBLEM", RED, RED_T), "S": ("SOLUTION", GREEN, GREEN_T), "Q": ("OPEN", BLUE, BLUE_T)}
MARK = re.compile(r"\{([!+?])(.+?)\}")
HEAD, BODY = "Cambria", "Calibri"
W, H, M = 13.333, 7.5, 0.6
CW = W - 2 * M  # content width
TOP, BOTTOM = 1.4, 6.8
MAIN = len(deck.SLIDES)


def rgb(h):
    return RGBColor.from_string(h)


def marks(t):
    """Split 'a {!b} c' into [('a ', None), ('b', '!'), (' c', None)]."""
    out, i = [], 0
    for m in MARK.finditer(t):
        out += [(t[i:m.start()], None), (m.group(2), m.group(1))]
        i = m.end()
    return [x for x in out + [(t[i:], None)] if x[0]]


def box(s, x, y, w, h, fill=None, line=None, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.06):
    sh = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        sh.adjustments[0] = radius
    sh.shadow.inherit = False
    if fill:
        sh.fill.solid()
        sh.fill.fore_color.rgb = rgb(fill)
    else:
        sh.fill.background()
    if line:
        sh.line.color.rgb = rgb(line)
        sh.line.width = Pt(1)
    else:
        sh.line.fill.background()
    sh.text_frame.text = ""
    return sh


def text(s, x, y, w, h, paras, size=14, color=INK, bold=False, font=BODY, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, italic=False, space=4, shape=None):
    """paras: list of str or list of runs [(text, {bold, color, size, italic, font})]."""
    sh = shape or s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = sh.text_frame
    tf.word_wrap = True
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.vertical_anchor = anchor
    for side in ("left", "right", "top", "bottom"):
        setattr(tf, f"margin_{side}", Inches(0.08 if shape else 0))
    if isinstance(paras, str):
        paras = [paras]
    for i, p in enumerate(paras):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = align
        para.space_after = Pt(space)
        runs = p if isinstance(p, list) else [(p, {})]
        for t0, o0 in runs:
            for t, k in marks(t0):
                o = dict(o0)
                if k:  # highlighted phrase: bold, meaning colour (lighter on dark boxes)
                    o.update(bold=True, color=HL[k][o0.get("color", color) in (WHITE, PALE)])
                r = para.add_run()
                r.text = t
                f = r.font
                f.name = o.get("font", font)
                f.size = Pt(o.get("size", size))
                f.bold = o.get("bold", bold)
                f.italic = o.get("italic", italic)
                f.color.rgb = rgb(o.get("color", color))
    return sh


def bullets(items, size=14, color=INK):
    return [[("• ", {"color": AMBER, "bold": True, "size": size}), (t, {"size": size, "color": color})] for t in items]


def circle(s, x, y, d, label, fill=GREEN, color=WHITE, size=16):
    sh = box(s, x, y, d, d, fill=fill, shape=MSO_SHAPE.OVAL)
    text(s, 0, 0, 0, 0, [label], size=size, color=color, bold=True, font=HEAD, align=PP_ALIGN.CENTER,
         anchor=MSO_ANCHOR.MIDDLE, shape=sh, space=0)
    sh.text_frame.margin_left = sh.text_frame.margin_right = 0
    return sh


def arrow(s, x1, y1, x2, y2, color=MUTED):
    c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = rgb(color)
    c.line.width = Pt(2)
    ln = c.line._get_or_add_ln()
    ln.append(ln.makeelement(qn("a:tailEnd"), {"type": "triangle"}))
    return c


def picture(s, path, x, y, w, h, caption=None):
    """Fit an image into the box (top-aligned, centred); caption below. Returns the bottom edge."""
    iw, ih = Image.open(HERE / path).size
    scale = min(w / iw, h / ih)
    pw, ph = iw * scale, ih * scale
    pic = s.shapes.add_picture(str(HERE / path), Inches(x + (w - pw) / 2), Inches(y), Inches(pw), Inches(ph))
    pic.line.color.rgb = rgb(LINE)
    pic.line.width = Pt(0.75)
    if caption:
        text(s, x + (w - pw) / 2, y + ph + 0.06, pw, 0.5, [caption], size=10, color=MUTED, italic=True)
    return y + ph


def table(s, x, y, w, head, rows, widths, size=14, row_h=0.55, head_fill=GREEN, fills=None):
    t = s.shapes.add_table(len(rows) + 1, len(head), Inches(x), Inches(y), Inches(w),
                           Inches(row_h * (len(rows) + 1))).table
    scale = w / sum(widths)
    for i, cw in enumerate(widths):
        t.columns[i].width = Inches(cw * scale)
    for r in range(len(rows) + 1):
        t.rows[r].height = Inches(row_h)
        for c in range(len(head)):
            cell = t.cell(r, c)
            val = head[c] if r == 0 else rows[r - 1][c]
            fill = head_fill if r == 0 else ((fills or {}).get((r - 1, c)) or (WHITE if r % 2 else GREEN_T))
            cell.fill.solid()
            cell.fill.fore_color.rgb = rgb(fill)
            cell.margin_left = cell.margin_right = Inches(0.08)
            cell.margin_top = cell.margin_bottom = Inches(0.04)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            tf = cell.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            base = WHITE if r == 0 or fill == GREEN else INK
            for seg, k in marks(str(val)) or [("", None)]:  # empty cell still gets one run
                run = p.add_run()
                run.text = seg
                run.font.name = BODY
                run.font.size = Pt(size if r else size - 1)
                run.font.bold = r == 0 or c == 0 or bool(k)
                run.font.color.rgb = rgb(HL[k][base == WHITE] if k else base)
    return t


def takeaway(s, bar, y=0.86, h=0.42):
    """One line per slide that names the problem and the answer, colour-coded."""
    gap = 0.15
    w = (CW - gap * (len(bar) - 1)) / len(bar)
    for i, (k, t) in enumerate(bar):
        label, col, tint = BAR[k]
        x = M + i * (w + gap)
        box(s, x, y, w, h, fill=tint)
        pill = box(s, x, y, 1.15, h, fill=col)
        text(s, 0, 0, 0, 0, [label], size=12, color=WHITE, bold=True, shape=pill, align=PP_ALIGN.CENTER,
             anchor=MSO_ANCHOR.MIDDLE, space=0)
        text(s, x + 1.28, y, w - 1.35, h, [t], size=15, color=col, bold=True, anchor=MSO_ANCHOR.MIDDLE, space=0)


def footer(s, sl, n, color=MUTED):
    text(s, W - M - 2.0, 6.98, 2.0, 0.4, [f"{deck.TEAM[sl['speaker'] - 1]} · {n}/{MAIN}"], size=10, color=color,
         align=PP_ALIGN.RIGHT)


def frame(s, sl, n):
    text(s, M, 0.2, CW, 0.62, [sl["title"]], size=30, color=GREEN, bold=True, font=HEAD, anchor=MSO_ANCHOR.MIDDLE)
    takeaway(s, sl["bar"])
    if sl.get("sources"):
        text(s, M, 6.98, CW - 2.2, 0.4, ["Sources: " + sl["sources"]], size=10, color=MUTED)
    footer(s, sl, n)


# ---------------------------------------------------------------- slide kinds

def k_title(s, sl):
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = rgb(GREEN)
    text(s, 0.9, 1.5, 11.5, 1.3, [sl["title"]], size=44, color=WHITE, bold=True, font=HEAD, anchor=MSO_ANCHOR.BOTTOM)
    text(s, 0.9, 2.95, 11.5, 0.9, [sl["subtitle"]], size=22, color=PALE)
    for i, (label, sub) in enumerate([("1", "Agent proposes"), ("2", "Python verifies"), ("3", "PM decides")]):
        x = 0.9 + i * 3.4
        circle(s, x, 4.15, 0.6, label, fill=WHITE, color=GREEN, size=18)
        text(s, x + 0.75, 4.15, 2.5, 0.6, [sub], size=18, color=WHITE, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    text(s, 0.9, 4.95, 11.5, 0.65, [[("Research question: ", {"bold": True, "color": WHITE}), (sl["question"], {})],
                                    [("Method: ", {"bold": True, "color": WHITE}), (sl["method"], {})]],
         size=13, color=PALE, space=2)
    text(s, 0.9, 5.75, 11.5, 0.4, [sl["meta"]], size=14, color=PALE)
    text(s, 0.9, 6.15, 11.5, 0.4, ["  ·  ".join(deck.TEAM)], size=16, color=WHITE, bold=True)


def k_need(s, sl):
    text(s, M, TOP, 6.6, 0.4, [sl["need_head"]], size=16, color=MUTED, bold=True)
    tw, th = 3.2, 2.35
    for i, (h, b) in enumerate(sl["need"]):
        x, y = M + (i % 2) * (tw + 0.2), TOP + 0.55 + (i // 2) * (th + 0.2)
        sh = box(s, x, y, tw, th, fill=GREEN_T)
        text(s, 0, 0, 0, 0, [[(h, {"bold": True, "color": GREEN, "size": 17, "font": HEAD})], b], size=15, shape=sh, space=8)
        sh.text_frame.margin_left = sh.text_frame.margin_right = Inches(0.2)
        sh.text_frame.margin_top = Inches(0.18)
    x = M + 2 * tw + 0.2 + 0.5
    w = W - M - x
    for j, ((h, b), fill, col, sub) in enumerate([(sl["chosen"], GREEN, WHITE, PALE), (sl["rejected"], RED_T, INK, INK)]):
        y = TOP + 0.55 + j * (th + 0.2)
        sh = box(s, x, y, w, th, fill=fill)
        text(s, 0, 0, 0, 0, [[(h, {"bold": True, "size": 20, "font": HEAD, "color": col if j == 0 else RED})], b],
             size=16, color=sub, shape=sh, space=10)
        sh.text_frame.margin_left = sh.text_frame.margin_right = Inches(0.25)
        sh.text_frame.margin_top = Inches(0.2)


def k_flow(s, sl):
    n = len(sl["steps"])
    gap = 0.25
    cw = (CW - gap * (n - 1)) / n
    for i, (h, desc, pain, ai) in enumerate(sl["steps"]):
        x = M + i * (cw + gap)
        box(s, x, TOP + 0.3, cw, 5.0, fill=GREEN_T)
        circle(s, x + 0.2, TOP + 0.5, 0.6, str(i + 1))
        if i < n - 1:
            arrow(s, x + cw - 0.05, TOP + 0.8, x + cw + gap + 0.05, TOP + 0.8)
        text(s, x + 0.2, TOP + 1.25, cw - 0.4, 0.75, [h], size=18, color=GREEN, bold=True, font=HEAD)
        text(s, x + 0.2, TOP + 2.0, cw - 0.4, 1.2, [desc], size=14)
        p = box(s, x + 0.15, TOP + 3.2, cw - 0.3, 0.95, fill=RED_T)
        text(s, 0, 0, 0, 0, [[("Pain: ", {"bold": True, "color": RED}), (pain, {})]], size=14, shape=p,
             anchor=MSO_ANCHOR.MIDDLE, space=0)
        a = box(s, x + 0.15, TOP + 4.22, cw - 0.3, 0.95, fill=WHITE)
        text(s, 0, 0, 0, 0, [[("AI can help: ", {"bold": True, "color": GREEN}), (ai, {})]], size=14, shape=a,
             anchor=MSO_ANCHOR.MIDDLE, space=0)


def k_tobe(s, sl):
    rw = (CW - 2 * 0.5) / 3
    for i, (h, sub) in enumerate(sl["roles"]):
        x = M + i * (rw + 0.5)
        sh = box(s, x, TOP, rw, 1.0, fill=GREEN if i == 2 else GREEN_T)
        text(s, 0, 0, 0, 0, [[(h, {"bold": True, "size": 20, "font": HEAD, "color": WHITE if i == 2 else GREEN})],
                             [(sub, {"size": 14, "color": PALE if i == 2 else INK})]], shape=sh, space=2,
             anchor=MSO_ANCHOR.MIDDLE)
        sh.text_frame.margin_left = Inches(0.2)
        if i < 2:
            arrow(s, x + rw + 0.05, TOP + 0.33, x + rw + 0.45, TOP + 0.33)
        if i == 0:  # the loop: Python sends rule errors back to the agent
            arrow(s, x + rw + 0.45, TOP + 0.7, x + rw + 0.05, TOP + 0.7, color=RED)
    tw = 6.0
    text(s, M, TOP + 1.25, tw, 0.4, ["One real planning run of our prototype"], size=15, color=MUTED, bold=True)
    table(s, M, TOP + 1.7, tw, sl["table_head"], sl["table"], [0.8, 2.7, 2.5], size=14, row_h=0.62)
    text(s, M, TOP + 4.95, tw, 0.5, [sl["caption"]], size=11, color=MUTED, italic=True)
    x = M + tw + 0.35
    picture(s, sl["image"], x, TOP + 1.25, W - M - x, 4.35, sl["image_caption"])


def k_swot(s, sl):
    qw, qh = (CW - 0.25) / 2, 2.55
    spec = [("S", "Strengths", GREEN_T, GREEN), ("W", "Weaknesses", RED_T, RED),
            ("O", "Opportunities", GREEN_T, GREEN), ("T", "Threats", RED_T, RED)]
    for i, (k, label, fill, col) in enumerate(spec):
        x, y = M + (i % 2) * (qw + 0.25), TOP + (i // 2) * (qh + 0.2)
        box(s, x, y, qw, qh, fill=fill)
        circle(s, x + 0.2, y + 0.2, 0.55, k, fill=col, size=18)
        text(s, x + 0.9, y + 0.2, qw - 1.1, 0.55, [label], size=19, color=col, bold=True, font=HEAD, anchor=MSO_ANCHOR.MIDDLE)
        text(s, x + 0.3, y + 0.9, qw - 0.5, qh - 1.0, bullets(sl[k]), space=5)


def k_stakeholders(s, sl):
    gx, gy = M + 0.55, TOP
    qw, qh = (CW - 0.55 - 0.15) / 2, 2.55
    pos = {0: (1, 0), 1: (0, 0), 2: (1, 1), 3: (0, 1)}  # manage closely = top right
    for i, (label, sub, items) in enumerate(sl["quadrants"]):
        cx, cy = pos[i]
        x, y = gx + cx * (qw + 0.15), gy + cy * (qh + 0.15)
        strong = i == 0
        box(s, x, y, qw, qh, fill=GREEN if strong else (GREEN_T if i in (1, 2) else "EEF2F0"))
        text(s, x + 0.25, y + 0.15, qw - 0.5, 0.45,
             [[(label, {"bold": True, "size": 18, "font": HEAD, "color": WHITE if strong else GREEN}),
               ("   " + sub, {"size": 12, "color": PALE if strong else MUTED})]])
        paras = [[(n + ": ", {"bold": True, "color": WHITE if strong else INK}),
                  (c, {"color": WHITE if strong else INK})] for n, c in items]
        text(s, x + 0.25, y + 0.7, qw - 0.5, qh - 0.8, paras, size=14, space=6)
    text(s, M - 0.1, gy + 2.2, 0.65, 1.0, ["↑", "Power"], size=13, color=MUTED, bold=True, align=PP_ALIGN.CENTER, space=0)
    text(s, gx, gy + 2 * qh + 0.17, CW - 0.55, 0.3, ["Interest →"], size=13, color=MUTED, bold=True, align=PP_ALIGN.RIGHT)


def k_resist(s, sl):
    """Each source of resistance (red) -> Lauer starting point -> our response (green)."""
    lw, cw, gap = 4.9, 2.0, 0.35
    rw = CW - lw - cw - 2 * gap
    cx, rx = M + lw + gap, M + lw + cw + 2 * gap
    for x, w, t, col in [(M, lw, "Source of resistance and evidence", RED), (cx, cw, "Starting point", MUTED),
                         (rx, rw, "Our response", GREEN)]:
        text(s, x, TOP, w, 0.35, [t], size=14, color=col, bold=True, align=PP_ALIGN.CENTER if w == cw else PP_ALIGN.LEFT)
    n = len(sl["rows"])
    rh = (BOTTOM - TOP - 0.45 - 0.1 * (n - 1)) / n
    for i, (src, start, ev, resp) in enumerate(sl["rows"]):
        y = TOP + 0.45 + i * (rh + 0.1)
        a = box(s, M, y, lw, rh, fill=RED_T)
        text(s, 0, 0, 0, 0, [[(src, {"bold": True, "color": RED, "size": 16})], [(ev, {"size": 12, "color": MUTED})]],
             shape=a, anchor=MSO_ANCHOR.MIDDLE, space=1)
        a.text_frame.margin_left = Inches(0.18)
        chip = box(s, cx, y + rh / 2 - 0.28, cw, 0.56, fill=WHITE, line=LINE)
        text(s, 0, 0, 0, 0, [start], size=12, color=INK, shape=chip, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE,
             space=0)
        arrow(s, M + lw + 0.03, y + rh / 2, cx - 0.03, y + rh / 2)
        arrow(s, cx + cw + 0.03, y + rh / 2, rx - 0.03, y + rh / 2, color=GREEN)
        b = box(s, rx, y, rw, rh, fill=GREEN_T)
        text(s, 0, 0, 0, 0, [resp], size=15, color=INK, shape=b, anchor=MSO_ANCHOR.MIDDLE, space=0)
        b.text_frame.margin_left = Inches(0.18)


def k_table(s, sl):
    y = TOP
    if sl.get("lead"):
        text(s, M, y, CW, 0.45, [sl["lead"]], size=18, color=GREEN, italic=True, font=HEAD)
        y += 0.6
    table(s, M, y, CW, sl["head"], sl["rows"], sl["widths"], size=14, row_h=0.8 if not sl.get("lead") else 0.72)


def catmull(points, steps=14):
    out = []
    p = [points[0]] + points + [points[-1]]
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        for k in range(steps):
            t = k / steps
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t
                                    + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)))
    out.append(points[-1])
    return out


def k_curve(s, sl):
    n = len(sl["phases"])
    cw = (CW - 0.25 * (n - 1)) / n
    xs = [M + i * (cw + 0.25) + cw / 2 for i in range(n)]
    ys = [2.2, 3.8, 3.0, 2.05]  # morale: shock, rejection (low), insight, integration (high)
    pts = [(M, 2.0)] + list(zip(xs, ys)) + [(W - M, 1.9)]
    curve = catmull(pts)
    fb = s.shapes.build_freeform(Inches(curve[0][0]), Inches(curve[0][1]))
    fb.add_line_segments([(Inches(a), Inches(b)) for a, b in curve[1:]], close=False)
    line = fb.convert_to_shape()
    line.fill.background()
    line.line.color.rgb = rgb(GREEN)
    line.line.width = Pt(3.5)
    line.shadow.inherit = False
    for i, (name, quote, action) in enumerate(sl["phases"]):
        circle(s, xs[i] - 0.2, ys[i] - 0.2, 0.4, "", fill=AMBER)
        # label beside the dot, on the side the curve leaves free
        lx, ly, al = {0: (xs[i] + 0.25, ys[i] - 0.6, PP_ALIGN.LEFT), 1: (xs[i] - 1.0, ys[i] + 0.3, PP_ALIGN.CENTER),
                      2: (xs[i] - 1.0, ys[i] - 0.7, PP_ALIGN.CENTER), 3: (xs[i] - 2.25, ys[i] - 0.6, PP_ALIGN.RIGHT)}[i]
        text(s, lx, ly, 2.0, 0.45, [name], size=18, color=GREEN, bold=True, font=HEAD, align=al)
        x = M + i * (cw + 0.25)
        c = box(s, x, 4.65, cw, 2.1, fill=GREEN_T)
        text(s, 0, 0, 0, 0, [[(quote, {"italic": True, "color": RED, "size": 15})],
                             [("Leadership: ", {"bold": True, "color": GREEN}), (action, {})]], size=14, shape=c, space=10)
        c.text_frame.margin_left = c.text_frame.margin_right = Inches(0.18)
        c.text_frame.margin_top = Inches(0.15)
    text(s, M, 4.2, 2.5, 0.3, ["Morale over time"], size=11, color=MUTED, italic=True)


def k_success(s, sl):
    lw = 5.0
    for j, (h, items) in enumerate([sl["functional"], sl["human"]]):
        y = TOP + j * 2.3
        sh = box(s, M, y, lw, 2.1, fill=GREEN_T if j == 0 else GREEN)
        col = GREEN if j == 0 else WHITE
        text(s, 0, 0, 0, 0, [[(h, {"bold": True, "size": 18, "font": HEAD, "color": col})]] +
             bullets(items, color=INK if j == 0 else WHITE), shape=sh, space=3)
        sh.text_frame.margin_left = Inches(0.2)
        sh.text_frame.margin_top = Inches(0.12)
    x = M + lw + 0.4
    text(s, x, TOP - 0.05, W - M - x, 0.35, ["Drivers of corporate culture (Jost 2003) and our action"], size=14,
         color=MUTED, bold=True)
    for i, (num, label, action) in enumerate(sl["stats"]):
        y = TOP + 0.4 + i * 1.0
        text(s, x, y, 1.6, 0.85, [num], size=36, color=AMBER, bold=True, font=HEAD, anchor=MSO_ANCHOR.MIDDLE)
        text(s, x + 1.7, y + 0.05, W - M - x - 1.7, 0.85,
             [[(label, {"bold": True, "color": GREEN, "size": 16})], action], size=14, space=1)
    p = box(s, M, 6.05, CW, 0.7, fill=AMBER_T)
    text(s, 0, 0, 0, 0, [sl["pmi"]], size=14, shape=p, anchor=MSO_ANCHOR.MIDDLE, space=0)
    p.text_frame.margin_left = Inches(0.2)


SYMBOL = {9: "●", 3: "○", 1: "△", 0: ""}


def qfd_importance(sl):
    return [sum(w * rel[c] for _, w, rel in sl["reqs"]) for c in range(len(sl["params"]))]


def k_qfd(s, sl):
    imp = qfd_importance(sl)
    top3 = sorted(range(len(imp)), key=lambda c: -imp[c])[:3]
    head = ["Employee requirement", "Weight"] + sl["params"]
    rows = [[r, str(w)] + [SYMBOL[v] for v in rel] for r, w, rel in sl["reqs"]]
    rows.append(["Importance (weight × relation)", ""] + [str(v) for v in imp])
    rows.append(["Target value", ""] + sl["targets"])
    n = len(sl["reqs"])
    fills = {(n, c + 2): GREEN for c in top3}  # top 3 = the solution priorities
    t = table(s, M, TOP, CW, head, rows, [2.9, 0.9] + [1.38] * len(sl["params"]), size=14, row_h=0.58, fills=fills)
    for r in range(1, len(rows) + 1):
        for c in range(1, len(head)):
            p = t.cell(r, c).text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER
            if r == len(rows):
                p.runs[0].font.size = Pt(12)
            if r == n + 1:
                p.runs[0].font.bold = True
    text(s, M, 6.45, CW, 0.35, ["● strong (9)    ○ medium (3)    △ weak (1)    {+dark green: top 3 by importance}"],
         size=12, color=MUTED)


def k_roadmap(s, sl):
    n = len(sl["kotter"])
    sw = (CW - 0.1 * (n - 1)) / n
    for i, (num, label) in enumerate(sl["kotter"]):
        x = M + i * (sw + 0.1)
        sh = box(s, x, TOP - 0.05, sw, 0.6, fill=GREEN)
        text(s, 0, 0, 0, 0, [[(num + "  ", {"bold": True, "color": PALE}), (label, {"bold": True})]], size=13,
             color=WHITE, shape=sh, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, space=0)
    for label, a, b in sl["milestones"]:
        x = M + a * (sw + 0.1)
        w = (b - a) * (sw + 0.1) - 0.1
        sh = box(s, x, TOP + 0.62, w, 0.36, fill=AMBER_T)
        text(s, 0, 0, 0, 0, [label], size=12, color=AMBER, bold=True, shape=sh, align=PP_ALIGN.CENTER,
             anchor=MSO_ANCHOR.MIDDLE, space=0)
    table(s, M, TOP + 1.15, CW, sl["head"], sl["rows"], sl["widths"], size=14, row_h=0.68)


def k_training(s, sl):
    n = len(sl["stages"])
    cw = (CW - 0.35 * (n - 1)) / n
    for i, (num, h, dur, desc) in enumerate(sl["stages"]):
        x = M + i * (cw + 0.35)
        box(s, x, TOP, cw, 2.65, fill=GREEN_T)
        circle(s, x + 0.2, TOP + 0.2, 0.55, num)
        text(s, x + 0.9, TOP + 0.2, cw - 2.3, 0.55, [h], size=18, color=GREEN, bold=True, font=HEAD, anchor=MSO_ANCHOR.MIDDLE)
        pill = box(s, x + cw - 1.4, TOP + 0.27, 1.2, 0.4, fill=WHITE)
        text(s, 0, 0, 0, 0, [dur], size=12, color=AMBER, bold=True, shape=pill, align=PP_ALIGN.CENTER,
             anchor=MSO_ANCHOR.MIDDLE, space=0)
        text(s, x + 0.25, TOP + 0.95, cw - 0.5, 1.6, [desc], size=14)
        if i < n - 1:
            arrow(s, x + cw + 0.03, TOP + 1.32, x + cw + 0.32, TOP + 1.32)
    text(s, M, TOP + 2.9, CW, 0.4, ["During the AI round: Walt Disney method (lecture 2.2.2)"], size=16, color=MUTED, bold=True)
    for i, (h, desc) in enumerate(sl["hats"]):
        x = M + i * (cw + 0.35)
        sh = box(s, x, TOP + 3.4, cw, 1.9, fill=GREEN if i == 2 else AMBER_T)
        col = WHITE if i == 2 else AMBER
        text(s, 0, 0, 0, 0, [[(h, {"bold": True, "size": 18, "font": HEAD, "color": col})],
                             [(desc, {"color": WHITE if i == 2 else INK})]], size=14, shape=sh, space=6)
        sh.text_frame.margin_left = sh.text_frame.margin_right = Inches(0.2)
        sh.text_frame.margin_top = Inches(0.15)


def k_ethics(s, sl):
    lw, gap = 5.6, 0.15
    ch = (BOTTOM - TOP - 2 * gap) / 3
    for i, (h, items) in enumerate(sl["cards"]):
        y = TOP + i * (ch + gap)
        sh = box(s, M, y, lw, ch, fill=GREEN if i == 1 else GREEN_T)
        col = WHITE if i == 1 else INK
        text(s, 0, 0, 0, 0, [[(h, {"bold": True, "size": 16, "font": HEAD, "color": WHITE if i == 1 else GREEN})]]
             + bullets(items, size=14, color=col), shape=sh, space=1)
        sh.text_frame.margin_left = sh.text_frame.margin_right = Inches(0.18)
        sh.text_frame.margin_top = Inches(0.08)
    x = M + lw + 0.35
    picture(s, sl["image"], x, TOP, W - M - x, 4.75, sl["image_caption"])


def k_evaluation(s, sl):
    # Control loop as four boxes in a square with arrows clockwise.
    bw, bh, gx, gy = 1.75, 1.0, 0.45, 0.75
    pos = [(M, TOP + 0.5), (M + bw + gx, TOP + 0.5), (M + bw + gx, TOP + 0.5 + bh + gy), (M, TOP + 0.5 + bh + gy)]
    for i, label in enumerate(sl["cycle"]):
        x, y = pos[i]
        sh = box(s, x, y, bw, bh, fill=GREEN if i == 0 else GREEN_T)
        text(s, 0, 0, 0, 0, [label], size=14, bold=True, color=WHITE if i == 0 else GREEN, shape=sh,
             align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, space=0)
    (x0, y0), (x1, _), (_, y2), _ = pos
    arrow(s, x0 + bw, y0 + bh / 2, x1, y0 + bh / 2)
    arrow(s, x1 + bw / 2, y0 + bh, x1 + bw / 2, y2)
    arrow(s, x1, y2 + bh / 2, x0 + bw, y2 + bh / 2)
    arrow(s, x0 + bw / 2, y2, x0 + bw / 2, y0 + bh)
    text(s, M, TOP, 2 * bw + gx, 0.4, ["Control module (Kemnitz 2016)"], size=14, color=MUTED, bold=True)
    picture(s, sl["image"], M, y2 + bh + 0.35, 2 * bw + gx, 1.4, sl["image_caption"])
    x = M + 2 * bw + gx + 0.45
    w = W - M - x
    table(s, x, TOP, w, sl["head"], sl["rows"], sl["widths"], size=14, row_h=0.66)
    cap = box(s, x, 6.25, w, 0.5, fill=BLUE_T)
    text(s, 0, 0, 0, 0, [sl["caption"]], size=14, bold=True, color=BLUE, shape=cap, anchor=MSO_ANCHOR.MIDDLE, space=0)


def k_conclusion(s, sl):
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = rgb(GREEN)
    text(s, M, 0.35, CW, 0.85, [sl["title"]], size=36, color=WHITE, bold=True, font=HEAD, anchor=MSO_ANCHOR.MIDDLE)
    lw = 6.9
    for i, (h, b) in enumerate(sl["points"]):
        y = TOP + 0.1 + i * 1.3
        circle(s, M, y, 0.75, str(i + 1), fill=WHITE, color=GREEN, size=20)
        text(s, M + 1.0, y - 0.05, lw - 1.0, 1.2, [[(h, {"bold": True, "size": 22, "font": HEAD, "color": WHITE})],
                                                     [(b, {"size": 16, "color": PALE})]], space=2)
    x = M + lw + 0.3
    card = box(s, x, TOP, W - M - x, 3.75, fill=WHITE)
    text(s, 0, 0, 0, 0, [[("OPEN QUESTIONS", {"bold": True, "size": 16, "color": BLUE})]] +
         [[("? ", {"bold": True, "color": BLUE, "size": 15}), (q, {"size": 15})] for q in sl["open"]],
         shape=card, space=10)
    card.text_frame.margin_left = card.text_frame.margin_right = Inches(0.25)
    card.text_frame.margin_top = Inches(0.2)
    text(s, M, 5.4, CW, 0.6, [sl["limits"]], size=13, color=PALE, italic=True)
    text(s, M, 6.05, CW, 0.7, [sl["closing"]], size=28, color=WHITE, bold=True, font=HEAD)
    footer(s, sl, MAIN, color=PALE)


def references(s):
    text(s, M, 0.35, CW, 0.85, ["Appendix: References"], size=32, color=GREEN, bold=True, font=HEAD, anchor=MSO_ANCHOR.MIDDLE)
    refs = deck.REFERENCES
    half = (len(refs) + 1) // 2
    for j, part in enumerate([refs[:half], refs[half:]]):
        text(s, M + j * (CW / 2 + 0.1), TOP - 0.1, CW / 2 - 0.1, 5.5, part, size=11, space=5)


def build():
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(W), Inches(H)
    prs.core_properties.title = deck.SLIDES[0]["title"]
    blank = prs.slide_layouts[6]
    for n, sl in enumerate(deck.SLIDES, 1):
        s = prs.slides.add_slide(blank)
        globals()["k_" + sl["kind"]](s, sl)
        if sl["kind"] not in ("title", "conclusion"):
            frame(s, sl, n)
        s.notes_slide.notes_text_frame.text = sl["notes"]
    s = prs.slides.add_slide(blank)
    references(s)
    s.notes_slide.notes_text_frame.text = "Appendix, not presented. Shown only if asked about sources."
    prs.save(OUT)
    return OUT


def check(path):
    """Smallest check that fails if the deck breaks: slide count, notes, word budget, citations."""
    prs = Presentation(path)
    assert len(prs.slides) == MAIN + 1, len(prs.slides)
    words = {}
    for sl, slide in zip(deck.SLIDES, prs.slides):
        notes = slide.notes_slide.notes_text_frame.text
        assert notes.strip(), sl["title"]
        words[sl["speaker"]] = words.get(sl["speaker"], 0) + len(notes.split())
    for sp, n in sorted(words.items()):
        print(f"Speaker {sp}: {n} words ≈ {n / 130:.1f} min at 130 wpm")
        assert n <= 650, f"Speaker {sp} over 5 minutes: {n} words"
    for sp in range(1, 5):
        assert sum(1 for sl in deck.SLIDES if sl["speaker"] == sp) == 4, f"Speaker {sp} needs 4 slides"
    assert len(deck.TEAM) == 4 and not any(t.startswith("Speaker") for t in deck.TEAM), "put the 4 names in deck.TEAM"
    for sl in deck.SLIDES:
        if sl["kind"] in ("title", "conclusion"):
            continue
        assert sl.get("bar"), f"add bar=[('P', ...), ('S', ...)] to '{sl['title']}'"
        for k, t in sl["bar"]:
            assert k in BAR and len(t) <= 50, f"bar too long (max 50 chars, one line): '{t}'"
    # Highlight markup must never reach the slide as literal braces (typo like '{!x' or '{x}').
    for i, slide in enumerate(prs.slides, 1):
        for sh in slide.shapes:
            frames = [c.text_frame for row in sh.table.rows for c in row.cells] if sh.has_table else \
                [sh.text_frame] if sh.has_text_frame else []
            for tf in frames:
                assert "{" not in tf.text and "}" not in tf.text, f"slide {i}: broken highlight markup in '{tf.text}'"
    # Every author cited on a slide must appear in REFERENCES.
    refs = " ".join(deck.REFERENCES)
    cited = set()
    for sl in deck.SLIDES:
        blob = " ".join(str(v) for v in sl.values())
        cited |= set(re.findall(r"([A-Z][A-Za-z'ü]+)(?: et al\.| & [A-Z][a-z]+)? (?:19|20)\d\d", blob))
    not_authors = {"December", "November", "WS", "Thesis"}  # dates and course labels, not citations
    missing = sorted(a for a in cited - not_authors if a not in refs)
    assert not missing, f"cited but not in REFERENCES: {missing}"
    print(f"OK: {len(prs.slides)} slides, {len(cited)} cited authors all in references")


if __name__ == "__main__":
    check(build())
