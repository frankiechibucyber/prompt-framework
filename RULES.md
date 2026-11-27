# Rules

## R100 — Before backgrounding a long job as `nohup … &` inside a wrapper command, ask whether the wrapper exiting will reap the process group — and instead make the long job the task's own foreground process

**Fires when** launching a long-running job (setup, build, migration, watch) through an agent shell in background mode. The failure is silent: `nohup cmd > log 2>&1 &` inside a wrapper that then `echo`s and exits lets the harness mark the task finished and reap the process group — `nohup` ignores SIGHUP, not a group kill. The log freezes mid-line with no error, and every downstream "waiting" check waits on a dead job. The fix: the long job IS the background command (optionally `exec cmd > log 2>&1`), so the task's lifetime equals the job's lifetime and completion/error notification fires for real. A frozen log with no error line and a dead PID is this miss, not a hung job — check process liveness before diagnosing the job. **Corollary, learned the hard way twice:** `exec` replaces the shell, so it can only ever be the LAST command in a chain — `exec cleanup.sh; exec setup.sh` runs the first and silently never runs the second.

**Born from:** DFNS-INFRA round 2 (2026-11-27). A k3s environment setup was launched as `nohup ./setup.sh > log 2>&1 &` inside a wrapper; the wrapper exited at ~40 s, the setup was reaped mid-download, and the frozen log read as "slow download" for five minutes before a liveness check (`ps -p <pid>`) showed the process long dead.

**Not this:** ~~"Never background jobs."~~ Background is correct for long jobs — the question is whether the tracked task's lifetime IS the job's lifetime, or merely the wrapper's.

**Retire when:** never.

## R099 — Before calling a graded deliverable done, ask what the brief says happens to it *next* — and attack it that way first

**Fires when** a brief, ticket, or RFP describes how the deliverable will be used after submission — a follow-up interview that probes it, troubleshooting scenarios on the system you described, a review meeting, a named downstream consumer. Turn the stated next use into a check and attack the deliverable exactly that way (failure-injection, what-ifs, the consumer reading it cold) *before* scoring it done. Scoring against the asks alone is the floor; the stated next use defines what complete means.

**Born from:** WIX-SRE round 3 (2026-11-25). Rounds 1–2 scored an SRE take-home reply 94 against the brief's four asks. The brief's "How we'll use it" paragraph said the next interview would "ask what-if questions about your choices and give you troubleshooting scenarios in the system you described." Running that lens — dropped queue events, orphaned uploads, pre-generated vs on-the-fly variants, buy-vs-build — produced five findings the ask-by-ask scoring had missed. The paragraph was read in round 1 and never converted into a check.

**Not this:** ~~"Answer more than what's asked."~~ The asks are the floor, and scope creep past them is its own failure. The question adds the *attack lens the brief itself announced*, not new scope.

**Retire when:** never.

## R098 — A gap is a task, not a stop: try to close it before you carry it

**Fires when** about to write "I don't know," "I'd need to ask," or "I can't verify this" and move on. First try to close it yourself this round: read the code, run the query, measure, reproduce, use the access you already have. Then classify what's left: Closed (evidence), Closable (named probe, done next), or Human-only (drafted question with your hypothesis and what you already checked). "I don't know" with nothing tried is a failed round. And items you can't close become labelled assumptions with flip conditions — the score is "100 given these assumptions," not 80.

**Not this:** ~~"Never ask questions."~~ Ask the ones only a human can answer — after the lookup, not instead of it.

## R097 — No skimming: a coverage claim needs a ledger, not adjectives

**Fires when** about to say a repo, directory, channel, transcript set, log, or command output was reviewed or checked. Produce the enumeration ledger: every in-scope item marked fully read, partially read (which ranges), or excluded (why), with what each established. Command output is read, not just produced; truncation is labelled; a search hit locates but doesn't prove context; a sample is never reported as the whole.

**Not this:** ~~"Read everything always."~~ Full coverage where it matters, honestly labelled partial coverage elsewhere — never a skim reported as a review.

## R093 — Before trusting a transformed fixture (pseudonymized, sampled, migrated), ask which values the system compares exactly, and diff those value sets before and after the transform

**The question:** Did my transform touch anything the code compares by identity: enum strings (network, status, kind), IDs, keys compared case-insensitively, values that must stay equal across two fields? If I diff the set of distinct values for each such field, raw vs transformed, is it unchanged?
**Born from:** SAPA PAY redesign, 3 Nov 2026. A pseudonymizer replaced real names everywhere, including a person whose first name is a word inside the network name "BNB Smart Chain", and hashed EVM addresses case-sensitively while the app compares them case-insensitively. The real app on the fixture still landed on the paid run, which looked like the fix had failed. Five diagnostic rounds went into it before a one-line `Counter(network)` showed "BNB Ope Chukwu Chain". The same check on the untransformed snapshot passed at once.
**Why this makes thinking better:** a fixture exists to make the real code take the real path. When a transform changes an exact-match value, the fixture tests the transform, not the system. The cheap check, distinct values per compared field before and after, runs before any conclusion about the system.
**Fires when:** building a fixture from production data (pseudonymizing, anonymizing, sampling, re-keying); a check fails on the fixture but you cannot point at the failing line; any replacement done by regex over whole records.
**Not this:** ~~"Never pseudonymize with regex"~~. Regex replacement is fine for free text. The question asks which fields it must not reach, and asks you to verify that it did not.
**Retire when:** never.

## R092 — Check the proven way before you execute; don't guess then troubleshoot

**Fires when** about to run or build anything you're not certain about. Look up how the world-class implement this exact thing (docs, known issues, best-practice write-ups) and confirm the facts it depends on — the variable, the parameter, the shape, the version — from the source or the live system. Then execute once on the checked way. "Oh, wrong variable" or "oh, it actually works like this" after a failed run means you executed on an assumption. Trial-and-error is for genuinely unknown territory, not for things the world has already solved.

**Not this:** fire off the first plausible command, read the error, tweak a variable, run again, repeat.

Rules this project wrote for itself, from its own mistakes.

When a round exposes a mistake, an incomplete way of thinking, or a gap that shouldn't have been there, the fix isn't just to patch that instance — it's to write a rule so the same class of gap doesn't recur. These rules apply to **every future ticket**, not just the one that produced them.

The Tala lessons in `03-iterate-plan.md` are the origin of this idea: a real failure, turned into a permanent check. This file is where that keeps happening.

---

## R074 — Before agreeing to clear a blocking flag or guard, ask what the next job does against the unchanged state

**Fires when** about to remove or bypass a flag, lock, or guard that is stopping a job. Ask what that job will do the moment the guard is gone, against the state that made the guard trip — and whether a recent run already performed that experiment and showed the answer.

**Not this:** ~~"Never clear a guard."~~ Clear it once you know what runs next.

## Index — Read This, Then Only The Rules That Fire

This file is long. Don't re-read it all every round. Scan these headlines, open the full text of the rules whose trigger matches this round, and say which fired.

- **R099** — Before calling a graded deliverable done, ask what the brief says happens to it next (interview probes, troubleshooting scenarios, a named consumer) — and attack it exactly that way first
- **R098** — Before letting an unknown survive a round, ask what you ran to close it — check the code, measure, use your access; only what genuinely needs a human becomes a question, and it never caps the score below 100-given-assumptions
- **R097** — Before claiming you reviewed a body of material (a repo, channel, log, output), ask where the coverage ledger is: every item marked fully read, partially read (ranges), or excluded (why) — a skim reported as a review is the claim that fails
- **R093** — Before trusting a transformed fixture, ask which values the system compares exactly (enums, IDs, case-insensitive keys) and diff their distinct values before and after the transform
- **R092** — Before running or building anything you're not certain about, look up how the world-class do this exact thing and confirm the facts it depends on (the variable, the parameter, the shape) — execute once on the checked way instead of guessing a variable and troubleshooting by trial and error
- **R089** — Before declaring a remote service down from one short-timeout probe, ask whether the path is cold (WAN warmup, NAT traversal, TLS accept latency) and re-probe with a real client before recording any state
- **R090** — Before crediting a capability to a device you're about to buy or recommend, ask whether the feature list is per-SKU: does the vendor's changelog/datasheet name YOUR model, or only the product family?

- **R091** — Before counting an HTTP 200 as proof a write happened, ask which process owns the local port and which URL actually performs the write
- **R095** — Before calling a styled artifact "verified", ask whether any check reads back the value each element actually rendered with, not just the file's structure
- **R094** — Before keeping an asset because the client chose it, ask whether it is *theirs* — and whether the page could show the expertise instead of borrowing someone else's
- **R065** — Before validating a detector on the absence of false positives, ask whether it has ever been shown to FIRE on a true positive — and whether each "target" address is the thing that holds the value the detector protects
- **R075** — Before treating a bytecode diff count as new functions, ask whether the extractor counts every PUSH4 or only a dispatcher comparison, and what one known-unchanged recompile does to the count
- **R074** — Before agreeing to clear a blocking flag or guard, ask what the next job does against the unchanged state — and whether a recent run already performed that experiment
- **R073** — Before adding a mode/profile switch, ask which validators, registrations and required config the OTHER modes inherit — and walk one startup in each mode on paper
- **R072** — Before researching any organisation's strategy, exhaust the org's OWN primary sources first; enumerate their self-claimed wins before touching external sources
- **R071** — Before trusting a capacity model, ask what constrains the INPUT; a model with no supply constraint will always recommend building bigger
- **R070** — Before scoring any unattended/self-service concept, write the sentence "At [location], [user] has just [what happened] and the machine is more natural than [staff / shop / app / delivery / carrying it]" — and ask whether a skeptic accepts it
- **R069** — An idea born *inside the answer* gets no novelty label until it has been through the same gate as the ideas that came in with the question; if it wasn't searched, say "ungated"
- **R068** — When a deliverable enumerates its required artifacts, verify each named one is produced — not just the primary
- **R067** — Exercise every variant a component claims to support before calling it Verified; a recorder must fail loud, not drop
- **R066** — When comparing mechanisms, quantify cost and latency per unit of work, not just capability
- **R096** — Design the brief's stated focal point first, to code-from depth
- **R064** — Before trusting a rule's measured precision, ask whether the measurement put the rule in the decision it actually makes in the product: the same inputs, the same upstream question, the same thing it overrides
- **R063** — Before trusting a presence check ("is this value in the text?"), ask what it would pass on that it shouldn't — a substring of a longer token, a joined string, a different case — and test one such input
- **R062** — Before a deliverable leaves the process, grep it for every identifier scheme the process invented and ask: can the reader resolve this reference with only what they were given?
- **R061** — Before claiming "runs on the reviewer's laptop", ask what every toolchain pin *accepts*, not what it *names* — and run once against a root that has only a different version
- **R060** — When a traceability row says "covered in <file> §N", grep that section for the *specific item* (the command, the number, the branch) before marking it Covered — the section existing is not the item existing
- **R059** — Before trusting any stateful guard ("log once", "latch", "debounce", "first time only") in a DI-hosted component, ask who constructs it and how many times — and assert the count in the integration run
- **R058** — Before calling a gate row a defect, open the served output and ask which kind of miss it is: a wrong commitment, an honest question with the right answer in it, or a read-back
- **R057** — Before deriving numbers or invariants from a dependency's contract, ask which dependency the source material actually names — and when two clues disagree, isolate the design from the answer instead of picking one silently
- **R056** — Before declaring a protective wrapper (timeout, cancellation, retry bound, circuit breaker) "done" for a dependency, enumerate every call site to that dependency and mark each one covered or deliberately uncovered
- **R055** — Before crediting an option with a behavioural property in a comparison table, point to the mechanism step that produces it and write the input that would make it fail
- **R054** — When an authenticated call fails with "missing or invalid", ask whether the credential was non-empty *in the process that made the call* before characterising the credential or the service
- **R053** — After adding content to a fixed-layout slide, page, or label, rasterise it and confirm it didn't overflow or clip
- **R052** — Before claiming a spoken artifact meets a time target, measure it (word-count ÷ speaking-rate), don't estimate
- **R051** — Before choosing which product/topic to lead a sales or interview pitch with, ask which options the presenter can defend under expert questioning, and lead where credibility and market-pull overlap
- **R050** — When a number (or any fact) becomes load-bearing for a decision, record its retrievable source URL beside the claim the moment you label it "Verified"
- **R049** — Before anchoring an economic or financing argument on one number, ask whether you have BOTH the macro (sector/system-level) and micro (unit/household-level) figure, and whether each is the most current authoritative one
- **R048** — Before ranking a live public campaign as a new priority, ask who already owns the fight this quarter
- **R047** — Before treating a job-description process list as the priorities, ask which three create a 5-year arc the leftovers can hang from
- **R046** — Before listing a policy process as a year-1 target, ask whether the text is already locked
- **R045** — Before listing a configuration as a candidate to test, ask what the running system's value for it is right now, read from its source or process environment, not from a document
- **R044** — Before calling a gate, filter, or verdict "fixed", ask which input classes the fix was exercised on, and run one input from every class the system serves that the fix did not touch
- **R043** — Before drawing a conclusion from a load test, ask whether the load shape is the one production actually has, and whether anything else of yours is running on the box
- **R042** — Before shipping a change to one stage of a pipeline, ask what that stage emits when its downstream stage is absent or failing, and run that case
- **R041** — Before waiting on, matching, or killing a process by name, ask whether your own command line contains that name
- **R040** — In a saturated FORMAT, novelty lives in the VERB, not the payload; enumerate the verbs before brainstorming more contents
- **R039** — In a saturated category, "never been done" ≈ "has a hard structural barrier"; to find genuine object-novelty, hunt the barrier, not the object
- **R038** — In a mature commodity industry, defensibility is never the concept; test each idea against the only three moats that exist there — (1) exclusive host/site contract, (2) route/logistics/cold-chain density, (3) regulatory license + operational excellence
- **R037** — Gate the whole field with the disconfirming search BEFORE scoring/ranking; never crown a tournament winner and then kill-test it
- **R036** — In a mature, low-barrier industry, the "clever meta-move" (novel payer, free-to-user, new business model) is presumptively occupied too; stop trying to out-*concept* it and compete on evidenced *execution/moat* — and reframe the deliverable so "innovation" means insight+rigor, not a world-first object
- **R035** — A concept that perfectly fits the "what makes it succeed" profile is presumptively SATURATED; treat high fit as a competition signal, not only an opportunity signal
- **R034** — Before claiming whitespace in a location, enumerate the LIVING incumbents there and what the host already gives free; pin novelty to the specific point, never the shape
- **R033** — Novelty is a gate that runs FIRST and re-runs on every concept change, answered by a *disconfirming* search
- **R032** — When a past failure looks "obviously fixable now," classify *why they didn't fix it* — couldn't / wouldn't / can't — because only "can't" is the trap
- **R031** — When copying a competitor's demand-driving feature, separate the demand mechanism from the balance-sheet mechanism underneath it
- **R030** — When a paywall/login blocks a referenced artifact, exhaust programmatic access before reporting "can't see it"
- **R029** — When prior attempts failed, separate the model they *ran* from the model being *proposed* before inheriting the verdict
- **R028** — When you hold a working credential for a system, query the system before characterising it
- **R027** — When promoting a spike's mechanism into the deliverable, list the machine-specific constants that must become parameters
- **R026** — Derive every wait/timeout/retry/limit from the worst *legitimate* case, and make it a config knob
- **R025** — When a spike needs a long-lived process, start-exercise-teardown it inside one tool call, and confirm "up" before asserting "down"
- **R024** — When the best external source is production-scale, separate its *model* from its *machinery* before deciding adopt-or-reject
- **R023** — When multiple implementations of one calculation disagree, diff them against the system of record with executable code before adjudicating
- **R022** — Before calling a backgrounded command hung, check the environment's cold-start latency
- **R021** — When the deliverable is an artifact, apply the "runs on the reviewer's laptop" check to the artifact, not its generator
- **R020** — Ask a datum's classification and whether it may leave the perimeter, before it reaches a model, store, or third party
- **R019** — Ask for the authoritative source behind an extracted task
- **R018** — Ask what a capability claim actually promises to an audience that can judge it
- **R017** — Before claiming a percentage about content, run the count
- **R016** — Ask what confirmed the cause, before planning around it
- **R015** — Ask whether someone outside this system already answered this about this record
- **R014** — Ask what physical order the sampler walked
- **R013** — Ask whether this step is the best version of itself, or just the first one that worked
- **R012** — Ask how long it will take, and what would make it faster, before starting it
- **R011** — Ask what removing the constraint actually buys, before calling it a defect
- **R010** — Ask what the number is a count OF
- **R009** — Ask what enforces the coupling you just claimed
- **R008** — Size limits against the worst case, not the typical case
- **R007** — Read both ends of every contract
- **R006** — Ask whether this dimension applies before evaluating it
- **R005** — Ask whether the measure of success is itself correct
- **R004** — Ask who consumes this and when
- **R003** — Ask whether a command could settle this
- **R002** — Ask what changes next quarter
- **R001** — Ask how the system already does this

## R091 — Before counting an HTTP 200 as proof a write happened, ask which process owns the local port and which URL actually performs the write
**The question:** This curl returned 200. Is the process listening on that port the one I just port-forwarded, and is the path the handler that performs the side effect — or an HTML page that returns 200 for every URL?
**Born from:** 4IR guestbook take-home (2026-10-21). A smoke loop reported 889 successful writes. Redis's command counter moved by 60. Port 8080 was a local WordPress, and `/?cmd=set` on the real frontend is the Angular page; the write is `guestbook.php?cmd=set`. The second run, on 18080 against that path, moved the counter by 918 and `GET smoke` returned the write count.
**Why this makes thinking better:** a 200 is a property of whoever answered, not of the side effect you meant to cause. Asking who owns the port and which URL writes turns a green curl into a check that can fail.
**Fires when:** any local port-forward, smoke test, or "it returned 200 so the write landed" claim.
**Not this:** ~~"Never trust HTTP status."~~ Status is the right first check. The question adds the process and the path.
**Retire when:** never.

## R065 — Before validating a detector on the absence of false positives, ask whether it has ever been shown to FIRE on a true positive — and before pointing it at a list of "targets," ask whether each address is the thing that holds the value the detector is meant to protect
**The question:** Two halves. (a) A detector that produces no false alarm on clean inputs is not validated — it might be a detector that can never fire. Has it broken on a *known-bad* input (a positive control), and did it localize the cause? (b) A scan is only as good as its target list. Is each address the contract that actually holds the value/behaviour under test, or is it a registry/token/governance address that merely *names* the program while the real surface lives in a different contract I haven't enumerated?
**Born from:** pred_engine profit-fuzz (2026-10-07). The profit oracle was called "validated" on StakeWise producing zero false positives — but it had never been shown to *fire*. A positive/negative control pair fixed that (ungated drain → FAILED with a 1-call shrunk counterexample; owner-gated drain → PASSED). Separately, deriving targets from the universe's one-address-per-program yielded only 4 value-holders from the top-200 by bounty, because most program addresses are governance/token/registry contracts, not the TVL-holding pool/vault the drain oracle needs.
**Why this makes thinking better:** "no false positives" and "works" are different facts, and the gap between them is a detector that is silent because it is dead. A positive control is the cheapest proof the mechanism is alive. And a target list inherits the identity error in its source: an address that names a program is not the address that holds its money, so a clean scan can mean "nothing wrong" or "I scanned the wrong contract." Both halves force the question from "did it stay quiet?" to "can it speak, and did I point it at the right mouth?"
**Fires when:** any detector/gate/oracle/scan validated only on negatives; any "clean sweep" over a target list; any list of addresses pulled from a registry, directory, or one-row-per-program table and then treated as the fund-holding / behaviour-bearing contracts.
**Not this:** ~~"Always hand-pick every target."~~ Auto-deriving targets is right; the rule adds the identity check (is this the value-holder?) and the positive control, it does not ban automation.
**Retire when:** never.

## R064 — Before trusting a rule's measured precision, ask whether the measurement put the rule in the decision it actually makes in the product: the same inputs, the same upstream question, the same thing it overrides
**The question:** When this rule fires in the product, what decides that it gets to fire (whose question, whose pick is it replacing, what text does it read), and did the measurement reproduce exactly that — or did it construct the situation from the answer?
**Born from:** BIGPRIZE round 6 (2026-09-24). The stated-pair rule carried "right 30,300 of 30,593 (99.0%), tested out of time". That population was pairs built from the TRUE code over summary pages. In the product the rule overrides the classifier's own pick on the classifier's own question. Replayed that way over 1,094 clearances it was right 5 of 26 commits and broke 17 answers the classifier had right; the 2026 holdout had shown 0 of 3. The number was real and answered a different question.
**Why this makes thinking better:** a precision figure is a claim about a decision, not about a rule. Constructing test pairs from the known answer silently removes the competitor the rule has to beat (here, a classifier that is right 72% of the time), so a rule can measure at 99% and still do net harm. Asking "what does it replace, and was that in the test?" turns the figure from a property of the rule into a property of the deployment.
**Fires when:** any rule, override, gate or post-processor whose basis was measured offline; any precision quoted for a component that sits after another component in the pipeline; any "tested out of time" whose population was built from ground truth rather than replayed through the upstream steps.
**Not this:** ~~"Offline measurements are worthless."~~ The constructed measurement was the right first test and found the bad pairs (P70). The rule asks for the second test, the replay through the real upstream, before the number is served as a basis.
**Retire when:** never.

## R063 — Before trusting a presence check ("is this value in the text?"), ask what it would pass on that it shouldn't — a substring of a longer token, a joined string, a different case — and test one such input
**The question:** This check says a value is present. Is it testing that the value appears *as the thing it is* (a whole token, the same case where case carries meaning, one item not a concatenation), or only that its characters occur somewhere? What is the one input it would wrongly pass — "FRO" in "from", "K11092" in "K110927", five K-numbers joined into one string — and have I run that input?
**Born from:** BIGPRIZE round 5 (2026-09-24), the third instance in two days. (1) The frontend's "Not in the text" check searched a joined string of five K-numbers (ed248f9, found on a render). (2) The served extractor marked product code FRO grounded in a summary that names no code, because `value.upper() in src.upper()` found it inside "from"; the invented code reached review as the reader's own and the brief asked "MGQ or FRO?" where FDA recorded OLR. The old test wrongly passed a median of 59 of 7,101 FDA codes per real input (75 inputs, max 407). (3) The same session's peer found "MAX" in "maximum" and "K11092" in "K110927" in the page's check. Each was fixed on sight; none was prevented.
**Why this makes thinking better:** a membership test and a presence test read identically in code and are different claims. Asking for the input that should fail turns the test from "it passed on my example" into "it fails where it must", and it points at the state of the art (grounding by character offsets, as Google's LangExtract does, 2025-07-30) rather than another string trick.
**Fires when:** any grounding, citation, "found in the source", dedupe or allow-list check written as `x in text`, `includes()`, `LIKE '%x%'`, or an unanchored regex; any check over identifiers (codes, K-numbers, SKUs, ticker symbols) whose length is short enough to occur inside ordinary words or longer identifiers.
**Not this:** ~~"Never use substring matching"~~ — substring search is right for free text ("does the summary mention hydrogel") and the whole-token version is wrong there ("hydrogels"). The question is which claim the check makes, and one falsifying input per check.
**Retire when:** grounding records character offsets for every value and the checks read the offsets.

## R058 — Before calling a gate row a defect, open the served output and ask which kind of miss it is: a wrong commitment, an honest question with the right answer in it, or a read-back
**The question:** When the gate says NO, what did the product actually do? Did it commit the wrong answer, or did it hold the answer and ask a question that contains the right one? And if I "fix" it by committing, what does the measured base rate say the commitment would be right on?
**Born from:** BIGPRIZE round 1 (2026-09-23). The super-ticket listed C01w (a hip stem, record code MEH) as "a code disagreement, LWJ served". The served file showed otherwise: LWJ was held for review with the question "LWJ or MEH?". The obvious fix was to commit MEH because the text said "calcium phosphate", which is part of MEH's name. Measured on 216,116 real true-code/twin pairs, that rule is right in 326 of 2,518 pairs. The "defect" was the product's correct behaviour, and the fix would have made 87% of such cases wrong.
**Why this makes thinking better:** a pass/fail gate flattens three different outcomes into one bit. The fix for a wrong commitment (a rule) is the opposite of the fix for an honest question (leave it, or find the one fact that settles it). Reading the output before the verdict, and measuring the candidate rule before writing it, stops a gate from pushing the product toward confident wrong answers.
**Fires when:** any gate or eval reports a disagreement on a system that is allowed to abstain or ask; any fix that turns a question into a commitment; any case chosen for fixing because it is "the one that fails".
**Not this:** ~~"Count a question as a pass"~~ — a question the record could have settled is still a miss, and the gate should keep failing it. The label changes; the bar does not. Also not ~~"Never add a rule from one case"~~ — one case is how rules are found. The question is whether the rule has been measured on the population before it ships.
**Retire when:** never.

## R057 — Before deriving numbers or invariants from a dependency's contract, ask which dependency the source material actually names — and when two clues disagree, isolate the design from the answer instead of picking one silently
**The question:** What does the input *say* the dependency is (class name, comment, protocol word, package reference, config key), and do those clues agree? If they don't, which one did I design against, why that one, and is everything that depends on the answer behind a boundary I can swap? A reviewer who knows the real system will ask "how do you know it's X?" — is the honest answer "I read the class name" or "the design doesn't care, and here is the part that does, labelled"?
**Born from:** payment-processor-liveness step 04 round 4 (2026-09-21). The ticket's only clues to the broker were a class name (`EventGridPullWorker`) and a comment ("pulling event data from Azure Event Grid via **AMQP**/SDK"). Round 1 noted the comment was "loose" (Event Grid pull delivery is HTTP-only; AMQP is Service Bus / Event Hubs) — and then rounds 2 and 3 built forty percent of the numbers section on the Event Grid Namespaces pull SDK specifically: lock 60–300 s, quantised release delays, `maxWait 10–120`, a startup invariant, a decision not to renew locks. Every one of those is wrong-for-context if the worker actually reads from a Service Bus queue fed by Event Grid — the pattern the word AMQP literally describes, and the one Microsoft's own page makes likely (namespace topics cannot carry Azure-service or partner events). The liveness *design* was broker-independent throughout; the document did not say so where it mattered, and a hiring manager reading Decision 5 would have had a fair "how do you know this?" Found in a plain-language audit of "which claims are in the ticket, which are inferred", three rounds after the clue was first noticed.
**Why this makes thinking better:** a noticed-but-unresolved ambiguity decays into an assumption the moment you build on it, and the more precise the building (vendor ranges, invariants, spikes), the more authoritative the assumption looks. The rule turns "the comment is loose" from a footnote into a fork: either resolve it, or put an interface at exactly the seam where the answer would land and label the dependent numbers as conditional. It also produces the right deliverable posture for an assessment — "the fix doesn't depend on which; the batch numbers do; here are both" — which is stronger than either guessing or asking.
**Fires when:** an input names a technology by more than one clue (name, comment, protocol, package) and the clues can be read two ways; any numbers table whose every row cites one vendor's documentation; any spike run against an SDK the source material never explicitly imports; any "how do you know this?" a domain reviewer could ask about the dependency itself rather than about the design.
**Not this:** ~~"Never assume the dependency"~~ — you must implement against *something*, and the class name is a legitimate tie-breaker. The question is whether the assumption is *isolated and labelled*, not whether it exists. Also not ~~"Build an adapter for every candidate"~~ — one adapter behind a seam plus a table of what changes for the other candidate is the right amount; two implementations for a take-home is the over-engineering this framework exists to prevent.
**Retire when:** never.

## R056 — Before declaring a protective wrapper (timeout, cancellation, retry bound, circuit breaker) "done" for a dependency, enumerate every call site to that dependency and mark each one covered or deliberately uncovered
**The question:** List every call this process makes to the same remote/resource. For each: is it inside the wrapper, and if not, why is *that* call allowed to hang/retry unbounded? A protective layer that covers the call you were thinking about and none of the others protects the failure you imagined, not the failure you'll get.
**Born from:** payment-processor-liveness step 03 round 3 (2026-09-21). Round 1 spiked and settled a per-call `CancellationTokenSource` on `ReceiveAsync` ("layer 1: a hung receive is handled before liveness has to fire") and scored it 95. `AcknowledgeAsync`, `ReleaseAsync`, `RejectAsync` — three more HTTP calls to the same Event Grid endpoint, made after every batch — had no bound at all through two rounds. A hung ack would have sat through Azure.Core's network timeout and four retries, stalled the loop, and triggered exactly the liveness restart the layer existed to avoid; worse, it silently broke a cell in the Decision 3 table ("all handlers fail → release → beats") because the release could hang. Found by asking "is a term missing from the worst-iteration formula" and tracing where the time goes. Cost if uncaught: the plan's headline property ("network hangs are handled without restart") was true for one of four calls.
**Why this makes thinking better:** wrappers get designed around the call that motivated them, and the motivating call is usually the long one (the poll, the query, the download). The short calls to the same dependency feel too small to hang — but a TCP black hole doesn't care how small the request is. Enumerating call sites turns "we handle hangs" from a feeling into a coverage table, and the "deliberately uncovered" column forces the real decision: some calls *should* run to completion (a final drain, a commit), and saying so is better than defaulting either way.
**Fires when:** any timeout, cancellation, retry cap, or breaker is added to one call of a dependency that is called from more than one place; any claim of the form "X is handled before Y has to fire"; any worst-case-time formula whose terms don't sum to the whole loop body.
**Not this:** ~~"Wrap every I/O call in a timeout"~~ — a blanket wrapper hides the calls that must not be cancelled (the ack after a payment posts is one you may prefer to let finish and log than to cut off and redeliver). The question is *which calls are covered and why the rest aren't*, not a mandate. Also not ~~"Always derive the worst-case formula"~~ — that is R026's job; this rule is about the *coverage* of a mechanism across call sites, which R026's arithmetic doesn't check.
**Retire when:** never.

## R055 — Before crediting an option with a behavioural property in a comparison table, point to the mechanism step that produces it and write the input that would make it fail
**The question:** For each "caught" / "handled" / "safe" cell in an options-scoring table: which numbered step of the described mechanism produces that outcome, and what concrete input would show the cell is wrong? If you can't name the step, the cell is a wish; if you can't name a falsifying input, the cell is unfalsifiable and worth nothing.
**Born from:** payment-processor-liveness step 03 round 2 (2026-09-21). Decision 3 scored option A ("beat on iteration + each ack") 93 with the cell *"ack-failure loop → no beat → caught"*, and rejected option B for "missing" it. The mechanism as written beats at the end of every iteration and in the catch block — so an iteration that receives 10 events, fails all 10 handlers and releases them *completes and beats*. The cell was false as designed; the 15-point margin over B was built on it. Found only when a practitioner post (Shinder 2026) described the restart storm that "catching" it would cause — i.e. the false cell was also pointing at the wrong property. Cost if uncaught: a liveness design shipped with a claimed property it didn't have, and a rejected option that was actually correct.
**Why this makes thinking better:** a scoring table is persuasive in proportion to how many cells it has, and cells are cheap to fill from intent rather than from mechanism. Forcing each behavioural cell to cite a step turns the table back into a derivation. The falsifying-input half also catches the subtler failure: a property that *can* be produced but *shouldn't* be — you only notice when you write down the input ("downstream DB is slow") and ask whether "caught" is the outcome you want for it.
**Fires when:** any options table with behavioural columns (handles X / catches Y / safe under Z); any claim that a design "covers" a failure class; any time a chosen option's margin over the runner-up comes from one or two cells.
**Not this:** ~~"Don't use scoring tables"~~ — they are the best tool for making a choice attackable; the fix is to make each cell traceable, not to drop the table. Also not ~~"Always test every cell"~~ — the question is *which step produces it*, which is answerable from the design in a minute and is what a reviewer would ask.
**Retire when:** never.

## R054 — When an authenticated call fails with "missing or invalid", ask whether the credential was non-empty *in the process that made the call* before characterising the credential or the service
**The question:** Print the credential's length (never its value) in the same command that sends it. Was it actually there? Only then decide between "key rejected", "service down", and "I sent nothing".
**Born from:** payment-processor-liveness step 02 (2026-09-21). Sourced `.env` in one tool shell call, sent Valyu requests in later calls, got `401 {"error":"Unauthorized","message":"API key is missing or invalid"}` on two hosts, and reported "Valyu is down for this session — key rejected". The harness claims shell state persists between calls; cwd does, exported env vars do not. The key was empty. Cost: the mandated research tool was skipped for a whole phase, and a false statement about the user's credential went to the user. Found by re-running with the source and the request in one command and getting 200.
**Why this makes thinking better:** "missing or invalid" is two hypotheses, and the cheap one is on our side of the wire. It also generalises: any time a tool claims persistence (shell state, sessions, caches, connections), test the claim with a one-line probe before building a conclusion on it. The evidence for "rejected" and for "never sent" looks identical from the server's response; only the client side can tell them apart.
**Fires when:** any scripted call returns an auth error; any claim of state persistence across tool invocations is load-bearing.
**Not this:** ~~"Always source the .env in every command"~~ — that is one mechanism for one tool, and it would not have caught a stale session cookie, an expired token, or a wrongly-scoped key. The question is *what did I actually send*, which covers all of them. Also not ~~"Never trust the harness's persistence claims"~~ — test them, don't ban them.
**Retire when:** never; it costs one `${#VAR}` and catches a class of false diagnosis.

## R046 — Before listing a policy process as a year-1 target, ask whether the text is already locked
**The question:** For every named process (declaration, resolution, treaty, annex, work programme): is the text still movable, or is it in silence / near-final / already adopted? If locked, what is the *follow-up* job, and is that still worth a year-1 slot?
**Born from:** BROOKE-A4AH understanding + iterate R1 (2026-09-06). The brief listed "influencing" the UN HLM PPPR declaration. On 6 September 2026 the meeting is 19 days away and the political declaration is already near-final. Treating ratification of the WHO Pandemic Agreement as a 2026 activity would have been a year behind Article 31 (signature/ratification opens only after the PABS annex at WHA80, May 2027).
**Why this makes thinking better:** it separates "the process is live" from "the text is live." Advocacy plans fail when they spend the first year pushing a door that has already closed, and they look junior to anyone who lives on that calendar.
**Fires when:** any plan names a negotiation, declaration, treaty, or resolution as a near-term target.
**Not this:** ~~"Never target a process once a draft exists."~~ Follow-up, COP rules, annexes, national plans, and work programmes are often still movable after the headline text locks. The question is *which layer is open*, not a ban on the file.
**Retire when:** never.

## R047 — Before treating a job-description process list as the priorities, ask which three create a 5-year arc the leftovers can hang from
**The question:** Is this list the *job* or the *choice*? If I repeated every bullet as a priority, would a reviewer call that junior? Which three frames can carry the rest as tasks, and what is the one-sentence reason each leftover waits?
**Born from:** BROOKE-A4AH iterate R1 (2026-09-06). The draft deliverables named eight processes. The assessment asked for three priorities. Reciting the JD is the failure mode the question is designed to catch. The same class appears in any take-home that pastes a role description next to a "choose" question.
**Why this makes thinking better:** it forces a ranking instead of a restatement, and it makes the leftovers visible so they cannot sneak back in as a fourth priority in disguise.
**Fires when:** the source material is a JD, a deliverables list, or a strategy menu, and the ask is to choose / rank / sequence.
**Not this:** ~~"Never mention more than three things."~~ Year-1 tasks (a strategy document, a CoP, a brief) can sit under a priority. The question is whether they are *priorities* or *how the priorities get done*.
**Retire when:** never.

## R048 — Before ranking a live public campaign as a new priority, ask who already owns the fight this quarter
**The question:** Who is running the public version of this fight right now, what is their ask this quarter, and what happens if this post duplicates it? If campaigns already has a petition, ambassador, and a dated ask, what is the *systems* remainder — law, census, enforcement, demand-side policy — and does that remainder belong inside another priority?
**Born from:** BROOKE-A4AH iterate R1 (2026-09-06). Brooke's public channel is mid-petition to Amazon UK on ejiao, to be presented in September 2026, with a named Donkey Skin Trade Ambassador. Making donkey skin Priority 1 would have hired a second campaigns director in the month the first one is delivering. Folding the *systems remainder* into "count and value the animal" is the correct remainder, not a new flag.
**Why this makes thinking better:** it stops a plan from re-owning a fight that is already staffed, and it surfaces the unowned remainder — which is usually the actual job.
**Fires when:** a candidate, strategy, or ticket proposes to "lead" a campaign that already has a public owner, a petition, a celebrity/ambassador, or a dated ask.
**Not this:** ~~"Never work on a live campaign."~~ Shared files are normal. The question is ownership and remainder, not a ban.
**Retire when:** never.

## R049 — Before anchoring an economic or financing argument on one number, ask whether you have BOTH the macro (sector/system-level) and micro (unit/household-level) figure, and whether each is the most current authoritative one
**The question:** For any "the money case" argument: do I have the *macro* number (how underfunded/large the whole system is) AND the *micro* number (what one unit is worth to the person deciding)? Are both the newest authoritative source, or did I hunt one altitude, find a good figure, and stop? Which audience does each serve?
**Born from:** BROOKE-A4AH iterate R2 (2026-09-06). R1 researched the micro figure (ILRI 2026, USD 567/household/year for a working donkey) exhaustively and stopped. It never asked whether a current *macro* sector-financing headline existed — and one did: WOAH's *State of the World's Animal Health Report 2026* (13 May 2026, four months before the assessment, squarely on the role's financing theme) reports animal health receiving **as little as 0.6% of global health spending** against a record **US$2.9tn** in defence. The micro number closes a minister; the macro number opens the systems case. Leading a financing-themed role with only the household figure is a weaker, less current frame than a well-briefed candidate would use.
**Why this makes thinking better:** it separates two numbers that do two different jobs for two different audiences (the Geneva/finance-ministry reader wants the sector headline; the line-ministry reader wants the balance-sheet line), and it stops a number-hunt from terminating at the first strong figure. Asking it costs one search and usually surfaces the altitude you skipped.
**Fires when:** any plan, memo, or pitch is about to lead with a single economic/financing statistic; any "sell the loss / sell the value" argument; any brief whose theme is funding or investment.
**Not this:** ~~"Always use two numbers."~~ Some arguments genuinely need only one altitude, and stacking figures can dilute. The rule adds the *question* (do both altitudes exist, and is each the current authoritative one?), not a quota.
**Retire when:** never.

## R050 — When a number (or any fact) becomes load-bearing for a decision, record its retrievable source URL beside the claim the moment you label it "Verified"
**The question:** For every figure a decision now rests on: is the exact source (URL, doc, query) written down next to it, so the next round re-verifies in one click — or only a "Verified" label that forces a re-search to reconfirm? If someone had to search again to find where the number came from, it was never fully verified in the document.
**Born from:** BROOKE-A4AH iterate R3 (2026-09-06). The ILRI figure (USD 567, 95% PI 479–660, per household/year, Ethiopia) was labelled "Verified" in R1–R2 with **no URL recorded**. Re-checking it this round took two searches and it *briefly appeared unverified* before being pinned to the CGSpace/CGIAR item "Estimating the economic value of working donkeys in Ethiopia." The number was right; the provenance was not one click away, which is exactly what a load-bearing claim needs. (The re-check also caught a precision error: it is a *prediction* interval, not a confidence interval.)
**Why this makes thinking better:** a "Verified" label is a claim about the past ("I checked once"); a recorded URL is a claim anyone can re-run now. Load-bearing facts get re-attacked every round, and the cost of re-attacking should be a click, not a re-derivation — which also catches the case where the original "verification" was of the wrong artifact (a docstring, an abstract, a mirror) rather than the primary source.
**Fires when:** any figure, quote, date, or capability moves from background context to something a decision or ranking depends on; any claim about to be labelled "Verified" in a document that will be read again.
**Not this:** ~~"Cite a source for every sentence."~~ Most sentences are reasoning, not load-bearing external facts, and footnoting all of them is noise. The rule fires only when a fact becomes *load-bearing* — the ones that get re-attacked and must survive a one-click recheck.
**Retire when:** never.

## R051 — Before choosing which product/topic to lead a sales or interview pitch with, ask which options the presenter can defend under expert questioning, and lead where credibility and market-pull overlap
**The question:** For each candidate lead (product, feature, topic): if the audience is (or is role-playing) a domain expert who will probe it, can the presenter defend it hands-on — or only describe it? Score each option on *market-pull now* AND *presenter-defensibility*, and lead where both are high; carry the high-pull-but-shallow option as an honest arc, not a claim.
**Born from:** CANONICAL-CFE round 1 (2026-09-08). The hottest 2026 story for Canonical is the VMware/Broadcom exit → OpenStack, but the candidate's own written interview states no OpenStack/Ceph hands-on. Leading there would have put the strongest market wedge on the candidate's weakest ground in front of a Canonical field engineer who knows OpenStack cold. Leading with Ubuntu Pro + Kubernetes/AI (genuine strengths) and presenting VMware→OpenStack as the *extension arc* + an honest Q&A answer kept market-pull without manufacturing a defensibility trap.
**Why this makes thinking better:** "most impressive topic" and "topic I can survive questions on" are different axes, and a pitch is graded on the second the moment an expert is in the room. Asking it forces both scores instead of defaulting to the flashiest option; it also legitimises leading with a "safer" choice when the safe choice is still on-trend.
**Fires when:** any interview, demo, sales deck, or panel where the presenter must choose what to foreground and the audience can question it in depth.
**Not this:** ~~"Never lead with the hottest/hardest topic."~~ When the presenter *can* defend the high-pull topic, lead with it — that's the best of both. The rule adds the defensibility score; it does not ban ambition. And an honest "I'd close that gap by doing, here's how" can itself be the strongest answer.
**Retire when:** never.

## R052 — Before claiming a spoken artifact meets a time target, measure it (word-count ÷ speaking-rate), don't estimate
**The question:** For any talk, demo, script, call, or read-aloud with a duration target: have I *counted the words and divided by a speaking rate* (≈130–150 wpm), or am I eyeballing "feels like ~20 minutes"? What's the measured number, and how far is it from target?
**Born from:** CANONICAL-CFE round 1→2 (2026-09-08). Round 1 asserted the 12-slide deck ran "~19–20 min." Round 2 measured the script: **1,541 spoken words ≈ 11–13 min** — roughly *half* the 20-minute brief. The eyeballed estimate was off by ~8 minutes, which changes the entire plan (the deck needs to grow, not ship). An under-length presentation reads as under-prepared, the opposite of what the brief rewards.
**Why this makes thinking better:** duration is a measurable quantity masquerading as a judgement call. A word count is one command; a "feels about right" is a guess that routinely errs by a factor large enough to invalidate the deliverable. Measuring also tells you *which direction* and *by how much*, so the fix is sized correctly instead of nudged.
**Fires when:** any deliverable has a spoken/performed time target — interview presentations, demos, conference talks, sales calls, video scripts, voiceovers.
**Not this:** ~~"Never estimate duration."~~ A rough estimate is fine for early framing. The rule fires when the time target is a *pass/fail criterion* — then measure before claiming it's met.
**Retire when:** never.

## R053 — After adding content to a fixed-layout slide, page, or label, rasterise it and confirm it didn't overflow or clip
**The question:** For any output with a fixed frame (a 16:9 slide, a print page, a badge, a card, a table cell): after adding or lengthening content, did I actually *render and look at it*, or only re-run the builder and trust exit-0? Does any text run off the bottom, collide with a footer, or get clipped?
**Born from:** CANONICAL-CFE round 2 (2026-09-08). Expanding the deck from 12→15 slides added a competitive slide with four rows plus a closing line; the builder exited 0 and produced a valid 15-page PDF, but the closing line was **clipped off the bottom edge** and slide 7's source line collided with the footer. Rasterising the two densest new slides caught both; a "it built successfully" check would have shipped lost text.
**Why this makes thinking better:** a successful build proves the file is well-formed, not that the content fits the frame. Fixed-height layouts silently drop overflow — there's no error, so the only detector is looking at the pixels. One `pdftoppm`/screenshot per changed slide is seconds and catches a class of defect that is invisible to every other check.
**Fires when:** content is added to anything with a fixed visual frame — slides, PDF pages, print layouts, image captions, fixed-width UI labels, deck footers.
**Not this:** ~~"Never use fixed layouts / always auto-size."~~ Fixed 16:9 slides are correct for a deck; auto-fit has its own failure modes. The rule adds the *check* (rasterise and look), not a ban on the layout.
**Retire when:** the render pipeline fails loudly on overflow (e.g. an automated clip-detection test in the build).

## R045 — Before listing a configuration as a candidate to test, ask what the running system's value for it is right now, read from its source or process environment, not from a document
**The question:** For every arm of an A/B, stall, or tuning study: what is the live value of this knob today (`systemctl show -p Environment`, the source file, `/healthz`)? If an arm equals the baseline, delete the arm.
**Born from:** EtoBox 2026-09-03. PART 4's sidecar stall study listed `session.intra_op.allow_spinning=0` as a candidate; the sidecar had set it since 2026-09-02 (`cross_encoder_sidecar.py`: "stop idle busy-wait spinning"). In the same round a "closed" claim that fixed-length padding was a `CrossEncoder` constructor argument failed at run time — the argument belongs to the Transformer module in the installed 5.4.0; the read had been of a docstring, not the signature that was called.
**Why this makes thinking better:** a study measures differences from the true baseline; an arm equal to the baseline produces a false "no effect" and spends the run. Reading the live value also catches the case where a documented mechanism is not the one the process uses.
**Fires when:** writing any study arm, and when a plan says a mechanism "is a one-line change".
**Not this:** ~~"Always read the whole source before planning."~~ One `grep` of the knob name is enough.
**Retire when:** the deployed services print every knob at boot and in their health endpoint, and the plan cites that output.

## R044 — Before calling a gate, filter, or verdict "fixed", ask which input classes the fix was exercised on, and run one input from every class the system serves that the fix did not touch
**The question:** The fix was proven on which inputs? List the classes the system serves (from the traffic census: scripts, query shapes, corpora) and run one live input per class that the proof did not include.
**Born from:** EtoBox 2026-09-03. lock67 made the nonsense zero-state "a pool verdict, not a top-3 verdict" and the plan carried it as closed. The CJK/Cyrillic/Arabic character-overlap branch runs before the pool logic; a Japanese known-item (`指輪物語 上`, 6 exact records in the index) was served `nonsense_no_result`, `total 0`, `state stable` on its cold request whenever the kNN fold won the race. Found by probing a query shape from the grammar list rather than from the defect list.
**Why this makes thinking better:** "fixed" becomes a claim per class with a run per class; the class list comes from what the system serves, not from the bug report that opened the ticket.
**Fires when:** any change to a rejection, zero-state, dedupe, demotion or certification rule. **Sharpened 2026-09-24 (BIGPRIZE round 5): also any rule whose precision was measured on a population that contains the right answer by construction.** The FDA twin-pair rule was measured on 216,116 pairs each holding the clearance's true code (94–96% right), so it could never show what it does when *neither* twin is right; a transcranial focused ultrasound headband (FDA route De Novo) was committed to "Transcranial Magnetic Stimulator". The out-of-set class needs its own population — here, pairs from another regulation of the same panel, wrong by construction: 2,343 of 2,985 such commits left a word both names share unstated, against 454 of 42,304 right ones, and that became the guard. Ask: *what does this rule do when none of its candidates is right, and which population would show it?*
**Not this:** ~~"Never write script-specific rules."~~ The branch may be right; the rule asks for the runs.
**Retire when:** the judgment set carries a class per served script and shape and runs on every build.

## R043 — Before drawing a conclusion from a load test, ask whether the load shape is the one production actually has, and whether anything else of yours is running on the box
**The question:** A measurement batch is a load generator. Before reading its numbers, ask: does production ever see this shape (N sequential heavy queries plus organic, plus my own image build on the same host)? If not, which of the conclusions survive an organic-only window, and did I run that window?
**Born from:** EtoBox search program, execution round 1 (2026-09-02). Batches 6–10 (24 deep queries each, on top of organic traffic, twice overlapping `docker compose build`) showed 40 % reranker "busy" failures and led to a written conclusion that cross-encoder throughput was the ceiling. A 10-minute organic-only window measured demand at ~0.25 reranks/s against 2–3/s of capacity; the failures were a keep-alive race. The conclusion had already been published.
**Why this makes thinking better:** it separates "the system under my probe" from "the system under its users". Load tests remain valuable for capacity planning; the question forces the reader to name which regime each number describes before it becomes a decision.
**Fires when:** any p50/p90, error rate, or capacity verdict is taken from a run you started, on a host you share with your own builds, deploys, or other jobs. **Sharpened 2026-09-03: also any automated gate that runs immediately after the deploy it is judging.** EtoBox's relevance gate blocked a roll on two classes at 42.9 % and 0.0 %; every query was hand-checked correct live at that moment, and a warm re-run twenty minutes later on the same image scored 95.8 % against a 95.5 % baseline with both classes at 100 %. The gate was measuring the cold system its own rolling restart had just created — three replicas recreated, every cache empty, 333 queries arriving at once. The question to ask when wiring a check into a deploy is not only *is this the right threshold* but *what state does my own deploy put the system in while this check runs, and does a failure have to reproduce before it blocks?*
**Not this:** ~~"Never benchmark on production."~~ Sometimes production is the only place the real data and the real index exist. The rule adds the load-shape question; it does not ban the run.
**Retire when:** never.

## R042 — Before shipping a change to one stage of a pipeline, ask what that stage emits when its downstream stage is absent or failing, and run that case
**The question:** For a change to retrieval, fusion, or a first-stage ranker, ask: what does the user see when the next stage (reranker, certifier, enrichment) is slow, busy, or down — and did I run the change with that stage disabled?
**Born from:** EtoBox lock81 (2026-09-02). Propagating hybrid-fusion order into the score was correct with the cross-encoder present; with the reranker busy, a vector-only neighbour sharing no query token led the page ("Paintings and Drawings at Wilton House" for "ndebele house painting"). Found by a live probe 40 minutes after rollout; fixed by a damping rule (lock81b) that a "reranker absent" run would have demanded before shipping.
**Why this makes thinking better:** multi-stage systems degrade one stage at a time; the happy path hides the ordering the unhappy path serves. Asking for the downstream-absent run makes the fallback behaviour a designed artefact rather than an accident.
**Fires when:** editing any stage whose output is normally corrected by a later stage — candidate generation, fusion, first-pass scoring, spelling, entity detection.
**Not this:** ~~"Always add a fallback ordering."~~ The rule asks for the run; the answer may be "the degraded order is acceptable" or "we must not serve without the reranker" — both are legitimate.
**Retire when:** never.

## R041 — Before waiting on, matching, or killing a process by name, ask whether your own command line contains that name
**The question:** Any `pgrep -f`, `pkill -f`, or `ps | grep` inside a shell you are about to run (locally, over ssh, in a background job) — ask: does the string I am matching also appear in *this* command's own argv, or in a sibling job's argv? If yes, bracket a character (`[r]olling`) or match on a pid file.
**Born from:** EtoBox 2026-09-02, three times in one day: `pkill -f "rolling_restart_backend.sh"` killed the ssh session issuing it; `pkill -f "19997:127.0.0.1:9201"` killed the remote shell; four chained deploy waiters looped on `pgrep -f "docker compose build"` for an hour because each waiter's own argv contained that text — production sat on a stale image throughout. The first pattern had been bracketed; the second literal in the same expression had not.
**Why this makes thinking better:** the self-match is invisible when writing because the author is thinking about the target process, not about the shell that will carry the text. The question moves attention to the carrier, and it generalises to any "wait until X is gone" loop.
**Fires when:** writing any process-name match into a command that will itself be a process.
**Not this:** ~~"Never use pkill -f."~~ It is often the right tool. The rule adds the self-match question for every literal, not just the first.
**Retire when:** never.

## R028 — When you hold a working credential for a system, query the system before characterising it
**The question:** Before writing any verdict about a third-party API, dataset, or service — what it contains, how big it is, what it costs, whether it can do the thing — ask: *do we already hold a working credential for it, and have I run a query against it **this session**?* If yes, the vendor's docs, their changelog, their own description, and our previous integration's failure history are all **secondary** to what the live endpoint returns right now.
**Born from:** BROWSE round 0/1 (2026-08-19). Round 0 ruled the Hardcover API out for curation, citing its self-declared beta status and our connector's 20-day silent death from a renamed GraphQL field. A working 539-char token was on the dedi the whole time. One introspection query returned 142 root fields including `lists` (310,553 curated lists), `prompts`, `characters`, and a Mood/Pace/Content-Warning tag vocabulary — overturning the verdict. A second query showed a full 100-book curated list exports in 0.29s, overturning the rate-limit economics too ("60/min, 200 ISBNs per 6 minutes" was the *per-ISBN enrichment* access pattern, not the bulk-list one). The user caught it in four words: "YOU HAVE THE HARDCOVER API."
**Why this makes thinking better:** documentation describes intent and lags reality in both directions — a beta API often exposes far more than it documents, and a stable one often documents what it no longer serves. A past integration failure describes *one query against one field at one time*, not the surface area. Holding a credential converts an argument into a measurement, and the check costs one request. This is R003 ("can a command settle this?") specialised to the case where the check was *considered and answered from documentation* — the shallow-answer failure mode, which is the most common way a check fires and misses.
**Fires when:** about to state what a third-party system contains, exposes, costs, limits, or cannot do — especially when arguing *against* using it, and most especially when a previous round already characterised it and this round is inheriting that characterisation.
**Not this:** ~~"Always integrate an API you have access to."~~ That removes the option of a well-reasoned no, and plenty of accessible APIs should be declined for cost, stability, licensing, or fit. The rule adds the *measure-before-you-characterise* question; the verdict stays open, and "we queried it and it is still the wrong tool" is a fully passing answer.
**Retire when:** never.

## R027 — When promoting a spike's mechanism into the deliverable, list the machine-specific constants that must become parameters
**The question:** A throwaway spike proves a mechanism using whatever was convenient — an absolute path, a hardcoded URL, a personal API key, a fixture id, a local port. Before that mechanism becomes deliverable code, ask: which of those convenient constants are **machine-specific or secret**, and is each one now a CLI arg / env var / config value rather than a literal copied from the spike? The spike's job was to prove it *works*; the deliverable's job is to work on **someone else's laptop**.
**Born from:** interface.ai CUA take-home, round 6 execution-plan (2026-08-16). The buildability spikes all import `PAGE_URL = "file:///Users/amanaatawodi/interface.ai/_scratch/hostile.html"` from `spike.py` — an absolute, machine-specific path. It was correct for the spike (fastest way to prove ARIA perception + replay) and would be a reviewer-laptop failure if copied into the deliverable, where the target must come from `--target`. The plan already specifies `--target` as a CLI arg, so the design is right; the risk is purely *implementation copying the spike's literal*. Caught by grepping the scratch dir for the absolute path before scoring reproducibility.
**Why this makes thinking better:** spikes and deliverables have opposite constraints — a spike optimizes for "prove it now on this machine," a deliverable for "run anywhere with no undocumented step." The convenient constants that make a spike fast are exactly what breaks portability, and they're invisible once the mechanism "works." An explicit promote-time inventory (what was hardcoded → what must be a parameter) is a cheap grep that turns a latent reviewer-laptop failure into a checklist item.
**Fires when:** a proven spike/prototype is about to be assembled into shippable/reviewable code — especially anything with paths, URLs, credentials, ports, or environment-specific fixtures.
**Not this:** "Never hardcode anything in a spike." That would slow the spike down for no reason — hardcoding is the *right* call while proving a mechanism. The rule adds the *promote-time inventory* question, not a ban on convenient constants during exploration.
**Retire when:** never.

## R026 — Derive every wait/timeout/retry/limit from the worst *legitimate* case, and make it a config knob
**The question:** For each numeric bound in the plan — a checkpoint timeout, a retry count, a backoff curve, a page size, a max-steps cap — ask: what is the slowest/largest *legitimate* case this must still accept, is the bound derived from that (not from the typical case), and is it a config parameter rather than a hardcoded constant? A bound set to the typical case silently reclassifies legitimate-but-slow behaviour as failure; a hardcoded bound forces a code change when one tenant/app is slower than another. **And the other direction:** is there an external *ceiling* the bound must stay under — a broker lock/lease/visibility timeout, an upstream request timeout, a token lifetime, a rate limit window — and does `batch × per-item budget` (or the equivalent product) fit under it, or is renewal designed in? *(Sharpened 2026-09-21, payment-processor-liveness round 2: `ReceiveMaxEvents 10 × PerEventBudgetSeconds 30 = 300 s` of processing was planned against an Event Grid `receiveLockDurationInSeconds` default of 60 — acks would have failed with expired locks and every event would have redelivered. The worst-legitimate-case question was asked; the ceiling question was not.)*
**Born from:** interface.ai CUA take-home, round 5 (2026-08-16). spike6 replayed a slow-loading member (1200 ms) against a checkpoint wait: at a 3000 ms timeout it correctly returned `success` (web-first wait, waited 1301 ms); at a 400 ms timeout the *same legitimate load* returned `hard_failure` (waited 406 ms). Nothing was wrong with the app or the flow — only the bound. Across hundreds of tenants running the same vendor product at different speeds, a single hardcoded checkpoint timeout would produce false hard-failures on the slow ones, and "fix" would mean shipping a code change instead of overriding a per-tenant config value.
**Why this makes thinking better:** it turns invisible magic numbers into decisions with a stated basis and an owner. "Timeout = 400 ms" answers no question; "checkpoint timeout, default 3 s, per-tenant override, sized to the slowest legitimate load we've observed" answers *what legitimate case must this accept* and *who tunes it when reality differs*. It also directly feeds the business-outcome vs hard-failure taxonomy: many "failures" are just bounds set below the worst legitimate case.
**Fires when:** the plan contains any numeric bound that gates success/failure or throughput — timeouts, retries, backoff, batch/page sizes, max-steps, rate limits — especially when the same code runs across environments/tenants/datasets that vary in speed or size.
**Not this:** "Always use long timeouts" or "always make everything configurable." A bound set too high hides real hangs, and trivial constants that never vary don't need a knob. The rule adds the *worst-legitimate-case + is-it-config* question, not a mandate to inflate every limit or expose every constant.
**Retire when:** never.

## The One Thing That Makes A Rule Good Or Bad

**A good rule adds a question. A bad rule removes an option.**

That's the whole test. A rule that forbids an answer permanently narrows what this project can consider, based on one context where that answer happened to be wrong. A rule that adds a question makes us look somewhere we weren't looking, and leaves the conclusion open.

| Handicapping (never write these) | Enabling (write these) |
|---|---|
| "Never use Kubernetes." | "Before choosing infrastructure, ask how this system already deploys things." |
| "Always add Prometheus metrics." | "Ask who will need to know this is progressing, and what they'd need to see." |
| "Don't build custom parsers." | "Before writing a parser, check whether the format has a maintained library." |
| "Use Postgres for everything." | "Ask what access pattern this data actually has before choosing a store." |

The left column looks like experience and is actually scar tissue. It bans the thing that hurt us once, in every future context, including the ones where it's right.

Every rule must make thinking **more complete, more open, and more likely to reach the best answer.** If a rule would make us think *narrower*, it's wrong even when its conclusion happened to be right.

### The Three Tests

Before adding a rule, put it through all three:

1. **Does it add a question or remove an option?** Adding a question is good. Removing an option needs to be rewritten as a question.
2. **Would this rule have been wrong in some other reasonable context?** If yes, it's too specific — find the *question* underneath it that would have been right in both contexts.
3. **Does it make us think wider or narrower?** Wider is the only acceptable answer.

A rule that fails any of these isn't ready. Rewrite it as the question that would have caught the mistake.

---

## Miss Analysis — Explaining The Mistake And How The Prompt Should Have Caught It

When a mistake, bug, or gap is found, fixing it is half the job. The other half is explaining **why the process didn't catch it** and **what to do with the prompt so it can't happen again.** Without that, the framework stays exactly as blind as it was.

Write this whenever something real is caught:

```
### Miss Analysis — <short name>

**The mistake:** what was actually wrong, concretely — the file, the field, the number.

**Cost if it had shipped:** the real consequence, including how hard it would have
been to diagnose in the wild.

**How it was found:** the question, command, or search that surfaced it.

**Why the process missed it:** one of the three below.

**How to use the prompt so this never happens:** the exact question to ask or
instruction to add, phrased so that it would have caught *this specific case*.

**Rule written or sharpened:** R00N.
```

### The Three Reasons A Process Misses Something

Diagnose which one it was, because the fix is different for each:

1. **A check existed, fired, and was answered shallowly.** The question got asked and got a confident, wrong answer. The fix is not a new rule — it's requiring **evidence** for that answer. Most misses are this one, and adding a new rule here makes the pile worse without changing anything.
2. **A check existed but never fired.** Its `Fires when` is too narrow, or it's buried so deep in the prompt that it's skipped in practice. The fix is to widen the trigger or move the check somewhere it will actually be read.
3. **No check existed.** A genuinely new class of gap. The fix is a new rule.

### If A Human Had To Ask The Question, That's The Finding

The most important signal is **who found it.** If a person had to ask *"are we actually ready to build?"* or *"have you verified what other people did?"* and that question immediately turned up a blocker, then the process should have been asking it — not the human.

**Any question a human has to ask twice belongs in the prompt.** Write it down as a rule, in question form, and put it where it fires on its own.

That's the difference between a framework that improves and one that just accumulates text: the human's judgement gets absorbed into the process rather than being re-supplied every round.

## When To Write A Rule

Write one when a round reveals:

- **A mistake** — we got something wrong and it was avoidable.
- **Incomplete thinking** — the reasoning wasn't wrong, it just stopped too early or didn't consider a dimension.
- **A gap that shouldn't have existed** — something obvious in hindsight that nothing in the process prompted us to look at.
- **A repeated near-miss** — the third time you catch the same category of thing manually, the process should be catching it.

Do **not** write a rule for:

- A one-off detail specific to this ticket. That belongs in the ticket's understanding doc.
- Something the existing prompts already cover. Point at the existing rule instead — if it didn't fire, the problem is that it's buried, not that it's missing.
- A preference. Rules come from mistakes, not taste.

**Rule debt is real.** Twenty rules nobody reads is worse than five that fire. When adding, check whether an existing rule should be sharpened instead, and retire the ones that have stopped earning their place. A pile of rules handicaps by volume even when each one is individually enabling.

---

## The Format

```
### R00N — <short name>

**Rule:** the question to ask or check to run, in one line.

**Born from:** the specific mistake or gap. Concrete — a reader should be able to
judge whether the rule actually follows from it.

**Why this makes thinking better:** what it opens up that we weren't seeing.

**Fires when:** the situation where this applies, so it doesn't fire everywhere.

**Not this:** the handicapping version we deliberately avoided writing.

**Retire when:** the condition under which this stops being useful.
```

`Not this` and `Retire when` are the two fields that keep the file honest. The first forces the enabling-versus-restricting choice to be explicit. The second admits that a rule born from one era of a project can outlive its usefulness.

---

## The Rules

### R001 — Ask how the system already does this

**Rule:** Before designing a path for data, deploys, or execution, ask: *how does this already flow in this system?* Then justify any new path against the existing one.

**Born from:** A backfill was built as a direct Cassandra → Python → Snowflake path while the canonical `CDC → MSK → Spark → Iceberg → Snowflake` pipeline already existed and had been verified live. The pipeline was confirmed to exist and then ignored. Cost: a parallel path to maintain, no reuse of existing observability, on-call unfamiliar with it. Scored 50/100 on architecture fit against 98 for the version that routed through the pipeline.

**Why this makes thinking better:** It surfaces reuse that's invisible when you frame the task as "get data from A to B." The answer might still be a new path — but now that's a decision with a rationale rather than an oversight.

**Fires when:** any component moves data, deploys something, or schedules work.

**Not this:** *"Always route through the existing pipeline."* Sometimes the existing pipeline is wrong for the job, and a rule that mandates it would force a bad fit.

**Retire when:** never, probably. This one generalizes.

### R002 — Ask what changes next quarter

**Rule:** For every hardcoded value, ask: *when the objective changes next quarter, does the team flip a knob or rewrite the script?*

**Born from:** Six SMS table names hardcoded into a backfill script, where the obviously-next request is "add four more tables" — which would have required a code change rather than a config change. The generalizable version cost roughly an hour more to build.

**Why this makes thinking better:** It replaces "what does this need to do?" with "what will this be asked to do next?" — which is usually visible if you look, and is where the real cost of a design shows up.

**Fires when:** any value, list, threshold, destination, or rule is written into code.

**Not this:** *"Make everything configurable."* Config for its own sake is its own kind of mess — unused knobs are surface area, and every one has to be documented and tested. The rule is to *ask*, then decide with the cost test: configurable if it's <20% extra effort, or if the extension is >50% likely.

**Retire when:** never. This is the core Tala lesson.

### R003 — Ask whether a command could settle this

**Rule:** Before arguing about a factual claim, ask: *can I turn this into a fact right now with a command, a query, or ten lines of throwaway code?* If yes, run it instead of reasoning about it.

**Born from:** Rate limits designed for a Cassandra backfill without ever running `nodetool tablestats` to learn the actual table sizes, when the cluster was accessible the whole time. The data shape that should have driven the design was one command away.

**Why this makes thinking better:** It converts confident prose into measured fact, and it's usually faster than the argument it replaces. It also tends to surface the thing nobody thought to ask about.

**Fires when:** any claim about data shape, library behaviour, system state, versions, or performance.

**Not this:** *"Verify everything before deciding."* Some things genuinely can't be checked yet, and demanding proof for all of them stalls the work. The rule is to notice what's cheaply checkable and check *that*.

**Retire when:** never.

### R004 — Ask who consumes this and when

**Rule:** Before adding anything to a plan, ask: *which part of the system reads this, at what moment, to do what?* If you can't name the consumer and the moment, you haven't established that it's needed.

**Born from:** Repeatedly proposing components that sounded like good practice — metrics, abstractions, extra artifacts — without being able to say who would use them. The suggestions survived review because "it's good practice" is hard to argue with, and several were pure scope.

**Why this makes thinking better:** It converts "is this good?" into "is this used?", which is answerable. It also improves the things that *do* survive, because knowing the consumer usually changes the shape of the output — an artifact designed without a known reader is generally the wrong shape.

**Fires when:** proposing any new component, artifact, output, metric, or abstraction.

**Not this:** *"Only build what's explicitly requested."* That bans the genuinely smart addition nobody asked for, which is often where the value is. The rule is to *know how it will be used*, not to wait to be told.

**Retire when:** never.

### R005 — Ask whether the measure of success is itself correct

**Rule:** Before scoring against a bar, ask: *where did this bar come from, and can it separate known-good from known-bad?* Score real accepted and rejected examples against your own rubric and see whether it can tell them apart.

**Born from:** Rounds spent iterating a score upward against criteria the project had invented for itself, in a domain where the actual bar was published and never consulted. The score improved while nothing about the real outcome did.

**Why this makes thinking better:** It makes the evaluation criteria a first-class object that can be wrong. Without it, a bad rubric produces confident numbers indefinitely — and a score climbing against a still-moving definition feels exactly like progress.

**Fires when:** any scoring, especially in an unfamiliar domain, and any time a criterion has no source recorded against it.

**Not this:** *"Always use the industry-standard rubric."* Sometimes there isn't one, and sometimes the standard rubric measures the wrong thing for our context. The rule is to *interrogate the bar*, not to outsource it.

**Retire when:** never.

### R006 — Ask whether this dimension applies before evaluating it

**Rule:** Before assessing a dimension, ask: *is this in play for this problem, and did we already establish that with high confidence?* If it's settled as N/A, note it in one line and move on — but check whether anything we learned should reopen it.

**Born from:** Rounds spent re-asking whether an analytics job needed Kubernetes, and whether a one-off script needed Prometheus, when both had been settled with high confidence in an earlier round. Each re-derivation reached the same conclusion, consumed the round, and produced no new information.

**Why this makes thinking better:** It reallocates attention from confirming known answers to attacking open questions. Breadth spent on irrelevant dimensions is depth stolen from relevant ones — and the round that skips four settled dimensions is the round with time to go deep on the one that matters.

**Fires when:** starting any assessment round, especially with a broad checklist-style prompt.

**Not this:** *"Don't evaluate infrastructure on analytics projects."* That bans a dimension by project type, and the day an analytics job needs to run in the cluster the rule is actively wrong. The rule is to check the *scope profile and its revisit triggers*, not to hardcode which dimensions matter for which kind of work.

**Retire when:** never.

### R007 — Read both ends of every contract

**Rule:** For every field that crosses a component boundary, ask: *what does the writer actually put in it, and what does the reader or validator actually assume about it?* Read both sides in the code — don't trust the field name.

**Born from:** A client set `position = serializeReaderAnchor(anchor)` — the whole anchor object as JSON — while the schema on the other side capped `position` at 2000 chars, sized on the reasoning "real CFIs are well under 200 chars; 2000 is generous headroom." That reasoning was correct *about a CFI*, and `position` wasn't a CFI. Two components, each internally consistent, never reconciled. It would have failed only on the books with the richest anchors: a silent, book-dependent failure that's miserable to diagnose live.

**Why this makes thinking better:** Each component reviewed alone looks correct, so no amount of per-component care finds this. The question forces a pairwise reconciliation that nothing else in a normal review does. **The field name is the trap** — it describes intent, not content, and everyone downstream reasons about the name.

**Fires when:** any field, message, or payload crosses a boundary between components, especially where one side validates and the other populates — **and (sharpened 2026-07-26) any document, map, or comment that asserts where a field's value comes from.** **Sharpened 2026-09-03: also any dataset a plan step says it will sample from** — read the writer before scheduling the reader. EtoBox PART 4 planned a second judgment set "from the events spool that holds the raw query"; the writer (`routes/search.js:5860`) stores a hash only, and the raw path is behind an off-by-default flag. A documentation row is a contract claim wearing prose. T28's data map said `readable_now` came from an oracle file; a correction round traced one call path to one sidecar and rewrote it to "euc1/euc2 membership test"; the field actually has three producers (`search.js:13718-13723`) including 201.4M Scribd records set `readable_now = true` unconditionally at `scribdPolicy.js:85`. This rule was available and did not fire, because the row looked like a storage-location question rather than a contract question. The question to ask before writing such a row is not *"which file does this come from?"* but ***"how many places assign this field, and have I read all of them?"*** — which is one `grep` of the field name across the serving path.

**Not this:** *"Always validate at boundaries"* or *"never store JSON in a text column."* Both ban a technique. The failure wasn't the technique, it was that two sides were never read together — a validated boundary with mismatched assumptions on either side fails exactly the same way.

**Retire when:** never.

### R008 — Size limits against the worst case, not the typical case

**Rule:** For any cap, limit, timeout, or buffer, ask: *what is the maximum this can legitimately be?* Construct the maximal case from the producer's own constraints and check it against the limit — don't reason from the typical case.

**Born from:** The same bug. A realistic anchor was 1676 chars and passed with 16% headroom, so the limit looked fine in every ordinary case. The maximal anchor, reconstructed from the producer's own per-field caps, was 4604 chars — 2604 over the limit. "Generous headroom" was measured against the common case, and the failure lived entirely in the tail.

**Sharpened 2026-07-26 — derive the UNIT, not just the quantity.** The fix for the above replaced the guessed 2000 with `sum(producer field caps) + headroom`, which was a real derivation and still wrong, because it counted **characters** while the wire carries their **encoding**. Measured against the real producer: a maximal anchor is 4637 chars of plain text but **8997** once the text fields are quote- or backslash-heavy, because `JSON.stringify` doubles each one — and **23237** with non-whitespace control characters, which expand to a six-character `\u` escape each and genuinely arrive, since the field is fed by OCR'd PDF text extraction. The derivation was right about the quantity and wrong about the unit, so it failed in the tail exactly like the guess it replaced. **So: after computing the maximal input, ask what transformation sits between it and the limit — encoding, escaping, compression, base64, serialization — and derive through that too.**

**Why this makes thinking better:** It converts a limit from a guess into a derivation. Constructing the maximal case is usually a few minutes of reading the producer's field caps, and it either confirms the limit or finds a real bug — never nothing. The unit question then catches the case where the derivation itself was measured in the wrong currency.

**Fires when:** any numeric bound is set: field lengths, batch sizes, timeouts, buffers, page sizes, retry counts. Especially when the value crosses a serialization boundary between where it's capped and where it's checked.

**Not this:** *"Always use generous limits"* or *"never cap anything"* or *"always multiply by 2 for JSON."* Unbounded is its own failure, inflating every limit hides the fact that nobody computed the real bound, and a fixed fudge factor is just a nicer-looking guess. The rule is to *derive* it, in the units the limit is actually enforced in.

**Retire when:** never.

### R009 — Ask what enforces the coupling you just claimed

**Rule:** When you write that two things stay in sync — "update X and this moves with it", "these must match", "mirrors the constant in Y" — ask: *what actually fails if they drift?* If the answer is "a reader notices the comment," the coupling does not exist yet.

**Born from:** The fix for R007/R008 replaced a guessed limit with one derived from the producer's per-field caps, and recorded the caps in the consumer as `ANCHOR_FIELD_CAPS` under the comment *"the cap is now DERIVED from those field caps rather than chosen, so the two files cannot drift apart again. Update readerAnchors.js and this moves with it."* The numbers were hand-copied across a package boundary. Nothing moved with anything: changing `cleanText(progress.cfi, 2000)` to `4000` in the producer left the consumer's `2000` untouched and silent. The comment described an invariant the code did not have — which is the same failure as R007 (two ends never reconciled) wearing the costume of its own fix. A test that imports the real producer and diffs the caps now fails with `cfi: producer caps at 4000, ANCHOR_FIELD_CAPS says 2000`, and was confirmed to fail by actually mutating the producer.

**Why this makes thinking better:** A comment asserting an invariant *feels* like establishing one, and it's the most comfortable place to stop — the reasoning is written down, so the work seems done. The question forces the distinction between documenting an intention and enforcing a constraint, and it usually turns out the enforcement is cheap: importing the other side and asserting, rather than describing. It also catches the specific trap of a fix inheriting the shape of the bug it fixed.

**Fires when:** any comment, doc, or constant asserts that two files, packages, services, schemas, or constants agree — and especially when the claim appears in the fix for a drift bug.

**Not this:** *"Never duplicate a constant"* or *"always share code across package boundaries."* Duplication is sometimes right — a shared package for two numbers can cost more than it saves, and some boundaries should not be crossed by an import at all. The rule is to make the drift **detectable**, whichever way you get there; a test that reads both sides is usually enough and needs no shared dependency.

**Retire when:** never.

### R010 — Ask what the number is a count OF

**Rule:** For every figure in a reference artifact, ask: *what population does this count, measured by what command?* Put the command next to the number. A number whose derivation is not stated cannot be checked, and will eventually be read as a different quantity than the one that was measured.

**Born from:** T28's data/metadata map recorded `all_books_md5.txt (~42.9M)` in a row labelled "catalogue-side masters". 42.9M was not the size of that file — it was `owned_union ∩ catalogue`, the readable intersection. The file holds 57,631,531 records. Both numbers were correct measurements; one was filed under the other's label, and stayed there through a dedicated correction round because the correction checked which *file* the row named and never asked what the *number* counted. Anyone computing book coverage from that row gets 100.4%; the truth is 74.7%. Separately, the same map's MariaDB figures were InnoDB `information_schema.table_rows` estimates — a count of an estimator's sample, measured at −4.24% / −5.40% / −3.03% against real `COUNT(*)` on three tables, and fluctuating by 10 rows between two runs minutes apart — presented in the same visual form as exact counts. The gate written to keep the map honest re-read the same estimator and reported "reproduces exactly," which proved the estimator was stable and nothing about whether the numbers were right.

**Why this makes thinking better:** it separates "is this number right?" from "is this number the thing the label says?" — two different failures that look identical on the page. Verifying a source's identity feels like verifying its content and is not. Attaching the derivation makes the distinction unavoidable, costs one column, and turns an unstated estimate into a declared limitation.

**Fires when:** writing or reviewing any figure in a doc, dashboard, map, or report that another decision will be made from — especially a figure used as a denominator, and especially where a nearby number was measured over a different population.

**Not this:** *"Never use estimates"* or *"always run COUNT(*)"*. Estimates are often the right call — `COUNT(*)` on a 153M-row table is minutes and usually not worth it. The failure was not the estimate; it was the estimate being visually indistinguishable from a count.

**Retire when:** never.

### R011 — Ask what removing the constraint actually buys, before calling it a defect

**Rule:** When a cap, filter, limit, or truncation is identified as clipping real data, ask: *what does the clipped slice actually cost?* Measure the with-and-without on the slice where the constraint bites hardest, before recording it as a defect. "It discards 15% of the input" describes the mechanism, not the harm.

**Born from:** `r2_ft_def_vec_v2` embeds FDA classification definitions under a 3,600-char cap that truncates 1,098 of 7,075 definitions (15.52%, longest 32,519 chars). This was logged as the "third instance of the truncation defect family", carried as an open blocker across three rounds, and a 32,000-char challenger `r2_ft_def_vec_v3` was fully embedded to fix it. A paired A/B — same 11,289 cases, same case-side vectors, same checkpoint, only the definition table varied — showed the challenger **loses**: 48.251% vs 48.906% top-1, and 58.343% vs 59.927% on the 821 cases whose true code is one of the truncated definitions, i.e. it loses by *more* on its own best slice. The tail of a long FDA definition is enumeration and boilerplate that pulls the vector toward a generic centroid. The cap was earning 0.655 points and nobody had checked; three rounds of "known technical debt" were guarding an improvement.

**Why this makes thinking better:** a constraint that visibly discards data produces a strong, cheap-feeling inference — data was lost, therefore quality was lost — and that inference is comfortable enough that the measurement never gets scheduled. It also travels: once written down as a "defect family", every new instance inherits the verdict without evidence. The question separates *what the constraint does* from *what it costs*, which is the same distinction R010 draws for numbers and R007 draws for contracts. It usually costs one A/B, and the answer is genuinely uncertain in advance — that uncertainty is the tell that it needed measuring.

**Fires when:** any limit, cap, truncation, sampling rule, filter, or exclusion is described as losing data — and especially when a replacement has already been built on the strength of that description, or when the item has survived more than one round as known debt.

**Not this:** *"Don't fix truncation"* or *"caps are fine, leave them alone."* Sometimes the cap is catastrophic and the fix is urgent — the same repo's 700-char case vectors genuinely cost 4.03 points, measured the same way. The rule is to make the cost **measured** rather than **assumed**, in whichever direction the measurement lands.

**Retire when:** never.

### R012 — Ask how long it will take, and what would make it faster, before starting it

**Rule:** Before kicking off anything that won't finish in seconds, ask two questions and answer both out loud: *how long will this take, and when does it finish in ET?* and *what are all the ways this could be made faster, and which is the smartest one here?* Time a small sample to get the estimate rather than guessing at it, and name the faster strategies you rejected along with why.

**Born from:** a standing instruction, after long-running work was repeatedly started with neither an estimate nor a look at the alternatives. Both failures are quiet. Without an ETA the person waiting cannot tell a four-minute job from a four-hour one, cannot decide whether to wait or go do something else, and cannot tell "slow" apart from "hung" — so the process gets killed and restarted on suspicion, or babysat for an hour that could have been spent elsewhere. Without the speed assessment, the obvious implementation gets run when a strategy that was already available — batching instead of row-by-row, partitioning across workers, pushing the filter down to the database, sampling first to validate, or an existing precomputed source — would have finished in a fraction of the time. The cost compounds, because a slow path usually gets run more than once.

**Why this makes thinking better:** it forces a measurement before a commitment, at the one moment when measuring is cheapest. Timing 1% of the work takes seconds and converts a guess into an estimate, and the act of estimating tends to surface the speed question by itself — realising a job will take six hours is what makes anyone look for the version that takes twenty minutes. It also makes the choice legible: naming the rejected strategies is what tells a reader the fast path was chosen deliberately rather than landed on by accident.

**Fires when:** anything long is about to run — a build, an install, a test suite, a migration, a backfill, a bulk API loop, a large query, a training run, a data download, a batch job, or a long agent task. Also fires mid-run, whenever reality diverges from the estimate.

**Not this:** *"Always parallelize"* or *"always optimize before running"* or *"never run anything slow."* Optimizing a job that runs once and takes four minutes is pure waste, and parallelism buys nothing when the bottleneck is a rate limit and can cause real harm when the bottleneck is a shared database. The rule is to *ask*, and the answer is often "the simple version is fine, it finishes at 4:15pm ET."

**Retire when:** never.

### R013 — Ask whether this step is the best version of itself, or just the first one that worked

**Rule:** At each separable step — not once for the whole solution — ask: *what are the real ways to do this specific thing, and is what I have the best of them, or the first one that occurred to me?* Score the candidates, pick one, say why. *"Already the best, and here's what I checked against"* is a complete answer; never having asked is not.

**Born from:** a standing instruction, after solutions that were deliberate at the architecture level and accidental everywhere below it. The comparison gets run once — three architectures scored, one defended, written up in a table that makes the work look rigorously decided — and then every routine, lookup, join, aggregation, query shape and intermediate data structure underneath it is whatever came out first. One considered choice sitting on twenty unconsidered ones. It is difficult to see from the outside, because the document shows a comparison and the reader has no reason to check its granularity; and it is expensive, because the aggregate of twenty mediocre steps is a mediocre solution regardless of how good the shape is.

**Why this makes thinking better:** it moves the comparison from a one-time architectural ritual to a habit applied at the resolution where most of the work actually lives. It costs little at each step — usually one sentence naming what was rejected — and it changes the default from *first workable implementation* to *best available implementation*. It also makes "we're already at the best" into a real, closing answer rather than an assumption, which stops later rounds rewriting settled code on suspicion.

**Fires when:** any separable piece of work is about to be written or reviewed, and especially when a comparison already exists at a higher level — because that's exactly what makes the question feel already answered.

**Not this:** *"Always compare every line"* or *"never use the first approach"*. A scored table for a two-line helper is waste, and the first approach is frequently correct — the point is to have asked, at a cost proportional to what the step carries. Reserve the real comparison effort for the steps doing the actual work.

**Retire when:** never.

---

### R089 — Before declaring a remote service down from one short-timeout probe

**Rule:** Before recording any remote service as "down", ask: *is the path cold (WAN warmup, NAT traversal, TLS accept latency), and did I re-probe with a real client before concluding?*

**Born from:** RARITAN-KVM round 2 (2026-10-31). A first round of `nc -z -G 4` probes over a cold Tailscale path scored two live Raritan HKC units as "443 closed". A second probe with curl (and a warmed direct path) returned HTTPS 200 on both. The false negative nearly entered the ledger as fleet state.

**Why this makes thinking better:** "Down" is a load-bearing state that drives recovery plans and remote-hands requests. A probe artifact promoted to a state sends people to power-cycle healthy boxes. The cost of one re-probe is seconds; the cost of a wrong "down" is a wasted site visit.

**Fires when:** any reachability declaration over a network you don't control the whole path of — especially VPN/overlay paths that warm up on demand.

**Not this:** *"Never trust probes."* Probes are the right instrument; a single short-timeout probe on a cold path is not a verdict.

**Retire when:** never. This generalizes to every networked fleet.

### R090 — Before crediting a capability to a device, check the per-SKU support list

**Rule:** Before buying, recommending, or planning around a device capability, ask: *does the vendor's changelog/datasheet name THIS model, or only the product family?*

**Born from:** RARITAN-KVM round 3 (2026-10-31). GL.iNet firmware v1.10 advertises a Camera feature for the Comet KVM family. The per-SKU list shows it ships on RM10, RM1PE, RM10RC, RM4PE, RM1V2 — **not on the base GL-RM1**. A plan recommending "buy a GL-RM1 for a full meeting node (mic + webcam)" would have shipped a node with no webcam, discovered only on unboxing.

**Why this makes thinking better:** Family-level marketing is the default visibility; SKU-level support lists are where the truth lives. One minute in the changelog beats a wrong purchase and a broken plan.

**Fires when:** any hardware purchase, recommendation, or plan that depends on a specific feature — especially firmware-gated features rolled out per model.

**Not this:** *"Never trust marketing pages."* Marketing is a fine first signal; it's not the verification step.

**Retire when:** never. Vendors will always launch features per-SKU.

## Miss Analyses

### Miss Analysis — an examiner that could not fail, unnoticed for months

**The mistake.** R4's evaluation surface `r4_se_conclusion_eval` holds 79,424 rows in which `gt_conclusion = 'SE'` for **100%** of them. It is a single-class label: a system that answers "SE" unconditionally scores 1.00 against it. The companion `holdout_r4_se_matrix` is named as a comparison matrix and has `n_fields_same` / `n_fields_similar` / `n_fields_different` **NULL in 100%** of its 79,424 rows; 64,202 of its `comparison_table` values are narrative text plus FDA boilerplate rather than field comparisons, and of the 15,222 that are genuinely tabular, only 41 of 121,109 elements carry any verdict key at all. Neither artifact can grade anything, and both had been treated as R4's examiner.

**Cost if it had shipped.** Any R4 accuracy figure computed against either surface would have been meaningless in a way that looks entirely normal on a dashboard — a high score, a real row count, a plausible name. Downstream, R6's narrative quality and the whole SE-conclusion layer would have been tuned against it.

**How it was found.** One query: `SELECT gt_conclusion, count(*) ... GROUP BY 1`. The class distribution, asked for directly, rather than the row count.

**Why the process missed it — category (2), a check that existed but never fired.** `R005 — Ask whether the measure of success is itself correct` covers this exactly: *"can it separate known-good from known-bad?"* It would have caught this on the first look at the table. It did not fire because the artifact carried the words `holdout` and `eval` in its name and a large row count, and both read as evidence that the measurement question had already been settled by whoever built it. The trigger needs sharpening: **R005 should fire hardest on an artifact that is *named* as ground truth**, because that naming is what suppresses the question.

**How to use the prompt so this never happens.** Before computing any score, run the label distribution of the ground truth and state it: *how many classes, and what is the size of the smallest one?* A single-class or near-degenerate examiner is disqualifying regardless of row count. Then require the rubric to demonstrate separation on matched good/bad inputs — in this case the fix was `r4_rta_selftest_fixture`, matched GOOD/BAD pairs per check flowing through the same logic as production, gated by `U_r4_rta_separates`, so the examiner can never again be trusted without having proved it can fail.

### Miss Analysis — "verified sound" on a check that tested the wrong property

**The mistake.** A round concluded that counting records as `file_size / 33` was "verified sound;
adopt", on the evidence that `size % 33 == 0` and the first line was 33 bytes, across four files.
`all_journals_md5_sorted.txt` satisfies both and still over-counts by **248**, because 162 of its
lines carry 2–6 pipe-joined md5s (`00258cf7…|9994548b…`) rather than one. The length histogram —
93,180,663 lines of 32 chars, then 102 of 65, 39 of 98, 18 of 131, 1 of 164, 2 of 197 — closes the
arithmetic exactly: 93,180,663 + 410 md5s = 93,181,073 = `size/33`, while `wc -l` = 93,180,825.

**Cost if it had shipped.** The journals denominator would have been permanently 248 high —
immaterial to the ratio, but the *method* would have been blessed and reused on files where the
contamination is larger. Worse: `comm` is line-based, so those 410 md5s can never match the
availability index and are invisible to every coverage number, with nothing to surface it.

**How it was found.** The collector emitted `records` (`size/33`) next to a `wc -l` that had been run
earlier for an unrelated reason, and the two disagreed. Not by design — by two measurements of
notionally the same quantity landing side by side.

**Why the process missed it.** **Reason 1 — a check existed, fired, and was answered shallowly.**
R003 did fire and a command was run. But `size % 33 == 0` tests **divisibility**, not
**uniformity**, and divisibility was accepted as evidence for uniformity. The falsifying command was
one line away and went unrun *because the first check passed*.

**How to use the prompt so this never happens.** After a check passes, ask: ***"what would this check
pass on that it shouldn't?"*** Here the answer is immediate — any file whose irregular lines happen
to sum to a multiple of 33 — and it names the second measurement needed.

**Rule written or sharpened:** none. This is **R010** ("what is the number a count OF?") applied to a
*unit* rather than a *label* — `size/33` counts md5s, `wc -l` counts lines, and they are different
questions. R010 already covers it; a second rule would be debt. The durable fix went into the
artifact rather than the rulebook: the divergence between the two counts is now an asserted check.

---

## Adding A Rule

1. Name the mistake or gap concretely — what happened, and what it cost.
2. Write the rule as a **question to ask** or a **check to run**, never a prohibition.
3. Run the three tests. If it fails one, find the question underneath it.
4. Write the `Not this` field — the handicapping version you avoided. If you can't articulate one, you may have written the handicapping version.
5. Set `Fires when` narrowly enough that it doesn't shout on every ticket.
6. Set `Retire when` honestly.
7. Check whether an existing rule should be sharpened instead of a new one added.

Then mention it in the round output so it's visible, not just filed.

### R014 — Ask what physical order the sampler walked
**The question:** Before trusting any sample, ask: did the sampler draw uniformly over the population, or contiguously over storage order? Look for the tell — repeated identical values, shared prefixes, same-series neighbors.
**Born from:** CATEGORIZATION R1 (2026-08-01). A DuckDB `USING SAMPLE` text-layer probe returned a contiguous md5 block: 8 "different" books with byte-identical extracted-text sizes (one series). The rate was nearly reported as population truth.
**Not this:** "Never use USING SAMPLE" — bans a tool; the question catches the failure in every sampler (SQL TABLESAMPLE, head -n, first-page API results) including ones the ban wouldn't cover.

### R015 — Ask whether someone outside this system already answered this about this record
**The question:** Before designing a model, a heuristic, or a pipeline to *infer* a fact, ask whether an external authority already asserts that fact for this specific record — and whether we can join to it. Registries, catalogues, standards bodies, government filings, upstream providers, and dumps already on our own disk all count.
**Born from:** CATEGORIZATION R2 (2026-08-01). We planned a GPU-scale classification sweep (~$800–1,600) to infer subjects for books that professional cataloguers had already classified by hand — with 50.1M of those subject records sitting parsed and unused on our own disk, reachable through a 65.5M-row identifier map. The measured reach was 17.6× the current coverage at zero cost. The research also showed the largest digital library in the world does exactly this and does not classify at all.
**Not this:** "Always prefer authority data over models." That handicaps every problem where no authority exists — 41% of this very corpus has no catalogue record and *must* be classified. The question is right in both situations; the prohibition is right in only one.

### R016 — Ask what confirmed the cause, before planning around it
**The question:** When you name a root cause, ask: did I *observe* this cause, or infer it from the symptom? If inferred, what is the one command that would confirm it — and has it run? A cause that enters the plan unconfirmed sends the next round to fix the wrong thing.
**Born from:** CATEGORIZATION R3 (2026-08-01). Round 2 concluded that rclone and the backend addressed different E2 accounts, and carried "credential mismatch" forward as a finding. Comparing the key prefixes took one command and showed they were byte-identical. The real cause was a lying extension field — a failure mode already written down in this project's own notes. A round of credential plumbing was nearly spent on a cause that never existed.
**Not this:** "Never state a cause without proof" — that suppresses useful hypotheses, which are how you find the confirming command in the first place. Hypothesise freely; the question is whether the hypothesis got *labelled* as unconfirmed and *tested* before anything was planned on top of it.

### R017 — Before claiming a percentage about content, run the count
**The question:** Before stating "~X% of entries meet criterion Y," ask: have I actually counted, or am I estimating from impression? If estimating, what is the one-line command that settles it?
**Born from:** EXPLOITS R2 (2026-08-02). The understanding doc claimed "~50% of entries meet the full 6-section depth standard." A `grep -c` on the live file returned 16% for execution detail and 25% for defense sections — 3x lower than claimed. Downstream effort estimates for the deepening pass were based on the wrong baseline.
**Fires when:** Any document, report, or plan states a percentage about its own content without a citation to a measurement.
**Retire when:** All percentage claims in understanding docs are routinely accompanied by the command that produced them.
**Not this:** "Always measure everything before writing" — that handicaps early-stage exploration where rough estimates are appropriate. The rule is: *label* estimates as estimates, and replace them with measurements before they become load-bearing for effort planning.

### R018 — Ask what a capability claim actually promises to an audience that can judge it
**The question:** Before stating a capability to an audience that can evaluate it — a domain expert, a skeptical buyer, a reviewer — ask: what does this claim promise, what evidence actually supports it, and could someone in the room falsify it? Calibrate the claim to what you can defend, not to what sounds impressive.
**Born from:** EK take-home R2 (2026-08-10). The plan carried the aspiration of "expert-equivalent confidence" for an AI compliance-search tool, pitched to a Chief Compliance Officer — the one audience most primed to distrust it, and correctly, since the research this session showed even best-in-class legal AI (Harvey, CoCounsel, Lexis+, Westlaw) still hallucinates. An overclaim to an expert audience doesn't just fail to impress; it destroys credibility for the rest of the pitch. The fix was to reframe to *expert-augmenting + defensible* (faster, cited, and abstains when unsure) — a claim the evidence supports and the CCO would recognize as honest.
**Why this makes thinking better:** it separates "what would sound strong" from "what I can defend in front of someone who knows," which is the exact gap that turns a confident pitch into a liability. It also tends to produce a *better* claim, because the defensible version (augmentation + abstention) is the one a knowledgeable audience actually wants to hear.
**Fires when:** any capability, accuracy, or performance claim is made to an audience that includes domain experts, skeptical decision-makers, or reviewers — pitches, proposals, README performance claims, demo scripts.
**Not this:** "Never claim AI matches human experts" or "always undersell." Sometimes the strong claim is true and defensible, and underselling loses a deal you should have won. The rule is to *check what the evidence supports and whether it's falsifiable in the room* — not to cap ambition.
**Retire when:** never.

### R019 — Ask for the authoritative source behind an extracted task
**The question:** When the task you're given looks like an *extract* — a pasted prompt, a ticket, a forwarded snippet, a summarized ask — ask: what was the original, full communication this came from, and does it exist somewhere I can read? Extracts routinely drop constraints (deadlines, audience, grading criteria, setting, follow-on stages) that the source stated plainly. Request the source, or name the specific missing facts and where to get them, before inferring them across multiple rounds.
**Born from:** EK take-home R3 (2026-08-10). We spent R1–R2 inferring the presentation length, the exact audience, the slide cap, the grading dimensions, the in-person setting, and the existence of a second scenario-interview round — carrying them as "unknowns." The recruiter email that stated all of them unambiguously existed the entire time; only the extracted *prompt* had been shared. Once the email appeared, six unknowns closed at once and confidence in the bar jumped. Rounds of inference substituted for one request.
**Why this makes thinking better:** it distinguishes "genuinely unknowable" from "written down in a document I haven't asked for," which is the difference between a real research gap and a self-inflicted one. It front-loads the cheapest possible gap-closer — reading the source — instead of paying for it in repeated inference.
**Fires when:** the working material is a snippet, paste, ticket, or summary of a larger human communication (email thread, spec, brief, meeting) that the stakeholder plausibly still has.
**Not this:** "Always demand full documentation before starting." That stalls work that can proceed on reasonable assumptions, and sometimes the source genuinely is all there is. The rule adds a *question* — is there a fuller source, and is it worth asking for? — not a precondition that blocks progress.
**Retire when:** never.

### R020 — Ask a datum's classification and whether it may leave the perimeter, before it reaches a model, store, or third party
**The question:** For any data that will be embedded, indexed, sent to an LLM, or held in a vector/search store — what is its sensitivity classification, and is it permitted to leave our perimeter at that classification? If the answer isn't known, that's a design input to find, not a default to assume. Then ask the follow-ons the classification implies: does it need redaction before a third-party model sees it; does the *store* (not just the model) need to stay in-perimeter (embeddings are invertible); does the placement (SaaS / VPC / air-gapped) follow the sensitivity tier; and is the access check reading the *effective* permission at query time, not a looser copy made at ingest?
**Born from:** EK take-home R4 (2026-08-10). The plan had the perimeter basics (entitlement filter + VPC) but under-specified the governance layer that is the documented standard for regulated-data RAG: PII/MNPI redaction before the model (research showed 68% of naive RAG setups leaked sensitive data by sending unredacted chunks), a sensitivity→placement routing abstraction, ABAC + information barriers, vector-store residency (vec2text inversion), and verifiable erasure. The user had to point at "can't send everything everywhere" for the gap to surface. For a regulated firm, leaking privileged/MNPI material to an outside model is a reportable event, not a bug — so this is problem-quality, not an operational add-on.
**Why this makes thinking better:** it forces the data-egress question at design time, when it's a config/architecture choice, instead of after a leak, when it's an incident. It also converts a vague "we'll handle security" into concrete, checkable gates (redaction, routing, ABAC, in-perimeter vectors, erasure) that a skeptical CISO or regulator can be walked through.
**Fires when:** any system embeds, indexes, retrieves, or sends data to a model/store/API — especially with regulated, privileged, PII, or multi-tenant data, or when "on-prem vs cloud" is on the table.
**Not this:** "Always run everything on-prem" or "always redact everything." That over-builds for public/low-sensitivity data and throws away the best models for no gain. The rule adds the *classification question* so placement and safeguards match the tier — not a blanket lock-down that treats a public FAQ like a privileged M&A memo.
**Retire when:** never.

### R021 — When the deliverable is an artifact, apply the "runs on the reviewer's laptop" check to the artifact, not its generator
**The question:** Is what we ship a *program* the reviewer runs, or an *artifact* (a file, document, deck, dataset, report) they open? If it's an artifact, the portability check is about the artifact — does it open correctly on their machine, are fonts/assets embedded, is it a standard format — not about the script that produced it. Absolute paths, ephemeral venvs, and machine-specific config in the *generator* are low-stakes internal-reproducibility nits, not grading risks, when the generator is never handed over.
**Born from:** EK take-home R5 (2026-08-10, execution-plan phase). A generic "reviewer's laptop" checklist flagged two hardcoded absolute paths and a `/tmp` venv in `build_deck.py` as reproducibility deductions. But the deliverable is the `.pptx` (opened in PowerPoint, fonts embedded, self-contained) — the reviewer never runs `build_deck.py`. Scoring the generator's portability as if it were the deliverable would have docked points for a non-risk and distracted from the real open item (a content fold).
**Why this makes thinking better:** it forces the "what actually gets handed over?" question before applying a portability rubric, so effort lands on the thing the reviewer touches. It prevents both misses — over-penalizing a throwaway generator, and under-checking an artifact that *isn't* self-contained (a deck with linked-not-embedded fonts, a notebook that needs absent data).
**Fires when:** the deliverable is a produced artifact (document, slide deck, PDF, dataset, model file, report) rather than a service or CLI the reviewer executes.
**Not this:** "Generator code portability never matters." Sometimes the generator *is* part of the deliverable (a reproducible-build requirement, a pipeline they'll re-run), and then it matters fully. The rule adds the *"which is the deliverable?"* question — it doesn't license sloppy generators everywhere.
**Retire when:** never.

### R023 — When multiple implementations of one calculation disagree, diff them against the system of record with executable code before adjudicating
**The question:** When two or more implementations of the same rule disagree, ask: *which one is the system of record, and have I diffed every other against it by running code — not by reading?* Stand the authoritative one up as an oracle, drive real inputs through it, and compare. Only then label anything a bug.
**Born from:** ShieldPay take-home R1–R3 (2026-08-16). A settlement fee was computed in a SQL proc (the ledger = system of record), a C# preview, and a JS estimate. It would have been easy to adjudicate the disagreements by reading the three snippets. Instead we replicated all three in throwaway code and diffed vs the proc, then **booted the real SQL Server and confirmed the proc matched the replication on all 12 cases to the penny** — which both validated the discrepancy table against the actual engine (catching any SQL-specific decimal/ROUND behaviour reading would miss) and proved the oracle boots on this machine. Reading alone would have produced a plausible, unverified table.
**Why this makes thinking better:** it converts "which is the bug?" from an argument into a measurement, and it surfaces the engine-specific quirks (decimal precision, rounding, implicit coercion, null handling) that only appear when the authoritative system actually runs. It also front-loads the buildability proof of the oracle everything else depends on.
**Fires when:** any task where the same logic exists in more than one place and they may diverge — refactors, ports, cross-language reimplementations, a spec vs its implementation, a cache vs its source.
**Not this:** *"Never trust code reading"* or *"always stand up every dependency."* Reading is often enough, and standing up a heavy system for a trivial diff is waste. The rule adds the question — *is one of these authoritative, and can I run it to settle the diff?* — not a mandate to boot everything.
**Retire when:** never.

### R022 — Before calling a backgrounded command hung, check the environment's cold-start latency
**The question:** When a command produces no output and gets backgrounded at the timeout, is the *process* stuck, or is the *shell/environment* just slow to start? Check the observed cold-start cost (a trivial `echo`/`ls` round-trip) before killing, retrying, or theorizing a hang. A slow startup inflates every command's wall-clock without anything being wrong.
**Born from:** EK take-home R5 (2026-08-10). A simple `ls`+`grep`+venv-import compound command backgrounded at 30s with zero output and looked hung. It wasn't — the shell cold-start alone was ~14s (a bare `kill; ls` took 14.8s; the same commands ran in ~5s once warm). Nearly wasted effort debugging a "hang" that was just startup latency; the fix was to raise `block_until_ms` and split the command, not to kill the process.
**Why this makes thinking better:** it separates "the work is stuck" from "the harness is slow," which are diagnosed and fixed completely differently — the first needs a smaller/parallel approach or a real timeout, the second just needs a longer wait and warm-shell reuse. Mis-diagnosing the second as the first burns rounds.
**Fires when:** a command yields no output and is backgrounded/slow, especially the first command in a session or after idle, or in sandboxed/remote/container shells with heavy startup.
**Not this:** "Always wait longer before killing." Some commands genuinely hang and should be killed fast. The rule adds the *cheap latency probe* so you know which case you're in — not a blanket "be patient."
**Retire when:** never.

### R025 — When a spike needs a long-lived process, start-exercise-teardown it inside one tool call, and confirm "up" before asserting "down"
**The question:** Does this verification depend on a process that must stay alive across steps — a server, daemon, tunnel, watcher? If so, am I starting it, exercising it, and killing it **within a single shell invocation**, and am I distinguishing "the process isn't up yet / never started" from "the process answered"? A background child launched in one call can be reaped before the next call, and a probe that returns nothing (HTTP 000, connection refused) usually means *not started*, not *feature broken*.
**Born from:** ShieldPay take-home R4 (2026-08-16). Standing up the legacy C# preview API to capture a live divergence, I launched it with `&` in one Shell call and curled it in the next — every request returned HTTP 000 because the backgrounded process was gone. Then I reached for `setsid` (doesn't exist on macOS), which silently failed so the app never bound at all, and the curls *still* showed 000. Two rounds of "the API is broken" were actually "the API was never running." The fix was one call that launches, polls `%{http_code}` until it's non-000, runs the assertions, and kills the pid — which immediately produced the real result (9.80 vs 15.00, etc.).
**Why this makes thinking better:** it separates harness/lifecycle failures from real defects, which are diagnosed completely differently — a 000/refused is a "did it start?" question, a 500/wrong-number is a "is it correct?" question. Collapsing the two sends you debugging the wrong layer. Bundling start+exercise+teardown also guarantees the process is alive for the whole test and cleaned up after.
**Fires when:** a spike or test needs a server/daemon/background process held open across actions, especially in a stateful shell where children may not persist between calls, or on a platform whose process tools differ (macOS lacks `setsid`).
**Not this:** "Always run servers in the foreground" or "never background processes." Long-running services must background; the rule adds the *lifecycle-in-one-call + confirm-up-before-down* check, not a ban on backgrounding.
**Retire when:** never.

### R024 — When the best external source is production-scale, separate its *model* from its *machinery* before deciding adopt-or-reject
**The question:** When the strongest write-up you find solves this at far larger scale than yours, ask two questions, not one: is the *machinery* (services, pipelines, dashboards, infra) right for our scale? — usually no — and is the *data model / vocabulary / field list / classification* right for us? — usually yes, and fully adoptable regardless of scale. Reject the machinery to our scale; adopt the model wholesale. Don't throw out the transferable part because the operational part is over-scale.
**Born from:** ShieldPay take-home R3 (2026-08-16). Deliverable 4 asks only to *describe* how to prove new-vs-old fee parity ("a list of fields and a few sentences — please don't build it"). The best source found (a production "shadow mode for pricing systems" postmortem) described a full async shadow *service*: goroutine-per-request, comparison log, divergence pipeline, feature-flag kill switch, 52M requests. The naive read is "too big, reject." But its *comparison-record field list* (correlation id, canonicalised facts hash, active/candidate result summaries, fired-rules, snapshot versions, divergence {kind, fields, severity}) and its *four-way divergence classification* (equal / functionally-equal-different-rules / expected / unexpected) are exactly what deliverable 4 asks us to enumerate — adoptable verbatim as prose, zero machinery. Rejecting the whole source would have discarded the single most useful artifact for the highest-signal deliverable.
**Why this makes thinking better:** it stops "their scale ≠ our scale" from becoming a reason to ignore genuinely transferable design. Field lists, taxonomies, state models, and vocabularies port across scale even when the implementation doesn't — separating the two lets you take the free leverage and leave the cost.
**Fires when:** research surfaces a big-company/production write-up for a problem you're solving at small scale or as a design-only deliverable — migrations, parity/shadow testing, data models, catalogs.
**Not this:** "Always adopt the model from big-company sources" or "always reject over-scale solutions." Sometimes the model is also over-scale (a schema built for multi-tenant federation on a single-tenant job), and sometimes the machinery *is* the transferable part. The rule adds the *split-then-judge-each-half* question, not a blanket verdict.
**Retire when:** never.

### R096 — Design the brief's stated focal point first, to code-from depth
**The question:** When a brief, ticket, or RFP states its own evaluation weighting or names a focal point ("design the schema deliberately; it's a focal point of the evaluation"), ask: have I specified *that* item to code-from depth before elaborating lower-weighted ones? Rank the plan's depth against the grader's stated weighting, not against what's easiest or most familiar to write.
**Born from:** interface.ai CUA take-home, round 1 (2026-08-16). The brief said outright that the artifact schema is *the* focal point and listed System Design first in its weighting. The round-0 understanding described the schema at a high level and moved on, while spending real wordcount on git flow, hiring-manager message scripts, and dockerize-or-not — all lower-weighted. The single highest-graded deliverable was the least-specified thing in the plan.
**Why this makes thinking better:** graders publish their weighting precisely so you'll spend effort where they'll look; a plan whose depth profile inverts the grader's weighting profile loses points it never had to. It's a sharper, externally-anchored version of "effort proportional to stakes" — the stakes are *stated*, so there's no excuse for guessing them.
**Fires when:** the deliverable is graded/reviewed and the brief names a focal point or publishes evaluation criteria/weighting — assessments, RFPs, design reviews, grant applications.
**Not this:** "Always build the schema first" or "always follow the rubric literally." Sometimes the rubric is wrong (see R005) or a lower-weighted item is a hard dependency of the top one and must come first. The rule adds the *depth-vs-stated-weighting* check; it doesn't hardcode an order or outsource judgement to the rubric.
**Retire when:** never.

### R066 — When comparing mechanisms, quantify cost and latency per unit of work, not just capability
**The question:** For each candidate mechanism, ask: what does it cost and how long does it take *per step and per run*, and how does that scale with invocation count? When two mechanisms are both *capable*, the deciding factor is usually the economic curve — cost/latency per unit of work over the expected volume — not a feature checklist. Put a real number (or a labelled estimate from a verified unit price) against each option before choosing.
**Born from:** interface.ai CUA take-home, round 2 (2026-08-16). R1 researched the *capabilities* of perception mechanisms (a11y tree vs screenshot+coords) and picked a11y-first correctly — but on qualitative grounds. The user had to ask twice ("let me know the costs… check all the benchmarks") before the economic case got quantified. Once it was, the argument became decisive: discovery costs <$1 once per capability, replay costs $0 model tokens, while a screenshot-stability-loop pays linear model cost + 1.5–3s/step latency on every production run forever. The right decision was already made; it just wasn't *defensible* until the numbers existed.
**Why this makes thinking better:** it converts "X is cleaner/better" into "X costs N and scales as f(volume)," which is the form a FinOps reviewer, a skeptical buyer, or a scale-conscious architect can actually check — and it frequently flips or confirms a choice that capability comparison alone leaves ambiguous. It also catches the opposite error: paying for a premium mechanism where volume is tiny and cost is irrelevant.
**Fires when:** the plan compares two or more mechanisms/tools/models/architectures that could each do the job — perception strategies, model tiers, storage engines, sync vs queued, build vs buy — especially when one runs repeatedly at volume.
**Not this:** "Always pick the cheapest option." Sometimes the expensive mechanism is the only one that works (vision on canvas/desktop surfaces with no DOM), or latency doesn't matter for a one-off. The rule adds the *cost/latency-per-unit* question so it sits alongside capability — it doesn't cap capability or mandate the cheap path.
**Retire when:** never.

### R067 — Exercise every variant a component claims to support before calling it Verified; a recorder must fail loud, not drop
**The question:** When a component enumerates a set it claims to handle (op types, file formats, error classes, tenants, surfaces), have I run *each member of that set* end-to-end before marking it Verified — or only the common one or two? And separately: where code performs an action and then records or persists that success, does it **fail loudly** if the recording step fails, rather than swallowing it in a broad `except` and emitting an incomplete result?
**Born from:** interface.ai CUA take-home, round 4 (2026-08-16). The artifact `Step.op` was declared `fill|click|navigate|select` in the understanding doc and marked "Verified," but the spike's pydantic model only allowed `fill|click`, and all prior spikes exercised only those two. The first multi-field flow made the LLM emit a `select`; `act()` executed it (the page advanced, so per-step success read 6/6 and the task "succeeded"), but building the `Step` raised a validation error that a broad `try/except` swallowed — so the emitted artifact was silently **missing the select step** and would have failed on replay with "All fields required." A green discovery run produced a broken capability. Two misses in one: a Verified-claim resting on the happy op-subset, and a recorder that lost a real action silently.
**Why this makes thinking better:** it separates "the common path works" from "every path it advertises works," which is the exact gap that ships a capability that dies on its first uncommon input. And it forces the fail-loud question at the point where silent data loss is most expensive — a recorder/serializer that drops on error looks successful and is discovered only downstream. A cheap structural guard (assert every acted-and-ok step produces a recorded step; better, self-replay the emitted artifact once before declaring success) catches the whole class at record time.
**Fires when:** a component advertises a set of variants (an enum of operations, formats, error classes, tenants, adapters) and only some are exercised; or when code does work and then records/persists it and the recording path can fail (serializers, artifact emitters, event loggers, checkpoint writers) — especially behind a broad `except`.
**Not this:** "Always exhaustively test every enum value." That over-tests trivial enums where the variants are structurally identical, and wastes effort. The rule adds two questions — *does the Verified claim rest only on the common path?* and *can a recorded success be silently lost?* — not a mandate to combinatorially test everything.
**Retire when:** never.

### R068 — When a deliverable enumerates its required artifacts, verify each named one is produced — not just the primary
**The question:** When the brief/ticket lists the outputs it expects ("a README, a report, and logs from both a discovery run *and a replay run*", "an artifact plus evidence of X and Y"), have I checked that **every** named artifact actually exists in the deliverable — or only the headline one? List the required artifacts as a checklist and tick each against the real output directory, `ls` in hand.
**Born from:** interface.ai CUA take-home, round 7 (2026-08-16). §6 asked for "logs from both a discovery run **and a replay run**." The system produced discovery artifacts, transcripts, run-summaries and screenshots — and `/evidence/` looked full — so the requirement read as satisfied. An `ls evidence/` + `rg 'def write' evidence/writer.py` this round showed the writer only had `write_discovery`; replay printed to stdout and persisted **nothing**. A literal reviewer would look for the replay log and not find it. The gap hid behind a directory that was visibly non-empty.
**Why this makes thinking better:** a partially-populated output directory reads as "done" precisely because it isn't empty — the eye confirms presence, not completeness. Turning the requirement's own noun list into a checklist and running `ls` against it converts "evidence exists" into "each named piece of evidence exists," which is the difference between covering a requirement and appearing to. It's the output-side twin of reading both ends of a contract.
**Fires when:** a requirement enumerates multiple concrete outputs/artifacts/logs/files with "and", "both", "plus", or a bulleted deliverables list — reports, evidence bundles, export sets, fixture data, example runs.
**Not this:** "Always produce every possible log." That manufactures artifacts nobody asked for. The rule adds one check — *did I produce each artifact the ask named?* — against the enumerated list only, not an invitation to gold-plate the outputs.
**Retire when:** never.

### R029 — When prior attempts failed, separate the model they *ran* from the model being *proposed* before inheriting the verdict
**The question:** When a graveyard of failed prior attempts is used as evidence that a space is unviable, ask: *what specific model did each one actually run, and is the cause of death intrinsic to the problem — or to their chosen model?* A failed incumbent proves its own model failed in its own context; it does not automatically condemn a differently-shaped attempt. Attribute the death to a mechanism, then check whether the proposed approach shares that mechanism.
**Born from:** african-fashion iterate round 1 (2026-08-21). "African fashion aggregation is a graveyard (Afrikrea/ANKA bankruptcy, Industrie Africa, Zuvaa)" read as "this can't work." Pulling the actual autopsies showed every dead company ran a *heavy merchant-of-record / cross-border operator* model — ANKA built its own fintech + shipping and died on a thin-margin-vs-$40–60M-valuation mismatch; Industrie Africa died on cross-border logistics + 80%-US concentration + tariffs. None ran the light, connect-existing-rails model being proposed, and the killers (owning payments/logistics, FX, MoR) are avoidable by a differently-shaped attempt — a fact invisible until each death was attributed to a mechanism rather than to "the space."
**Why this makes thinking better:** it stops "others failed here" from becoming a thought-terminating verdict, and it converts a vague graveyard into a precise list of failure mechanisms you can design around (or confirm you can't). It also guards the opposite error — if the proposed model *does* share the fatal mechanism, that's now provable rather than hand-waved.
**Fires when:** prior failures, shutdowns, or postmortems are cited as evidence for or against viability — competitive teardowns, "this has been tried," market-entry decisions.
**Not this:** "Ignore what failed before / survivorship works in reverse." That discards the single highest-signal evidence there is. The rule adds the *attribute-then-compare* question; "they died from a mechanism our model also has, so we'd die too" is a fully passing, valuable answer.
**Retire when:** never.

### R030 — When a paywall/login blocks a referenced artifact, exhaust programmatic access before reporting "can't see it"
**The question:** Before telling the user "I couldn't view X because it's behind a login/paywall," ask: *have I actually tried the programmatic paths a principal engineer would?* — the raw HTML, the CDP/DOM route (remove the overlay, read the media `src`, screenshot underneath), the API/oEmbed endpoint, a cache, or a logged-in browser session that already exists. A rendered login modal is usually an overlay on top of fully-loaded content, not a hard gate.
**Born from:** african-fashion iterate round 2 (2026-08-21). The user shared an Instagram post as a key product reference; the first attempt (`WebFetch`) returned only Instagram's login chrome, and I reported "I can't see the images." One round later, using the browser MCP + a two-line CDP `Runtime.evaluate` to remove the signup `div[role=dialog]` and read the carousel `img` srcs, the actual images were fully visible and directly changed a design decision (generic AI model → per-brand art-direction). The content was one command away the whole time.
**Why this makes thinking better:** it converts "blocked" from a conclusion into a checklist, and blockers are where principal-engineer unblocking earns its keep. It also keeps the honesty intact — if every programmatic path genuinely fails, "I can't access it, here's what I tried" is now *earned*, not a first reflex.
**Fires when:** a fetch returns a login/paywall/consent wall, a 403, an anti-bot page, or "content requires sign-in" — for any artifact the task actually depends on.
**Not this:** "Always scrape around logins." That would push toward bypassing real auth on things we have no right to see, and toward brittle hacks where a simple ask would do. The rule adds the *did-I-try-the-legitimate-programmatic-paths* question for **public** content the user themselves pointed at; it does not sanction defeating authentication on private/paywalled data — when the wall is real, stop and say so.
**Retire when:** never.

### R031 — When copying a competitor's demand-driving feature, separate the demand mechanism from the balance-sheet mechanism underneath it
**The question:** When a competitor's feature is cited as something to replicate because it drives traffic/demand ("people spend hours browsing their discounts", "everyone goes there for the outlet"), ask: *what is the demand hook, and what is the capital/operational mechanism that produces it — and can I reproduce the hook without inheriting the mechanism?* A feature that pulls customers is often powered by a cost structure (owned inventory, held funds, a fulfilment fleet) that is exactly the thing a lean model must avoid. Reproduce the hook, refuse the balance sheet.
**Born from:** african-fashion iterate round 3 (2026-08-21). The founder's sharp observation — customers browse Farfetch/Yoox for the discounts/last-collection — was correct and worth acting on. But the naive read is "so we should have an outlet too," and Yoox's outlet is powered by *holding end-of-season inventory* — the precise capital trap (owning the middle) that killed the graveyard and nearly killed Farfetch. Separating the two gave the right design: a curated "deals / last-drop" *discovery surface* populated by brands' **own** markdowns and **brand-fulfilled**, capturing the demand hook with zero units held.
**Why this makes thinking better:** it stops "their feature works, copy it" from silently importing their cost structure, which is how a lean plan quietly becomes the heavy plan it was built to avoid. It also sharpens the feature — once you name the hook precisely (browsable, curated markdowns) you can often produce it *better and cheaper* than the incumbent whose version is chained to inventory.
**Fires when:** a competitor's feature/section/UX is proposed for replication on demand-generation grounds — outlets, discounts, fast delivery, huge selection, free returns, instant payout — especially when the incumbent is capital-heavy and we are trying to be light.
**Not this:** "Don't copy competitors' features." That discards proven demand signal — the feature works *because* customers respond to it. The rule adds the *separate-hook-from-mechanism* question; sometimes the honest answer is "the mechanism IS the feature and we can't have one without the other," and that's a valuable finding too (it tells you the moat is capital and you should pick a different fight).
**Retire when:** never.

### R032 — When a past failure looks "obviously fixable now," classify *why they didn't fix it* — couldn't / wouldn't / can't — because only "can't" is the trap
**The question:** Before concluding "the dead companies failed at X, but X is easy now, so we'll just do X," ask of each fix: *why didn't they do it themselves?* Sort every fix into three buckets — **Couldn't** (the tool/rail/technique didn't exist self-serve when they made the bet — check founding/launch dates), **Wouldn't** (they deliberately chose a different, harder scope — cross-border, a growth acquisition — that we can decline), or **Can't** (structural to the problem, no tool fixes it — leakage, cold-start liquidity, unit economics). Buckets 1–2 are the opportunity; **only Bucket 3 is the trap, and the idea is only good if the model is explicitly shaped to survive every Bucket-3 item.** If a fix you're relying on lands in Bucket 3 with no survival mechanism, you're walking into the graveyard.
**Born from:** african-fashion iterate round 4 (2026-08-21). The founder asked the exact right question — "if the fix is obvious, why didn't they do it, so we don't fall for a bad idea?" Dating the rails answered it: owned-payments and cheap AI imagery were **Couldn't** (Flutterwave founded 2016 with no marketplace-payout API when ANKA built its own; Photoroom's gen-AI API arrived 2024 — after every dead company's catalog decisions), cross-border/FX was **Wouldn't** (their diaspora thesis, which we decline via local-first), and leakage + cold-start + thin-margin-if-paid-CAC were **Can't** — the real trap, survivable only because the model is specifically built for it (net-new-demand fee, organic demand, lean team). Without the sort, "it's fixable now" was an unearned confidence; with it, the opportunity is bounded and the one thing to watch (paid-CAC dependence re-importing ANKA's death) is named.
**Why this makes thinking better:** it turns "this is obviously fixable" — the sentence that precedes most doomed me-too ventures — into a dated, bucketed, checkable claim, and it forces you to name the structural risks you must survive rather than assuming the graveyard was just incompetent. It also protects genuine opportunities: many real openings exist *precisely because* the enabling tech only just arrived (Bucket 1), and this rule lets you claim that with evidence instead of hand-waving.
**Fires when:** you're entering a space with prior failures and leaning on "but now we can just do X"; evaluating whether newly-available tech (an API, a model, a rail) actually unlocks a previously-failed idea; or steelmanning a "this has been tried and it's a graveyard" objection.
**Not this:** "If others failed, assume the space is cursed and stay out." That's the survivorship error R029 already guards against, and it discards Bucket-1/2 opportunities that are real. The rule adds the *why-didn't-they* classification; it neither mandates entry nor bans it — it makes the go/no-go rest on whether Bucket-3 items are survivable, which is the thing that actually decides it.
**Retire when:** never.

### R033 — Novelty is a gate that runs FIRST and re-runs on every concept change, answered by a *disconfirming* search
**The question:** Before spending any economics/TAM/scoring/critique/deepening effort on a concept — and again *every time the concept changes* (a flip, pivot, re-scope, or new beachhead) — have I run the **disconfirming** search *"who already sells exactly this (output × location × mechanism), and does the host already provide it free?"* rather than the **confirming** search *"what's the TAM / why is this valuable?"* Novelty is the first gate, not the last polish; **a concept that changed since its last audit has not been audited.**
**Born from:** vending take-home, R6 and again R12 (2026-08-30) — two chosen "winners" toppled for the *identical* reason. §13.1 ran a real novelty audit, but on the *R5* idea catalog. When R8 flipped the pick to "Nightingale" (hospital family/caregiver comfort machine), the new concept never went back through that hard gate: its R8 novelty pass asked the soft question ("is the *framing* novel?") and every search was confirming (HCAHPS, payback, TAM). Only when the user forced a direct *"does this already exist?"* search in R12 did it surface that Canteen, Aramark, Sodexo, Lori's "GO Market" (autonomous 24/7 hospital retail), UPMC "Health-To-Go" (a free comfort/personal-care machine at the ED), and the 2014 Johns Hopkins lactation machine all already serve the exact job. A full round of economics + TAM + a 20-critique hardening pass was built on a concept a two-word search would have killed at the start.
**Why this makes thinking better:** it puts the cheapest, most decisive check first, and — critically — makes it **re-fire on change**, which is the exact gap that let a late-round flip smuggle an un-audited concept past a gate that had already "passed." Searching to *refute* rather than confirm converts "here's why it's great" into "here's who's already doing it." Operationally: open selection by enumerating the field **wide (≥20 candidates)** and gating each *before* scoring — kill the colonized ones before any deepening spend.
**Fires when:** any concept is about to be scored, costed, sized, or built into a deliverable — especially when it was flipped, re-scoped, or narrowed to a new beachhead since the last audit, or when a prior round's audit is being inherited.
**Not this:** ~~"Never reconsider or flip a concept."~~ Flipping on new evidence is correct (R8's economics flip was right *on economics*); the failure was flipping **without re-running the novelty gate on the new pick.** The rule adds the *re-audit-on-change, search-to-refute* question — it doesn't freeze the choice.
**Retire when:** never.

### R034 — Before claiming whitespace in a location, enumerate the LIVING incumbents there and what the host already gives free; pin novelty to the specific point, never the shape
**The question:** For the location/host I'm about to build for, have I listed *who already operates unattended retail there* (the route giants + the specialist vendors) and *what the host already provides for free* — before asserting an unmet need? And when I say "novel," am I claiming it of the **concrete point** (this product × this user × this place × this mechanism) or of an **abstract shape** ("recurring institutional payer + captive + off-hours")? A shape is never novel; only an unoccupied specific point is. And the *best* location is presumptively the *most* saturated — a great site is evidence of competition, not of opportunity.
**Born from:** vending take-home R12 (2026-08-30). We treated "NAMA names hospitals the #1 location for micro-markets" as an *opportunity* signal when it was a *saturation* signal, and we rested Nightingale's novelty on the winning *shape* — even celebrating "every top challenger shares this shape" as confirmation. The shape was fine; the specific point (hospital family/visitor comfort vending, off-hours) was fully occupied by Canteen/Aramark/Sodexo/Lori's, and the NICU/lactation beachhead had been occupied since 2014. We had applied R029/R032's "attribute the graveyard" discipline to failed *startups* but never its mirror: **enumerate the living incumbents already winning in the target location.**
**Why this makes thinking better:** it converts "there's an unmet need here" from an assumption into a checkable list, and it names the *best-location paradox* so an obvious, ideal site triggers *more* scrutiny, not less. Forcing the novelty claim down to the concrete point (not the pattern) is what stops a valid abstract shape from laundering a colonized concrete idea.
**Fires when:** asserting whitespace/unmet need in a specific location or host, or claiming novelty on the strength of a business-model pattern or "winning shape" — especially when the chosen location is the most obvious, highest-traffic, best-known site for the category.
**Not this:** ~~"Avoid crowded locations / obvious locations are always taken."~~ Sometimes the crowded location still hides a genuinely unserved point, and the best site can be the right one. The rule adds the *enumerate-the-incumbents + is-the-specific-point-empty* question, not a ban on good locations.
**Retire when:** never.

### Miss Analysis — two chosen winners toppled by an un-gated novelty check

**The mistake.** Twice the process selected a concept as the winner and invested a full round of economics/TAM/critique in it before discovering the concept already exists in market. R6: S2 (battery/vape take-back) — already productised, free producer-funded take-back competes. R12: "Nightingale" (hospital family/caregiver off-hours comfort machine) — already served by Canteen, Aramark, Sodexo, Lori's "GO Market," UPMC "Health-To-Go," and a 2014 Johns Hopkins machine; the exact vendor pitch ("cafeterias close, gift shops shut, loved ones linger → 24/7 machine") is marketed verbatim by multiple operators.

**Cost if it had shipped.** A business-case deliverable built on a "novel" concept that a domain-expert reviewer (the assessment's explicit persona) recognizes on sight as an existing product — the single worst outcome for a take-home graded #1 on innovation.

**How it was found.** The user asking, in plain words, *"if there's already a vending machine similar to this, then it's not the right idea… what is this Canteen? what is this Lori's? test everything."* One disconfirming search batch then surfaced the incumbents immediately.

**Why the process missed it — Reason 1 (a check existed, fired, and was answered shallowly) compounded by Reason 2 (fired on the wrong scope).** A novelty audit existed (§13.1) and even carried the right meta-finding ("the obvious high-value whitespace is already colonized"). But (1) it was run once, on an earlier idea catalog, and did **not** re-fire when a later round *flipped* to a new concept; and (2) the new concept's novelty pass asked "is the framing novel?" and searched to *confirm* value, not to *refute* existence. The human had to supply the question the process should have owned.

**How to use the prompt so this never happens.** Before any scoring/economics on a concept, and again on every concept change, run the disconfirming search and enumerate the living incumbents in the target location. Written as **R033** (novelty-first, re-run on change, search-to-refute) and **R034** (enumerate incumbents + free host provision; novelty lives at the specific point, not the shape).

**Rule written or sharpened:** R033, R034.

### R035 — A concept that perfectly fits the "what makes it succeed" profile is presumptively SATURATED; treat high fit as a competition signal, not only an opportunity signal
**The question:** When a candidate checks every box on the success-characteristic list (captive + closed-alternative, strong why-machine, ambient/owned-cold-chain, high velocity, durable demand, real pull), ask: *who has already built exactly this — because a profile this good is the first place every operator and every VC-funded startup went?* High success-fit should raise, not lower, the prior that the space is colonized and that a well-capitalized incumbent with a supply-chain moat already owns it. Fit is necessary; it is not evidence of an opening.
**Born from:** vending take-home R14 (2026-08-31). The user (reasonably) pushed the *healthy-food* direction — bowls, cold-pressed juice, jerky, protein shakes — because it checks every §7A success characteristic. The disconfirming search showed each is already owned: **Farmer's Fridge** (3,000 locations, 20 states, ~$100M revenue, ~$120M raised, 12-year head start on a central-kitchen + cold-chain + reverse-logistics moat); **cold-pressed juice** vending since 2014 (JuiceBot, Cold Pressed Raw, Juice Cold Pressed); **jerky/meat** vending (Haloo, Smithmyer's, JerkyWholesale); **made-to-order protein shakes** (Innovative Vending, One-Touch, Nova); **kosher** since 2007 (Hot Nosh 24/6 at Hackensack), **vegan/allergen** (VegMi, 2bU). And the *make-on-demand* versions are a graveyard: **Sally the salad robot / Chowbotics** was shut down by DoorDash in 2022 (the §7A "make-on-demand robotics + cleaning burden" death). We had been reading "it fits the success profile" as a point *for* the idea, when in a mature category it is a point *against* novelty.
**Why this makes thinking better:** it separates two questions a strong profile makes feel identical — *"is this a good vending profile?"* (yes) and *"is this an open opportunity?"* (usually no, precisely because the profile is good). It redirects effort toward the rarer squares where the success characteristics are met but the category is *not* saturated — e.g. §7A's own conclusion that emergency/unsought **non-food** goods in captive, closed-alternative moments are where fit and whitespace still coexist.
**Fires when:** a concept is being justified on how well it fits the success/quality characteristics — especially in the most-fitting, most-crowded categories (food, beverage, snacks, healthy vending).
**Not this:** ~~"Avoid ideas that fit the success profile."~~ That's backwards — fit is required, and a concept that *misses* the characteristics is worse. The rule adds the *high-fit ⇒ check saturation + incumbent moat first* question (paired with the R033 disconfirming search), not a penalty on good-fitting ideas.
**Retire when:** never.

### R036 — In a mature, low-barrier industry, the "clever meta-move" (novel payer, free-to-user, new business model) is presumptively occupied too; stop trying to out-*concept* it and compete on evidenced *execution/moat* — and reframe the deliverable so "innovation" means insight+rigor, not a world-first object
**The question:** After object-novelty and location-novelty both fail, I will reach for the escape hatch — *"the novelty is the **model**: a new payer, free-to-user, a social-infrastructure framing."* Before I bank on that, have I run the same disconfirming search on the **model** itself? In a 140-year-old industry with thousands of low-capital operators, assume that if the model is good, it has already been tried — so the burden is *disproof*, and the only defensible "novelty" left is a specific, evidenced **execution wedge** (host contract/exclusivity, route density, telemetry/compliance layer, beachhead sequencing, cold-chain/reverse-logistics moat), not a concept. And practically: **an un-toppleable *concept* does not exist in a commodity industry; an un-toppleable *submission/business case* is one that proves you know the field cold, picks a defensible wedge, and analyzes it rigorously.** Reframe the goal accordingly instead of hunting a world-first.
**Born from:** vending take-home R16 (2026-08-31). After object-novelty (R12–R15) and food (R14) were exhausted, we pivoted to the "free-to-user, institution-pays" **payer model** as the defensible-novelty escape. One disconfirming batch toppled *every* instance: **UPMC "Health To Go"** (free ED health machine), **Action Hunger** (free homeless vending, 2018), free hygiene vending in **schools** and **libraries**, **VCS** owning all VA vending, **Amenity Refresh/VendVue** owning senior living, **Olyns/SOS** owning ad-subsidized free-to-user — and the trade press already names the whole thing *"vending as social infrastructure."* The meta-move was as colonized as the objects. The repeated pain came from chasing a *world-first concept* in a mature commodity industry, which is the wrong target.
**Why this makes thinking better:** it stops the infinite regress ("object taken → location taken → *surely the model is novel*") by applying the disconfirming gate one level up, and — more importantly — it **redefines success** for the task: in a saturated field, grade-A work is a rigorously-argued, defensible *entry*, not an un-toppleable *invention*. That reframe is what converts "we keep getting toppled" into "we were optimizing the wrong variable."
**Fires when:** every object-level and location-level idea has been killed and the reasoning is about to rest novelty on a *business model / payer / framing*; or when the working goal is still phrased as "find the idea that has never existed" in a mature, low-capital industry.
**Not this:** ~~"Business-model innovation is fake / never pursue a new model."~~ New models do win (Aunt Flow, harm-reduction PHVMs were real) — but they win on *execution and being first-and-dense*, and they are the exception that the disconfirming search must still be run against. The rule adds *gate-the-model-too + reframe-to-execution*, not a ban on model innovation.
**Retire when:** never.

### R037 — Gate the whole field with the disconfirming search BEFORE scoring/ranking; never crown a tournament winner and then kill-test it
**The question:** When I run a believer-vs-skeptic scoring tournament across finalists, have I run the R033 disconfirming ("who already does exactly this?") gate on **every** candidate *first*, and admitted only survivors into scoring? Or am I about to spend elaborate weighted-rubric effort ranking a field that still contains colonized ideas — and crown a #1 that a two-word search then deletes? Scoring is deepening spend; deepening spend comes *after* the gate, never before.
**Born from:** vending take-home R17 (2026-08-31). I built a 6-criterion weighted tournament, ran three passes, and crowned "verified/controlled-dispensing platform" as the multi-pass winner (118/150, led after the skeptic pass) — *then* ran its kill-test, which toppled it instantly (Silkron "Vendron," VTM 2,500+ machines, Indyme Freedom Case, VendNovation all sell exactly it). The ranking was confidently precise and useless, because it ordered un-gated candidates. R033 already says "gate each before scoring"; I violated it at the tournament level and the process caught the winner only at the end instead of the start.
**Why this makes thinking better:** it puts the cheap, decisive filter before the expensive, precise one, so ranking effort is spent only on things that can actually win. A weighted score computed over colonized candidates is false precision — it feels like rigor while resting on an ungated field. Order of operations: **enumerate wide → disconfirming-gate every candidate → score only survivors → then believer/skeptic passes.**
**Fires when:** about to score, weight, rank, or run adversarial passes over a set of candidate ideas — especially when a rubric makes the comparison feel rigorous.
**Not this:** ~~"Don't score/rank ideas."~~ Scoring is good — *after* the gate. The rule fixes the *ordering* (gate-then-score), it doesn't remove scoring.
**Retire when:** never.

### R038 — In a mature commodity industry, defensibility is never the concept; test each idea against the only three moats that exist there — (1) exclusive host/site contract, (2) route/logistics/cold-chain density, (3) regulatory license + operational excellence
**The question:** For the idea in front of me, I will stop asking "is it novel?" (proven unwinnable in a commodity industry) and instead ask: *which of the three real moats can this plausibly own?* — **(1)** a locked, exclusive **host/site contract** (the location is the moat); **(2)** **route / logistics / cold-chain density** (you can't be out-served at scale — Farmer's Fridge, Canteen); **(3)** a **regulatory license + operational-excellence** barrier (compliance and licenses are hard, so being the best-run licensed operator is the moat). If an idea can't credibly claim at least one, it has no defensibility regardless of how clever it sounds — and if it can, *that*, not the concept, is the thing to build the business case on.
**Born from:** vending take-home R18 (2026-08-31). After proving every concept/object/model/capability is occupied (R033–R037), the recurring winners in the evidence all won on execution, not idea: Farmer's Fridge (cold-chain/route density), Aunt Flow (first-and-dense + institutional contracts), the age-verified operators (regulatory/compliance + license). The take-home kept feeling unwinnable only because we were scoring *novelty*; scored on *which-of-the-three-moats*, candidates finally separate.
**Why this makes thinking better:** it replaces an unanswerable question ("is this new?") with an answerable, decision-useful one ("which durable moat can this own, and how?"), and it forces the business case onto the thing that actually defends the business. It also reframes deliverables in a saturated space: the innovation to showcase is the *go-to-market + operating model + which moat you're capturing*, explicitly acknowledging the category exists.
**Fires when:** evaluating or pitching any idea in a mature, low-barrier, commoditized industry (vending, food service, most physical retail), especially once novelty has been shown to be exhausted.
**Not this:** ~~"Moats are all that matter; ignore the product."~~ The product/beachhead choice still decides *which* moat is reachable and how fast — the rule adds the *name-the-moat* test, it doesn't dismiss product judgment. And in genuinely young/high-barrier industries, concept novelty *can* still be a moat; this rule is scoped to mature commodity ones.
**Retire when:** the industry in question is not mature/commoditized (then concept novelty can be real defensibility again).

### R039 — In a saturated category, "never been done" ≈ "has a hard structural barrier"; to find genuine object-novelty, hunt the barrier, not the object
**The question:** When asked to find something that has *never* been done in a saturated format (e.g. "a product never put in a vending machine"), am I brainstorming *objects* (which the market has exhaustively tried) or am I hunting *barriers*? The un-done set in a mature category is defined almost entirely by structural blockers — **custom-fabrication time, live/perishable, cold-chain, heavy regulation, too-large/too-heavy, too-low-demand.** So the productive search is: enumerate the barriers, find an item stuck behind one, and ask *"is this barrier now breakable (new tech, new reg, new logistics)?"* If yes, that's genuine novelty with a built-in moat (the barrier keeps followers out); if no, it's un-done for a good reason.
**Born from:** vending take-home R19 (2026-08-31). After ~135 object/model queries returned "already exists," searching *custom-fabrication/live/regulated* items finally surfaced real empties — an unattended 24/7 **donor-breast-milk** dispenser (only *staffed* dispensaries exist; blocker = HMBANA regulation + cold chain), on-site *fabricated* orthotics/night-guards (blocker = fabrication time), retail live feeder-insects (blocker = niche/handling). Every genuine gap was a *barrier*, not a missing idea — and the barrier doubles as the moat.
**Why this makes thinking better:** it converts an unbounded, discouraging search ("think of something no one ever thought of") into a bounded, tractable one ("list the ~6 structural barriers and probe each"), and it automatically finds ideas that are *defensible*, because the same barrier that kept the category empty keeps copycats out. It also tells you when to stop: if the barrier is unbreakable, "never done" means "correctly never done."
**Fires when:** tasked with finding true novelty / a "never-existed" example in a saturated, low-barrier format, especially after object-level brainstorming keeps returning existing products.
**Not this:** ~~"If it's never been done, it's impossible / not worth it."~~ Some barriers are newly breakable (OTC-hearing-aid deregulation, cheaper 3D printing, new cold-chain), and those are exactly the openings — the rule says *probe the barrier's breakability*, not assume it's permanent.
**Retire when:** never.

### R040 — In a saturated FORMAT, novelty lives in the VERB, not the payload; enumerate the verbs before brainstorming more contents
**The question:** For a saturated delivery format (vending machine, app, marketplace, SaaS), am I still brainstorming *what goes in it* (payloads — objects, products, content), or have I asked *what the format could DO differently* (verbs)? A vending machine's only historical verb is **dispense a pre-made thing**; the real design space is the *other verbs* — **buy** (reverse-commerce, ecoATM), **transform** (waste → product), **repair** (hem/alter/fix on the spot), **fabricate** (AI text → object). Enumerate the verbs first; each verb is a fresh, mostly-unsaturated sub-space, whereas payloads are exhausted.
**Born from:** vending take-home R21 (2026-08-31). After ~150 payload probes all returned "exists," switching to verbs immediately separated signal from noise: FABRICATE was already taken (Sweet Robo Case Bot, Dreambox, MIT Speech-to-Reality), but BUY-generalized (an "ecoATM for anything") and REPAIR (automated alteration kiosk) came back genuinely empty with real why-now. The novelty was never in *what* the box holds — it was in *what the box does*.
**Why this makes thinking better:** it re-opens a design space that looks closed. "What object hasn't been vended?" is answerable only with "none"; "what verb hasn't a vending machine performed?" is answerable and productive. It also naturally finds defensible ideas, because a new verb usually has a hard enabling barrier (valuation/authentication for BUY, fabric-handling for REPAIR) that doubles as the moat (ties to R039).
**Fires when:** brainstorming novelty in any mature, saturated format after payload/content ideas keep returning "already exists."
**Not this:** ~~"Verbs are all that matter."~~ Payload + location + payer still decide whether a given verb has a *business*; the rule adds the verb axis first to escape the exhausted-payload trap, not to ignore the rest of the model.
**Retire when:** never.

### R069 — An idea born *inside the answer* gets no novelty label until it has been through the same gate as the ideas that came in with the question; if it wasn't searched, say "ungated"
**The question:** Did this candidate arrive in the user's prompt (and get gated in the batch), or did I *generate it mid-reply* as a constructive pivot — and if the latter, did I actually run a disconfirming search on it before calling it "un-done," or did I let the momentum of the answer carry an unsearched claim? The gate must cover the *mechanic* generically ("charity vending," "donate via vending machine"), not just the payload I happened to be holding ("socks").
**Born from:** vending take-home R40 (2026-09-02). After correctly gating socks, brandless apparel and jewelry, I pivoted mid-answer to a "buy a pair, a pair drops to the shelter" machine and labelled it "the only genuinely un-done idea in this thread." It had not been searched. The LDS *Light the World Giving Machines* have run that exact mechanic since 2017 — 61+ locations, $16M raised in 2024, ~$50M cumulative. One generic query ("donate charity vending machine") would have found it. The three gated ideas were judged correctly; the one ungated idea was the one that was wrong.
**Why this makes thinking better:** the failure mode is structural, not careless. Ideas I generate while answering feel *more* mine and arrive with a built-in story, so they get a free pass the user's ideas don't. Requiring the same gate — or an explicit "ungated" tag — keeps the novelty vocabulary honest and stops the most persuasive-sounding line in the reply from being the least verified.
**Fires when:** any reply in a novelty-hunting task contains a candidate that did not exist at the start of the turn; any sentence of the form "the only un-done idea here is…" or "nobody has built…" about something not in the search batch.
**Not this:** ~~"Never pivot constructively mid-answer."~~ Pivots are where the good ideas come from; the rule only forbids *labelling* them before gating them. "Ungated — worth searching" is a perfectly good label.
**Retire when:** never.

### R070 — Before scoring any unattended/self-service concept, write the sentence "At [location], [user] has just [what happened] and the machine is more natural than [staff / shop / app / delivery / carrying it]" — and ask whether a skeptic accepts it
**The question:** Who is physically standing in front of this thing, what happened to them in the last ten minutes, and why is walking up to a machine the *obvious* next move rather than asking a person, using their phone, or having planned ahead? If the sentence cannot be written without hedging, the concept can be technically sound, economically sound, and still dead.
**Born from:** vending take-home R43 (2026-09-03). A parallel exploration produced "PlumbMatch" — AI shower-cartridge identification vending — that scored well on prior art, why-now, SKU compression and payer, and was killed by one sentence from the user: "nobody is going to a vending machine for plumbing." Our own G0–G8 gate had no step that would have caught it; it tests existence, substitutes, incumbents and economics, and assumes behaviour follows.
**Why this makes thinking better:** it forces the concept to be told from the user's side, at the moment of use, which surfaces the substitute the analyst forgot (the staffed baggage office, the free sensory bag, the plumber you were going to call anyway) and separates "a need exists" from "a need exists *here, now, unattended*." It is also the fastest kill test available — it needs no search.
**Fires when:** any self-service, kiosk, vending, locker or unattended-retail concept is about to be scored or ranked; any pitch that describes the machine's capability before it describes the person using it.
**Not this:** ~~"Only propose consumer ideas in airports, gyms and stadiums."~~ Location lists are a heuristic, not a rule; industrial and institutional users have moments of natural use too (a shift worker at a tool crib). The rule asks for the sentence, not for a venue type.
**Retire when:** never.

### R071 — Before trusting a capacity model, ask what constrains the INPUT; a model with no supply constraint will always recommend building bigger
**The question:** If I increase capacity in this model, what stops the extra capacity from filling? If the answer is "nothing," the model is wrong — and its recommendation to scale up is an artifact of the omission, not a finding.
**Born from:** vending take-home R49 (2026-09-03). The LOOP compartment-day model, handed bad economics, recommended 60 compartments and returned a 2.9-month payback. It had no term for seller arrival rate, so adding compartments added revenue for free. Rebuilt with arrivals as the driver and compartments as a cap, the same economics recommended **20** compartments and showed the 60-compartment node idling at 16% occupancy. The omission didn't just distort the magnitude — it inverted the physical design decision, in the direction of spending more capital.
**Why this makes thinking better:** it separates "capacity-bound" from "supply-bound," which are opposite problems with opposite fixes (build more vs. build leaner and raise value per unit). It also catches the failure mode where a model is tuned until it produces an acceptable answer, because the lever being pulled is the one the model forgot to charge for. Asking it costs one sentence and is answerable before any numbers are run.
**Fires when:** any throughput, capacity, utilisation, occupancy or unit-economics model is about to justify a sizing or scaling decision; any time a model's recommendation is "more units"; any time payback improves as the asset gets bigger.
**Not this:** ~~"Always model demand before capacity."~~ That's a prohibition, and it misfires on genuinely capacity-bound problems — a warehouse with a queue out the door, a service with a waitlist, an oversubscribed pipeline — where capacity really is the binding constraint and modelling demand first is wasted work. The *question* is right in both cases; the ordering rule is only right in one.
**Retire when:** never.

### R072 — Before researching any organisation's strategy, exhaust the org's OWN primary sources first; enumerate their self-claimed wins before touching external sources
**The question:** Have I read this org's own website news/press, its coalition's own site, its social feeds and its published reports — and listed the wins and positions *they claim for themselves* — before I go to external policy sources? If not, I am about to describe an organisation from the outside while its own front page contradicts or out-details me.
**Born from:** Brooke/A4AH advocacy brief (2026-09-07). Two rounds running, the memo missed facts sitting on the subjects' own sites: the **Fleming Fund closure** (a live liability the memo was *citing as a positive*), and — worse — **A4AH's two self-claimed wins on its own homepage**: it "congratulates the UN on the 2024 AMR Political Declaration" and "celebrates successfully influencing" the WHO Pandemic Agreement (first-ever One Health in a legally binding treaty). The answer is *about A4AH's strategy*, and A4AH's own press releases were one search from `actionforanimalhealth.org`. We had researched the external policy landscape thoroughly and the subject's own voice barely at all.
**Why this makes thinking better:** an org's own primary sources are the cheapest, highest-signal evidence for "builds on previous successes," current positioning, live liabilities, and the exact wording it uses for its wins — and they are the one source guaranteed to be *about the subject*. Going external first means you reconstruct from secondary accounts what the subject already states plainly, and you miss the wins you were specifically asked to build on. It also catches stale positives (a "funder" that just closed) before they become a credibility hole in front of a panel that works there.
**Fires when:** any task that profiles, advises, pitches to, or writes in the voice of a specific organisation, coalition, company or campaign; any "build on previous successes / current positioning / what are they doing" question; before ranking priorities for a named body.
**Not this:** ~~"Trust the org's own claims as fact."~~ Self-claimed wins are a *starting inventory*, not verified truth — still cross-check load-bearing ones externally (the 2024 declaration text, the treaty adoption). The rule is about *reading them first*, not believing them uncritically.
**Retire when:** never.

### R073 — Before adding a mode/profile switch, ask which validators, registrations and required config the OTHER modes inherit — and walk one startup in each mode on paper
**The question:** For every value the switch can take: what gets registered, what gets validated at startup, and which config keys become *required*? Does a mode that has no use for a dependency still fail fast on that dependency's config? Walk `process start → options bound → ValidateOnStart → first hosted service` once per mode before calling the design done.
**Born from:** payment-processor-liveness E1 (2026-09-21). The plan added `Worker__Receiver=Simulated` (Comparison 14) and `EventGridOptions` fail-fast validation (Comparison 3) in the same round, each scored and defended on its own. Composed, every simulated case in `verify.sh` — and local dev — would have died at startup on "Endpoint must be an absolute https URI", forcing dummy Event Grid values into the test harness and quietly defeating the validator. Found only by reading the writer (`verify.sh` env) and the reader (`ValidateOnStart`) together in step 06.
**Why this makes thinking better:** mode switches multiply the startup paths, and per-component comparisons never see the product. One paper walk per mode is cheaper than any test and catches the "required in a mode that doesn't use it" class before it becomes a dummy-value workaround that hides real misconfiguration.
**Fires when:** any config value selects an implementation (receiver, handler, credential, storage backend, "profile", "environment"); any time `ValidateOnStart`/required-config is added to a project that already has, or is about to get, such a switch.
**Not this:** ~~"Never validate config at startup"~~ or ~~"never add modes."~~ Both are the right tools; the rule only asks that they be composed on paper before they are composed in a process.
**Retire when:** never.

### R059 — Before trusting any stateful guard ("log once", "latch", "debounce", "first time only") in a DI-hosted component, ask who constructs it and how many times — and assert the count in the integration run
**The question:** What is the lifetime of the object that holds this state — singleton, scoped, transient, or "whatever the framework helper picks"? How many instances will exist across the process's life, and does the unit test that proves "once" hold the same number of instances the host will? Then: which end-to-end assertion counts the occurrences, so the guard is verified where the lifetime is real?
**Born from:** payment-processor-liveness E2 (2026-09-22). `LoopProgressHealthCheck` kept an `_wasHealthy` flag so the "reporting Unhealthy; Kubernetes will restart this pod" Warning would log once per transition. The unit test held one instance and passed. `AddCheck<T>()` constructs the check *per probe* unless the type is registered, so in the pod the Warning repeated every 10 s. Found only because `verify.sh` saved the killed container's log and a human read it; the script now asserts the count is exactly 1.
**Why this makes thinking better:** stateful guards are the most common place where a unit test and a hosted process disagree, because lifetime is decided at the composition root, not in the class under test. Asking the lifetime question at design time is one sentence; asserting the count in the integration run turns "it should log once" into a number that fails when a registration changes.
**Fires when:** any class holds mutable state whose meaning spans calls (flip detection, latches, counters, caches, "warn once") and is resolved by a framework (health checks, middleware, hosted services, handlers, filters, validators).
**Not this:** ~~"Register everything as a singleton."~~ Some of these must be scoped or transient; the rule asks for the lifetime to be *chosen and asserted*, not for a particular answer.
**Retire when:** never.

### R060 — When a traceability row says "covered in <file> §N", grep that section for the *specific item* (the command, the number, the branch) before marking it Covered — the section existing is not the item existing
**The question:** For every decision the plan scored and chose, what is the exact string a reader would need to find in the deliverable — the command, the value, the caveat — and does `rg` find it in the section the traceability row names? If the row is answered by "the section is there", it has not been answered.
**Born from:** payment-processor-liveness E3 (2026-09-22). The understanding doc scored five stabilisation options and chose `kubectl rollout undo` first (88) with a same-hour revert commit, evidence capture before pods churn, a GitOps-pause branch and a `:latest` imageID caveat. E2's traceability marked requirement 1 Covered by "README §2 + deploy/hotfix/". `rg "rollout undo" README.md` showed §2 contained none of the four; it had been written from the hotfix manifest, not from the runbook row. The plan and the deliverable disagreed on the "right now" answer, and two scoring rounds accepted the row.
**Why this makes thinking better:** write-only deliverables (README, runbook, proposal) get promoted on the strength of the plan they were supposed to transcribe. One grep per chosen decision converts "described" into "present" and catches the transcription that silently dropped the best option.
**Fires when:** a component's exit check is "a reader reads it"; a traceability row points at a prose section; a scored decision has a *first choice* that must appear as a literal command or value.
**Not this:** ~~"Re-read every deliverable in full every round."~~ That is unfocused and does not scale; the rule asks for one targeted search per chosen decision, with the string named in advance.
**Retire when:** never.

### R061 — Before claiming "runs on the reviewer's laptop", ask what every toolchain pin *accepts*, not what it *names* — and run once against a root that has only a different version
**The question:** For each version pin the repo carries (`global.json`, `.nvmrc`, `.python-version`, `rust-toolchain`, `engines`, lockfile-required runtimes): which installed versions does its roll-forward / range policy actually accept, and which plausible reviewer machine does it reject? Then: can I fake that machine — an isolated root or container with only the *other* version — and run the two documented commands there?
**Born from:** payment-processor-liveness E3 (2026-09-22). `global.json` said `8.0.400` + `rollForward: latestPatch`, written on a machine with 8.0.42x. That policy accepts only 8.0.4xx SDKs: a reviewer with 8.0.3xx, or with only .NET 9/10, got a garbled "The command could not be loaded" before any test ran — while the README said "works on macOS or Linux, arm64 or x86". Found by building a `DOTNET_ROOT` containing only the 10.x SDK/runtime: the pin failed outright; `latestMajor` passed `dotnet test`; the raw dll still failed "You must install or update .NET" until the projects declared `RollForward=Major`. Two lines; the fresh-clone G7 run had passed because the fresh clone ran on the same machine.
**Why this makes thinking better:** "fresh clone" tests the *files*, not the *machine*; a pin copied from `dotnet --version` encodes the author's laptop as a requirement. Asking what the pin accepts — and proving it on a deliberately different root — is the only check that catches this class, and it costs minutes.
**Fires when:** any repo ships a toolchain version file; any README says "works on X" for an environment the author has not literally run on; any "fresh clone" verification ran on the authoring machine.
**Not this:** ~~"Never pin toolchain versions."~~ Pins are right — they make builds reproducible; the rule asks that the *range* be chosen deliberately and tested against the version the reviewer is likely to have.
**Retire when:** never.

### R062 — Before a deliverable leaves the process, grep it for every identifier scheme the process invented and ask: can the reader resolve this reference with only what they were given?
**The question:** Which labels did *we* coin while working — unknown numbers (`K0`), rule ids (`R058`), decision numbers, gate names (`G1–G7`), round names, "spike", "this session", the names of our working documents? For each hit in the deliverable: what does the reader hold that this points at? If nothing, replace it with a reference they can open (a README section, a doc heading, a measurement) or delete it.
**Born from:** payment-processor-liveness E3 (2026-09-22). One `rg` over the submission found ~15 leaks across the Dockerfile, the manifest, `Program.cs`, the loop, both adapters, the architecture test, `verify.sh`, `design.md`, and every heading in `evidence.md` ("Gate G1"). A hiring manager holding only `task.md` would read "so K0 (which broker?) costs one file" and "R058: a Simulated pod must not…" as references to a process they cannot see — the exact "what is this and where did it come from?" moment the whole submission was tuned to avoid. Two more were stale (a comment pointing at a README note that no longer existed).
**Why this makes thinking better:** working vocabulary is invisible to the person who coined it; the reader has none of the context that makes it meaningful. One grep with the process's own id patterns is the only check that sees the deliverable as the reader does, and it also catches dangling references left behind by later edits.
**Fires when:** anything is handed to a reader outside the process — a submission, a PR description, a runbook, a design doc; any time a working document's labels were used while writing code comments.
**Not this:** ~~"Never reference decisions in code comments."~~ Why-comments pointing at a design doc are valuable; the rule asks that the pointer resolve to something the reader has.
**Retire when:** never.

### R075 — Before treating a bytecode diff count as new functions, ask whether the extractor counts every PUSH4 or only a dispatcher comparison, and what one recompile does to the count
**The question:** Does this extractor keep a PUSH4 only when the next opcode is EQ (a dispatcher comparison), and does it skip the immediates of PUSH instructions so a selector cannot be sliced out of a PUSH32? On one implementation swap, what is the loose count, the EQ-filtered count, and the net change in dispatcher nodes?
**Born from:** pred_engine, 2026-10-14. The live watch reported +17 added selectors and ~112 modified on an Aave V3 implementation swap. Every PUSH4 in the bytecode was counted. Restricting to PUSH4 followed by EQ gave 6 added and 5 removed, net +1 dispatcher node, and the bytecode was 140 bytes smaller.
**Why this makes thinking better:** a recompile moves constants. A function diff that counts constants will keep waking an agent on noise and will hide a real new function inside that noise.
**Fires when:** any bytecode or binary diff is used as a "new code" signal for an expensive next step.
**Not this:** ~~"Never diff bytecode."~~ The diff is the right trigger. The rule asks what the count is a count of.
**Retire when:** the extractor's definition is enforced by a test on a known-identical recompile.

### R094 — Before keeping an asset because the client chose it, ask whether it is *theirs* — and whether the page could show the expertise instead of borrowing someone else's
**The question:** For every image, logo, statistic and credential in a client's draft: who owns it, what does it imply to a reader who knows that owner, and is it the strongest available proof of *this* firm's capability? Then ask the frame question once: could the deliverable *demonstrate* the expertise (a drawing, a worked example, a checklist) rather than display someone else's results?
**Born from:** AMPIX-OTL round 1 (2026-10-19). A forecourt EV consultancy's programme-book ad used Shell's branded UK sites as its hero and two statistics that couldn't be sourced (one contradicted the firm's own website). I kept the photos because the client had chosen them and scored the ad 70 inside that frame; a cold critic scored it 45 and proposed drawing a forecourt plan (hazard zones, tanker path, EV bays) as the hero. That drawing replaced the borrowed asset with the firm's own knowledge, removed the trademark exposure, and became the page's strongest element.
**Why this makes thinking better:** "the client chose it" answers *who decided*, not *whether it serves the reader*. Asking ownership and implication surfaces liability (implied endorsement, copyright) and weak proof in one pass, and the "show, don't borrow" question opens the frame-level alternative an exploiter loop never generates on its own.
**Fires when:** a creative, pitch, proposal, or case-study deliverable reuses third-party imagery, logos, client names, or numbers — especially for an expert audience who will recognise the source.
**Not this:** ~~"Never use client-supplied assets."~~ Named experience (e.g. "our engineers worked on Shell and BP forecourts") can be true, specific and strong; keep it when it's defensible. The rule asks the ownership/implication question and the show-don't-borrow question; it doesn't ban the asset.
**Retire when:** never.

### R095 — Before calling a styled artifact "verified", ask whether any check reads back the value each element actually rendered with, not just the file's structure
**The question:** My checks prove the file is well-formed (sizes, fonts, boxes, overflow, transparency). Which check proves that an element *renders with the value I specified* — the colour of the body text, the font of the label, the weight of the heading? If a token name is defined twice (a size and a colour both called `--body`), or a selector's specificity silently overrides a property (a `.grid` padding shorthand zeroing a footer's padding), nothing structural will notice.
**Born from:** AMPIX-OTL rounds 2–4 (2026-10-19). `--body` was declared as the text colour and again as the 9 pt size; the later one won, so every paragraph rendered in pure black for three versions while the preflight passed every time. Separately, a `.grid` class's `padding:0 13mm` shorthand zeroed the footer's 10 mm bottom safe zone. Both were found only by reading back computed values: the CMYK colour list of the converted file, and the footer's bounding box against the page edge.
**Why this makes thinking better:** structural checks answer "is the file valid?"; the reader sees "is it what I designed?". Sampling a handful of computed values (one colour per text role, one padding per safe zone) costs seconds and closes the gap between the two.
**Fires when:** any styled deliverable (print, slide, web page, document) built from tokens, classes or themes — especially after renaming or adding tokens, or composing layout classes.
**Not this:** ~~"Never reuse token names" / "never use shorthand properties."~~ Both are fine. The rule adds the read-back question; it doesn't restrict how the styles are written.
**Retire when:** the build asserts computed colour and spacing for each text role and safe zone.
