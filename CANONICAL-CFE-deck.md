# Canonical — Presales Portfolio Deck  ·  Oghene Akpoyibo

*~20-minute customer-facing introduction. 15 slides. Times are speaking targets (total ≈ 20:00).*
*Render the polished 16:9 PDF with `build_canonical_deck.py`. This markdown is the readable source of the same content.*

---

## 1 · Title  *(~0:40)*
**Trusted open source, from the host to the AI cluster.**
How Canonical's products solve the problems already on your infrastructure roadmap — at your pace, not on day one.
*Presenter: Oghene Akpoyibo.*

## 2 · The lens  *(~0:35)*
> I'll introduce Canonical through the **problems you're already facing**, not a product tour.

Four problems shape most 2026 roadmaps. For each: where Canonical fits, what you'd **keep**, what you'd change — fitting around what you already run, never a big-bang day one.

## 3 · The four problems  *(~1:30)*
1. **Security & end-of-life debt** — CVEs, LTS aging out, CentOS gone, FIPS/CIS demanded. → *Patch & comply*
2. **Cost & lock-in shock** — VMware/Broadcom repricing, per-socket licences, rising cloud bills. → *Spend*
3. **Operational burden** — bespoke stacks, no paved path, day-2 toil. → *Toil*
4. **AI-readiness** — GPU scheduling, MLOps to prod, protect model+data in use. → *AI*

Problems, not products. Everything after connects back to one.

## 4 · The thesis  *(~0:35)*
> Standardize the layer you're already fighting — **the OS and its security** — then extend the same operating model up the stack, at your pace.

**Not day one.** Make what you already run secure and supported, then grow into Kubernetes, AI and private cloud on the *same* model.

## 5 · Who Canonical is  *(~0:50)*
**Canonical publishes Ubuntu and supports the whole stack, kernel to AI.**
- **~90%** of public cloud is Linux; Ubuntu is the most popular Linux on the cloud, with optimized images on AWS/Azure/Google/IBM/Oracle.
- **26.04 LTS "Resolute Raccoon"** (latest LTS) shipped April 2026 — predictable dated cadence.
- **20+ yrs** — Canonical has published and commercially supported Ubuntu since 2004.
- One supported stack, smallest device to largest cloud — **one vendor, one contract.**

*Source: FOSS Post 2026 (public-cloud Linux share).*

## 6 · Product 1 — Ubuntu Pro  *(~1:45)*
**Turns the Ubuntu you already run into a patched, compliant fleet — one attach token, nothing reinstalled.**
- **5 → 10 yr:** free LTS = 5; Pro = 10, across Main *and* the **23,000+ Universe packages**.
- **0 reboots:** Livepatch fixes kernel CVEs on the running machine — now Arm64 too.
- **FIPS + CIS:** NIST-certified crypto + CIS/DISA-STIG hardening built in.
- Priced **per machine, not per socket**; a physical host also covers every Ubuntu guest running on it.

## 7 · Ubuntu Pro — how it works  *(~1:10)*
**One command; four streams.**
1. **Attach** — `pro attach <token>`; no reinstall.
2. **ESM** — esm-infra (core OS packages, Main) + esm-apps (23,000+ community packages, Universe), both to 10 yr.
3. **Livepatch** — High/Critical *kernel* CVEs on the running kernel; the rest of the OS is ESM's job.
4. **Comply & manage** — the Ubuntu Security Guide (USG) applies DISA-STIG/CIS; **FIPS-certified on the LTSes that have completed certification (22.04 today; newer follow — so it guides which LTS a FIPS shop picks)**; Landscape manages the fleet.

## 8 · Product 2 — Canonical Kubernetes + AI  *(~1:50)*
**Same trusted open source, now for Kubernetes and AI — on a base built for GPUs.**
- **Canonical Kubernetes / MicroK8s** — conformant K8s laptop→data centre; **Kubernetes LTS = 10 years** patching.
- **26.04 is built for AI** — native **NVIDIA CUDA + AMD ROCm** in the repos, supported.
- **Charmed Kubeflow** — MLOps on NVIDIA DGX, serving NVIDIA's packaged models (NIMs) via KServe.
- **Confidential computing** — 26.04 host+guest confidential VMs on Intel TDX + AMD SEV.

## 9 · Product 3 — Canonical private cloud  *(~1:55)*
**The whole stack from bare metal to Kubernetes — one model, one contract.**
- **Bare metal — MAAS:** provision physical servers like cloud instances.
- **Private cloud — MicroCloud / OpenStack:** your own cloud on your hardware, no per-socket tax.
- **Storage — Ceph:** software-defined storage on the same base.
- **Automation + apps — Juju, Kubernetes:** Juju automates the run-and-upgrade work as code; containers + AI on top.

What competitors sell as **four products from four vendors**, Canonical supports as one. This is what a field team deploys.

## 10 · How it fits what you already run  *(~1:00)*
- **Your clouds** — optimized Ubuntu images on AWS/Azure/Google/IBM/Oracle + on-prem; one Pro subscription across all.
- **Your identity** — authd (new in 26.04) authenticates against Entra ID / Google IAM / OIDC — no new identity infra.
- **Your other Linux** — Ubuntu coexists with RHEL/VMware; standardize new+renewing estate, don't rip out what works.

Canonical fits **around** your estate; change happens at renewal, at your pace.

## 11 · Canonical vs the alternatives  *(~1:20)*
- **vs Red Hat** — comparable patching, per-node not per-socket, already the cloud default. *Cost + familiarity*
- **vs SUSE** — one model metal→AI + Ubuntu's cloud ubiquity. *One model*
- **vs VMware** — Canonical OpenStack **is** the like-for-like replacement; the open exit. *Exit path*
- **vs "just free Ubuntu"** — free until an auditor/CVE appears; Pro is the same OS, coverage bolted on. *Compliance*

Through-line: **not relearning a stack** — making the one you run supported and compliant, no lock-in.

## 12 · The VMware exit  *(~0:40)*
> Broadcom's repricing has made **"what's our exit?"** a board-level question.

**Canonical OpenStack is the replacement**, with a proven reference architecture as the landing zone. Coexist first, migrate on renewal — not big-bang. Scope which workloads move first *with the team.*

## 13 · Proof it works  *(~0:50)*
- **Cost** — VMware→OpenStack reference architecture, used to move off VMware's pricing.
- **Telco** — 5G infra cost cut on the same open Ubuntu base (MAAS, K8s, charms).
- **AI** — Charmed Kubeflow production AI on NVIDIA DGX, NVIDIA's packaged models (NIMs) via KServe.

Three pressures, **one operating model.** That's the one-vendor argument.

## 14 · Why Canonical, in one line  *(~0:40)*
> They **are** the source · **one** model for the whole stack · **predictable** cost · security **built in** — no lock-in.

**9 of 10 organizations prefer to source packages from their OS vendor.** For Ubuntu that's Canonical.

*Source: IDC, cited by Canonical, 2025.*

## 15 · Close + honest fit  *(~0:50)*
> First I'd listen: **end-of-life exposure**, **VMware renewal date**, where **AI is landing**.

Then standardize the layer you're fighting, prove it on *one* estate, extend the model — OS, then cloud, then AI — only as fast as it earns trust.

**Keep what works, make it secure and supported, grow on one model.**
