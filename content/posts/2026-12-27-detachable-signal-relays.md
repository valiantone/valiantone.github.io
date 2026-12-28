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
reading_time = 10
og_image = "images/detachable-relays/cover.png"
og_image_alt = "Detachable Signal Relays, part 1. An illustration of a card leaving a player window and landing on a second screen. The card asks: rerun clean, or roll back?"
author = "Zubin J"
mirror = ["substack"]
+++

## The screen we were promised

In films, the interface for an AI is never the point. It is just there, and it looks finished. A glance tells the hero what is happening, and nobody squints at a log.

The real ones feel different. They feel handmade, and not in a good way. They feel unfinished, and the gap between what we imagined and what we have causes a quiet frustration.

<aside class="side-story" id="finished-screen-1" aria-labelledby="finished-screen-1-title">
<img src="/images/detachable-relays/finished-screen-1.webp" width="800" height="800" loading="lazy" alt="A screen that is only half built. The left side is finished. The right side is a dashed outline, and its tiles float away.">
<div>
<p class="side-story-label"><b>Side story</b><span>Part 1 of 2</span></p>
<h3 id="finished-screen-1-title">The screen that looks finished</h3>
<p class="side-story-text">The films did not just predict gadgets. They predicted how it would feel to use them, complete and calm. Most of what we use for AI today distributes content and pushes a company's product to the centre. That is our view, and we have not tried to prove it. This post is one handmade attempt to build the other thing. We will come back to whether it feels finished at the end.</p>
<p class="side-story-link"><a href="#finished-screen-2">Jump to part 2</a></p>
</div>
</aside>

So here is the thing we built.

An old tablet sits on a desk. It wakes. The header reads CODEX + CLAUDE. Cards start to arrive, one at a time, each saying what an agent found. The last card asks a question: rerun clean, or roll back?

<figure class="plate">
<video controls playsinline preload="none" width="1280" height="800" poster="/images/detachable-relays/demo-poster.jpg" aria-label="Demo clip, 55 seconds, no speech. Cards show Codex running tests while Claude renames the files they read. The tests fail, pass and fail. The clip ends on the question: rerun clean, or roll back?">
<source src="/images/detachable-relays/demo.mp4" type="video/mp4">
<a href="/images/detachable-relays/demo.mp4">Watch the demo clip (MP4, 9.6 MB)</a>
</video>
<figcaption>The demo clip, 55 seconds. Simulated stream, scripted agents.</figcaption>
</figure>

Here is what you just watched, a little slower.

It is late. Codex is checking the whole project, which means running 412 tests. A test is a small program that asks one question: does this still work? One of them fails. That happens. Codex runs it again, and this time it passes.

Good news, then. Except that Codex runs it a third time, and it fails.

Nobody has touched the code. That is the strange part. The whole point of a test is that the same code gets the same answer, and this one has given two answers in three runs. If you have ever had a bike that rattles all week and goes silent the moment you reach the repair shop, you know the feeling. The fault is real. It just will not hold still while you look at it.

The screen turns red. Codex stops. Claude, working on the same project, stops too. Then the last card comes up, and nobody moves, because the question on it is not for either of them. It is for you.

Keep that test in mind. We will come back to why it could not make up its mind.

Everything in that demo is a simulated stream with scripted agents. No live Codex or Claude session feeds it. The clip says "simulated" from its first frame to its last. It was recorded in a desktop browser, not on the tablet. The rest of this post is about why it exists, and why an old tablet is enough.

## One folder, many writers

A personal computer used to hold one person's work. Now it holds that person, a few task agents, and long-running orchestrators, all writing into the same local folders at once. Nobody planned the local machine to be a scratch pad for work in progress. It became one anyway.

When many writers share a folder, things go wrong quietly. One agent switches the branch under another. Two edit the same file. A result is written before its check has finished. The damage often shows up later, far from its cause.

It has already happened to us. On Sunday 13 December, at 11:52 in the morning, the draft of one article was saved into the branch of another. A branch is a separate line of work, kept apart so that one job cannot disturb the next. There were three files, 279 lines in all, and nothing was wrong with any of them. They were just in the wrong room.

Git, the tool that keeps the record, did not complain. It had no reason to. It was asked to save three files, and it saved three files. It noted the time to the second. It did not note that anything was odd.

We moved the draft to a branch of its own that same afternoon, and nothing was lost. But when we went back to see how it had happened, the record could only take us so far. It carries two names, a person's and an agent's. It does not say which of them had the wrong branch open.

That was one draft, on one quiet Sunday, with somebody there to notice. Now fill the folder with writers and leave it running all night.

<aside class="side-story" id="digital-brain-1" aria-labelledby="digital-brain-1-title">
<img src="/images/detachable-relays/digital-brain-1.webp" width="800" height="800" loading="lazy" alt="Four loose pieces in different shapes and colours float above a box. The box has an empty slot for each one.">
<div>
<p class="side-story-label"><b>Side story</b><span>Part 1 of 2</span></p>
<h3 id="digital-brain-1-title">The workspace as a digital brain</h3>
<p class="side-story-text">Think of the workspace as one thing, not a pile of folders. Call it a digital brain: a container that holds your thoughts, your ideas, and the memories your agents surface, in one place. Whatever watches the work and whatever shows it can both point at that one container. We will use that idea again when the screen comes off the desk.</p>
<p class="side-story-link"><a href="#digital-brain-2">Jump to part 2</a></p>
</div>
</aside>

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

This is the test from the beginning, the one that could not make up its mind. The raw line says *fail, pass, fail*. Every word of it is true, and it sends you to the wrong place. A failing test makes you search the code for a mistake, and there is no mistake in the code.

The other half of the answer was in the other agent's log. While Codex was running the tests, Claude was renaming the files those tests read. In Claude's log, that looks like an ordinary evening of tidying up.

Picture two friends sharing one notebook. One is reading it aloud to check it. The other is still changing the names on the page. Twice, the reader reaches the page in the middle of a change and stumbles. Once, by pure luck, the page happens to be complete. Programmers call this a race condition: the result depends on who gets there first.

Neither agent made a mistake. Codex knew that the test kept failing. Claude knew that the files were changing. Each of them held half of the answer, and neither knew that there was another half. Put the two side by side and the mystery is over in a sentence. That sentence is the card.

<aside class="side-story" id="early-sign-1" aria-labelledby="early-sign-1-title">
<img src="/images/detachable-relays/early-sign-1.webp" width="800" height="800" loading="lazy" alt="Five calm streams run side by side. One of them has a small ripple in it.">
<div>
<p class="side-story-label"><b>Side story</b><span>Part 1 of 2</span></p>
<h3 id="early-sign-1-title">The early sign</h3>
<p class="side-story-text">Some discoveries are hidden until something looks for them. Here is how it could work. A monitor reads the event memories that agents leave behind, and it notices the early signs of a race condition before the blocker arrives. It writes a short narrative of how the race built up and the steps that led to it. If the fix is easy, like a merge conflict, it applies the fix and leaves the evidence behind as a memory trace. If the fix needs a person, it hands over. We come back to what happens then in the next section.</p>
<p class="side-story-link"><a href="#early-sign-2">Jump to part 2</a></p>
</div>
</aside>

## When it needs a person

Some moments do need a human. In the demo, two agents reach the same file. A branch rule allows only one writer. One agent's push is held, and someone has to choose.

That is an interruption, and it is the moment worth a person's attention. Everything before it can happen without us.

<figure class="plate">
<a href="/images/detachable-relays/two-edits-one-file.webp"><img src="/images/detachable-relays/two-edits-one-file.webp" width="1600" height="900" loading="lazy" alt="Diagram of the demo's first act. Codex and Claude both rewrite the same lines of one file. A branch rule holds Claude's push, a card asks which branch keeps the file, and a scripted decision closes it."></a>
<figcaption>The branch rule: two writers, one file. Simulated.</figcaption>
</figure>

<aside class="side-story" id="early-sign-2" aria-labelledby="early-sign-2-title">
<img src="/images/detachable-relays/early-sign-2.webp" width="800" height="800" loading="lazy" alt="A ripple is held inside a bright ring, just before it reaches a red mine. A second path goes safely around the mine.">
<div>
<p class="side-story-label"><b>Side story</b><span>Part 2 of 2</span></p>
<h3 id="early-sign-2-title">The early sign: the smoke test</h3>
<p class="side-story-text">Here is an illustration, not a recorded event. A coding agent starts a smoke test, then keeps making code changes in parallel. The smoke test comes back with a GitHub or AWS token that needs refreshing. That is a landmine. If the person sees it in time, they can refresh the token in the background, and queue another smoke test just before the real run would have gone through. That is the opportunity. The turn is rescued without a blocker. The only difference was seeing the signal before the turn ended.</p>
<p class="side-story-link"><a href="#early-sign-1">Back to part 1</a></p>
</div>
</aside>

Who does the seeing? Not the agents, because they are busy. Something has to watch.

<aside class="side-story" id="monitor-first-1" aria-labelledby="monitor-first-1-title">
<img src="/images/detachable-relays/monitor-first-1.webp" width="800" height="800" loading="lazy" alt="A small light hangs above many streams and shines down on them. One stream has stopped inside the light.">
<div>
<p class="side-story-label"><b>Side story</b><span>Part 1 of 2</span></p>
<h3 id="monitor-first-1-title">The monitor first</h3>
<p class="side-story-text">A monitor is a process that watches the streams of partial results, and the smaller streams inside them, and turns them into insight. It is useful before any screen exists. It is the thing that notices an agent has stopped and needs a person. Remember it: it will have the last word in this post.</p>
<p class="side-story-link"><a href="#monitor-first-2">Jump to part 2</a></p>
</div>
</aside>

## The relay is detachable

Now the screen. Programming already fills our screens, and they are crowded with bad design patterns. The answer is not a bigger dashboard on the same display. It is more surface.

So the player pops out of the browser. By default it listens on no port. A detachable relay is an optional second screen on another device. It connects, shows the moment, and calls for attention when someone needs to act.

<figure class="plate">
<a href="/images/detachable-relays/detach-the-player.webp"><img src="/images/detachable-relays/detach-the-player.webp" width="1920" height="1080" loading="lazy" alt="Three browser captures: the Detach player control, the player running in its own window, and the note the host page keeps, which says the player is detached."></a>
<figcaption>The Detach control and the pop-out player. Captured in a desktop browser, with the simulated stream.</figcaption>
</figure>

<aside class="side-story" id="digital-brain-2" aria-labelledby="digital-brain-2-title">
<img src="/images/detachable-relays/digital-brain-2.webp" width="800" height="800" loading="lazy" alt="The same box with all four pieces in their slots. Light rises from the box.">
<div>
<p class="side-story-label"><b>Side story</b><span>Part 2 of 2</span></p>
<h3 id="digital-brain-2-title">The workspace as a digital brain</h3>
<p class="side-story-text">This is where the container from earlier pays off. The relay is a window onto the digital brain. The monitor watches the streams and finds the moments. The relay shows them. Three parts, kept separate: the brain holds, the monitor watches, the relay shows.</p>
<p class="side-story-link"><a href="#digital-brain-1">Back to part 1</a></p>
</div>
</aside>

<figure class="plate">
<a href="/images/detachable-relays/three-parts.webp"><img src="/images/detachable-relays/three-parts.webp" width="1600" height="760" loading="lazy" alt="Diagram of the three parts: the digital brain holds, the monitor watches, the relay shows."></a>
<figcaption>The three parts: digital brain, monitor, relay.</figcaption>
</figure>

## Old hardware

The relay needs very little. It shows cards and calls for attention. That is why an old tablet is enough.

You may well have one. It is in a drawer, under a charger that no longer fits anything. It was somebody's favourite thing once. Then it got slow, a newer one arrived, and nobody had the heart to throw it away.

The idea of putting one back to work is not ours alone. In October, Tarek Sadi showed [an old Kindle Fire from the junk box, turned into a command centre for agents](https://www.linkedin.com/posts/saditarek_had-a-super-old-kindle-fire-in-my-junk-box-ugcPost-7518312780265979905-KfEn/). That post is what set us off.

What we like about a forgotten tablet is that nothing else is competing for it. No email arrives on it. Nobody is halfway through a film. It can sit on the desk, stay quiet all day, and earn its place in the one minute when it lights up.

Our first target is a Fire HDX. In our first try, the receiver ran on it, slightly laggy. We have not measured speed, battery, or reliability yet, so this post makes no claim about them.

Floating, forgotten hardware can become a dedicated place for low-running tasks.

Before we finish, here is what is real today. The player works in a desktop browser, and so does the control that detaches it. An early version of the relay has run on one old tablet. The night you watched is a script. The monitor, the part that would notice all of this for real, is still a design. Nothing we run today can catch two real agents in a race.

So what we have is a screen with a story playing on it. It shows what the screen should say. The next job is to build the thing that says it.

## What the screen is for

The outcome is simple. The relay shows what the agents found and what they need, on a glanceable screen, while you stay passive.

<aside class="side-story" id="monitor-first-2" aria-labelledby="monitor-first-2-title">
<img src="/images/detachable-relays/monitor-first-2.webp" width="800" height="800" loading="lazy" alt="The same light now shines on one clear card. The card has three lines: what happened, what was done, and what is left.">
<div>
<p class="side-story-label"><b>Side story</b><span>Part 2 of 2</span></p>
<h3 id="monitor-first-2-title">The monitor first</h3>
<p class="side-story-text">Back to the monitor. Its last job is the one you see. When it catches a blocker, it explains it on the card in plain words: what led up to it, what it did about it, and what is left for you. The card is the monitor's narrative, shown where you can read it in a second.</p>
<p class="side-story-link"><a href="#monitor-first-1">Back to part 1</a></p>
</div>
</aside>

On our night, what is left for you fits into one question: rerun clean, or roll back? To rerun clean is to give the tests their own set of files, which nobody else is changing. To roll back is to undo the renaming first. Either one ends the race. Which is better depends on what you need tonight, and no log can tell you that.

<aside class="side-story" id="finished-screen-2" aria-labelledby="finished-screen-2-title">
<img src="/images/detachable-relays/finished-screen-2.webp" width="800" height="800" loading="lazy" alt="The same screen, now complete. It shows one card with one question mark and two answers.">
<div>
<p class="side-story-label"><b>Side story</b><span>Part 2 of 2</span></p>
<h3 id="finished-screen-2-title">The screen that looks finished</h3>
<p class="side-story-text">At the start we said the real interfaces feel unfinished. A glance at this one should feel complete: one card, one question, nothing to decode. If it does, the gap has closed a little. And once connected hardware can post bulletins, the uses are open, and we will return to that at the end of the series.</p>
<p class="side-story-link"><a href="#finished-screen-1">Back to part 1</a></p>
</div>
</aside>

<figure class="plate">
<a href="/images/detachable-relays/the-last-question.webp"><img src="/images/detachable-relays/the-last-question.webp" width="1800" height="1148" loading="lazy" alt="The demo's last card: Rerun clean, or roll back? Two answers can be picked, with the note: Pick the answer you would give. Nothing is sent."></a>
<figcaption>The final card. Simulated.</figcaption>
</figure>

This is the first post in a series, and each of the others picks up something this one leaves open.

The screen needs something to do the watching. How small can that be and still be trusted? That one comes next. After it come the agents and daemons, the programs that work quietly in the background, and what they should be allowed to decide while you are not looking.

Then there is everything the agents remember. When the work is done and they are sitting there with nothing to do, is there anything in those memories worth waking you for? We are calling that post *Do agents dream of electric sheep?*, with apologies to Philip K. Dick.

And at the end we come back here, to this player and this tablet, to see what they have become.

The tablet goes back on the desk. The question for the comments: what would your old hardware watch for?

Next post: why the thing that watches can be small.
