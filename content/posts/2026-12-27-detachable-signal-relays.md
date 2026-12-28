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

At 11:52 on Sunday morning, December 13, three files went to the wrong place on my computer. Nothing complained.

<figure class="sketch record" aria-label="The git record of the mix-up">
<dl>
<div><dt>When</dt><dd>Sunday, December 13, 11:52</dd></div>
<div><dt>What</dt><dd>3 files, 279 new lines</dd></div>
<div><dt>Where</dt><dd>The branch of a different article</dd></div>
<div><dt>Who</dt><dd>Me and Claude</dd></div>
<div class="is-hot"><dt>Warnings</dt><dd>None</dd></div>
</dl>
</figure>

The files were a draft about how AI memory goes wrong. Yes, really. They should have gone to a branch of their own, which is a separate line of work that keeps one job from disturbing another. They landed on the branch of another article. The record carries two names: mine, and that of Claude, the AI assistant I was working with. It doesn't say which of us had the wrong article open.

The files were moved that same afternoon, and nothing was lost. The line I keep coming back to is the last one. Git, the tool that keeps these records, did exactly what it was told. It had no way of knowing that we were standing in the wrong room.

Now make the room busier. An AI agent is a program you give a job to, and then it gets on with it: it writes code, runs tests and saves files while you do something else. It also writes down every step. What it's bad at is picking the one moment that needs you, and tapping you on the shoulder.

I think that moment deserves a screen of its own. My bet is that an old tablet can do the job.

*There is one main road through this story, and there are four side quests, in boxes like the one below. Each one wanders off and comes back later with something the story needs.*

<aside class="quest" id="quest-1" aria-label="Side quest 1, first part">
<p class="quest-tag"><b>1</b> <span>Side quest leaves</span></p>
<p class="quest-title">The screen that looks finished</p>

In a film, the computer would have said something.

The hero glances at a screen and knows what is wrong. I can't remember a single one who had to scroll back through a wall of text to find out who moved the files.

For me, films didn't only imagine the gadgets. They imagined how it would feel to use them: complete, and calm. The real ones feel unfinished. Too many of them seem to be built to push content at me, or to keep a company's product in the middle of the picture. That's my opinion, and I haven't tried to prove it. But it left me with a question. What do the screens in films get right that ours get wrong?

<p class="quest-link"><a href="#quest-1-return">Comes back at the very end ↓</a></p>
</aside>

## The night shift

So I tried to build that screen. Here is one night on it.

Two agents, Codex and Claude, are working late on the same project, which is called harbor-api. The screen shows a single card.

<div class="relay-card">
<p class="relay-says">Relay linked</p>
<p>Codex + Claude in harbor-api. Quiet until they need you.</p>
</div>

*Relay* is my word for a screen like this one. For a while it does the best thing a screen can do, which is nothing.

Then Codex starts the tests. A test is a small program that checks whether another program still works, and this project has 412 of them. One fails. Codex runs them again, and the same test passes. So it runs them a third time.

<figure class="sketch" aria-label="The same test, run three times: fail, pass, fail">
<ol class="runs">
<li class="is-fail"><span>Run 1</span><b>Fail</b></li>
<li class="is-pass"><span>Run 2</span><b>Pass</b></li>
<li class="is-fail"><span>Run 3</span><b>Fail</b></li>
</ol>
<figcaption>Same test, same code. Nobody has touched it.</figcaption>
</figure>

That isn't supposed to happen. The same code should get the same answer, or there is no point in having a test.

The screen turns red. Then it asks you something.

<div class="relay-card is-question">
<p class="relay-says">Rerun clean, or roll back?</p>
<p>In other words: start the tests again on a separate, clean set of files? Or undo the last changes first?</p>
</div>

<figure class="plate">
<video controls playsinline preload="none" width="1280" height="800" poster="/images/detachable-relays/demo-poster.jpg" aria-label="Demo clip, 55 seconds, no speech. The relay links, then the picture falls into a new scene. Cards show Codex running tests while Claude renames the files they read. The tests fail, pass and fail. A red card says it is a race, not a bug. The clip ends on the question: rerun clean, or roll back?">
<source src="/images/detachable-relays/demo.mp4" type="video/mp4">
<a href="/images/detachable-relays/demo.mp4">Watch the demo clip (MP4, 9.6 MB)</a>
</video>
<figcaption>The night, in 55 seconds. Sound, no speech. Simulated: the agents follow a script. Recorded in a desktop browser.</figcaption>
</figure>

Before you write to me about harbor-api: it doesn't exist. The Sunday was real, but this night is a script. No real agent is connected to it, and the answer you pick goes nowhere. The clip says "simulated" from its first frame to its last, because a demo about trusting a screen should start by being honest about itself.

The mystery is a fair one, though. Why would the same test fail, pass and fail again, when nobody has changed the code?

## Two friends, one notebook

Start with the folder.

A computer used to hold one person's work. Mine now holds me, a few agents, and sometimes a long job that runs in the background. We all write to the same disk. Nobody planned it that way. It happened slowly, the way a kitchen table turns into a desk.

<figure class="sketch" aria-labelledby="fig-folder">
<div class="writers" role="table" aria-label="Who writes to what in one shared folder">
<div role="row" class="writers-head"><span role="columnheader">One folder</span><span role="columnheader">You</span><span role="columnheader">Agent A</span><span role="columnheader">Agent B</span><span role="columnheader">Long job</span></div>
<div role="row"><span role="rowheader">An article draft</span><i role="cell" class="on" aria-label="writes"></i><i role="cell" class="on" aria-label="writes"></i><i role="cell" aria-label="no"></i><i role="cell" aria-label="no"></i></div>
<div role="row"><span role="rowheader">A piece of code</span><i role="cell" aria-label="no"></i><i role="cell" class="on" aria-label="writes"></i><i role="cell" class="on" aria-label="writes"></i><i role="cell" aria-label="no"></i></div>
<div role="row"><span role="rowheader">The current branch</span><i role="cell" class="on" aria-label="writes"></i><i role="cell" aria-label="no"></i><i role="cell" class="on" aria-label="writes"></i><i role="cell" aria-label="no"></i></div>
<div role="row"><span role="rowheader">The finished build</span><i role="cell" aria-label="no"></i><i role="cell" aria-label="no"></i><i role="cell" aria-label="no"></i><i role="cell" class="on" aria-label="writes"></i></div>
</div>
<figcaption id="fig-folder">Four writers, one folder. Every row with two dots is an argument waiting to happen. A drawing of the idea, not a real event.</figcaption>
</figure>

If you have ever done a group project in one shared notebook, you already know what comes next. Our night has four problems, and each is harder to spot than the one before. I dropped you into the fourth.

<ol class="troubles">
<li><b>The same page</b><p>Both agents rewrite the same lines of the same file.</p><em>Git complains</em></li>
<li><b>The old copy</b><p>Claude is still checking its fix when Codex hands in a newer version of the project. Claude has been fixing an old copy, and <a href="https://git-scm.com/docs/git-push">taking its fix would wipe out what Codex just did</a>.</p><em>Git refuses</em></li>
<li><b>The same number</b><p>Both agents add a numbered step to the project's database, and both of them pick 42. The two files have different names.</p><em class="is-blind">Git sees nothing wrong</em></li>
<li><b>The moving words</b><p>One agent reads a set of files while the other is busy renaming them.</p><em class="is-blind">Git has no idea</em></li>
</ol>

So the fourth one is our mystery. Sera, the character who guides you through the demo, explains it like this:

> "Picture one friend reading the whole notebook aloud to check it, while the other is still changing the names on the page being read."

Codex was the friend reading aloud. Claude was the one changing the names.

<figure class="sketch" aria-label="What each test run met. Run 1 met half-renamed files and failed. Run 2 met complete files and passed. Run 3 met half-renamed files and failed, and then both agents were stopped.">
<ol class="runs runs-why">
<li class="is-fail"><span>Run 1</span><i>Files half renamed</i><b>Fail</b></li>
<li class="is-pass"><span>Run 2</span><i>Files complete</i><b>Pass</b></li>
<li class="is-fail"><span>Run 3</span><i>Files half renamed</i><b>Fail</b></li>
</ol>
<figcaption>The mystery, solved. Run 2 slipped in between two renames. After run 3, both agents were stopped. Simulated.</figcaption>
</figure>

Programmers call this a race condition: the result depends on who gets there first.

<p class="pull">Neither agent made a mistake. The trouble was in the space between them.</p>

Programmers reading this are probably shouting "worktrees" by now, and they have a point. A [worktree](https://git-scm.com/docs/git-worktree) gives each agent its own copy of the files, and [Claude Code's manual has a whole page about it](https://code.claude.com/docs/en/worktrees). It would have stopped this race. This post was written in one, set up on the afternoon of that same Sunday.

But separate copies don't help when two agents both pick number 42. Each copy looks perfectly fine, right up to the moment you put them together.

<aside class="quest" id="quest-2" aria-label="Side quest 2, first part">
<p class="quest-tag"><b>2</b> <span>Side quest leaves</span></p>
<p class="quest-title">The workspace as a digital brain</p>

Separate copies have another cost. They keep the agents out of each other's way, but they also keep what each agent knows in a separate place.

So picture the opposite. The agents work apart, but everything they learn ends up together. I call that place a digital brain: one container for your thoughts, your ideas and the memories your agents bring back from their work.

It's a grand name for something that is mostly a shared notebook. Keep it in mind, though. The answer to our mystery is about to turn up in two different diaries.

<p class="quest-link"><a href="#quest-2-return">Comes back when the screen moves ↓</a></p>
</aside>

## The log was telling the truth

Could you have solved it yourself? Every agent keeps a log, which is a diary of everything it does, so the clue must have been in there somewhere.

It was, but not where you would look first. Here is one moment from the demo, written twice. The big words are for you. The green line at the bottom is what the agent reported.

<figure class="plate">
<a href="/images/detachable-relays/same-event-two-ways.webp"><img src="/images/detachable-relays/same-event-two-ways.webp" width="1780" height="598" loading="lazy" alt="One card from the simulated demo. The plain version reads: Fail, pass, fail. No code changed between the runs. The files they read did. Below it is the raw line the agent reported: events.batch.spec: fail, pass, fail."></a>
<figcaption>One event, for a person and for the log. Simulated.</figcaption>
</figure>

The log says `fail, pass, fail`. Every word of it is true, and it sends you to the wrong place. A failed test makes you search the code for a mistake, and there is no mistake in the code. The card points you at the files instead.

The reason wasn't in Codex's diary at all. It was in Claude's, where it looked like an ordinary evening of renaming files. Each diary held one half of the story, and neither one mentioned that there was another half.

When somebody puts the halves together, I call the result a **discovery**. A line in a log tells you what one agent did. A discovery answers five questions.

<dl class="discovery">
<div><dt>What happened?</dt><dd>One test failed, passed and failed again. The code never changed.</dd></div>
<div><dt>Who reported it?</dt><dd>Codex, from its test run.</dd></div>
<div><dt>How do we know?</dt><dd>Claude was renaming the files that the test reads.</dd></div>
<div><dt>Is it still going on?</dt><dd>No. Both agents have been stopped.</dd></div>
<div><dt>What can you do?</dt><dd>Rerun on clean files, or roll the renaming back.</dd></div>
</dl>

That is what I want on the screen. The rest can stay in the diary.

<aside class="quest" id="quest-3" aria-label="Side quest 3, first part">
<p class="quest-tag"><b>3</b> <span>Side quest leaves</span></p>
<p class="quest-title">The early sign</p>

A discovery is even better when it arrives before the damage does.

Agents leave small notes behind while they work, a kind of memory. A program that reads those notes could spot trouble while it is still small: two agents heading for the same file, say, or something an agent needs that is about to run out. It would write down, step by step, how the trouble is building up.

If the fix is easy, the program makes it and leaves a note that says what it changed and why. If the fix needs a person, it stops and hands the decision over.

This is a design. I haven't built it yet, and nothing in the demo does it for real.

<p class="quest-link"><a href="#quest-3-return">Comes back in the next section ↓</a></p>
</aside>

## When it has to be you

Most problems don't need you. Agents run into small ones all day and sort them out alone, and I would rather not hear about each one.

Some can't be sorted out that way. Go back to the first problem on our list, the same page. That is how the night began, before the tests went strange.

<figure class="sketch" aria-label="Codex and Claude both rewrite lines 40 to 88 of api/events.ts. The project's rule is one writer per file, so Claude's version is held. The question left over is whose version stays.">
<ol class="steps">
<li><span>The clash</span><b>Codex and Claude rewrite the same lines</b><i>In api/events.ts</i></li>
<li><span>The rule</span><b>One writer per file</b><i>Claude's version waits</i></li>
<li class="is-hot"><span>The question</span><b>Whose version stays?</b><i>The rule doesn't say</i></li>
</ol>
<figcaption>How the night begins. Simulated.</figcaption>
</figure>

The rule did its job. Codex's version stays where it is, Claude's waits, and nothing is lost. But now Claude is stuck. The rule says there can only be one writer, and it doesn't say which one.

Whose work matters more depends on what the project is for, and that is for a person to say. This is the moment I would like to be interrupted for.

<aside class="quest quest-return" id="quest-3-return" aria-label="Side quest 3, second part">
<p class="quest-tag"><b>3</b> <span>Side quest returns</span></p>
<p class="quest-title">The early sign, caught in time</p>

Here is the other kind of trouble, where something runs out. It ends with a person too. I made it up, but programmers will recognize it.

An agent starts a smoke test, which is a quick check before the real thing, and keeps working while the check runs. The check comes back with bad news: the login it needs for an online service, like GitHub or AWS, has expired. That is a landmine. The agent won't step on it until the very end, when the real run needs the same login and everything stops.

But the bad news is already in the notes. If a program reads it and tells you now, the landmine turns into an opportunity. You renew the login while the agent works, the quick check runs again, and the real run no longer has that problem waiting for it.

<p class="quest-link"><a href="#quest-3">Where it started ↑</a></p>
</aside>

Somebody has to be looking, though, and it can't be the agents. Each of them is busy with its own work, which is how we got into this in the first place. What's missing is a program that isn't on the project at all, and only keeps an eye on the ones that are. I call it the **monitor**.

<aside class="quest" id="quest-4" aria-label="Side quest 4, first part">
<p class="quest-tag"><b>4</b> <span>Side quest leaves</span></p>
<p class="quest-title">The monitor first</p>

The monitor would read everything the agents produce, including the half-finished results, and turn it into something a person can use. It is also the program from side quest 3, the one that catches the early signs.

I would build it even without a screen, because it is the part that notices when an agent has stopped and is waiting for you. What should it say when it does?

<p class="quest-link"><a href="#quest-4-return">Comes back with the last card ↓</a></p>
</aside>

## Give it its own screen

Suppose the monitor has found something, and it needs you. Where should it say so?

The obvious place is the screen you are already looking at. It is also the most crowded place you own. A programmer's screen has an editor, a browser, a chat and a window full of logs on it, and all of them want something. One more box in the corner would be one more thing to ignore.

So I made the screen detachable. It lives in a small player, the kind that usually shows you a song or a video, except that this one shows what your agents are up to. Press *Detach*, and it leaves the page and floats in a window of its own.

<figure class="plate">
<a href="/images/detachable-relays/detach-the-player.webp"><img src="/images/detachable-relays/detach-the-player.webp" width="1956" height="1354" loading="lazy" alt="The player in its own window. The main card says: Unstable test run. A race, not a bug: the result depends on timing. Claude paused; Codex's run stopped. A row of buttons runs along the bottom."></a>
<figcaption>The player, detached, in a window of its own. A real capture of simulated agents.</figcaption>
</figure>

It can also move to another device entirely. That is why I call it a **relay**: it passes a message along and does nothing else. To make that work, your computer has to let the other device in, so it starts a small server, which is a program that other devices can connect to. It only does this when you ask for it. The basic player never opens that door.

A relay can't stop an agent, save a file or decide who wins. It shows you the moment and how things got there, and you give your answer at the computer where the agents are working. I like that limit. If somebody taps on it while I'm making coffee, the agents don't notice.

<aside class="quest quest-return" id="quest-2-return" aria-label="Side quest 2, second part">
<p class="quest-tag"><b>2</b> <span>Side quest returns</span></p>
<p class="quest-title">The digital brain puts the diaries together</p>

Remember the two diaries? Codex's said that the tests were failing, and Claude's said that it was renaming files. Neither one could solve the mystery alone.

In a digital brain, both would sit in the same place. The monitor could read them side by side and work out the answer, and the relay would only have to show it. That is why the screen can be so small, and why you could carry it into another room. The memory and the thinking stay behind.

<p class="quest-link"><a href="#quest-2">Where it started ↑</a></p>
</aside>

That makes three parts, and only one of them needs a screen.

<figure class="sketch" aria-label="Three parts. The digital brain keeps what the agents learn. The monitor reads it and finds the moment. The relay shows it to you.">
<ol class="steps">
<li><span>Digital brain</span><b>Keeps</b><i>what the agents learn</i></li>
<li><span>Monitor</span><b>Notices</b><i>the moment that needs you</i></li>
<li class="is-hot"><span>Relay</span><b>Shows</b><i>one card, on any screen</i></li>
</ol>
<figcaption>The whole idea. The monitor is a design, not a running program.</figcaption>
</figure>

The first two can stay where the work happens. The third only has to show a card, and almost anything with a screen can do that.

## The junk drawer

That is how the old tablet got into this story.

The idea isn't mine alone. In October, Tarek Sadi posted about [an old Kindle Fire turned into a command center for agents](https://www.linkedin.com/posts/saditarek_had-a-super-old-kindle-fire-in-my-junk-box-ugcPost-7518312780265979905-KfEn/). It showed which agents were active, what they were using and which of them needed attention. That post is what got me building.

My own test device is a Fire HDX 8.9, another old Amazon tablet. In October, an early version of the relay ran on it. The controls worked, and it felt slightly laggy. I haven't measured its speed, its battery or how long it keeps going, and the demo you saw above has only run in a desktop browser. So when the title says you need an old tablet, that is still a bet.

I still think it's a good bet. A tablet that is too slow to be your main screen has nothing else to do. Nobody sends it email. It can sit on the desk, do one job, and be ignored until it lights up.

Since I'm being honest about the tablet, here is the rest of it.

<dl class="status">
<div><dt>The player and its Detach button</dt><dd><b class="is-done">Works</b> In a desktop browser.</dd></div>
<div><dt>The relay on an old tablet</dt><dd><b class="is-part">Tried once</b> An early version, on one tablet, slightly laggy. Not measured.</dd></div>
<div><dt>The night in the demo</dt><dd><b class="is-part">Scripted</b> 24 events. Three of its four decisions are written in advance, and the last one is left open.</dd></div>
<div><dt>Listening to real agents</dt><dd><b class="is-part">Half built</b> The player can follow <a href="https://docs.knowguardai.com/retrieval-quality/">HotMem</a>, a memory store I also build. I have only tested that with a fake version of the store, and so far it counts what comes in and doesn't turn it into cards.</dd></div>
<div><dt>The monitor</dt><dd><b class="is-none">Not built</b> A design. Nothing I have running today can spot a race between two real agents.</dd></div>
</dl>

In short, I have a screen with a script playing on it, and no monitor behind it yet. The monitor is the harder half, and it's what the next part of this series is about.

## One card, one question

There is still a card on the screen, waiting.

<figure class="plate">
<a href="/images/detachable-relays/the-last-question.webp"><img src="/images/detachable-relays/the-last-question.webp" width="1800" height="1148" loading="lazy" alt="The demo's last card: Rerun clean, or roll back? Four holds, three decided. This one is yours. Two answers can be picked, with the note: Pick the answer you would give. Nothing is sent."></a>
<figcaption>The last card of the night. Simulated.</figcaption>
</figure>

The night had four problems, and each time Claude had to stop and wait until somebody decided. For the first three, the script made the choice so that the story could go on. The last time, Codex had to stop as well, and the script leaves the choice to you.

<div class="answers">
<div><b>Rerun clean</b><p>The tests get their own set of files, which nobody else is changing.</p></div>
<div><b>Roll back</b><p>Claude's renaming is undone. The old names return, and the tests run on those.</p></div>
</div>

Both would stop the race. Which one is better depends on what you need tonight, and that is why the card asks you.

<aside class="quest quest-return" id="quest-4-return" aria-label="Side quest 4, second part">
<p class="quest-tag"><b>4</b> <span>Side quest returns</span></p>
<p class="quest-title">The monitor gets the last word</p>

That card is what the monitor should say when it finds an agent waiting for you. In the demo, every card was written in advance. One day, the monitor would write them.

It would have to do what these cards do: tell you what led up to the problem, what has already been stopped, and what is left for you to decide. If it does that well, you will never think about the monitor at all.

<p class="quest-link"><a href="#quest-4">Where it started ↑</a></p>
</aside>

<aside class="quest quest-return" id="quest-1-return" aria-label="Side quest 1, second part">
<p class="quest-tag"><b>1</b> <span>Side quest returns</span></p>
<p class="quest-title">What the films got right</p>

So what do the screens in films get right? I think it's this: somebody has already done the reading for the hero. A scriptwriter decided what matters in that scene, and left everything else off the screen.

Real agents don't come with a scriptwriter. The monitor would have to be one. If it gets good enough that a glance at the card is all you need, the real thing will feel a little more finished. And if an old tablet turns out to be enough for that, other old devices could join in. The last post in this series will come back to that.

<p class="quest-link"><a href="#quest-1">Where it started ↑</a></p>
</aside>

On that Sunday in December, nobody got a card. There were three files in the wrong place, two names on the record, and a tool that saw nothing wrong with any of it. A small screen on the desk could have asked one question.

<div class="relay-card is-question">
<p class="relay-says">Did you mean to put this here?</p>
</div>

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
