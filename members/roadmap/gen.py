"""Generate the Skills Roadmap infographics, thumbnails and lesson HTML.

Run: python3 members/roadmap/gen.py
Writes members/roadmap/out/: roadmap-<set>.png, roadmap-full.png, thumb-<set>.png, lesson-<set>.html
Needs Playwright (Node) for the PNGs.
"""
import html, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from data import SETS, MASTER

OUT = os.path.join(HERE, "out")
os.makedirs(OUT, exist_ok=True)
ICON = "https://files.leadconnectorhq.com/file/6b15de389edb6365998ff2ac/oa-logo-icon.png"
GRAD = "linear-gradient(90deg,#b65cff,#7c6bff 55%,#3ab4ff)"
FONT = "@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700;800&family=Inter:wght@400;500;600&display=swap');"
e = lambda s: html.escape(s, quote=True)

BASE_CSS = FONT + f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;background:#05060f;color:#fff;font-family:Inter,Arial,sans-serif}}
.page{{position:relative;padding:64px 64px 56px;background:radial-gradient(800px 500px at 95% 0%,rgba(124,107,255,.28),transparent 60%),radial-gradient(700px 500px at 0% 100%,rgba(58,180,255,.12),transparent 60%)}}
.top{{display:flex;align-items:center;gap:16px;margin-bottom:34px}}
.top img{{width:52px;height:52px}}
.wm{{font:800 20px Montserrat;letter-spacing:.04em;line-height:1.05}}
.wm small{{display:block;font:700 12px Montserrat;letter-spacing:.42em;color:#b9b6d6}}
.wm span{{background:{GRAD};-webkit-background-clip:text;color:transparent}}
.k{{font:700 18px Montserrat;letter-spacing:.24em;text-transform:uppercase;background:{GRAD};-webkit-background-clip:text;color:transparent;margin-bottom:12px}}
h1{{font:800 54px/1.06 Montserrat;letter-spacing:-.01em;margin-bottom:14px}}
.sub{{font-size:22px;line-height:1.45;color:#c9c6e2;max-width:960px;margin-bottom:40px}}
.stage{{position:relative;display:grid;grid-template-columns:76px 1fr;gap:24px;padding-bottom:30px}}
.stage:not(:last-child)::before{{content:"";position:absolute;left:37px;top:76px;bottom:0;width:3px;background:linear-gradient(#7c6bff,rgba(58,180,255,.25))}}
.num{{width:76px;height:76px;border-radius:50%;background:{GRAD};display:flex;align-items:center;justify-content:center;font:800 32px Montserrat;box-shadow:0 0 28px rgba(124,107,255,.45)}}
.card{{background:rgba(255,255,255,.045);border:1px solid rgba(255,255,255,.10);border-radius:18px;padding:22px 26px 24px}}
.card h2{{font:800 27px Montserrat;margin-bottom:6px;display:flex;align-items:baseline;gap:14px;flex-wrap:wrap}}
.card h2 em{{font:700 14px Montserrat;font-style:normal;letter-spacing:.14em;text-transform:uppercase;color:#9fd8ff}}
.card p{{font-size:19px;line-height:1.45;color:#c9c6e2;margin-bottom:16px}}
.chips{{display:flex;flex-wrap:wrap;align-items:center;gap:10px 8px}}
.chip{{font:600 17px Inter;padding:9px 16px;border-radius:999px;background:rgba(124,107,255,.16);border:1px solid rgba(160,140,255,.45);white-space:nowrap}}
.grp{{display:inline-flex;align-items:center;gap:8px;white-space:nowrap}}
.arr{{color:#7c6bff;font:800 20px Montserrat}}
.note{{margin-top:8px;padding:20px 26px;border-radius:16px;border:1px dashed rgba(58,180,255,.55);background:rgba(58,180,255,.07);font-size:19px;line-height:1.5;color:#dcefff}}
.note b{{color:#fff}}
.foot{{margin-top:34px;display:flex;justify-content:space-between;font:600 15px Montserrat;letter-spacing:.12em;text-transform:uppercase;color:#8d8aab}}
"""

def header():
    return f'<div class="top"><img src="{ICON}" alt=""><div class="wm"><small>THE</small>OPERATOR <span>ADVANTAGE</span></div></div>'

def chips(names):
    parts = [f'<span class="grp">{"" if i == 0 else "<span class=arr>→</span>"}<span class="chip">{e(n)}</span></span>' for i, n in enumerate(names)]
    return '<div class="chips">' + "".join(parts) + '</div>'

def infographic_set(s):
    stages = "".join(
        f'<div class="stage"><div class="num">{i}</div><div class="card"><h2>{e(t)}</h2><p>{e(note)}</p>{chips(names)}</div></div>'
        for i, (t, note, names) in enumerate(s["steps"], 1))
    return (f'<html><head><meta charset="utf-8"><style>{BASE_CSS}</style></head><body><div class="page">{header()}'
            f'<div class="k">Skills Roadmap</div><h1>The {e(s["name"])}, Step by Step</h1>'
            f'<div class="sub">{e(s["intro"])}</div>{stages}'
            f'<div class="foot"><span>Run each step in the same Claude chat or project</span><span>operatoradvantage.io</span></div></div></body></html>')

def infographic_master():
    stages = "".join(
        f'<div class="stage"><div class="num">{n}</div><div class="card"><h2>{e(t)} <em>{e(sets)}</em></h2>{chips(names)}</div></div>'
        for n, t, sets, names in MASTER["stages"])
    sc = MASTER["shortcut"].replace("Shortcut:", "<b>Shortcut:</b>", 1)
    return (f'<html><head><meta charset="utf-8"><style>{BASE_CSS}</style></head><body><div class="page">{header()}'
            f'<div class="k">Skills Roadmap</div><h1>{e(MASTER["title"])}</h1><div class="sub">{e(MASTER["sub"])}</div>{stages}'
            f'<div class="note">{sc}<br><b>Turning a book into a course?</b> Follow the Course Skills roadmap: Author Voice Capture → Book Polish → Book to Course → Recording Slide Decks → Speaker Notes Trim → Course Community Program.</div>'
            f'<div class="foot"><span>Run each step in the same Claude chat or project</span><span>operatoradvantage.io</span></div></div></body></html>')

def thumb(s):
    return (f'<html><head><meta charset="utf-8"><style>{FONT}*{{margin:0;box-sizing:border-box}}'
            f'body{{width:1280px;height:720px;overflow:hidden;background:#05060f;color:#fff;font-family:Inter;position:relative}}'
            f'.g{{position:absolute;inset:0;background:radial-gradient(700px 480px at 92% 10%,rgba(124,107,255,.32),transparent 60%),radial-gradient(640px 420px at -5% 115%,rgba(58,180,255,.16),transparent 60%)}}'
            f'.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.03) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.03) 1px,transparent 1px);background-size:64px 64px}}'
            f'.bar{{position:absolute;left:84px;top:96px;width:84px;height:8px;border-radius:4px;background:{GRAD}}}'
            f'.k{{position:absolute;left:84px;top:132px;font:700 28px Montserrat;letter-spacing:.22em;background:{GRAD};-webkit-background-clip:text;color:transparent}}'
            f'.t{{position:absolute;left:84px;right:120px;top:196px;font:800 96px/1.04 Montserrat}}'
            f'.s{{position:absolute;left:84px;right:200px;top:330px;font-size:40px;line-height:1.3;color:#c9c6e2}}'
            f'.dots{{position:absolute;right:84px;bottom:112px;display:flex;gap:14px;align-items:center}}'
            f'.wmk{{position:absolute;left:84px;bottom:92px;display:flex;align-items:center;gap:16px}}.wmk img{{width:60px;height:60px}}.wm{{font:800 24px Montserrat;letter-spacing:.04em;line-height:1.05}}.wm small{{display:block;font:700 14px Montserrat;letter-spacing:.42em;color:#b9b6d6}}.wm span{{background:{GRAD};-webkit-background-clip:text;color:transparent}}'
            f'.dots i{{width:22px;height:22px;border-radius:50%;background:{GRAD}}}.dots b{{width:40px;height:3px;background:#7c6bff}}'
            f'</style></head><body><div class="g"></div><div class="grid"></div><div class="bar"></div><div class="k">START HERE</div>'
            f'<div class="t">Your Skills Roadmap</div><div class="s">Which {e(s["name"])} to use, and in what order</div>'
            f'<div class="wmk"><img src="{ICON}" alt=""><div class="wm"><small>THE</small>OPERATOR <span>ADVANTAGE</span></div></div>'
            f'<div class="dots"><i></i><b></b><i></i><b></b><i></i></div></body></html>')

def lesson(k, s, set_img, full_img):
    steps = "".join(
        f'<li><strong>{e(t)}:</strong> {e(note)} <em>Skills: {e(", ".join(names))}.</em></li>'
        for t, note, names in s["steps"])
    tips = "".join(f"<li>{t}</li>" for t in s["tips"])
    return (
        f'<p>{e(s["intro"])}</p>'
        f'<p><img src="{set_img}" alt="The {e(s["name"])} roadmap" style="max-width:100%;height:auto;border-radius:12px"></p>'
        f'<p><strong>Use them in this order:</strong></p><ol>{steps}</ol>'
        f'<p><strong>Good to know:</strong></p><ul>{tips}</ul>'
        f'<p><strong>One rule makes every path work:</strong> run the steps in the same Claude chat or the same Claude Project, so each skill builds on what the last one produced. If you start a new chat, paste in the brief or the result from the step before.</p>'
        f'<p>&nbsp;</p><p><strong>Where this set fits in the full roadmap</strong></p>'
        f'<p>The seven skill sets work together. Here is the full path from research to a scaled campaign, and which set each step comes from.</p>'
        f'<p><img src="{full_img}" alt="The full Skills Roadmap" style="max-width:100%;height:auto;border-radius:12px"></p>'
        f'<p>Both roadmaps are under <em>Attached files</em> if you want to save or print them.</p>'
        f'<p>Questions? Email <a href="mailto:support@operatoradvantage.io">support@operatoradvantage.io</a>.</p>')

if __name__ == "__main__":
    pages = {"roadmap-full": infographic_master()}
    for k, s in SETS.items():
        pages[f"roadmap-{k}"] = infographic_set(s)
        pages[f"thumb-{k}"] = thumb(s)
    for n, h in pages.items():
        open(os.path.join(OUT, n + ".html"), "w").write(h)
    js = os.path.join(OUT, "_shot.js")
    open(js, "w").write("""const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const n of %s){const t=n.startsWith('thumb');const p=await b.newPage({viewport:{width:t?1280:1200,height:t?720:800}});
await p.goto('file://%s/'+n+'.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:'%s/'+n+'.png',fullPage:!t});await p.close();}await b.close();console.log('shots ok')})();""" % (json.dumps(list(pages)), OUT, OUT))
    subprocess.run(["node", js], check=True)
    for n in pages: os.remove(os.path.join(OUT, n + ".html"))
    os.remove(js)
    # lesson HTML with placeholder image URLs; the publish job swaps in the uploaded URLs
    for k, s in SETS.items():
        open(os.path.join(OUT, f"lesson-{k}.html"), "w").write(lesson(k, s, "{SET_IMG}", "{FULL_IMG}"))
    print("wrote", OUT)
