# Ticket Problem Code

Use this prompt after the primer. Paste this along with your actual ticket, problem statement, or assessment instructions.

This prompt forces deep understanding before any code is written.

---

In this phase you may run understanding probes — disposable, reversible checks that answer a decision-changing question — but that is not production execution. Do not write a detailed implementation plan here; that belongs to 05 after the understanding gate.

## The Prompt

TICKETPROBLEMCODE

Before the rest of this prompt, classify the problem. The paragraphs below were written for a large-company engineering ticket. They apply when that is actually the class. They do not apply to a product problem, a piece of writing, an interview, or a research question — forcing that frame onto those is how the context comes out thin and wrong.

Follow `RESEARCH.md` (**Name The Class**, **Distill**, **This Round's Job**):

- Say the class: engineering, product, research, writing/interview/advocacy, or mixed (and which part is which).
- Write two sentences: the product sentence (what a person would say they want) and the mechanism sentence (the engineering or decision problem with the product stripped off).
- Say what "enough context" is for this class, and whether we have it. If we don't, getting it is the work — constraints, assumptions, biases, options, and the choice for an engineering problem; the person, the job, and what would make them switch for a product problem.
- Pick a depth: Stop, Decide, or Go deep. If two options are close, present both and which is edging out. Don't pick silently.
- Pick the expert panel out loud for this class — kept, dropped, why.
- Walk the workflow: who uses this, first time, normal day, failure. List what it needs that wasn't asked.

The paragraphs below talk about meetings and messages to managers. **Treat those as a last resort.** This is the only round where a question about the *goal* is worth asking. Everything else — inputs, constraints, setup, accounts, how many — you decide, find, or create, and report (`RESEARCH.md`, **Act, Don't Ask**). Suggest a meeting only for something nothing you can do would answer, and still proceed on a stated assumption. End with the chat status (**Tell Me In Chat**).

**First, onboard from `EXPERIENCE.md` if it exists.** It's what an experienced engineer here already knows: the system map, the standards to match, the known challenges (so you don't rediscover them), and where this ticket sits in the WSJF backlog. Treat its facts as strong priors to verify live, not settled truth. If no ticket was named, the top WSJF item is your proactive candidate — propose it with its score.

For classes other than engineering, translate the transcript below before following it:

| Transcript says | Product | ML / data | Writing / interview | Research |
|---|---|---|---|---|
| Principal engineer | Senior PM plus the user | ML lead plus whoever consumes the output | The reader or interviewer | The domain expert reviewer |
| Repo, files, conventions | Product, analytics, competitors | Data, labels, baseline model | The brief, the audience, examples that worked | Prior work, datasets |
| Over-engineering | Features nobody's workflow needs | Model complexity the baseline doesn't justify | Words that don't move the reader | Scope beyond the question |
| PR / Git flow | Spec, rollout, metric | Eval plan, offline then online | Draft, cut, read aloud | Method, result, limits |

Then this is the one to understand the problem:

I want you to go into the problem statement and I want you to basically tell me what we you think you understand we should do, what we shouldn't do. What the things what over engineering is, what nitpicky is, what a principal engineer should do, what are really smart things and we could do, but before we even go into that let's just understand the problem statement what are the things that where the places where we can go beyond where the definition of what they are saying allows us to go beyond where the places where we should follow that strictly because it's a very hard rule to follow and going over that will actually be bad and make it worse. Look into that and then give me context on that.

I need to understand I need to understand the full issue that we're being asked to do. You need to make sure that you take into consideration what is the timeline, what is sensible to do within that timeline what we shouldn't do while operating this inside VS Code. So what are things that we should definitely what are tools that we should definitely use look at all the things available should we dockerize should we not dockerize should we put this into a markdown file should we do all of these things that are required or not, like, think about every process and decide what that is, and give me the problem statement. So we understand exactly what we're being asked to do so that by the time that we start building, there's nothing that's left to thought or not understood properly or misunderstood.

With this problem, I'm giving you a ticket from a company. This is a large scale company. So I want you to understand exactly what the ticket is about, what it is and what it isn't. What is over engineering and what isn't. What things that do I have to set up meetings with my manager or whoever else in the company, maybe some other team, product team. Whatever to get some clarification on that is really a principal engineer would do and why, but also the things that I should be able to get by myself or infer by myself from either previous knowledge or maybe if it's something like finding out if we're using Argo CD or whatever tool set that we're using, that is really an important distinction in the solution. Maybe I should be able to find that by myself. So, give me that distinction in understanding the problem and the things that are left to gaps to understand.

Also, suggest any kind of extra meetings that are should set and why I should set those meetings and the objectives of that. It should be done in a way where, when you give me the rationale, if it is actually not necessary and I already have that information, I should be able to tell you that, make sure that this really understands the tickets and preps me for the tickets and everything that is necessary, all the context that is necessary. Where if all if everything is answered, then we should have all the context necessary to do that task. But if the task has already has all the context that is necessary to do it, then we can also say that and say, we have everything we need, we can start building. So, look at that.

Also, let us also look for standards that maybe companies do differently. For example, maybe if somebody using alpine or distroless or something or if they're using hardened images these are all things that we should be checking for confirmation so that we understand the problem fully and understand our plan of approach to the problem with a very, very experienced engineer's perspective with a 20 year principal engineer that has experience working specifically for really, really large companies with really, really great processes and really, really high level experts, best practices that they follow.

Please, when you are given answers, make sure that you give suggested messages to the hiring manager. Make sure that you are given what the MRP, the PR, any kind of steps, the Git flow should look like, any kind of processes in what's in the process in as much detail as possible.

Make sure that we're also assessing that the questions we're asking are not something that are things that you can actually find by yourself. If it's something that you can find by yourself and a principal engineer would find by themselves. Let's get that. But if it's something that we definitely should clarify, let's also get that too. So please make sure that that's part of the assessment.

Is there anything that we can do without confirmation? And then maybe we can switch at a later point when we get confirmation. Maybe there's a part that we can switch easily to a new solution, but then we can still implement a good part of this work. Make sure that you understand that. Make that assessment. I want to make sure that it's not just going to be waiting for a response from a manager if there's actually something where we could have started still, regardless of the manager responding. And maybe when they do respond, then we can change it easily. But then we can still build most of the stuff. So let's kind of differentiate between the things we can build and the things that we can build now without clarification and the things that we can't or the things that we can do now without clarification and the things that we can't.

Make sure that you are also following standards of the best PRs. Make sure that you are looking for any kind of conventions that the company is following. Make sure that you are also assessing if the files that you're reading are actually the right files to read and your rationale for that.

Keep in mind that what we're working for a very big company in a production environment, this is a company that has a lot of scale, that has a lot of users, that is a company that's active that follows the standards that big companies follow. So whatever you're suggesting, make sure that you put that into context and make sure that it aligns with the best of the engineers and best of tactics that would be used in this sort of environment.

Looking for any kind of standards, conventions, best practices to follow and even things that make it better than the best practices with rationale. Make sure that you're looking at how secrets are handled. Make sure that you're looking at what the code already does. Make sure that you're looking at multiple strategies and picking the best with rationale. And why that is the best approach for that particular company with rationale from your analysis of the code base, make sure that you're looking at the right files. Give justification for why whatever files you're looking at are whatever are the pertinent files in this particular task, and that is all that is required to actually do the task fully. Make sure that you're looking at multiple repos and making sure that you have identified all the tasks required files required for this particular task. If the files, if there are any other files relevant, make sure that you're also looking into that and making sure that. If there's anything that where we should be taking into account that we're not, you are putting that into consideration.

---

## Add Your Context Here

Paste your ticket, problem statement, Slack messages, existing code references, or any other relevant information below this line:

```
[PASTE YOUR CONTEXT HERE]
```
