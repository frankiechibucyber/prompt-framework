#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Brooke / A4AH deck - cultured-minimalist editorial system. Plain-language rebuild. HTML -> PDF."""
import io

INTER = "/Users/amanaatawodi/Hungerrush/deliverables/build/fonts"
GARA  = "/Users/amanaatawodi/Library/Fonts"
OUT_HTML = "/Users/amanaatawodi/Downloads/prompt-framework-main/BROOKE-A4AH-deck.html"

CSS = f"""
/* ---- type ---- */
@font-face{{font-family:'Gara';font-weight:400;src:url('file://{GARA}/EBGaramond-Regular.ttf');}}
@font-face{{font-family:'Gara';font-weight:400;font-style:italic;src:url('file://{GARA}/EBGaramond-Italic.ttf');}}
@font-face{{font-family:'Gara';font-weight:600;src:url('file://{GARA}/EBGaramond-SemiBold.ttf');}}
@font-face{{font-family:'Gara';font-weight:600;font-style:italic;src:url('file://{GARA}/EBGaramond-SemiBoldItalic.ttf');}}
@font-face{{font-family:'Gara';font-weight:700;src:url('file://{GARA}/EBGaramond-Bold.ttf');}}
@font-face{{font-family:'Inter';font-weight:400;src:url('file://{INTER}/Inter-Regular.ttf');}}
@font-face{{font-family:'Inter';font-weight:500;src:url('file://{INTER}/Inter-Medium.ttf');}}
@font-face{{font-family:'Inter';font-weight:600;src:url('file://{INTER}/Inter-SemiBold.ttf');}}

:root{{
  --paper:#F6F3EC; --ink:#1D1B16; --sub:#4B463D; --muted:#7C766B; --faint:#A79F92;
  --line:#DBD4C6; --hair:#CFC7B6; --accent:#A2542C;
  --esp:#20140E; --etext:#F0E9DC; --emuted:#B0A491; --eline:#3A2E24; --eaccent:#CE9160;
}}
*{{margin:0;padding:0;box-sizing:border-box;}}
html,body{{-webkit-print-color-adjust:exact;print-color-adjust:exact;}}
@page{{size:13.333in 7.5in;margin:0;}}
body{{font-family:'Gara',Georgia,serif;color:var(--ink);
  -webkit-font-smoothing:antialiased;text-rendering:geometricPrecision;}}

.slide{{position:relative;width:13.333in;height:7.5in;background:var(--paper);
  padding:.82in 1.0in .64in 1.15in;display:flex;flex-direction:column;
  page-break-after:always;overflow:hidden;}}
.slide:last-child{{page-break-after:auto;}}
.slide.esp{{background:var(--esp);color:var(--etext);}}

/* micro-typography = Inter */
.eyebrow{{font-family:'Inter',sans-serif;font-weight:600;font-size:9.5pt;
  letter-spacing:.26em;text-transform:uppercase;color:var(--muted);}}
.esp .eyebrow{{color:var(--emuted);}}
.foot{{position:absolute;left:1.15in;right:1.0in;bottom:.44in;display:flex;
  justify-content:space-between;align-items:center;font-family:'Inter',sans-serif;
  font-size:8pt;letter-spacing:.16em;text-transform:uppercase;color:var(--faint);
  padding-top:9px;border-top:.5px solid var(--hair);}}
.esp .foot{{color:var(--emuted);border-top:.5px solid var(--eline);}}

.body{{flex:1;display:flex;flex-direction:column;justify-content:center;}}
.body.top{{justify-content:flex-start;padding-top:.30in;}}
.kick{{margin-bottom:.40in;}}

/* macro type = Garamond */
h1{{font-weight:600;font-size:40pt;line-height:1.07;letter-spacing:-.004em;}}
.quote{{font-weight:400;font-size:34pt;line-height:1.26;letter-spacing:.002em;max-width:10.4in;}}
.lead{{font-size:16pt;line-height:1.5;color:var(--sub);max-width:9.7in;margin-top:.24in;}}
.esp .lead{{color:var(--emuted);}}
.take{{font-size:15pt;line-height:1.52;color:var(--sub);max-width:10.7in;margin-top:.06in;}}
em{{font-style:italic;}}
strong{{font-weight:600;}}
.accent{{color:var(--accent);}} .esp .accent{{color:var(--eaccent);}}
.hair{{width:.66in;height:1.5px;background:var(--accent);margin:.26in 0;}}
.esp .hair{{background:var(--eaccent);}}

/* sources caption */
.src{{font-family:'Inter',sans-serif;font-size:8pt;letter-spacing:.05em;color:var(--faint);
  margin-top:.26in;font-weight:400;}}
.esp .src{{color:var(--emuted);}}
.gloss{{font-family:'Inter',sans-serif;font-size:10.5pt;line-height:1.5;color:var(--muted);
  font-weight:400;letter-spacing:.005em;}}

/* number band */
.nums{{display:flex;gap:.55in;align-items:flex-end;margin:.02in 0 .28in;flex-wrap:nowrap;}}
.nums.tight{{gap:.8in;}}
.fig{{display:flex;flex-direction:column;flex:1;}}
.fig .n{{font-family:'Inter',sans-serif;font-weight:400;font-size:74pt;line-height:.9;
  letter-spacing:-.045em;color:var(--accent);font-feature-settings:"tnum";}}
.esp .fig .n{{color:var(--eaccent);}}
.fig .n.sm{{font-size:48pt;}}
.fig .n.neutral{{color:var(--ink);}} .esp .fig .n.neutral{{color:var(--etext);}}
.fig .cap{{font-size:12.5pt;line-height:1.34;color:var(--muted);margin-top:.15in;max-width:2.95in;}}
.esp .fig .cap{{color:var(--emuted);}}

/* rule rows */
.rows{{margin-top:.24in;display:flex;flex-direction:column;max-width:11.0in;}}
.row{{display:grid;grid-template-columns:1fr auto;gap:.4in;align-items:baseline;
  padding:.15in 0;border-top:.5px solid var(--hair);}}
.esp .row{{border-top:.5px solid var(--eline);}}
.row:last-child{{border-bottom:.5px solid var(--hair);}}
.esp .row:last-child{{border-bottom:.5px solid var(--eline);}}
.row .t{{font-size:14.5pt;line-height:1.3;}}
.row .t small{{display:block;font-family:'Gara';font-style:italic;font-size:11.5pt;
  color:var(--muted);margin-top:4px;letter-spacing:.005em;}}
.esp .row .t small{{color:var(--emuted);}}
.pill{{font-family:'Inter',sans-serif;font-size:8pt;font-weight:600;letter-spacing:.10em;
  text-transform:uppercase;padding:5px 11px;border-radius:2px;white-space:nowrap;
  align-self:center;border:.5px solid;}}
.pill.open{{color:var(--accent);border-color:var(--accent);}}
.pill.watch{{color:var(--muted);border-color:var(--hair);}}
.pill.won{{color:#5C7A5E;border-color:#9DB39C;}}
.esp .pill.open{{color:var(--eaccent);border-color:var(--eaccent);}}
.esp .pill.watch{{color:var(--emuted);border-color:var(--eline);}}
.esp .pill.won{{color:#9BC49C;border-color:#556B54;}}

/* two/three columns */
.cols{{display:grid;grid-template-columns:1fr 1fr;gap:.85in;margin-top:.34in;}}
.cols.three{{grid-template-columns:1fr 1fr 1fr;gap:.6in;}}
.col h3{{font-family:'Inter',sans-serif;font-size:9pt;font-weight:600;letter-spacing:.20em;
  text-transform:uppercase;color:var(--accent);margin-bottom:.15in;
  padding-bottom:.12in;border-bottom:.5px solid var(--hair);}}
.esp .col h3{{color:var(--eaccent);border-bottom:.5px solid var(--eline);}}
.col .h{{font-size:19pt;font-weight:600;line-height:1.15;margin-bottom:.12in;letter-spacing:-.003em;}}
.col p{{font-size:12.5pt;line-height:1.5;color:var(--muted);}}
.esp .col p{{color:var(--emuted);}}

/* horizons / phases */
.stage{{display:grid;grid-template-columns:2.5in 1fr;gap:.4in;padding:.16in 0;
  border-top:.5px solid var(--hair);align-items:baseline;}}
.stage:last-child{{border-bottom:.5px solid var(--hair);}}
.stage .lab{{font-family:'Inter',sans-serif;font-size:9.5pt;font-weight:600;letter-spacing:.12em;
  text-transform:uppercase;color:var(--accent);}}
.stage .txt{{font-size:14.5pt;line-height:1.34;}}
.stage .txt small{{display:block;font-style:italic;color:var(--muted);font-size:12pt;margin-top:4px;}}

/* chain */
.chain{{display:flex;align-items:stretch;gap:0;margin-top:.34in;max-width:11.1in;}}
.chain .step{{flex:1;padding:.2in .28in .2in 0;border-top:2px solid var(--accent);margin-right:.28in;}}
.chain .step:last-child{{margin-right:0;}}
.chain .step .k{{font-family:'Inter',sans-serif;font-size:8pt;font-weight:600;letter-spacing:.14em;
  text-transform:uppercase;color:var(--muted);}}
.chain .step .v{{font-size:14pt;line-height:1.26;margin-top:.1in;}}

/* 5 arenas / pillars as newspaper columns */
.arenas{{display:grid;grid-template-columns:repeat(5,1fr);margin-top:.42in;}}
.arena{{padding:0 .24in;border-left:.5px solid var(--hair);min-height:2.5in;}}
.arena:first-child{{padding-left:0;border-left:none;}}
.arena .top{{border-top:1px solid var(--hair);padding-top:.16in;}}
.arena.lead .top{{border-top:2px solid var(--accent);}}
.arena .an{{font-size:15pt;font-weight:600;line-height:1.14;letter-spacing:-.003em;}}
.arena .role{{font-family:'Inter',sans-serif;font-size:8pt;font-weight:600;letter-spacing:.12em;
  text-transform:uppercase;margin-top:.15in;color:var(--muted);}}
.arena.lead .role{{color:var(--accent);}}
.arena .rd{{font-size:11pt;line-height:1.4;color:var(--muted);margin-top:.12in;}}

/* title */
.title-mark{{font-family:'Inter',sans-serif;font-size:9.5pt;font-weight:600;letter-spacing:.26em;
  text-transform:uppercase;color:var(--muted);}}
.title-wrap{{flex:1;display:flex;flex-direction:column;justify-content:flex-end;padding-bottom:.28in;}}
.title-wrap .q{{font-size:50pt;font-weight:600;line-height:1.06;letter-spacing:-.008em;max-width:11in;}}
.title-wrap .sub{{font-size:15pt;line-height:1.5;color:var(--muted);margin-top:.02in;max-width:9.2in;}}
.byline{{font-family:'Inter',sans-serif;margin-top:.38in;font-size:11pt;font-weight:500;
  letter-spacing:.02em;color:var(--ink);}}
.byline span{{color:var(--faint);font-weight:400;}}

/* divider */
.pghost{{position:absolute;top:.44in;right:.86in;font-size:210pt;line-height:1;font-weight:400;
  color:var(--eaccent);opacity:.11;letter-spacing:-.04em;}}
.pnum{{font-family:'Inter',sans-serif;font-size:10pt;font-weight:600;letter-spacing:.26em;
  text-transform:uppercase;color:var(--eaccent);}}
.pbig{{font-size:43pt;font-weight:600;line-height:1.1;letter-spacing:-.006em;margin-top:.24in;max-width:10.6in;}}
.pwhy{{font-size:15.5pt;line-height:1.5;color:var(--emuted);margin-top:.3in;max-width:9.6in;}}
.pwhy em{{color:var(--etext);}}
.plain{{font-family:'Inter',sans-serif;font-size:11pt;line-height:1.5;color:var(--emuted);
  margin-top:.26in;max-width:9.2in;font-weight:400;}}
"""

P = []
TOTAL = 22  # updated after build

def foot(n):
    return (f'<div class="foot"><div>Action for Animal Health &middot; Neku Edun</div>'
            f'<div>{n:02d} &nbsp;&mdash;&nbsp; {TOTAL}</div></div>')

def S(inner, n, esp=False):
    return f'<section class="slide{" esp" if esp else ""}">{inner}{foot(n)}</section>'

# 1 — title
P.append(S("""
<div class="title-mark">Advocacy Advisor &nbsp;&middot;&nbsp; Animal Health Systems Strengthening</div>
<div class="title-wrap">
  <div class="q">Three priorities for<br>Action for Animal Health<span class="accent">.</span></div>
  <div class="hair"></div>
  <div class="sub">The top three advocacy priorities for the next five years and why; the policy processes I&rsquo;d focus on and why; and what I&rsquo;d do in the first twelve months to make it happen.</div>
  <div class="byline">Neku Edun &nbsp;&nbsp;<span>&mdash;&nbsp; response to the assessment question</span></div>
</div>""", 1))

# 2 — the question, restated (so we answer it, not remember it)
P.append(S("""
<div class="eyebrow kick">What I was asked &mdash; kept in front of me the whole way</div>
<div class="body" style="justify-content:flex-start">
  <h1 style="max-width:11in">The question, in three parts.</h1>
  <div class="cols three" style="margin-top:.5in">
    <div class="col"><h3>One</h3><div class="h">Which three?</div><p>The top three advocacy priorities for strengthening animal health systems over the next five years &mdash; and why these, not the others.</p></div>
    <div class="col"><h3>Two</h3><div class="h">Which rooms?</div><p>The specific policy agendas and processes I&rsquo;d focus on to move them &mdash; and why those are the right ones.</p></div>
    <div class="col"><h3>Three</h3><div class="h">Which first steps?</div><p>What I&rsquo;d actually do in the first twelve months to get all three moving.</p></div>
  </div>
  <div class="take" style="margin-top:.44in">I looked at everything the coalition could work on, then chose. The slides that follow are the choice and the reasoning &mdash; sources shown as I go.</div>
</div>""", 2))

# 3 — thesis / ethos
P.append(S("""
<div class="eyebrow kick">Where the work stands today</div>
<div class="body" style="justify-content:flex-start;padding-top:.06in">
  <div class="quote">The argument has largely been <span class="accent">won on paper</span>. What hasn&rsquo;t moved is the <em>money</em>, the <em>delivery</em>, and the <em>counting</em>.</div>
  <div class="lead">&ldquo;One Health&rdquo; &mdash; the idea that human, animal and environmental health are one system &mdash; now appears in every major declaration. Nobody senior still needs convincing. But the systems that would actually deliver it (vets, disease monitoring, the medicine supply) are barely funded, and in most countries Brooke works in the animals they exist for are not even counted.</div>
  <div class="take" style="margin-top:.28in"><strong>So the job isn&rsquo;t more recognition. It&rsquo;s turning recognition into funded, working, measurable national systems &mdash; ones that keep running without Brooke pushing.</strong></div>
</div>""", 3))

# 4 — three gaps
P.append(S("""
<div class="eyebrow kick">The frame I read this role through &mdash; three gaps recognition left open</div>
<div class="body" style="justify-content:flex-start">
  <div class="cols three" style="margin-top:.1in">
    <div class="col"><h3>Gap one &middot; Financing</h3><div class="h">Recognised, not resourced.</div>
      <p>The systems that deliver One Health run on short-term grants that can vanish in a single budget review &mdash; not on core national budgets and standing rules.</p></div>
    <div class="col"><h3>Gap two &middot; Delivery</h3><div class="h">Agreed, not implemented.</div>
      <p>Good commitments are signed globally, then stall on the way to the clinic &mdash; no standard to adopt, no procurement, no trained hands to carry them out.</p></div>
    <div class="col"><h3>Gap three &middot; Visibility</h3><div class="h">Working, not counted.</div>
      <p>You cannot finance a system that doesn&rsquo;t count the animal, or protect a livelihood no ministry has on its books.</p></div>
  </div>
  <div class="take" style="margin-top:.5in">My three priorities are the direct answer to these three gaps &mdash; close the money gap, close the delivery gap, close the counting gap. And each strengthens a system that already exists rather than building a new one beside it.</div>
</div>""", 4))

# 5 — three shifts -> three priorities
P.append(S("""
<div class="eyebrow kick">Turn each gap into a priority &mdash; the whole answer on one page</div>
<div class="body top">
  <div class="rows">
    <div class="row"><div class="t"><strong>Priority 1 &mdash; Finance &amp; staff animal health inside the pandemic and One Health system.</strong><small>Closes the money gap. The widest lever, and the most doors still open.</small></div><div class="pill open">The money gap</div></div>
    <div class="row"><div class="t"><strong>Priority 2 &mdash; Turn the Essential Veterinary Medicines List into the tool that carries drug-resistance action into practice.</strong><small>Closes the delivery gap. Narrower fight &mdash; but Brooke has already built the tool.</small></div><div class="pill open">The delivery gap</div></div>
    <div class="row"><div class="t"><strong>Priority 3 &mdash; Make working animals visible in the systems that fund and plan agriculture.</strong><small>Closes the counting gap. Slowest to move, but the foundation the other two stand on.</small></div><div class="pill open">The counting gap</div></div>
  </div>
  <div class="take" style="margin-top:.4in">Three gaps, three priorities, in the order I&rsquo;d work them. The rest of the deck is the &ldquo;why&rdquo; and the &ldquo;how&rdquo;.</div>
</div>""", 5))

# 6 — five arenas of the role, ranked
P.append(S("""
<div class="eyebrow kick">The role names five arenas &mdash; I rank them by where the lever is widest</div>
<div class="body top">
  <div class="arenas">
    <div class="arena lead"><div class="top"><div class="an">One Health</div><div class="role">Lead &middot; Priority 1</div><div class="rd">Financing &amp; staffing inside the pandemic and One Health architecture.</div></div></div>
    <div class="arena lead"><div class="top"><div class="an">Pandemic prevention</div><div class="role">Lead &middot; Priority 1</div><div class="rd">The follow-up to the UN&rsquo;s 2026 pandemic summit, and the global fund behind it.</div></div></div>
    <div class="arena lead"><div class="top"><div class="an">Drug resistance</div><div class="role">Lead &middot; Priority 2</div><div class="rd">The medicines list, from agreement into procurement.</div></div></div>
    <div class="arena"><div class="top"><div class="an">Agri-food systems</div><div class="role">Build &middot; Priority 3</div><div class="rd">Count &amp; value the working animal &mdash; the foundation beneath the first two.</div></div></div>
    <div class="arena"><div class="top"><div class="an">Climate change</div><div class="role">Hold &middot; Evidence first</div><div class="rd">Build the evidence now; promote it only if the scoping study shows it makes the case.</div></div></div>
  </div>
  <div class="take" style="margin-top:.46in">Coverage of all five &mdash; ranked honestly by where the opening is real, not presented as five equal priorities. <em>Lead</em> = drive it; <em>Build</em> = grow it; <em>Hold</em> = evidence it, decide later.</div>
</div>""", 6))

# 7 — map onto A4AH's own five pillars
P.append(S("""
<div class="eyebrow kick">And they sit inside the coalition&rsquo;s own five pillars &mdash; not a new framework</div>
<div class="body top">
  <div class="arenas">
    <div class="arena"><div class="top"><div class="an">Access to services</div><div class="role">Priority 3</div><div class="rd">Count the animal, and services can be planned around it.</div></div></div>
    <div class="arena"><div class="top"><div class="an">The workforce</div><div class="role">Priority 1</div><div class="rd">Financing pays for the vets and animal-health workers.</div></div></div>
    <div class="arena lead"><div class="top"><div class="an">Medicines &amp; vaccines</div><div class="role">Priority 2</div><div class="rd">The Essential Medicines List closes this gap directly.</div></div></div>
    <div class="arena"><div class="top"><div class="an">Disease surveillance</div><div class="role">Priorities 1 &amp; 3</div><div class="rd">Funded monitoring; and you can only track what you count.</div></div></div>
    <div class="arena lead"><div class="top"><div class="an">One Health collaboration</div><div class="role">Priority 1</div><div class="rd">The room where financing is decided.</div></div></div>
  </div>
  <div class="take" style="margin-top:.46in">A4AH already advocates for all five pillars (a bold rule marks the two I&rsquo;d lead on). My three priorities are the financing, tools and evidence that make each pillar move &mdash; I&rsquo;m sharpening the coalition&rsquo;s own strategy, not replacing it.</div>
</div>""", 7))

# 8 — P1 divider
P.append(S("""
<div class="pghost">01</div>
<div class="pnum">Priority One</div>
<div class="body">
  <div class="pbig">Get animal health systems <span class="accent">financed and staffed</span> inside the pandemic &amp; One Health architecture.</div>
  <div class="pwhy">First &mdash; because it is the reason Action for Animal Health exists, and where the gap is widest and the most doors are still open. The recognition is there; <em>the money isn&rsquo;t</em>.</div>
</div>""", 8, esp=True))

# 9 — P1 number
P.append(S("""
<div class="eyebrow kick">The number I&rsquo;d put in front of every finance and health official</div>
<div class="body" style="justify-content:flex-start">
  <div class="nums">
    <div class="fig"><div class="n">0.6%</div><div class="cap">of all global health spending goes to animal health &mdash; under US$1&nbsp;billion a year for the veterinary systems 1.3&nbsp;billion people depend on.</div></div>
    <div class="fig"><div class="n neutral">$2.9tn</div><div class="cap">world military spending the same year &mdash; a record high, for context on scale.</div></div>
    <div class="fig"><div class="n sm">&lt;0.25%</div><div class="cap">of international aid goes to livestock &mdash; even though livestock is ~40% of farm income across low- and middle-income countries.</div></div>
  </div>
  <div class="take">This isn&rsquo;t a sympathy number &mdash; it&rsquo;s an <em>arithmetic</em> one: animal-health systems are the cheapest pandemic insurance we have. And the little funding there was is being <em>withdrawn</em> (the UK&rsquo;s Fleming Fund closed; US aid cut). Recognition rose while the budget fell.</div>
  <div class="src">Sources: WOAH, State of the World&rsquo;s Animal Health (2026) &mdash; 0.6% / &lt;US$1bn. SIPRI (2024) &mdash; military spending. A4AH coalition report &mdash; 40% of farm income / &lt;0.25% of aid.</div>
</div>""", 9))

# 10 — P1 processes
P.append(S("""
<div class="eyebrow kick">Priority One &mdash; the rooms I&rsquo;d work, read honestly</div>
<div class="body top">
  <div class="rows">
    <div class="row"><div class="t">Follow-up to the UN&rsquo;s September 2026 pandemic-prevention summit<small>The declaration is the headline; the financing decisions that follow it are where a coalition actually shifts money.</small></div><div class="pill open">Act now</div></div>
    <div class="row"><div class="t">The four UN agencies&rsquo; shared One Health plan &mdash; just extended to 2029<small>Renewed early 2026 with financing on the table &mdash; the clearest standing opening. (WHO, FAO, WOAH and the environment agency.)</small></div><div class="pill open">Act now</div></div>
    <div class="row"><div class="t">The Pandemic Fund &mdash; the global pot that pays for prevention<small>It already funds some animal-disease monitoring; A4AH has engaged it since 2022. Aim: make animal health a permanent line, not a one-off grant.</small></div><div class="pill open">Within reach</div></div>
    <div class="row"><div class="t">The WHO Pandemic Agreement &mdash; the new global treaty<small>One Health is already written into it. Here I defend and build on a win &mdash; I don&rsquo;t campaign on a timeline we don&rsquo;t control.</small></div><div class="pill won">Won &mdash; defend</div></div>
  </div>
</div>""", 10))

# 11 — P2 divider
P.append(S("""
<div class="pghost">02</div>
<div class="pnum">Priority Two</div>
<div class="body">
  <div class="pbig">Make the Essential Veterinary Medicines List the tool that carries drug-resistance action <span class="accent">from agreement into practice</span>.</div>
  <div class="pwhy">Second, not first, for a clear reason: the fight is narrower &mdash; but <em>Brooke has already built the tool</em>, so this is the fastest win available.</div>
</div>""", 11, esp=True))

# 12 — P2 the tool
P.append(S("""
<div class="eyebrow kick">A standard a country can adopt &mdash; not a slogan</div>
<div class="body" style="justify-content:flex-start">
  <div class="nums tight">
    <div class="fig" style="flex:0 0 3.3in"><div class="n">4 in 5</div><div class="cap">animal-health workers surveyed across ten countries said poor access to medicines and vaccines held back their work.</div></div>
    <div class="fig" style="flex:0 0 3.3in"><div class="n sm">&minus;10%</div><div class="cap">the cut in drug-resistant human deaths by 2030 that world governments committed to in 2024 &mdash; a target A4AH helped shape.</div></div>
  </div>
  <div class="take">Drug resistance means the medicines that treat infections stop working &mdash; and a large share of the world&rsquo;s antibiotics is used in animals. The <strong>Essential Veterinary Medicines List</strong> (the world&rsquo;s first, built by Brooke and the World Veterinary Association) is like the human &ldquo;essential medicines&rdquo; list: a short, evidence-based shortlist of the medicines a country&rsquo;s animals actually need. It turns &ldquo;use antibiotics responsibly&rdquo; into <em>something a government can buy against</em>. My job is to move it from a good idea into national rules.</div>
  <div class="src">Sources: A4AH coalition report &mdash; 80% (4 in 5) of those surveyed. UN General Assembly declaration on drug resistance (2024) &mdash; the &minus;10%-by-2030 target.</div>
</div>""", 12))

# 13 — P2 processes + adoption chain
P.append(S("""
<div class="eyebrow kick">Priority Two &mdash; the rooms, and the path from list to clinic</div>
<div class="body top">
  <div class="rows" style="margin-top:.12in">
    <div class="row"><div class="t">The global action plan on drug resistance, and the world leaders&rsquo; group behind it<small>Where &ldquo;essential veterinary medicines&rdquo; belongs as a named standard, and where top-level endorsement is won.</small></div><div class="pill open">Act now</div></div>
    <div class="row"><div class="t">The 5th global ministers&rsquo; conference on drug resistance (Abuja)<small>It slipped from mid-2026 &mdash; and that delay is exactly the window to get animal-health medicines named in the final text.</small></div><div class="pill open">Window open</div></div>
    <div class="row"><div class="t">The UN&rsquo;s new expert panel on drug resistance<small>A new body that decides what counts as best practice &mdash; the moment to get a tool like this list cited is now, while its work plan is being set.</small></div><div class="pill open">Window open</div></div>
  </div>
  <div class="chain">
    <div class="step"><div class="k">Step 1</div><div class="v">The List is cited as best practice globally.</div></div>
    <div class="step"><div class="k">Step 2</div><div class="v">A country writes it into its national drug-resistance plan.</div></div>
    <div class="step"><div class="k">Step 3</div><div class="v">It becomes a registration &amp; purchasing standard.</div></div>
    <div class="step"><div class="k">Step 4</div><div class="v">The right medicines reach the clinic.</div></div>
  </div>
  <div class="take" style="margin-top:.28in">The real measure of success is Step 2&ndash;3: a standard a ministry writes into its own plan beats any communiqu&eacute;. Early lists are already taking shape in <strong>Ethiopia, Kenya, Malawi and Zambia</strong>.</div>
</div>""", 13))

# 14 — P3 divider (reframed to systems/visibility)
P.append(S("""
<div class="pghost">03</div>
<div class="pnum">Priority Three</div>
<div class="body">
  <div class="pbig">Make working animals <span class="accent">visible</span> in the systems that fund and plan agriculture.</div>
  <div class="pwhy">Third &mdash; the slowest to move and the least &ldquo;Geneva-native&rdquo;, but the foundation the other two stand on: <em>you can&rsquo;t finance or protect what no one counts</em>. And it&rsquo;s the frame I&rsquo;m built for.</div>
</div>""", 14, esp=True))

# 15 — P3 number
P.append(S("""
<div class="eyebrow kick">A treasury number, in the language a minister already budgets in</div>
<div class="body" style="justify-content:flex-start">
  <div class="nums tight">
    <div class="fig" style="flex:0 0 3.1in"><div class="n">$567</div><div class="cap">a year, net, that one working donkey adds to a household &mdash; measured in Ethiopia (confidence range US$479&ndash;660).</div></div>
    <div class="fig" style="flex:0 0 2.8in"><div class="n sm neutral">13.3M</div><div class="cap">working horses, donkeys and mules in Ethiopia alone &mdash; up from 5.7M in 2004, yet largely absent from farm statistics.</div></div>
    <div class="fig" style="flex:0 0 2.8in"><div class="n sm neutral">~100M</div><div class="cap">working animals worldwide &mdash; the &ldquo;invisible livestock&rdquo; missing from most agricultural data.</div></div>
  </div>
  <div class="take"><strong>Get working animals onto the books the government already keeps</strong> &mdash; the livestock census and the farm-economy accounts. The number never travels alone: it goes <em>paired with a concrete ask</em> to the national statistics office to start counting them. And these animals are mostly part of <em>women&rsquo;s</em> working lives &mdash; in low-income countries, women grow 60&ndash;80% of the food &mdash; so counting them is also a gender-equality argument.</div>
  <div class="src">Sources: ILRI / PLOS ONE, working donkeys in Ethiopia (net value + range). A4AH coalition report &mdash; 13.3M equids, 60&ndash;80% of food grown by women. Brooke, &ldquo;Invisible Livestock&rdquo; (2022) &mdash; ~100M working animals.</div>
</div>""", 15))

# 16 — P3 exhibits
P.append(S("""
<div class="eyebrow kick">Priority Three &mdash; two examples, not two new campaigns</div>
<div class="body" style="justify-content:flex-start">
  <h1 style="font-size:32pt">Show the frame; don&rsquo;t multiply the fights.</h1>
  <div class="cols">
    <div class="col"><h3>Example A &mdash; Ethiopia</h3><div class="h">All three priorities, in one country.</div>
      <p>A4AH&rsquo;s own case-study country: a national One Health committee since 2017, ~13M working animals, and coalition members already on the ground &mdash; Brooke Ethiopia, ILRI&rsquo;s data, the vet association&rsquo;s weight. A local A4AH chapter (which the role asks me to help start) isn&rsquo;t a fourth priority &mdash; it&rsquo;s where all three are proven at once.</p></div>
    <div class="col"><h3>Example B &mdash; the donkey-skin trade</h3><div class="h">What happens when we don&rsquo;t count.</div>
      <p>Donkeys are killed for their skins for export. Demand pushes prices so high that a family whose animal is stolen can&rsquo;t afford to replace it &mdash; the asset is destroyed at both ends, and never once appears on a public ledger. The public campaign belongs to Brooke&rsquo;s campaigns team; I carry their evidence into the systems argument. One hand-off, not a second petition.</p></div>
  </div>
</div>""", 16))

# 17 — why this order
P.append(S("""
<div class="eyebrow kick">Why this order &mdash; three priorities, because each moves a different person</div>
<div class="body">
  <div class="quote" style="font-size:36pt">Widest lever, surest tool, deepest foundation.</div>
  <div class="cols three" style="margin-top:.5in">
    <div class="col"><h3>Priority 1 moves</h3><div class="h">The finance minister.</div><p>Core budget and standing rules &mdash; the money gap.</p></div>
    <div class="col"><h3>Priority 2 moves</h3><div class="h">The drug-resistance desk.</div><p>A standard to adopt and buy against &mdash; the delivery gap.</p></div>
    <div class="col"><h3>Priority 3 moves</h3><div class="h">The livestock ministry.</div><p>Counting the animal in the first place &mdash; the visibility gap.</p></div>
  </div>
  <div class="take" style="margin-top:.46in">Three readers, three rooms &mdash; and no two collapse into one. That is why they are three priorities, not one financing headline with two footnotes.</div>
</div>""", 17))

# 18 — five-year shape (phases, not years)
P.append(S("""
<div class="eyebrow kick">The five-year shape &mdash; phases, not fixed dates &mdash; and how we&rsquo;d know it worked</div>
<div class="body top">
  <div class="stage"><div class="lab">Phase 1 &middot; Get it in</div><div class="txt">Win the wording.<small>Financing language into the pandemic follow-up, the One Health plan and Pandemic Fund criteria; the medicines list into the drug-resistance bodies; working animals into a first national count.</small></div></div>
  <div class="stage"><div class="lab">Phase 2 &middot; Get it adopted</div><div class="txt">Where wording becomes budget lines.<small>Pandemic-fund allocations that name animal health; the medicines list written into national plans; the counting change copied beyond the first country.</small></div></div>
  <div class="stage"><div class="lab">Phase 3 &middot; Institutionalised</div><div class="txt">Self-sustaining &mdash; it keeps running without us pushing.<small>That is the definition of Brooke&rsquo;s Goal&nbsp;4 (embed change so it lasts). Targets I&rsquo;d set <em>with</em> the coalition, anchored in shared evidence &mdash; the 0.6%, the medicine survey, the household number.</small></div></div>
</div>""", 18))

# 19 — first twelve months (Listen/Connect/Test/Influence/Learn)
P.append(S("""
<div class="eyebrow kick">The first twelve months &mdash; set up to survive the handover</div>
<div class="body top">
  <div class="cols" style="gap:.7in;margin-top:.02in">
    <div class="col" style="border:none">
      <div class="stage" style="padding-top:.04in"><div class="lab">Listen</div><div class="txt">Meet members and officials; keep the crowded files open.<small>One question everywhere: what would need to be true for this to work in your ministry?</small></div></div>
      <div class="stage"><div class="lab">Connect &amp; test</div><div class="txt">Read the scoping study; pressure-test the frame.<small>Is climate or food security a genuine addition? Start the climate evidence &mdash; a folder now, not a campaign.</small></div></div>
      <div class="stage" style="border-bottom:none"><div class="lab">Influence, then learn &amp; scale</div><div class="txt">Draft the strategy with members; land first wins.<small>Run the skills-sharing group as a working session; get the medicines list into at least one live process; send the first minister&rsquo;s note from numbers we already have.</small></div></div>
    </div>
    <div class="col">
      <h3>How I&rsquo;d know it&rsquo;s working &mdash; early signs, not just wins</h3>
      <div class="rows" style="margin-top:.02in">
        <div class="row" style="padding:.11in 0"><div class="t" style="font-size:13pt">A named position on every key relationship (stakeholder map done)</div><div class="pill watch">Early</div></div>
        <div class="row" style="padding:.11in 0"><div class="t" style="font-size:13pt">Medicines-list language landed in at least one live process</div><div class="pill watch">Mid</div></div>
        <div class="row" style="padding:.11in 0"><div class="t" style="font-size:13pt">One more national list advanced; first minister&rsquo;s note delivered</div><div class="pill watch">Later</div></div>
        <div class="row" style="padding:.11in 0"><div class="t" style="font-size:13pt">Ethiopia chapter plan agreed; five-year strategy circulated &amp; signed off</div><div class="pill watch">Year-end</div></div>
      </div>
      <p style="font-size:12pt;line-height:1.5;color:var(--muted);margin-top:.18in;font-style:italic">One rule: the strategy doesn&rsquo;t circulate until the scoping study is read &mdash; a one-page check on what it said, and what it did not.</p>
    </div>
  </div>
</div>""", 19))

# 20 — risks + what I left out
P.append(S("""
<div class="eyebrow kick">Named risks &mdash; and what I deliberately chose not to do</div>
<div class="body" style="justify-content:flex-start;padding-top:.5in">
  <div class="cols">
    <div class="col"><h3>Where this could go wrong</h3>
      <div class="h" style="font-size:17pt">The scaffolding is going as we lean on it.</div>
      <p>Much of the drug-resistance groundwork was donor-funded; with the Fleming Fund closed and US aid withdrawing, that support is vanishing &mdash; which is exactly why Priority 1&rsquo;s core-budget argument matters to Priority 2&rsquo;s <em>survival</em>. And a <em>learning risk</em>: the scoping study isn&rsquo;t out yet, so I hold the ranking loosely &mdash; if it points elsewhere (climate, food security), I re-order rather than defend a guess. If Geneva stalls, Priorities 2 and 3 carry the first year.</p></div>
    <div class="col"><h3>What I left out &mdash; on purpose</h3>
      <div class="h" style="font-size:17pt">Advocacy is the files you decline to open.</div>
      <p><strong>Workforce &amp; disease-monitoring</strong> &mdash; real, but crowded and WOAH-led: support, don&rsquo;t plant a flag. <strong>A new counting app</strong> &mdash; over-engineering a problem that&rsquo;s political, not technical. <strong>A second donkey-skin petition</strong> &mdash; duplicates the campaigns team. <strong>A brand-new One Health resolution</strong> &mdash; watch, don&rsquo;t lead. <strong>The wins already won</strong> &mdash; cite them as proof, don&rsquo;t re-run them.</p></div>
  </div>
</div>""", 20))

# 21 — what I bring (personal, light)
P.append(S("""
<div class="eyebrow kick">A note on fit &mdash; why this frame is one I can actually run</div>
<div class="body" style="justify-content:flex-start">
  <h1 style="max-width:11in">I&rsquo;ve spent my career turning ground-level reality into the language institutions budget in.</h1>
  <div class="cols three" style="margin-top:.5in">
    <div class="col"><h3>Bottom of the pyramid</h3><p>Most of my work has been with people at the base of the economy &mdash; starting on the ground, finding the structural barrier, then fixing it at the system level.</p></div>
    <div class="col"><h3>Policy &amp; investment</h3><p>I translate a household&rsquo;s reality into the numbers a treasury or investor acts on &mdash; which is precisely what Priority 3 asks for.</p></div>
    <div class="col"><h3>A horsewoman</h3><p>And I care about these animals directly &mdash; so the case stays honest about the animal, not only the arithmetic.</p></div>
  </div>
  <div class="take" style="margin-top:.42in">Context only &mdash; the strategy stands on the evidence, not on me. But it&rsquo;s the kind of strategy I&rsquo;m built to deliver.</div>
</div>""", 21))

# 22 — close (ethos bookend)
P.append(S("""
<div class="eyebrow kick">In one line</div>
<div class="body">
  <div class="quote" style="font-size:38pt">Recognition is won. The work now is <span class="accent">money</span>, <span class="accent">delivery</span> and <span class="accent">counting</span>.</div>
  <div class="pwhy" style="max-width:10.2in;font-size:16.5pt;margin-top:.36in;color:var(--emuted)">Strengthen the systems that already exist &mdash; so they keep working without us. You don&rsquo;t win that by asking the world to care more &mdash;</div>
  <div class="quote" style="font-size:26pt;margin-top:.26in;max-width:10.4in">&mdash; you win it by showing it the <em>arithmetic</em> it can&rsquo;t afford to ignore.</div>
</div>""", 22, esp=True))

TOTAL = len(P)
# re-stamp footers with correct total
docP = []
for i, _ in enumerate(P, 1):
    pass  # footers already embedded; rebuild below to fix TOTAL

# rebuild footers now that TOTAL is known
def refoot(section_html, n):
    import re
    return re.sub(r'(<div>)\d{2}( &nbsp;&mdash;&nbsp; )\d+(</div></div>)',
                  rf'\g<1>{n:02d}\g<2>{TOTAL}\g<3>', section_html)

P = [refoot(s, i) for i, s in enumerate(P, 1)]

doc = ("<!doctype html><html><head><meta charset='utf-8'>"
       f"<style>{CSS}</style></head><body>" + "".join(P) + "</body></html>")
io.open(OUT_HTML, "w", encoding="utf-8").write(doc)
print("wrote", OUT_HTML, "slides:", len(P))
