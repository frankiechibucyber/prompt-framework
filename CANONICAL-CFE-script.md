# Canonical Presales — 20-Minute Spoken Script

*Interview: presales discussion (~60 min) with a member of Canonical's Sales team. Task: ~20-minute technical presentation of a company's portfolio; audience = a customer; goal = introduce the company and its product(s). Deck: `CANONICAL-CFE-deck.pdf` (15 slides). Presenter: Oghene Akpoyibo.*

*Rebalanced (round 3) for a Cloud Field Engineer role: Ubuntu Pro is the security anchor (2 slides), and Kubernetes/AI + Canonical private cloud + integration carry equal weight — the infrastructure the role actually deploys. Uses Ubuntu 26.04's real headline features. FIPS certification-lag stated correctly.*

---

## How to use this document

Two things at once. **SAY IT** = the word-for-word talk, the way you actually speak. **BEHIND IT** = prep you never read aloud: where each number comes from, what's fact vs. your judgment, the likely question. Read the BEHIND IT blocks twice this week and once the morning of; present only from SAY IT.

**The one move that makes this land.** The real audience is a Canonical field engineer role-playing a customer, grading two things: *is this a good customer conversation*, and *does this person understand what a Cloud Field Engineer actually does — deploy infrastructure*. You win both by leading with the customer's problem, giving the cloud/Kubernetes story real weight (not just the OS subscription), and being honest about the one gap (OpenStack hands-on) instead of bluffing it.

**Pacing (honest numbers, re-measured).** The spoken content is **~16 minutes** at presentation pace — the per-slide times below are real speaking targets and the running clock in each header actually adds up (it ends at **~17:40**). The two built-in check-ins, where the customer talks, carry it to **~20**. So the risk is finishing *early*, not overrunning: **LINGER** on the numbers, don't rush. Safe cut if a talkative room eats the clock: fold slide 10 into a sentence on slide 9 (~1 min back).

**Read it right — the rules a real SA brings into the room:**
- **SAY IT is verbatim.** The words in those blocks are how you actually speak — read them. Anything in *italics* or `[brackets]` is a stage direction: an action, **never read aloud**.
- **Confirm before prescribe.** Wherever you see **[ASK]** or **[CONFIRM]**, *stop talking and let the customer speak first.* Two are built into the walk — after the four problems (so you weight the rest to their answer) and after the estate-fit slide — and the close is the third. This one move turns a 20-minute monologue into a conversation, and it's the thing a field engineer is graded on. After each, count to three before you re-engage. Don't fill the silence.
- **Don't read from the monitor.** If you catch yourself reading and not looking at them, stop, look up, say the last line in your own words. The script-stare is the visible tell; the pause is fine.
- **Banned filler:** "obviously," "easy," "just," "to be honest," "kind of," "sort of."
- **In Q&A, don't bluff.** "Honest answer — I'm not sure; I'd confirm by X and follow up" scores higher than a confident wrong one. 2–3 sentences, then stop.

**Three things the interviewer must hear:** (1) problem before product; (2) you understand the *cloud* stack (private cloud + Kubernetes), not just Ubuntu Pro; (3) you're honest about fit and about "not day one."

---

## 0:00 · SLIDE 1 · Title *(≈40 s)*

**SAY IT:**

Thanks for the time. I'm going to introduce Canonical, but the way I'd actually do it with a customer — through the problems you're already dealing with, not a walk through a product catalogue.

I've picked a focused set to go deep on rather than skim everything, and I'll tell you why as we go. The whole thread is: make what you already run secure and supported, then extend the same model up into cloud and AI — at your pace, not on day one.

And I'll stop at a couple of points to check I'm aimed at your reality rather than a generic pitch — I'd rather be corrected early than build the next ten minutes on a wrong assumption.

**BEHIND IT:**
- *For:* sets problem-first, focused, "not day one." The last line is the **confirm-before-prescribe contract** (from the SA call playbook) — it tells the customer the check-ins are coming, so when you stop to ask, it reads as deliberate, not lost.
- The title slide is now clean of any internal labels — a customer sees "An introduction to Canonical," nothing about "presales" or timing.

## 0:40 · SLIDE 2 · The lens *(≈35 s)*

**SAY IT:**

Here's the lens. I'll introduce Canonical through four problems that show up on almost every infrastructure roadmap in 2026. For each, where Canonical fits — and just as importantly, what you'd *keep* and what you'd change.

Because the mistake vendors make is walking in and saying "rip it all out." That's not how real estates work. So everything I show fits *around* what you already run, and changes at your pace.

**BEHIND IT:**
- *For:* "keep vs change / not day one" — the coexistence instinct a field engineer has and a product-lister doesn't.

## 1:15 · SLIDE 3 · The four problems *(≈1 min 30 s)* · **LINGER on each**

**SAY IT:**

Four problems. First, **security and end-of-life debt** — CVEs pile up faster than teams patch them, LTS releases age out, CentOS is gone, and auditors want FIPS and CIS hardening you probably don't have across the fleet.

Second, **cost and lock-in shock** — the obvious one this year is Broadcom's VMware repricing, but it's broader: per-socket licences, cloud bills that only go up.

Third, **operational burden** — too many bespoke stacks, no paved path, a platform team drowning in day-two work.

Fourth, **AI-readiness** — GPU scheduling, an actual path from notebook to production, and protecting the model and data while it's *in use*, not just at rest.

These are all *problems*, not products. And notice they're converging — the same platform team is being asked to cut the VMware bill, pass a tougher audit, *and* stand up AI, usually in the same year and without more headcount. That convergence is the real pressure, and it's why a single operating model across all of it is worth more than four best-of-breed tools.

**[ASK — then stop and let them answer. ≈45 s.]**

Before I go on — of those four, security debt, cost, operational burden, AI — which one is most alive for you right now?

*[Real pause. Let them answer; don't fill it. Mirror it back in one line — "so cost, the VMware renewal, is the pressing one" — and note which one: cost/VMware → slide 12 is exactly that; AI → slide 8; security → you're already anchored; ops → slide 9. Then say the bridge line below.]*

Good — I'll weight the rest toward that. Everything from here connects back to one of these four.

**BEHIND IT:**
- *Why this is here:* the SA-call rule is **confirm before prescribe** — this is the one discovery question that lets you aim the next fifteen minutes at what they actually care about instead of guessing. It's the single highest-value 45 seconds in the talk.
- *Adaptive lead after their answer:* Cost/VMware → foreshadow slide 12. AI → foreshadow slide 8's confidential-computing point. Security/audit → "that's my anchor, slide 6." Operational burden → the one-model / private-cloud thread on slide 9.
- *Your edge:* "auditors asking for FIPS/CIS" is lived (Alaffia HIPAA, Geode Reg SCI) — speak first-hand.
- *If asked "which do most lead with?":* "Cost — the VMware renewal — is the 2026 door-opener; security debt is true for everyone, so that's my anchor."

## 3:35 · SLIDE 4 · The thesis *(≈35 s)*

**SAY IT:**

The single idea underneath everything Canonical does: standardize the layer you're already fighting — the operating system and its security — then extend the *same* operating model up the stack, at your pace.

You don't rip anything out on day one. You take the Ubuntu you're very likely already running, make it secure and supported and compliant, and then grow into Kubernetes, into AI, into your own private cloud, on the same model, from the same vendor.

**BEHIND IT:**
- *The spine.* "Standardize the layer you're fighting, extend at your pace." Credible from you — "I'm the one building the layer on top of the provider."

## 4:10 · SLIDE 5 · Who Canonical is *(≈50 s)*

**SAY IT:**

Quick grounding on who Canonical is. Canonical publishes Ubuntu — and Ubuntu isn't niche. Linux runs about ninety percent of public-cloud workloads, and Ubuntu is the most widely used image across AWS, Azure, Google, IBM and Oracle Cloud. So there's a very good chance it's already in your estate.

The release you'd standardize on today is 26.04 LTS, "Resolute Raccoon," shipped this past April — a dated, every-two-years cadence you can plan a fleet around. And the thing that's genuinely different, in Canonical's own words: they support one stack "from the smallest devices to the largest clouds, from the kernel to AI." One vendor, one operating model, one contract.

**BEHIND IT:**
- *Source:* Linux ~90% cloud — FOSS Post 2026. 26.04 + the portfolio quote + five-cloud image list — canonical.com (Verified this session).
- *If asked "is Canonical stable?":* "Privately held, profitable, dependable LTS cadence for over a decade — which for infrastructure is the stability that matters."

## 5:00 · SLIDE 6 · Product 1 — Ubuntu Pro *(≈1 min 45 s)* · **LINGER on the numbers**

**SAY IT:**

First product, and the security anchor: **Ubuntu Pro.** Free Ubuntu LTS gives five years of security fixes. Pro extends that to ten — and not just the core packages, but the twenty-three-thousand-plus community packages in the Universe repository, which is where a lot of your real CVE exposure lives.

Then Livepatch — kernel security fixes applied to the *running* machine, no reboot. And as of 26.04, that now covers Arm64 too, which matters as more of the fleet and the edge goes Arm.

The compliance piece: NIST-certified FIPS crypto and CIS and DISA-STIG hardening, built in — the controls an auditor asks for.

And commercially it's clean: priced *per machine, not per socket* — and a subscription on a physical host also covers the Ubuntu guests on it. Free for personal use — up to five machines. Nothing to reinstall — you attach a token to machines you already have.

And why that matters for a regulated estate specifically: the end-of-life cliff goes away, so you're not forced into a risky migration on someone else's schedule. The audit gets easier, because the FIPS and CIS controls are *evidenced* rather than hand-built and then defended. And the arithmetic is simple — you close the CVE window across the whole fleet without booking a single downtime window. That's the sentence I'd leave a security lead with.

**BEHIND IT:**
- *Source:* ESM 5→10yr + 23,000+ Universe — canonical.com blog (Verified). Livepatch Arm64 — 26.04 release (Verified). Per-machine + host-covers-guests — ubuntu-pro-description (Verified).

## 6:45 · SLIDE 7 · How Ubuntu Pro works *(≈1 min 10 s)* — the technical slide

**SAY IT:**

Quickly, the actual mechanism, because "as technical as possible" is the point. Four streams, one command.

**Attach** — `pro attach` with a token flips the entitlements on for a running machine. Not an install.

**ESM** is two streams: esm-infra patches the core OS packages — that's the Main repository — and esm-apps patches those twenty-three-thousand community packages in Universe — both to ten years.

**Livepatch** is High and Critical *kernel* CVEs on the running kernel; userspace is ESM's job — so it's "reboots stop being emergencies," not "you never reboot."

And **comply and manage** — USG applies the DISA-STIG and CIS benchmarks; the FIPS-certified modules ship on the LTSes that have already completed certification — that's 22.04 today, with newer ones following, so if FIPS is a hard requirement it actually guides which LTS you standardize on. And Landscape manages all of this across the fleet from one console.

**BEHIND IT:**
- *Source:* four streams + USG + Landscape — ubuntu-pro-description + docs (Verified). **FIPS lag is the expert catch:** FIPS 140-3 is certified on 22.04, 24.04 in progress; 26.04 won't be certified yet — so "standardize on 26.04" and "need FIPS today" can conflict, and naming that is the field-engineer signal.
- *If asked "what does Livepatch NOT cover?":* "Kernel CVEs, High/Critical, covered kernels, only ones with a livepatch available. Userspace is ESM." That precision is the tell you know it.

## 7:55 · SLIDE 8 · Product 2 — Canonical Kubernetes + AI *(≈1 min 50 s)*

**SAY IT:**

Second product — extending the same model up the stack, and where the AI question gets answered.

**Canonical Kubernetes** — conformant Kubernetes from a laptop to the data centre, on the same Ubuntu base. And a number that matters: the Kubernetes LTS gets *ten years* of security patching. Kubernetes normally churns fast and ages out fast; ten years of support is unusual, and it's the same "no forced churn" promise as the OS.

Now, the AI part is genuinely strong right now. 26.04 ships **NVIDIA CUDA and AMD ROCm natively in the repositories** — the GPU toolchains come supported through Canonical's supply chain, not bolted on afterward. On top of that, **Charmed Kubeflow** is a supported MLOps platform that runs on NVIDIA DGX and serves NVIDIA's inference microservices, NIMs, through KServe — so it's a supported path from GPU to served model.

And **confidential computing**: 26.04 delivers *host and guest* confidential VMs on Intel TDX and AMD SEV. Everyone encrypts at rest and in transit; the hard part for AI on shared or sovereign infrastructure is protecting the model and data while it's *in use* — that's what this is. Think about what it unlocks: a bank or a hospital can run a model on sensitive data, even on hardware they don't fully control, without exposing that data to whoever operates the machine. That "protected in use" guarantee is often the single thing standing between an AI project and its compliance sign-off.

**BEHIND IT:**
- *Source:* CK8s 10-yr — ubuntu-pro-description. CUDA+ROCm native + confidential host+guest on TDX/SEV — 26.04 release (Verified this session). Kubeflow/DGX/NIMs — charmed-kubeflow docs (Verified).
- *Your edge:* deep real Kubernetes (Alaffia multi-tenant, network policy). Lean in.
- *Honesty flag:* if pushed on Kubeflow internals — "I've run multi-tenant Kubernetes in production; Kubeflow specifically I'd stand up hands-on, which is how I learn."

## 9:45 · SLIDE 9 · Product 3 — Canonical private cloud *(≈1 min 55 s)*

**SAY IT:**

Third — and this is the one that matters most for the kind of work I'd be doing with you: **Canonical's private cloud.**

The whole stack, from bare metal up. **MAAS** provisions physical servers like they were cloud instances. **MicroCloud and OpenStack** give you your own cloud on your own hardware — MicroCloud for smaller and edge footprints, OpenStack at scale — with no per-socket tax. **Ceph** is the software-defined storage underneath. **Juju and charms** turn day-two operations into reusable code, and Kubernetes and your apps run on top.

And private cloud is having a moment for a reason. Between the VMware repricing, data-sovereignty rules, and teams repatriating workloads that got expensive in the public cloud, a lot of organizations want their own cloud back, on their own terms. Canonical's answer is that you get the cloud *operating model* — self-service, automation, scale — without the per-socket licence and without handing control to a hyperscaler.

The point is that it's *one model, one contract.* What most shops buy as four products from four vendors — and staff four teams to operate — Canonical supports as one coherent stack. This is what a Canonical field team actually deploys for a customer.

I'll be straight about my own depth here: my hands-on strength is Kubernetes and the cloud-provider layer. OpenStack and Ceph are the piece I'd close first in this role — by deploying, which is how I've learned every layer I know — and I can speak to the architecture and the migration credibly today.

**BEHIND IT:**
- *For:* this slide fixes the round-3 finding — a *Cloud* Field Engineer must show they understand the infrastructure Canonical deploys, not just the OS subscription. Give it real weight.
- *Honesty flag:* the OpenStack/Ceph admission is deliberate and it *scores* with a field engineer — never bluff it.
- *Source:* OpenStack (Sunbeam/Charmed), Ceph, MAAS, LXD/MicroCloud all under one Ubuntu Pro support scope — ubuntu-pro-description (Verified).

## 11:40 · SLIDE 10 · How it fits what you already run *(≈1 min)* — *safe cut if over time*

**SAY IT:**

Before the comparison, the question every architect in the room is actually asking: *how does this sit next to what I already run?*

Three answers. **Your clouds** — there are optimized Ubuntu images on AWS, Azure, Google, IBM and Oracle Cloud, and on-prem, so it's the same OS everywhere under one Pro subscription. **Your identity** — 26.04 shipped a tool called authd that authenticates Ubuntu against Entra ID, Google IAM, or any OIDC provider, so it plugs into your existing directory with no new identity infrastructure. And **your other Linux** — Ubuntu sits alongside your RHEL and your VMware; you standardize the new and renewing estate onto it, you don't rip out what works.

That's the whole point — Canonical fits *around* your estate. Change happens at renewal, at your pace.

**[CONFIRM — stop, let them react. ≈40 s.]**

Quick check before I get into the comparison: does that roughly match your world — a VMware core, some other Linux, cloud on top? Or is the shape different?

*[Pause. Whatever they say, fold it into the next two slides — heavy VMware → the next two are their exit path; multi-cloud → stress same-OS-everywhere under one subscription; lots of RHEL → the "publisher of what you run / no relearning" line on slide 11. Don't defend the pitch; incorporate what they told you.]*

**BEHIND IT:**
- *Why this is here:* second **confirm-before-prescribe** beat. It also de-risks the competitive slide — you're comparing against *their* actual estate, not a strawman, which is exactly the field-engineer instinct.
- *For:* this is the integration beat that was missing — it lifts the customer read and is a field-engineer signal (you know customers live in a hybrid, AD-anchored world).
- *Source:* optimized images on the five clouds + authd (Entra/Google IAM/OIDC) — 26.04 release (Verified this session).

## 13:20 · SLIDE 11 · Canonical vs the alternatives *(≈1 min 20 s)*

**SAY IT:**

Let me be direct about the competition, because a customer's always making a comparison.

**Versus Red Hat** — they overlap a lot; the differences are model and cost: per-node not per-socket, already the cloud default so nothing to relearn, and a real free tier. After CentOS, a lot of teams trust "the publisher of the thing I already run."

**Versus SUSE** — also genuinely solid; Canonical's edge is the single model from metal to AI and Ubuntu's cloud ubiquity.

**Versus VMware** — and here I'll correct a thing people get wrong: Canonical OpenStack *is* a like-for-like replacement — it's the open exit path when the licence bill forces the question.

And **versus just running free Ubuntu** — free is fine right up until an auditor or a CVE window shows up; Pro is the same OS with the coverage bolted on.

The through-line: you're *not relearning a stack.* You're making the one you already run supported and compliant — and because it's open, no lock-in. You can leave if we stop earning it.

**BEHIND IT:**
- *For:* pre-empts "why not Red Hat?" on your terms; the VMware line is sharpened per round 3 (OpenStack *is* the replacement — don't undersell it).

## 14:40 · SLIDE 12 · The VMware exit *(≈40 s)*

**SAY IT:**

One place these conversations often *start* in 2026: VMware. Broadcom's repricing has turned "what's our exit?" into a board-level question.

Canonical OpenStack is the replacement, and Canonical ships a proven reference architecture as the landing zone. But the honest version is the "not day one" point again — you don't do a big-bang cutover. You coexist first, stand the new platform up alongside, and migrate workloads as renewals come up. Which workloads move first is exactly what I'd scope *with* your team.

**BEHIND IT:**
- *Source:* Canonical VMware→OpenStack migration reference architecture — Superuser/OpenInfra 2025 (Verified). Don't quote a single price-increase percentage — it varies by segment.

## 15:20 · SLIDE 13 · Proof it works *(≈50 s)*

**SAY IT:**

Three quick proof points, and notice they're three *different* problems solved by the *same* model.

On **cost**, the VMware-to-OpenStack reference architecture I mentioned is something Canonical publishes and customers run as their landing zone. On **telco**, operators are cutting 5G infrastructure cost on this open Ubuntu base — MAAS for the metal, Kubernetes and charms on top; that's the world I came from at Orange, so I've seen that cost pressure from the inside. And on **AI**, Charmed Kubeflow is running production AI on NVIDIA DGX.

A licence bill, network scale, an AI mandate — same operating model underneath all three. That's the actual argument for one vendor instead of four.

**BEHIND IT:**
- *Source:* Superuser/OpenInfra 2025; ubuntu.com telco 5G blog Dec 2025; charmed-kubeflow DGX docs — Verified this session. Use the Orange line once — it's your credibility.

## 16:10 · SLIDE 14 · Why Canonical, in one line *(≈40 s)*

**SAY IT:**

If you take one thing away: with Canonical, they *are* the source — they publish Ubuntu, not resell someone's distro. It's *one* model for the whole stack. The cost is *predictable*. Security is *built in*. And it's open, so there's no lock-in — you can walk if they stop earning it.

There's an IDC finding Canonical cites that's the whole argument in one number: nine out of ten organizations prefer to source their software packages from their OS vendor. For Ubuntu, that vendor is Canonical.

**BEHIND IT:**
- *Source:* "9 of 10" IDC stat on canonical.com (Verified the claim is on their site).

## 16:50 · SLIDE 15 · Close + honest fit *(≈50 s)* · content ends ~17:40 → Q&A

**SAY IT:**

So where would I start with you? Not with a product — with three questions. What's your end-of-life exposure, and when. When's your VMware renewal. And where is AI actually landing, if it is.

The answers decide the order. Then the play is always the same shape: standardize the layer you're already fighting, prove it on *one* estate so it earns trust, and extend the model — OS, then cloud, then AI — only as fast as that trust grows.

That's the whole pitch. Keep what works, make it secure and supported, and grow on one model. Thank you — I'd love to get into the questions.

**BEHIND IT:**
- *For:* discovery-questions close = field-engineer temperament. Then stop talking.

---

## Q&A bank — the questions they'll actually ask

Keep answers to 2–3 sentences, then stop.

**"You went fairly deep on private cloud but said you haven't run OpenStack — is that a problem?"**
It's the one gap, and I'd rather name it than paper over it. My hands-on depth is Kubernetes, the cloud-provider layer, and Linux security; OpenStack and Ceph I'd close first, by deploying — that's how I've learned every layer I know. Today I can architect and scope a migration credibly; the delivery depth I'd earn fast, and I learn by building, not reading.

**"Why lead with Ubuntu Pro and not the cloud, for a cloud role?"**
I anchor on Ubuntu Pro because it's the problem every customer has and the foundation the rest sits on — but I gave private cloud and Kubernetes equal weight on purpose, because that's what this role deploys. The thread is one model from the OS up; Pro is just where the conversation starts.

**"How is Ubuntu Pro different from Red Hat's subscription?"**
They overlap a lot — long maintenance, live patching, hardening. The differences are per-node vs per-socket, Ubuntu already being the cloud default so there's no relearning, and a genuine free tier. After CentOS, "the publisher of the thing I already run" carries weight.

**"Is FIPS available on 26.04?"**
Not certified yet — FIPS certification lags the release; 22.04 is certified today and newer LTSes follow. So if a customer has a hard FIPS requirement, that actually drives which LTS they standardize on, and I'd steer them to the certified one rather than the newest.

**"Why would anyone pay when Ubuntu is free?"**
Three things free doesn't give you: the extra five years of coverage including Universe, live kernel patching without reboots, and certified FIPS/CIS. A hobbyist never needs them; a regulated fleet needs all three.

**"We're a heavy VMware shop — realistically, first 90 days?"**
Not a migration. Discovery plus a landing zone: stand up the OpenStack reference architecture alongside VMware, move one non-critical workload class to prove the operating model, and build the plan around your renewal dates. Coexistence first.

**"How does this fit our Active Directory / identity?"**
26.04 shipped authd, which authenticates Ubuntu against Entra ID, Google IAM, or any OIDC provider — so it joins your existing directory without new identity infrastructure.

**"Who do we call at 3am?"**
That's the one-contract point — an incident crossing the OS, the cloud layer and Kubernetes is one vendor's problem to untangle, not finger-pointing across three. Ubuntu Pro's support tiers (weekday or 24/7) cover it.

---

## One-page cue card

| # | Slide | Trigger line |
|---|---|---|
| 1 | Title | "Through the problems, not a product tour. Secure the layer you run, extend up." |
| 2 | Lens | "Not day one. Fits around what you run." |
| 3 | Problems | "Security · Cost · Toil · AI. Problems, not products." → **[ASK] which is most alive? — stop, listen, weight to it** |
| 4 | Thesis | "Standardize the layer you're fighting, extend at your pace." |
| 5 | Who | "~90% of cloud is Linux. 26.04, April. Kernel to AI, one contract." |
| 6 | Ubuntu Pro | "5→10yr, 23k Universe, Livepatch (now Arm64), FIPS/CIS. Per machine, host covers guests." |
| 7 | How it works | "Attach · ESM (infra+apps) · Livepatch (kernel) · comply/Landscape. FIPS lags → guides LTS." |
| 8 | K8s + AI | "K8s LTS 10yr. 26.04 = CUDA+ROCm native. Kubeflow→NIMs. Confidential host+guest." |
| 9 | Private cloud | "MAAS→MicroCloud/OpenStack→Ceph→K8s. One contract. What a field team deploys. (OpenStack = my gap, honestly.)" |
| 10 | Fits your estate | "Images on 5 clouds. authd→Entra/Google/OIDC. Coexist with RHEL/VMware." → **[CONFIRM] does this match your estate? — stop, listen** |
| 11 | Competitive | "Per-node vs per-socket. OpenStack IS the VMware replacement. No lock-in." |
| 12 | VMware | "OpenStack is the replacement. Coexist, migrate on renewal." |
| 13 | Proof | "Cost · Telco · AI — one model. (Orange = telco cred.)" |
| 14 | Why | "9 of 10 source packages from their OS vendor." |
| 15 | Close | "Keep what works, make it secure, grow on one model." |

**Numbers + sources (say the source only if asked):**
- ~90% of public cloud is Linux — FOSS Post 2026 (Verified).
- Ubuntu 26.04 LTS "Resolute Raccoon", 23 Apr 2026; native CUDA+ROCm; confidential host+guest (TDX/SEV); Livepatch Arm64; authd (Entra/Google/OIDC); images on AWS/Azure/GCP/IBM/Oracle — canonical.com release (Verified this session).
- Ubuntu Pro: 5→10 yr ESM, **23,000+ Universe/10 yr**, Livepatch, per-machine (host covers guests), USG DISA-STIG/CIS — ubuntu-pro-description + docs (Verified). **FIPS 140-3 certified on 22.04; 24.04 in progress; not 26.04 yet** — say the lag correctly.
- **Canonical Kubernetes LTS: 10 years** patching — ubuntu-pro-description (Verified).
- VMware→OpenStack reference architecture — Superuser/OpenInfra 2025 (Verified). Price multiple varies by segment — don't quote one.
- Telco 5G cost reduction — ubuntu.com blog Dec 2025 (Verified).
- "9 of 10 prefer packages from their OS vendor" — IDC via canonical.com 2025 (Verified the claim is on their site).

**Reminders:** problem before product · **confirm before prescribe — the two check-ins (after slide 3, after slide 10) are the whole game; stop and listen** · give cloud/Kubernetes real weight (it's a *cloud* role) · say the FIPS lag correctly · be honest about the OpenStack gap · don't read from the monitor, look up · no filler ("just / obviously / to be honest") · 2–3 sentences in Q&A, then stop.
