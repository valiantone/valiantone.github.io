+++
title = "Agents need a memory OS. A vector index is one part of it."
date = 2026-12-08T10:00:00Z
slug = "vector-search-finds-what-looks-similar"
description = "A vector index ranks by similarity. An agent asking what was true on a given date needs more than that. Notes from our own runs and the published literature."
draft = false

[taxonomies]
tags = ["agents", "memory", "knowledge-graphs", "evaluation"]

[extra]
featured = false
reading_time = 6
author = "Zubin J"
+++

*Part 1 of a short series on agent memory: the index. Part 2 is [The vector step is where agent memory goes wrong](https://blog.bifunctional.xyz/posts/vector-step-agent-memory/), about the mapping.*

*A vector index answers "what looks like this?" An agent has to answer "what was true when I asked?" Those are different questions, and most memory stacks only answer the first.*

Ask a memory-backed agent which rule applied on a given date. It will usually find a rule. It may even find the right document. Then it picks the passage that reads most like the question, and that passage may have stopped applying last spring.

That failure is easy to miss, because the answer reads fluently, and a wrong answer in good grammar is the hardest kind to catch. The agent is not making things up. It is retrieving what is closest in meaning and presenting it as current. Nobody lied. The index simply answered a different question than the one you asked.

## Memory is becoming infrastructure

The most useful framing I have read comes from [the MemOS paper](https://arxiv.org/abs/2507.03724). It argues that large language models lack well-defined memory management, and it proposes treating memory as a manageable system resource. Its basic unit carries content plus metadata such as provenance and versioning, and memories can be composed, migrated and fused over time.

I agree with the framing, and it changes the questions. Once memory is a resource, you stop asking how to find a passage and start asking operational questions. Who wrote this? When did it become true? When did it stop? What replaced it? Which of two conflicting records wins, and why?

A vector index can help with the first part of that. It was never designed to answer the rest.

<figure class="fig-inline">
<div class="fig-art-wrap">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 700" class="fig-art fig-light" role="img" aria-label="A vector index is one layer of a memory system">
<defs>
<linearGradient id="ocl-hair" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#ffafda"/><stop offset="100%" stop-color="#9fe3c8"/></linearGradient>
<marker id="ocl-aw" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#bf1370"/></marker>
<marker id="ocl-ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#00634d"/></marker>
</defs>
<text x="800" y="62" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="30" fill="#032b22">A vector index is one layer</text>
<g transform="translate(1532,54)" fill="none" stroke="#032b22" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M 0 -8 L 0 10"/><path d="M 0 -8 C -3 -15, -7 -17, -9 -16"/><path d="M 0 -8 C 3 -15, 7 -17, 9 -16"/><path d="M 0 -4 C -12 -14, -22 -10, -18 0 C -14 6, -4 3, 0 0"/><path d="M 0 -4 C 12 -14, 22 -10, 18 0 C 14 6, 4 3, 0 0"/><path d="M 0 1 C -10 2, -16 10, -10 14 C -5 16, -2 9, 0 6"/><path d="M 0 1 C 10 2, 16 10, 10 14 C 5 16, 2 9, 0 6"/><circle cx="-10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/><circle cx="10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/></g>
<rect x="150" y="110" width="860" height="72" fill="none" stroke="#032b22" stroke-width="1.25"/>
<text x="174" y="151.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#032b22">Abstention</text>
<text x="986" y="151.0" text-anchor="end" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#032b22">Is the answer here at all?</text>
<rect x="150" y="206" width="860" height="72" fill="none" stroke="#032b22" stroke-width="1.25"/>
<text x="174" y="247.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#032b22">Conflict rules</text>
<text x="986" y="247.0" text-anchor="end" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#032b22">Which record wins, and why?</text>
<rect x="150" y="302" width="860" height="72" fill="none" stroke="#032b22" stroke-width="1.25"/>
<text x="174" y="343.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#032b22">Time</text>
<text x="986" y="343.0" text-anchor="end" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#032b22">What was true on this date?</text>
<rect x="150" y="398" width="860" height="72" fill="none" stroke="#032b22" stroke-width="1.25"/>
<text x="174" y="439.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#032b22">Provenance</text>
<text x="986" y="439.0" text-anchor="end" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#032b22">Who wrote it, and what replaced it?</text>
<rect x="150" y="494" width="860" height="72" fill="#bf1370" fill-opacity="0.14" stroke="#bf1370" stroke-width="1.75"/>
<text x="174" y="535.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#bf1370">Vector index</text>
<text x="986" y="535.0" text-anchor="end" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#032b22">What reads like the question?</text>
<path d="M1038 110 L1052 110 L1052 470 L1038 470" fill="none" stroke="#00634d" stroke-width="1.5"/>
<text x="1072" y="282.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#00634d">Not what a vector</text>
<text x="1072" y="306.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#00634d">index was built to do.</text>
<path d="M1038 494 L1052 494 L1052 566 L1038 566" fill="none" stroke="#bf1370" stroke-width="1.5"/>
<text x="1072" y="522.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#bf1370">What it does well:</text>
<text x="1072" y="546.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#bf1370">find what looks alike.</text>
<text x="800" y="660" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">The index answers the bottom question. The four above need the system around it.</text>
</svg>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 700" class="fig-art fig-dark" role="img" aria-label="A vector index is one layer of a memory system">
<defs>
<linearGradient id="ocd-hair" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#ffafda"/><stop offset="100%" stop-color="#40ffb5"/></linearGradient>
<marker id="ocd-aw" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#ffafda"/></marker>
<marker id="ocd-ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#40ffb5"/></marker>
</defs>
<text x="800" y="62" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="30" fill="#efede7">A vector index is one layer</text>
<g transform="translate(1532,54)" fill="none" stroke="#efede7" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M 0 -8 L 0 10"/><path d="M 0 -8 C -3 -15, -7 -17, -9 -16"/><path d="M 0 -8 C 3 -15, 7 -17, 9 -16"/><path d="M 0 -4 C -12 -14, -22 -10, -18 0 C -14 6, -4 3, 0 0"/><path d="M 0 -4 C 12 -14, 22 -10, 18 0 C 14 6, 4 3, 0 0"/><path d="M 0 1 C -10 2, -16 10, -10 14 C -5 16, -2 9, 0 6"/><path d="M 0 1 C 10 2, 16 10, 10 14 C 5 16, 2 9, 0 6"/><circle cx="-10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/><circle cx="10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/></g>
<rect x="150" y="110" width="860" height="72" fill="none" stroke="#efede7" stroke-width="1.25"/>
<text x="174" y="151.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#efede7">Abstention</text>
<text x="986" y="151.0" text-anchor="end" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#efede7">Is the answer here at all?</text>
<rect x="150" y="206" width="860" height="72" fill="none" stroke="#efede7" stroke-width="1.25"/>
<text x="174" y="247.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#efede7">Conflict rules</text>
<text x="986" y="247.0" text-anchor="end" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#efede7">Which record wins, and why?</text>
<rect x="150" y="302" width="860" height="72" fill="none" stroke="#efede7" stroke-width="1.25"/>
<text x="174" y="343.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#efede7">Time</text>
<text x="986" y="343.0" text-anchor="end" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#efede7">What was true on this date?</text>
<rect x="150" y="398" width="860" height="72" fill="none" stroke="#efede7" stroke-width="1.25"/>
<text x="174" y="439.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#efede7">Provenance</text>
<text x="986" y="439.0" text-anchor="end" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#efede7">Who wrote it, and what replaced it?</text>
<rect x="150" y="494" width="860" height="72" fill="#ffafda" fill-opacity="0.14" stroke="#ffafda" stroke-width="1.75"/>
<text x="174" y="535.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#ffafda">Vector index</text>
<text x="986" y="535.0" text-anchor="end" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#efede7">What reads like the question?</text>
<path d="M1038 110 L1052 110 L1052 470 L1038 470" fill="none" stroke="#40ffb5" stroke-width="1.5"/>
<text x="1072" y="282.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#40ffb5">Not what a vector</text>
<text x="1072" y="306.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#40ffb5">index was built to do.</text>
<path d="M1038 494 L1052 494 L1052 566 L1038 566" fill="none" stroke="#ffafda" stroke-width="1.5"/>
<text x="1072" y="522.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#ffafda">What it does well:</text>
<text x="1072" y="546.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#ffafda">find what looks alike.</text>
<text x="800" y="660" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">The index answers the bottom question. The four above need the system around it.</text>
</svg>
</div>
<figcaption>Figure 1. A vector index answers one of five questions. The other four need the system around it. Schematic, no data.</figcaption>
</figure>

## Similarity is one operation

A vector index ranks by how close a passage is in meaning to a query. It does not read dates. It does not know that a record was superseded, or that a term ended on a Friday. Nothing in the ranking carries the idea that a fact has a window of validity.

<figure class="fig-inline">
<div class="fig-art-wrap">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 700" class="fig-art fig-light" role="img" aria-label="One rule with two versions and a question about 12 May">
<defs>
<linearGradient id="oal-hair" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#ffafda"/><stop offset="100%" stop-color="#9fe3c8"/></linearGradient>
<marker id="oal-aw" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#bf1370"/></marker>
<marker id="oal-ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#00634d"/></marker>
</defs>
<text x="800" y="62" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="30" fill="#032b22">One rule, two versions, one question</text>
<g transform="translate(1532,54)" fill="none" stroke="#032b22" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M 0 -8 L 0 10"/><path d="M 0 -8 C -3 -15, -7 -17, -9 -16"/><path d="M 0 -8 C 3 -15, 7 -17, 9 -16"/><path d="M 0 -4 C -12 -14, -22 -10, -18 0 C -14 6, -4 3, 0 0"/><path d="M 0 -4 C 12 -14, 22 -10, 18 0 C 14 6, 4 3, 0 0"/><path d="M 0 1 C -10 2, -16 10, -10 14 C -5 16, -2 9, 0 6"/><path d="M 0 1 C 10 2, 16 10, 10 14 C 5 16, 2 9, 0 6"/><circle cx="-10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/><circle cx="10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/></g>
<line x1="120" y1="330" x2="1480" y2="330" stroke="#032b22" stroke-width="1.5" stroke-opacity="1"/>
<line x1="120.0" y1="330" x2="120.0" y2="338" stroke="#032b22" stroke-width="1.25" stroke-opacity="1"/>
<line x1="233.33333333333331" y1="330" x2="233.33333333333331" y2="338" stroke="#032b22" stroke-width="1.25" stroke-opacity="1"/>
<line x1="346.66666666666663" y1="330" x2="346.66666666666663" y2="338" stroke="#032b22" stroke-width="1.25" stroke-opacity="1"/>
<line x1="460.0" y1="330" x2="460.0" y2="338" stroke="#032b22" stroke-width="1.25" stroke-opacity="1"/>
<line x1="573.3333333333333" y1="330" x2="573.3333333333333" y2="338" stroke="#032b22" stroke-width="1.25" stroke-opacity="1"/>
<line x1="686.6666666666666" y1="330" x2="686.6666666666666" y2="338" stroke="#032b22" stroke-width="1.25" stroke-opacity="1"/>
<line x1="800.0" y1="330" x2="800.0" y2="338" stroke="#032b22" stroke-width="1.25" stroke-opacity="1"/>
<line x1="913.3333333333333" y1="330" x2="913.3333333333333" y2="338" stroke="#032b22" stroke-width="1.25" stroke-opacity="1"/>
<line x1="1026.6666666666665" y1="330" x2="1026.6666666666665" y2="338" stroke="#032b22" stroke-width="1.25" stroke-opacity="1"/>
<line x1="1140.0" y1="330" x2="1140.0" y2="338" stroke="#032b22" stroke-width="1.25" stroke-opacity="1"/>
<line x1="1253.3333333333333" y1="330" x2="1253.3333333333333" y2="338" stroke="#032b22" stroke-width="1.25" stroke-opacity="1"/>
<line x1="1366.6666666666665" y1="330" x2="1366.6666666666665" y2="338" stroke="#032b22" stroke-width="1.25" stroke-opacity="1"/>
<line x1="1480.0" y1="330" x2="1480.0" y2="338" stroke="#032b22" stroke-width="1.25" stroke-opacity="1"/>
<text x="176.7" y="362" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#032b22">Jan</text>
<text x="290.0" y="362" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#032b22">Feb</text>
<text x="403.3" y="362" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#032b22">Mar</text>
<text x="516.7" y="362" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#032b22">Apr</text>
<text x="630.0" y="362" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#032b22">May</text>
<text x="743.3" y="362" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#032b22">Jun</text>
<text x="856.7" y="362" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#032b22">Jul</text>
<text x="970.0" y="362" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#032b22">Aug</text>
<text x="1083.3" y="362" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#032b22">Sep</text>
<text x="1196.7" y="362" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#032b22">Oct</text>
<text x="1310.0" y="362" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#032b22">Nov</text>
<text x="1423.3" y="362" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#032b22">Dec</text>
<rect x="120" y="250" width="340.0" height="50" fill="#032b22" fill-opacity="0.06" stroke="#032b22" stroke-width="1.25"/>
<text x="290.0" y="281" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">version 1</text>
<text x="120" y="238" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#032b22">valid January to March</text>
<rect x="460.0" y="250" width="1020.0" height="50" fill="#00634d" fill-opacity="0.14" stroke="#00634d" stroke-width="1.25"/>
<text x="970.0" y="281" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">version 2</text>
<text x="1480" y="238" text-anchor="end" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#032b22">valid from April, replaces version 1</text>
<line x1="613.5" y1="168" x2="613.5" y2="330" stroke="#bf1370" stroke-width="1.5" stroke-opacity="1" stroke-dasharray="6 5"/>
<circle cx="613.5" cy="330" r="4.5" fill="#bf1370"/>
<text x="613.5" y="152" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#bf1370">12 May: which rule applied?</text>
<rect x="120" y="430" width="620" height="150" fill="none" stroke="#032b22" stroke-width="1.25"/>
<rect x="860" y="430" width="620" height="150" fill="none" stroke="#00634d" stroke-width="1.5"/>
<text x="430.0" y="468" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#032b22">Similarity ranking</text>
<text x="430.0" y="506" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#032b22">picks version 1: its wording is</text>
<text x="430.0" y="528" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#032b22">closest to the question.</text>
<text x="430.0" y="560" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#bf1370">Fluent, and out of date since March.</text>
<text x="1170.0" y="468" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#00634d">Time-aware memory</text>
<text x="1170.0" y="506" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#032b22">picks version 2: the one</text>
<text x="1170.0" y="528" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#032b22">that was valid on 12 May.</text>
<text x="1170.0" y="560" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#00634d">Needs dates stored with the record.</text>
<path d="M370 430 L370 304" fill="none" stroke="#bf1370" stroke-width="1.5" stroke-linecap="square" marker-end="url(#oal-aw)"/>
<path d="M1010 430 L1010 304" fill="none" stroke="#00634d" stroke-width="1.5" stroke-linecap="square" marker-end="url(#oal-ar)"/>
<text x="800" y="640" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">Same records, same question. Only the second reads the dates.</text>
</svg>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 700" class="fig-art fig-dark" role="img" aria-label="One rule with two versions and a question about 12 May">
<defs>
<linearGradient id="oad-hair" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#ffafda"/><stop offset="100%" stop-color="#40ffb5"/></linearGradient>
<marker id="oad-aw" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#ffafda"/></marker>
<marker id="oad-ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#40ffb5"/></marker>
</defs>
<text x="800" y="62" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="30" fill="#efede7">One rule, two versions, one question</text>
<g transform="translate(1532,54)" fill="none" stroke="#efede7" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M 0 -8 L 0 10"/><path d="M 0 -8 C -3 -15, -7 -17, -9 -16"/><path d="M 0 -8 C 3 -15, 7 -17, 9 -16"/><path d="M 0 -4 C -12 -14, -22 -10, -18 0 C -14 6, -4 3, 0 0"/><path d="M 0 -4 C 12 -14, 22 -10, 18 0 C 14 6, 4 3, 0 0"/><path d="M 0 1 C -10 2, -16 10, -10 14 C -5 16, -2 9, 0 6"/><path d="M 0 1 C 10 2, 16 10, 10 14 C 5 16, 2 9, 0 6"/><circle cx="-10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/><circle cx="10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/></g>
<line x1="120" y1="330" x2="1480" y2="330" stroke="#efede7" stroke-width="1.5" stroke-opacity="1"/>
<line x1="120.0" y1="330" x2="120.0" y2="338" stroke="#efede7" stroke-width="1.25" stroke-opacity="1"/>
<line x1="233.33333333333331" y1="330" x2="233.33333333333331" y2="338" stroke="#efede7" stroke-width="1.25" stroke-opacity="1"/>
<line x1="346.66666666666663" y1="330" x2="346.66666666666663" y2="338" stroke="#efede7" stroke-width="1.25" stroke-opacity="1"/>
<line x1="460.0" y1="330" x2="460.0" y2="338" stroke="#efede7" stroke-width="1.25" stroke-opacity="1"/>
<line x1="573.3333333333333" y1="330" x2="573.3333333333333" y2="338" stroke="#efede7" stroke-width="1.25" stroke-opacity="1"/>
<line x1="686.6666666666666" y1="330" x2="686.6666666666666" y2="338" stroke="#efede7" stroke-width="1.25" stroke-opacity="1"/>
<line x1="800.0" y1="330" x2="800.0" y2="338" stroke="#efede7" stroke-width="1.25" stroke-opacity="1"/>
<line x1="913.3333333333333" y1="330" x2="913.3333333333333" y2="338" stroke="#efede7" stroke-width="1.25" stroke-opacity="1"/>
<line x1="1026.6666666666665" y1="330" x2="1026.6666666666665" y2="338" stroke="#efede7" stroke-width="1.25" stroke-opacity="1"/>
<line x1="1140.0" y1="330" x2="1140.0" y2="338" stroke="#efede7" stroke-width="1.25" stroke-opacity="1"/>
<line x1="1253.3333333333333" y1="330" x2="1253.3333333333333" y2="338" stroke="#efede7" stroke-width="1.25" stroke-opacity="1"/>
<line x1="1366.6666666666665" y1="330" x2="1366.6666666666665" y2="338" stroke="#efede7" stroke-width="1.25" stroke-opacity="1"/>
<line x1="1480.0" y1="330" x2="1480.0" y2="338" stroke="#efede7" stroke-width="1.25" stroke-opacity="1"/>
<text x="176.7" y="362" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#efede7">Jan</text>
<text x="290.0" y="362" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#efede7">Feb</text>
<text x="403.3" y="362" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#efede7">Mar</text>
<text x="516.7" y="362" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#efede7">Apr</text>
<text x="630.0" y="362" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#efede7">May</text>
<text x="743.3" y="362" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#efede7">Jun</text>
<text x="856.7" y="362" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#efede7">Jul</text>
<text x="970.0" y="362" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#efede7">Aug</text>
<text x="1083.3" y="362" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#efede7">Sep</text>
<text x="1196.7" y="362" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#efede7">Oct</text>
<text x="1310.0" y="362" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#efede7">Nov</text>
<text x="1423.3" y="362" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#efede7">Dec</text>
<rect x="120" y="250" width="340.0" height="50" fill="#efede7" fill-opacity="0.06" stroke="#efede7" stroke-width="1.25"/>
<text x="290.0" y="281" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">version 1</text>
<text x="120" y="238" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#efede7">valid January to March</text>
<rect x="460.0" y="250" width="1020.0" height="50" fill="#40ffb5" fill-opacity="0.14" stroke="#40ffb5" stroke-width="1.25"/>
<text x="970.0" y="281" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">version 2</text>
<text x="1480" y="238" text-anchor="end" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#efede7">valid from April, replaces version 1</text>
<line x1="613.5" y1="168" x2="613.5" y2="330" stroke="#ffafda" stroke-width="1.5" stroke-opacity="1" stroke-dasharray="6 5"/>
<circle cx="613.5" cy="330" r="4.5" fill="#ffafda"/>
<text x="613.5" y="152" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#ffafda">12 May: which rule applied?</text>
<rect x="120" y="430" width="620" height="150" fill="none" stroke="#efede7" stroke-width="1.25"/>
<rect x="860" y="430" width="620" height="150" fill="none" stroke="#40ffb5" stroke-width="1.5"/>
<text x="430.0" y="468" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#efede7">Similarity ranking</text>
<text x="430.0" y="506" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#efede7">picks version 1: its wording is</text>
<text x="430.0" y="528" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#efede7">closest to the question.</text>
<text x="430.0" y="560" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#ffafda">Fluent, and out of date since March.</text>
<text x="1170.0" y="468" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#40ffb5">Time-aware memory</text>
<text x="1170.0" y="506" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#efede7">picks version 2: the one</text>
<text x="1170.0" y="528" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#efede7">that was valid on 12 May.</text>
<text x="1170.0" y="560" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#40ffb5">Needs dates stored with the record.</text>
<path d="M370 430 L370 304" fill="none" stroke="#ffafda" stroke-width="1.5" stroke-linecap="square" marker-end="url(#oad-aw)"/>
<path d="M1010 430 L1010 304" fill="none" stroke="#40ffb5" stroke-width="1.5" stroke-linecap="square" marker-end="url(#oad-ar)"/>
<text x="800" y="640" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">Same records, same question. Only the second reads the dates.</text>
</svg>
</div>
<figcaption>Figure 2. One rule changes in April. A similarity ranking picks the version that reads most like the question, not the one that applied on the date asked. Schematic, no data.</figcaption>
</figure>

Graph stores built on top of vectors inherit the same blindness unless someone writes the time rules in. [Zep's paper](https://arxiv.org/abs/2501.13956) makes the point from the other side. Its engine, [Graphiti](https://github.com/getzep/graphiti), keeps two timelines, one for when events happened and one for when the system learned about them, and it marks edges invalid when newer information contradicts them.

Those are design choices, and they cost something to maintain. The point is that the literature treats time as a first-class problem, not a retrieval detail.

## The benchmarks say the same

[LongMemEval](https://arxiv.org/abs/2410.10813) tests five long-term memory abilities in chat assistants: information extraction, multi-session reasoning, temporal reasoning, knowledge updates, and abstention. Its authors report that commercial chat assistants and long-context models showed about a 30 percent accuracy drop when they had to remember information across sustained interactions.

Two of those five abilities are about time. They are also the two a similarity ranking has the least to say about.

Vendor papers report their own results, and the Zep numbers are self-reported. I would read them as a direction, not a verdict.

## What our runs showed

We ran ninety questions over a public-record corpus. Sixty-two of them depended on time: which record was valid on a given date, or which term had been replaced by a later one. Our own code scored every answer from the run records, and no outside testers were involved. This is a smaller and different run from the 500-history benchmark in our companion piece, [The vector step is where agent memory goes wrong](https://blog.bifunctional.xyz/posts/vector-step-agent-memory/). That one measures search. This one asks what happens when time matters.

**Share answered correctly, time-dependent questions**

- [Cognee](https://github.com/topoteretes/cognee): about 53 percent
- [Mem0](https://github.com/mem0ai/mem0): about 56 percent
- A third memory layer, ours and not yet released: about 89 percent

Two honest notes on those numbers. With 62 questions, one answer is worth about 1.6 points, so a gap of a few points is noise. This gap is not a few points. And the third layer is ours, which is why it stays unnamed: this post is about the problem, and a number from a system nobody can try yet is a vendor number. Read it the way I asked you to read Zep's.

On the questions that did not depend on time, the first two stacks did as well as the third or better. The gap opened on time.

The two stacks failed in different ways. One mostly declined to answer, which suggests the right record never reached the model. The other answered wrongly more often, which means the model acted on something it was given. The run records did not capture what was retrieved, so I cannot prove which records were at fault. This is inference from a small run. Cognee and Mem0 are both well-regarded tools, and one small run is a snapshot, not a ruling on either.

We did not measure the failure many teams worry about first: a bad entity merge that pulls the graph into the wrong neighbourhood. That remains a hypothesis. The time failure is the one these runs measured.

## What this does not prove

The runs support a narrower claim than the thesis we started with. The thesis is that vector-to-graph mapping is the bottleneck: the step where records are matched to entities and linked into a graph. These runs did not measure that step. They measured time, and time failed in both stacks while a third layer did much better.

That is evidence that the time problem is architectural. It is not evidence that the mapping step is the cause. The third layer could have won on time for reasons unrelated to mapping, and the stacks that lost could have lost for reasons unrelated to it.

To test the claim properly, a run would need to record entity-match precision and recall, duplicate nodes, wrong merges, and whether the vector and graph stores still agree after an update. None of those was captured here. Until they are, the mapping thesis stays a hypothesis, and the time result stands on its own.

## What a memory OS has to do

Here is the argument, stated as requirements rather than a design:

- Every fact carries when it became true and when, if ever, it stopped.
- Every fact carries where it came from and what replaced it.
- When two records conflict, the system decides by a rule it can explain, and says so.
- When the answer is not in memory, the agent says so instead of guessing from the nearest passage.

None of that is exotic, and none of it is what a vector index was built to do. A production memory system has to do all four.

<figure class="fig-inline">
<div class="fig-art-wrap">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 700" class="fig-art fig-light" role="img" aria-label="One memory record and what each field is for">
<defs>
<linearGradient id="obl-hair" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#ffafda"/><stop offset="100%" stop-color="#9fe3c8"/></linearGradient>
<marker id="obl-aw" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#bf1370"/></marker>
<marker id="obl-ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#00634d"/></marker>
</defs>
<text x="800" y="62" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="30" fill="#032b22">What a record has to carry</text>
<g transform="translate(1532,54)" fill="none" stroke="#032b22" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M 0 -8 L 0 10"/><path d="M 0 -8 C -3 -15, -7 -17, -9 -16"/><path d="M 0 -8 C 3 -15, 7 -17, 9 -16"/><path d="M 0 -4 C -12 -14, -22 -10, -18 0 C -14 6, -4 3, 0 0"/><path d="M 0 -4 C 12 -14, 22 -10, 18 0 C 14 6, 4 3, 0 0"/><path d="M 0 1 C -10 2, -16 10, -10 14 C -5 16, -2 9, 0 6"/><path d="M 0 1 C 10 2, 16 10, 10 14 C 5 16, 2 9, 0 6"/><circle cx="-10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/><circle cx="10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/></g>
<rect x="120" y="110" width="700" height="364" fill="none" stroke="#032b22" stroke-width="1.5"/>
<text x="140" y="139" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#00634d">one memory record</text>
<line x1="120" y1="154" x2="820" y2="154" stroke="#032b22" stroke-width="1.25" stroke-opacity="1"/>
<text x="140" y="191.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">content</text>
<text x="800" y="191.0" text-anchor="end" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#032b22">Maximum raised to 40,000</text>
<line x1="120" y1="218" x2="820" y2="218" stroke="#032b22" stroke-width="1.25" stroke-opacity="0.35"/>
<text x="140" y="255.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">valid_from</text>
<text x="800" y="255.0" text-anchor="end" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#032b22">2026-04-01</text>
<line x1="120" y1="282" x2="820" y2="282" stroke="#032b22" stroke-width="1.25" stroke-opacity="0.35"/>
<text x="140" y="319.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">valid_to</text>
<text x="800" y="319.0" text-anchor="end" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#032b22">open</text>
<line x1="120" y1="346" x2="820" y2="346" stroke="#032b22" stroke-width="1.25" stroke-opacity="0.35"/>
<text x="140" y="383.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">source</text>
<text x="800" y="383.0" text-anchor="end" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#032b22">contract, amendment 2</text>
<line x1="120" y1="410" x2="820" y2="410" stroke="#032b22" stroke-width="1.25" stroke-opacity="0.35"/>
<text x="140" y="447.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">superseded_by</text>
<text x="800" y="447.0" text-anchor="end" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#032b22">none yet</text>
<rect x="960" y="110" width="560" height="96" fill="none" stroke="#00634d" stroke-width="1.5"/>
<circle cx="998" cy="158.0" r="17" fill="none" stroke="#00634d" stroke-width="1.5"/>
<text x="998" y="163.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#00634d">1</text>
<text x="1034" y="154.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">when it became true,</text>
<text x="1034" y="178.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">and when it stopped</text>
<path d="M820 250.0 L850 250.0 L850 314.0 L820 314.0" fill="none" stroke="#00634d" stroke-width="1.5"/>
<path d="M850 282.0 L890 282.0 L890 158.0 L956 158.0" fill="none" stroke="#00634d" stroke-width="1.5" stroke-linecap="square" marker-end="url(#obl-ar)"/>
<rect x="960" y="230" width="560" height="96" fill="none" stroke="#00634d" stroke-width="1.5"/>
<circle cx="998" cy="278.0" r="17" fill="none" stroke="#00634d" stroke-width="1.5"/>
<text x="998" y="283.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#00634d">2</text>
<text x="1034" y="274.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">where it came from,</text>
<text x="1034" y="298.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">and what replaced it</text>
<path d="M820 378.0 L850 378.0 L850 442.0 L820 442.0" fill="none" stroke="#00634d" stroke-width="1.5"/>
<path d="M850 410.0 L890 410.0 L890 278.0 L956 278.0" fill="none" stroke="#00634d" stroke-width="1.5" stroke-linecap="square" marker-end="url(#obl-ar)"/>
<rect x="960" y="350" width="560" height="96" fill="none" stroke="#bf1370" stroke-width="1.5" stroke-dasharray="7 5"/>
<circle cx="998" cy="398.0" r="17" fill="none" stroke="#bf1370" stroke-width="1.5"/>
<text x="998" y="403.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#bf1370">3</text>
<text x="1034" y="394.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">decide conflicts by a rule</text>
<text x="1034" y="418.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">it can explain</text>
<rect x="960" y="470" width="560" height="96" fill="none" stroke="#bf1370" stroke-width="1.5" stroke-dasharray="7 5"/>
<circle cx="998" cy="518.0" r="17" fill="none" stroke="#bf1370" stroke-width="1.5"/>
<text x="998" y="523.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#bf1370">4</text>
<text x="1034" y="514.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">say so when the answer</text>
<text x="1034" y="538.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">is not in memory</text>
<text x="1240" y="598" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#bf1370">3 and 4 live in the system around the record.</text>
<text x="800" y="660" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#032b22">Solid boxes are stored with each record. Dashed boxes are rules the memory applies.</text>
</svg>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 700" class="fig-art fig-dark" role="img" aria-label="One memory record and what each field is for">
<defs>
<linearGradient id="obd-hair" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#ffafda"/><stop offset="100%" stop-color="#40ffb5"/></linearGradient>
<marker id="obd-aw" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#ffafda"/></marker>
<marker id="obd-ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#40ffb5"/></marker>
</defs>
<text x="800" y="62" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="30" fill="#efede7">What a record has to carry</text>
<g transform="translate(1532,54)" fill="none" stroke="#efede7" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M 0 -8 L 0 10"/><path d="M 0 -8 C -3 -15, -7 -17, -9 -16"/><path d="M 0 -8 C 3 -15, 7 -17, 9 -16"/><path d="M 0 -4 C -12 -14, -22 -10, -18 0 C -14 6, -4 3, 0 0"/><path d="M 0 -4 C 12 -14, 22 -10, 18 0 C 14 6, 4 3, 0 0"/><path d="M 0 1 C -10 2, -16 10, -10 14 C -5 16, -2 9, 0 6"/><path d="M 0 1 C 10 2, 16 10, 10 14 C 5 16, 2 9, 0 6"/><circle cx="-10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/><circle cx="10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/></g>
<rect x="120" y="110" width="700" height="364" fill="none" stroke="#efede7" stroke-width="1.5"/>
<text x="140" y="139" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#40ffb5">one memory record</text>
<line x1="120" y1="154" x2="820" y2="154" stroke="#efede7" stroke-width="1.25" stroke-opacity="1"/>
<text x="140" y="191.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">content</text>
<text x="800" y="191.0" text-anchor="end" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#efede7">Maximum raised to 40,000</text>
<line x1="120" y1="218" x2="820" y2="218" stroke="#efede7" stroke-width="1.25" stroke-opacity="0.35"/>
<text x="140" y="255.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">valid_from</text>
<text x="800" y="255.0" text-anchor="end" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#efede7">2026-04-01</text>
<line x1="120" y1="282" x2="820" y2="282" stroke="#efede7" stroke-width="1.25" stroke-opacity="0.35"/>
<text x="140" y="319.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">valid_to</text>
<text x="800" y="319.0" text-anchor="end" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#efede7">open</text>
<line x1="120" y1="346" x2="820" y2="346" stroke="#efede7" stroke-width="1.25" stroke-opacity="0.35"/>
<text x="140" y="383.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">source</text>
<text x="800" y="383.0" text-anchor="end" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#efede7">contract, amendment 2</text>
<line x1="120" y1="410" x2="820" y2="410" stroke="#efede7" stroke-width="1.25" stroke-opacity="0.35"/>
<text x="140" y="447.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">superseded_by</text>
<text x="800" y="447.0" text-anchor="end" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#efede7">none yet</text>
<rect x="960" y="110" width="560" height="96" fill="none" stroke="#40ffb5" stroke-width="1.5"/>
<circle cx="998" cy="158.0" r="17" fill="none" stroke="#40ffb5" stroke-width="1.5"/>
<text x="998" y="163.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#40ffb5">1</text>
<text x="1034" y="154.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">when it became true,</text>
<text x="1034" y="178.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">and when it stopped</text>
<path d="M820 250.0 L850 250.0 L850 314.0 L820 314.0" fill="none" stroke="#40ffb5" stroke-width="1.5"/>
<path d="M850 282.0 L890 282.0 L890 158.0 L956 158.0" fill="none" stroke="#40ffb5" stroke-width="1.5" stroke-linecap="square" marker-end="url(#obd-ar)"/>
<rect x="960" y="230" width="560" height="96" fill="none" stroke="#40ffb5" stroke-width="1.5"/>
<circle cx="998" cy="278.0" r="17" fill="none" stroke="#40ffb5" stroke-width="1.5"/>
<text x="998" y="283.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#40ffb5">2</text>
<text x="1034" y="274.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">where it came from,</text>
<text x="1034" y="298.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">and what replaced it</text>
<path d="M820 378.0 L850 378.0 L850 442.0 L820 442.0" fill="none" stroke="#40ffb5" stroke-width="1.5"/>
<path d="M850 410.0 L890 410.0 L890 278.0 L956 278.0" fill="none" stroke="#40ffb5" stroke-width="1.5" stroke-linecap="square" marker-end="url(#obd-ar)"/>
<rect x="960" y="350" width="560" height="96" fill="none" stroke="#ffafda" stroke-width="1.5" stroke-dasharray="7 5"/>
<circle cx="998" cy="398.0" r="17" fill="none" stroke="#ffafda" stroke-width="1.5"/>
<text x="998" y="403.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#ffafda">3</text>
<text x="1034" y="394.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">decide conflicts by a rule</text>
<text x="1034" y="418.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">it can explain</text>
<rect x="960" y="470" width="560" height="96" fill="none" stroke="#ffafda" stroke-width="1.5" stroke-dasharray="7 5"/>
<circle cx="998" cy="518.0" r="17" fill="none" stroke="#ffafda" stroke-width="1.5"/>
<text x="998" y="523.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#ffafda">4</text>
<text x="1034" y="514.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">say so when the answer</text>
<text x="1034" y="538.0" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">is not in memory</text>
<text x="1240" y="598" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#ffafda">3 and 4 live in the system around the record.</text>
<text x="800" y="660" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#efede7">Solid boxes are stored with each record. Dashed boxes are rules the memory applies.</text>
</svg>
</div>
<figcaption>Figure 3. One memory record and what each field is for. Fields 1 and 2 are stored with the record. Rules 3 and 4 belong to the memory around it. Schematic, no data.</figcaption>
</figure>

Similarity tells you what to look at. An agent still has to know what was true when it asked.

We are building a memory system of our own, so weigh my opinions accordingly. This post is about the problem it has to solve, and I would rather you argue with the problem than take my word for the product.

## Sources

1. MemOS: A Memory OS for AI System. arXiv:2507.03724. <https://arxiv.org/abs/2507.03724>
2. Zep: a temporal knowledge graph architecture for agent memory. arXiv:2501.13956. <https://arxiv.org/abs/2501.13956>
3. Graphiti, the open-source engine behind Zep. <https://github.com/getzep/graphiti>
4. Wu et al. LongMemEval: benchmarking chat assistants on long-term interactive memory. arXiv:2410.10813. <https://arxiv.org/abs/2410.10813>
5. Cognee. <https://github.com/topoteretes/cognee>
6. Mem0. <https://github.com/mem0ai/mem0>
