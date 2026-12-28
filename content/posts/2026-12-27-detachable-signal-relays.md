+++
title = "Detachable Signal relays: an old tablet that watches your agents"
date = 2026-12-28T10:00:00Z
slug = "detachable-signal-relays"
description = "The relay shows what the agents found and what they need, on a glanceable screen, while you stay passive."
draft = false

[taxonomies]
tags = ["ai-agents", "interfaces", "developer-tools", "old-hardware", "git"]

[extra]
featured = false
reading_time = 6
og_image = "images/detachable-relays/cover.png"
og_image_alt = "Detachable Signal Relays, part 1. An illustration of a card leaving a player window and landing on a second screen. The card asks: rerun clean, or roll back?"
author = "Zubin J"
+++

## The screen we were promised

In films, the interface for an AI is never the point. It is just there, and it looks finished. A glance tells the hero what is happening, and nobody squints at a log.

The real ones feel different. They feel handmade, and not in a good way. They feel unfinished, and the gap between what we imagined and what we have causes a quiet frustration.

> **Side story: the screen that looks finished (part 1 of 2).**
> The films did not just predict gadgets. They predicted how it would feel to use them, complete and calm. Most of what we use for AI today distributes content and pushes a company's product to the centre. That is our view, and we have not tried to prove it. This post is one handmade attempt to build the other thing. We will come back to whether it feels finished at the end.

So here is the thing we built.

An old tablet sits on a desk. It wakes. The header reads CODEX + CLAUDE. Cards start to arrive, one at a time, each saying what an agent found. The last card asks a question: rerun clean, or roll back?

<figure class="plate">
<video controls playsinline preload="none" width="1280" height="800" poster="/images/detachable-relays/demo-poster.jpg" aria-label="Demo clip, 55 seconds, no speech. Cards show Codex running tests while Claude renames the files they read. The tests fail, pass and fail. The clip ends on the question: rerun clean, or roll back?">
<source src="/images/detachable-relays/demo.mp4" type="video/mp4">
<a href="/images/detachable-relays/demo.mp4">Watch the demo clip (MP4, 9.6 MB)</a>
</video>
<figcaption>The demo clip, 55 seconds. Simulated stream, scripted agents.</figcaption>
</figure>

Everything in that demo is a simulated stream with scripted agents. No live Codex or Claude session feeds it. The clip says "simulated" from its first frame to its last. It was recorded in a desktop browser, not on the tablet. The rest of this post is about why it exists, and why an old tablet is enough.

## One folder, many writers

A personal computer used to hold one person's work. Now it holds that person, a few task agents, and long-running orchestrators, all writing into the same local folders at once. Nobody planned the local machine to be a scratch pad for work in progress. It became one anyway.

When many writers share a folder, things go wrong quietly. One agent switches the branch under another. Two edit the same file. A result is written before its check has finished. The damage often shows up later, far from its cause.

> **Side story: the workspace as a digital brain (part 1 of 2).**
> Think of the workspace as one thing, not a pile of folders. Call it a digital brain: a container that holds your thoughts, your ideas, and the memories your agents surface, in one place. Whatever watches the work and whatever shows it can both point at that one container. We will use that idea again when the screen comes off the desk.

<figure class="plate">
<a href="/images/detachable-relays/one-folder-many-writers.webp"><img src="/images/detachable-relays/one-folder-many-writers.webp" width="1600" height="720" loading="lazy" alt="Diagram of one shared folder with several writers: a person, task agents and an orchestrator."></a>
<figcaption>One folder, several writers.</figcaption>
</figure>

## The discovery is the signal

Everything that went wrong in that folder is written down somewhere. It is in the error codes and the logs. They are accurate, but a person cannot read them fast enough to act on them.

So the log is not what matters. A discovery is. By a discovery we mean the curated unit of attention: what happened, which agent reported it, the evidence trail, whether it is still open, and what a person can do about it.

<figure class="plate">
<a href="/images/detachable-relays/same-event-two-ways.webp"><img src="/images/detachable-relays/same-event-two-ways.webp" width="1780" height="598" loading="lazy" alt="One card from the simulated demo. The plain version reads: Fail, pass, fail. No code changed between the runs. The files they read did. Below it is the raw line the agent reported: events.batch.spec: fail, pass, fail."></a>
<figcaption>The same event two ways: the plain card, and the raw line under it. Simulated.</figcaption>
</figure>

> **Side story: the early sign (part 1 of 2).**
> Some discoveries are hidden until something looks for them. Here is how it could work. A monitor reads the event memories that agents leave behind, and it notices the early signs of a race condition before the blocker arrives. It writes a short narrative of how the race built up and the steps that led to it. If the fix is easy, like a merge conflict, it applies the fix and leaves the evidence behind as a memory trace. If the fix needs a person, it hands over. We come back to what happens then in the next section.

## When it needs a person

Some moments do need a human. In the demo, two agents reach the same file. A branch rule allows only one writer. One agent's push is held, and someone has to choose.

That is an interruption, and it is the moment worth a person's attention. Everything before it can happen without us.

<figure class="plate">
<a href="/images/detachable-relays/two-edits-one-file.webp"><img src="/images/detachable-relays/two-edits-one-file.webp" width="1600" height="900" loading="lazy" alt="Diagram of the demo's first act. Codex and Claude both rewrite the same lines of one file. A branch rule holds Claude's push, a card asks which branch keeps the file, and a scripted decision closes it."></a>
<figcaption>The branch rule: two writers, one file. Simulated.</figcaption>
</figure>

> **Side story: the early sign (part 2 of 2): the smoke test.**
> Here is an illustration, not a recorded event. A coding agent starts a smoke test, then keeps making code changes in parallel. The smoke test comes back with a GitHub or AWS token that needs refreshing. That is a landmine. If the person sees it in time, they can refresh the token in the background, and queue another smoke test just before the real run would have gone through. That is the opportunity. The turn is rescued without a blocker. The only difference was seeing the signal before the turn ended.

Who does the seeing? Not the agents, because they are busy. Something has to watch.

> **Side story: the monitor first (part 1 of 2).**
> A monitor is a process that watches the streams of partial results, and the smaller streams inside them, and turns them into insight. It is useful before any screen exists. It is the thing that notices an agent has stopped and needs a person. Remember it: it will have the last word in this post.

## The relay is detachable

Now the screen. Programming already fills our screens, and they are crowded with bad design patterns. The answer is not a bigger dashboard on the same display. It is more surface.

So the player pops out of the browser. By default it listens on no port. A detachable relay is an optional second screen on another device. It connects, shows the moment, and calls for attention when someone needs to act.

<figure class="plate">
<a href="/images/detachable-relays/detach-the-player.webp"><img src="/images/detachable-relays/detach-the-player.webp" width="1920" height="1080" loading="lazy" alt="Three browser captures: the Detach player control, the player running in its own window, and the note the host page keeps, which says the player is detached."></a>
<figcaption>The Detach control and the pop-out player. Captured in a desktop browser, with the simulated stream.</figcaption>
</figure>

> **Side story: the workspace as a digital brain (part 2 of 2).**
> This is where the container from earlier pays off. The relay is a window onto the digital brain. The monitor watches the streams and finds the moments. The relay shows them. Three parts, kept separate: the brain holds, the monitor watches, the relay shows.

<figure class="plate">
<a href="/images/detachable-relays/three-parts.webp"><img src="/images/detachable-relays/three-parts.webp" width="1600" height="760" loading="lazy" alt="Diagram of the three parts: the digital brain holds, the monitor watches, the relay shows."></a>
<figcaption>The three parts: digital brain, monitor, relay.</figcaption>
</figure>

## Old hardware

The relay needs very little. It shows cards and calls for attention. That is why an old tablet is enough.

Our first target is a Fire HDX. In our first try, the receiver ran on it, slightly laggy. We have not measured speed, battery, or reliability yet, so this post makes no claim about them.

Floating, forgotten hardware can become a dedicated place for low-running tasks.

## What the screen is for

The outcome is simple. The relay shows what the agents found and what they need, on a glanceable screen, while you stay passive.

> **Side story: the monitor first (part 2 of 2).**
> Back to the monitor. Its last job is the one you see. When it catches a blocker, it explains it on the card in plain words: what led up to it, what it did about it, and what is left for you. The card is the monitor's narrative, shown where you can read it in a second.

> **Side story: the screen that looks finished (part 2 of 2).**
> At the start we said the real interfaces feel unfinished. A glance at this one should feel complete: one card, one question, nothing to decode. If it does, the gap has closed a little. And once connected hardware can post bulletins, the uses are open, and we will return to that at the end of the series.

<figure class="plate">
<a href="/images/detachable-relays/the-last-question.webp"><img src="/images/detachable-relays/the-last-question.webp" width="1800" height="1148" loading="lazy" alt="The demo's last card: Rerun clean, or roll back? Two answers can be picked, with the note: Pick the answer you would give. Nothing is sent."></a>
<figcaption>The final card. Simulated.</figcaption>
</figure>

The tablet goes back on the desk. The question for the comments: what would your old hardware watch for?

Next post: why the thing that watches can be small.
