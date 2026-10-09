#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Brooke / A4AH deck - STREAMLINED 10-min live deck. Big type, one idea per slide.
   The full detail lives in the written brief (memo PDF). HTML -> PDF (16:9).
   Full 22-slide version preserved in build_deck_full.py."""
import io

INTER = "/Users/amanaatawodi/Hungerrush/deliverables/build/fonts"
GARA  = "/Users/amanaatawodi/Library/Fonts"
OUT_HTML = "/Users/amanaatawodi/Downloads/prompt-framework-main/BROOKE-A4AH-deck.html"

CSS = f"""
@font-face{{font-family:'Gara';font-weight:400;src:url('file://{GARA}/EBGaramond-Regular.ttf');}}
@font-face{{font-family:'Gara';font-weight:400;font-style:italic;src:url('file://{GARA}/EBGaramond-Italic.ttf');}}
@font-face{{font-family:'Gara';font-weight:600;src:url('file://{GARA}/EBGaramond-SemiBold.ttf');}}
@font-face{{font-family:'Gara';font-weight:600;font-style:italic;src:url('file://{GARA}/EBGaramond-SemiBoldItalic.ttf');}}
@font-face{{font-family:'Gara';font-weight:700;src:url('file://{GARA}/EBGaramond-Bold.ttf');}}
@font-face{{font-family:'Inter';font-weight:400;src:url('file://{INTER}/Inter-Regular.ttf');}}
@font-face{{font-family:'Inter';font-weight:500;src:url('file://{INTER}/Inter-Medium.ttf');}}
@font-face{{font-family:'Inter';font-weight:600;src:url('file://{INTER}/Inter-SemiBold.ttf');}}

:root{{
  --paper:#F6F3EC; --ink:#1D1B16; --sub:#443F36; --muted:#6E685D; --faint:#A79F92;
  --line:#DBD4C6; --hair:#CFC7B6; --accent:#A2542C;
  --esp:#20140E; --etext:#F0E9DC; --emuted:#BEB2A0; --eline:#3A2E24; --eaccent:#D0965F;
}}
*{{margin:0;padding:0;box-sizing:border-box;}}
html,body{{-webkit-print-color-adjust:exact;print-color-adjust:exact;}}
@page{{size:13.333in 7.5in;margin:0;}}
body{{font-family:'Gara',Georgia,serif;color:var(--ink);
  -webkit-font-smoothing:antialiased;text-rendering:geometricPrecision;}}

.slide{{position:relative;width:13.333in;height:7.5in;background:var(--paper);
  padding:.85in 1.05in .72in 1.15in;display:flex;flex-direction:column;
  page-break-after:always;overflow:hidden;}}
.slide:last-child{{page-break-after:auto;}}
.slide.esp{{background:var(--esp);color:var(--etext);}}

.eyebrow{{font-family:'Inter',sans-serif;font-weight:600;font-size:11pt;
  letter-spacing:.24em;text-transform:uppercase;color:var(--muted);}}
.esp .eyebrow{{color:var(--emuted);}}
.eyebrow .accent{{color:var(--accent);}}
.kick{{margin-bottom:.42in;}}
.foot{{position:absolute;left:1.15in;right:1.05in;bottom:.44in;display:flex;
  justify-content:space-between;align-items:center;font-family:'Inter',sans-serif;
  font-size:8.5pt;letter-spacing:.16em;text-transform:uppercase;color:var(--faint);
  padding-top:10px;border-top:.5px solid var(--hair);}}
.esp .foot{{color:var(--emuted);border-top:.5px solid var(--eline);}}

.body{{flex:1;display:flex;flex-direction:column;justify-content:center;}}
.body.top{{justify-content:flex-start;}}

h1{{font-weight:600;font-size:46pt;line-height:1.06;letter-spacing:-.006em;}}
.quote{{font-weight:400;font-size:44pt;line-height:1.22;letter-spacing:.002em;max-width:11.2in;}}
.lead{{font-size:20pt;line-height:1.5;color:var(--sub);max-width:10.6in;margin-top:.30in;}}
.esp .lead{{color:var(--emuted);}}
.take{{font-size:19pt;line-height:1.48;color:var(--sub);max-width:11.1in;margin-top:.30in;}}
.take strong{{color:var(--ink);font-weight:600;}}
.esp .take{{color:var(--emuted);}} .esp .take strong{{color:var(--etext);}}
em{{font-style:italic;}} strong{{font-weight:600;}}
.accent{{color:var(--accent);}} .esp .accent{{color:var(--eaccent);}}
.hair{{width:.7in;height:2px;background:var(--accent);margin:.3in 0;}}

.src{{font-family:'Inter',sans-serif;font-size:9.5pt;line-height:1.45;letter-spacing:.01em;color:var(--faint);
  margin-top:.34in;font-weight:400;max-width:11.4in;}}
.esp .src{{color:var(--emuted);}}

/* priority slide heading */
.phead{{font-weight:600;font-size:30pt;line-height:1.12;letter-spacing:-.004em;max-width:11.4in;margin-bottom:.1in;}}
.phead .accent{{color:var(--accent);}}

/* number band  -- all numbers one uniform size, tops aligned */
.nums{{display:flex;gap:.7in;align-items:flex-start;margin:.30in 0 .06in;flex-wrap:nowrap;}}
.fig{{display:flex;flex-direction:column;flex:1;}}
.fig .n{{font-family:'Inter',sans-serif;font-weight:400;font-size:60pt;line-height:.9;height:.86in;
  display:flex;align-items:flex-end;
  letter-spacing:-.04em;color:var(--accent);font-feature-settings:"tnum";}}
.fig .n.neutral{{color:var(--ink);}}
.fig .cap{{font-size:15pt;line-height:1.36;color:var(--muted);margin-top:.22in;max-width:3.3in;}}

/* rule rows (the three priorities) */
.rows{{margin-top:.24in;display:flex;flex-direction:column;max-width:11.6in;}}
.row{{display:grid;grid-template-columns:1fr auto;gap:.45in;align-items:center;
  padding:.26in 0;border-top:1px solid var(--hair);}}
.row:last-child{{border-bottom:1px solid var(--hair);}}
.row .t{{font-size:20pt;line-height:1.28;}}
.row .t small{{display:block;font-family:'Gara';font-style:italic;font-size:15pt;
  color:var(--muted);margin-top:6px;}}
.pill{{font-family:'Inter',sans-serif;font-size:10pt;font-weight:600;letter-spacing:.08em;
  text-transform:uppercase;padding:7px 14px;border-radius:3px;white-space:nowrap;
  align-self:center;border:1px solid var(--accent);color:var(--accent);}}

/* three columns (why this order) */
.cols{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:.75in;margin-top:.5in;}}
.col h3{{font-family:'Inter',sans-serif;font-size:11pt;font-weight:600;letter-spacing:.16em;
  text-transform:uppercase;color:var(--accent);margin-bottom:.16in;
  padding-bottom:.13in;border-bottom:1px solid var(--hair);}}
.col .h{{font-size:24pt;font-weight:600;line-height:1.12;margin-bottom:.14in;letter-spacing:-.004em;}}
.col p{{font-size:15.5pt;line-height:1.46;color:var(--muted);}}

/* phases */
.stage{{display:grid;grid-template-columns:3.0in 1fr;gap:.5in;padding:.28in 0;
  border-top:1px solid var(--hair);align-items:baseline;}}
.stage:last-child{{border-bottom:1px solid var(--hair);}}
.stage .lab{{font-family:'Inter',sans-serif;font-size:12pt;font-weight:600;letter-spacing:.10em;
  text-transform:uppercase;color:var(--accent);}}
.stage .txt{{font-size:19pt;line-height:1.32;}}
.stage .txt small{{display:block;font-style:italic;color:var(--muted);font-size:14.5pt;margin-top:6px;line-height:1.4;}}

/* title */
.title-mark{{font-family:'Inter',sans-serif;font-size:11pt;font-weight:600;letter-spacing:.24em;
  text-transform:uppercase;color:var(--muted);}}
.title-wrap{{flex:1;display:flex;flex-direction:column;justify-content:flex-end;padding-bottom:.34in;}}
.title-wrap .q{{font-size:58pt;font-weight:600;line-height:1.04;letter-spacing:-.01em;max-width:11.4in;}}
.title-wrap .sub{{font-size:18pt;line-height:1.48;color:var(--muted);margin-top:.04in;max-width:10in;}}
.byline{{font-family:'Inter',sans-serif;margin-top:.42in;font-size:13pt;font-weight:500;
  letter-spacing:.02em;color:var(--ink);}}
.byline span{{color:var(--faint);font-weight:400;}}
.pnum-tag{{font-family:'Inter',sans-serif;font-size:11pt;font-weight:600;letter-spacing:.22em;
  text-transform:uppercase;color:var(--accent);margin-bottom:.14in;}}
.pwhy{{font-size:20pt;line-height:1.48;color:var(--emuted);margin-top:.34in;max-width:10.4in;}}
.pwhy em{{color:var(--etext);}}
"""

P = []
TOTAL = 10

def foot(n):
    return (f'<div class="foot"><div>Action for Animal Health &middot; Neku Edun</div>'
            f'<div>{n:02d} &nbsp;of&nbsp; {TOTAL}</div></div>')

def S(inner, n, esp=False):
    return f'<section class="slide{" esp" if esp else ""}">{inner}{foot(n)}</section>'

# 1 — title
P.append(S("""
<div class="title-mark">Advocacy Advisor &nbsp;&middot;&nbsp; Animal Health Systems Strengthening</div>
<div class="title-wrap">
  <div class="q">Three priorities for<br>Action for Animal Health<span class="accent">.</span></div>
  <div class="hair"></div>
  <div class="sub">The top three priorities for the next five years and why; the policy processes I&rsquo;d focus on; and what I&rsquo;d do in the first twelve months.</div>
  <div class="byline">Neku Edun &nbsp;&nbsp;<span>a written brief with full detail and sources accompanies this talk</span></div>
</div>""", 1))

# 2 — thesis
P.append(S("""
<div class="eyebrow kick">Where the work stands today</div>
<div class="body">
  <div class="quote">The argument is largely <span class="accent">won on paper</span>. What hasn&rsquo;t moved is the <em>money</em>, the <em>delivery</em>, and the <em>counting</em>.</div>
  <div class="take"><strong>So the job is not more recognition. It is turning recognition into funded, working, measurable national systems that keep running after we step back.</strong></div>
</div>""", 2))

# 3 — the three priorities (whole answer on one page)
P.append(S("""
<div class="eyebrow kick">The whole answer on one page: three gaps, three priorities</div>
<div class="body">
  <div class="rows">
    <div class="row"><div class="t"><strong>1 &nbsp; Finance and staff animal health</strong> inside the pandemic and One Health system.<small>Closes the money gap. The widest lever, and the most doors still open.</small></div><div class="pill">The money gap</div></div>
    <div class="row"><div class="t"><strong>2 &nbsp; Turn the Essential Veterinary Medicines List</strong> into national rules on drug resistance.<small>Closes the delivery gap. A narrower fight, but Brooke has already built the tool.</small></div><div class="pill">The delivery gap</div></div>
    <div class="row"><div class="t"><strong>3 &nbsp; Make working animals visible</strong> in the systems that fund and plan agriculture.<small>Closes the counting gap. Slowest to move, but the foundation the other two stand on.</small></div><div class="pill">The counting gap</div></div>
  </div>
  <div class="take" style="margin-top:.34in">Each strengthens a system that already exists rather than building a new one beside it, so it survives after any one person leaves. That is Brooke&rsquo;s Goal&nbsp;4.</div>
</div>""", 3))

# 4 — Priority 1
P.append(S("""
<div class="pnum-tag">Priority One &middot; the money gap</div>
<div class="body top">
  <div class="phead">Get animal health <span class="accent">financed and staffed</span> inside the pandemic and One Health system.</div>
  <div class="nums">
    <div class="fig"><div class="n">0.6%</div><div class="cap">of global health spending goes to animal health. Under US$1&nbsp;billion a year, for systems 1.3&nbsp;billion people rely on.</div></div>
    <div class="fig"><div class="n neutral">$2.9tn</div><div class="cap">world military spending the same year, for a sense of scale.</div></div>
    <div class="fig"><div class="n">&lt;0.25%</div><div class="cap">of international aid goes to livestock, though it is roughly 40% of farm income in poorer countries.</div></div>
  </div>
  <div class="take" style="margin-top:.22in">This is not a sympathy number. It is an <em>arithmetic</em> one: animal health is the cheapest pandemic insurance there is. And the little funding there was is being withdrawn (the Fleming Fund has closed, US aid was cut).</div>
  <div class="src">Sources: WOAH, <em>State of the World&rsquo;s Animal Health</em> (2026) for 0.6% and &lt;US$1bn. SIPRI (2024) for military spending. A4AH coalition report for 40% of farm income and &lt;0.25% of aid.</div>
</div>""", 4))

# 5 — Priority 2
P.append(S("""
<div class="pnum-tag">Priority Two &middot; the delivery gap</div>
<div class="body top">
  <div class="phead">Turn the Essential Veterinary Medicines List into <span class="accent">national rules</span> on drug resistance.</div>
  <div class="nums">
    <div class="fig" style="flex:0 0 3.6in"><div class="n">4 in 5</div><div class="cap">animal health workers surveyed said poor access to medicines held back their work.</div></div>
    <div class="fig" style="flex:0 0 3.2in"><div class="n">10%</div><div class="cap">the cut in drug-resistant human deaths by 2030 that governments committed to in 2024, a target A4AH helped shape.</div></div>
  </div>
  <div class="take" style="margin-top:.22in">The <strong>Essential Veterinary Medicines List</strong> (built by Brooke and the World Veterinary Association) is like the human &ldquo;essential medicines&rdquo; list: the medicines a country&rsquo;s animals actually need. It turns &ldquo;use antibiotics responsibly&rdquo; into <em>something a government can buy against</em>, moving it from a good idea into national rules.</div>
  <div class="src">Sources: A4AH coalition report for the 80% (4 in 5) of those surveyed. UN General Assembly declaration on drug resistance (2024) for the target to cut deaths 10% by 2030.</div>
</div>""", 5))

# 6 — Priority 3
P.append(S("""
<div class="pnum-tag">Priority Three &middot; the counting gap</div>
<div class="body top">
  <div class="phead">Make working animals <span class="accent">visible</span> in the systems that fund and plan agriculture.</div>
  <div class="nums">
    <div class="fig" style="flex:0 0 3.2in"><div class="n">$567</div><div class="cap">a year, net, that one working donkey adds to a household in Ethiopia (range 479 to 660).</div></div>
    <div class="fig" style="flex:0 0 2.9in"><div class="n neutral">13.3M</div><div class="cap">working horses, donkeys and mules in Ethiopia alone, largely absent from farm statistics.</div></div>
    <div class="fig" style="flex:0 0 2.9in"><div class="n neutral">100M</div><div class="cap">working animals worldwide, roughly, the &ldquo;invisible livestock.&rdquo;</div></div>
  </div>
  <div class="take" style="margin-top:.22in"><strong>Get working animals onto the books the government already keeps.</strong> The number never travels alone. It goes paired with a concrete ask to the statistics office to count them. And these are mostly <em>women&rsquo;s</em> animals (women grow 60 to 80% of the food), so counting them is a gender equality argument too.</div>
  <div class="src">Sources: ILRI and PLOS ONE, working donkeys in Ethiopia. A4AH coalition report for the 13.3M equids and 60 to 80% of food grown by women. Brooke, &ldquo;Invisible Livestock&rdquo; (2022) for the roughly 100M.</div>
</div>""", 6))

# 7 — why this order
P.append(S("""
<div class="eyebrow kick">Why three, and why this order: each moves a <span class="accent">different</span> person</div>
<div class="body">
  <div class="quote" style="font-size:40pt">Widest lever, surest tool, deepest foundation.</div>
  <div class="cols">
    <div class="col"><h3>Priority 1 moves</h3><div class="h">The finance minister.</div><p>Core budget and standing rules. The money gap.</p></div>
    <div class="col"><h3>Priority 2 moves</h3><div class="h">The drug resistance desk.</div><p>A standard to adopt and buy against. The delivery gap.</p></div>
    <div class="col"><h3>Priority 3 moves</h3><div class="h">The livestock ministry.</div><p>Counting the animal at all. The visibility gap.</p></div>
  </div>
</div>""", 7))

# 8 — five-year shape (phases)
P.append(S("""
<div class="eyebrow kick">The shape across five years: phases, not fixed dates</div>
<div class="body">
  <div class="stage"><div class="lab">Phase 1 &middot; Get it in</div><div class="txt">Win the wording.<small>Financing language into the pandemic follow up, the One Health plan and the Pandemic Fund; the medicines list into the drug resistance bodies; working animals into a first national count.</small></div></div>
  <div class="stage"><div class="lab">Phase 2 &middot; Get it adopted</div><div class="txt">Wording becomes budget lines.<small>Fund allocations that name animal health; the medicines list written into national plans; the counting change copied beyond the first country.</small></div></div>
  <div class="stage"><div class="lab">Phase 3 &middot; Institutionalised</div><div class="txt">It sustains itself, and keeps running without us.<small>That is Brooke&rsquo;s Goal&nbsp;4: embed change so it lasts. Targets set <em>with</em> the coalition, anchored in shared evidence.</small></div></div>
</div>""", 8))

# 9 — first twelve months
P.append(S("""
<div class="eyebrow kick">The first twelve months: start fast, built to hand over</div>
<div class="body">
  <div class="stage"><div class="lab">Listen</div><div class="txt">Meet members and officials; keep the crowded files open.<small>One question everywhere: what would need to be true for this to work in your ministry?</small></div></div>
  <div class="stage"><div class="lab">Connect and test</div><div class="txt">Read the scoping study; pressure test the frame.<small>Is climate or food security a genuine addition? Start the climate evidence as a folder now, not a campaign.</small></div></div>
  <div class="stage"><div class="lab">Influence, learn and scale</div><div class="txt">Draft the strategy with members; land first wins.<small>Get the medicines list into one live process; send the first minister&rsquo;s note from numbers we already have; agree the Ethiopia chapter; strategy signed off.</small></div></div>
  <div class="take" style="margin-top:.26in;font-size:16pt"><em>One rule: the strategy does not circulate until the scoping study is read.</em></div>
</div>""", 9))

# 10 — close (ethos bookend)
P.append(S("""
<div class="eyebrow kick">In one line</div>
<div class="body">
  <div class="quote" style="font-size:46pt">Recognition is won. The work now is <span class="accent">money</span>, <span class="accent">delivery</span> and <span class="accent">counting</span>.</div>
  <div class="pwhy" style="max-width:10.8in;margin-top:.4in">Strengthen the systems that already exist, so they keep working without us. You do not win that by asking the world to care more.</div>
  <div class="quote" style="font-size:30pt;margin-top:.28in;max-width:10.8in">You win it by showing it the <em>arithmetic</em> it can&rsquo;t afford to ignore.</div>
</div>""", 10, esp=True))

doc = ("<!doctype html><html><head><meta charset='utf-8'>"
       f"<style>{CSS}</style></head><body>" + "".join(P) + "</body></html>")
io.open(OUT_HTML, "w", encoding="utf-8").write(doc)
print("wrote", OUT_HTML, "slides:", len(P))
