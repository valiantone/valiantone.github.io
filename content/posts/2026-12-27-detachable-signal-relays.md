+++
title = "You don't need a bigger dashboard for your AI agents. You need an old tablet"
date = 2026-12-28T10:00:00Z
slug = "detachable-signal-relays"
description = "Coding agents write down everything they do. I wanted a screen that tells me the one part I need. It starts with a real mix-up on a Sunday morning, a test that can't make up its mind, and an old tablet."
draft = false

[taxonomies]
tags = ["ai-agents", "interfaces", "developer-tools", "old-hardware", "git"]

[extra]
featured = false
reading_time = 13
og_image = "images/detachable-relays/cover.png"
og_image_alt = "Detachable Signal Relays, part 1. An illustration of a card leaving a player window and landing on a second screen. The card asks: rerun clean, or roll back?"
author = "Zubin J"
+++

*Coding agents write down everything they do. I wanted a screen that tells me the one part I need.*

At 11:52 on the morning of Sunday, December 13, three files were saved to the wrong place on my computer.

The record of it is short. Three files, 279 lines, the draft of an article about how AI memory goes wrong. They should have had a branch of their own, which is a separate line of work inside a project, so that one job doesn't disturb another. They landed on the branch of a different article instead. The record carries two names: mine, and that of Claude, the AI assistant I was working with. It doesn't say which of us had the wrong article open.

The files were moved that same afternoon, and nothing was lost. But git, the tool that keeps these records, never saw a problem. It saved what it was told to save, in the place where we happened to be.

I keep coming back to that Sunday because it is such a small version of a bigger problem. AI agents are programs that you give a job to, and then they get on with it: they write code, run tests and save files while you do something else. They also write down every step they take. What they don't do is tap you on the shoulder at the one moment that needs you. I think that moment deserves a screen of its own, and my bet is that an old tablet can do the job.

This post is about that screen. It has one main story and four side quests, which sit in boxes like the one below. Each side quest leaves the path, and comes back later with something the story needs. If you skip them the first time, the story still works.

<aside class="quest quest-1" id="quest-1" aria-label="Side quest 1, first part">
<p class="quest-tag"><span>Side quest 1</span> <span>leaves here</span></p>
<p class="quest-title">The screen that looks finished</p>

In a film, the computer would have said something.

The AI in a film has a screen that is simply there, and it looks finished. The hero glances at it and knows what is wrong. I can't remember a single one who had to scroll back through a wall of text to find out who moved the files.

For me, films didn't only imagine the gadgets. They imagined how it would feel to use them: complete, and calm. The real ones feel unfinished. Too many of them seem to be built to push content at me, or to keep a company's product in the middle of the picture. That is my opinion, and I haven't tried to prove it. But it left me with a question. What do the screens in films get right that ours get wrong?

<p class="quest-link"><a href="#quest-1-return">The answer comes at the end: One card, one question ↓</a></p>
</aside>

## The night shift

So I tried to build that screen. The easiest way to explain it is to tell you about one night on it. It's my Sunday again, only bigger: more than one worker, one shared place, and nobody who notices when things go wrong.

Two agents, Codex and Claude, are working late on the same project. The screen shows a single card: *Relay linked. Codex + Claude in harbor-api. Quiet until they need you.* Harbor-api is the name of the project, and *relay* is my word for a screen like this one.

Then Codex starts the tests. A test is a small program that checks whether another program still works, and this project has 412 of them. One of them fails. Codex runs the tests again, and now the same one passes. It runs them a third time, and it fails.

Nobody has touched the code. That isn't supposed to happen. The whole point of a test is that the same code gets the same answer.

The screen turns red. Then it asks you a question: *Rerun clean, or roll back?* In other words, should the tests start again on a separate, clean set of files? Or should somebody undo the last changes first?

<figure class="fig-inline">
<video controls playsinline preload="none" width="1280" height="800" poster="/images/detachable-relays/demo-poster.jpg" aria-label="Demo clip, 55 seconds, no speech. The relay links, then the picture falls into a new scene. Cards show Codex running tests while Claude renames the files they read. The tests fail, pass and fail. A red card says it is a race, not a bug. The clip ends on the question: rerun clean, or roll back?">
<source src="/images/detachable-relays/demo.mp4" type="video/mp4">
<a href="/images/detachable-relays/demo.mp4">Watch the demo clip (MP4, 9.6 MB)</a>
</video>
<figcaption>The demo, 55 seconds, with sound and no speech. It is simulated: the agents follow a script. Recorded in a desktop browser.</figcaption>
</figure>

Before you write to me about harbor-api: it doesn't exist. The Sunday was real, but this night is a script. No real agent is connected to it, and the answer you pick goes nowhere. The clip says "simulated" from its first frame to its last, because a demo about trusting a screen should start by being honest about itself.

What the script does have is a good mystery. Why would the same test fail, pass and fail again, when nobody has changed the code?

## Two friends, one notebook

The answer starts with the folder the two agents share.

A computer used to hold one person's work. Mine now holds me, a few agents, and sometimes a long job that runs in the background. We all write to the same disk. Nobody planned it that way. It happened slowly, the way a kitchen table turns into a desk.

<figure class="fig-inline">
<div class="fig-art-wrap">
<img src="/images/detachable-relays/one-folder-many-writers.webp" width="1600" height="720" loading="lazy" alt="Diagram of one local folder with four writers: you, two task agents and an orchestrator, which is a program that runs long jobs. Three of the four items in the folder have two writers.">
</div>
<figcaption>Figure 1. One folder, four writers. A drawing of the idea, not a real event.</figcaption>
</figure>

If you have ever done a group project with one shared notebook, you already know what comes next. Our night actually has four problems, one after the other, and I dropped you into the last one. Here they are in order. Each is harder to spot than the one before.

1. **The same page.** Both agents rewrite the same lines of the same file. This is the easy one, because git notices it and complains.
2. **The old copy.** Claude is still checking its fix when Codex hands in a newer version of the project. Claude has been fixing an old copy. Git refuses to take the fix, because [taking it would wipe out what Codex just did](https://git-scm.com/docs/git-push).
3. **The same number.** Both agents add a numbered step to the project's database, and both of them pick number 42. The two files have different names, so git sees nothing wrong.
4. **The moving words.** One agent reads a set of files while the other is busy renaming them.

The fourth one is our mystery. Sera, the character who guides you through the demo, explains it like this: "Picture one friend reading the whole notebook aloud to check it, while the other is still changing the names on the page being read."

Codex was the friend reading aloud, and Claude was the one changing the names. The first and third time, Codex reached the files when they were only half renamed, so the test failed. After that third run, both agents were stopped. The second time, it happened to read them between two changes, so the test passed. Programmers call this a race condition. The result depends on who gets there first.

Neither agent made a mistake. Each of them did exactly the job it was given, and the trouble was in the space between them.

Programmers reading this are probably shouting "worktrees" by now, and they have a point. A [worktree](https://git-scm.com/docs/git-worktree) gives each agent its own copy of the files, and [Claude Code's manual has a whole page about it](https://code.claude.com/docs/en/worktrees). It would have stopped this race. This post was written in one, set up on the afternoon of that same Sunday. But separate copies don't help when two agents both pick number 42. Each copy looks perfectly fine, right up to the moment you put them together.

<aside class="quest quest-2" id="quest-2" aria-label="Side quest 2, first part">
<p class="quest-tag"><span>Side quest 2</span> <span>leaves here</span></p>
<p class="quest-title">The workspace as a digital brain</p>

Separate copies have another cost. They keep the agents out of each other's way, but they also keep what each agent knows in a separate place.

So picture the opposite. Let the agents work apart, but let everything they learn end up together. I call that place a digital brain: one container for your thoughts, your ideas and the memories your agents bring back from their work.

It sounds grand for something that is mostly a shared notebook. But keep it in mind for the next section, where the answer to our mystery turns out to be split between two diaries.

<p class="quest-link"><a href="#quest-2-return">It comes back when the screen moves: Give it its own screen ↓</a></p>
</aside>

## The log was telling the truth

Now that we know the answer, it's fair to ask whether you could have found it yourself. After all, every agent keeps a log, which is a diary of everything it does. The clue must have been in there somewhere.

It was, but not where you would look first. Here is the same moment from the demo, written in two ways.

<figure class="fig-inline">
<div class="fig-art-wrap">
<img src="/images/detachable-relays/same-event-two-ways.webp" width="1780" height="598" loading="lazy" alt="One card from the simulated demo. The plain version reads: Fail, pass, fail. No code changed between the runs. The files they read did. Below it is the raw line the agent reported: events.batch.spec: fail, pass, fail.">
</div>
<figcaption>Figure 2. One event, written twice. The card for people is on top, and the line from the log is under it. Simulated.</figcaption>
</figure>

The line at the bottom is the log: `fail, pass, fail`. Every word of it is true. It also sends you to the wrong place, because a failed test makes you search the code for a mistake, and there is no mistake in the code. The card on top describes the same event for a person. The code didn't change, it says, but the files did. Now you know where to look.

The reason for the failure wasn't in Codex's diary at all. It was in Claude's, where it looked like an ordinary evening of renaming files. Each diary held one half of the story. Put the halves side by side, and you get this:

<figure class="fig-inline">
<div class="fig-art-wrap">
<img src="/images/detachable-relays/how-it-happened.webp" width="1780" height="1046" loading="lazy" alt="The red alert card: Unstable test run. A race, not a bug: the result depends on timing. Under it is a drawing of three test runs. Run 1 met half-renamed files and failed. Run 2 met complete files and passed. Run 3 is stopped while the next rename is held.">
</div>
<figcaption>Figure 3. The mystery, solved. Runs 1 and 3 met half-renamed files. Run 2 fell between two renames. Simulated.</figcaption>
</figure>

I call this a **discovery**, to keep it apart from a line in a log. A discovery tells you five things: what happened, who reported it, how we know, whether it is still going on, and what you can do about it. That is what I want on the screen, and I'm happy to leave the rest in the diary.

<aside class="quest quest-3" id="quest-3" aria-label="Side quest 3, first part">
<p class="quest-tag"><span>Side quest 3</span> <span>leaves here</span></p>
<p class="quest-title">The early sign</p>

A discovery is even better when it arrives before the damage does. Here is how that could work.

Agents leave small notes behind while they work, a kind of memory. A program that reads those notes could spot trouble while it is still small: two agents heading for the same file, say, or something an agent needs that is about to run out. It would write down, step by step, how the trouble is building up.

If the fix is easy, the program makes it and leaves a note that says what it changed and why. If the fix needs a person, it stops and hands the decision over.

This is a design. I haven't built it yet, and nothing in the demo does it for real.

<p class="quest-link"><a href="#quest-3-return">It comes back in the next section: When it has to be you ↓</a></p>
</aside>

## When it has to be you

So a discovery tells you what is going on. The next question is whether it needs you at all.

Usually it doesn't. Agents run into small problems all day and sort them out alone, and I would rather not hear about each one. But some problems can't be sorted out that way. For a good example, go back to the first one on our list, the same page.

That is how the night began, before the tests went strange. Codex and Claude both rewrite the same part of the same file, and the project has a rule for that: one writer per file. So Claude's version is held back, and Codex's version stays where it is. Nothing is lost. But now Claude is stuck, because the rule says there can only be one writer. It doesn't say which one.

<figure class="fig-inline">
<div class="fig-art-wrap">
<img src="/images/detachable-relays/two-edits-one-file.webp" width="1600" height="900" loading="lazy" alt="Diagram of the demo's first act. Codex and Claude both rewrite lines 40 to 88 of api/events.ts. A branch rule holds Claude's push, a card asks which branch keeps the file, and a scripted decision closes it.">
</div>
<figcaption>Figure 4. How the night begins. The rule holds back Claude's push, which means handing in its work. It can't choose a winner. Simulated.</figcaption>
</figure>

The rule did its job. But whose work matters more depends on what the project is for, and that is for a person to say. This is the moment I would like to be interrupted for.

<aside class="quest quest-3 quest-return" id="quest-3-return" aria-label="Side quest 3, second part">
<p class="quest-tag"><span>Side quest 3</span> <span>comes back</span></p>
<p class="quest-title">The early sign, caught in time</p>

The last time we saw this side quest, a program was reading the agents' notes to spot trouble before it arrived. Here is the second kind of trouble, where something runs out. It also ends with a person. I made it up, but programmers will recognize it.

An agent starts a smoke test, which is a quick check before the real thing, and keeps working while the check runs. The check comes back with bad news: the login it needs for an online service, like GitHub or AWS, has expired. That is a landmine. The agent won't step on it until the very end, when the real run needs the same login and everything stops.

But the bad news is already in the notes. If a program reads it and tells you now, the landmine turns into an opportunity. You renew the login while the agent works, the quick check runs again, and the real run no longer has that problem waiting for it.

<p class="quest-link"><a href="#quest-3">Where it started: the early sign ↑</a></p>
</aside>

Somebody has to be looking, though, and it can't be the agents. Each of them is busy with its own work, which is how we got into this in the first place. What's missing is a program that isn't on the project at all, and only keeps an eye on the ones that are. I call it the monitor.

<aside class="quest quest-4" id="quest-4" aria-label="Side quest 4, first part">
<p class="quest-tag"><span>Side quest 4</span> <span>leaves here</span></p>
<p class="quest-title">The monitor first</p>

The monitor would read everything the agents produce, including the half-finished results, and turn it into something a person can use.

It is also the program from side quest 3, the one that reads the notes and catches the early signs.

I would build it even without a screen, because it is the part that notices when an agent has stopped and is waiting for you. What should it say when it does? That is the end of this side quest, and the end of the story.

<p class="quest-link"><a href="#quest-4-return">It comes back at the end: One card, one question ↓</a></p>
</aside>

## Give it its own screen

Suppose the monitor has found something, and it needs you. Where should it say so?

The obvious place is the screen you are already looking at. It is also the most crowded place you own. A programmer's screen has an editor, a browser, a chat and a window full of logs on it, and all of them want something. One more box in the corner would be one more thing to ignore.

So I made the screen detachable. It lives in a small player, the kind that usually shows you a song or a video, except that this one shows what your agents are up to. Press *Detach*, and it leaves the page and floats in a window of its own.

<figure class="fig-inline">
<div class="fig-art-wrap">
<img src="/images/detachable-relays/detach-the-player.webp" width="1920" height="1080" loading="lazy" alt="Three browser captures side by side: the Detach player control on the relay's host page, the player running in its own window, and the note the host page keeps, which says the player is detached and offers a button to reattach it.">
</div>
<figcaption>Figure 5. Detaching the player on my computer. The captures are real, and the agents in them are simulated.</figcaption>
</figure>

It can also move to another device entirely. That is why I call it a **relay**: it passes a message along and does nothing else. To make that work, your computer has to let the other device in, so it starts a small server, which is a program that other devices can connect to. It only does this when you ask for it. The basic player never opens that door.

A relay can't stop an agent, save a file or decide who wins. It shows you the moment and how things got there, and you give your answer at the computer where the agents are working. I like that limit. If somebody taps on it while I'm making coffee, the agents don't notice.

<aside class="quest quest-2 quest-return" id="quest-2-return" aria-label="Side quest 2, second part">
<p class="quest-tag"><span>Side quest 2</span> <span>comes back</span></p>
<p class="quest-title">The digital brain puts the diaries together</p>

Remember the two diaries? Codex's said that the tests were failing, and Claude's said that it was renaming files. Neither one could solve the mystery alone.

In a digital brain, both would sit in the same place. The monitor could read them side by side and work out the answer. The relay would only have to show it. That is why the screen can be so small, and why you could carry it into another room: the memory and the thinking stay behind.

<p class="quest-link"><a href="#quest-2">Where it started: the workspace as a digital brain ↑</a></p>
</aside>

<figure class="fig-inline">
<div class="fig-art-wrap">
<img src="/images/detachable-relays/three-parts.webp" width="1600" height="760" loading="lazy" alt="Diagram of three parts. Streams of agent output flow into a monitor. The monitor exchanges what it finds with the digital brain, which holds thoughts, ideas and agent memories. The relay connects to the brain and shows the moment.">
</div>
<figcaption>Figure 6. The three parts: the digital brain, the monitor and the relay. The monitor is a design, not a running program.</figcaption>
</figure>

Those are the three parts of the whole idea. One place keeps what the agents learn, and I call it the digital brain. One program, the monitor, reads it. One screen, the relay, shows you what it found.

The first two can stay where the work happens. The third only has to show a card, and almost anything with a screen can do that.

## The junk drawer

That is how the old tablet got into this story. The idea isn't mine alone. In October, Tarek Sadi posted about [an old Kindle Fire turned into a command center for agents](https://www.linkedin.com/posts/saditarek_had-a-super-old-kindle-fire-in-my-junk-box-ugcPost-7518312780265979905-KfEn/). It showed which agents were active, what they were using and which of them needed attention. That post is what got me building.

My own test device is a Fire HDX 8.9, another old Amazon tablet. In October, an early version of the relay ran on it. The controls worked, and it felt slightly laggy.

That is everything I know so far. I haven't measured its speed, its battery or how long it keeps going, and the demo you saw above has only run in a desktop browser. So when the title says you need an old tablet, that is still a bet.

I still think it's a good bet. A tablet that is too slow to be your main screen has nothing else to do. Nobody sends it email. It can sit on the desk, do one job, and be ignored until it lights up.

Since I'm being honest about the tablet, here is the rest of it.

| Part | Where it stands today |
|---|---|
| The player and its Detach button | Works, in a desktop browser |
| The relay on an old tablet | An early version ran on one tablet, slightly laggy. Not measured |
| The night in the demo | A script with 24 events. Three of its four decisions are written in advance, and the last one is left open |
| Listening to real agents | The player can follow [HotMem](https://docs.knowguardai.com/retrieval-quality/), a memory store I also build. I have only tested that with a fake version of the store, and so far it counts what comes in and doesn't turn it into cards |
| The monitor | A design. Nothing I have running today can spot a race between two real agents |

In short, I have a screen with a script playing on it, and no monitor behind it yet. The monitor is the harder half, and it's what the next part of this series is about.

## One card, one question

There is still a card on the screen, waiting for an answer.

<figure class="fig-inline">
<div class="fig-art-wrap">
<img src="/images/detachable-relays/the-last-question.webp" width="1920" height="1200" loading="lazy" alt="The demo's last card: Rerun clean, or roll back? Four holds, three decided. This one is yours. Two answers can be picked, with the note: Pick the answer you would give. Nothing is sent.">
</div>
<figcaption>Figure 7. The last card of the night. Simulated.</figcaption>
</figure>

The night had four problems, and each time Claude had to stop and wait until somebody decided. The last time, Codex had to stop as well. For the first three, the script made the choice so that the story could go on. For the last one it doesn't.

So what would you do? *Rerun clean* gives the tests their own set of files, which nobody else is changing. *Roll back* undoes Claude's renaming, so the old names return and the tests can run on those. Both would stop the race. Which one is better depends on what you need tonight, and that is why the card asks you.

That leaves two side quests to bring home.

<aside class="quest quest-4 quest-return" id="quest-4-return" aria-label="Side quest 4, second part">
<p class="quest-tag"><span>Side quest 4</span> <span>comes back</span></p>
<p class="quest-title">The monitor gets the last word</p>

This is what the monitor should say when it finds an agent waiting for you. In the demo, every card was written in advance. One day, the monitor would write them.

It would have to do what these cards do: tell you what led up to the problem, what has already been stopped, and what is left for you to decide. If it does that well, you will never think about the monitor at all.

<p class="quest-link"><a href="#quest-4">Where it started: the monitor first ↑</a></p>
</aside>

<aside class="quest quest-1 quest-return" id="quest-1-return" aria-label="Side quest 1, second part">
<p class="quest-tag"><span>Side quest 1</span> <span>comes back</span></p>
<p class="quest-title">What the films got right</p>

At the start I asked what the screens in films get right. I think it's this: somebody has already done the reading for the hero. A scriptwriter decided what matters in that scene, and left everything else off the screen.

Real agents don't come with a scriptwriter. The monitor would have to be one. If it gets good enough that a glance at the card is all you need, the real thing will feel a little more finished. And if an old tablet turns out to be enough for that, other old devices could join in. The last post in this series will come back to that.

<p class="quest-link"><a href="#quest-1">Where it started: the screen that looks finished ↑</a></p>
</aside>

On that Sunday in December, nobody got a card. There were three files in the wrong place, two names on the record, and a tool that saw nothing wrong with any of it. A small screen on the desk could have asked one question: *did you mean to put this here?*

There's probably a tablet in a drawer somewhere near you. What would you want it to ask?

*This is part 1 of a series. Next: why the thing that watches can be small.*

## Notes

- **The demo is simulated.** The agents, the project and the test results are scripted. The pictures of the player are real captures, taken in a desktop browser in December 2026.
- **The name.** The player is called LSD Mini Player. LSD stands for Lucid Streaming and Discovery. Yes, I know.
- **My AI assistant is in the cast.** I used Claude, made by Anthropic, to help build the demo and write this post. Claude is also one of the two agents in the script, and the one that gets held back all four times. Make of that what you like.
- **The mix-up on December 13 is real.** The time, the number of files and lines, and the two names come from the git record on my computer.

## Sources

1. Git. *git-push*, notes about fast-forwards. [Read the manual page](https://git-scm.com/docs/git-push)
2. Git. *git-worktree*. [Read the manual page](https://git-scm.com/docs/git-worktree)
3. Anthropic. *Run parallel sessions with worktrees*, Claude Code documentation. [Read the page](https://code.claude.com/docs/en/worktrees)
4. Tarek Sadi. Post about an old Kindle Fire as a command center for agents, October 2026. [See the post on LinkedIn](https://www.linkedin.com/posts/saditarek_had-a-super-old-kindle-fire-in-my-junk-box-ugcPost-7518312780265979905-KfEn/)
