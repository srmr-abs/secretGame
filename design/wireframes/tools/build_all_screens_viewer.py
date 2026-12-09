#!/usr/bin/env python3
"""Build a single scrollable HTML page (with table of contents) from every
screen SVG in design/wireframes/finalGameFlowchart. The SVGs are only read,
never modified. Re-run after any screen changes:

    python3 -I design/wireframes/tools/build_all_screens_viewer.py
"""
import base64, html, re
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "finalGameFlowchart"
OUT = SRC / "all-screens-scroll-view.html"


def sort_key(p):
    # "2-screen-01-..." before "2-screen-01a-..." before "3-screen-02-..."
    m = re.match(r"(\d+)-screen-(\d+)([a-z]?)", p.name)
    return (int(m.group(1)), m.group(3)) if m else (999, p.name)


screens = []
for f in sorted(SRC.glob("[0-9]*-screen-*.svg"), key=sort_key):
    data = f.read_bytes()
    text = data.decode("utf-8", "replace")
    t = re.search(r"<title>([^<]*)</title>", text)
    vb = re.search(r'viewBox="0 0 (\d+) (\d+)"', text[:600])
    num = re.match(r"\d+-screen-(\w+)-", f.name).group(1)
    w, h = (int(vb.group(1)), int(vb.group(2))) if vb else (640, 360)
    screens.append(dict(
        file=f.name, num=num, title=t.group(1).strip() if t else f.stem,
        w=w, h=h, uri="data:image/svg+xml;base64," + base64.b64encode(data).decode(),
    ))

toc = "\n".join(
    f'<li><a href="#s{i}" data-t="s{i}"><span class="n">{html.escape(s["num"])}</span>'
    f'<span class="t">{html.escape(s["title"])}</span></a></li>'
    for i, s in enumerate(screens, 1))

sections = "\n".join(
    f'''<section id="s{i}">
  <header><span class="badge">Screen {html.escape(s["num"])}</span><h2>{html.escape(s["title"])}</h2>
  <span class="file">{html.escape(s["file"])}</span></header>
  <img src="{s["uri"]}" width="{s["w"]}" height="{s["h"]}" alt="{html.escape(s["title"])}" loading="lazy">
</section>''' for i, s in enumerate(screens, 1))

page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ABS Treasure Hunt - All Screens</title>
<style>
*{{box-sizing:border-box}}
html{{scroll-behavior:smooth;scroll-padding-top:16px}}
body{{margin:0;background:#14110d;color:#f1e6cf;font-family:"DejaVu Sans",Arial,sans-serif;display:flex}}
nav{{position:sticky;top:0;align-self:flex-start;height:100vh;width:290px;flex:none;overflow:auto;
  background:#1e1a15;border-right:1px solid #ffd84a55;padding:18px 14px}}
nav h1{{font-size:15px;color:#ffd84a;margin:0 0 4px}}
nav p{{font-size:11px;color:#cfc0a0;margin:0}}
.nav-heading{{display:flex;align-items:flex-start;justify-content:space-between;gap:8px;margin-bottom:14px}}
.sidebar-toggle{{flex:none;width:30px;height:28px;border:1px solid #ffd84a88;border-radius:7px;background:#2d261d;
  color:#ffd84a;font:700 18px/1 Arial,sans-serif;cursor:pointer}}
.sidebar-toggle:hover{{background:#3a2f1c}}
.sidebar-toggle:focus-visible{{outline:2px solid #ffd84a;outline-offset:2px}}
nav ol{{list-style:none;margin:0;padding:0}}
nav a{{display:flex;gap:10px;align-items:center;padding:8px 10px;margin-bottom:3px;border-radius:8px;
  color:#f1e6cf;text-decoration:none;font-size:13px;border:1px solid transparent}}
nav a:hover{{background:#2d261d}}
nav a.on{{background:#3a2f1c;border-color:#ffd84a99;color:#ffd84a}}
nav .n{{flex:none;min-width:30px;text-align:center;font-weight:700;font-size:11px;background:#c8861a;
  color:#fff;border-radius:10px;padding:2px 6px}}
main{{flex:1;min-width:0;padding:28px 36px 80px}}
main>h1{{margin:0 0 4px;font-size:24px;color:#ffd84a}}
main>p{{margin:0 0 28px;color:#cfc0a0;font-size:14px}}
section{{max-width:1100px;margin:0 auto 44px}}
section header{{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;margin-bottom:10px}}
.badge{{background:#2f6fc0;color:#fff;font-size:12px;font-weight:700;border-radius:12px;padding:3px 10px}}
h2{{margin:0;font-size:19px}}
.file{{margin-left:auto;font-size:11px;color:#8f8470}}
section img{{display:block;width:100%;height:auto;border-radius:10px;border:1px solid #ffd84a55;
  box-shadow:0 8px 30px #0008;background:#000}}
body.nav-collapsed nav{{width:68px;padding:14px 8px}}
body.nav-collapsed .nav-heading{{justify-content:center}}
body.nav-collapsed .nav-heading>div{{display:none}}
body.nav-collapsed nav a{{justify-content:center;padding-left:4px;padding-right:4px}}
body.nav-collapsed nav .t{{display:none}}
.top{{position:fixed;right:22px;bottom:22px;background:#c8861a;color:#fff;text-decoration:none;
  font-weight:700;font-size:13px;border-radius:20px;padding:9px 16px;box-shadow:0 4px 14px #0008}}
@media(max-width:820px){{body{{display:block}}nav{{position:static;height:auto;width:auto}}main{{padding:18px}}
  body.nav-collapsed nav{{width:auto;padding:10px 14px}}
  body.nav-collapsed .nav-heading{{justify-content:flex-end;margin:0}}
  body.nav-collapsed nav ol{{display:none}}}}
@media print{{nav,.top{{display:none}}body{{background:#fff;color:#000}}section{{break-inside:avoid}}}}
</style></head><body>
<nav id="top">
<div class="nav-heading"><div><h1>ABS Treasure Hunt</h1><p>Final game flow - {len(screens)} screens</p></div>
  <button class="sidebar-toggle" id="sidebarToggle" type="button" aria-controls="screenNav" aria-expanded="true" aria-label="Collapse sidebar" title="Collapse sidebar">&laquo;</button>
</div>
<ol id="screenNav">
{toc}
</ol></nav>
<main>
<h1>All Screens - Final Game Flow</h1>
<p>Scroll to see every screen in order, or use the contents list to jump to one.</p>
{sections}
</main>
<a class="top" href="#top">&uarr; Contents</a>
<script>
const links=[...document.querySelectorAll('nav a')];
const screens=[...document.querySelectorAll('main section')];
const sidebarToggle=document.querySelector('#sidebarToggle');
links.forEach(link=>{{
  const label=link.querySelector('.t')?.textContent.trim();
  if(label){{link.setAttribute('aria-label',label);link.title=label;}}
}});
sidebarToggle.addEventListener('click',()=>{{
  const collapsed=document.body.classList.toggle('nav-collapsed');
  sidebarToggle.setAttribute('aria-expanded',String(!collapsed));
  sidebarToggle.setAttribute('aria-label',collapsed?'Expand sidebar':'Collapse sidebar');
  sidebarToggle.title=collapsed?'Expand sidebar':'Collapse sidebar';
  sidebarToggle.innerHTML=collapsed?'&raquo;':'&laquo;';
}});
const io=new IntersectionObserver(es=>{{es.forEach(e=>{{if(e.isIntersecting){{
  links.forEach(l=>l.classList.toggle('on',l.dataset.t===e.target.id));
  const a=document.querySelector('nav a.on');if(a)a.scrollIntoView({{block:'nearest'}});}}}})}},
  {{rootMargin:'-20% 0px -70% 0px'}});
screens.forEach(s=>io.observe(s));
</script></body></html>'''
OUT.write_text(page, encoding="utf-8")
print(f"wrote {OUT} ({len(screens)} screens, {OUT.stat().st_size//1024} KB)")
