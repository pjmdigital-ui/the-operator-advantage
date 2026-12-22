#!/usr/bin/env python3
"""Turn a plain-text AI Operator issue into the house HTML format (Issue #1 style).

Usage: python3 tools/ai_operator_html.py body.txt out.html

Format rules (see .claude/skills/ai-operator-email/SKILL.md):
- One <p> per non-empty line, Arial 18px, line-height 1.5, 16px gap, 640px wide.
- First line: "The Operator Advantage" in bold.
- Numbered step lines ("1. ...") in bold.
- A URL must end its line. It is removed and the phrase just before it (after the
  last ". ", "? ", "! " or ": ") becomes the link, ending with a period:
  "Get them here: URL" -> "<a>Get them here</a>."
- Markdown links "[words](URL)" anywhere in a line keep those words as the link.
- Last line added automatically: "Missed an issue? Read every past issue here." linking to
  the archive (skipped if the copy already links to it).
"""
import html, re, sys

P = '<p style="font-family:Arial,sans-serif;font-size:18px;line-height:1.5;margin:0 0 16px 0;">'
URL = r'(https?://\S+?)([.,)]?)$'
ARCHIVE = 'https://operatoradvantage.io/ai-operator'
ARCHIVE_LINE = f'Missed an issue? <a href="{ARCHIVE}">Read every past issue here</a>.'

def link(href, text):
    return f'<a href="{href}">{text}</a>'

MD = r'\[([^\]]+)\]\((https?://[^)\s]+)\)'

def convert(line):
    # Markdown links "[words](url)" keep Paul's own link words.
    if re.search(MD, line):
        parts, last = [], 0
        for mm in re.finditer(MD, line):
            parts.append(html.escape(line[last:mm.start()], quote=False))
            parts.append(link(mm.group(2), html.escape(mm.group(1), quote=False)))
            last = mm.end()
        rest = line[last:]
        if re.search(r'https?://', rest):
            raise SystemExit(f'URL must end the line, fix by hand: {line}')
        return ''.join(parts) + html.escape(rest, quote=False)
    m = re.search(r'\s*(https?://\S+?)([.,)]?)$', line)
    if not m:
        if re.search(r'https?://', line):
            raise SystemExit(f'URL must end the line, fix by hand: {line}')
        return html.escape(line, quote=False)
    href = m.group(1)
    before = line[:m.start()].rstrip().rstrip(':').rstrip()
    # the linked words are the last phrase: after the last ". ", "? ", "! " or ": "
    cut = max(before.rfind(sep) + len(sep) if before.rfind(sep) >= 0 else 0
              for sep in ('. ', '? ', '! ', ': '))
    head, label = before[:cut], before[cut:]
    end = '' if label.endswith(('.', '!', '?')) else '.'
    return html.escape(head, quote=False) + link(href, html.escape(label, quote=False)) + end

def main(src, dst):
    lines = [l.strip() for l in open(src, encoding='utf-8').read().split('\n') if l.strip()]
    out = []
    for i, l in enumerate(lines):
        c = convert(l)
        if i == 0 and c.startswith('The Operator Advantage'):
            c = '<strong>The Operator Advantage</strong>' + c[len('The Operator Advantage'):]
        elif re.match(r'^\d+\.\s', l):
            c = f'<strong>{c}</strong>'
        out.append(P + c + '</p>')
    if not any(ARCHIVE + '"' in o for o in out):
        out.append(P + ARCHIVE_LINE + '</p>')
    open(dst, 'w', encoding='utf-8').write('<div style="max-width:640px;">' + '\n'.join(out) + '</div>')

if __name__ == '__main__':
    main(*sys.argv[1:3])
