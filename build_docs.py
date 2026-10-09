#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Render the Brooke markdown docs (understanding / script / memo) into easy-to-read, designed PDFs.
   markdown -> styled HTML -> (Chromium) PDF. Same warm editorial system as the deck & prep booklet."""
import io, re, sys, markdown

INTER = "/Users/amanaatawodi/Hungerrush/deliverables/build/fonts"
GARA  = "/Users/amanaatawodi/Library/Fonts"

def css(body_pt, line, cover_kick):
    return f"""
@font-face{{font-family:'Gara';font-weight:400;src:url('file://{GARA}/EBGaramond-Regular.ttf');}}
@font-face{{font-family:'Gara';font-weight:400;font-style:italic;src:url('file://{GARA}/EBGaramond-Italic.ttf');}}
@font-face{{font-family:'Gara';font-weight:600;src:url('file://{GARA}/EBGaramond-SemiBold.ttf');}}
@font-face{{font-family:'Gara';font-weight:600;font-style:italic;src:url('file://{GARA}/EBGaramond-SemiBoldItalic.ttf');}}
@font-face{{font-family:'Gara';font-weight:700;src:url('file://{GARA}/EBGaramond-Bold.ttf');}}
@font-face{{font-family:'Inter';font-weight:400;src:url('file://{INTER}/Inter-Regular.ttf');}}
@font-face{{font-family:'Inter';font-weight:500;src:url('file://{INTER}/Inter-Medium.ttf');}}
@font-face{{font-family:'Inter';font-weight:600;src:url('file://{INTER}/Inter-SemiBold.ttf');}}
@font-face{{font-family:'Inter';font-weight:700;src:url('file://{INTER}/Inter-Bold.ttf');}}
:root{{
  --paper:#F7F4EC; --ink:#1D1B16; --sub:#3C3830; --muted:#726C61; --faint:#A79F92;
  --line:#E2DCCE; --hair:#D3CBBA; --accent:#A2542C; --accent2:#2F5D50;
  --card:#FBF9F3; --cardedge:#E7DFCF;
}}
*{{margin:0;padding:0;box-sizing:border-box;}}
html,body{{-webkit-print-color-adjust:exact;print-color-adjust:exact;}}
@page{{size:210mm 297mm;margin:17mm 18mm 16mm 18mm;
  @bottom-center{{content:"{cover_kick}";font-family:'Inter';font-size:7pt;letter-spacing:.06em;color:#B7AF9F;}}
  @bottom-right{{content:counter(page);font-family:'Inter';font-size:8pt;font-weight:600;color:#9A9382;}}
}}
body{{font-family:'Gara',Georgia,serif;color:var(--ink);background:var(--paper);
  font-size:{body_pt}pt;line-height:{line};-webkit-font-smoothing:antialiased;text-rendering:geometricPrecision;}}

/* cover */
.cover{{height:258mm;display:flex;flex-direction:column;justify-content:center;page-break-after:always;}}
.cover .mark{{font-family:'Inter';font-size:9.5pt;font-weight:700;letter-spacing:.30em;color:var(--accent);text-transform:uppercase;}}
.cover h1{{font-weight:600;font-size:38pt;line-height:1.06;letter-spacing:-.01em;margin-top:.28in;max-width:150mm;}}
.cover h1 em{{font-style:italic;color:var(--accent);}}
.cover .sub{{font-family:'Inter';font-size:11pt;line-height:1.6;color:var(--sub);margin-top:.28in;max-width:150mm;}}
.cover .rule{{margin-top:.5in;border-top:1px solid var(--hair);padding-top:.2in;font-family:'Inter';font-size:9pt;color:var(--muted);}}

/* flow content */
.doc{{max-width:170mm;}}
.doc h1{{font-weight:600;font-size:26pt;line-height:1.1;letter-spacing:-.01em;margin:.1in 0 .12in;color:var(--ink);}}
.doc h2{{font-family:'Gara';font-weight:600;font-size:17pt;line-height:1.2;color:var(--accent);
  margin:.30in 0 .06in;padding-top:.14in;border-top:1px solid var(--line);page-break-after:avoid;}}
.doc h3{{font-family:'Inter';font-weight:700;font-size:10pt;letter-spacing:.02em;color:var(--ink);
  margin:.20in 0 .04in;page-break-after:avoid;}}
.doc h4{{font-family:'Inter';font-weight:700;font-size:9pt;letter-spacing:.10em;text-transform:uppercase;
  color:var(--muted);margin:.16in 0 .03in;page-break-after:avoid;}}
.doc p{{margin:.055in 0;}}
.doc strong{{font-weight:600;color:var(--ink);}}
.doc em{{font-style:italic;}}
.doc ul,.doc ol{{margin:.06in 0 .10in 0;padding-left:0;list-style:none;}}
.doc li{{position:relative;padding-left:17px;margin:.045in 0;line-height:{max(line-0.05,1.4)};}}
.doc ul>li:before{{content:"\\2022";position:absolute;left:0;color:var(--accent);font-size:.8em;top:.05em;}}
.doc ol{{counter-reset:li;}}
.doc ol>li:before{{counter-increment:li;content:counter(li)".";position:absolute;left:0;
  font-family:'Inter';font-size:.8em;font-weight:700;color:var(--accent);top:.12em;}}
.doc li>ul{{margin:.03in 0 .03in 0;}}
.doc blockquote{{margin:.12in 0;padding:.02in 0 .02in .18in;border-left:3px solid var(--accent);
  color:var(--sub);font-style:italic;}}
.doc hr{{border:none;border-top:1px solid var(--hair);margin:.22in 0;}}
.doc code{{font-family:'Inter';font-size:.86em;background:#EFE9DB;border-radius:3px;padding:0 4px;color:#5a4632;}}
.doc pre{{background:var(--card);border:1px solid var(--cardedge);border-radius:8px;padding:.14in .16in;
  margin:.12in 0;overflow:hidden;page-break-inside:avoid;}}
.doc pre code{{background:none;padding:0;font-size:9pt;line-height:1.5;color:var(--sub);white-space:pre-wrap;}}
.doc a{{color:var(--accent);text-decoration:none;}}
/* tables */
.doc table{{width:100%;border-collapse:collapse;font-family:'Inter';font-size:8.7pt;margin:.12in 0 .16in;
  page-break-inside:avoid;}}
.doc th{{text-align:left;font-weight:700;font-size:7.6pt;letter-spacing:.06em;text-transform:uppercase;
  color:var(--muted);border-bottom:1.5px solid var(--hair);padding:6px 8px;vertical-align:bottom;}}
.doc td{{border-bottom:1px solid var(--line);padding:6px 8px;color:var(--sub);vertical-align:top;line-height:1.45;}}
.doc td strong{{color:var(--ink);}}
.doc tbody tr:nth-child(even){{background:#FBF7EE;}}
.doc .first p:first-child{{font-size:1.05em;color:var(--sub);}}

/* ---- script-only cue styling ---- */
.script .doc h2{{font-family:'Inter';font-weight:700;font-size:12pt;letter-spacing:.01em;color:#fff;
  background:var(--accent);border:none;border-radius:8px;padding:.11in .16in;margin:.26in 0 .10in;
  text-transform:none;}}
.script .doc h2 em{{font-style:normal;opacity:.9;}}
.script .doc p{{font-size:{body_pt+0.5}pt;line-height:1.72;margin:.08in 0;}}
.script .doc blockquote{{background:var(--card);border-left:3px solid var(--accent2);border-radius:6px;
  padding:.12in .16in;font-style:normal;color:var(--sub);}}
.linger{{background:#DCEBE3;color:#245247 !important;border-radius:4px;padding:1px 7px;font-family:'Inter';
  font-size:.8em;font-weight:700;letter-spacing:.04em;}}
.clickpast{{background:#EEE9DD;color:#7c766b !important;border-radius:4px;padding:1px 7px;font-family:'Inter';
  font-size:.8em;font-weight:700;letter-spacing:.04em;}}
.pausew{{color:var(--accent) !important;font-weight:700;}}
"""

def md_to_html(text):
    return markdown.markdown(text, extensions=["tables","sane_lists","fenced_code","attr_list","md_in_html"])

def build(src, out_html, title_html, subtitle, kicker, footer, body_pt=11.8, line=1.62,
          script_mode=False, drop_first_h1=True):
    raw = io.open(src, encoding="utf-8").read()
    # strip the leading H1 + its italic subtitle line (we render a proper cover instead)
    if drop_first_h1:
        raw = re.sub(r'\A#\s.*\n', '', raw)           # first H1 line
        raw = re.sub(r'\A\s*\*[^\n]*\*\s*\n', '', raw) # following italic subtitle line
        raw = re.sub(r'\A\s*(Confidential[^\n]*)\n', '', raw)
    html = md_to_html(raw)
    if script_mode:
        # colour the slide-cue headers (h2 that mention SLIDE) & the LINGER/CLICK cues
        html = html.replace("<strong>LINGER</strong>", '<span class="linger">LINGER</span>')
        html = html.replace("<strong>CLICK PAST</strong>", '<span class="clickpast">CLICK PAST</span>')
        html = re.sub(r'\bPAUSE\b', '<span class="pausew">PAUSE</span>', html)
    cover = (f'<div class="cover"><div class="mark">{kicker}</div>'
             f'<h1>{title_html}</h1><div class="sub">{subtitle}</div>'
             f'<div class="rule">Brooke &middot; Action for Animal Health &nbsp;|&nbsp; in confidence &nbsp;|&nbsp; Neku Edun</div></div>')
    wrap_cls = "script" if script_mode else "reference"
    doc = (f"<!doctype html><html><head><meta charset='utf-8'><style>{css(body_pt,line,footer)}</style></head>"
           f"<body class='{wrap_cls}'>{cover}<div class='doc'>{html}</div></body></html>")
    io.open(out_html, "w", encoding="utf-8").write(doc)
    print("wrote", out_html)

BASE = "/Users/amanaatawodi/Downloads/prompt-framework-main/"

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"

    if which in ("all","script"):
        build(BASE+"BROOKE-A4AH-script.md", BASE+"BROOKE-A4AH-script.html",
              "The talk.<br><em>Your spoken ten minutes.</em>",
              "Word-for-word, in your own voice. Coloured bars tell you which slide you're on, and "
              "<span class='linger'>LINGER</span> means slow down and land that slide. "
              "Read the grey box at the top once, then just follow the bars.",
              "PRESENTATION SCRIPT", "Brooke  \u00B7  Advocacy Advisor  \u00B7  spoken script  \u00B7  in confidence",
              body_pt=12.0, line=1.6, script_mode=True)

    if which in ("all","memo"):
        build(BASE+"BROOKE-A4AH-memo.md", BASE+"BROOKE-A4AH-memo.html",
              "The full written answer.",
              "The long version of your answer to the task: the three priorities, the policy processes, "
              "and the first twelve months, with every number sourced. This is the brief you can screen-share or "
              "send after the call. You don't say all of this out loud; the script is the spoken cut of it.",
              "WRITTEN BRIEF", "Brooke  \u00B7  Advocacy Advisor  \u00B7  written brief  \u00B7  in confidence",
              body_pt=11.8, line=1.62)

    if which in ("all","understanding"):
        build(BASE+"BROOKE-A4AH-understanding.md", BASE+"BROOKE-A4AH-understanding.html",
              "How the answer was built.",
              "The working notes behind everything: the exact task, every option considered, why these three "
              "won, what was dropped and why, and where each number comes from. This is your <em>back-pocket</em> "
              "document: you won't read it out, but if anyone digs, the reasoning is all here.",
              "UNDERSTANDING", "Brooke  \u00B7  Advocacy Advisor  \u00B7  working notes  \u00B7  in confidence",
              body_pt=11.0, line=1.55)
