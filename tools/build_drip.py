#!/usr/bin/env python3
"""Build the back-issue drip emails (emails/drip-issue-<n>.html) from the sent issues.

Each drip email is the issue as sent, with a one-line intro for new subscribers at the
top and a link to the archive at the bottom. Run: python3 tools/build_drip.py
"""
import os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
P = '<p style="font-family:Arial,sans-serif;font-size:18px;line-height:1.5;margin:0 0 16px 0;">'
ARCHIVE = "https://operatoradvantage.io/ai-operator"
ISSUES = [(1, "December 6", "2026-12-06-ai-operator-issue-1.html"),
          (2, "December 13", "2026-12-13-ai-operator-issue-2.html"),
          (3, "December 20", "2026-12-20-ai-operator-issue-3.html")]
INTRO = {1: "You joined The Operator Advantage recently, so you missed the first few issues of The AI Operator. Over the next few days I'll send you the ones worth catching up on. Here's Issue #1, from {date}.",
         2: "Here's another issue you missed: The AI Operator, Issue #2, from {date}.",
         3: "Last one to catch you up: The AI Operator, Issue #3, from {date}. After this, you'll get each new issue on Sunday."}
for n, date, fname in ISSUES:
    src = open(os.path.join(ROOT, "emails", fname)).read().strip()
    assert src.startswith('<div style="max-width:640px;">') and src.endswith("</div>")
    inner = src[len('<div style="max-width:640px;">'):-len("</div>")]
    intro = P + "<em>" + INTRO[n].format(date=date) + "</em></p>\n"
    outro = (P + "---</p>\n" + P + "Want every past issue in one place? "
             f'<a href="{ARCHIVE}">Read them all here</a>.</p>\n')
    out = '<div style="max-width:640px;">' + intro + inner.strip() + "\n" + outro + "</div>\n"
    path = os.path.join(ROOT, "emails", f"drip-issue-{n}.html")
    open(path, "w").write(out)
    print("wrote", path, len(out))
