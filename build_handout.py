"""Build handout.html and handout.pdf (via headless Edge) from deck.py."""
import html
import re
import subprocess
from pathlib import Path

import deck
from build_pptx import qfd_importance

HERE = Path(__file__).parent
EDGE = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")
by_kind = {}
for sl in deck.SLIDES:
    by_kind.setdefault(sl["kind"], sl)
MARK = re.compile(r"\{([!+?])(.+?)\}")
CLS = {"!": "p", "+": "s", "?": "q"}


def e(t):
    """Escape, then turn slide highlight markup into coloured bold spans."""
    return MARK.sub(lambda m: f'<b class="{CLS[m.group(1)]}">{m.group(2)}</b>', html.escape(t))


def ul(items):
    return "<ul>" + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"


def tbl(head, rows):
    h = "".join(f"<th>{e(c)}</th>" for c in head)
    b = "".join("<tr>" + "".join(f"<td>{e(str(c))}</td>" for c in r) + "</tr>" for r in rows)
    return f"<table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>"


def build():
    t, need, flow, tobe = by_kind["title"], by_kind["need"], by_kind["flow"], by_kind["tobe"]
    swot, road, ev, qfd, conc = by_kind["swot"], by_kind["roadmap"], by_kind["evaluation"], by_kind["qfd"], by_kind["conclusion"]
    resist, comms = by_kind["resist"], by_kind["table"]
    imp = qfd_importance(qfd)
    ranked = sorted(zip(qfd["params"], imp), key=lambda x: -x[1])
    body = f"""
<header>
  <h1>{e(t['title'])}</h1>
  <p class="sub">{e(t['subtitle'])}</p>
  <p class="meta">{e(t['meta'])} · {e(' · '.join(deck.TEAM))}</p>
  <p class="motto">{e(t['motto'])}</p>
  <p><b>Research question:</b> {e(t['question'])}<br><b>Method:</b> {e(t['method'])}</p>
</header>

<h2>At a glance: problem and answer per slide</h2>
<div class="glance">{tbl(["#", "Slide", "Problem / open question", "Our answer"],
     [[str(n), sl['title'], ("{!" if sl['bar'][0][0] == "P" else "{?") + sl['bar'][0][1] + "}", sl['bar'][1][1]]
      for n, sl in enumerate(deck.SLIDES, 1) if sl.get('bar')])}</div>

<h2>1. Case and current process</h2>
<p>A fictional mid-sized engineering company (about 50 people in projects) introduces an AI planning assistant
for its project managers. The tool is the PM-Agent prototype we built in the IPM module. We choose
<b>evolutionary</b> change: {e(need['chosen'][1][0].lower() + need['chosen'][1][1:])}</p>
{tbl(["Step today", "Pain point (case assumption)", "Where AI helps"], [[h, p, a] for h, _, p, a in flow['steps']])}
<p><b>To-be:</b> the agent drafts, Python checks rules and arithmetic, the project manager decides on a computed diff.
{e(tobe['caption'])}</p>

<h2>2. SWOT</h2>
<div class="swot">
  <div><h3>Strengths</h3>{ul(swot['S'])}</div>
  <div><h3>Weaknesses</h3>{ul(swot['W'])}</div>
  <div><h3>Opportunities</h3>{ul(swot['O'])}</div>
  <div><h3>Threats</h3>{ul(swot['T'])}</div>
</div>

<h2>3. Sources of resistance</h2>
{tbl(resist['head'], resist['rows'])}

<h2>4. Success factors and design priorities</h2>
<p>Drivers of corporate culture (Jost 2003) and our action:
{'; '.join(f"<b>{e(n)}</b> {e(label.lower())}: {e(a)}" for n, label, a in by_kind['success']['stats'])}.</p>
<p>QFD importance (weight × relation; weights are our proposal):
{', '.join(f"{e(p)} {v}" for p, v in ranked)}.</p>

<h2>5. Roadmap and action plan</h2>
<p>Kotter's eight steps in three milestones: {', '.join(e(m[0]) for m in road['milestones'])}.</p>
{tbl(road['head'], road['rows'])}

<h2>6. Communication plan</h2>
<p>{e(comms['lead'])}</p>
{tbl(comms['head'], comms['rows'])}

<h2>7. Training, ethics, evaluation</h2>
{tbl(["Stage", "Duration", "Content"], [[f"{n} {h}", d, c] for n, h, d, c in by_kind['training']['stages']])}
<div class="swot">{''.join(f"<div><h3>{e(h)}</h3>{ul(i)}</div>" for h, i in by_kind['ethics']['cards'])}</div>
{tbl(ev['head'], ev['rows'])}
<p><b class="q">{e(ev['caption'])}</b></p>

<h2>8. Conclusion and limits</h2>
{ul([f"{h}: {b}" for h, b in conc['points']])}
<p class="note">{e(conc['limits'])}.</p>
<p><b class="q">Open questions:</b></p>{ul(conc['open'])}

<h2>References</h2>
<ol class="refs">{''.join(f"<li>{e(r)}</li>" for r in deck.REFERENCES)}</ol>
"""
    css = """
@page { size: A4; margin: 16mm 15mm; }
body { font-family: Calibri, Arial, sans-serif; font-size: 10pt; color: #1F2A27; line-height: 1.35; }
h1, h2, h3 { font-family: Cambria, Georgia, serif; color: #23654C; margin: 0; }
h1 { font-size: 20pt; } h2 { font-size: 13pt; margin: 14px 0 6px; } h3 { font-size: 11pt; margin-bottom: 2px; }
.sub { font-size: 12pt; margin: 2px 0; } .meta { color: #5B6B66; margin: 2px 0; }
.motto { font-style: italic; color: #9C5B22; margin: 4px 0 0; }
table { border-collapse: collapse; width: 100%; margin: 4px 0 6px; }
tr { break-inside: avoid; } h2, h3 { break-after: avoid; }
th { background: #23654C; color: #fff; text-align: left; font-weight: 600; }
th, td { padding: 3px 6px; vertical-align: top; border-bottom: 1px solid #E3EFE9; }
tr:nth-child(even) td { background: #F3F8F5; }
.swot { display: grid; grid-template-columns: 1fr 1fr; gap: 6px; margin: 4px 0; }
.swot > div { background: #E3EFE9; border-radius: 6px; padding: 6px 8px; page-break-inside: avoid; }
.swot ul, ul { margin: 2px 0; padding-left: 16px; }
.note { color: #9C5B22; font-weight: 600; }
.glance td, .glance th { font-size: 9pt; padding: 1px 6px; }
.p { color: #B42318; } .s { color: #23654C; } .q { color: #1F5AA6; }
.refs { font-size: 8.5pt; padding-left: 18px; }
"""
    out = HERE / "handout.html"
    out.write_text(f"<!doctype html><html lang='en'><meta charset='utf-8'><title>{e(t['title'])} – Handout</title>"
                   f"<style>{css}</style><body>{body}</body></html>", encoding="utf-8")
    pdf = HERE / "handout.pdf"
    pdf.unlink(missing_ok=True)  # so the size check below cannot pass on a stale file
    subprocess.run([str(EDGE), "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf}", out.as_uri()], check=True, timeout=120)
    assert pdf.exists() and pdf.stat().st_size > 10_000, "Edge did not write the PDF"
    print(f"OK: {pdf.name}, {pdf.stat().st_size // 1024} KB")


if __name__ == "__main__":
    build()
