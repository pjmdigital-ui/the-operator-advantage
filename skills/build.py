"""Builds skills/index.html (the skills sales page) from skills/catalog.py.

Run: python3 skills/build.py
"""
import html, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ns = {}
exec(open(os.path.join(HERE, "catalog.py")).read(), ns)
SETS = ns["SETS"]
TOTAL = sum(len(s[3]) for s in SETS)

# Placeholders still to be decided: price and checkout link.
PRICE = "$TBD"
CHECKOUT = "#checkout"

src = open(os.path.join(HERE, "..", "index.html")).read()
_a = src.index("@import")
css = src[_a:src.index("</style>", _a)]

e = html.escape

def set_card(i, key, name, blurb, items):
    rows = "\n".join(
        f'            <li><b>{e(t)}</b><span>{e(d)}</span></li>' for t, d in items)
    return f'''      <article class="oa-set" id="set-{key}">
        <div class="oa-meta"><span class="oa-cadence">{len(items)} skills</span><span>Set {i:02d}</span></div>
        <h3>{e(name)}</h3>
        <p>{e(blurb)}</p>
        <details>
          <summary>See all {len(items)} skills</summary>
          <ul>
{rows}
          </ul>
        </details>
      </article>'''

cards = "\n".join(set_card(i + 1, *s) for i, s in enumerate(SETS))
chips = "".join(f'<li><b>{len(s[3])}</b> {e(s[1])}</li>' for s in SETS)

extra_css = """
/* skills sales page */
.oa .oa-buy{position:relative;background:var(--card);border-radius:16px;padding:30px;box-shadow:0 20px 60px -20px rgba(120,80,255,.45)}
.oa .oa-buy::before{content:"";position:absolute;inset:0;border-radius:16px;padding:1px;background:var(--grad);
  -webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;pointer-events:none}
.oa .oa-buy h2{font-size:22px;text-transform:uppercase;margin-bottom:4px}
.oa .oa-buy .oa-sub{font-size:15px;color:var(--muted);margin-bottom:18px}
.oa .oa-price{font-family:Montserrat,sans-serif;font-weight:800;font-size:44px;line-height:1;margin:6px 0 4px}
.oa .oa-price small{font-size:14px;font-weight:600;color:var(--muted);letter-spacing:.04em;margin-left:6px}
.oa .oa-tick{list-style:none;margin:18px 0 22px;padding:0}
.oa .oa-tick li{position:relative;padding:7px 0 7px 28px;font-size:15.5px;color:var(--ink-2);border-bottom:1px solid var(--line)}
.oa .oa-tick li::before{content:"";position:absolute;left:2px;top:13px;width:12px;height:7px;border-left:2px solid var(--cyan);border-bottom:2px solid var(--cyan);transform:rotate(-45deg)}
.oa .oa-chips{list-style:none;margin:28px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:8px}
.oa .oa-chips li{font-size:13.5px;color:var(--ink-2);border:1px solid var(--line);border-radius:999px;padding:6px 12px;background:rgba(255,255,255,.02)}
.oa .oa-chips b{color:var(--ink);font-weight:700;margin-right:4px}
.oa .oa-sets{background:var(--bg-2);border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:96px 0}
.oa .oa-setgrid{display:grid;grid-template-columns:1fr 1fr;gap:24px;align-items:start}
.oa .oa-set{position:relative;border:1px solid var(--line);border-radius:16px;padding:30px;background:var(--card);overflow:hidden}
.oa .oa-set::before{content:"";position:absolute;left:0;right:0;top:0;height:3px;background:var(--grad)}
.oa .oa-set h3{font-size:24px;text-transform:uppercase;margin-bottom:10px}
.oa .oa-set > p{color:var(--ink-2);font-size:16px}
.oa .oa-set details{margin-top:18px;border-top:1px solid var(--line)}
.oa .oa-set summary{cursor:pointer;list-style:none;padding:14px 0 2px;font-size:14px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--cyan)}
.oa .oa-set summary::-webkit-details-marker{display:none}
.oa .oa-set summary::after{content:" +";}
.oa .oa-set details[open] summary::after{content:" −";}
.oa .oa-set ul{list-style:none;margin:10px 0 0;padding:0}
.oa .oa-set li{padding:10px 0;border-bottom:1px solid var(--line);font-size:15px}
.oa .oa-set li:last-child{border-bottom:0}
.oa .oa-set li b{display:block;font-weight:600}
.oa .oa-set li span{color:var(--muted)}
.oa .oa-faq{padding:96px 0;border-top:1px solid var(--line)}
.oa .oa-faq dl{margin:0;display:grid;grid-template-columns:1fr 1fr;gap:28px 48px}
.oa .oa-faq dt{font-family:Montserrat,sans-serif;font-weight:800;font-size:17px;text-transform:uppercase;margin-bottom:6px}
.oa .oa-faq dd{margin:0;color:var(--ink-2);font-size:16px}
.oa .oa-close .oa-price{margin:0 0 20px}
.oa .oa-hero + .oa-standard{border-top:1px solid var(--line)}
.oa .oa-bar a.oa-link{white-space:nowrap}
@media (max-width:880px){
  .oa .oa-setgrid,.oa .oa-faq dl{grid-template-columns:1fr}
  .oa .oa-sets,.oa .oa-faq{padding:64px 0}
  .oa .oa-set{padding:24px}
  .oa .oa-bar a.oa-link{font-size:13px;padding:8px 12px}
}
"""

LOGO_ICON = "https://files.leadconnectorhq.com/file/6b15de389edb6365998ff2ac/oa-logo-icon.png"
LOGO_FULL = "https://files.leadconnectorhq.com/file/6b15de38ca0ce3ac60b73f98/oa-logo-full.webp"

page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Operator Skills Library | {TOTAL} Claude skills</title>
<meta name="description" content="{TOTAL} Claude skills for marketing, copy, strategy and building: Todd Brown's E5 Method, persuasion, funnels, GoHighLevel and courses.">
<link rel="icon" href="{LOGO_ICON}">
<style>html,body{{margin:0;padding:0;background:#04040e}}</style>
</head>
<body>

<!-- ============================================================
     OA:BEGIN  — copy from here down to OA:END into a GoHighLevel
     "Custom Code" / "Custom HTML" element. Generated by skills/build.py:
     edit skills/catalog.py or build.py, not this file.
     ============================================================ -->
<style>
{css.rstrip()}
{extra_css.strip()}
</style>

<div class="oa">
  <header class="oa-bar">
    <div class="oa-wrap">
      <a class="oa-mark" href="#"><img src="{LOGO_ICON}" alt=""><span class="oa-word"><small>The</small>Operator <span class="oa-grad">Advantage</span></span></a>
      <a class="oa-link" href="#oa-buy">Get the library</a>
    </div>
  </header>

  <section class="oa-hero">
    <div class="oa-wrap">
      <div>
        <div class="oa-eyebrow">The Operator Skills Library</div>
        <h1>{TOTAL} Claude skills. <span class="oa-grad">One library.</span></h1>
        <p class="oa-lede">The skills behind our own marketing and build work: research, campaigns, copy, funnels, GoHighLevel and courses. Each one gives Claude a proven process to follow, so you get the same quality of work every time, not whatever the prompt happened to produce.</p>
        <ul class="oa-chips">{chips}</ul>
      </div>

      <div class="oa-buy" id="oa-buy">
        <h2>The complete library</h2>
        <p class="oa-sub">All {TOTAL} skills in {len(SETS)} sets.</p>
        <div class="oa-price">{PRICE}</div>
        <ul class="oa-tick">
          <li>Every skill in all {len(SETS)} sets</li>
          <li>Download one skill or a whole set at once</li>
          <li>Works in Claude and Claude Code</li>
          <li>Use it for your own business and client work</li>
        </ul>
        <a class="oa-btn" href="{CHECKOUT}">Get all {TOTAL} skills</a>
      </div>
    </div>
  </section>

  <section class="oa-standard">
    <div class="oa-wrap">
      <div class="oa-head">
        <div class="oa-eyebrow">Why skills</div>
        <h2>Stop re-explaining the job every time.</h2>
        <p>A skill is a written process Claude loads when the task calls for it: the steps, the rules and the quality bar. You ask for the work; the skill makes sure it is done the right way.</p>
      </div>
      <div class="oa-three">
        <div><div class="oa-n">01</div><h3>Built on real methods</h3><p>Todd Brown's E5 Method, the Weapons of Mass Persuasion framework and the processes we use on live campaigns.</p></div>
        <div><div class="oa-n">02</div><h3>Consistent output</h3><p>The same steps and checks each time, so the work holds up whoever on your team runs it.</p></div>
        <div><div class="oa-n">03</div><h3>Ready to use</h3><p>Add a skill to Claude or Claude Code and ask for the work. No prompt writing needed.</p></div>
      </div>
    </div>
  </section>

  <section class="oa-sets">
    <div class="oa-wrap">
      <div class="oa-head">
        <div class="oa-eyebrow">What's inside</div>
        <h2>{len(SETS)} sets. {TOTAL} skills.</h2>
        <p>Open any set to see every skill in it.</p>
      </div>
      <div class="oa-setgrid">
{cards}
      </div>
    </div>
  </section>

  <section class="oa-faq">
    <div class="oa-wrap">
      <div class="oa-head">
        <div class="oa-eyebrow">Questions</div>
        <h2>Before you buy</h2>
      </div>
      <dl>
        <div><dt>What do I need?</dt><dd>A Claude account that can use skills, or Claude Code.</dd></div>
        <div><dt>How do I get the skills?</dt><dd>After checkout you get access to the members area, where each skill and each set is a download.</dd></div>
        <div><dt>Can I use them for clients?</dt><dd>Yes. The skills are licensed for your own business and your client work.</dd></div>
        <div><dt>Do I need to know how to prompt?</dt><dd>No. You ask for the work in plain language; the skill supplies the process.</dd></div>
      </dl>
    </div>
  </section>

  <section class="oa-close">
    <div class="oa-wrap">
      <img src="{LOGO_FULL}" alt="The Operator Advantage — Think strategically. Leverage technology. Execute relentlessly.">
      <p>All {TOTAL} skills, every set, one purchase.</p>
      <div class="oa-price">{PRICE}</div>
      <a class="oa-btn" href="{CHECKOUT}">Get all {TOTAL} skills</a>
    </div>
  </section>

  <footer class="oa-foot">
    <div class="oa-wrap">
      <span>© <span class="oa-year">2026</span> The Operator Advantage</span>
      <span><a href="/privacy">Privacy</a> · <a href="/terms">Terms</a></span>
    </div>
  </footer>
</div>

<script>
(function () {{
  var y = document.querySelector('.oa .oa-year');
  if (y) y.textContent = new Date().getFullYear();
}})();
</script>
<!-- ============================ OA:END ============================ -->

</body>
</html>
'''
open(os.path.join(HERE, "index.html"), "w").write(page)
print("wrote skills/index.html:", TOTAL, "skills,", len(SETS), "sets")
