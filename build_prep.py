#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Brooke / A4AH interview-prep BOOKLET. Colour-coded, plain, in Neku's voice. HTML -> PDF (A4)."""
import io, html as _h

INTER = "/Users/amanaatawodi/Hungerrush/deliverables/build/fonts"
GARA  = "/Users/amanaatawodi/Library/Fonts"
OUT_HTML = "/Users/amanaatawodi/Downloads/prompt-framework-main/BROOKE-A4AH-interview-prep.html"

CSS = f"""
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
  --paper:#F7F4EC; --ink:#1D1B16; --sub:#4B463D; --muted:#7C766B; --faint:#A79F92;
  --line:#E2DCCE; --hair:#D3CBBA;
  --task:#A2542C;      --task-bg:#F6ECE2;   --task-edge:#E4C8B2;
  --comp:#2F5D50;      --comp-bg:#E9F0EC;    --comp-edge:#C3D6CD;
  --obj:#9A6B12;       --obj-bg:#F7EFDC;     --obj-edge:#E7D2A2;
  --logi:#3E4A5B;      --logi-bg:#ECEEF2;    --logi-edge:#CDD4DE;
  --say-bg:#FBF9F3;    --say-edge:#E7DFCF;
  --trap:#9B3B2E;      --brg:#2F5D50;
}}
*{{margin:0;padding:0;box-sizing:border-box;}}
html,body{{-webkit-print-color-adjust:exact;print-color-adjust:exact;}}
@page{{size:210mm 297mm;margin:15mm 16mm 16mm 16mm;
  @bottom-center{{content:"Brooke  \\00B7  Advocacy Advisor  \\00B7  Interview prep  \\00B7  in confidence";
    font-family:'Inter';font-size:7pt;letter-spacing:.06em;color:#B7AF9F;}}
  @bottom-right{{content:counter(page);font-family:'Inter';font-size:8pt;font-weight:600;color:#9A9382;}}
}}
body{{font-family:'Gara',Georgia,serif;color:var(--ink);background:var(--paper);
  -webkit-font-smoothing:antialiased;text-rendering:geometricPrecision;font-size:11.5pt;line-height:1.5;}}

/* ---------- cover ---------- */
.cover{{height:265mm;display:flex;flex-direction:column;justify-content:center;page-break-after:always;}}
.cover .mark{{font-family:'Inter';font-size:9.5pt;font-weight:700;letter-spacing:.30em;color:var(--task);text-transform:uppercase;}}
.cover h1{{font-weight:600;font-size:41pt;line-height:1.04;letter-spacing:-.01em;margin-top:.28in;max-width:150mm;}}
.cover h1 em{{font-style:italic;color:var(--task);}}
.cover .sub{{font-family:'Inter';font-size:11pt;line-height:1.6;color:var(--sub);margin-top:.30in;max-width:150mm;}}
.cover .facts{{margin-top:.5in;border-top:1px solid var(--hair);padding-top:.24in;display:flex;gap:.5in;flex-wrap:wrap;}}
.cover .facts div{{font-family:'Inter';font-size:9pt;color:var(--muted);}}
.cover .facts b{{display:block;font-size:10.5pt;color:var(--ink);font-weight:600;margin-bottom:2px;}}
.cover .legend{{margin-top:.42in;display:flex;gap:.28in;flex-wrap:wrap;font-family:'Inter';font-size:8.5pt;font-weight:600;}}
.cover .legend span{{display:inline-flex;align-items:center;gap:6px;}}
.cover .legend i{{width:11px;height:11px;border-radius:3px;display:inline-block;}}

/* ---------- section band ---------- */
.band{{margin:0 0 .10in 0;padding:.16in .22in;border-radius:9px;color:#fff;page-break-after:avoid;page-break-inside:avoid;}}
.band .k{{font-family:'Inter';font-size:8.5pt;font-weight:700;letter-spacing:.22em;text-transform:uppercase;opacity:.85;}}
.band h2{{font-weight:600;font-size:22pt;line-height:1.05;margin-top:3px;}}
.band p{{font-family:'Inter';font-size:9.5pt;line-height:1.5;margin-top:6px;opacity:.92;max-width:160mm;}}
.band.task{{background:var(--task);}} .band.comp{{background:var(--comp);}}
.band.obj{{background:var(--obj);}} .band.logi{{background:var(--logi);}}

/* ---------- generic note / intro ---------- */
.lead{{font-family:'Inter';font-size:10pt;line-height:1.6;color:var(--sub);margin:.06in 0 .18in;}}
.lead b{{color:var(--ink);font-weight:600;}}

/* ---------- Q card ---------- */
.q{{border:1px solid var(--line);border-radius:11px;background:#fff;padding:.20in .24in .22in;
   margin-bottom:.16in;page-break-inside:avoid;position:relative;}}
.q.task{{border-left:4px solid var(--task);}} .q.comp{{border-left:4px solid var(--comp);}}
.q .head{{display:flex;align-items:flex-start;gap:11px;}}
.chip{{flex:0 0 auto;width:25px;height:25px;border-radius:50%;color:#fff;font-family:'Inter';
   font-weight:700;font-size:10.5pt;display:flex;align-items:center;justify-content:center;margin-top:2px;}}
.chip.task{{background:var(--task);}} .chip.comp{{background:var(--comp);}}
.q .qt{{font-weight:600;font-size:15pt;line-height:1.22;flex:1;}}
.star{{font-family:'Inter';font-size:7pt;font-weight:700;letter-spacing:.12em;color:var(--task);
   border:1px solid var(--task-edge);background:var(--task-bg);border-radius:20px;padding:2px 8px;
   white-space:nowrap;margin-top:4px;}}
.star.comp{{color:var(--comp);border-color:var(--comp-edge);background:var(--comp-bg);}}
.meta{{font-family:'Inter';font-size:9pt;line-height:1.5;color:var(--muted);margin:.10in 0 0 36px;}}
.meta b{{font-weight:600;color:var(--sub);}}
.tag{{display:inline-block;font-family:'Inter';font-size:7pt;font-weight:700;letter-spacing:.10em;
   border-radius:4px;padding:2px 6px;margin-right:5px;vertical-align:middle;}}
.tag.story{{color:var(--comp);background:var(--comp-bg);border:1px solid var(--comp-edge);}}

/* SAY THIS block */
.say{{margin:.12in 0 0 36px;background:var(--say-bg);border:1px solid var(--say-edge);border-radius:9px;
   padding:.15in .18in .16in;}}
.say .lab{{font-family:'Inter';font-size:7.5pt;font-weight:700;letter-spacing:.16em;color:var(--task);
   text-transform:uppercase;display:block;margin-bottom:6px;}}
.q.comp .say .lab{{color:var(--comp);}}
.say p{{font-size:12.5pt;line-height:1.62;color:#26231C;}}
.say p + p{{margin-top:.09in;}}
.say em{{font-style:italic;}}
.say .num{{background:#EFE7D6;border-radius:3px;padding:0 3px;font-style:italic;color:#7a5a1e;font-family:'Inter';font-size:9.5pt;font-weight:600;}}

/* small coloured notes */
.note{{font-family:'Inter';font-size:9pt;line-height:1.5;margin:.10in 0 0 36px;padding-left:11px;border-left:3px solid;}}
.note.trap{{border-color:var(--trap);color:#7c342a;}}
.note.brg{{border-color:var(--brg);color:#265046;}}
.note.push{{border-color:var(--faint);color:var(--muted);}}
.note b{{font-weight:700;letter-spacing:.04em;}}

/* ---------- tables ---------- */
table{{width:100%;border-collapse:collapse;font-family:'Inter';font-size:9pt;margin:.06in 0 .18in;
   page-break-inside:avoid;}}
th{{text-align:left;font-weight:700;font-size:7.5pt;letter-spacing:.10em;text-transform:uppercase;
   color:var(--muted);border-bottom:1.5px solid var(--hair);padding:7px 8px;}}
td{{border-bottom:1px solid var(--line);padding:7px 8px;color:var(--sub);vertical-align:top;line-height:1.45;}}
td b{{color:var(--ink);font-weight:600;}}
tr.hi td{{background:#FBF7EE;}}

/* map cards */
.maps{{display:flex;gap:.14in;margin:.06in 0 .18in;page-break-inside:avoid;}}
.mapc{{flex:1;border:1px solid var(--line);border-radius:9px;background:#fff;padding:.14in .16in;}}
.mapc .who{{font-family:'Inter';font-size:10pt;font-weight:700;color:var(--ink);}}
.mapc .role{{font-family:'Inter';font-size:8pt;font-weight:600;letter-spacing:.06em;color:var(--task);text-transform:uppercase;margin:2px 0 6px;}}
.mapc.c2 .role{{color:var(--comp);}} .mapc.c3 .role{{color:var(--logi);}}
.mapc p{{font-family:'Inter';font-size:8.7pt;line-height:1.5;color:var(--muted);}}

h3.sub{{font-family:'Inter';font-size:8.5pt;font-weight:700;letter-spacing:.18em;text-transform:uppercase;
   color:var(--task);margin:.10in 0 .06in;page-break-after:avoid;}}
h3.sub.comp{{color:var(--comp);}} h3.sub.obj{{color:var(--obj);}} h3.sub.logi{{color:var(--logi);}}
ul.clean{{list-style:none;margin:.02in 0 .16in;}}
ul.clean li{{font-family:'Inter';font-size:9.5pt;line-height:1.55;color:var(--sub);padding-left:16px;position:relative;margin-bottom:5px;}}
ul.clean li:before{{content:"\\2022";position:absolute;left:0;color:var(--accent);font-size:.8em;top:.05em;}}
ul.clean li b{{color:var(--ink);font-weight:600;}}
.spacer{{height:.1in;}}
"""

def esc(s): return s  # content is hand-written, allow inline tags

# helper builders -----------------------------------------------------------
def band(cls, kicker, title, sub=""):
    p = f"<p>{sub}</p>" if sub else ""
    return f'<div class="band {cls}"><div class="k">{kicker}</div><h2>{title}</h2>{p}</div>'

def q(cls, num, question, assessing, say, star="", story="", trap="", brg="", push=""):
    star_html = f'<div class="star {"comp" if cls=="comp" else ""}">{star}</div>' if star else ""
    story_html = f'<span class="tag story">{story}</span>' if story else ""
    if isinstance(say, str): say = [say]
    say_ps = "".join(f"<p>{s}</p>" for s in say)
    notes = ""
    if brg:  notes += f'<div class="note brg"><b>BRIDGE TO BROOKE &rarr;</b> {brg}</div>'
    if trap: notes += f'<div class="note trap"><b>WATCH OUT &rarr;</b> {trap}</div>'
    if push: notes += f'<div class="note push"><b>IF PUSHED &rarr;</b> {push}</div>'
    if assessing:
        meta = f'<div class="meta">{story_html}<b>They\u2019re checking:</b> {assessing}</div>'
    elif story_html:
        meta = f'<div class="meta">{story_html}</div>'
    else:
        meta = ""
    return (f'<div class="q {cls}"><div class="head"><div class="chip {cls}">{num}</div>'
            f'<div class="qt">{question}</div>{star_html}</div>'
            f'{meta}'
            f'<div class="say"><span class="lab">Say this, in your words</span>{say_ps}</div>'
            f'{notes}</div>')

B = []  # blocks

# ============================ COVER ============================
B.append(f"""
<div class="cover">
  <div class="mark">Brooke &middot; Action for Animal Health</div>
  <h1>Interview prep.<br>Every likely question, and the <em>answer in your own voice</em>.</h1>
  <div class="sub">Advocacy Advisor (Animal Health Systems Strengthening). This is your read-before booklet:
  what each question is really testing, and words you can actually say, grounded in your real career, in your rhythm.
  Read the <b>green</b> section first. That&rsquo;s where the hour is won.</div>
  <div class="facts">
    <div><b>Wed 9 September, 12:30 to 1:30</b>Microsoft Teams &middot; ~1 hour</div>
    <div><b>Ellie Parravani</b>External Affairs Advisor</div>
    <div><b>Anna Marry</b>Global Head of Policy &amp; Advocacy</div>
    <div><b>Suzie Mackenzie</b>HR Manager</div>
    <div><b>Format</b>Competency-based + 10-min task + 5-min Q&amp;A</div>
  </div>
  <div class="legend">
    <span><i style="background:#A2542C"></i>Task questions</span>
    <span><i style="background:#2F5D50"></i>Competency questions</span>
    <span><i style="background:#9A6B12"></i>Objections to defuse</span>
    <span><i style="background:#3E4A5B"></i>Logistics &amp; your questions</span>
  </div>
</div>
""")

# ============================ THE HOUR ============================
B.append('<h3 class="sub">Read this first, the hour, and where it&rsquo;s actually won</h3>')
B.append("""
<table>
<tr><th>Segment</th><th>Time</th><th>What it means for you</th></tr>
<tr><td><b>Welcome / logistics</b></td><td>~5 min</td><td>Warm and brief. HR housekeeping (see the last section).</td></tr>
<tr><td><b>Your presentation</b></td><td><b>10 min</b></td><td>Done, it&rsquo;s the deck + script. Don&rsquo;t over-rehearse it at the expense of the competency block.</td></tr>
<tr><td><b>Task Q&amp;A</b></td><td>~5 min</td><td>Only <b>3 to 4 questions</b> get asked. The starred Task questions cover them.</td></tr>
<tr class="hi"><td><b>Competency questions</b></td><td><b>~30 to 35 min</b></td><td><b>This is the big one, 6 to 8 questions + follow-ups. Spend most of your prep on the green section.</b></td></tr>
<tr><td><b>Your questions + wrap</b></td><td>~5 to 10 min</td><td>Ask 2 to 3 from the list at the end. It&rsquo;s scored.</td></tr>
</table>
""")
B.append('<p class="lead"><b>How to answer.</b> Task questions, two or three tight sentences, then stop. '
 'Competency questions, one story, about <b>90 seconds</b>: a line of setup, a line on what was yours to do, '
 'most of it on what <b>you</b> did, and a close on the result with a number. Brevity reads as confidence. '
 'After a strong answer, stop talking, the silence is yours.</p>')

B.append('<h3 class="sub">Read the room, who is likely asking what</h3>')
B.append("""
<div class="maps">
  <div class="mapc c1"><div class="who">Ellie Parravani</div><div class="role">External Affairs Advisor</div>
    <p>Communications, positioning, influencing, writing. Aim your <b>comms</b> and <b>stakeholder</b> answers here, and mention the written brief behind your talk.</p></div>
  <div class="mapc c2"><div class="who">Anna Marry</div><div class="role">Head of Policy &amp; Advocacy</div>
    <p>Strategy, coalition consensus, systems thinking (Goal 4), the task substance. Your <b>toughest technical scrutiny</b>, give her your depth.</p></div>
  <div class="mapc c3"><div class="who">Suzie Mackenzie</div><div class="role">HR Manager</div>
    <p>Values, inclusion, motivation, behaviours, logistics. Aim your <b>warmth</b> and your <b>story</b> answers here.</p></div>
</div>
""")

# ============================ PART A ============================
B.append(band("task", "Part A", "Questions on the task",
  "Only 3 to 4 of these get asked in the 5-minute slot. The five starred ones cover almost anything they can throw. "
  "Keep each to two or three sentences, then stop."))

B.append(q("task", 1,
  "&ldquo;Walk us through how you chose these three, why these, and not the others?&rdquo;",
  "Is there a <b>method</b> behind the picks, or just opinion, and can you defend what you dropped.",
  ["I started by mapping everything the coalition could work on, not just the obvious few, and then I ranked them by one question: where is the opening widest? Where has the recognition already been won, but the money, the delivery or the counting hasn&rsquo;t followed yet?",
   "That gave me three gaps, and so three priorities. Finance the systems. Turn the medicines list into national rules. And get working animals actually counted in the systems that fund agriculture. I chose by leverage, not by passion, and I&rsquo;m happy to tell you exactly what I left out, and why it didn&rsquo;t make the top three."],
  star="MOST LIKELY",
  trap="Don&rsquo;t just relist the three priorities, explain the <em>filter</em> you used, and name one thing you deliberately dropped. That&rsquo;s what shows judgement."),
)

B.append(q("task", 2,
  "&ldquo;The financing scoping study isn&rsquo;t out yet, isn&rsquo;t it risky to rank ahead of it?&rdquo;",
  "Intellectual honesty and adaptability, do you hold your own view loosely.",
  ["Yes, and I&rsquo;ve built for exactly that. I hold the ranking loosely, and I wouldn&rsquo;t circulate the strategy until that study has been read properly. If it surfaces climate or food security as a bigger lever than I&rsquo;ve assumed, I re-order. What I won&rsquo;t do is ship a guess ahead of the evidence and then defend it out of pride."],
  star="MOST LIKELY",
  brg="This is your honesty showing, it makes every other confident answer more credible, not less."),
)

B.append(q("task", 3,
  "&ldquo;Pick one process, how would you <em>actually</em> influence it? What&rsquo;s your route in?&rdquo;",
  "Process literacy, can you tell a live, open text from a closed one.",
  ["Take the One Health resolution. It&rsquo;s negotiated between January and March, so the window is right now, which means the job is to get language in before the text sets, not after. I&rsquo;d do that through coalition members who are already in-country and can carry the wording into the room, and I&rsquo;d line it up with the financing brief so the ask arrives with evidence attached.",
   "I wouldn&rsquo;t spend the year campaigning on a treaty whose timeline I don&rsquo;t control. I&rsquo;d work the resolution, and I&rsquo;d work the Pandemic Fund criteria, because that&rsquo;s where the money actually gets decided."],
  star="MOST LIKELY"),
)

B.append(q("task", 4,
  "&ldquo;How would you measure success in the first twelve months, honestly?&rdquo;",
  "M&amp;E maturity, you understand that real advocacy wins are late and lumpy.",
  ["Honestly, by early signals, not by trophies, because the big wins usually land after year one. So: a named position on every relationship that matters. Our medicines-list language showing up in at least one live policy process. The first national list actually moving forward. And by the end of the year, the Ethiopia chapter agreed and the five-year strategy signed off by the coalition.",
   "Those are the leading indicators. If they&rsquo;re green, the wins come later, and whoever comes back from leave inherits momentum, not a standing start."],
  star="MOST LIKELY"),
)

B.append(q("task", 5,
  "&ldquo;It&rsquo;s a coalition, how do you build consensus when members disagree on priorities?&rdquo;",
  "Anna&rsquo;s core question. Do you <b>convene</b>, or do you impose.",
  ["I&rsquo;d bring a clear read to <em>start</em> the conversation, not to end it. So the ranking is my starting position, it&rsquo;s tested with members before anything is fixed. Consensus holds when people can see their own priority living inside the shared frame, and that&rsquo;s why I built it as three gaps: a member focused on medicines, one focused on financing, and one focused on data can all see themselves in it.",
   "Where they still genuinely diverge, I sequence rather than drop, we do yours first and mine next, rather than one of us losing. That&rsquo;s how a coalition stays a coalition."],
  star="MOST LIKELY (Anna)",
  brg="This is the single most important task answer for Anna. Lead with &ldquo;a starting position, not a verdict.&rdquo;"),
)

B.append('<p class="lead"><em>The four below are unlikely in a 5-minute slot, skim, don&rsquo;t memorise.</em></p>')

B.append(q("task", 6,
  "&ldquo;What&rsquo;s your single strongest number, and can you defend it?&rdquo;",
  "Can you stand behind a figure and say where it came from.",
  ["The 0.6%, that&rsquo;s animal health&rsquo;s share of global health spending, from WOAH&rsquo;s own 2026 report. It&rsquo;s their figure, it&rsquo;s current, and it reframes the whole ask, from &lsquo;please care more&rsquo; to &lsquo;this is the cheapest pandemic insurance on the table.&rsquo;"],
  push="If they push on the $2.9tn military-spending comparison, pivot, that&rsquo;s just scale illustration. Your hard points are the 0.6% and the Fleming Fund closing."),
)

B.append(q("task", 7,
  "&ldquo;Summarise your three priorities in 30 seconds.&rdquo;",
  "A compression test, have this cold.",
  ["Money, delivery, counting. One, finance and staff animal health inside the pandemic and One Health system. Two, turn Brooke&rsquo;s Essential Veterinary Medicines List into national rules on drug resistance. Three, get working animals counted in the systems that already fund agriculture. In one line: strengthen what already exists, so it keeps running without us."]),
)

B.append(q("task", 8,
  "&ldquo;How exactly does this serve Brooke&rsquo;s Goal 4, systems change?&rdquo;",
  "You know their new strategy; you&rsquo;re not freelancing.",
  ["Goal 4 is about embedding change so it&rsquo;s scaled and sustained, and all three of my priorities are designed to become self-sustaining. Wording that goes into a budget line. A medicines list that goes into national procurement. Animals that go onto the government&rsquo;s own books. Once those are in, they keep running without Brooke pushing every year. That&rsquo;s systems change, not a one-off win that fades when the project ends."]),
)

B.append(q("task", 9,
  "&ldquo;Where does climate fit?&rdquo;",
  "Discipline, do you resist bolting on a fourth priority.",
  ["At evidence-first, not as a fourth priority. I&rsquo;d build the case now and promote it hard <em>if</em> the scoping study shows the lever is real. The whole thesis is: embed animal health into the agendas that already have money and attention, not invent another one that has to fight for oxygen."]),
)

B.append(q("task", 10,
  "&ldquo;How is priority three really advocacy, and not just research?&rdquo;",
  "Can you turn a number into an ask.",
  ["Because the number never travels alone. It&rsquo;s always paired with a concrete ask, to the national statistics office, to put working animals into the livestock census. The research is the lever; the census change is the win. If the animal isn&rsquo;t counted, it&rsquo;s invisible to every budget that follows."]),
)

B.append(q("task", 11,
  "&ldquo;If you only had budget for two, what would you drop?&rdquo;",
  "Prioritisation under real constraint.",
  ["I&rsquo;d hold priority three at evidence-level and lead on one and two, because two has a ready-made tool and a fast win, and one is the financing that keeps two alive. But I&rsquo;d say that to the coalition openly and decide it together, I wouldn&rsquo;t quietly starve a priority and hope no one noticed."]),
)

B.append(q("task", 12,
  "&ldquo;How would you use communications to position A4AH as the expert?&rdquo;",
  "Ellie&rsquo;s core question.",
  ["Communications is how the advocacy actually gets into the room. So, op-eds and letters timed to live policy moments, not published into a vacuum. Member voices carrying it, not just Brooke&rsquo;s. And consistent positioning of A4AH as <em>the</em> expert on animal-health financing, done with Brooke&rsquo;s comms team. The written brief behind my presentation is part of that too, it&rsquo;s the credible thing you leave on the record."],
  star="LIKELY (Ellie)", trap=""),
)

B.append(q("task", 13,
  "&ldquo;One person, parental-leave cover, is this plan realistic?&rdquo;",
  "Can you scope to a term and hand over cleanly.",
  ["It&rsquo;s realistic precisely because it&rsquo;s scoped to a defined term: the strategy agreed, real momentum in one live process per priority, and a clean handover, every relationship documented with a named next step. I&rsquo;d rather over-deliver on a tight, honest year than leave behind a half-built campaign for whoever returns."]),
)

B.append(q("task", 14,
  "&ldquo;Biggest risks, and how do you mitigate them?&rdquo;",
  "Do you see the threats to your own plan.",
  ["Three. Funding is retreating, the Fleming Fund has closed, US aid has been cut, which is exactly why priority one&rsquo;s core-budget argument matters more, not less. There&rsquo;s a learning risk, the scoping study isn&rsquo;t out yet, so I hold the ranking loosely. And there&rsquo;s over-reach, a one-person post gets pulled into eight processes at once, so honestly, half the strategy is the discipline to say no."]),
)

# ============================ PART B ============================
B.append(band("comp", "Part B", "The competency half, where the hour is won",
  "Thirty-plus minutes, six to eight questions with follow-ups. One story each, ~90 seconds, mostly &lsquo;I&rsquo;. "
  "Your two workhorses are the Presidency and Ride to Shine, if you&rsquo;ve just used one, reach for the other."))

# story bank
B.append('<h3 class="sub comp">Your story bank, five stories, real numbers, each covers 2 to 3 competencies</h3>')
B.append("""
<ul class="clean">
<li><b>PRESIDENCY</b>, Technical Adviser to the Presidency of Nigeria on animal breeding, at the founding of the country&rsquo;s first Federal Ministry of Livestock Development. Worked with <b>FAO</b> on genetics and artificial insemination to help farmers who lost livestock in the <b>Maiduguri floods</b> rebuild with more productive animals, then insisted the value chain be built too, so higher yield actually became household income.</li>
<li><b>RIDE TO SHINE</b>, the charity you founded to open equestrian sport to disadvantaged children in West Africa. Grew it from access into <b>building veterinary and welfare capacity</b>, supporting West African vets to get international exposure and training (including South America / Argentine breeding programmes) and bring it home, deliberately so the knowledge <em>stays in-country</em>. This is literally Brooke&rsquo;s Goal 4, lead with it.</li>
<li><b>MALAIK</b>, founded an early African impact-investing &amp; equity-crowdfunding platform. Built a network of <b>40+ high-net-worth investors</b> and closed a <b>$250,000</b> round for a South African social enterprise; <b>CNN named it one of five leading African innovations</b>. Was slightly ahead of the regulatory environment, your honest setback, and the lesson that&rsquo;s guided you since: the people closest to a problem know the fix; what they lack is access.</li>
<li><b>MELTWATER (MEST)</b>, Country Director Nigeria, then Regional Director Africa. Spearheaded MEST&rsquo;s entry into Nigeria, backed early-stage founders, and built a network of <b>500+ Pan-African investors, advisers and mentors</b>; ran the MEST Africa Summit.</li>
<li><b>MASTERCARD</b>, led the Centre for Innovative Teaching and Learning (West Africa); ran an EdTech accelerator across <b>four regions</b> and co-designed a <b>$20M</b> initiative across <b>20 African countries</b> with Ministries of Education, gender inclusion, especially girls, tied to dignified work; represented the Foundation at the <b>UN General Assembly</b>.</li>
<li><b>EQUINE (Highview / polo)</b>, <b>BSc Equestrian Sports Science</b>; founded and ran a UK breeding &amp; horse-management operation (Highview Stables); <b>Hurlingham-licensed polo coach</b>. Your hands-on, technical animal-welfare credibility, use it whenever &ldquo;you&rsquo;re not from the sector&rdquo; is in the air.</li>
</ul>
<p class="lead">Where you see a <span class="say"><span class="num">[your number]</span></span>-style highlight in an answer, drop in the real figure if you have it (vets trained, milk-yield multiple, children reached). One number per story makes it land. And expect a follow-up on <em>every</em> story, usually &ldquo;what was <b>your</b> specific role?&rdquo;, &ldquo;what would you do differently?&rdquo;, or &ldquo;how did you handle the resistance?&rdquo; Have one extra sentence ready.</p>
""")

B.append('<h3 class="sub comp">Story-coverage grid, so you never tell the same story twice</h3>')
B.append("""
<table>
<tr><th>Competency</th><th>Lead story</th><th>Backup</th></tr>
<tr><td>Policy / government influence</td><td><b>PRESIDENCY</b> (Presidency + FAO)</td><td>Ride to Shine (Argentina)</td></tr>
<tr><td>Coalition / partnership</td><td><b>RIDE TO SHINE</b> (Embassy + vets)</td><td>Presidency (govt + FAO)</td></tr>
<tr><td>Communication that moved people</td><td><b>PRESIDENCY</b> (value-chain reframe)</td><td>Meltwater (pitch / fundraise)</td></tr>
<tr><td>Strategy under uncertainty</td><td><b>MALAIK</b> (ahead of regulation)</td><td>Presidency</td></tr>
<tr><td>Working autonomously</td><td><b>RIDE TO SHINE / MALAIK</b> (from zero)</td><td>Meltwater (led expansion)</td></tr>
<tr><td>Setback / resilience</td><td><b>MALAIK</b></td><td>, </td></tr>
<tr><td>Measurable change, bottom of pyramid</td><td><b>MELTWATER / MASTERCARD</b></td><td>Livestock genetics (Presidency)</td></tr>
<tr><td>Systems change (Goal 4)</td><td><b>RIDE TO SHINE</b> (capacity stays)</td><td>Presidency (value chain)</td></tr>
<tr><td>Diversity &amp; inclusion</td><td><b>Whole-career access thread</b></td><td>Mastercard (girls)</td></tr>
<tr><td>Conflict / disagreement</td><td><b>PRESIDENCY</b> (production-only pushback)</td><td>, </td></tr>
</table>
""")

# competency Qs
B.append(q("comp", 0,
  "&ldquo;Tell me about yourself&rdquo; / &ldquo;Talk us through your background.&rdquo;",
  "Can you turn a varied CV into <b>one thread</b> that points straight at this job.",
  ["I&rsquo;m a horsewoman first, I have a degree in equine sports science, I&rsquo;ve bred and managed horses my whole life, I&rsquo;m a licensed polo coach, and I played polo professionally and represented Nigeria internationally. But professionally, the thread through everything I&rsquo;ve done is working at the intersection of policy, investment and real, measurable change for people at the bottom of the pyramid.",
   "I started by founding Malaik, an early African impact-investing and equity-crowdfunding platform, we built a network of over forty investors and closed a quarter-of-a-million-dollar round for a South African social enterprise, and CNN named it one of five leading African innovations. I&rsquo;d realised the people closest to a problem usually already know the fix; what they lack is access to capital. That took me to the Meltwater school, where I led the expansion across Africa and built a network of more than five hundred investors and advisers around young founders. Then the Mastercard Foundation, where I co-designed a twenty-million-dollar education programme across twenty African countries and represented the Foundation at the UN General Assembly, and learned that change doesn&rsquo;t last unless the institution itself changes.",
   "Most recently I&rsquo;ve been Technical Adviser to the Presidency of Nigeria on animal breeding, at the founding of the country&rsquo;s first Federal Ministry of Livestock Development, working with FAO to help farmers who lost everything in the Maiduguri floods rebuild with more productive animals. And running underneath all of it, Ride to Shine, the charity I founded eleven years ago, which went from giving disadvantaged children access to horses to building veterinary capacity that <em>stays</em> in Nigeria. That last idea, that for a working animal, welfare and livelihood are the same thing, is exactly why I&rsquo;m sitting here."],
  star="ALWAYS FIRST",
  trap="Don&rsquo;t narrate the CV in date order. Lead with the thread, welfare = livelihoods, and land on Brooke."),
)

B.append(q("comp", 1,
  "&ldquo;Tell me about a time you influenced a policy or a senior government decision-maker.&rdquo;",
  "Influencing at national / international level, the #1 criterion in the job description.",
  ["Nigeria had just stood up its first-ever Federal Ministry of Livestock Development, an enormous livestock economy, but productivity that was extremely low. As Technical Adviser to the Presidency, my job was to turn a breeding brief into something that actually reached farmers.",
   "So I brought the evidence on improved genetics and artificial insemination, I built the case at Presidency level, and I partnered with FAO to run it for the farmers who&rsquo;d lost their animals in the Maiduguri floods. But I pushed on one thing hard, I said producing more milk isn&rsquo;t the win on its own. If a family produces ten times more milk and no one buys it, we&rsquo;ve solved nothing. So we designed the value chain in too, connecting farmers to processors and markets.",
   "The result was that families rebuilt with animals producing many times the yield of the indigenous stock <span class=\"num\">[the multiple, if you have it]</span>, and it became a livelihoods programme, not just an agriculture one. That&rsquo;s the instinct I&rsquo;d bring to A4AH: influence the decision, but design for what actually happens on the ground."],
  story="PRESIDENCY", star="VERY LIKELY"),
)

B.append(q("comp", 2,
  "&ldquo;Describe coordinating a partnership where members wanted different things.&rdquo;",
  "Partnerships and coordinating coalitions, the core of running A4AH.",
  ["When I was building the veterinary side of Ride to Shine, I could see Nigeria had huge gaps in veterinary and breeding expertise, and the usual fix was flying experts in for a few days, who then left with the knowledge. I wanted capacity that <em>stayed</em>.",
   "So I had to align some very different partners around one shared goal, the Argentine Embassy, Argentine vets and breeding programmes, and Nigerian practitioners, each of whom wanted slightly different things. The frame that held them together was simple: train Nigerians in Argentina, and bring the knowledge home. Everyone could see themselves in that.",
   "The result was Nigerian vets and practitioners trained and embedded back home <span class=\"num\">[number, if you have it]</span>, and the capability stayed in the country. That&rsquo;s exactly how I&rsquo;d run A4AH, a shared frame each member can see themselves inside, rather than one member&rsquo;s agenda winning."],
  story="RIDE TO SHINE", star="VERY LIKELY (Anna)",
  brg="End on the sentence &ldquo;that&rsquo;s exactly how I&rsquo;d run A4AH&rdquo;, it turns a story into a job answer."),
)

B.append(q("comp", 3,
  "&ldquo;Give an example of communication that changed minds.&rdquo;",
  "Compelling communication, Ellie&rsquo;s lens.",
  ["In the Presidency work, the room saw the win as &lsquo;produce more milk.&rsquo; I re-framed it for the decision-makers as household economics instead, here&rsquo;s what an indigenous animal&rsquo;s small yield earns a family, here&rsquo;s what a crossbred animal earns, and here&rsquo;s the catch: yield with no buyer changes nothing.",
   "Once it was framed as money in a household&rsquo;s pocket rather than litres of milk, the whole programme was redesigned around the value chain. That&rsquo;s the same reason my presentation puts $567, what one working animal is worth to a family each year, in front of a finance minister, instead of a welfare slogan. I lead with the listener&rsquo;s bottom line."],
  story="PRESIDENCY", star="LIKELY (Ellie)"),
)

B.append(q("comp", 4,
  "&ldquo;Tell me about setting strategy, or a big call, with incomplete information.&rdquo;",
  "Strategic thinking; comfort with ambiguity.",
  ["Malaik is the clearest one. I committed to a clear direction, democratising access to capital through equity crowdfunding, while the regulation in the market was still catching up to the idea. I couldn&rsquo;t wait for perfect conditions, so I structured it to adapt as the rules formed.",
   "Honestly, we were slightly ahead of our time, and that taught me something I&rsquo;ve used ever since: back the direction, but build in a checkpoint. It&rsquo;s exactly why my five-year strategy for Brooke has an explicit gate on the scoping study, commit to the frame, but leave a real point to re-read the evidence and adjust."],
  story="MALAIK", star="LIKELY"),
)

B.append(q("comp", 5,
  "&ldquo;Describe working autonomously to deliver with little direction.&rdquo;",
  "Works autonomously, an explicit JD line, and it&rsquo;s a one-person post.",
  ["Both Malaik and Ride to Shine I founded and ran from nothing, I set the strategy, built the partnerships, raised the money, delivered, and in Ride to Shine&rsquo;s case kept it going for eleven years. There was no one handing me a plan; the plan was mine to make and mine to answer for.",
   "So a solo, defined-term post doesn&rsquo;t worry me at all, that kind of ownership is the environment I&rsquo;m most comfortable in. What I&rsquo;ve learned is that autonomy works when you&rsquo;re ruthless about priorities and disciplined about the handover, so nothing lives only in your own head."],
  story="RIDE TO SHINE / MALAIK", star="LIKELY"),
)

B.append(q("comp", 6,
  "&ldquo;Tell me about a time something stalled or failed. What did you do?&rdquo;",
  "Resilience, honesty, and what you <b>learned</b>.",
  ["With Malaik, we were ahead of the regulatory environment, so the platform couldn&rsquo;t scale the way I&rsquo;d intended, the market and the rules simply weren&rsquo;t ready yet.",
   "But what I took from it has shaped everything since. I saw very clearly that the entrepreneurs we backed already understood their own problems, what they lacked was access: to capital, to institutions, to decision-makers. So instead of reading it as &lsquo;the idea was wrong,&rsquo; I read it as &lsquo;the job is to remove the access barrier,&rsquo; and that&rsquo;s become the through-line of my whole career, including this role, where the job is to get working animals access to the agendas that hold the money."],
  story="MALAIK", star="LIKELY",
  trap="Close on the lesson and how it shaped later wins, never leave the answer sitting on the failure."),
)

B.append(q("comp", 7,
  "&ldquo;Give an example of measurable change for people who are often overlooked.&rdquo;",
  "Results plus values, your signature.",
  ["Two come to mind. At Meltwater I found young African founders who had real talent but no access to networks or capital, ran them through the Accra programme, invested, and supported them through later fundraising, and I built a network of more than five hundred investors and advisers around them. At Mastercard, during COVID, I co-designed a twenty-million-dollar programme across twenty countries to get quality education to children cut off when schools closed, especially girls, who were most at risk of never going back.",
   "In both, the instinct was the same one this role needs: find the structural barrier keeping people out, and remove it, so the change actually reaches the people at the bottom, not just the ones already near the front."],
  story="MELTWATER / MASTERCARD", star="LIKELY"),
)

B.append(q("comp", 8,
  "&ldquo;How do you approach systems change versus one-off wins?&rdquo;",
  "Systems thinking, they will ask, because Goal 4 is named in the strategy.",
  ["The version of change I actually care about is the one that survives me. With Ride to Shine I deliberately stopped importing expertise for a few days at a time, and instead built local capacity, training Nigerian vets so the knowledge stayed in the country and the system needed us less over time.",
   "That&rsquo;s Brooke&rsquo;s Goal 4 in practice, embedding change so it&rsquo;s scaled and sustained. And it&rsquo;s the exact test I set every priority in my presentation against: does it keep running without Brooke pushing it every year? If it needs us forever, it isn&rsquo;t systems change, it&rsquo;s a subscription."],
  story="RIDE TO SHINE", star="VERY LIKELY (Anna)"),
)

B.append(q("comp", 9,
  "&ldquo;Why Brooke, why this role, why now?&rdquo;",
  "Motivation and fit, Suzie&rsquo;s lens.",
  ["Because this is the first advocacy role I&rsquo;ve seen where all the threads of my career actually meet. I&rsquo;m a horsewoman, working equids aren&rsquo;t an abstraction to me. My career has been policy, investment and measurable change for people at the bottom of the pyramid. And I&rsquo;ve just spent time inside Nigeria&rsquo;s livestock system, where an animal <em>is</em> a family&rsquo;s income, its food security and its savings account all at once.",
   "So I don&rsquo;t see animal welfare and human welfare as competing agendas, with working horses, donkeys and mules, they&rsquo;re the same agenda. Brooke is where I get to focus everything I&rsquo;ve learned on exactly that, across countries, rather than inside one national system."],
  story="", star="VERY LIKELY (Suzie)"),
)

B.append(q("comp", 10,
  "&ldquo;What do you know about Brooke and Action for Animal Health?&rdquo;",
  "Homework and genuine interest.",
  ["Brooke works on the welfare of working horses, donkeys and mules and the communities that depend on them, and it hosts Action for Animal Health, a coalition of around a dozen core members pushing animal health up the global agenda. A4AH&rsquo;s wins include getting One Health language into the WHO Pandemic Agreement and into the 2024 UN declaration on drug resistance.",
   "And your new global strategy launches in April 2027, with Goal 4 on systems change, strengthening the systems, institutions and norms so change is embedded and sustained. That&rsquo;s the frame my whole presentation deliberately sits inside."],
  story="", star="POSSIBLE"),
)

B.append(q("comp", 11,
  "&ldquo;How do you embed diversity and inclusion in your work?&rdquo;",
  "Values and inclusive practice, Brooke&rsquo;s advert leans hard on this; likely from Suzie.",
  ["Honestly, my whole career has been about who gets <em>excluded</em> from access, to capital, to education, to the people making decisions, and about building the bridge across that gap. I&rsquo;ve worked across Africa with entrepreneurs, with girls shut out of school, with smallholder farmers, and my method is always to start from the people closest to the problem rather than parachute an answer in.",
   "As a global-majority woman who&rsquo;s had to open a few doors that weren&rsquo;t built for me, inclusion isn&rsquo;t a line in a policy for me, it&rsquo;s the actual method I work by."],
  story="", star="LIKELY (Suzie)"),
)

B.append(q("comp", 12,
  "&ldquo;Tell me about managing competing priorities or deadlines.&rdquo;",
  "Organisation and focus, pointed, because it&rsquo;s a one-person post.",
  ["I&rsquo;ve run parallel demands for years, a Presidency advisory role, Ride to Shine, and my own commitments all at once. The way I keep that from collapsing is being ruthless about what only I can do, versus what I can delegate or simply decline, and sequencing things rather than trying to do everything at the same time.",
   "That&rsquo;s exactly why my strategy for Brooke names what I would <em>not</em> do. In a solo post, half the job is protecting the focus, because the fastest way to fail is to get pulled into eight things and finish none of them."],
  story="PRESIDENCY", star="LIKELY"),
)

B.append(q("comp", 13,
  "&ldquo;Give an example of adapting your communication to very different audiences.&rdquo;",
  "Communication range.",
  ["In a single week in the Nigeria work I&rsquo;ve spoken to the Presidency, to FAO, and to a farmer who&rsquo;d just lost his cattle, same goal, three completely different registers. With ministers I lead with the economics. With farmers I start by asking what they actually need, not by telling them. With funders I show the mechanism, how the money turns into a result.",
   "Meeting each person where they are, in their language, is the skill this whole role runs on, it&rsquo;s the difference between being heard and being right in an empty room."],
  story="PRESIDENCY", star="LIKELY (Ellie)"),
)

B.append(q("comp", 14,
  "&ldquo;Tell me about a time you disagreed with a colleague or a manager.&rdquo;",
  "Constructive conflict, can you challenge on substance and stay collaborative.",
  ["In the Presidency programme there was a real push to measure success purely on production yield, more milk, more meat. I disagreed, and I said so: more milk with no buyer helps no one, and we&rsquo;d be reporting a number that didn&rsquo;t change a single household&rsquo;s life.",
   "But I did it with evidence, not ego, I brought the value-chain design as the fix, rather than just objecting. The programme was broadened to build the market side in, and it became a stronger piece of work for it. That&rsquo;s how I handle disagreement: hard on the substance, easy on the person, and always arrive with the alternative."],
  story="PRESIDENCY", star="POSSIBLE"),
)

B.append(q("comp", 15,
  "&ldquo;What&rsquo;s a development area for you?&rdquo;",
  "Self-awareness, without naming a core requirement of the job.",
  ["The deep technical vocabulary of animal health and One Health, I come with senior, transferable experience rather than fifteen years inside this specific sector. I&rsquo;m honest about that. But I close gaps fast: to build this presentation I went straight to the primary sources and the coalition&rsquo;s own flagship report, rather than relying on summaries. In the role I&rsquo;d pair that speed with the coalition members who already hold the technical depth, which is how a coalition is meant to work anyway."],
  story="", star="POSSIBLE",
  trap="Never say &lsquo;I&rsquo;m a perfectionist,&rsquo; and never name something that&rsquo;s a core requirement of the job."),
)

# ============================ OBJECTIONS ============================
B.append(band("obj", "Part C", "The three objections, defuse them before they grow",
  "Interviewers probe the gap in a CV. Yours are predictable, and each has a clean answer. "
  "Don&rsquo;t wait to be cornered, weave these in yourself where they fit."))

B.append(q("comp", 1,
  "&ldquo;You&rsquo;re not from the animal-health / One Health sector.&rdquo;",
  "",
  ["I&rsquo;d actually push back on that gently. My degree is in equine sports science, anatomy, breeding, genetics, reproductive science, welfare, I&rsquo;ve run a breeding operation, and I&rsquo;m a licensed coach, so animal health and welfare aren&rsquo;t new to me at all. And at Presidency level I&rsquo;ve been doing animal-health-systems strengthening directly: breeding protocols, laboratory capability, reproductive-health processes, semen screening. Where I&rsquo;m newer is the specific One Health policy vocabulary, and I close that fast: I went straight to the primary sources and A4AH&rsquo;s own report to build this presentation. I bring the senior, transferable experience your advert explicitly values, on top of genuine technical grounding."]),
)
# override chip colour to obj via inline? keep comp look but section band signals it. fine.

B.append(q("comp", 2,
  "&ldquo;Your background is investment and entrepreneurship, is advocacy really a fit?&rdquo;",
  "",
  ["Advocacy <em>is</em> influence, evidence and money moving systems, and that&rsquo;s precisely what I&rsquo;ve done my whole career, whether it was getting capital to founders or making a livestock case to the Presidency. I&rsquo;ve advocated at the highest level of a national government. The coalition rooms are the same skill at a different table, read the room, bring the evidence, make the ask land."]),
)

B.append(q("comp", 3,
  "&ldquo;This is parental-leave cover, why would someone with your background take it, and will you commit?&rdquo;",
  "",
  ["Because the mission is a genuine fit, not a step down, working equids are where my life and my career actually meet. And I treat a defined term as a feature, not a drawback: a scoped, deliverable year with a clean handover, done to a standard whoever returns can build straight on top of. I&rsquo;d far rather do one focused year properly than not do this work at all."]),
)

# ============================ LOGISTICS ============================
B.append(band("logi", "Part D", "Logistics, your questions, and two things to remember",
  "Have quick, plain answers ready for HR, and walk in as the person the role was written for."))

B.append('<h3 class="sub logi">Housekeeping Suzie may cover</h3>')
B.append("""
<ul class="clean">
<li><b>Right to work in the UK</b>, you&rsquo;re UK-based (Moreton-in-Marsh). Confirm your status plainly and briefly.</li>
<li><b>Location</b>, you&rsquo;re already in the UK, so London Bridge hybrid (min one day a week) is genuinely workable, say so with confidence; it&rsquo;s a quiet advantage over overseas candidates.</li>
<li><b>Availability / notice / start date</b>, know your answer. It&rsquo;s leave cover, so start-timing matters to them.</li>
<li><b>Salary expectations</b>, have a researched range. If pushed early: &ldquo;I&rsquo;d want to understand the full role, but I&rsquo;m comfortable in the range you&rsquo;ve advertised.&rdquo;</li>
</ul>
""")

B.append('<h3 class="sub logi">Questions YOU should ask, have 3 to 4 ready (it&rsquo;s scored)</h3>')
B.append("""
<ul class="clean">
<li>&ldquo;The financing scoping study lands this month, what are you hoping it changes, and is there an early view of where it&rsquo;s pointing?&rdquo;</li>
<li>&ldquo;Where does the coalition currently <em>disagree</em> most on priorities, and where would you want me to force alignment first?&rdquo;</li>
<li>&ldquo;As parental-leave cover, what would make this a clear success by the end of the term, and what does a clean handover look like to you?&rdquo;</li>
<li>&ldquo;How does the Global Policy &amp; Advocacy team want to use external communications this year, where&rsquo;s the appetite?&rdquo; <em>(one for Ellie)</em></li>
</ul>
""")

B.append("""
<div class="q comp" style="border-left-color:var(--logi)">
  <div class="head"><div class="chip comp" style="background:var(--logi)">&#9733;</div>
  <div class="qt">Two things to remember on the day</div></div>
  <div class="say" style="border-color:var(--logi-edge);background:var(--logi-bg)">
    <span class="lab" style="color:var(--logi)">Hold these</span>
    <p><b>Brevity is confidence.</b> Land the point, then stop. The silence after a good answer is working for you, not against you.</p>
    <p><b>You are exactly who they described.</b> A global-majority candidate with senior, transferable experience, comfortable with power <em>and</em> with people at the bottom of the pyramid, who has literally sat inside a national livestock system. Walk in as the person the role was written for, because you are.</p>
  </div>
</div>
""")

doc = ("<!doctype html><html><head><meta charset='utf-8'>"
       f"<style>{CSS}</style></head><body>" + "".join(B) + "</body></html>")
io.open(OUT_HTML, "w", encoding="utf-8").write(doc)
print("wrote", OUT_HTML, "blocks:", len(B))
