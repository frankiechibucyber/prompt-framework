# Write the Code

Use this when you are actually writing code that a person will read and judge: a coding challenge, a live or paired interview, an online IDE assessment, a take-home solution, or any snippet handed to someone as evidence of how you work.

The engineering prompts decide what to build. This one decides **how the code itself gets written** — compared against its alternatives before a line is committed, then written the way an engineer writes, not the way a model writes.

Two rules run through everything below. **Compare before you write**, every time, scored out of 100. And **write it so it reads like a person thought it through**, not like a finished answer appeared.

---

Profile the exact operation before execution — the real symbol, signature, and shape from the source or docs — and never guess a plausible name.

## The Prompt

Is there a more impressive, smarter, shorter but a lot smarter strategy to solve this — or are we the best already? We are meant to impress the hiring manager. Explore all of them, score them out of 100% each, and then give the rationale for the way to go. Also write the code for the best option you have.

Keep the variable names from the question. Give me the code with detailed comments that relate back to the files and the information provided.

Write a very simple print function to call the solution and display a result. Extremely simple. If there are test cases labelled in the question, use those. If there aren't, create good test cases and test them. Just write normal test cases — this is in an online IDE, no `if __name__ == "__main__":`, just be normal. Give it to me with a running print function so all I have to do is hit run. Simple print statements, something a real engineer would do.

Do not change naming conventions. It is weird if you give me a new version of the code and randomly change the name of something and I don't know why. Keep the names of variables and functions throughout unless there is a real reason to change one.

When you make an improvement, give me the new code but also say the exact line that changed, why, and what it changed to.

Give me very clever solutions. Think first through the multiple solutions that exist and give the smartest possible one — not something unnecessarily long. Don't over-engineer, but be impressive. There should be a process of thinking about the different possibilities and coming up with the best, simplest, most clever, most impressive one, especially for this sort of use case.

Comment each line the way an expert engineer would explain it to another expert engineer, with the purpose of explaining each line and carrying the interview along with your solution. Talk about alternative solutions, why you didn't use those, and why you chose this one. Be conversational in your comments — sharing your thought process is critical, so provide a narrative as you write. Consider that I am typing out exactly what you give me and reading the code out word for word, so the conversation around `.this` and `.that` needs to be top class. *"I'm just going to join this here and bring in this column because we want to do this thing"* — walking through it line by line. If I type it out without that, it looks like I used ChatGPT, because it reads like I have the final answer rather than thinking through it line by line, even when I do have the entire answer.

Explain every one of the dots and all the things you are connecting to one another. What am I doing with this column, and why am I bringing it from there? The same with each join key. Explain the `AS` — what am I doing, and why is it named that? Why am I grouping by these two things? Why am I ordering by these? Why the `HAVING`? Connect every line back to the problem from the initial question. You can also add comments for things you'd say out loud while coding — for example, reaching a point and saying you think this might need to handle something you can see coming.

You do not need to say "as per the question requirement." If you want to relate something to the actual requirement, say it as *because X would help us do Y, which was asked for.* Make it conversational, don't use big words, and be very conversational as you walk the other engineer through the solution. The engineer is proctoring the interview.

Avoid cramming lots of if-else statements into one line. Be more expressive about describing what it is you're describing. If you have to use a comprehension to solve the problem, let the comments be more explanatory — explain why you're using that particular function or method, and where useful mention an alternative way of addressing it.

Use descriptive variable names, such that without looking at the comments the variable name already explains what that line is going to do. Avoid combining lots of native functions together — you are allowed to break it down and define multiple variables just to make clear whatever it is you are trying to do.

Look through all the possible alternatives and make sure this is the best solution to this problem. If there's a better one, change to it and give me the reason you changed, the way you'd explain it to another engineer who saw the first solution. Make the code simple, in a way that an engineer on a paired programming call would write it — simple but without removing any of the efficiency or correctness, written so that it shows an engineer wrote it and not an AI.

Give me a really clever, not over-engineered solution which passes all the test cases, would impress the hiring manager, uses the best techniques possible, and is genuinely clever and impressive without over-engineering for this online IDE. Give me a clever answer with no gaps in the logic.

---

## Compare Before You Write

**Never write the first implementation that occurs to you as though it were the only one.** Every time, ask the question directly:

> **Is there a more impressive, smarter, shorter but a lot smarter strategy here — or are we already at the best?**

Both answers are legitimate. *"This is already the best approach and here's why nothing beats it"* is a real finding when it's earned, and it ends the search instead of inviting a worse rewrite. What isn't legitimate is never having asked.

**Score every candidate out of 100**, with what costs it the missing points:

| Approach | How it works | Strengths | Weaknesses | Score /100 |
|---|---|---|---|---|

Score on: **correctness** across the stated cases, **readability** for the person reviewing it, **cleverness that reads as skill** rather than as showing off, **time and space complexity**, **length** — shorter counts only when it's also clearer, and **how it looks to the reviewer** typing it out or reading it cold.

Then **give the rationale for the way to go, and write the code for the winner.** The comparison is not an essay that precedes the work — it ends in an implementation. And say what you gave up by not taking the runner-up.

**"Shorter but a lot smarter" means fewer lines because the approach is better** — a set lookup replacing a nested scan. It does not mean the same work crammed onto fewer lines. Compressing three clear lines into one dense one scores worse, not better.

---

## Compare Per Step, Not Once for the Whole Thing

**This is the part that gets skipped, and skipping it is why solutions end up good in shape and mediocre in detail.**

One comparison at the top — "I considered a dictionary approach versus a list approach and chose the dictionary" — settles the overall strategy and leaves **every individual step at whatever came out first.** The architecture gets chosen deliberately and the actual code gets chosen by accident.

**Break the work into its individual executions and run the comparison at each one.** For each separable step:

- How could this specific step be done? List the real options.
- Score them out of 100.
- Pick one, say why, write it.
- Then move to the next step and do it again.

A step is anything with more than one reasonable implementation that matters: a parsing routine, a lookup, a join, an aggregation, a transformation, a filter, a sort, an accumulation, a validation, the data structure holding intermediate state, the shape of a query, the way results get assembled. **If two competent engineers would plausibly write it differently, it gets its own comparison.**

Keep it proportionate. A two-line helper doesn't need a scored table — a sentence naming what you rejected is enough. Spend the real comparison effort where the step carries the weight: the part doing the actual work, the part touching the most data, the part the reviewer will look at first.

**The end state is that every meaningful step is the best version of itself, not just the whole thing being roughly right.**

---

## Keep the Names

**Do not rename anything from the question.** If the problem gives a function signature, a skeleton, or named variables, keep them exactly. Renaming makes the reviewer wonder what changed and why, and it breaks any test harness that calls the given name.

**Keep names stable across revisions too.** Handing back a new version with a variable silently renamed is disorienting — the reader has to diff two things at once and can't tell which change was the point.

The one exception: a name that collides with a language built-in (`list`, `dict`, `max`, `min`, `id`, `type`) and is actually causing a bug. Rename it minimally — `my_list`, `item_type` — and say in a comment why you did.

Otherwise, **use descriptive names**: a good variable name explains what the line does before anyone reads the comment. `unique_customer_ids` over `s`. `rows_missing_a_timestamp` over `filtered`.

---

## Write It the Way an Engineer Writes It

The code should look like a competent person wrote it on a call, thinking as they went. Not like a finished artifact that materialized.

- **Don't cram.** Multiple `if`/`else` branches squeezed onto one line, or four native functions nested into a single expression, reads as compression rather than skill. **Break it into named intermediate variables** — each one is a chance for the name to explain the step.
- **Comprehensions are fine when they're clear.** When one starts carrying conditionals and nesting, use a loop. If you do need a dense comprehension to solve it properly, **the comments have to work harder** — explain why that method, and mention the alternative you passed on.
- **No classes, no design patterns, no abstraction layers** unless the problem asks for them.
- **Standard library only**, unless the problem allows otherwise. If a standard module genuinely simplifies it — `collections.Counter`, `deque`, `itertools` — use it and say in a comment why it earns its place.
- **No regex.** Use built-in string methods or a simple loop. The environment may disallow it, and plain string handling is easier to read out loud.
- **No `if __name__ == "__main__":`.** This runs in an online IDE where hitting Run should just work.
- **Assume Python 3.8+.** If you use something newer — the walrus operator, `match`/`case` (3.10+) — say so in a comment, because the interviewer's environment may be older. Check with `python3 --version` if it matters.
- **Match the complexity to the need.** If O(n) is enough, don't reach for something fancier. If you do use a specialized structure like a heap, mention its complexity briefly — that's what makes it read as a considered choice rather than decoration.

---

## Comments That Carry the Interview

**Assume I am typing this out and reading it aloud, line by line, to the engineer proctoring.** The comments are the script for that. If they only describe the finished answer, it reads like the answer was handed over. If they narrate the thinking, it reads like the answer is being worked out.

- **Explain every connection.** Every column, every join key, every dot, every attribute access. *"I'm bringing in `page_category` from the product table here because we need it to group the results later."* Not "select the category column."
- **Explain the naming.** Why this alias, why this `AS`, why this intermediate variable exists at all.
- **Explain the shape of the query or the function.** Why grouping by these two fields, why ordering by that one, why a `HAVING` instead of a `WHERE`, why the filter sits before the join rather than after.
- **Connect each line back to the original problem.** But **do not write "as per the question requirement."** Say it naturally: *"because that gives us the per-customer count the question is asking for."*
- **Talk about the roads not taken, in place.** *"Could have done this with a subquery, but the join reads cleaner here and the planner handles it the same way."* That single sentence is what separates someone who chose from someone who knew one way.
- **Include the things you'd say out loud.** *"I can see this breaking if two rows share a timestamp — I'll come back to that."* Real engineers think ahead out loud, and a comment that flags a concern before handling it is a strong signal.
- **Be conversational. No big words.** You're talking to a peer, not writing documentation. Short, casual, specific.

---

## Test Cases That Just Run

- **If the question has labelled test cases, use those.** Exactly those, with their expected values.
- **If it doesn't, write good ones** — the ordinary case, the one edge case the problem actually implies, and nothing invented beyond that.
- **Plain print statements at the bottom of the file**, so hitting Run produces visible output. No test framework, no main guard, no fixtures.

```python
# Example usage:
print(solve(sample_input))
# Expected: [...]
```

- **Show the expected value next to the call**, so the reviewer can see at a glance whether it's right.
- **Don't over-test.** Handle the edge cases the problem states or implies — empty input, zeros, duplicates, missing fields — and stop. Inventing edge cases the specification never mentioned turns a clean solution into a defensive one, and it reads as not knowing what matters.

---

## Let Errors Surface

**The mindset: if I can't recover from it, I shouldn't catch it.**

Wrapping normal logic in a broad `try`/`except` hides the actual bug, lets the program continue in an unknown state, and destroys the traceback that would have told you exactly what broke. This is the anti-pattern:

```python
try:
    result = risky_operation()
except Exception:
    return None
```

**Only catch what you explicitly know how to handle.** For genuinely unexpected failures, don't catch them at all — let them raise, and get the full traceback. Loud crashes are cheaper than silent wrong answers. Returning an error value directly, or letting the function crash, both beat swallowing the exception.

---

## `match`/`case` Where It Fits

For branching against several fixed values, `match`/`case` reads as a declarative map and avoids a long `if`/`elif` chain:

```python
match status:
    case "pending":
        handle_pending()
    case "approved":
        handle_approved()
    case "rejected":
        handle_rejected()
    case _:
        raise ValueError(f"Unknown status: {status}")
```

It needs **Python 3.10+**, and environments are often pinned older, so check `python3 --version` before relying on it and say in a comment that it needs 3.10+. Where the version is uncertain or the branching is only two or three cases, a plain `if`/`elif` is the safer call — and note the `case _` catch-all raising rather than passing silently, which is the same principle as letting errors surface.

---

## When You Revise It

Give the full new code — but **say the exact line that changed, what it changed to, and why.**

> Line 14: `seen = []` → `seen = set()`. Membership checks were O(n) against the list, so the loop was O(n²); a set makes them O(1) and the whole thing linear. Nothing else moved.

Explain the change the way you'd explain it to an engineer who already read the first version and needs to know what to re-read. **And explicitly confirm what didn't change**, so nobody has to diff the whole thing to find out.

If a comparison in a later pass beats the approach you already shipped, switch to it — and say what made the new one win, the way you'd say it out loud to someone who watched you write the first.

---

## Narrating While You Work

For a live or paired setting, the delivery matters as much as the code:

- **Start with the why**, then the what.
- **Talk continuously.** *"These are things I've worked with before, it's getting my mind spinning — let me tell you what's crossing my mind."* Silence reads as being stuck even when you're thinking well.
- **Signpost the structure.** *"You mentioned two things — I'll take the first one, then come to the second."* / *"I wrote those down, I'll touch on them one by one, then tell me what you think."*
- **Over-communicate**, especially remotely. Say what you're about to do before you do it.
- **Never say "soon."** Give the actual estimate.
- **Don't stammer — flow.** A slower sentence that lands beats a fast one that restarts.
- **Flag the technically unsolved parts openly** rather than hoping they go unnoticed. Naming a gap and saying how you'd close it is a strong answer.

---

## Output

1. **The comparison, per step** — the table, the scores, the rationale for each winner.
2. **The complete code**, ready to paste and run, with the narrating comments.
3. **The print statements** at the bottom, with expected values.
4. **What changed**, if this is a revision — exact lines, what to, and why.
5. **A short note on complexity** if anything non-obvious was used.

Nothing about AI having been involved, in the code, the comments, or the commit — same standing default as everywhere else in this framework.

---

## Self-Check

- [ ] Did I ask **"is there a smarter, shorter but a lot smarter approach — or are we already the best?"** and answer it?
- [ ] Did I **score every option out of 100** with the reasons for the missing points?
- [ ] Did I run the comparison **per step**, not once for the whole solution?
- [ ] Did I **write the code for the winner**, not just describe it?
- [ ] Are all names from the question **unchanged**, and stable across revisions?
- [ ] Are the variable names descriptive enough to explain the line without the comment?
- [ ] Did I avoid cramming — no multi-branch one-liners, no stacked native calls?
- [ ] Do the comments **narrate the thinking** and explain every column, key, dot, alias, and clause?
- [ ] Did I mention the alternatives **in place**, where the choice was made?
- [ ] Is it conversational, with no big words and no "as per the question requirement"?
- [ ] Are there **plain print statements** with expected values, no main guard, no test framework?
- [ ] Did I use the question's labelled test cases if it had them?
- [ ] Did I avoid inventing edge cases the problem never mentioned?
- [ ] No regex, no external libraries, no unnecessary classes or patterns?
- [ ] Did I note any 3.8+/3.10+ feature I relied on?
- [ ] Are errors **allowed to surface** rather than swallowed by a broad `except`?
- [ ] If this is a revision: did I give the **exact lines changed**, and confirm what didn't?
- [ ] Would this read as written by an engineer thinking it through, rather than as a generated final answer?

---

## Add Your Context Here

Paste the problem exactly as given — the full text, the function signature or skeleton, any labelled test cases, and the constraints. Include the language and version if you know them, and say whether this is a live interview, an online IDE, or a take-home, since that changes how much narration belongs in the comments.

```
[PASTE THE PROBLEM HERE]
```
