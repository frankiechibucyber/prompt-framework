# Ticket Problem Code

Use this prompt after the primer. Paste this along with your actual ticket, problem statement, or assessment instructions.

This prompt forces deep understanding before any code is written.

---

## The Prompt

I want you to go into the problem statement and tell me what you understand we should do, what we should not do, what over engineering looks like here, what is nitpicky, what a principal engineer would do, and what really smart additions we could make.

But before we go into that, let us just understand the problem statement. What are the places where we can go beyond? Where does the definition of what they are saying allow us to go beyond? Where are the places where we should follow strictly because it is a hard rule and going over that will actually make things worse?

Look into that and give me context on it.

I need to understand the full issue that we are being asked to do. Take into consideration what is the timeline, what is sensible to do within that timeline, and what we should not do.

What are the tools we should definitely use? Look at all the things available. Should we dockerize? Should we not? Should we put this into a markdown file? Think about every process and decide what makes sense.

Give me the problem statement so we understand exactly what we are being asked to do. By the time we start building, there should be nothing left to thought, nothing misunderstood.

I am giving you a ticket from a company. I want you to understand exactly what the ticket is about, what it is and what it is not. What is over engineering and what is not.

What things would I have to set up meetings with my manager or another team to get clarification on, and why would a principal engineer do that? But also, what things should I be able to get by myself or infer from previous knowledge? If it is something like finding out which deployment tool we are using, maybe I should be able to find that by myself. Give me that distinction.

Also suggest any extra meetings I should set and why. The objectives of those meetings. It should be done in a way where when you give me the rationale, if it is actually not necessary and I already have that information, I can tell you.

Make sure this really understands the ticket and preps me for it. Everything that is necessary, all the context that is necessary. If everything is answered, we should have all the context necessary to do that task. But if the task already has all the context necessary to do it, say that too. Say we have everything we need, we can start building.

Also look for standards that companies do differently. For example, if somebody is using alpine or distroless or hardened images, these are things we should check for confirmation so we understand the problem fully.

Give me your perspective as a 20 year principal engineer with experience working for really large companies with really great processes and high level experts and best practices.

When you give answers, give suggested messages to the hiring manager or whoever I would need to ask. Make sure you are giving what the PR, any kind of steps, the git flow should look like, any kind of processes, in as much detail as possible.

Make sure we are also assessing that the questions we are asking are not things we can actually find by ourselves. If something can be found by yourself and a principal engineer would find it themselves, let us get that. But if something definitely needs clarification, let us get that too.

Is there anything we can do without confirmation? Maybe we can switch to a new solution later when we get confirmation. Maybe there is a part we can switch easily, but we can still implement a good part of this work. Make that assessment. I do not want to be waiting for a response from a manager if there is something we could have started.

Differentiate between the things we can build now without clarification and the things we cannot.

Make sure you are following standards of the best PRs. Look for any conventions the company is following. Assess if the files you are reading are actually the right files to read and your rationale for that.

Keep in mind we are working for a very big company in a production environment. This is a company with a lot of scale, a lot of users, that follows the standards big companies follow. Whatever you are suggesting, put that into context and make sure it aligns with the best engineers and best tactics that would be used in this environment.

Look for any standards, conventions, best practices to follow and even things that make it better than best practices with rationale. Look at how secrets are handled. Look at what the code already does. Look at multiple strategies and pick the best with rationale. Give justification for why whatever files you are looking at are the pertinent files for this task.

---

## Add Your Context Here

Paste your ticket, problem statement, Slack messages, existing code references, or any other relevant information below this line:

```
[PASTE YOUR CONTEXT HERE]
```
