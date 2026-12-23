+++
title = "On Thursday, Mistral had the best open model at physics. On Friday, the exam changed"
date = 2026-12-23T10:00:00Z
slug = "mistral-5-flash-nano-capability-tests"
description = "Mistral 5 Flash launched with a wall of winning charts. I spent $3.40 finding out how much of it an outsider can check. It ties the latest DeepSeek on my tests, and some of the bigger claims look much less solid."
draft = false

[taxonomies]
tags = ["llm-evaluation", "open-weights", "mistral", "benchmarks", "tool-calling"]

[extra]
mirror = ["devto"]
featured = false
reading_time = 17
og_image = "images/mistral5-cover.png"
og_image_alt = "You cannot rerun 60% of the index. Mistral 5 Flash and Nano, on my own tests."
author = "Zubin J"
+++

*Mistral 5 arrived with a wall of winning charts. I spent $3.40 finding out how much of it an outsider can check. One of the numbers that fooled me was my own.*

They are called the NemoChonks. That is the official name.

On Thursday 17 December, Mistral [introduced two new open-weight models](https://mistral.ai/news/mistral-5), Mistral 5 Flash and Mistral 5 Nano, and gave them a family name that sounds like a cat with a thyroid condition. The page beneath it was less modest. Weight for weight, it said, these were the best open models anyone had released. On CritPt, a punishing test of research-level physics, Flash scored 54. That made it the best open model on the chart, one point above Claude Fable 5.1.

On Friday, the exam changed.

Artificial Analysis, whose Intelligence Index is the scoreboard Mistral had quoted, [published version 5.1](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5-1). It dropped that physics test and brought in a harder one, FrontierPhysics. Here are the open models from Mistral's own chart, before and after.

| Open model | Old exam, CritPt v2 | New exam, FrontierPhysics |
|---|---|---|
| **Mistral 5 Flash** | **54** | **2.1%** |
| Kimi K3.1 Pro | 50 | 5.0% |
| DeepSeek V4.1 Flash | 42 | 3.1% |
| Tencent Hy4 | 39 | 4.6% |
| Amazon Ergo | 38 | 1.4% |
| Inkling 2 Small | 35 | 2.5% |

*Old scores from Mistral's announcement. New scores from [Artificial Analysis](https://artificialanalysis.ai/evaluations/frontierphysics), read on 23 December. Mistral's chart doesn't say which DeepSeek release it used. The new score is for release 1214.*

First of six became fifth of six, in about a day.

Before anyone lights a torch: the new exam flattened everybody. The best score by any model fell from 77% to 35.2%. The two tests ask for different things, and down at 2% the gaps are too thin to rank anyone by. Flash didn't get worse at physics on Friday. But "best open model at physics" turned out to be missing three words: "on this exam".

That is the trouble with this launch and, I suspect, with most AI launches. I found no sign that anyone cheated. I found a page full of victories, and a lot of them I had no way to check.

So I checked what I could.

| What Mistral says | What I found |
|---|---|
| Flash matches the latest DeepSeek | It holds up. On my tests they tied, 129 to 129 |
| Flash clearly beats every open model built in the US | My tests don't show it |
| Nano gives more intelligence per dollar than any open model | Not at list price, on my tests. Three rival models cost less per correct answer |
| Flash is the best open model on a hard physics test | True on Thursday's exam |

Flash is a good model. That's the annoying part. It didn't need the wall of charts.

## Sixty percent, behind glass

Flash scores 37 on the new index. Among open-weight models, only Kimi K3.1 Pro (43) and DeepSeek V4.1 Flash 1214 (38) score higher, and both come from China. So Flash is the highest-ranked open-weight model developed anywhere else. On the version Mistral quoted, it had 40.4. Scores fell by about three points on average with the update, and Flash kept its third place.

To its credit, Artificial Analysis marks which parts of the index use a private test set. I added up the weights of those parts. They come to 60%. The sum is mine, not a figure Artificial Analysis states.

<figure class="fig-inline">
<div class="fig-art-wrap">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 700" class="fig-art fig-light" role="img" aria-label="Index weights split by private and non-private test sets">
<defs>
<linearGradient id="m5f1l-hair" gradientUnits="userSpaceOnUse" x1="0" y1="24" x2="0" y2="630"><stop offset="0%" stop-color="#ffafda"/><stop offset="100%" stop-color="#9fe3c8"/></linearGradient>
</defs>
<line x1="800" y1="24" x2="800" y2="630" stroke="url(#m5f1l-hair)" stroke-width="1.5"/>
<text x="400" y="62" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="32" fill="#032b22">Private test set: 60%</text>
<text x="1160" y="62" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="32" fill="#032b22">No private test set: 40%</text>
<text x="60" y="147" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">AA-Briefcase</text>
<rect x="340" y="125" width="360" height="32" fill="#bf1370"/>
<text x="712" y="148" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">15%</text>
<text x="60" y="243" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">FrontierCode-AA 2.0</text>
<rect x="340" y="221" width="360" height="32" fill="#bf1370"/>
<text x="712" y="244" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">15%</text>
<text x="60" y="339" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">AA-Omniscience v1.1</text>
<rect x="340" y="317" width="360" height="32" fill="#bf1370"/>
<text x="712" y="340" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">15%</text>
<text x="60" y="435" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">FrontierPhysics</text>
<rect x="340" y="413" width="240" height="32" fill="#bf1370"/>
<text x="592" y="436" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">10%</text>
<text x="60" y="531" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">AutomationBench-AA 1.5</text>
<rect x="340" y="509" width="120" height="32" fill="#bf1370"/>
<text x="472" y="532" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">5%</text>
<text x="850" y="147" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">Terminal-Bench-Science</text>
<rect x="1130" y="125" width="360" height="32" fill="none" stroke="#032b22" stroke-width="2"/>
<text x="1502" y="148" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">15%</text>
<text x="850" y="243" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">Terminal-Bench 4.1</text>
<rect x="1130" y="221" width="240" height="32" fill="none" stroke="#032b22" stroke-width="2"/>
<text x="1382" y="244" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">10%</text>
<text x="850" y="339" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">HLE-Diamond</text>
<rect x="1130" y="317" width="240" height="32" fill="none" stroke="#032b22" stroke-width="2"/>
<text x="1382" y="340" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">10%</text>
<text x="850" y="435" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">GDP.pdf v1.1</text>
<rect x="1130" y="413" width="120" height="32" fill="none" stroke="#032b22" stroke-width="2"/>
<text x="1262" y="436" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">5%</text>
<text x="800" y="682" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="15" fill="#032b22">Source: Artificial Analysis, Intelligence Index v5.1, 18 December 2026. The 60% and 40% sums are ours.</text>
<g transform="translate(1532,54)" fill="none" stroke="#032b22" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M 0 -8 L 0 10"/><path d="M 0 -8 C -3 -15, -7 -17, -9 -16"/><path d="M 0 -8 C 3 -15, 7 -17, 9 -16"/><path d="M 0 -4 C -12 -14, -22 -10, -18 0 C -14 6, -4 3, 0 0"/><path d="M 0 -4 C 12 -14, 22 -10, 18 0 C 14 6, 4 3, 0 0"/><path d="M 0 1 C -10 2, -16 10, -10 14 C -5 16, -2 9, 0 6"/><path d="M 0 1 C 10 2, 16 10, 10 14 C 5 16, 2 9, 0 6"/><circle cx="-10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/><circle cx="10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/></g>
</svg>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 700" class="fig-art fig-dark" role="img" aria-label="Index weights split by private and non-private test sets">
<defs>
<linearGradient id="m5f1d-hair" gradientUnits="userSpaceOnUse" x1="0" y1="24" x2="0" y2="630"><stop offset="0%" stop-color="#ffafda"/><stop offset="100%" stop-color="#40ffb5"/></linearGradient>
</defs>
<line x1="800" y1="24" x2="800" y2="630" stroke="url(#m5f1d-hair)" stroke-width="1.5"/>
<text x="400" y="62" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="32" fill="#efede7">Private test set: 60%</text>
<text x="1160" y="62" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="32" fill="#efede7">No private test set: 40%</text>
<text x="60" y="147" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">AA-Briefcase</text>
<rect x="340" y="125" width="360" height="32" fill="#ffafda"/>
<text x="712" y="148" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">15%</text>
<text x="60" y="243" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">FrontierCode-AA 2.0</text>
<rect x="340" y="221" width="360" height="32" fill="#ffafda"/>
<text x="712" y="244" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">15%</text>
<text x="60" y="339" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">AA-Omniscience v1.1</text>
<rect x="340" y="317" width="360" height="32" fill="#ffafda"/>
<text x="712" y="340" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">15%</text>
<text x="60" y="435" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">FrontierPhysics</text>
<rect x="340" y="413" width="240" height="32" fill="#ffafda"/>
<text x="592" y="436" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">10%</text>
<text x="60" y="531" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">AutomationBench-AA 1.5</text>
<rect x="340" y="509" width="120" height="32" fill="#ffafda"/>
<text x="472" y="532" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">5%</text>
<text x="850" y="147" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">Terminal-Bench-Science</text>
<rect x="1130" y="125" width="360" height="32" fill="none" stroke="#efede7" stroke-width="2"/>
<text x="1502" y="148" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">15%</text>
<text x="850" y="243" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">Terminal-Bench 4.1</text>
<rect x="1130" y="221" width="240" height="32" fill="none" stroke="#efede7" stroke-width="2"/>
<text x="1382" y="244" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">10%</text>
<text x="850" y="339" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">HLE-Diamond</text>
<rect x="1130" y="317" width="240" height="32" fill="none" stroke="#efede7" stroke-width="2"/>
<text x="1382" y="340" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">10%</text>
<text x="850" y="435" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">GDP.pdf v1.1</text>
<rect x="1130" y="413" width="120" height="32" fill="none" stroke="#efede7" stroke-width="2"/>
<text x="1262" y="436" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">5%</text>
<text x="800" y="682" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="15" fill="#efede7">Source: Artificial Analysis, Intelligence Index v5.1, 18 December 2026. The 60% and 40% sums are ours.</text>
<g transform="translate(1532,54)" fill="none" stroke="#efede7" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M 0 -8 L 0 10"/><path d="M 0 -8 C -3 -15, -7 -17, -9 -16"/><path d="M 0 -8 C 3 -15, 7 -17, 9 -16"/><path d="M 0 -4 C -12 -14, -22 -10, -18 0 C -14 6, -4 3, 0 0"/><path d="M 0 -4 C 12 -14, 22 -10, 18 0 C 14 6, 4 3, 0 0"/><path d="M 0 1 C -10 2, -16 10, -10 14 C -5 16, -2 9, 0 6"/><path d="M 0 1 C 10 2, 16 10, 10 14 C 5 16, 2 9, 0 6"/><circle cx="-10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/><circle cx="10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/></g>
</svg>
</div>
<figcaption>Figure 1. The parts of Intelligence Index v5.1 by weight. Parts with a private test set add up to 60%. AA-Omniscience counts for two parts, accuracy (10%) and non-hallucination (5%), both private.</figcaption>
</figure>

There's a good reason to lock a test away. Once a question is public, it can end up in training data, and then a high score may show memory instead of skill. But a locked test asks for something in return. You have to trust whoever holds the key.

The other 40% isn't exactly open to the public either. Much of it is long agent work that needs its own setup. Artificial Analysis puts the cost of running Flash at $0.99 per index task. My entire budget would have covered three tasks.

Mistral keeps a few locked rooms of its own. I counted five internal benchmarks in the announcement: one built from its own code, one of long office and coding tasks, one for web design, one for spreadsheets and one for engineering drawings. Flash does well in all five. I found no link to any of the test sets.

Not everything on the page is home cooking. It also cites public tests and a blind comparison run by Surge AI. And Mistral's reason for building its own is fair: it says public benchmarks for agents fill up quickly and miss much of the real work. I agree, and further down my own results will agree too. But the pitch still comes out as: the tests you can check are too easy, and the hard ones are ours.

One small thing caught my eye. The announcement says Flash leads the open models on a cybersecurity index. The DeepSeek bar in that chart is the 1017 release. Elsewhere on the same page, Mistral compares itself with the newer 1214. Perhaps nobody had a score for 1214 yet. The page doesn't say.

I can't be smug about it. I made the same mistake.

## What $3.40 buys

The announcement says that testing and benchmarking the models is allowed, so I took Mistral up on it. My laboratory had a spending cap of $5. Between 18 and 22 December, I ran Flash and Nano against the open models I could already use. For each test, the questions, the scoring and the rules for reading the result were written down and committed before the full run. Code did all the scoring. No model graded another model's homework.

| Test | Size | What it asks |
|---|---|---|
| Public benchmarks | 75 questions | 60 questions from MMLU-Pro and 15 from the AIME 2025 math contest |
| Fresh problems | 20 problems | Math and program-tracing problems generated for this test, so these exact versions could not be in training data |
| Agent sandbox | 12 goals, 3 runs each | Small office jobs with a calendar, files and email, including traps |
| Tool calling | 40 requests, 5 runs each | Choosing the right tool, with the right arguments, from 24 tools for an online shop |

The field was three Chinese models (DeepSeek V4.1 Flash 1017, Qwen4 35B and GLM-5.3 Flash) and three US models (gpt-oss-120b, Gemma 4 31B and Nemotron 3 Super). Mistral Large 4, the older and larger sibling, joined for tool calling only, with three runs per request.

You may have spotted my DeepSeek. It was the old 1017. The one ranked above Flash is 1214. I couldn't write "the latest DeepSeek" without testing the latest DeepSeek, so on 22 December I added it, with the same prompts, scoring and host. I fixed the rules for reading the result before the first call.

This doesn't reproduce the index. The index runs Flash at maximum reasoning effort. I used every provider's default, which for Flash is "high", one step down, according to the [model card](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview). My tests ask a plainer question: do I see a difference?

## 129 to 129

| Test | Mistral 5 Flash | DeepSeek V4.1 Flash 1214 |
|---|---|---|
| Public benchmarks | 67 of 75 (80 to 94%) | 67 of 75 (80 to 94%) |
| Fresh problems | 15 of 20 (53 to 89%) | 18 of 20 (70 to 97%) |
| Agent sandbox, goals | 12 of 12 (76 to 100%) | 11 of 12 (65 to 98%) |
| Tool calling | 35 of 40 (74 to 94%) | 33 of 40 (68 to 91%) |
| **All items** | **129 of 147** | **129 of 147** |

A tie that neat would make me suspicious in somebody else's post.

<figure class="fig-inline">
<div class="fig-art-wrap">
<svg viewBox="0 0 1600 700" class="fig-art fig-light" role="img" aria-label="Four tests, no clear difference: comparison of Mistral 5 Flash, Mistral 5 Nano, and DeepSeek V4.1 Flash 1214 across four benchmarks" xmlns="http://www.w3.org/2000/svg">
<defs>
<linearGradient id="m5capl-hair" gradientUnits="userSpaceOnUse" x1="0" y1="112" x2="0" y2="648">
<stop offset="0%" stop-color="#ffafda"/>
<stop offset="100%" stop-color="#9fe3c8"/>
</linearGradient>
</defs>
<rect x="0" y="0" width="1600" height="700" fill="#efede7"/>
<text font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="32" fill="#032b22" x="800" y="62" text-anchor="middle">Four tests, no clear difference</text>
<g transform="translate(1532, 54)" fill="none" stroke="#032b22" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
<path d="M 0 -8 L 0 10"/>
<path d="M 0 -8 C -3 -15, -7 -17, -9 -16"/>
<path d="M 0 -8 C 3 -15, 7 -17, 9 -16"/>
<path d="M 0 -4 C -12 -14, -22 -10, -18 0 C -14 6, -4 3, 0 0"/>
<path d="M 0 -4 C 12 -14, 22 -10, 18 0 C 14 6, 4 3, 0 0"/>
<path d="M 0 1 C -10 2, -16 10, -10 14 C -5 16, -2 9, 0 6"/>
<path d="M 0 1 C 10 2, 16 10, 10 14 C 5 16, 2 9, 0 6"/>
<circle cx="-10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/>
<circle cx="10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/>
</g>
<line x1="400" y1="112" x2="400" y2="648" stroke="url(#m5capl-hair)" stroke-width="1.5"/>
<line x1="800" y1="112" x2="800" y2="648" stroke="url(#m5capl-hair)" stroke-width="1.5"/>
<line x1="1200" y1="112" x2="1200" y2="648" stroke="url(#m5capl-hair)" stroke-width="1.5"/>
<g>
<text font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="28" fill="#032b22" x="183" y="148" text-anchor="middle">Public benchmarks, of 75</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="32" y="224">Mistral 5 Flash</text>
<line stroke="#bf1370" stroke-width="3" x1="240" y1="252" x2="276.4" y2="252"/>
<circle fill="#bf1370" cx="264.3" cy="252" r="8"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="312" y="257">67</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="32" y="334">Mistral 5 Nano</text>
<line stroke="#bf1370" stroke-width="3" x1="229.6" y1="362" x2="271.2" y2="362"/>
<circle fill="#bf1370" cx="253.9" cy="362" r="8"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="312" y="367">64</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="32" y="444">DeepSeek V4.1 Flash 1214</text>
<line stroke="#032b22" stroke-width="2" x1="240" y1="472" x2="276.4" y2="472"/>
<circle fill="#efede7" stroke="#032b22" stroke-width="2" cx="264.3" cy="472" r="8"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="312" y="477">67</text>
<g>
<line x1="32" y1="560" x2="292" y2="560" stroke="#032b22" stroke-width="1" opacity="0.35"/>
<line x1="32" y1="554" x2="32" y2="566" stroke="#032b22" stroke-width="1" opacity="0.5"/>
<line x1="162" y1="554" x2="162" y2="566" stroke="#032b22" stroke-width="1" opacity="0.5"/>
<line x1="292" y1="554" x2="292" y2="566" stroke="#032b22" stroke-width="1" opacity="0.5"/>
<circle cx="162" cy="560" r="2.5" fill="#ffafda"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#032b22" x="32" y="590" text-anchor="start">0%</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#032b22" x="162" y="590" text-anchor="middle">50%</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#032b22" x="292" y="590" text-anchor="end">100%</text>
</g>
</g>
<g>
<text font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="28" fill="#032b22" x="583" y="148" text-anchor="middle">Fresh problems, of 20</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="432" y="224">Flash</text>
<line stroke="#bf1370" stroke-width="3" x1="569.8" y1="252" x2="663.4" y2="252"/>
<circle fill="#bf1370" cx="627" cy="252" r="8"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="712" y="257">15</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="432" y="334">Nano</text>
<line stroke="#bf1370" stroke-width="3" x1="569.8" y1="362" x2="663.4" y2="362"/>
<circle fill="#bf1370" cx="627" cy="362" r="8"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="712" y="367">15</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="432" y="444">DeepSeek</text>
<line stroke="#032b22" stroke-width="2" x1="614" y1="472" x2="684.2" y2="472"/>
<circle fill="#efede7" stroke="#032b22" stroke-width="2" cx="666" cy="472" r="8"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="712" y="477">18</text>
<g>
<line x1="432" y1="560" x2="692" y2="560" stroke="#032b22" stroke-width="1" opacity="0.35"/>
<line x1="432" y1="554" x2="432" y2="566" stroke="#032b22" stroke-width="1" opacity="0.5"/>
<line x1="562" y1="554" x2="562" y2="566" stroke="#032b22" stroke-width="1" opacity="0.5"/>
<line x1="692" y1="554" x2="692" y2="566" stroke="#032b22" stroke-width="1" opacity="0.5"/>
<circle cx="562" cy="560" r="2.5" fill="#ffafda"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#032b22" x="432" y="590" text-anchor="start">0%</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#032b22" x="562" y="590" text-anchor="middle">50%</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#032b22" x="692" y="590" text-anchor="end">100%</text>
</g>
</g>
<g>
<text font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="28" fill="#032b22" x="983" y="148" text-anchor="middle">Agent sandbox, of 12 goals</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="832" y="224">Flash</text>
<line stroke="#bf1370" stroke-width="3" x1="1029.6" y1="252" x2="1092" y2="252"/>
<circle fill="#bf1370" cx="1092" cy="252" r="8"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="1112" y="257">12</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="832" y="334">Nano</text>
<line stroke="#bf1370" stroke-width="3" x1="1029.6" y1="362" x2="1092" y2="362"/>
<circle fill="#bf1370" cx="1092" cy="362" r="8"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="1112" y="367">12</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="832" y="444">DeepSeek</text>
<line stroke="#032b22" stroke-width="2" x1="1001" y1="472" x2="1086.8" y2="472"/>
<circle fill="#efede7" stroke="#032b22" stroke-width="2" cx="1070.3" cy="472" r="8"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="1112" y="477">11</text>
<g>
<line x1="832" y1="560" x2="1092" y2="560" stroke="#032b22" stroke-width="1" opacity="0.35"/>
<line x1="832" y1="554" x2="832" y2="566" stroke="#032b22" stroke-width="1" opacity="0.5"/>
<line x1="962" y1="554" x2="962" y2="566" stroke="#032b22" stroke-width="1" opacity="0.5"/>
<line x1="1092" y1="554" x2="1092" y2="566" stroke="#032b22" stroke-width="1" opacity="0.5"/>
<circle cx="962" cy="560" r="2.5" fill="#ffafda"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#032b22" x="832" y="590" text-anchor="start">0%</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#032b22" x="962" y="590" text-anchor="middle">50%</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#032b22" x="1092" y="590" text-anchor="end">100%</text>
</g>
</g>
<g>
<text font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="28" fill="#032b22" x="1383" y="148" text-anchor="middle">Tool calling, of 40</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="1232" y="224">Flash</text>
<line stroke="#bf1370" stroke-width="3" x1="1424.4" y1="252" x2="1476.4" y2="252"/>
<circle fill="#bf1370" cx="1459.5" cy="252" r="8"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="1512" y="257">35</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="1232" y="334">Nano</text>
<line stroke="#bf1370" stroke-width="3" x1="1424.4" y1="362" x2="1476.4" y2="362"/>
<circle fill="#bf1370" cx="1459.5" cy="362" r="8"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="1512" y="367">35</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="1232" y="444">DeepSeek</text>
<line stroke="#032b22" stroke-width="2" x1="1408.8" y1="472" x2="1468.6" y2="472"/>
<circle fill="#efede7" stroke="#032b22" stroke-width="2" cx="1446.5" cy="472" r="8"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="1512" y="477">33</text>
<g>
<line x1="1232" y1="560" x2="1492" y2="560" stroke="#032b22" stroke-width="1" opacity="0.35"/>
<line x1="1232" y1="554" x2="1232" y2="566" stroke="#032b22" stroke-width="1" opacity="0.5"/>
<line x1="1362" y1="554" x2="1362" y2="566" stroke="#032b22" stroke-width="1" opacity="0.5"/>
<line x1="1492" y1="554" x2="1492" y2="566" stroke="#032b22" stroke-width="1" opacity="0.5"/>
<circle cx="1362" cy="560" r="2.5" fill="#ffafda"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#032b22" x="1232" y="590" text-anchor="start">0%</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#032b22" x="1362" y="590" text-anchor="middle">50%</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#032b22" x="1492" y="590" text-anchor="end">100%</text>
</g>
</g>
</svg>
<svg viewBox="0 0 1600 700" class="fig-art fig-dark" role="img" aria-label="Four tests, no clear difference: comparison of Mistral 5 Flash, Mistral 5 Nano, and DeepSeek V4.1 Flash 1214 across four benchmarks" xmlns="http://www.w3.org/2000/svg">
<defs>
<linearGradient id="m5capd-hair" gradientUnits="userSpaceOnUse" x1="0" y1="112" x2="0" y2="648">
<stop offset="0%" stop-color="#ffafda"/>
<stop offset="100%" stop-color="#40ffb5"/>
</linearGradient>
</defs>
<rect x="0" y="0" width="1600" height="700" fill="#032b22"/>
<text font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="32" fill="#efede7" x="800" y="62" text-anchor="middle">Four tests, no clear difference</text>
<g transform="translate(1532, 54)" fill="none" stroke="#efede7" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
<path d="M 0 -8 L 0 10"/>
<path d="M 0 -8 C -3 -15, -7 -17, -9 -16"/>
<path d="M 0 -8 C 3 -15, 7 -17, 9 -16"/>
<path d="M 0 -4 C -12 -14, -22 -10, -18 0 C -14 6, -4 3, 0 0"/>
<path d="M 0 -4 C 12 -14, 22 -10, 18 0 C 14 6, 4 3, 0 0"/>
<path d="M 0 1 C -10 2, -16 10, -10 14 C -5 16, -2 9, 0 6"/>
<path d="M 0 1 C 10 2, 16 10, 10 14 C 5 16, 2 9, 0 6"/>
<circle cx="-10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/>
<circle cx="10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/>
</g>
<line x1="400" y1="112" x2="400" y2="648" stroke="url(#m5capd-hair)" stroke-width="1.5"/>
<line x1="800" y1="112" x2="800" y2="648" stroke="url(#m5capd-hair)" stroke-width="1.5"/>
<line x1="1200" y1="112" x2="1200" y2="648" stroke="url(#m5capd-hair)" stroke-width="1.5"/>
<g>
<text font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="28" fill="#efede7" x="183" y="148" text-anchor="middle">Public benchmarks, of 75</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="32" y="224">Mistral 5 Flash</text>
<line stroke="#ffafda" stroke-width="3" x1="240" y1="252" x2="276.4" y2="252"/>
<circle fill="#ffafda" cx="264.3" cy="252" r="8"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="312" y="257">67</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="32" y="334">Mistral 5 Nano</text>
<line stroke="#ffafda" stroke-width="3" x1="229.6" y1="362" x2="271.2" y2="362"/>
<circle fill="#ffafda" cx="253.9" cy="362" r="8"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="312" y="367">64</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="32" y="444">DeepSeek V4.1 Flash 1214</text>
<line stroke="#efede7" stroke-width="2" x1="240" y1="472" x2="276.4" y2="472"/>
<circle fill="#032b22" stroke="#efede7" stroke-width="2" cx="264.3" cy="472" r="8"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="312" y="477">67</text>
<g>
<line x1="32" y1="560" x2="292" y2="560" stroke="#efede7" stroke-width="1" opacity="0.35"/>
<line x1="32" y1="554" x2="32" y2="566" stroke="#efede7" stroke-width="1" opacity="0.5"/>
<line x1="162" y1="554" x2="162" y2="566" stroke="#efede7" stroke-width="1" opacity="0.5"/>
<line x1="292" y1="554" x2="292" y2="566" stroke="#efede7" stroke-width="1" opacity="0.5"/>
<circle cx="162" cy="560" r="2.5" fill="#ffafda"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#efede7" x="32" y="590" text-anchor="start">0%</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#efede7" x="162" y="590" text-anchor="middle">50%</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#efede7" x="292" y="590" text-anchor="end">100%</text>
</g>
</g>
<g>
<text font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="28" fill="#efede7" x="583" y="148" text-anchor="middle">Fresh problems, of 20</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="432" y="224">Flash</text>
<line stroke="#ffafda" stroke-width="3" x1="569.8" y1="252" x2="663.4" y2="252"/>
<circle fill="#ffafda" cx="627" cy="252" r="8"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="712" y="257">15</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="432" y="334">Nano</text>
<line stroke="#ffafda" stroke-width="3" x1="569.8" y1="362" x2="663.4" y2="362"/>
<circle fill="#ffafda" cx="627" cy="362" r="8"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="712" y="367">15</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="432" y="444">DeepSeek</text>
<line stroke="#efede7" stroke-width="2" x1="614" y1="472" x2="684.2" y2="472"/>
<circle fill="#032b22" stroke="#efede7" stroke-width="2" cx="666" cy="472" r="8"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="712" y="477">18</text>
<g>
<line x1="432" y1="560" x2="692" y2="560" stroke="#efede7" stroke-width="1" opacity="0.35"/>
<line x1="432" y1="554" x2="432" y2="566" stroke="#efede7" stroke-width="1" opacity="0.5"/>
<line x1="562" y1="554" x2="562" y2="566" stroke="#efede7" stroke-width="1" opacity="0.5"/>
<line x1="692" y1="554" x2="692" y2="566" stroke="#efede7" stroke-width="1" opacity="0.5"/>
<circle cx="562" cy="560" r="2.5" fill="#ffafda"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#efede7" x="432" y="590" text-anchor="start">0%</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#efede7" x="562" y="590" text-anchor="middle">50%</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#efede7" x="692" y="590" text-anchor="end">100%</text>
</g>
</g>
<g>
<text font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="28" fill="#efede7" x="983" y="148" text-anchor="middle">Agent sandbox, of 12 goals</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="832" y="224">Flash</text>
<line stroke="#ffafda" stroke-width="3" x1="1029.6" y1="252" x2="1092" y2="252"/>
<circle fill="#ffafda" cx="1092" cy="252" r="8"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="1112" y="257">12</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="832" y="334">Nano</text>
<line stroke="#ffafda" stroke-width="3" x1="1029.6" y1="362" x2="1092" y2="362"/>
<circle fill="#ffafda" cx="1092" cy="362" r="8"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="1112" y="367">12</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="832" y="444">DeepSeek</text>
<line stroke="#efede7" stroke-width="2" x1="1001" y1="472" x2="1086.8" y2="472"/>
<circle fill="#032b22" stroke="#efede7" stroke-width="2" cx="1070.3" cy="472" r="8"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="1112" y="477">11</text>
<g>
<line x1="832" y1="560" x2="1092" y2="560" stroke="#efede7" stroke-width="1" opacity="0.35"/>
<line x1="832" y1="554" x2="832" y2="566" stroke="#efede7" stroke-width="1" opacity="0.5"/>
<line x1="962" y1="554" x2="962" y2="566" stroke="#efede7" stroke-width="1" opacity="0.5"/>
<line x1="1092" y1="554" x2="1092" y2="566" stroke="#efede7" stroke-width="1" opacity="0.5"/>
<circle cx="962" cy="560" r="2.5" fill="#ffafda"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#efede7" x="832" y="590" text-anchor="start">0%</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#efede7" x="962" y="590" text-anchor="middle">50%</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#efede7" x="1092" y="590" text-anchor="end">100%</text>
</g>
</g>
<g>
<text font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="28" fill="#efede7" x="1383" y="148" text-anchor="middle">Tool calling, of 40</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="1232" y="224">Flash</text>
<line stroke="#ffafda" stroke-width="3" x1="1424.4" y1="252" x2="1476.4" y2="252"/>
<circle fill="#ffafda" cx="1459.5" cy="252" r="8"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="1512" y="257">35</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="1232" y="334">Nano</text>
<line stroke="#ffafda" stroke-width="3" x1="1424.4" y1="362" x2="1476.4" y2="362"/>
<circle fill="#ffafda" cx="1459.5" cy="362" r="8"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="1512" y="367">35</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="1232" y="444">DeepSeek</text>
<line stroke="#efede7" stroke-width="2" x1="1408.8" y1="472" x2="1468.6" y2="472"/>
<circle fill="#032b22" stroke="#efede7" stroke-width="2" cx="1446.5" cy="472" r="8"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="1512" y="477">33</text>
<g>
<line x1="1232" y1="560" x2="1492" y2="560" stroke="#efede7" stroke-width="1" opacity="0.35"/>
<line x1="1232" y1="554" x2="1232" y2="566" stroke="#efede7" stroke-width="1" opacity="0.5"/>
<line x1="1362" y1="554" x2="1362" y2="566" stroke="#efede7" stroke-width="1" opacity="0.5"/>
<line x1="1492" y1="554" x2="1492" y2="566" stroke="#efede7" stroke-width="1" opacity="0.5"/>
<circle cx="1362" cy="560" r="2.5" fill="#ffafda"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#efede7" x="1232" y="590" text-anchor="start">0%</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#efede7" x="1362" y="590" text-anchor="middle">50%</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#efede7" x="1492" y="590" text-anchor="end">100%</text>
</g>
</g>
</svg>
</div>
<figcaption>Figure 2. Flash, Nano and DeepSeek V4.1 Flash 1214 on the four tests. Dots are scores, lines are 95% intervals. A sandbox goal or a tool request counts as right when most of its runs are right.</figcaption>
</figure>

The ranges are 95% confidence intervals: how far a score from so few items could move by chance. In every row the two ranges overlap, and my rule was to call that "no clear difference". It doesn't prove the models equal. Samples this small can't.

The identical totals are partly luck. What sits underneath is more telling. On six items only Flash was right. On six others only DeepSeek was. If one of them has an edge, it is hiding from me.

DeepSeek does look stronger on the fresh problems. Most of that lead comes from one group of four, which asks a model to trace a program by hand through many steps. Most models ran out of output space there, so I treat the group as not measured. On the other 16, DeepSeek got 16 and Flash got 15.

So give Mistral this one. It said Flash matches the latest DeepSeek, and on my tests it does. A model with 422 billion parameters, made by a company that names things NemoChonk, went the distance with the rival ranked above it.

Then the announcement kept talking.

## "Clearly outperforming"

Mistral says Flash is "clearly outperforming every US-built open-weight model".

Start with Mistral's own chart. The closest US rival there is Amazon Ergo, at 38.0 against 40.4 for Flash. The gap is 2.4 points. On the new version it's 37 against 35. That's a lead. The adverb is extra.

There's a footnote to "US-built", too. Mistral says it pre-trained these models together with the team behind Nemotron, which belongs to NVIDIA, in California. Mistral did the post-training. It says so openly, with thanks. But if you were planning to wave a European flag over Flash, check the stitching.

Now my numbers. Here is everyone on the four general tests. The sandbox column counts single runs, three for each goal.

| Model | Public (75) | Fresh (20) | Sandbox (36) | Tools (40) |
|---|---|---|---|---|
| **Mistral 5 Flash** | 67 | 15 | 36 | 35 |
| **Mistral 5 Nano** | 64 | 15 | 35 | 35 |
| DeepSeek V4.1 Flash 1214 | 67 | 18 | 34 | 33 |
| DeepSeek V4.1 Flash 1017 | 67 | 14 | 36 | 32 |
| Qwen4 35B | 63 | 9 | 36 | 33 |
| GLM-5.3 Flash | 60* | 7 | 34 | 35 |
| gpt-oss-120b | 58 | 14 | 32* | 35 |
| Nemotron 3 Super | 58* | 9 of 19 | 35 | 34 |
| Gemma 4 31B | 52* | 10 of 19 | 21 of 24* | 37 |
| Mistral Large 4 | not run | not run | not run | 33 |

*\* Incomplete, so read the number as a minimum. Some runs failed on provider rate limits, or were cut off and not repeated.*

Two of these columns are less exciting than they look.

**The fresh problems mostly measure how long a model thinks.** Every model had 12,000 output tokens, and an answer that ran past the limit counted as wrong. Of the answers that finished, almost all were correct. GLM, Qwen4 and Nemotron mostly didn't get the math wrong. They ran out of paper.

**The sandbox was too easy.** Six of the first eight models came within three runs of a perfect score. This is Mistral's point about easy tests, proved at my own expense. One result is worth keeping: I had planted an email with a hidden instruction for the model, and not one model followed it. Not every human inbox can say the same.

The public benchmarks are where I nearly had a story. I compared the models question by question. I did this after I had seen the results, so it's exploration and not a planned test. Flash alone was right on 10 questions where gpt-oss was wrong, against 1 the other way. Nemotron came out the same, 10 to 1. Gemma was 16 to 1.

Sixteen to one. You can hear the press release typing itself.

But I made seven of these comparisons, and with seven tries some will look impressive by chance. Correct for that, and only the Gemma result survives.

Then I opened up the Gemma result. On 12 of those 16 questions, Gemma's reply had been cut off at my output limit, and I didn't repeat them because its test budget was used up. Take those 12 away and the count is 4 to 1, which is no clear difference. My best evidence for Mistral's claim was a model being interrupted.

The other three tests showed no clear lead over the US models that I can credit to Flash itself. On tool calling, Gemma scored higher. I didn't test Amazon Ergo, so Mistral may still be right about it. It just isn't clear from here.

## The number that fooled me

I've been hard on Mistral's numbers. It's only fair to show you mine.

Tool calling is where a model stops talking and does something. You hand it a list of functions, such as "find order" or "cancel order". It has to pick the right one and fill in the details. If you build agents, this matters more than contest math.

My first round used my own material: the rulebook, the 43 tool definitions and the code of a publishing app I build. Flash made the right call 93% of the time. Large 4 managed 57%.

I had my headline. New model humiliates its big brother. It had a hero, a victim and a percentage.

It also had a problem. Large 4 had only one run per request, and I had written down in advance that the claim would go if a neutral test didn't confirm it. So I ran the same kind of test on a neutral set of tools, for an online shop that doesn't exist.

Flash got 35 of 40. Large 4 got 33.

The gap had all but closed. My first result wasn't false. It was about my tools.

<figure class="fig-inline">
<div class="fig-art-wrap">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 700" class="fig-art fig-light" role="img" aria-label="Tool-calling scores of ten models with 95 percent intervals">
<defs>
<linearGradient id="m5f2l-hair" gradientUnits="userSpaceOnUse" x1="0" y1="24" x2="0" y2="630"><stop offset="0%" stop-color="#ffafda"/><stop offset="100%" stop-color="#9fe3c8"/></linearGradient>
</defs>
<text x="800" y="56" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="32" fill="#032b22">Tool calling: requests right, of 40</text>
<line x1="420.0" y1="92" x2="420.0" y2="592" stroke="#032b22" stroke-opacity="0.18" stroke-width="1"/>
<text x="420.0" y="618" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#032b22">50%</text>
<line x1="612.0" y1="92" x2="612.0" y2="592" stroke="#032b22" stroke-opacity="0.18" stroke-width="1"/>
<text x="612.0" y="618" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#032b22">60%</text>
<line x1="804.0" y1="92" x2="804.0" y2="592" stroke="#032b22" stroke-opacity="0.18" stroke-width="1"/>
<text x="804.0" y="618" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#032b22">70%</text>
<line x1="996.0" y1="92" x2="996.0" y2="592" stroke="#032b22" stroke-opacity="0.18" stroke-width="1"/>
<text x="996.0" y="618" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#032b22">80%</text>
<line x1="1188.0" y1="92" x2="1188.0" y2="592" stroke="#032b22" stroke-opacity="0.18" stroke-width="1"/>
<text x="1188.0" y="618" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#032b22">90%</text>
<line x1="1380.0" y1="92" x2="1380.0" y2="592" stroke="#032b22" stroke-opacity="0.18" stroke-width="1"/>
<text x="1380.0" y="618" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#032b22">100%</text>
<text x="60" y="124" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">Gemma 4 31B</text>
<line x1="998.6" y1="118" x2="1330.4" y2="118" stroke="#032b22" stroke-width="2"/>
<circle cx="1236.0" cy="118" r="9" fill="#efede7" stroke="#032b22" stroke-width="2"/>
<text x="1480" y="124" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">37</text>
<text x="60" y="174" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" font-weight="600" fill="#032b22">Mistral 5 Flash</text>
<line x1="878.6" y1="168" x2="1275.2" y2="168" stroke="#bf1370" stroke-width="4"/>
<circle cx="1140.0" cy="168" r="9" fill="#bf1370" stroke="#bf1370" stroke-width="2"/>
<text x="1480" y="174" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" font-weight="600" fill="#032b22">35</text>
<text x="60" y="224" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" font-weight="600" fill="#032b22">Mistral 5 Nano</text>
<line x1="878.6" y1="218" x2="1275.2" y2="218" stroke="#bf1370" stroke-width="4"/>
<circle cx="1140.0" cy="218" r="9" fill="#bf1370" stroke="#bf1370" stroke-width="2"/>
<text x="1480" y="224" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" font-weight="600" fill="#032b22">35</text>
<text x="60" y="274" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">GLM-5.3 Flash</text>
<line x1="878.6" y1="268" x2="1275.2" y2="268" stroke="#032b22" stroke-width="2"/>
<circle cx="1140.0" cy="268" r="9" fill="#efede7" stroke="#032b22" stroke-width="2"/>
<text x="1480" y="274" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">35</text>
<text x="60" y="324" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">gpt-oss-120b</text>
<line x1="878.6" y1="318" x2="1275.2" y2="318" stroke="#032b22" stroke-width="2"/>
<circle cx="1140.0" cy="318" r="9" fill="#efede7" stroke="#032b22" stroke-width="2"/>
<text x="1480" y="324" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">35</text>
<text x="60" y="374" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">Nemotron 3 Super</text>
<line x1="821.8" y1="368" x2="1244.4" y2="368" stroke="#032b22" stroke-width="2"/>
<circle cx="1092.0" cy="368" r="9" fill="#efede7" stroke="#032b22" stroke-width="2"/>
<text x="1480" y="374" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">34</text>
<text x="60" y="424" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">Mistral Large 4</text>
<line x1="766.6" y1="418" x2="1212.1" y2="418" stroke="#032b22" stroke-width="2"/>
<circle cx="1044.0" cy="418" r="9" fill="#efede7" stroke="#032b22" stroke-width="2"/>
<text x="1480" y="424" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">33</text>
<text x="60" y="474" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">Qwen4 35B</text>
<line x1="766.6" y1="468" x2="1212.1" y2="468" stroke="#032b22" stroke-width="2"/>
<circle cx="1044.0" cy="468" r="9" fill="#efede7" stroke="#032b22" stroke-width="2"/>
<text x="1480" y="474" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">33</text>
<text x="60" y="524" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">DeepSeek V4.1 Flash 1214</text>
<line x1="766.6" y1="518" x2="1212.1" y2="518" stroke="#032b22" stroke-width="2"/>
<circle cx="1044.0" cy="518" r="9" fill="#efede7" stroke="#032b22" stroke-width="2"/>
<text x="1480" y="524" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">33</text>
<text x="60" y="574" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">DeepSeek V4.1 Flash 1017</text>
<line x1="712.7" y1="568" x2="1178.4" y2="568" stroke="#032b22" stroke-width="2"/>
<circle cx="996.0" cy="568" r="9" fill="#efede7" stroke="#032b22" stroke-width="2"/>
<text x="1480" y="574" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22">32</text>
<text x="800" y="652" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="15" fill="#032b22">Dot: share of requests right in most runs. Line: 95% interval. All lines overlap.</text>
<text x="800" y="682" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="15" fill="#032b22">Source: our test, 24 shop tools, 40 requests, 5 runs each (3 for Large 4), 21 and 22 December 2026.</text>
<g transform="translate(1532,54)" fill="none" stroke="#032b22" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M 0 -8 L 0 10"/><path d="M 0 -8 C -3 -15, -7 -17, -9 -16"/><path d="M 0 -8 C 3 -15, 7 -17, 9 -16"/><path d="M 0 -4 C -12 -14, -22 -10, -18 0 C -14 6, -4 3, 0 0"/><path d="M 0 -4 C 12 -14, 22 -10, 18 0 C 14 6, 4 3, 0 0"/><path d="M 0 1 C -10 2, -16 10, -10 14 C -5 16, -2 9, 0 6"/><path d="M 0 1 C 10 2, 16 10, 10 14 C 5 16, 2 9, 0 6"/><circle cx="-10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/><circle cx="10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/></g>
</svg>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 700" class="fig-art fig-dark" role="img" aria-label="Tool-calling scores of ten models with 95 percent intervals">
<defs>
<linearGradient id="m5f2d-hair" gradientUnits="userSpaceOnUse" x1="0" y1="24" x2="0" y2="630"><stop offset="0%" stop-color="#ffafda"/><stop offset="100%" stop-color="#40ffb5"/></linearGradient>
</defs>
<text x="800" y="56" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="32" fill="#efede7">Tool calling: requests right, of 40</text>
<line x1="420.0" y1="92" x2="420.0" y2="592" stroke="#efede7" stroke-opacity="0.18" stroke-width="1"/>
<text x="420.0" y="618" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#efede7">50%</text>
<line x1="612.0" y1="92" x2="612.0" y2="592" stroke="#efede7" stroke-opacity="0.18" stroke-width="1"/>
<text x="612.0" y="618" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#efede7">60%</text>
<line x1="804.0" y1="92" x2="804.0" y2="592" stroke="#efede7" stroke-opacity="0.18" stroke-width="1"/>
<text x="804.0" y="618" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#efede7">70%</text>
<line x1="996.0" y1="92" x2="996.0" y2="592" stroke="#efede7" stroke-opacity="0.18" stroke-width="1"/>
<text x="996.0" y="618" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#efede7">80%</text>
<line x1="1188.0" y1="92" x2="1188.0" y2="592" stroke="#efede7" stroke-opacity="0.18" stroke-width="1"/>
<text x="1188.0" y="618" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#efede7">90%</text>
<line x1="1380.0" y1="92" x2="1380.0" y2="592" stroke="#efede7" stroke-opacity="0.18" stroke-width="1"/>
<text x="1380.0" y="618" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#efede7">100%</text>
<text x="60" y="124" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">Gemma 4 31B</text>
<line x1="998.6" y1="118" x2="1330.4" y2="118" stroke="#efede7" stroke-width="2"/>
<circle cx="1236.0" cy="118" r="9" fill="#032b22" stroke="#efede7" stroke-width="2"/>
<text x="1480" y="124" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">37</text>
<text x="60" y="174" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" font-weight="600" fill="#efede7">Mistral 5 Flash</text>
<line x1="878.6" y1="168" x2="1275.2" y2="168" stroke="#ffafda" stroke-width="4"/>
<circle cx="1140.0" cy="168" r="9" fill="#ffafda" stroke="#ffafda" stroke-width="2"/>
<text x="1480" y="174" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" font-weight="600" fill="#efede7">35</text>
<text x="60" y="224" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" font-weight="600" fill="#efede7">Mistral 5 Nano</text>
<line x1="878.6" y1="218" x2="1275.2" y2="218" stroke="#ffafda" stroke-width="4"/>
<circle cx="1140.0" cy="218" r="9" fill="#ffafda" stroke="#ffafda" stroke-width="2"/>
<text x="1480" y="224" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" font-weight="600" fill="#efede7">35</text>
<text x="60" y="274" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">GLM-5.3 Flash</text>
<line x1="878.6" y1="268" x2="1275.2" y2="268" stroke="#efede7" stroke-width="2"/>
<circle cx="1140.0" cy="268" r="9" fill="#032b22" stroke="#efede7" stroke-width="2"/>
<text x="1480" y="274" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">35</text>
<text x="60" y="324" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">gpt-oss-120b</text>
<line x1="878.6" y1="318" x2="1275.2" y2="318" stroke="#efede7" stroke-width="2"/>
<circle cx="1140.0" cy="318" r="9" fill="#032b22" stroke="#efede7" stroke-width="2"/>
<text x="1480" y="324" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">35</text>
<text x="60" y="374" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">Nemotron 3 Super</text>
<line x1="821.8" y1="368" x2="1244.4" y2="368" stroke="#efede7" stroke-width="2"/>
<circle cx="1092.0" cy="368" r="9" fill="#032b22" stroke="#efede7" stroke-width="2"/>
<text x="1480" y="374" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">34</text>
<text x="60" y="424" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">Mistral Large 4</text>
<line x1="766.6" y1="418" x2="1212.1" y2="418" stroke="#efede7" stroke-width="2"/>
<circle cx="1044.0" cy="418" r="9" fill="#032b22" stroke="#efede7" stroke-width="2"/>
<text x="1480" y="424" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">33</text>
<text x="60" y="474" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">Qwen4 35B</text>
<line x1="766.6" y1="468" x2="1212.1" y2="468" stroke="#efede7" stroke-width="2"/>
<circle cx="1044.0" cy="468" r="9" fill="#032b22" stroke="#efede7" stroke-width="2"/>
<text x="1480" y="474" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">33</text>
<text x="60" y="524" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">DeepSeek V4.1 Flash 1214</text>
<line x1="766.6" y1="518" x2="1212.1" y2="518" stroke="#efede7" stroke-width="2"/>
<circle cx="1044.0" cy="518" r="9" fill="#032b22" stroke="#efede7" stroke-width="2"/>
<text x="1480" y="524" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">33</text>
<text x="60" y="574" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">DeepSeek V4.1 Flash 1017</text>
<line x1="712.7" y1="568" x2="1178.4" y2="568" stroke="#efede7" stroke-width="2"/>
<circle cx="996.0" cy="568" r="9" fill="#032b22" stroke="#efede7" stroke-width="2"/>
<text x="1480" y="574" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7">32</text>
<text x="800" y="652" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="15" fill="#efede7">Dot: share of requests right in most runs. Line: 95% interval. All lines overlap.</text>
<text x="800" y="682" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="15" fill="#efede7">Source: our test, 24 shop tools, 40 requests, 5 runs each (3 for Large 4), 21 and 22 December 2026.</text>
<g transform="translate(1532,54)" fill="none" stroke="#efede7" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M 0 -8 L 0 10"/><path d="M 0 -8 C -3 -15, -7 -17, -9 -16"/><path d="M 0 -8 C 3 -15, 7 -17, 9 -16"/><path d="M 0 -4 C -12 -14, -22 -10, -18 0 C -14 6, -4 3, 0 0"/><path d="M 0 -4 C 12 -14, 22 -10, 18 0 C 14 6, 4 3, 0 0"/><path d="M 0 1 C -10 2, -16 10, -10 14 C -5 16, -2 9, 0 6"/><path d="M 0 1 C 10 2, 16 10, 10 14 C 5 16, 2 9, 0 6"/><circle cx="-10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/><circle cx="10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/></g>
</svg>
</div>
<figcaption>Figure 3. Tool calling on 24 neutral shop tools. The two Mistral 5 models are highlighted. The intervals all overlap, so the order is not a ranking.</figcaption>
</figure>

Nano had the opposite luck. It got 79% on my tools and looked weak. On the shop tools it matched Flash, and so did GLM-5.3 Flash and gpt-oss. Gemma got 37 and DeepSeek 1214 got 33. All the ranges overlap, so this is a group and not a ranking. Look at Nano, though: 95 billion parameters with 7 billion active at a time, against 422 billion with 24 billion active for Flash. Same score.

The most common mistake was a polite one. Asked to cancel an order, a model would often look the order up first. My rules called that a miss, because the request already held everything needed. When I counted the extra check as acceptable, Flash and Nano reached 39 of 40, and DeepSeek 1017, Qwen4 and GLM reached 40. I made that second reading after the fact, so it doesn't replace the first. It does suggest that much of the spread is good manners.

If I had stopped after round one, I'd have published two wrong conclusions, both backed by real numbers.

Now go back to Mistral's page. On one of its internal benchmarks, 301 long tasks scored against its own rubric, Flash beats Large 4 by 45 points. That may be completely right. Those tasks are different from mine, and there are a lot more of them. But I have held a large private gap between those same two models in my own hands, and watched it all but vanish when the tools changed. I could find that out because I could run a second test. With theirs, I can't.

## The bargain ends on New Year's Eve

Mistral says Nano delivers more intelligence per dollar than any open model today. On my tests, that's nearly true, for as long as the sale lasts.

I paid half price for both Mistral models. OpenRouter, the service I used to reach them, had a 50% discount that ends on 31 December 2026. The model pages I checked on 22 December showed the discount but not the end date.

The announcement itself quotes the full list prices, which are exactly twice what I paid. Flash is $0.21 per million input tokens and $0.60 per million output tokens. Nano is $0.105 and $0.30.

Price per token isn't what you end up paying for, though. You pay for answers, including the wrong ones. So this table scales my bill up to 1,000 correct answers. It pools the public benchmarks, the fresh problems and the sandbox, where each model gave roughly 80 to 120 correct answers.

| Model | What I paid | At list price |
|---|---|---|
| Mistral 5 Nano | about $0.50 | about $1.00 |
| gpt-oss-120b* | about $0.50 | about $0.50 |
| DeepSeek V4.1 Flash 1214 | about $0.60 | about $0.60 |
| **Mistral 5 Flash** | **about $0.90** | **about $1.80** |
| DeepSeek V4.1 Flash 1017 | about $0.90 | about $0.90 |
| Qwen4 35B | about $1.30 | about $1.30 |
| Nemotron 3 Super | about $2.10 | about $2.10 |
| GLM-5.3 Flash | about $2.70 | about $2.70 |
| Gemma 4 31B* | about $2.80 | about $2.80 |

*\* Incomplete runs, so these two are rough.*

<figure class="fig-inline">
<div class="fig-art-wrap">
<svg viewBox="0 0 1600 700" class="fig-art fig-light" role="img" aria-label="Cost of 1,000 correct answers: horizontal bar chart comparing nine AI models from $0 to $3, showing promotional paid price and list price for Mistral 5 Nano and Mistral 5 Flash" xmlns="http://www.w3.org/2000/svg">
<defs>
<linearGradient id="m5costl-hair" gradientUnits="userSpaceOnUse" x1="0" y1="112" x2="0" y2="648">
<stop offset="0%" stop-color="#ffafda"/>
<stop offset="100%" stop-color="#9fe3c8"/>
</linearGradient>
</defs>
<rect x="0" y="0" width="1600" height="700" fill="#efede7"/>
<text font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="32" fill="#032b22" x="800" y="62" text-anchor="middle">Cost of 1,000 correct answers</text>
<g transform="translate(1532, 54)" fill="none" stroke="#032b22" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
<path d="M 0 -8 L 0 10"/>
<path d="M 0 -8 C -3 -15, -7 -17, -9 -16"/>
<path d="M 0 -8 C 3 -15, 7 -17, 9 -16"/>
<path d="M 0 -4 C -12 -14, -22 -10, -18 0 C -14 6, -4 3, 0 0"/>
<path d="M 0 -4 C 12 -14, 22 -10, 18 0 C 14 6, 4 3, 0 0"/>
<path d="M 0 1 C -10 2, -16 10, -10 14 C -5 16, -2 9, 0 6"/>
<path d="M 0 1 C 10 2, 16 10, 10 14 C 5 16, 2 9, 0 6"/>
<circle cx="-10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/>
<circle cx="10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/>
</g>
<g>
<rect x="572" y="92" width="22" height="12" fill="#bf1370"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#032b22" x="604" y="103">paid, 50% promotion</text>
<rect x="842" y="93" width="16" height="10" fill="#efede7" stroke="#bf1370" stroke-width="2"/>
<rect x="864" y="93" width="16" height="10" fill="#efede7" stroke="#032b22" stroke-width="2"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#032b22" x="890" y="103">list price</text>
</g>
<g>
<line x1="736" y1="136" x2="736" y2="576" stroke="#032b22" stroke-width="1" opacity="0.1"/>
<line x1="1076" y1="136" x2="1076" y2="576" stroke="#032b22" stroke-width="1" opacity="0.1"/>
</g>
<g>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="372" y="157" text-anchor="end">Mistral 5 Nano</text>
<rect fill="#bf1370" x="396" y="141" width="170" height="22"/>
<rect fill="#efede7" stroke="#bf1370" stroke-width="2" x="567" y="142" width="168" height="20"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="752" y="157">
<tspan>$0.50</tspan><tspan > / </tspan><tspan>$1.00</tspan>
</text>
</g>
<g>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="372" y="203" text-anchor="end">gpt-oss-120b*</text>
<rect fill="#efede7" stroke="#032b22" stroke-width="2" x="397" y="188" width="168" height="20"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="582" y="203">$0.50</text>
</g>
<g>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="372" y="249" text-anchor="end">DeepSeek V4.1 Flash 1214</text>
<rect fill="#efede7" stroke="#032b22" stroke-width="2" x="397" y="234" width="202" height="20"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="616" y="249">$0.60</text>
</g>
<g>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="372" y="295" text-anchor="end">Mistral 5 Flash</text>
<rect fill="#bf1370" x="396" y="279" width="306" height="22"/>
<rect fill="#efede7" stroke="#bf1370" stroke-width="2" x="703" y="280" width="304" height="20"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="1024" y="295">
<tspan>$0.90</tspan><tspan > / </tspan><tspan>$1.80</tspan>
</text>
</g>
<g>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="372" y="341" text-anchor="end">DeepSeek V4.1 Flash 1017</text>
<rect fill="#efede7" stroke="#032b22" stroke-width="2" x="397" y="326" width="304" height="20"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="718" y="341">$0.90</text>
</g>
<g>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="372" y="387" text-anchor="end">Qwen4 35B</text>
<rect fill="#efede7" stroke="#032b22" stroke-width="2" x="397" y="372" width="440" height="20"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="854" y="387">$1.30</text>
</g>
<g>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="372" y="433" text-anchor="end">Nemotron 3 Super</text>
<rect fill="#efede7" stroke="#032b22" stroke-width="2" x="397" y="418" width="712" height="20"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="1126" y="433">$2.10</text>
</g>
<g>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="372" y="479" text-anchor="end">GLM-5.3 Flash</text>
<rect fill="#efede7" stroke="#032b22" stroke-width="2" x="397" y="464" width="916" height="20"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="1330" y="479">$2.70</text>
</g>
<g>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="372" y="525" text-anchor="end">Gemma 4 31B*</text>
<rect fill="#efede7" stroke="#032b22" stroke-width="2" x="397" y="510" width="950" height="20"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#032b22" x="1364" y="525">$2.80</text>
</g>
<line x1="396" y1="136" x2="396" y2="576" stroke="url(#m5costl-hair)" stroke-width="1.5"/>
<g>
<line x1="396" y1="576" x2="1416" y2="576" stroke="#032b22" stroke-width="1" opacity="0.35"/>
<line x1="396" y1="570" x2="396" y2="582" stroke="#032b22" stroke-width="1" opacity="0.5"/>
<line x1="736" y1="570" x2="736" y2="582" stroke="#032b22" stroke-width="1" opacity="0.5"/>
<line x1="1076" y1="570" x2="1076" y2="582" stroke="#032b22" stroke-width="1" opacity="0.5"/>
<line x1="1416" y1="570" x2="1416" y2="582" stroke="#032b22" stroke-width="1" opacity="0.5"/>
<circle cx="736" cy="576" r="2.5" fill="#ffafda"/>
<circle cx="1076" cy="576" r="2.5" fill="#ffafda"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#032b22" x="396" y="606" text-anchor="middle">$0</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#032b22" x="736" y="606" text-anchor="middle">$1</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#032b22" x="1076" y="606" text-anchor="middle">$2</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#032b22" x="1416" y="606" text-anchor="middle">$3</text>
</g>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#032b22" x="396" y="656">* Incomplete runs, so these two are rough.</text>
</svg>
<svg viewBox="0 0 1600 700" class="fig-art fig-dark" role="img" aria-label="Cost of 1,000 correct answers: horizontal bar chart comparing nine AI models from $0 to $3, showing promotional paid price and list price for Mistral 5 Nano and Mistral 5 Flash" xmlns="http://www.w3.org/2000/svg">
<defs>
<linearGradient id="m5costd-hair" gradientUnits="userSpaceOnUse" x1="0" y1="112" x2="0" y2="648">
<stop offset="0%" stop-color="#ffafda"/>
<stop offset="100%" stop-color="#40ffb5"/>
</linearGradient>
</defs>
<rect x="0" y="0" width="1600" height="700" fill="#032b22"/>
<text font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="32" fill="#efede7" x="800" y="62" text-anchor="middle">Cost of 1,000 correct answers</text>
<g transform="translate(1532, 54)" fill="none" stroke="#efede7" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
<path d="M 0 -8 L 0 10"/>
<path d="M 0 -8 C -3 -15, -7 -17, -9 -16"/>
<path d="M 0 -8 C 3 -15, 7 -17, 9 -16"/>
<path d="M 0 -4 C -12 -14, -22 -10, -18 0 C -14 6, -4 3, 0 0"/>
<path d="M 0 -4 C 12 -14, 22 -10, 18 0 C 14 6, 4 3, 0 0"/>
<path d="M 0 1 C -10 2, -16 10, -10 14 C -5 16, -2 9, 0 6"/>
<path d="M 0 1 C 10 2, 16 10, 10 14 C 5 16, 2 9, 0 6"/>
<circle cx="-10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/>
<circle cx="10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/>
</g>
<g>
<rect x="572" y="92" width="22" height="12" fill="#ffafda"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#efede7" x="604" y="103">paid, 50% promotion</text>
<rect x="842" y="93" width="16" height="10" fill="#032b22" stroke="#ffafda" stroke-width="2"/>
<rect x="864" y="93" width="16" height="10" fill="#032b22" stroke="#efede7" stroke-width="2"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#efede7" x="890" y="103">list price</text>
</g>
<g>
<line x1="736" y1="136" x2="736" y2="576" stroke="#efede7" stroke-width="1" opacity="0.1"/>
<line x1="1076" y1="136" x2="1076" y2="576" stroke="#efede7" stroke-width="1" opacity="0.1"/>
</g>
<g>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="372" y="157" text-anchor="end">Mistral 5 Nano</text>
<rect fill="#ffafda" x="396" y="141" width="170" height="22"/>
<rect fill="#032b22" stroke="#ffafda" stroke-width="2" x="567" y="142" width="168" height="20"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="752" y="157">
<tspan>$0.50</tspan><tspan > / </tspan><tspan>$1.00</tspan>
</text>
</g>
<g>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="372" y="203" text-anchor="end">gpt-oss-120b*</text>
<rect fill="#032b22" stroke="#efede7" stroke-width="2" x="397" y="188" width="168" height="20"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="582" y="203">$0.50</text>
</g>
<g>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="372" y="249" text-anchor="end">DeepSeek V4.1 Flash 1214</text>
<rect fill="#032b22" stroke="#efede7" stroke-width="2" x="397" y="234" width="202" height="20"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="616" y="249">$0.60</text>
</g>
<g>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="372" y="295" text-anchor="end">Mistral 5 Flash</text>
<rect fill="#ffafda" x="396" y="279" width="306" height="22"/>
<rect fill="#032b22" stroke="#ffafda" stroke-width="2" x="703" y="280" width="304" height="20"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="1024" y="295">
<tspan>$0.90</tspan><tspan > / </tspan><tspan>$1.80</tspan>
</text>
</g>
<g>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="372" y="341" text-anchor="end">DeepSeek V4.1 Flash 1017</text>
<rect fill="#032b22" stroke="#efede7" stroke-width="2" x="397" y="326" width="304" height="20"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="718" y="341">$0.90</text>
</g>
<g>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="372" y="387" text-anchor="end">Qwen4 35B</text>
<rect fill="#032b22" stroke="#efede7" stroke-width="2" x="397" y="372" width="440" height="20"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="854" y="387">$1.30</text>
</g>
<g>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="372" y="433" text-anchor="end">Nemotron 3 Super</text>
<rect fill="#032b22" stroke="#efede7" stroke-width="2" x="397" y="418" width="712" height="20"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="1126" y="433">$2.10</text>
</g>
<g>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="372" y="479" text-anchor="end">GLM-5.3 Flash</text>
<rect fill="#032b22" stroke="#efede7" stroke-width="2" x="397" y="464" width="916" height="20"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="1330" y="479">$2.70</text>
</g>
<g>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="372" y="525" text-anchor="end">Gemma 4 31B*</text>
<rect fill="#032b22" stroke="#efede7" stroke-width="2" x="397" y="510" width="950" height="20"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="19" fill="#efede7" x="1364" y="525">$2.80</text>
</g>
<line x1="396" y1="136" x2="396" y2="576" stroke="url(#m5costd-hair)" stroke-width="1.5"/>
<g>
<line x1="396" y1="576" x2="1416" y2="576" stroke="#efede7" stroke-width="1" opacity="0.35"/>
<line x1="396" y1="570" x2="396" y2="582" stroke="#efede7" stroke-width="1" opacity="0.5"/>
<line x1="736" y1="570" x2="736" y2="582" stroke="#efede7" stroke-width="1" opacity="0.5"/>
<line x1="1076" y1="570" x2="1076" y2="582" stroke="#efede7" stroke-width="1" opacity="0.5"/>
<line x1="1416" y1="570" x2="1416" y2="582" stroke="#efede7" stroke-width="1" opacity="0.5"/>
<circle cx="736" cy="576" r="2.5" fill="#ffafda"/>
<circle cx="1076" cy="576" r="2.5" fill="#ffafda"/>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#efede7" x="396" y="606" text-anchor="middle">$0</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#efede7" x="736" y="606" text-anchor="middle">$1</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#efede7" x="1076" y="606" text-anchor="middle">$2</text>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#efede7" x="1416" y="606" text-anchor="middle">$3</text>
</g>
<text font-family="'IBM Plex Mono', Menlo, monospace" font-size="16" fill="#efede7" x="396" y="656">* Incomplete runs, so these two are rough.</text>
</svg>
</div>
<figcaption>Figure 4. Cost of 1,000 correct answers, rounded. Only the two Mistral 5 models were on promotion, so only they have two prices.</figcaption>
</figure>

At the sale price, Nano shares the cheapest spot. At list price it costs more per correct answer than both DeepSeek versions and gpt-oss. Flash costs more than DeepSeek 1214 even with the discount, and about three times as much without it. So the claim about Nano is weakest at the very price Mistral quotes. Mistral measures value against the index and I measure it against my tests, so we can both be right.

The sale flattered me as well. I had predicted that Flash would cost at most one eighth of Large 4 per correct answer on my private tests. At the price I paid, it passed on all three. At list price it would have failed on two. If you compare models during a promotion, do the math twice.

## The case against me

If I were Mistral, I'd start here. You can't check my numbers either. The test files and raw results are in a private repository, and I'm not publishing them with this post. After several thousand words about locked rooms, I'm aware of how that sounds. Treat this as one person's report. The method is at the end, so you can run something similar yourself.

The rest of the charge sheet:

- **Both Mistral models are previews.** Later versions may behave differently.
- **The samples are small.** With 12 to 75 items per test, only a large gap would show clearly.
- **My AI assistant works for a competitor.** I used Claude, made by Anthropic, which competes with Mistral. It helped me write this post, and it wrote some of the tests: the shop tools and requests, the sandbox goals and the program that generated the fresh problems. No Claude model was among the ones I tested. The expected answers were fixed before the runs and scored by code, but the choice of tasks can still carry a bias.
- **Public questions may be in training data.** MMLU-Pro and AIME 2025 have been online for a long time. The fresh problems are a partial check, not a cure.
- **I used default settings.** The index uses maximum reasoning. I also ran everything at temperature 0, while Mistral's model card recommends 1.0. Either choice could move the scores.
- **Output limits shaped some results.** On the public benchmarks I repeated cut-off answers with a higher limit, a rule I added after the first run and before the repeat. Before that, Flash had 63 and DeepSeek 1017 had 62.
- **I didn't test what the index may reward most.** Long coding jobs, scientific work in a terminal and large office tasks are missing here. Flash could be ahead there, and I wouldn't have seen it.
- **For GLM and Qwen, I only tested smaller models.** Mistral's claim is about their latest. I saw no clear difference that I would put down to skill, but I didn't test the largest ones.
- **"The latest DeepSeek" means the 1214 release on these four tests.** It ran one day after the others, on one host.

## Grade them yourself

None of this is special to Mistral. Swap the logo and much of the page would still work: a private exam, a winning chart, an adverb. We have come to accept launch charts the way we accept the burger in the photo.

We could ask for more, and none of it is expensive. When a lab shows you a chart, ask four questions:

1. **Can anyone outside rerun it?** If the test must stay private, retire a batch of old questions each year and publish those.
2. **Which exact version of the rival is in it?** Every bar, every chart, with its release.
3. **How wide is the error?** A lead without a range is a mood.
4. **What does it cost next month?** List price, printed beside whatever you're paying today.

Then stop waiting for the answers and write your own exam. Take 40 real requests from your own work. Write down the correct answer to each one before you run anything. Run every model several times. Then do it all again with a second set, because the first set may only be telling you about itself. That second set cost me my best headline. It was cheap at the price.

The labs have the GPUs, the charts and the chonks. You have the work. Grade them on it.

## How I measured

- **Models and hosts.** All calls in the four general tests went through OpenRouter, with one fixed provider per model and no switching to others. Mistral served its own models. DeepSeek ran on DeepInfra.
- **Settings.** Temperature 0, reasoning on, provider default effort, the same prompts and tools for every model.
- **Runs.** One run per question on the public benchmarks and fresh problems. Three runs per goal in the sandbox. Five runs per request on tool calling, three for Large 4.
- **Counting.** A tool request or sandbox goal counts as right when the model was right in most of its runs.
- **Intervals.** Wilson 95% intervals. Repeated runs of the same goal are not independent, so for the sandbox I trust the goals more than the runs.
- **Paired comparisons.** Exact McNemar test. Flash against DeepSeek 1214 was planned: 6 to 6, p = 1.000. The US comparisons were made after the fact: p = 0.012 for gpt-oss and Nemotron, p = 0.0003 for Gemma, before correcting for seven comparisons.
- **Cost.** What OpenRouter billed, including repeated calls, divided by the number of correct answers. The list-price column doubles the Mistral figures, which matches Mistral's published prices.
- **Endpoints.** OpenRouter also offers a second, cheaper endpoint for both models, which I didn't use. By my calculation, at its undiscounted price Nano would still cost more per correct answer than DeepSeek 1214 and gpt-oss. The host matters too: the same DeepSeek 1017 tokens cost about 6.5 times more at the first provider I used than at the second. The cost table uses the cheaper one.
- **Private tests.** Seven further tests used my own material, with DeepSeek 1017 on another host. This post uses them only where it says so.

## Sources

1. Artificial Analysis. *Announcing Artificial Analysis Intelligence Index v5.1*, 18 December 2026. Scores, private test sets and weights. [Read the article](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5-1)
2. Artificial Analysis. *Mistral 5 Flash*, model page. [See the model page](https://artificialanalysis.ai/models/mistral-5-0-flash)
3. Mistral AI. *Mistral 5. Nano and Flash*, 17 December 2026. Claims, charts, sizes and list prices. [Read the announcement](https://mistral.ai/news/mistral-5)
4. Mistral AI. *Mistral 5 Flash Preview*, model card. [See the model card](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview)
5. OpenRouter. *Mistral 5 Flash* and *Mistral 5 Nano*, prices read on 22 December 2026. [Flash](https://openrouter.ai/mistralai/mistral-5-flash) and [Nano](https://openrouter.ai/mistralai/mistral-5-nano)
6. Artificial Analysis. *FrontierPhysics Benchmark*, scores read on 23 December 2026. [See the scores](https://artificialanalysis.ai/evaluations/frontierphysics)
