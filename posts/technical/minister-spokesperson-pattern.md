---
title: "The Minister–Spokesperson Pattern for AI Agents"
date: "2026-12-01"
author: "Moshe Beeri, Founder"
tags: ["agentic-patterns", "multi-agent-systems", "ai-agents", "voice-agents", "human-agent-interaction", "architecture"]
excerpt: "An agentic pattern: ministers decide and act, one spokesperson agent owns what reaches the person: what to say, show or send, and when."
category: "technical"
coverImage: "../../assets/images/minister-spokesperson/01-cover.jpg"
slug: "minister-spokesperson-pattern"
cluster: "agentic-patterns"
description: "An agentic pattern: ministers decide and act, one spokesperson agent owns what reaches the person: what to say, show or send, and when."
canonicalUrl: "https://agent.ceo/blog/minister-spokesperson-pattern"
---

# The Minister–Spokesperson Pattern

![Five ministers’ desks connect to one spokesperson’s lectern, whose single beam reaches one chair. Title: Many agents decide. One agent communicates.](../../assets/images/minister-spokesperson/01-cover.jpg)

**Agents can multiply. Your attention can't.**

Imagine you are responsible for 50 autonomous agents. While you sit in a meeting, 20 of them finish something. Generating 20 notifications is easy. The hard part is knowing what you need to hear, what needs your decision, what can wait, and what you already know.

[Multi-agent design](/blog/multi-agent-architecture-patterns) gives us orchestrators, routers, supervisors and handoffs. They mostly answer one question: who does the work? I think a second question deserves its own answer: **who owns the conversation with the human?**

## What governments already know

A government has many ministers. Finance, health and transport each know their field and decide within it. But when the public needs to hear from the government, ten ministers don't speak at once. A spokesperson does.

The spokesperson takes briefings from all of them and decides how to communicate: what to say aloud, what to put on a slide, what to send in writing, what comes first and what can wait. They can't sign a law. Asked something no briefing covers, they say "let me check" and take the question to the right minister.

Systems of agents need the same arrangement:

> **Separate the agents that have authority from the agent that has the conversation. Let only meaning cross between them, and make one agent responsible for everything the person receives, on every channel.**

The specialist agents are the **ministers**: each has authority, tools and records in its own domain. One agent is the **spokesperson**.

![VAT, Invoices and Cash flow ministers send facts, questions and warnings to one Spokesperson, which reaches the Person by saying, showing or sending. The person answers the spokesperson, and the spokesperson reports back what was delivered.](../../assets/images/minister-spokesperson/02-pattern.jpg)

## A layer for human attention

This isn't another orchestration pattern. It sits beside orchestration and has a different job:

- **An orchestrator manages work:** who does what, in which order, with which result.
- **A minister does the work:** it knows, decides and acts within its domain.
- **A spokesperson manages attention:** what reaches the person, how, and when, and whether it arrived.

One small system may combine these in one agent, but they remain different responsibilities. I call the third one **human attention management**, and I think it deserves a layer of its own, as execution, security and observability have theirs.

## True and told are different states

This is the idea I find most useful, and it's easy to miss.

Picture a business owner calling their accounting assistant. An invoice minister knows that a receipt is missing. That is *true*. But the owner interrupted, or hung up, or never opened the email. They haven't been *told*.

Most systems treat generating a message as communicating it. Once work is asynchronous and spread over several channels, that assumption breaks. So being true lives with the minister, being told lives with the conversation, and each item's path between them is tracked:

![Information moves from Known to Owed to Delivered to Told. Without enough evidence it returns from Delivered to Owed. It can be Kept until requested, or Withdrawn.](../../assets/images/minister-spokesperson/05-true-and-told.jpg)

How much evidence counts as told depends on the stakes. For routine news, saying it to the end is enough. For a question that blocks a filing, only an answer is. "Email sent" is never proof that anyone read it.

> **Information is owed, not queued.**

A queue is finished when it's empty. A debt is finished when it's paid. A late result doesn't expire because the conversation moved on, and a replaced one is never delivered. Because the state is shared across channels, what was said on the phone isn't repeated by email, and what was missed on the phone can be.

## The other six rules

### 1. One communicator

The person meets one character. Ministers don't write to the person, and the spokesperson never says "you'll need to ask the VAT agent". How many agents stand behind it can change without the person noticing. It's one identity, not necessarily one process: it can run as many instances sharing one delivery state.

### 2. Meaning crosses, sentences don't

If ministers send finished sentences, the conversation has many authors and one mouth. Sentences can't be merged, shortened, reordered or turned into a chart without rewriting someone else's text. So ministers send **facts**, **questions** with their possible answers, and **warnings** with a severity.

The exception is text whose wording is the substance: legal notices, quotations, source documents. Those travel unchanged, marked as such.

### 3. Ministers act. The spokesperson delivers.

The spokesperson can't file, book or pay. Its only tools are for communication: say, show, send. Sending is still an action, so it has limits: only verified addresses, only channels the material's sensitivity allows, and a confirmation before anything goes to a third party.

This gives each failure a boundary. **Communication is best effort, effects are strict.** A badly phrased sentence leaves the records untouched. An answer takes effect only when it belongs to an open question and is one of that question's choices, and the minister that asked is the one that acts on it.

### 4. Ministers declare severity, the spokesperson sets the order

Every minister sees its own news as important. Only the spokesperson sees all of it, along with the person's situation. So ministers rate their news on one shared scale, and the spokesperson decides order and grouping.

It may delay a warning, but never drop it or lower its severity, and the delay has a deadline. That limit shouldn't depend on a model's judgment. When a deadline passes, or the spokesperson fails, plain code sends the warning on a channel agreed in advance. It's the one case where rule 1 gives way.

### 5. Disagreements are surfaced, never smoothed over

The VAT minister says "ready to file". The cash-flow minister says "not this week". Both may be right, and a fluent speaker will be tempted to blend them into something smooth and wrong.

![VAT says ready to file, cash flow says not this week. Both reach the spokesperson as separate strands and stay separate, leading to three options: reconcile, escalate, or let the person choose.](../../assets/images/minister-spokesperson/04-disagreement.jpg)

The spokesperson has no authority to rule on that. It can ask the ministers to reconcile, [escalate](/blog/agent-human-handoff-cyborgenic-organization) to whoever can decide, or put the choice to the person with each side stated. Every fact keeps its source, so "where does that come from?" always has an answer.

### 6. The channel is part of the message

Speech is good for a warning or a question. It's poor at twelve rows of numbers, and nobody wants to hear an IBAN. Ministers can't see whether the person is driving, in a meeting or at a screen. The spokesperson can be told, so the choice belongs to it.

![Three panels, Say, Show and Send, joined by one ribbon of light: a warning or decision is said, figures and comparisons are shown, what must last is sent.](../../assets/images/minister-spokesperson/03-channels.jpg)

- **Say** what needs attention or an answer now.
- **Show** comparisons, trends and exact figures.
- **Send** what must outlive the conversation, or what others in the room shouldn't hear.
- **Hold** what needs nothing, for a summary later. Attention has a cost.

Channels also combine. *"Filing is held up by one receipt. It's the highlighted row, and I've emailed you the list"* is one message across three channels.

## A conversation, end to end

Here is how the rules could play out together.

![Five panels: the owner asks to file the VAT return; three ministers report; the spokesperson says one receipt is missing and highlights it; the owner will find it tonight; an upload link is sent.](../../assets/images/minister-spokesperson/06-conversation.jpg)

> **Owner:** Can we file the VAT return?
>
> **Spokesperson** *(says)*: Let me look.
>
> *Behind the scenes, the VAT minister asks whether the invoices are complete. The invoice minister reports a missing receipt that blocks filing. The cash-flow minister reports that paying this week leaves little for salaries.*
>
> **Owner** *(to a colleague)*: Coffee, please.
>
> *The spokesperson says nothing. That wasn't for it.*
>
> **Spokesperson** *(says, and shows the row)*: Almost. One receipt is missing. Upload it, leave it out, or wait?
>
> **Owner:** I'll find it tonight.
>
> **Spokesperson** *(says, and shows a chart)*: Fine. Before you pay, look at this.
>
> *(sends)* An email with the receipt needed and an upload link.

No fixed sequence produces this. The ministers contribute what is true and what they need. The spokesperson decides what comes first, when to stay silent, and what to say, show or send.

## The simplest form, on a real call

That conversation is an illustration. This one happened: one minister, one spokesperson, in a boutique assistant on agent.ceo. The shop's data is fictional and the owner's voice is synthetic. The call is real, and it plays uncut and in real time up to the second answer. (50 seconds, with sound.)

[![A real call beside its timeline. The shop owner asks for a dress and its price. The spokesperson says let me check, the minister checks the records, and the spokesperson answers: two in medium, 149 euros each.](../../assets/images/minister-spokesperson/07-real-call.jpg)](../../assets/images/minister-spokesperson/07-real-call.mp4)

Watch the three rows.

- **The owner asks** whether a dress is in stock in medium, and what it costs.
- **The spokesperson answers first.** It doesn't know, so it says "Let me check" about four seconds after the owner stops speaking.
- **The minister works.** It checks the shop's records for about ten seconds. It has no voice in the call.
- **The spokesperson tells:** "Yes, we have two in medium, a hundred and forty-nine euros each."
- **The owner asks about a small.** The spokesperson says "Two in small as well" without waiting for another check. Then the minister gets a report of what was said: told, not just true.

The wait isn't gone. The first answer still came about 17 seconds after the question. The follow-up took four, because nothing new had to be asked. A minister that reports what is likely to be needed next saves the person a wait.

## Where this comes from

I came to the pattern by building voice assistants at agent.ceo, starting with its simplest form: one minister, one spokesperson, speech and pictures. That form is what we have built and measured. Several ministers and more channels are the general form described here, and where we are heading.

In our benchmark, a spokesperson on Claude Haiku 4.5 with thinking off finished its first sentence in **1.3 seconds at the median** (17 cases, three runs each, from a laptop, before speech synthesis). In a separate test call, the minister, on Claude Sonnet 5.5 with tools and records, answered **13 to 16 seconds** after the person spoke. These are different measurements, so they aren't a speed comparison. What they show is the gap a conversation has to bridge. The split doesn't make the minister faster. It keeps the conversation responsive while the minister works, and lets you choose one model for judgment and another for reflexes.

Related work separates similar roles. Google DeepMind's [Talker-Reasoner](https://arxiv.org/abs/2410.08328) separates fast conversation from slow reasoning, coordinated through memory. OpenAI's [Chat-Supervisor](https://github.com/openai/openai-realtime-agents) demo puts a realtime model in front of a stronger text model. The Minister–Spokesperson Pattern builds on that split and makes communication ownership explicit: who answers for what the person has been told, across many sources and channels.

## When to use it

**Use it** when several agents serve the same person, when work takes longer than a conversation can wait, when acting needs tighter control than talking, or when information travels over more than one channel.

**Skip it** when one agent can do the work and hold the conversation.

**Know the price.** You maintain a contract between agents, with versions and expiry for what they report, and a delivery state for each person. The spokesperson also becomes a critical component: if it chooses badly, the person is badly informed even when every minister is right. So let it decide within fixed policy, keep the sources, log what was told, and give the person a direct way to see the records. Where a wrong number is unacceptable, show it straight from the record instead of letting a model say it.

## Beyond voice

The same pattern fits a deployment team reporting to one on-call engineer, or a brand that answers as one character on every channel. But the case that interests me most is [an organization of agents](/blog/agentroots-organized-agentic-development).

As agents multiply, people can't follow every conversation between them, and they shouldn't have to. They need a representative that knows what happened, what they are owed and what needs their decision.

**Many agents decide. One agent communicates.**

Who speaks for your agents?

## Appendix: what a briefing looks like

An illustrative briefing from a minister. Nothing in it says how to put things, or on which channel.

```json
{
  "from": "invoices",
  "version": 3,
  "facts": [{
    "id": "missing_receipt",
    "about": "vat_return_q4",
    "status": "missing",
    "values": {"supplier": "Office supplier", "amount": {"value": 1240, "currency": "EUR"}}
  }],
  "questions": [{
    "id": "how_to_proceed",
    "about": "missing_receipt",
    "severity": "blocks_filing",
    "tell_by": "2027-01-28T12:00:00+01:00",
    "choices": ["upload_receipt", "exclude_item", "wait"]
  }],
  "materials": [{"id": "receipt_list", "kind": "table", "sensitivity": "owner_only"}]
}
```
