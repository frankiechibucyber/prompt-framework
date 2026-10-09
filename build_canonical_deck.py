#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""CANONICAL-CFE presales deck — 20-min customer-facing introduction to Canonical.
   One source -> both a readable markdown deck (CANONICAL-CFE-deck.md) and a
   Canonical-branded 16:9 HTML (-> Chromium PDF). Rebalanced for a *Cloud* Field
   Engineer role (round 3): Ubuntu Pro is the security anchor; Canonical Kubernetes/AI
   and Canonical private cloud carry equal weight; every number sourced.
   To swap/reorder, edit SLIDES — md and PDF regenerate together (Tala knob)."""
import io, html

PRESENTER = "Oghene Akpoyibo"          # TODO confirm the name to print
INTER = "/Users/amanaatawodi/Hungerrush/deliverables/build/fonts"
OUT_HTML = "/Users/amanaatawodi/Downloads/prompt-framework-main/CANONICAL-CFE-deck.html"
OUT_MD   = "/Users/amanaatawodi/Downloads/prompt-framework-main/CANONICAL-CFE-deck.md"
TOTAL = 15

CSS = f"""
@font-face{{font-family:'Inter';font-weight:400;src:url('file://{INTER}/Inter-Regular.ttf');}}
@font-face{{font-family:'Inter';font-weight:400;font-style:italic;src:url('file://{INTER}/Inter-Italic.ttf');}}
@font-face{{font-family:'Inter';font-weight:500;src:url('file://{INTER}/Inter-Medium.ttf');}}
@font-face{{font-family:'Inter';font-weight:600;src:url('file://{INTER}/Inter-SemiBold.ttf');}}
@font-face{{font-family:'Inter';font-weight:700;src:url('file://{INTER}/Inter-Bold.ttf');}}

:root{{
  --paper:#FFFFFF; --ink:#17141A; --sub:#3C333F; --muted:#6B626D; --faint:#ABA2AC;
  --line:#EAE4EA; --hair:#DED6DE;
  --aub:#772953; --orange:#E95420; --accent:#E95420;
  --dbg:#2C001E; --dtext:#F4EEF1; --dmuted:#C8AEBE; --dline:#4A1E3B; --dacc:#F08b5b;
}}
*{{margin:0;padding:0;box-sizing:border-box;}}
html,body{{-webkit-print-color-adjust:exact;print-color-adjust:exact;}}
@page{{size:13.333in 7.5in;margin:0;}}
body{{font-family:'Inter',-apple-system,Segoe UI,sans-serif;color:var(--ink);
  -webkit-font-smoothing:antialiased;text-rendering:geometricPrecision;}}

.slide{{position:relative;width:13.333in;height:7.5in;background:var(--paper);
  padding:.82in 1.05in .72in 1.15in;display:flex;flex-direction:column;
  page-break-after:always;overflow:hidden;}}
.slide:last-child{{page-break-after:auto;}}
.slide.dark{{background:var(--dbg);color:var(--dtext);}}
.slide.dark::before{{content:"";position:absolute;left:0;top:0;bottom:0;width:.13in;background:var(--orange);}}

.eyebrow{{font-weight:600;font-size:11pt;letter-spacing:.22em;text-transform:uppercase;color:var(--aub);}}
.dark .eyebrow{{color:var(--dacc);}}
.eyebrow .accent{{color:var(--accent);}}
.kick{{margin-bottom:.40in;}}
.foot{{position:absolute;left:1.15in;right:1.05in;bottom:.44in;display:flex;
  justify-content:space-between;align-items:center;font-size:8.5pt;letter-spacing:.16em;
  text-transform:uppercase;color:var(--faint);padding-top:10px;border-top:.5px solid var(--hair);}}
.dark .foot{{color:var(--dmuted);border-top:.5px solid var(--dline);}}

.body{{flex:1;display:flex;flex-direction:column;justify-content:center;}}
.body.top{{justify-content:flex-start;}}

h1{{font-weight:700;font-size:44pt;line-height:1.06;letter-spacing:-.014em;}}
.quote{{font-weight:600;font-size:38pt;line-height:1.20;letter-spacing:-.008em;max-width:11.3in;}}
.lead{{font-size:20pt;line-height:1.5;color:var(--sub);max-width:10.6in;margin-top:.28in;}}
.take{{font-size:18pt;line-height:1.46;color:var(--sub);max-width:11.1in;margin-top:.26in;}}
.take strong{{color:var(--ink);font-weight:600;}}
.dark .take{{color:var(--dmuted);}} .dark .take strong{{color:var(--dtext);}}
em{{font-style:italic;}} strong{{font-weight:600;}}
.accent{{color:var(--accent);}}
.hair{{width:.7in;height:3px;background:var(--orange);margin:.28in 0;}}

.src{{font-size:9.5pt;line-height:1.4;letter-spacing:.01em;color:var(--faint);
  margin-top:.26in;font-weight:400;max-width:11.4in;}}
.dark .src{{color:var(--dmuted);}}

.pnum-tag{{font-size:11pt;font-weight:600;letter-spacing:.20em;text-transform:uppercase;
  color:var(--orange);margin-bottom:.14in;}}
.phead{{font-weight:700;font-size:29pt;line-height:1.14;letter-spacing:-.008em;max-width:11.5in;margin-bottom:.06in;}}
.phead .accent{{color:var(--accent);}}

.nums{{display:flex;gap:.7in;align-items:flex-start;margin:.26in 0 .06in;flex-wrap:nowrap;}}
.fig{{display:flex;flex-direction:column;flex:1;}}
.fig .n{{font-weight:700;font-size:50pt;line-height:.92;height:.80in;display:flex;align-items:flex-end;
  letter-spacing:-.03em;color:var(--orange);font-feature-settings:"tnum";}}
.fig .n.neutral{{color:var(--aub);}}
.fig .cap{{font-size:14pt;line-height:1.34;color:var(--muted);margin-top:.18in;max-width:3.4in;}}

.rows{{margin-top:.16in;display:flex;flex-direction:column;max-width:11.7in;}}
.row{{display:grid;grid-template-columns:1fr auto;gap:.45in;align-items:center;
  padding:.19in 0;border-top:1px solid var(--hair);}}
.row:last-child{{border-bottom:1px solid var(--hair);}}
.row .t{{font-size:17.5pt;line-height:1.26;}}
.row .t small{{display:block;font-style:italic;font-size:13.5pt;color:var(--muted);margin-top:5px;}}
.pill{{font-size:9.5pt;font-weight:600;letter-spacing:.05em;text-transform:uppercase;
  padding:6px 13px;border-radius:3px;white-space:nowrap;align-self:center;
  border:1px solid var(--orange);color:var(--orange);}}

.cols{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:.7in;margin-top:.36in;}}
.col h3{{font-size:11pt;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--orange);
  margin-bottom:.14in;padding-bottom:.12in;border-bottom:1px solid var(--hair);}}
.col .h{{font-size:21pt;font-weight:700;line-height:1.12;margin-bottom:.12in;letter-spacing:-.006em;color:var(--aub);}}
.col p{{font-size:14.5pt;line-height:1.42;color:var(--muted);}}

.stage{{display:grid;grid-template-columns:3.3in 1fr;gap:.5in;padding:.18in 0;
  border-top:1px solid var(--hair);align-items:baseline;}}
.stage:last-child{{border-bottom:1px solid var(--hair);}}
.stage .lab{{font-size:12pt;font-weight:600;letter-spacing:.07em;text-transform:uppercase;color:var(--aub);}}
.stage .lab .a{{color:var(--orange);}}
.stage .txt{{font-size:16.5pt;line-height:1.32;}}

.title-mark{{font-size:11pt;font-weight:600;letter-spacing:.22em;text-transform:uppercase;color:var(--dmuted);}}
.title-wrap{{flex:1;display:flex;flex-direction:column;justify-content:flex-end;padding-bottom:.30in;}}
.title-wrap .q{{font-size:52pt;font-weight:700;line-height:1.05;letter-spacing:-.016em;max-width:11.5in;}}
.title-wrap .sub{{font-size:18pt;line-height:1.46;color:var(--dmuted);margin-top:.06in;max-width:10in;}}
.byline{{margin-top:.40in;font-size:13pt;font-weight:500;letter-spacing:.02em;color:var(--dtext);}}
.byline span{{color:var(--dmuted);font-weight:400;}}
.pwhy{{font-size:20pt;line-height:1.46;color:var(--dmuted);margin-top:.30in;max-width:10.6in;}}
.pwhy em{{color:var(--dtext);}}
"""

SLIDES = []
def add(inner, md, dark=False):
    SLIDES.append((inner, dark, md))

# 1 — title (customer-facing: no internal meta)
add("""
<div class="title-mark">An introduction to Canonical</div>
<div class="title-wrap">
  <div class="q">Trusted open source,<br>from the host to the AI cluster<span class="accent">.</span></div>
  <div class="hair"></div>
  <div class="sub">How Canonical's products solve the problems already on your infrastructure roadmap &mdash; at your pace, not on day one.</div>
  <div class="byline">%s</div>
</div>""" % PRESENTER,
"""## 1 · Title  *(~0:40)*
**Trusted open source, from the host to the AI cluster.**
How Canonical's products solve the problems already on your infrastructure roadmap — at your pace, not on day one.
*Presenter: %s.*""" % PRESENTER, dark=True)

# 2 — the lens
add("""
<div class="eyebrow kick">How I'll use our 20 minutes</div>
<div class="body">
  <div class="quote">I'll introduce Canonical through the <span class="accent">problems you're already facing</span> &mdash; not a product tour.</div>
  <div class="take"><strong>Four problems shape most infrastructure roadmaps in 2026.</strong> For each, I'll show where Canonical fits, what you'd <em>keep</em>, and what you'd change &mdash; fitting around the estate you already run, never a big-bang day one.</div>
</div>""",
"""## 2 · The lens  *(~0:35)*
> I'll introduce Canonical through the **problems you're already facing**, not a product tour.

Four problems shape most 2026 roadmaps. For each: where Canonical fits, what you'd **keep**, what you'd change — fitting around what you already run, never a big-bang day one.""")

# 3 — four problems
add("""
<div class="eyebrow kick">Where you probably are today</div>
<div class="body">
  <div class="rows">
    <div class="row"><div class="t"><strong>1 &nbsp; Security &amp; end-of-life debt</strong><small>CVEs pile up, LTS releases age out, CentOS is gone, and audits demand FIPS / CIS you don't have.</small></div><div class="pill">Patch &amp; comply</div></div>
    <div class="row"><div class="t"><strong>2 &nbsp; Cost &amp; lock-in shock</strong><small>VMware / Broadcom repricing, per-socket licences, and cloud bills that only go up.</small></div><div class="pill">Spend</div></div>
    <div class="row"><div class="t"><strong>3 &nbsp; Operational burden</strong><small>Too many bespoke stacks, no paved path, platform teams drowning in day-2 toil.</small></div><div class="pill">Toil</div></div>
    <div class="row"><div class="t"><strong>4 &nbsp; AI-readiness</strong><small>GPU scheduling, an MLOps path to production, and protecting the model and data while in use.</small></div><div class="pill">AI</div></div>
  </div>
  <div class="take" style="margin-top:.22in">These are <em>problems</em>, not products. Everything after this connects back to one of them.</div>
</div>""",
"""## 3 · The four problems  *(~1:30)*
1. **Security & end-of-life debt** — CVEs, LTS aging out, CentOS gone, FIPS/CIS demanded. → *Patch & comply*
2. **Cost & lock-in shock** — VMware/Broadcom repricing, per-socket licences, rising cloud bills. → *Spend*
3. **Operational burden** — bespoke stacks, no paved path, day-2 toil. → *Toil*
4. **AI-readiness** — GPU scheduling, MLOps to prod, protect model+data in use. → *AI*

Problems, not products. Everything after connects back to one.""")

# 4 — thesis
add("""
<div class="eyebrow kick">The one idea</div>
<div class="body">
  <div class="quote">Standardize the layer you're already fighting &mdash; the <span class="accent">OS and its security</span> &mdash; then extend the same operating model up the stack, at your pace.</div>
  <div class="take"><strong>You don't rip anything out on day one.</strong> Make what you already run secure and supported, then grow into Kubernetes, AI and private cloud on the <em>same</em> model, from the same vendor.</div>
</div>""",
"""## 4 · The thesis  *(~0:35)*
> Standardize the layer you're already fighting — **the OS and its security** — then extend the same operating model up the stack, at your pace.

**Not day one.** Make what you already run secure and supported, then grow into Kubernetes, AI and private cloud on the *same* model.""")

# 5 — who Canonical is
add("""
<div class="eyebrow kick">Who Canonical is</div>
<div class="body">
  <div class="phead">Canonical publishes Ubuntu &mdash; and supports the whole stack, <span class="accent">from the kernel to AI</span>.</div>
  <div class="nums">
    <div class="fig"><div class="n">~90%</div><div class="cap">Of public-cloud workloads run on Linux &mdash; and Ubuntu is the most popular Linux on the cloud, with optimized images on AWS, Azure, Google, IBM and Oracle.</div></div>
    <div class="fig"><div class="n neutral">26.04 LTS</div><div class="cap">&ldquo;Resolute Raccoon,&rdquo; the latest long-term-support release, shipped April 2026 &mdash; a predictable, dated cadence you can plan a fleet around.</div></div>
    <div class="fig"><div class="n neutral">20+ yrs</div><div class="cap">Canonical has published and commercially supported Ubuntu since 2004 &mdash; a platform you can standardize on for the long term.</div></div>
  </div>
  <div class="take" style="margin-top:.22in">One supported stack, from the smallest device to the largest cloud &mdash; <strong>one vendor, one contract.</strong></div>
  <div class="src">Source: FOSS Post, 2026 (public-cloud Linux share).</div>
</div>""",
"""## 5 · Who Canonical is  *(~0:50)*
**Canonical publishes Ubuntu and supports the whole stack, kernel to AI.**
- **~90%** of public cloud is Linux; Ubuntu is the most popular Linux on the cloud, with optimized images on AWS/Azure/Google/IBM/Oracle.
- **26.04 LTS "Resolute Raccoon"** (latest LTS) shipped April 2026 — predictable dated cadence.
- **20+ yrs** — Canonical has published and commercially supported Ubuntu since 2004.
- One supported stack, smallest device to largest cloud — **one vendor, one contract.**

*Source: FOSS Post 2026 (public-cloud Linux share).*""")

# 6 — Product 1: Ubuntu Pro (value + numbers)
add("""
<div class="pnum-tag">Product one &middot; security &amp; compliance</div>
<div class="body">
  <div class="phead">Ubuntu Pro turns the Ubuntu you <span class="accent">already run</span> into a patched, compliant fleet.</div>
  <div class="nums">
    <div class="fig"><div class="n">5 &rarr; 10 yr</div><div class="cap">Free Ubuntu LTS gives 5 years of fixes; Pro extends that to 10 &mdash; across Main <em>and</em> the 23,000+ Universe packages.</div></div>
    <div class="fig"><div class="n">0 reboots</div><div class="cap">Livepatch fixes kernel CVEs on the running machine &mdash; now on Arm64 too. Reboots become planned, not forced.</div></div>
    <div class="fig"><div class="n neutral">FIPS</div><div class="cap">NIST-certified crypto, plus CIS / DISA-STIG hardening built in &mdash; the controls your auditors ask for.</div></div>
  </div>
  <div class="take" style="margin-top:.22in">Priced <strong>per machine, not per socket</strong> &mdash; and a single physical-host subscription also covers every Ubuntu guest running on it.</div>
</div>""",
"""## 6 · Product 1 — Ubuntu Pro  *(~1:45)*
**Turns the Ubuntu you already run into a patched, compliant fleet — one attach token, nothing reinstalled.**
- **5 → 10 yr:** free LTS = 5; Pro = 10, across Main *and* the **23,000+ Universe packages**.
- **0 reboots:** Livepatch fixes kernel CVEs on the running machine — now Arm64 too.
- **FIPS + CIS:** NIST-certified crypto + CIS/DISA-STIG hardening built in.
- Priced **per machine, not per socket**; a physical host also covers every Ubuntu guest running on it.""")

# 7 — Ubuntu Pro: how it works + the FIPS-lag nuance
add("""
<div class="pnum-tag">Product one &middot; how it actually works</div>
<div class="body top">
  <div class="phead">One command attaches the fleet. Then <span class="accent">four streams</span> keep it patched and audit-ready.</div>
  <div class="stage"><div class="lab"><span class="a">1 &middot; Attach</span></div><div class="txt"><code>pro attach &lt;token&gt;</code> &mdash; turns the streams on for a machine you already run. No reinstall, no migration.</div></div>
  <div class="stage"><div class="lab"><span class="a">2 &middot; ESM</span></div><div class="txt">esm-infra patches the core OS packages (Main); esm-apps patches the 23,000+ community packages (Universe) &mdash; both to 10 years.</div></div>
  <div class="stage"><div class="lab"><span class="a">3 &middot; Livepatch</span></div><div class="txt">High/Critical <em>kernel</em> CVEs patched on the running kernel; the rest of the OS is ESM's job.</div></div>
  <div class="stage"><div class="lab"><span class="a">4 &middot; Comply &amp; manage</span></div><div class="txt">The Ubuntu Security Guide (USG) applies DISA-STIG / CIS hardening. FIPS-certified modules ship on the already-certified LTSes (22.04 today) &mdash; so a FIPS need guides your LTS choice. Landscape manages the fleet.</div></div>
</div>""",
"""## 7 · Ubuntu Pro — how it works  *(~1:10)*
**One command; four streams.**
1. **Attach** — `pro attach <token>`; no reinstall.
2. **ESM** — esm-infra (core OS packages, Main) + esm-apps (23,000+ community packages, Universe), both to 10 yr.
3. **Livepatch** — High/Critical *kernel* CVEs on the running kernel; the rest of the OS is ESM's job.
4. **Comply & manage** — the Ubuntu Security Guide (USG) applies DISA-STIG/CIS; **FIPS-certified on the LTSes that have completed certification (22.04 today; newer follow — so it guides which LTS a FIPS shop picks)**; Landscape manages the fleet.""")

# 8 — Product 2: Canonical Kubernetes + AI (26.04 features)
add("""
<div class="pnum-tag">Product two &middot; Kubernetes &amp; AI</div>
<div class="body top">
  <div class="phead">The same trusted open source, now for <span class="accent">Kubernetes and AI</span> &mdash; on a base built for GPUs.</div>
  <div class="rows">
    <div class="row"><div class="t"><strong>Canonical Kubernetes &amp; MicroK8s</strong><small>Conformant K8s laptop&rarr;data centre; the Kubernetes LTS gets <strong>10 years</strong> of security patching.</small></div><div class="pill">Platform</div></div>
    <div class="row"><div class="t"><strong>26.04 is built for AI</strong><small>Native NVIDIA CUDA <em>and</em> AMD ROCm in the repos &mdash; GPU toolchains ship supported, not bolted on.</small></div><div class="pill">GPU-ready</div></div>
    <div class="row"><div class="t"><strong>Charmed Kubeflow</strong><small>Supported MLOps on NVIDIA DGX, serving NVIDIA's packaged models (NIMs) through KServe &mdash; GPU to served model.</small></div><div class="pill">MLOps</div></div>
    <div class="row"><div class="t"><strong>Confidential computing</strong><small>26.04 host+guest confidential VMs on Intel TDX / AMD SEV &mdash; protect model + data in use.</small></div><div class="pill">Confidential AI</div></div>
  </div>
</div>""",
"""## 8 · Product 2 — Canonical Kubernetes + AI  *(~1:50)*
**Same trusted open source, now for Kubernetes and AI — on a base built for GPUs.**
- **Canonical Kubernetes / MicroK8s** — conformant K8s laptop→data centre; **Kubernetes LTS = 10 years** patching.
- **26.04 is built for AI** — native **NVIDIA CUDA + AMD ROCm** in the repos, supported.
- **Charmed Kubeflow** — MLOps on NVIDIA DGX, serving NVIDIA's packaged models (NIMs) via KServe.
- **Confidential computing** — 26.04 host+guest confidential VMs on Intel TDX + AMD SEV.""")

# 9 — Product 3: Canonical private cloud (absorbs operating model; role-relevant)
add("""
<div class="pnum-tag">Product three &middot; your own cloud</div>
<div class="body top">
  <div class="phead">Canonical private cloud: the <span class="accent">whole stack from bare metal to Kubernetes</span> &mdash; one model, one contract.</div>
  <div class="stage"><div class="lab"><span class="a">Bare metal</span> &middot; MAAS</div><div class="txt">Provision physical servers like cloud instances.</div></div>
  <div class="stage"><div class="lab"><span class="a">Private cloud</span> &middot; MicroCloud / OpenStack</div><div class="txt">Your own cloud on your own hardware &mdash; no per-socket tax. MicroCloud for the edge, OpenStack at scale.</div></div>
  <div class="stage"><div class="lab"><span class="a">Storage</span> &middot; Ceph</div><div class="txt">Software-defined storage under it all, supported on the same base.</div></div>
  <div class="stage"><div class="lab"><span class="a">Automation + apps</span> &middot; Juju, Kubernetes</div><div class="txt">Juju automates the run-and-upgrade work as reusable code; containers and AI on top.</div></div>
  <div class="take" style="margin-top:.16in">This is what a Canonical field team actually deploys. What competitors sell as <strong>four products from four vendors</strong>, Canonical supports as one.</div>
</div>""",
"""## 9 · Product 3 — Canonical private cloud  *(~1:55)*
**The whole stack from bare metal to Kubernetes — one model, one contract.**
- **Bare metal — MAAS:** provision physical servers like cloud instances.
- **Private cloud — MicroCloud / OpenStack:** your own cloud on your hardware, no per-socket tax.
- **Storage — Ceph:** software-defined storage on the same base.
- **Automation + apps — Juju, Kubernetes:** Juju automates the run-and-upgrade work as code; containers + AI on top.

What competitors sell as **four products from four vendors**, Canonical supports as one. This is what a field team deploys.""")

# 10 — How it fits what you already run (integration / coexistence)
add("""
<div class="eyebrow kick">How it fits what you already run</div>
<div class="body">
  <div class="cols">
    <div class="col"><h3>Your clouds</h3><div class="h">Already there.</div><p>Optimized Ubuntu images on AWS, Azure, Google, IBM and Oracle Cloud &mdash; and on-prem. Same OS everywhere, one Pro subscription across all of it.</p></div>
    <div class="col"><h3>Your identity</h3><div class="h">Your directory.</div><p>authd (new in 26.04) authenticates Ubuntu against Entra ID, Google IAM or any OIDC provider &mdash; no new identity infrastructure.</p></div>
    <div class="col"><h3>Your other Linux</h3><div class="h">Coexist first.</div><p>Ubuntu sits alongside your RHEL and VMware. You standardize new and renewing estate onto it &mdash; you don't rip out what works.</p></div>
  </div>
  <div class="take" style="margin-top:.28in">The whole point: Canonical fits <em>around</em> your estate. Change happens at renewal and at your pace &mdash; never a big-bang day one.</div>
</div>""",
"""## 10 · How it fits what you already run  *(~1:00)*
- **Your clouds** — optimized Ubuntu images on AWS/Azure/Google/IBM/Oracle + on-prem; one Pro subscription across all.
- **Your identity** — authd (new in 26.04) authenticates against Entra ID / Google IAM / OIDC — no new identity infra.
- **Your other Linux** — Ubuntu coexists with RHEL/VMware; standardize new+renewing estate, don't rip out what works.

Canonical fits **around** your estate; change happens at renewal, at your pace.""")

# 11 — competitive
add("""
<div class="eyebrow kick">The choice a customer is actually making</div>
<div class="body">
  <div class="rows">
    <div class="row"><div class="t"><strong>vs Red Hat (RHEL)</strong><small>Comparable patching &mdash; but per-node not per-socket, and already the cloud default.</small></div><div class="pill">Cost + familiarity</div></div>
    <div class="row"><div class="t"><strong>vs SUSE</strong><small>Also solid; Canonical's edge is one model metal&rarr;AI plus Ubuntu's cloud ubiquity.</small></div><div class="pill">One model</div></div>
    <div class="row"><div class="t"><strong>vs VMware</strong><small>Canonical OpenStack <em>is</em> the like-for-like replacement &mdash; the open exit when the licence bill forces it.</small></div><div class="pill">Exit path</div></div>
    <div class="row"><div class="t"><strong>vs &ldquo;just run free Ubuntu&rdquo;</strong><small>Free until an auditor or CVE window appears; Pro is the same OS with coverage bolted on.</small></div><div class="pill">Compliance</div></div>
  </div>
  <div class="take" style="margin-top:.20in">Through-line: you're <strong>not relearning a stack</strong> &mdash; you're making the one you already run supported and compliant, with no lock-in.</div>
</div>""",
"""## 11 · Canonical vs the alternatives  *(~1:20)*
- **vs Red Hat** — comparable patching, per-node not per-socket, already the cloud default. *Cost + familiarity*
- **vs SUSE** — one model metal→AI + Ubuntu's cloud ubiquity. *One model*
- **vs VMware** — Canonical OpenStack **is** the like-for-like replacement; the open exit. *Exit path*
- **vs "just free Ubuntu"** — free until an auditor/CVE appears; Pro is the same OS, coverage bolted on. *Compliance*

Through-line: **not relearning a stack** — making the one you run supported and compliant, no lock-in.""")

# 12 — VMware exit (sharpened)
add("""
<div class="eyebrow kick">Where many of these conversations start in 2026</div>
<div class="body">
  <div class="quote" style="font-size:33pt">Broadcom's VMware repricing has made <span class="accent">&ldquo;what's our exit?&rdquo;</span> a board-level question.</div>
  <div class="take"><strong>Canonical OpenStack is the replacement, and Canonical ships a proven reference architecture as the landing zone.</strong> The realistic path is coexist first, migrate workloads on renewal &mdash; not a big-bang cutover. I'd scope which workloads move first <em>with your team</em>.</div>
</div>""",
"""## 12 · The VMware exit  *(~0:40)*
> Broadcom's repricing has made **"what's our exit?"** a board-level question.

**Canonical OpenStack is the replacement**, with a proven reference architecture as the landing zone. Coexist first, migrate on renewal — not big-bang. Scope which workloads move first *with the team.*""")

# 13 — proof
add("""
<div class="eyebrow kick">This isn't theory &mdash; three problems, one model underneath</div>
<div class="body">
  <div class="nums">
    <div class="fig"><div class="n neutral">Cost</div><div class="cap">Canonical's VMware&rarr;OpenStack reference architecture is the landing zone customers use to move off VMware's pricing.</div></div>
    <div class="fig"><div class="n neutral">Telco</div><div class="cap">Operators cut 5G infrastructure cost on the same open Ubuntu base &mdash; MAAS, Kubernetes, charms.</div></div>
    <div class="fig"><div class="n neutral">AI</div><div class="cap">Charmed Kubeflow runs production AI on NVIDIA DGX, serving NVIDIA's packaged models (NIMs) through KServe.</div></div>
  </div>
  <div class="take" style="margin-top:.22in">A licence bill, network scale, an AI mandate &mdash; three different pressures, the <strong>same operating model</strong> under all three. That's the argument for one vendor.</div>
</div>""",
"""## 13 · Proof it works  *(~0:50)*
- **Cost** — VMware→OpenStack reference architecture, used to move off VMware's pricing.
- **Telco** — 5G infra cost cut on the same open Ubuntu base (MAAS, K8s, charms).
- **AI** — Charmed Kubeflow production AI on NVIDIA DGX, NVIDIA's packaged models (NIMs) via KServe.

Three pressures, **one operating model.** That's the one-vendor argument.""")

# 14 — why Canonical
add("""
<div class="eyebrow kick">Why Canonical, in one line</div>
<div class="body">
  <div class="quote">They <span class="accent">are</span> the source, it's <span class="accent">one</span> model for the whole stack, the cost is <span class="accent">predictable</span>, and security is <span class="accent">built in</span> &mdash; with no lock-in.</div>
  <div class="take"><strong>9 out of 10 organizations prefer to source their packages from their OS vendor.</strong> For Ubuntu that's Canonical &mdash; so security, compliance and support come from one accountable place.</div>
  <div class="src">Source: IDC, cited by Canonical, 2025.</div>
</div>""",
"""## 14 · Why Canonical, in one line  *(~0:40)*
> They **are** the source · **one** model for the whole stack · **predictable** cost · security **built in** — no lock-in.

**9 of 10 organizations prefer to source packages from their OS vendor.** For Ubuntu that's Canonical.

*Source: IDC, cited by Canonical, 2025.*""", dark=True)

# 15 — close
add("""
<div class="eyebrow kick">Where I'd start with you</div>
<div class="body">
  <div class="quote" style="font-size:33pt">First I'd listen: your <span class="accent">end-of-life exposure</span>, your <span class="accent">VMware renewal date</span>, and where <span class="accent">AI is landing</span>.</div>
  <div class="pwhy">Then we'd standardize the layer you're already fighting, prove it on <em>one</em> estate, and extend the model &mdash; OS, then cloud, then AI &mdash; only as fast as it earns trust.</div>
  <div class="quote" style="font-size:25pt;margin-top:.22in">Keep what works, make it secure and supported, and grow on <em>one</em> model.</div>
</div>""",
"""## 15 · Close + honest fit  *(~0:50)*
> First I'd listen: **end-of-life exposure**, **VMware renewal date**, where **AI is landing**.

Then standardize the layer you're fighting, prove it on *one* estate, extend the model — OS, then cloud, then AI — only as fast as it earns trust.

**Keep what works, make it secure and supported, grow on one model.**""", dark=True)

# ---- emit ----
def foot(n):
    return (f'<div class="foot"><div>Canonical &middot; {html.escape(PRESENTER)}</div>'
            f'<div>{n:02d} &nbsp;of&nbsp; {TOTAL}</div></div>')

parts = []
md = [f"# Canonical — Presales Portfolio Deck  ·  {PRESENTER}", "",
      "*~20-minute customer-facing introduction. 15 slides. Times are speaking targets (total ≈ 20:00).*",
      "*Render the polished 16:9 PDF with `build_canonical_deck.py`. This markdown is the readable source of the same content.*",
      "", "---", ""]
for i, (inner, dark, mdblock) in enumerate(SLIDES, 1):
    parts.append(f'<section class="slide{" dark" if dark else ""}">{inner}{foot(i)}</section>')
    md.append(mdblock); md.append("")

doc = ("<!doctype html><html><head><meta charset='utf-8'>"
       f"<style>{CSS}</style></head><body>" + "".join(parts) + "</body></html>")
io.open(OUT_HTML, "w", encoding="utf-8").write(doc)
io.open(OUT_MD, "w", encoding="utf-8").write("\n".join(md))
print("wrote", OUT_HTML, "and", OUT_MD, "· slides:", len(SLIDES))
