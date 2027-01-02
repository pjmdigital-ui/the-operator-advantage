"""Builds the sales pages (All Skills: index.html, E5: e5.html), their thank-you pages, privacy and terms.
All Skills pages: skills/index.html (sales page, from sales-letter.md)
and skills/thank-you.html (after checkout, from thank-you.md).

Run: python3 skills/build.py
Edit the copy in sales-letter.md; edit layout and styles here.
"""
import html, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
CHECKOUT = "https://buy.stripe.com/4gM9AU6X15Ua7DF6bM0ZW0d"  # Stripe payment link; must add the `all-skills` tag
E5_CHECKOUT = "https://buy.stripe.com/cNi3cw1CH2HYgab1Vw0ZW0e"  # $97 Stripe payment link for the E5 Skills; must add the `e5-skills` tag
CE_CHECKOUT = "https://buy.stripe.com/5kQ3cweptciy8HJ0Rs0ZW0f"
SUPPORT = "support@operatoradvantage.io"
LOGO_ICON = "https://files.leadconnectorhq.com/file/6b15de389edb6365998ff2ac/oa-logo-icon.png"
LOGO_FULL = "https://files.leadconnectorhq.com/file/6b15de38ca0ce3ac60b73f98/oa-logo-full.webp"
PHOTO = "https://files.leadconnectorhq.com/file/6b15fe10671301f3092dcc0d/paul-mascetta-headshot.jpg"

TRUST = ('<span class="oa-trust">'
  '<span class="oa-secure"><svg width="13" height="15" viewBox="0 0 13 15" aria-hidden="true"><rect x="1" y="6.5" width="11" height="8" rx="1.6" fill="currentColor"/><path d="M3.5 6.5V4.5a3 3 0 0 1 6 0v2" fill="none" stroke="currentColor" stroke-width="1.7"/></svg>Secure checkout powered by Stripe</span>'
  '<span class="oa-cards" aria-label="We accept Visa, Mastercard, American Express and Discover">'
  '<svg viewBox="0 0 38 24" width="38" height="24"><rect x=".5" y=".5" width="37" height="23" rx="3.5" fill="#fff" stroke="#d6d4e4"/><text x="19" y="16.2" text-anchor="middle" font-family="Arial,sans-serif" font-size="10.5" font-weight="900" font-style="italic" fill="#1a1f71">VISA</text></svg>'
  '<svg viewBox="0 0 38 24" width="38" height="24"><rect x=".5" y=".5" width="37" height="23" rx="3.5" fill="#fff" stroke="#d6d4e4"/><circle cx="15.5" cy="12" r="6.5" fill="#eb001b"/><circle cx="22.5" cy="12" r="6.5" fill="#f79e1b"/><path d="M19 6.5a6.5 6.5 0 0 1 0 11a6.5 6.5 0 0 1 0-11z" fill="#ff5f00"/></svg>'
  '<svg viewBox="0 0 38 24" width="38" height="24"><rect x=".5" y=".5" width="37" height="23" rx="3.5" fill="#2e77bc" stroke="#2e77bc"/><text x="19" y="15.6" text-anchor="middle" font-family="Arial,sans-serif" font-size="9" font-weight="900" fill="#fff">AMEX</text></svg>'
  '<svg viewBox="0 0 38 24" width="38" height="24"><rect x=".5" y=".5" width="37" height="23" rx="3.5" fill="#fff" stroke="#d6d4e4"/><text x="17" y="15" text-anchor="middle" font-family="Arial,sans-serif" font-size="6.4" font-weight="700" fill="#231f20">DISC<tspan fill="#f58220">O</tspan>VER</text></svg>'
  '</span></span>')

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"\[([^\]]+)\]\((/[^)\s]*|https?://[^)\s]+)\)", r'<a href="\2">\1</a>', s)
    s = s.replace("<b>[CONFIRM", '<b class="oa-confirm-in">[CONFIRM')
    return s.replace(" → ", " → ").replace("&gt;", "&gt;")

def blocks(text):
    """Split into blocks of consecutive non-blank lines."""
    out, cur = [], []
    for line in text.strip().split("\n"):
        if line.strip():
            cur.append(line.rstrip())
        elif cur:
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out

def parse(name, checkout=None):
    checkout = checkout or CHECKOUT
    md = open(os.path.join(HERE, name)).read()
    parts = md.split("\n---\n")
    letter, footer = parts[1], parts[2]
    # set values from the value stack, e.g. "- **The E5 Skills:** ... | $497"
    set_values = dict(re.findall(r"^- \*\*(.+?):\*\*.*\| (\$[\d,]+)\s*$", letter, re.M))
    hero, body, banner = [], [], ""
    seen_h1 = False
    in_set = False
    in_hero = True
    bl = blocks(letter)
    skill_re = r"\d+\. \*\*(.+?):\*\*\s*(.*)"
    for i, b in enumerate(bl):
        first = b[0]
        if first.startswith("> "):
            banner = inline(first[2:]); continue
        if in_hero:
            if first.startswith("**") and first.endswith("**") and not seen_h1:
                hero.append(f'<div class="oa-eyebrow">{inline(first[2:-2])}</div>'); continue
            if first.startswith("# "):
                seen_h1 = True
                long_h1 = ' class="oa-long"' if len(first) > 112 else ''  # very long headlines get a smaller size
                hero.append(f'<h1{long_h1}>{inline(first[2:])}</h1>'); continue
            if first.startswith("### ") and seen_h1:
                hero.append(f'<p class="oa-lede">{inline(first[4:])}</p>'); in_hero = False; continue
        if first.startswith("## "):
            body.append(f'<h2>{inline(first[3:])}</h2>')
        elif first.startswith("### "):
            t = first[4:]
            m = re.match(r"(.*?)\s*\((\d+ Skills)\)$", t)
            if m:
                val = set_values.get(m.group(1).strip())
                val_html = f'<em class="oa-setval">{val} value</em>' if val else ''
                body.append(f'<div class="oa-setbox"><h3 class="oa-set-h"><span>{inline(m.group(1))}</span><small>{m.group(2)}{val_html}</small></h3>')
                in_set = True
            elif i + 1 < len(bl) and all(re.match(skill_re, l) for l in bl[i + 1]):
                # a plain "### Stage" heading over a list of "N. **Skill:** ..." becomes a set box too
                n = len(bl[i + 1])
                body.append(f'<div class="oa-setbox"><h3 class="oa-set-h"><span>{inline(t)}</span><small>{n} Skill{"s" if n > 1 else ""}</small></h3>')
                in_set = True
            else:
                body.append(f'<h3>{inline(t)}</h3>')
        elif re.match(r"\d+\. ", first):
            if in_set:
                items = ""
                for l in b:
                    mm = re.match(r"\d+\. \*\*(.+?):\*\*\s*(.*)", l)
                    d = mm.group(2); d = d[:1].upper() + d[1:]
                    items += f"<li><b>{inline(mm.group(1))}</b><span>{inline(d)}</span></li>"
                start = int(re.match(r"(\d+)\.", first).group(1))
                reset = f' style="counter-reset:n {start - 1}"' if start > 1 else ''
                body.append(f'<ol class="oa-skills"{reset}>{items}</ol></div>')
                in_set = False
            else:
                items = "".join(f"<li>{inline(re.sub(r'^\d+\. ', '', l))}</li>" for l in b)
                body.append(f'<ol class="oa-ol">{items}</ol>')
        elif first.startswith("- "):
            rows, total = "", 0
            for l in b:
                item, _, val = l[2:].rpartition(" | ")
                if not item: item, val = l[2:], ""
                if val.startswith("$"): total += int(val[1:].replace(",", ""))
                rows += f'<li><span class="oa-item">{inline(item)}</span><span class="oa-val">{inline(val)}</span></li>'
            nxt = bl[i+1][0] if i+1 < len(bl) else ""
            if any(" | " in l for l in b) or nxt.startswith("Regular price:"):  # stack box: closed by the "Total value" or "Regular price" block
                body.append(f'<div class="oa-stackbox"><ul class="oa-stack">{rows}</ul>')
                stack_total = total
            else:
                body.append(f'<div class="oa-stackbox"><ul class="oa-stack">{rows}</ul></div>')
        elif first.startswith("Total value:"):
            stated = int(re.sub(r"[^0-9]", "", first))
            assert stated == stack_total, f"Total value {stated} != sum of items {stack_total}"
            today = b[1].split(":", 1)[1].strip()
            price, _, note = today.partition(",")
            body.append(f'<div class="oa-total"><span>Total value</span><s>{inline(first.split(":",1)[1].strip())}</s></div>'
                        f'<div class="oa-today"><span>Your price today</span><b>{inline(price)}</b><small>{inline(note.strip())}</small></div></div>')
        elif first.startswith("Regular price:"):
            regular = first.split(":", 1)[1].strip()
            today = b[1].split(":", 1)[1].strip()
            price, _, note = today.partition(",")
            body.append(f'<div class="oa-total"><span>Regular price</span><s>{inline(regular)}</s></div>'
                        f'<div class="oa-today"><span>Your price today</span><b>{inline(price)}</b><small>{inline(note.strip())}</small></div></div>')
        elif re.match(r"^\[ .+ \]\((https?://\S+)\)$", first):  # button with its own checkout link
            mm = re.match(r"^\[ (.+) \]\((https?://\S+)\)$", first)
            body.append(f'<p class="oa-cta"><a class="oa-btn" href="{mm.group(2)}">{inline(mm.group(1))}</a>{TRUST}</p>')
        elif first.startswith("[ ") and first.endswith(" ]"):
            body.append(f'<p class="oa-cta"><a class="oa-btn" href="{checkout}">{inline(first[2:-2])}</a>{TRUST}</p>')
        elif first.startswith("**[CONFIRM"):
            body.append(f'<p class="oa-confirm">{inline(first[2:-2])}</p>')
        elif first.startswith("From the desk of"):
            body.append(f'<div class="oa-desk"><img class="oa-photo" src="{PHOTO}" alt="Paul Mascetta" width="72" height="72"><p>{"<br>".join(inline(l) for l in b)}</p></div>')
        elif first.startswith("**P.") or first.startswith("**P.P."):
            body.append(f'<p class="oa-ps">{"<br>".join(inline(l) for l in b)}</p>')
        elif first == "Paul Mascetta":
            body.append(f'<div class="oa-sig"><img class="oa-photo" src="{PHOTO}" alt="" width="64" height="64"><span>{inline(first)}</span></div>')
        else:
            body.append(f'<p>{"<br>".join(inline(l) for l in b)}</p>')

    foot = "<br>".join(inline(l) for b in blocks(footer) for l in b)
    foot = foot.replace("support@operatoradvantage.io", '<a href="mailto:support@operatoradvantage.io">support@operatoradvantage.io</a>')
    return banner, hero, body, foot


src = open(os.path.join(HERE, "..", "index.html")).read()
_a = src.index("@import")
css = src[_a:src.index("</style>", _a)]

extra_css = """
/* all-skills sales letter */
.oa .oa-bar a.oa-link{white-space:nowrap}
.oa .oa-hero{padding:40px 0 56px;text-align:center}
.oa .oa-hero .oa-wrap{display:block;max-width:920px}
.oa .oa-hero h1{font-size:clamp(30px,4.2vw,50px);line-height:1.12;margin:18px auto 20px;text-wrap:balance}
.oa .oa-hero h1.oa-long{font-size:clamp(22px,3.4vw,42px);line-height:1.15}
.oa .oa-hero .oa-lede{text-wrap:balance}
.oa .oa-hero .oa-lede{margin:0 auto;font-size:20px;max-width:36em}
.oa .oa-hero .oa-eyebrow{justify-content:center}
.oa .oa-letter{padding:72px 0 96px;background:#ffffff;
  --ink:#0b0a1f;--ink-2:#33314a;--muted:#5e5b78;--line:rgba(11,10,31,.12);--card:#f6f5fc;--cyan:#0a84b8;color:var(--ink)}
.oa .oa-letter .oa-btn{color:#fff}
.oa .oa-setval{font-style:normal;margin-left:12px;padding:4px 10px;border-radius:999px;background:var(--grad);color:#fff;font-family:Montserrat,sans-serif;font-weight:800;letter-spacing:.06em}
.oa .oa-letter .oa-wrap > h2:first-child{border-top:0;margin-top:0;padding-top:0}
.oa .oa-letter .oa-wrap{max-width:760px}
.oa .oa-letter p{color:var(--ink-2);font-size:18px;line-height:1.7;margin:0 0 20px}
.oa .oa-letter p b,.oa .oa-letter li b{color:var(--ink)}
.oa .oa-letter h2{font-size:clamp(24px,3vw,32px);text-transform:uppercase;margin:56px 0 20px;padding-top:28px;border-top:1px solid var(--line)}
.oa .oa-letter h3{font-size:20px;text-transform:uppercase;margin:44px 0 12px}
.oa .oa-letter .oa-set-h{display:flex;align-items:baseline;justify-content:space-between;gap:16px;padding-bottom:10px;border-bottom:2px solid transparent;border-image:var(--grad) 1}
.oa .oa-letter .oa-set-h small{font-family:Inter,sans-serif;font-size:13px;font-weight:600;letter-spacing:.12em;color:var(--cyan);white-space:nowrap}
.oa .oa-desk{display:flex;align-items:center;gap:18px;margin:0 0 28px}
.oa .oa-desk p{font-size:15px!important;color:var(--muted)!important;margin:0!important}
.oa .oa-photo{width:72px;height:72px;border-radius:50%;object-fit:cover;flex:none;box-shadow:0 0 0 3px #fff,0 0 0 5px #7b6bff}
.oa .oa-ol{list-style:none;counter-reset:n;margin:8px 0 24px;padding:0}
.oa .oa-ol li{counter-increment:n;position:relative;padding:12px 0 12px 46px;border-bottom:1px solid var(--line);color:var(--ink-2);font-size:16.5px;line-height:1.6}
.oa .oa-ol li::before{content:counter(n,decimal-leading-zero);position:absolute;left:0;top:13px;font-family:Montserrat,sans-serif;font-weight:800;font-size:14px;background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent}
.oa .oa-stack{list-style:none;margin:8px 0 28px;padding:26px 28px;background:var(--card);border:1px solid var(--line);border-radius:16px}
.oa .oa-stack li{position:relative;padding:10px 0 10px 30px;border-bottom:1px solid var(--line);color:var(--ink-2);font-size:16.5px}
.oa .oa-stack li:last-child{border-bottom:0}
.oa .oa-stack li::before{content:"";position:absolute;left:3px;top:17px;width:12px;height:7px;border-left:2px solid var(--cyan);border-bottom:2px solid var(--cyan);transform:rotate(-45deg)}
.oa .oa-cta{text-align:center;margin:36px 0 40px!important}
.oa .oa-trust{display:flex;flex-direction:column;align-items:center;gap:10px;margin-top:16px}
.oa .oa-secure{display:inline-flex;align-items:center;gap:7px;font-size:13.5px;font-weight:600;color:var(--muted)}
.oa .oa-cards{display:inline-flex;gap:6px}
.oa .oa-cards svg{display:block}
.oa .oa-cta .oa-btn{width:auto;max-width:100%;padding:20px 36px;font-size:16px;box-shadow:0 16px 40px -16px rgba(123,107,255,.65)}
.oa .oa-confirm{border:2px dashed #f5b942;border-radius:12px;padding:16px 18px;color:#f5d48a!important;background:rgba(245,185,66,.06)}
.oa .oa-letter .oa-confirm-in{color:#f5d48a;background:rgba(245,185,66,.10);outline:1px dashed #f5b942;padding:0 4px;border-radius:4px}
.oa .oa-banner{background:var(--grad);color:#fff;text-align:center;font-size:15px;padding:11px 0;line-height:1.45}
.oa .oa-banner b{font-weight:700}
.oa .oa-setbox{width:min(1072px,calc(100vw - 48px));position:relative;left:50%;transform:translateX(-50%);margin:32px 0;padding:30px 34px 22px;background:var(--card);border:1px solid var(--line);border-radius:18px;overflow:hidden;box-shadow:0 10px 30px -18px rgba(11,10,31,.25)}
.oa .oa-setbox::before{content:"";position:absolute;left:0;right:0;top:0;height:3px;background:var(--grad)}
.oa .oa-letter .oa-setbox .oa-set-h{margin:0 0 12px;font-size:22px}
.oa .oa-letter .oa-setbox > p{font-size:16.5px;margin-bottom:12px;max-width:52em}
.oa .oa-skills{list-style:none;counter-reset:n;margin:8px 0 0;padding:0;display:grid;grid-template-columns:1fr 1fr;column-gap:36px}
.oa .oa-skills li{counter-increment:n;position:relative;padding:14px 0 14px 40px;border-top:1px solid var(--line);font-size:15px;line-height:1.55;color:var(--muted)}
.oa .oa-skills li::before{content:counter(n,decimal-leading-zero);position:absolute;left:0;top:15px;font-family:Montserrat,sans-serif;font-weight:800;font-size:13px;background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent}
.oa .oa-skills li b{display:block;color:var(--ink);font-weight:600;font-size:16px;margin-bottom:2px}
.oa .oa-stackbox{margin:8px 0 28px;background:var(--card);border:1px solid var(--line);border-radius:16px;overflow:hidden}
.oa .oa-stackbox .oa-stack{margin:0;padding:14px 28px;background:none;border:0;border-radius:0}
.oa .oa-stack li{display:flex;justify-content:space-between;gap:16px}
.oa .oa-stack .oa-val{font-family:Montserrat,sans-serif;font-weight:700;color:var(--ink);white-space:nowrap}
.oa .oa-total,.oa .oa-today{display:flex;justify-content:space-between;align-items:baseline;gap:16px;padding:16px 28px;border-top:1px solid var(--line)}
.oa .oa-total span,.oa .oa-today span{font-family:Montserrat,sans-serif;font-weight:800;text-transform:uppercase;font-size:15px;letter-spacing:.04em}
.oa .oa-total s{font-family:Montserrat,sans-serif;font-weight:800;font-size:22px;color:var(--muted)}
.oa .oa-today{background:rgba(123,107,255,.09)}
.oa .oa-today b{font-family:Montserrat,sans-serif;font-weight:800;font-size:40px;line-height:1;background:var(--grad);-webkit-background-clip:text;background-clip:text;color:transparent;margin-left:auto}
.oa .oa-today small{color:var(--muted);font-size:14px;white-space:nowrap}
.oa .oa-sig{display:flex;align-items:center;gap:16px;margin:4px 0 24px}
.oa .oa-sig span{font-family:Montserrat,sans-serif;font-weight:800;font-size:22px;color:var(--ink)}
.oa .oa-sig .oa-photo{width:64px;height:64px}
.oa .oa-ps{font-size:17px!important}
.oa .oa-close p{margin-bottom:0}
@media (max-width:880px){
  .oa .oa-hero{padding:28px 0 40px}
  .oa .oa-letter{padding:48px 0 64px}
  .oa .oa-letter p{font-size:17px}
  .oa .oa-bar a.oa-link{font-size:13px;padding:8px 12px}
  .oa .oa-cta .oa-btn{padding:18px 20px;font-size:14px}
  .oa .oa-skills{grid-template-columns:1fr}
  .oa .oa-letter .oa-set-h{flex-direction:column;align-items:flex-start;gap:8px}
  .oa .oa-setval{margin-left:8px}
  .oa .oa-hero .oa-eyebrow::before{display:none}
  .oa .oa-hero .oa-eyebrow{font-size:11px;letter-spacing:.1em;line-height:1.5}
  .oa .oa-hero h1{font-size:26px;line-height:1.15;margin:14px auto 16px}
  .oa .oa-hero h1.oa-long{font-size:22px}
  .oa .oa-hero .oa-lede{font-size:18px}
  .oa .oa-setbox{padding:24px 20px 14px}
  .oa .oa-banner{font-size:13.5px}
  .oa .oa-stackbox .oa-stack,.oa .oa-total,.oa .oa-today{padding-left:18px;padding-right:18px}
  .oa .oa-today{flex-wrap:wrap}
  .oa .oa-today b{font-size:32px}
}
"""

def render(out, title, desc, banner, hero, body, foot, top_link):
    page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="icon" href="{LOGO_ICON}">
<style>html,body{{margin:0;padding:0;background:#04040e}}</style>
</head>
<body>

<!-- ============================================================
     OA:BEGIN  — copy from here down to OA:END into a GoHighLevel
     "Custom Code" / "Custom HTML" element. Generated by skills/build.py
     from a .md file in skills/: edit those, not this file.
     ============================================================ -->
<style>
{css.rstrip()}
{extra_css.strip()}
</style>

<div class="oa">
  <header class="oa-bar">
    <div class="oa-wrap">
      <a class="oa-mark" href="#"><img src="{LOGO_ICON}" alt=""><span class="oa-word"><small>The</small>Operator <span class="oa-grad">Advantage</span></span></a>
      {top_link}
    </div>
  </header>

  {f'<div class="oa-banner"><div class="oa-wrap">{banner}</div></div>' if banner else ''}

  <section class="oa-hero">
    <div class="oa-wrap">
      {chr(10).join("      " + h for h in hero).strip()}
    </div>
  </section>

  <section class="oa-letter">
    <div class="oa-wrap">
{chr(10).join("      " + x for x in body)}
    </div>
  </section>

  <section class="oa-close">
    <div class="oa-wrap">
      <img src="{LOGO_FULL}" alt="The Operator Advantage — Think strategically. Leverage technology. Execute relentlessly.">
      <p>{foot}</p>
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
    open(os.path.join(HERE, out), "w").write(page)
    print("wrote skills/" + out + ":", len(body), "blocks")


render("index.html", "The Operator Advantage All Skills | 82 Claude skills",
       "Transform Claude into your personal marketing strategist, copywriter, funnel architect and course creator: 82 Claude skills, plus every new skill released later.",
       *parse("sales-letter.md"), f'<a class="oa-link" href="{CHECKOUT}">Get all 82 skills</a>')
render("thank-you.html", "You're in | The Operator Advantage All Skills",
       "How to get your Operator Advantage skills into Claude.",
       *parse("thank-you.md"), f'<a class="oa-link" href="mailto:{SUPPORT}">Get help</a>')
render("e5.html", "The Operator Advantage E5 Skills | 17 Claude skills for $97",
       "The 17 Claude skills that build your whole E5 campaign with you, from research to scale, for one payment of $97.",
       *parse("e5-sales-letter.md", E5_CHECKOUT), f'<a class="oa-link" href="{E5_CHECKOUT}">Get the E5 skills</a>')
render("e5-thank-you.html", "You're in | The Operator Advantage E5 Skills",
       "How to get your E5 skills into Claude.",
       *parse("e5-thank-you.md"), f'<a class="oa-link" href="mailto:{SUPPORT}">Get help</a>')
render("content-engine.html", "The Operator Advantage Content Engine Skills | 13 Claude skills for $97",
       "13 Claude skills that run your YouTube content engine: topic research, edits with zooms and B-roll, Shorts, carousels, Substack, Medium and blog posts, for one payment of $97.",
       *parse("content-engine-sales-letter.md", CE_CHECKOUT), f'<a class="oa-link" href="{CE_CHECKOUT}">Get the skills</a>')
render("content-engine-thank-you.html", "You're in | The Operator Advantage Content Engine Skills",
       "How to get your Content Engine skills into Claude.",
       *parse("content-engine-thank-you.md"), f'<a class="oa-link" href="mailto:{SUPPORT}">Get help</a>')
render("holiday.html", "Holiday Bonus Event | The Operator Advantage Skills",
       "Get any Operator Advantage skill package at its regular price for a limited time and get four new skill sets free: Offer to Live in a Day, List Revival, Client Support and The Conversion Continuum.",
       *parse("holiday.md"), f'<a class="oa-link" href="{CHECKOUT}">Get All Skills</a>')
# Holiday countdown (Dec 29, 2026 on): CDTIMER / CDBLOCK placeholders in holiday.md.
_CD_END = "2027-01-01T08:00:00Z"  # Thu Dec 31, 2026, midnight Pacific
_hp = os.path.join(HERE, "holiday.html"); _h = open(_hp).read()
_h = _h.replace("CDTIMER", '<span class="oa-cd" data-end="%s"></span>' % _CD_END)
_h = re.sub(r'(<div class="oa-eyebrow">[^<]*</div>)', r'\1\n      <div class="oa-cdhero"><div class="oa-cdlabel">This offer is closing down in</div><div class="oa-cd oa-cdbig oa-cdxl" data-end="%s"><div class="oa-cdu"><b data-u="d">0</b><small>Days</small></div><div class="oa-cdu"><b data-u="h">0</b><small>Hours</small></div><div class="oa-cdu"><b data-u="m">0</b><small>Minutes</small></div><div class="oa-cdu"><b data-u="s">0</b><small>Seconds</small></div></div></div>' % _CD_END, _h, count=1)
_h = re.sub(r"<p>\s*CDBLOCK\s*</p>", '<div class="oa-cdbox"><div class="oa-cdlabel">This offer is closing down in</div><div class="oa-cd oa-cdbig" data-end="%s"><div class="oa-cdu"><b data-u="d">0</b><small>Days</small></div><div class="oa-cdu"><b data-u="h">0</b><small>Hours</small></div><div class="oa-cdu"><b data-u="m">0</b><small>Minutes</small></div><div class="oa-cdu"><b data-u="s">0</b><small>Seconds</small></div></div></div>' % _CD_END, _h)
_h = _h.replace('<div class="oa-banner">', '''<section class="oa-hero oa-closedbox">
    <div class="oa-wrap">
      <div class="oa-eyebrow">THE OPERATOR ADVANTAGE HOLIDAY BONUS EVENT</div>
      <h1>This Offer Has Closed</h1>
      <p class="oa-lede">The Holiday Bonus Event ended Thursday, December 31 at midnight. Thank you to everyone who joined. If you bought during the event, your four bonus skill sets are already in your members area.</p>
      <p><a class="oa-btn" href="https://operatoradvantage.io/all-skills">See My Skill Packages &rarr;</a></p>
    </div>
  </section>

  '''+'<div class="oa-banner">', 1)
_h = _h.replace("</style>\n\n<div class=\"oa\">", """.oa .oa-cdbox{margin:28px 0;padding:20px;border-radius:14px;background:#0b0b1f;color:#fff;text-align:center}
.oa .oa-cdhero{margin:18px auto 26px;padding:18px 16px;max-width:520px;border-radius:16px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.18);color:#fff;text-align:center}
.oa .oa-cdlabel{font-size:14px;letter-spacing:.04em;white-space:nowrap;text-transform:uppercase;opacity:.85;margin-bottom:12px}
.oa .oa-cdbig{display:flex;justify-content:center;gap:12px}
.oa .oa-cdu{flex:0 1 100px;min-width:0;display:flex;flex-direction:column;align-items:center}
.oa .oa-cdu b{display:block;width:100%;box-sizing:border-box;padding:14px 4px;border-radius:12px;background:linear-gradient(135deg,#7c3aed,#2563eb);color:#fff;font-family:Montserrat,Arial,sans-serif;font-weight:800;font-size:44px;line-height:1}
.oa .oa-cdu small{margin-top:8px;font-size:13px;letter-spacing:.08em;text-transform:uppercase;opacity:.85}
.oa .oa-cdend{font-weight:700;font-size:20px}
.oa .oa-closedbox{display:none}
html.oa-closed .oa>*:not(.oa-bar):not(.oa-closedbox){display:none!important}
html.oa-closed .oa .oa-closedbox{display:block;min-height:70vh}
html.oa-closed .oa .oa-bar .oa-link{display:none}
@media(max-width:600px){.oa .oa-cdlabel{font-size:12px;letter-spacing:.02em}.oa .oa-cdbig{gap:8px}.oa .oa-cdu b{font-size:30px;padding:12px 2px}.oa .oa-cdu small{font-size:11px;letter-spacing:.04em}}
</style>
<script>
(function(){var E=new Date('2027-01-01T08:00:00Z').getTime();function c(){document.documentElement.classList.add('oa-closed');}if(Date.now()>=E)c();function t(){var n=Date.now();if(n>=E)c();document.querySelectorAll('.oa-cd').forEach(function(e){var d=new Date(e.getAttribute('data-end')).getTime()-n;if(d<=0){e.innerHTML='<span class="oa-cdend">The holiday bonuses have ended.</span>';return;}var s=Math.floor(d/1000),v={d:Math.floor(s/86400),h:Math.floor(s%86400/3600),m:Math.floor(s%3600/60),s:s%60};e.querySelectorAll('[data-u]').forEach(function(x){var k=x.getAttribute('data-u');x.textContent=k==='d'?v.d:('0'+v[k]).slice(-2);});});}t();setInterval(t,1000);})();
</script>

<div class="oa">""", 1)
open(_hp, "w").write(_h)


# ---------- Evergreen 3-day price timer (per visitor, Jan 2027) ----------
# First visit to any of these pages starts one 3-day window (cookie + localStorage, shared across pages).
# During the window: today's prices and the current Stripe links. After it: higher prices and the LATER links.
# LATER links are Stripe payment links at the higher price on the SAME Stripe products (Paul creates them).
EVERGREEN = [
    # file, current price, later price, current link, later link (None until Paul sends it)
    ("index.html", "$297", "$397", CHECKOUT, None),
    ("e5.html", "$97", "$147", E5_CHECKOUT, None),
    ("content-engine.html", "$97", "$147", CE_CHECKOUT, None),
]
_EG_CSS = """.oa .oa-cdhero{margin:18px auto 26px;padding:18px 16px;max-width:520px;border-radius:16px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.18);color:#fff;text-align:center}
.oa .oa-cdlabel{font-size:14px;letter-spacing:.04em;white-space:nowrap;text-transform:uppercase;opacity:.85;margin-bottom:12px}
.oa .oa-cdbig{display:flex;justify-content:center;gap:12px}
.oa .oa-cdu{flex:0 1 100px;min-width:0;display:flex;flex-direction:column;align-items:center}
.oa .oa-cdu b{display:block;width:100%;box-sizing:border-box;padding:14px 4px;border-radius:12px;background:linear-gradient(135deg,#7c3aed,#2563eb);color:#fff;font-family:Montserrat,Arial,sans-serif;font-weight:800;font-size:44px;line-height:1}
.oa .oa-cdu small{margin-top:8px;font-size:13px;letter-spacing:.08em;text-transform:uppercase;opacity:.85}
.oa .oa-cdnote{margin-top:12px;font-size:14px;opacity:.85}
html.oa-eg-late .oa .oa-cdhero,html.oa-eg-late .oa .oa-eg-hide-late{display:none}
.oa .oa-eg-show-late{display:none}
html.oa-eg-late .oa .oa-eg-show-late{display:inline}
@media(max-width:600px){.oa .oa-cdlabel{font-size:12px;letter-spacing:.02em}.oa .oa-cdbig{gap:8px}.oa .oa-cdu b{font-size:30px;padding:12px 2px}.oa .oa-cdu small{font-size:11px;letter-spacing:.04em}}
"""
_EG_JS = """<script>
(function(){var K='oa_eg_deadline',D=72*3600*1000,now=Date.now(),dl=0;
function rc(){var m=document.cookie.match(/(?:^|; )oa_eg_deadline=(\\d+)/);return m?+m[1]:0;}
try{dl=rc()||+(localStorage.getItem(K)||0);}catch(e){dl=rc();}
try{var st=new URLSearchParams(location.search).get('oastart');var u=st?Date.parse(st):NaN;if(u>1.7e12){u+=D;if(!dl||u<dl)dl=u;}}catch(e){}
if(!dl){dl=now+D;}
var exp=new Date(dl+400*86400000).toUTCString();document.cookie=K+'='+dl+'; expires='+exp+'; path=/; SameSite=Lax';try{localStorage.setItem(K,String(dl));}catch(e){}
window.OA_EG_DEADLINE=dl;
function late(){var h=document.documentElement;if(h.classList.contains('oa-eg-late'))return;h.classList.add('oa-eg-late');
document.querySelectorAll('.oa-px').forEach(function(e){e.textContent=e.getAttribute('data-later');});
document.querySelectorAll('a[data-later]').forEach(function(a){a.href=a.getAttribute('data-later');});}
function tick(){var d=dl-Date.now();if(d<=0){late();return;}var s=Math.floor(d/1000),v={d:Math.floor(s/86400),h:Math.floor(s%86400/3600),m:Math.floor(s%3600/60),s:s%60};
document.querySelectorAll('.oa-cdhero [data-u]').forEach(function(x){var k=x.getAttribute('data-u');x.textContent=k==='d'?v.d:('0'+v[k]).slice(-2);});}
function go(){tick();setInterval(tick,1000);}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go();})();
</script>
"""
def _evergreen(fname, cur, later, link, later_link):
    fp = os.path.join(HERE, fname); h = open(fp).read()
    a = h.index('<div class="oa">'); z = h.rindex('OA:END')
    body = h[a:z]
    body = body.replace('<span class="oa-val">%s</span>' % cur, '<span class="oa-val">\x00</span>')
    body = re.sub(re.escape(cur) + r'(?! value)', '<span class="oa-px" data-later="%s">%s</span>' % (later, cur), body)
    if fname == "e5.html":
        body = body.replace('<div class="oa-total">', '<div class="oa-total oa-eg-hide-late">', 1)
        body = body.replace('one payment, introductory price', 'one payment<span class="oa-eg-hide-late">, introductory price</span>')
        body = body.replace('The E5 Skills will sell for $147. Right now, one payment', '<span class="oa-eg-hide-late">The E5 Skills will sell for $147. Right now, one</span><span class="oa-eg-show-late">One</span> payment')
    body = body.replace('\x00', cur)
    if later_link:
        body = body.replace('href="%s"' % link, 'href="%s" data-later="%s"' % (link, later_link))
    box = ('<div class="oa-cdhero"><div class="oa-cdlabel">Your price goes up in</div><div class="oa-cd oa-cdbig">'
           '<div class="oa-cdu"><b data-u="d">3</b><small>Days</small></div><div class="oa-cdu"><b data-u="h">00</b><small>Hours</small></div>'
           '<div class="oa-cdu"><b data-u="m">00</b><small>Minutes</small></div><div class="oa-cdu"><b data-u="s">00</b><small>Seconds</small></div></div>'
           '<div class="oa-cdnote">Your price today: %s. After the timer ends: %s.</div></div>' % (cur, later))
    body, n = re.subn(r'(<div class="oa-eyebrow">[^<]*</div>)', lambda m: m.group(1) + '\n      ' + box, body, count=1)
    assert n == 1, fname + ": no eyebrow"
    h = h[:a] + body + h[z:]
    h = h.replace('</style>\n\n<div class="oa">', _EG_CSS + '</style>\n' + _EG_JS + '\n<div class="oa">', 1)
    open(fp, "w").write(h)
    print("evergreen timer:", fname, "later link" if later_link else "NO LATER LINK YET (do not publish)")
for _e in EVERGREEN: _evergreen(*_e)

render("privacy.html", "Privacy Policy | The Operator Advantage",
       "How The Operator Advantage collects, uses and protects your information.",
       *parse("privacy.md"), '<a class="oa-link" href="/">Subscribe</a>')
render("terms.html", "Terms of Use | The Operator Advantage",
       "The terms for using The Operator Advantage site, newsletter and products.",
       *parse("terms.md"), '<a class="oa-link" href="/">Subscribe</a>')


# ---------------------------------------------------------------- AI Operator archive
# Index at /ai-operator, one page per issue at /ai-operator-<n>, built from the sent
# email HTML in emails/. Add a new issue by adding a line to ISSUES.
ISSUES = [  # (number, date, subject without the [The Operator Advantage] prefix, email file)
    (1, "December 6, 2026", "6 things AI is running in my business right now", "2026-12-06-ai-operator-issue-1.html"),
    (2, "December 13, 2026", "The upsell that didn't take more time", "2026-12-13-ai-operator-issue-2.html"),
    (3, "December 20, 2026", "Four AI moves from this week (steal these)", "2026-12-20-ai-operator-issue-3.html"),
    (4, "December 27, 2026", "Four AI moves from this week (+ our holiday bonus)", "2026-12-27-ai-operator-issue-4.html"),
]
SUBSCRIBE = '<a class="oa-link" href="/">Subscribe free</a>'
ARCHIVE_FOOT = ("Every Sunday, I show you what I'm actually doing with AI in my business, "
                "so you can steal what works.")

def issue_paras(fname):
    """The issue's paragraphs, minus the email-only first line, styles stripped."""
    src = open(os.path.join(HERE, "..", "emails", fname)).read()
    paras = re.findall(r"<p[^>]*>(.*?)</p>", src, re.S)
    paras = [re.sub(r"\s+", " ", x).strip() for x in paras[1:]]
    out = []
    for x in paras:
        if "operatoradvantage.io/ai-operator\"" in x:  # email-only archive footer
            continue
        x = x.replace("<strong>", "<b>").replace("</strong>", "</b>")
        out.append(f"<p>{x}</p>")
    return out

def headlines(fname):
    src = open(os.path.join(HERE, "..", "emails", fname)).read()
    return [re.sub(r"^\d+\.\s*", "", h) for h in re.findall(r"<strong>(\d+\.[^<]*)</strong>", src)]

def subscribe_box(lead):
    return ('<div class="oa-subbox">'
            f'<h3>{lead}</h3>'
            '<p>Every Sunday, one email: what I\'m actually doing with AI in my business, '
            'the exact prompts, and what I\'d steal. Free.</p>'
            '<p class="oa-cta"><a class="oa-btn" href="/">Get the next issue free</a></p></div>')

archive_css = """
.oa .oa-issues{list-style:none;margin:0;padding:0}
.oa .oa-issues > li{margin:0 0 22px;padding:26px 28px;border:1px solid var(--line);border-radius:14px;background:var(--card)}
.oa .oa-issues small{display:block;font-family:Inter,sans-serif;font-size:13px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--cyan);margin:0 0 8px}
.oa .oa-issues h2{border:0!important;margin:0 0 12px!important;padding:0!important;font-size:clamp(20px,2.4vw,26px)!important;text-transform:none!important}
.oa .oa-issues h2 a{text-decoration:none;color:var(--ink)}
.oa .oa-issues ul{margin:0 0 14px;padding-left:20px;color:var(--ink-2);font-size:16.5px;line-height:1.55}
.oa .oa-issues ul li{margin:0 0 6px}
.oa .oa-issues .oa-read{font-weight:700;color:var(--cyan);text-decoration:none}
.oa .oa-subbox{margin:48px 0 0;padding:30px 28px 8px;border-radius:14px;background:var(--card);border:1px solid var(--line);text-align:center}
.oa .oa-subbox h3{margin:0 0 10px!important;text-transform:none!important;font-size:24px!important}
.oa .oa-issue-nav{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;margin:36px 0 0;padding-top:20px;border-top:1px solid var(--line);font-weight:600}
.oa .oa-issue-nav a{color:var(--cyan);text-decoration:none}
.oa .oa-letter a{color:var(--cyan)}
"""
extra_css = extra_css + archive_css

def hero_for(eyebrow, h1, lede):
    return [f'<div class="oa-eyebrow">{eyebrow}</div>', f'<h1>{h1}</h1>', f'<p class="oa-lede">{lede}</p>']

items = []
for n, date, subj, fname in sorted(ISSUES, reverse=True):
    bullets = "".join(f"<li>{h}</li>" for h in headlines(fname))
    items.append(f'<li><small>Issue #{n} · {date}</small><h2><a href="/ai-operator-{n}">{html.escape(subj)}</a></h2>'
                 f'<ul>{bullets}</ul><a class="oa-read" href="/ai-operator-{n}">Read issue #{n} →</a></li>')
render("ai-operator.html", "The AI Operator archive | The Operator Advantage",
       "Every issue of The AI Operator: what Paul Mascetta is actually doing with AI in his business each week, with the prompts to steal it.",
       "", hero_for("THE AI OPERATOR ARCHIVE", "Every Issue of The AI Operator",
                    "What I'm actually doing with AI in my business each week, with the prompts, so you can steal what works."),
       [f'<ul class="oa-issues">{"".join(items)}</ul>', subscribe_box("Get the next issue in your inbox")],
       ARCHIVE_FOOT, SUBSCRIBE)

nums = [i[0] for i in ISSUES]
for n, date, subj, fname in ISSUES:
    prev = f'<a href="/ai-operator-{n-1}">← Issue #{n-1}</a>' if n - 1 in nums else '<span></span>'
    nxt = f'<a href="/ai-operator-{n+1}">Issue #{n+1} →</a>' if n + 1 in nums else '<a href="/ai-operator">All issues →</a>'
    body = issue_paras(fname) + [subscribe_box("Want next Sunday's issue?"),
           f'<div class="oa-issue-nav">{prev}<a href="/ai-operator">All issues</a>{nxt}</div>']
    render(f"ai-operator-{n}.html", f"{subj} | The AI Operator #{n}",
           f"The AI Operator, Issue #{n} ({date}): " + "; ".join(headlines(fname))[:150],
           "", hero_for(f"THE AI OPERATOR · ISSUE #{n} · {date.upper()}", html.escape(subj),
                        "From The Operator Advantage newsletter, by Paul Mascetta."),
           body, ARCHIVE_FOOT, SUBSCRIBE)

# The "catch up" email new subscribers get 2 days after signup (workflow
# "OA - Back issues drip"). Rebuilt from ISSUES; paste it into the workflow's
# "Archive email" step whenever an issue is added. The workflow editor rewrites
# <p> styles, so the font sits on spans and blank <p><br></p> lines make the gaps.
_S = '<span style="font-family:Arial,sans-serif;font-size:18px;">'
_paras = ['<strong>The Operator Advantage</strong> | Catch up on past issues',
          "Hey, it's Paul.",
          "Since you just joined, you missed the first few issues of The AI Operator.",
          "No problem. Every one of them is on the website, so you can read them whenever you like.",
          '<a href="https://operatoradvantage.io/ai-operator">Read every past issue here</a>',
          "Here's what's waiting for you:"]
_paras += [f"<strong>Issue #{n}:</strong> {subj}" for n, date, subj, fname in ISSUES]
_paras += ["New issues land every Sunday, and each one gets added to the archive.", "Talk soon,<br>Paul"]
with open(os.path.join(HERE, "..", "emails", "drip-archive.html"), "w") as fh:
    fh.write('<div style="max-width:640px;">' + '<p><br></p>'.join(f'<p>{_S}{x}</span></p>' for x in _paras) + '</div>\n')
