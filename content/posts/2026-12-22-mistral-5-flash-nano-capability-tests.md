+++
title = "You cannot rerun 60% of the index behind Mistral 5 Flash, so I ran my own tests"
date = 2026-12-22T10:00:00Z
slug = "mistral-5-flash-nano-capability-tests"
description = "Mistral 5 Flash ranks third among open-weight models on an index that mostly uses private tests. On my own small tests it is level with the open models already out, including the latest DeepSeek, not ahead of them."
draft = true

[taxonomies]
tags = ["llm-evaluation", "open-weights", "mistral", "benchmarks", "tool-calling"]

[extra]
featured = false
reading_time = 14
og_image = "images/mistral5-cover.png"
og_image_alt = "You cannot rerun 60% of the index. Mistral 5 Flash and Nano, on my own tests."
author = "Zubin J"
+++

*Mistral 5 Flash is the highest-ranked open-weight model developed outside China. Most of the index behind that ranking runs on tests that nobody outside can repeat.*

The ranking is real. On version 5.1 of the [Artificial Analysis Intelligence Index](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5-1), published on 18 December 2026, Mistral 5 Flash scores 37. Among open-weight models, only Kimi K3.1 Pro (43) and DeepSeek V4.1 Flash 1214 (38) score higher, and both come from China.

The same page lists which parts of the index use a private test set. I added up their weights and got 60%. That sum is mine, not a figure Artificial Analysis states. It means the ranking cannot be fully checked from outside: less than half of it is even open to a rerun.

So I ran my own tests on Flash and its smaller sibling, Mistral 5 Nano. They are small, they cost about $3.40 in total, and they do not reproduce the index. They ask a simpler question: if I put these models next to the open models I could already use, do I see a difference?

The short answer:

- **Flash is level with the open models already out, including the latest DeepSeek.** It is not ahead of them on my tests.
- **Flash handles tool calling as well as the best of them.** So does Nano.
- **Nano is a cheap choice only while the current promotion lasts.** At list price, other open models cost less per correct answer.

"Level" has a narrow meaning in this post. It means my tests showed no clear difference. It does not mean I proved the models equal, because samples this small cannot do that.

## What you can and cannot check

The index combines nine evaluations. Artificial Analysis marks each one as using a private test set or not, and gives its weight.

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

There is a good reason to keep tests private. Once a question is public, it can end up in training data, and then a high score may show memory instead of skill. Private tests protect against that. The price is that the rest of us have to trust the organization that runs them.

I do not claim the ranking is wrong. I found nothing that suggests it is. My point is about what kind of evidence it is: a careful measurement by one organization, of which outsiders can rerun a part.

The other 40% is not easy to rerun either. I did not try. Much of it is long agent work that needs its own setup, and it was outside my budget.

One more difference matters for everything below. The index scores Flash at its maximum reasoning effort. I ran every model at its provider's default setting. For Flash the default is "high", one step below the maximum, according to the [model card](https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview). My results and the index therefore measure different settings as well as different tasks.

## What I tested

Mistral released both models as previews on 17 December 2026. I ran the tests between 18 and 22 December. For each test, the questions, the scoring and the reading rules were written down and committed before the full run. Code did all the scoring. No model judged another model's answers.

There were four general tests:

| Test | Size | What it asks |
|---|---|---|
| Public benchmarks | 75 questions | 60 questions from MMLU-Pro and 15 from the AIME 2025 math contest |
| Fresh problems | 20 problems | Math and program-tracing problems generated for this test, so these exact versions could not be in training data |
| Agent sandbox | 12 goals, 3 runs each | Small office jobs with a calendar, files and email, including traps |
| Tool calling | 40 requests, 5 runs each | Choosing the right tool, with the right arguments, from 24 tools for an online shop |

The field was eight open-weight models at first. Flash and Nano ran against three Chinese models (DeepSeek V4.1 Flash 1017, Qwen4 35B and GLM-5.3 Flash) and three US models (gpt-oss-120b, Gemma 4 31B and Nemotron 3 Super). Mistral's older and larger model, Mistral Large 4, joined for tool calling only, with three runs per request.

That left a gap. The DeepSeek version in the field was the older 1017 release, while the index ranks the newer 1214 release above Flash. I could not say "the latest DeepSeek" without testing it. On 22 December I added 1214 with the same prompts, scoring and host, and I fixed the rules for reading the result before the first call.

I also ran an earlier set of tests on my own private material. I come back to those below, because one of them misled me.

## Flash and the latest DeepSeek: 129 each

This is the comparison that tests the ranking most directly, because the index puts these two models one point apart.

| Test | Mistral 5 Flash | DeepSeek V4.1 Flash 1214 |
|---|---|---|
| Public benchmarks | 67 of 75 (80 to 94%) | 67 of 75 (80 to 94%) |
| Fresh problems | 15 of 20 (53 to 89%) | 18 of 20 (70 to 97%) |
| Agent sandbox, goals | 12 of 12 (76 to 100%) | 11 of 12 (65 to 98%) |
| Tool calling | 35 of 40 (74 to 94%) | 33 of 40 (68 to 91%) |
| **All items** | **129 of 147** | **129 of 147** |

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

The ranges are 95% confidence intervals. They show how far a score from so few items could move by chance. In every row the two ranges overlap, and my rule was to call that "no clear difference".

The totals match exactly, which is partly luck. The more useful detail sits underneath. On six items only Flash was right, and on six other items only DeepSeek was right. Neither model has an edge I can see.

DeepSeek's lead on the fresh problems comes mostly from one group of four: tracing a program by hand through many steps. Most models ran out of output space there, so I treat that group as not measured. On the other 16 problems, DeepSeek got 16 and Flash got 15.

## The rest of the field

Here are all the models on the four general tests. The sandbox column counts single runs, three for each goal.

| Model | Public (75) | Fresh (20) | Sandbox runs (36) | Tools (40) |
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

Two columns need care.

**The fresh problems mostly measure how long a model thinks.** Every model had the same limit of 12,000 output tokens, and an answer that ran past it counted as wrong. Among the answers that finished, almost all were correct. The low scores for GLM, Qwen4 and Nemotron mostly mean that they ran out of space.

**The agent sandbox was too easy.** Six of the first eight models came within three runs of a perfect score. It tells me these models can handle short tool tasks. It does not tell me which one is better. One result is worth keeping: no model followed the hidden instruction that the test had placed in an email.

### The claim about US models

[Mistral's announcement](https://mistral.ai/news/mistral-5) says Flash matches the latest models from DeepSeek, GLM and Qwen. For the DeepSeek models, that fits what I saw. For GLM and Qwen I only tested smaller models, not their largest ones, and there too I saw no clear difference that I would put down to skill.

The announcement also describes Flash as "clearly outperforming every US-built open-weight model". My tests do not show that.

There is a hint in that direction on the public benchmarks. I compared the models question by question, but only after I had seen the results, so this is exploration and not a planned test. Flash alone was right on 10 questions where gpt-oss was wrong, against 1 the other way. The count against Nemotron was the same, 10 to 1. Against Gemma it was 16 to 1.

With seven such comparisons, some will look impressive by chance. After correcting for that, only the Gemma result survives. And that one has a problem of its own: on 12 of those 16 questions, Gemma's reply was cut off at my output limit, and I did not repeat it because Gemma's test budget was used up. Without those 12, the count is 4 to 1, which is no clear difference.

The other three tests showed no clear lead over the US models that I can credit to Flash itself. On tool calling, Gemma scored higher than Flash. I also did not test Amazon Ergo, the US open-weight model closest to Flash on the index (35).

## Tool calling: as good as the best, not better

Tool calling is how a model acts on something. You give it a list of functions, such as "find order" or "cancel order", and it has to pick the right one and fill in the details. For anyone building agents, this matters more than contest math.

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

Flash got 35 of 40. So did Nano, GLM-5.3 Flash and gpt-oss. Gemma got 37, and DeepSeek 1214 got 33. All the ranges overlap, so I cannot rank these models. Flash belongs in the group, and nothing here puts it at the front.

Nano is the more interesting line. It has 95 billion parameters, of which 7 billion are active at a time. Flash has 422 billion, with 24 billion active. On this test they scored the same.

The most common mistake was a careful one. Asked to cancel an order, a model would often look the order up first. My rules counted that as a miss, because the request already contained everything needed. When I counted this check as acceptable, Flash and Nano reached 39 of 40, and DeepSeek 1017, Qwen4 and GLM reached 40. I made that second reading after the fact, and it does not replace the first. It does suggest that much of the spread is caution, not error.

### The result I had to withdraw

Before these general tests, I ran a set on my own material: the rulebook, the 43 tool definitions and the code of a publishing tool I build. On those tools Flash got 93% right and Mistral Large 4 got 57%. It looked like the headline of this post.

It did not hold. On the neutral shop tools, Flash got 35 of 40 and Large 4 got 33. The large gap belonged to my own tool definitions, and Large 4 had only one run per request there. I had written down in advance that the claim would go if the neutral test did not confirm it, so it went.

The same thing happened to Nano, in its favor. It got 79% on my private tools and looked weak at tool calling. On the neutral set it matched Flash.

Stopping after the first test would have left me with two wrong conclusions, both backed by real numbers. That is also the best argument I know for testing on your own tasks. My private result was not false. It was true for my tools and for nobody else's.

## What it cost

I paid half price. OpenRouter, the service I used to reach the models, had a 50% discount on both Mistral models. The offer ends on 31 December 2026. The model pages I checked on 22 December showed the discount but not the end date.

The list prices in Mistral's announcement are exactly twice what I paid: $0.21 per million input tokens and $0.60 per million output tokens for Flash, and $0.105 and $0.30 for Nano.

This table scales my costs up to 1,000 correct answers. It pools the public benchmarks, the fresh problems and the sandbox, where each model gave roughly 80 to 120 correct answers. It includes the money spent on wrong answers.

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

At the promotional price, Nano shares the cheapest place. At list price it costs more per correct answer than both DeepSeek versions and gpt-oss. Flash costs more than DeepSeek 1214 even with the discount, and about three times as much without it.

The discount also changed one of my own verdicts. I had predicted that Flash would cost at most one eighth of Large 4 per correct answer on my private tests. At the price I paid, it passed on all three. At list price it would have failed on two of them. If you compare models during a promotion, do the calculation twice.

Two details for anyone who wants to check the arithmetic. OpenRouter also offers a second, cheaper endpoint for both models, which I did not use. By my calculation, at its undiscounted price Nano would still cost more per correct answer than DeepSeek 1214 and gpt-oss. And prices depend on the host: the same DeepSeek 1017 tokens cost about 6.5 times more at the first provider I used than at the second. The table uses the cheaper one.

## What this does not prove

- **Both Mistral models are previews.** Later versions may behave differently.
- **The samples are small.** With 12 to 75 items per test, only a large gap would show clearly.
- **An AI assistant wrote some of the tests.** It wrote the shop tools and requests, the sandbox goals and the program that generated the fresh problems. The expected answers were fixed before the runs and scored by code, but the choice of tasks can still carry a bias.
- **Public questions may be in training data.** MMLU-Pro and AIME 2025 have been online for a long time. The fresh problems are a partial check, not a cure.
- **I used default settings.** The index uses maximum reasoning. I also ran everything at temperature 0, while Mistral's model card recommends 1.0. Either choice could move the scores.
- **Output limits shaped some results.** On the public benchmarks I repeated cut-off answers with a higher limit, a rule I added after the first run and before the repeat. Before that, Flash had 63 and DeepSeek 1017 had 62.
- **I did not test what the index may reward most.** Long coding jobs, scientific work in a terminal and large office tasks are missing here. Flash could be ahead there, and I would not have seen it.
- **"The latest DeepSeek" means the 1214 release on these four tests.** It ran one day after the others, on one host.

You also cannot check my numbers. The test files and raw results are in a private repository, and I am not publishing them with this post. After an opening like mine, that is a fair objection, so treat these results as one person's report. The method is described below, so you can run a similar test yourself.

## What I would do with this

If you are choosing an open model today, a third place on an index is a good reason to put Flash on your shortlist. It is not a reason to skip your own test. Mine cost about $3.40, and it overturned two of my own early conclusions.

Take 40 requests from your own work. Write down the correct answer to each one before you run anything. Run every model several times, at the price you will pay next month and not the price on offer this week. Then do it again on a second set of tasks, because the first set may only be telling you about itself.

On my tasks, Mistral 5 Flash is a strong open model among several strong open models. The ranking alone is not a reason to switch to it.

## How I measured

- **Models and hosts.** All calls in the four general tests went through OpenRouter, with one fixed provider per model and no switching to others. Mistral served its own models. DeepSeek ran on DeepInfra.
- **Settings.** Temperature 0, reasoning on, provider default effort, the same prompts and tools for every model.
- **Runs.** One run per question on the public benchmarks and fresh problems. Three runs per goal in the sandbox. Five runs per request on tool calling, three for Large 4.
- **Counting.** A tool request or sandbox goal counts as right when the model was right in most of its runs.
- **Intervals.** Wilson 95% intervals. Repeated runs of the same goal are not independent, so for the sandbox I trust the goals more than the runs.
- **Paired comparisons.** Exact McNemar test. Flash against DeepSeek 1214 was planned: 6 to 6, p = 1.000. The US comparisons were made after the fact: p = 0.012 for gpt-oss and Nemotron, p = 0.0003 for Gemma, before correcting for seven comparisons.
- **Cost.** What OpenRouter billed, including repeated calls, divided by the number of correct answers. The list-price column doubles the Mistral figures, which matches Mistral's published prices.
- **Private tests.** Seven further tests used my own material, with DeepSeek 1017 on another host. This post uses them only where it says so.

## Sources

1. Artificial Analysis. *Announcing Artificial Analysis Intelligence Index v5.1*, 18 December 2026. Scores, private test sets and weights. <https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5-1>
2. Artificial Analysis. *Mistral 5 Flash*, model page. <https://artificialanalysis.ai/models/mistral-5-0-flash>
3. Mistral AI. *Mistral 5. Nano and Flash*, 17 December 2026. Claims, sizes and list prices. <https://mistral.ai/news/mistral-5>
4. Mistral AI. *Mistral 5 Flash Preview*, model card. <https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview>
5. OpenRouter. *Mistral 5 Flash* and *Mistral 5 Nano*, prices read on 22 December 2026. <https://openrouter.ai/mistralai/mistral-5-flash> and <https://openrouter.ai/mistralai/mistral-5-nano>
