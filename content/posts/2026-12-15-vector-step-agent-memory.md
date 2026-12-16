+++
title = "The vector step is where agent memory goes wrong"
date = 2026-12-15T10:00:00Z
slug = "vector-step-agent-memory"
description = "Memory tools map each record into vectors and graphs at write time. On the same 500 histories, that one step decided what could be found, what it cost, and how far the answers depended on the model."
draft = false

[taxonomies]
tags = ["agent-memory", "vector-search", "graph-rag", "benchmarks", "ai-agents"]

[extra]
featured = false
reading_time = 11
author = "Zubin J"
mirror = ["devto"]
+++

*Part 2 of a short series on agent memory: the mapping. Part 1 is [Agents need a memory OS. A vector index is one part of it.](https://blog.bifunctional.xyz/posts/vector-search-finds-what-looks-similar/), about the index.*

Ask a memory-backed agent what a supplier was paid last quarter, and it answers from whatever its store could find. Whether that answer is right depends on a step most people never look at: the moment the record was written.

Most memory tools for agents work the same way. They turn each piece of text into a vector, a list of numbers that places the text near similar text. Some also build a graph of people, companies and events on top. At question time they search that store and hand the results to a language model, which writes the answer.

The step people skip is the first one. When a record is written, the tool maps it into that space and decides what it connects to. That happens once per record, long before anyone asks a question. By the time you do ask, most of the answer is already set.

<figure class="fig-inline">
<div class="fig-art-wrap">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 700" class="fig-art fig-light" role="img" aria-label="Write time and question time, one schematic">
<defs>
<linearGradient id="f1l-hair" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#ffafda"/><stop offset="100%" stop-color="#9fe3c8"/></linearGradient>
<marker id="f1l-aw" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#bf1370"/></marker>
<marker id="f1l-ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#00634d"/></marker>
</defs>
<line x1="800" y1="24" x2="800" y2="676" stroke="url(#f1l-hair)" stroke-width="1.5"/>
<text x="400" y="62" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="30" fill="#032b22">Write time, once per record</text>
<text x="1200" y="62" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="30" fill="#032b22">Question time, reads what was stored</text>
<g transform="translate(1532,54)" fill="none" stroke="#032b22" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M 0 -8 L 0 10"/><path d="M 0 -8 C -3 -15, -7 -17, -9 -16"/><path d="M 0 -8 C 3 -15, 7 -17, 9 -16"/><path d="M 0 -4 C -12 -14, -22 -10, -18 0 C -14 6, -4 3, 0 0"/><path d="M 0 -4 C 12 -14, 22 -10, 18 0 C 14 6, 4 3, 0 0"/><path d="M 0 1 C -10 2, -16 10, -10 14 C -5 16, -2 9, 0 6"/><path d="M 0 1 C 10 2, 16 10, 10 14 C 5 16, 2 9, 0 6"/><circle cx="-10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/><circle cx="10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/></g>
<rect x="260" y="104" width="280" height="68" fill="none" stroke="#032b22" stroke-width="2"/>
<text x="400.0" y="143.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="21.6" fill="#032b22">One chat message</text>
<path d="M400 172 L400 216" fill="none" stroke="#bf1370" stroke-width="2" stroke-linecap="square" marker-end="url(#f1l-aw)"/>
<rect x="260" y="220" width="280" height="68" fill="none" stroke="#032b22" stroke-width="2"/>
<text x="400.0" y="259.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="21.6" fill="#032b22">Model maps it</text>
<path d="M400 288 L400 332" fill="none" stroke="#bf1370" stroke-width="2" stroke-linecap="square"/>
<path d="M400 332 L230 332 L230 374" fill="none" stroke="#bf1370" stroke-width="2" stroke-linecap="square" marker-end="url(#f1l-aw)"/>
<path d="M400 332 L570 332 L570 374" fill="none" stroke="#bf1370" stroke-width="2" stroke-linecap="square" marker-end="url(#f1l-aw)"/>
<rect x="90" y="378" width="280" height="88" fill="none" stroke="#032b22" stroke-width="2"/>
<text x="230.0" y="416.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="21.6" fill="#032b22">Graph store:</text>
<text x="230.0" y="438.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="21.6" fill="#032b22">entities and links</text>
<rect x="430" y="378" width="280" height="88" fill="none" stroke="#032b22" stroke-width="2"/>
<text x="570.0" y="416.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="21.6" fill="#032b22">Vector store:</text>
<text x="570.0" y="438.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="21.6" fill="#032b22">text as numbers</text>
<path d="M230 466 L230 490" fill="none" stroke="#032b22" stroke-width="2" stroke-linecap="square"/>
<path d="M570 466 L570 490" fill="none" stroke="#032b22" stroke-width="2" stroke-linecap="square"/>
<path d="M230 490 L856 490" fill="none" stroke="#032b22" stroke-width="1.5" stroke-linecap="square"/>
<rect x="856" y="468" width="124" height="44" fill="none" stroke="#032b22" stroke-width="2"/>
<text x="918.0" y="495.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="21.6" fill="#032b22">Stores</text>
<text x="400" y="530" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">written together</text>
<rect x="1060" y="104" width="280" height="68" fill="none" stroke="#032b22" stroke-width="2"/>
<text x="1200.0" y="143.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="21.6" fill="#032b22">A question</text>
<path d="M1200 172 L1200 216" fill="none" stroke="#00634d" stroke-width="2" stroke-linecap="square" marker-end="url(#f1l-ar)"/>
<rect x="1060" y="220" width="280" height="68" fill="none" stroke="#032b22" stroke-width="2"/>
<text x="1200.0" y="259.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="21.6" fill="#032b22">Search</text>
<path d="M980 490 L1020 490 L1020 254 L1056 254" fill="none" stroke="#00634d" stroke-width="2" stroke-linecap="square" marker-end="url(#f1l-ar)"/>
<path d="M1200 288 L1200 334" fill="none" stroke="#00634d" stroke-width="2" stroke-linecap="square" marker-end="url(#f1l-ar)"/>
<rect x="1060" y="338" width="280" height="68" fill="none" stroke="#032b22" stroke-width="2"/>
<text x="1200.0" y="377.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="21.6" fill="#032b22">Top five records</text>
<path d="M1200 406 L1200 452" fill="none" stroke="#00634d" stroke-width="2" stroke-linecap="square" marker-end="url(#f1l-ar)"/>
<rect x="1060" y="456" width="280" height="68" fill="none" stroke="#032b22" stroke-width="2"/>
<text x="1200.0" y="495.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="21.6" fill="#032b22">Reader</text>
<text x="1200" y="564" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">The reader only sees what search returns.</text>
</svg>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 700" class="fig-art fig-dark" role="img" aria-label="Write time and question time, one schematic">
<defs>
<linearGradient id="f1d-hair" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#ffafda"/><stop offset="100%" stop-color="#40ffb5"/></linearGradient>
<marker id="f1d-aw" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#ffafda"/></marker>
<marker id="f1d-ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#40ffb5"/></marker>
</defs>
<line x1="800" y1="24" x2="800" y2="676" stroke="url(#f1d-hair)" stroke-width="1.5"/>
<text x="400" y="62" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="30" fill="#efede7">Write time, once per record</text>
<text x="1200" y="62" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="30" fill="#efede7">Question time, reads what was stored</text>
<g transform="translate(1532,54)" fill="none" stroke="#efede7" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M 0 -8 L 0 10"/><path d="M 0 -8 C -3 -15, -7 -17, -9 -16"/><path d="M 0 -8 C 3 -15, 7 -17, 9 -16"/><path d="M 0 -4 C -12 -14, -22 -10, -18 0 C -14 6, -4 3, 0 0"/><path d="M 0 -4 C 12 -14, 22 -10, 18 0 C 14 6, 4 3, 0 0"/><path d="M 0 1 C -10 2, -16 10, -10 14 C -5 16, -2 9, 0 6"/><path d="M 0 1 C 10 2, 16 10, 10 14 C 5 16, 2 9, 0 6"/><circle cx="-10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/><circle cx="10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/></g>
<rect x="260" y="104" width="280" height="68" fill="none" stroke="#efede7" stroke-width="2"/>
<text x="400.0" y="143.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="21.6" fill="#efede7">One chat message</text>
<path d="M400 172 L400 216" fill="none" stroke="#ffafda" stroke-width="2" stroke-linecap="square" marker-end="url(#f1d-aw)"/>
<rect x="260" y="220" width="280" height="68" fill="none" stroke="#efede7" stroke-width="2"/>
<text x="400.0" y="259.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="21.6" fill="#efede7">Model maps it</text>
<path d="M400 288 L400 332" fill="none" stroke="#ffafda" stroke-width="2" stroke-linecap="square"/>
<path d="M400 332 L230 332 L230 374" fill="none" stroke="#ffafda" stroke-width="2" stroke-linecap="square" marker-end="url(#f1d-aw)"/>
<path d="M400 332 L570 332 L570 374" fill="none" stroke="#ffafda" stroke-width="2" stroke-linecap="square" marker-end="url(#f1d-aw)"/>
<rect x="90" y="378" width="280" height="88" fill="none" stroke="#efede7" stroke-width="2"/>
<text x="230.0" y="416.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="21.6" fill="#efede7">Graph store:</text>
<text x="230.0" y="438.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="21.6" fill="#efede7">entities and links</text>
<rect x="430" y="378" width="280" height="88" fill="none" stroke="#efede7" stroke-width="2"/>
<text x="570.0" y="416.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="21.6" fill="#efede7">Vector store:</text>
<text x="570.0" y="438.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="21.6" fill="#efede7">text as numbers</text>
<path d="M230 466 L230 490" fill="none" stroke="#efede7" stroke-width="2" stroke-linecap="square"/>
<path d="M570 466 L570 490" fill="none" stroke="#efede7" stroke-width="2" stroke-linecap="square"/>
<path d="M230 490 L856 490" fill="none" stroke="#efede7" stroke-width="1.5" stroke-linecap="square"/>
<rect x="856" y="468" width="124" height="44" fill="none" stroke="#efede7" stroke-width="2"/>
<text x="918.0" y="495.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="21.6" fill="#efede7">Stores</text>
<text x="400" y="530" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">written together</text>
<rect x="1060" y="104" width="280" height="68" fill="none" stroke="#efede7" stroke-width="2"/>
<text x="1200.0" y="143.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="21.6" fill="#efede7">A question</text>
<path d="M1200 172 L1200 216" fill="none" stroke="#40ffb5" stroke-width="2" stroke-linecap="square" marker-end="url(#f1d-ar)"/>
<rect x="1060" y="220" width="280" height="68" fill="none" stroke="#efede7" stroke-width="2"/>
<text x="1200.0" y="259.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="21.6" fill="#efede7">Search</text>
<path d="M980 490 L1020 490 L1020 254 L1056 254" fill="none" stroke="#40ffb5" stroke-width="2" stroke-linecap="square" marker-end="url(#f1d-ar)"/>
<path d="M1200 288 L1200 334" fill="none" stroke="#40ffb5" stroke-width="2" stroke-linecap="square" marker-end="url(#f1d-ar)"/>
<rect x="1060" y="338" width="280" height="68" fill="none" stroke="#efede7" stroke-width="2"/>
<text x="1200.0" y="377.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="21.6" fill="#efede7">Top five records</text>
<path d="M1200 406 L1200 452" fill="none" stroke="#40ffb5" stroke-width="2" stroke-linecap="square" marker-end="url(#f1d-ar)"/>
<rect x="1060" y="456" width="280" height="68" fill="none" stroke="#efede7" stroke-width="2"/>
<text x="1200.0" y="495.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="21.6" fill="#efede7">Reader</text>
<text x="1200" y="564" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">The reader only sees what search returns.</text>
</svg>
</div>
<figcaption>Figure 1. Memory is written once, at write time. Questions only read what was stored.</figcaption>
</figure>

We ran four of these tools on the same 500 chat histories, on one machine: [Cognee](https://github.com/topoteretes/cognee), [Mem0](https://github.com/mem0ai/mem0), [OpenViking](https://github.com/volcengine/OpenViking) and [Hindsight](https://github.com/vectorize-io/hindsight). We added a few simple baselines and one store we build ourselves, [HotMem](https://docs.knowguardai.com/retrieval-quality/), so read its rows with that in mind. We were not looking for a winner. These are serious tools built by people working on a hard, young problem, and we learned something from every one of them. What we wanted to know was simpler: what does the mapping step cost, and what does it do to the answers?

What we found is that the mapping step carries most of the cost and most of the risk, and that tying it to a language model makes both worse. Our bet is that memory should be its own layer, outside the model. Here is how the piece runs: five problems first, with numbers. Then the way out we are betting on, and a straight list of what we have not yet proved. The method sits at the end, for anyone who wants to check our working.

## The problems

### 1. The mapping decides what can be found

Take one memory store and one set of questions. Change only how text becomes a vector.

HotMem, with its default hash embedder (64 numbers per text, built from character fragments), found every needed session in the top five for 25% of [LongMemEval](https://arxiv.org/abs/2410.10813) questions. With a small local embedding model, [potion-base-8M](https://huggingface.co/minishlab/potion-base-8M) (256 numbers, no language model), it did so for 85%. The swap added about 20 milliseconds per history.

<figure class="fig-inline">
<div class="fig-art-wrap">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 700" class="fig-art fig-light" role="img" aria-label="Session recall with a hash embedder and with potion-base-8M">
<defs>
<linearGradient id="f2l-hair" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#ffafda"/><stop offset="100%" stop-color="#9fe3c8"/></linearGradient>
<marker id="f2l-aw" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#bf1370"/></marker>
<marker id="f2l-ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#00634d"/></marker>
</defs>
<line x1="800" y1="24" x2="800" y2="676" stroke="url(#f2l-hair)" stroke-width="1.5"/>
<text x="400" y="62" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="30" fill="#032b22">Session recall, LongMemEval</text>
<text x="1200" y="62" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="30" fill="#032b22">Only the vector step changes</text>
<g transform="translate(1532,54)" fill="none" stroke="#032b22" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M 0 -8 L 0 10"/><path d="M 0 -8 C -3 -15, -7 -17, -9 -16"/><path d="M 0 -8 C 3 -15, 7 -17, 9 -16"/><path d="M 0 -4 C -12 -14, -22 -10, -18 0 C -14 6, -4 3, 0 0"/><path d="M 0 -4 C 12 -14, 22 -10, 18 0 C 14 6, 4 3, 0 0"/><path d="M 0 1 C -10 2, -16 10, -10 14 C -5 16, -2 9, 0 6"/><path d="M 0 1 C 10 2, 16 10, 10 14 C 5 16, 2 9, 0 6"/><circle cx="-10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/><circle cx="10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/></g>
<line x1="170" y1="560" x2="630" y2="560" stroke="#032b22" stroke-width="1.5"/>
<rect x="190" y="464.6" width="180" height="95.4" fill="none" stroke="#032b22" stroke-width="2"/>
<rect x="430" y="235.5" width="180" height="324.5" fill="#bf1370"/>
<text x="280" y="452.62" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="24.3" fill="#032b22">25.1%</text>
<text x="520" y="223.48000000000002" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="24.3" fill="#032b22">85.4%</text>
<text x="280" y="592" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">Hash embedder</text>
<text x="280" y="614" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">64 numbers per text</text>
<text x="520" y="592" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">potion-base-8M</text>
<text x="520" y="614" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">256 numbers</text>
<text x="520" y="636" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">no language model</text>
<text x="1000" y="330" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="30" fill="#032b22">Same store.</text>
<text x="1000" y="370" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="30" fill="#032b22">Same questions.</text>
<text x="1000" y="410" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="30" fill="#032b22">Same scoring.</text>
<text x="1000" y="470" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">Only the embedder changes between the two bars.</text>
<text x="800" y="682" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#032b22">Source: our benchmark run, LongMemEval-S. Session recall at five: every needed session found.</text>
</svg>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 700" class="fig-art fig-dark" role="img" aria-label="Session recall with a hash embedder and with potion-base-8M">
<defs>
<linearGradient id="f2d-hair" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#ffafda"/><stop offset="100%" stop-color="#40ffb5"/></linearGradient>
<marker id="f2d-aw" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#ffafda"/></marker>
<marker id="f2d-ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#40ffb5"/></marker>
</defs>
<line x1="800" y1="24" x2="800" y2="676" stroke="url(#f2d-hair)" stroke-width="1.5"/>
<text x="400" y="62" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="30" fill="#efede7">Session recall, LongMemEval</text>
<text x="1200" y="62" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="30" fill="#efede7">Only the vector step changes</text>
<g transform="translate(1532,54)" fill="none" stroke="#efede7" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M 0 -8 L 0 10"/><path d="M 0 -8 C -3 -15, -7 -17, -9 -16"/><path d="M 0 -8 C 3 -15, 7 -17, 9 -16"/><path d="M 0 -4 C -12 -14, -22 -10, -18 0 C -14 6, -4 3, 0 0"/><path d="M 0 -4 C 12 -14, 22 -10, 18 0 C 14 6, 4 3, 0 0"/><path d="M 0 1 C -10 2, -16 10, -10 14 C -5 16, -2 9, 0 6"/><path d="M 0 1 C 10 2, 16 10, 10 14 C 5 16, 2 9, 0 6"/><circle cx="-10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/><circle cx="10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/></g>
<line x1="170" y1="560" x2="630" y2="560" stroke="#efede7" stroke-width="1.5"/>
<rect x="190" y="464.6" width="180" height="95.4" fill="none" stroke="#efede7" stroke-width="2"/>
<rect x="430" y="235.5" width="180" height="324.5" fill="#ffafda"/>
<text x="280" y="452.62" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="24.3" fill="#efede7">25.1%</text>
<text x="520" y="223.48000000000002" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="24.3" fill="#efede7">85.4%</text>
<text x="280" y="592" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">Hash embedder</text>
<text x="280" y="614" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">64 numbers per text</text>
<text x="520" y="592" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">potion-base-8M</text>
<text x="520" y="614" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">256 numbers</text>
<text x="520" y="636" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">no language model</text>
<text x="1000" y="330" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="30" fill="#efede7">Same store.</text>
<text x="1000" y="370" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="30" fill="#efede7">Same questions.</text>
<text x="1000" y="410" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="30" fill="#efede7">Same scoring.</text>
<text x="1000" y="470" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">Only the embedder changes between the two bars.</text>
<text x="800" y="682" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#efede7">Source: our benchmark run, LongMemEval-S. Session recall at five: every needed session found.</text>
</svg>
</div>
<figcaption>Figure 2. Same store, same questions, same scoring. Only the embedder changes. Source: our benchmark runs on LongMemEval, session recall at five.</figcaption>
</figure>

Nothing after the mapping step can repair this. If the right session is not in the top five, the best reader in the world starts from the wrong page. It is a humbling result for how small the change was: a few lines of setup, and a threefold difference in what could be found.

### 2. A graph pays for the mapping with model calls, one record at a time

Tools that build a graph do not stop at vectors. They ask a language model to pull out entities and links, then embed what they find. They do this at write time, for every record, so the bill grows with the number of records, not the number of questions.

To be fair, this is a clever trade. Asking a model to read each record and pull out who did what to whom is why these tools can answer questions a keyword search never could. It just comes with a bill. This is what it took to ingest the same 500 histories:

| Tool | Chat calls per history | Embedding calls per history | Store per history (average, largest) |
|---|---|---|---|
| Cognee, default models | 48 | 235 | 25 MB, 37 MB |
| Cognee, matched models | 49 | 188 | 13 MB, 15 MB |
| Mem0, matched models | 48 | 138 | 8 MB, 10 MB |
| OpenViking | 104 | 218 | 9 MB, 9.5 MB |
| HotMem | 0 | 0 (embeds locally) | 0.7 MB at most |

"Matched" means every tool used the same models, gpt-oss-120b and Titan embeddings. "Default" means the tool's own default models.

Median time to ingest one history was 208 seconds for Cognee, 171 for Mem0, 478 for Hindsight and 64 for OpenViking. HotMem took 0.31 seconds. Those timings ran in parallel jobs, so read them as an order of magnitude, not a clean speed test.

### 3. The mapping inherits the model

Cognee ran twice on the same histories. With one pair of models (Luna and OpenAI embeddings), it found every needed session in the top five for 96% of questions. With another pair (gpt-oss-120b and Titan embeddings), it did so for 51%. Both models changed at once, so this cannot say which one mattered. It does show that the same tool on the same data lands in very different places, depending on the models behind it. We find that oddly fascinating: the memory was never the whole story.

<figure class="fig-inline">
<div class="fig-art-wrap">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 700" class="fig-art fig-light" role="img" aria-label="Calls per history and the Cognee swing between two model stacks">
<defs>
<linearGradient id="f3l-hair" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#ffafda"/><stop offset="100%" stop-color="#9fe3c8"/></linearGradient>
<marker id="f3l-aw" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#bf1370"/></marker>
<marker id="f3l-ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#00634d"/></marker>
</defs>
<line x1="800" y1="24" x2="800" y2="676" stroke="url(#f3l-hair)" stroke-width="1.5"/>
<text x="400" y="62" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="30" fill="#032b22">Calls per history</text>
<text x="1200" y="62" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="30" fill="#032b22">Same tool, two model stacks</text>
<g transform="translate(1532,54)" fill="none" stroke="#032b22" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M 0 -8 L 0 10"/><path d="M 0 -8 C -3 -15, -7 -17, -9 -16"/><path d="M 0 -8 C 3 -15, 7 -17, 9 -16"/><path d="M 0 -4 C -12 -14, -22 -10, -18 0 C -14 6, -4 3, 0 0"/><path d="M 0 -4 C 12 -14, 22 -10, 18 0 C 14 6, 4 3, 0 0"/><path d="M 0 1 C -10 2, -16 10, -10 14 C -5 16, -2 9, 0 6"/><path d="M 0 1 C 10 2, 16 10, 10 14 C 5 16, 2 9, 0 6"/><circle cx="-10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/><circle cx="10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/></g>
<text x="60" y="175" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#032b22">Cognee, default</text>
<rect x="290" y="153" width="50.9" height="34" fill="#bf1370"/>
<rect x="340.9" y="153" width="249.1" height="34" fill="#032b22" fill-opacity="0.35"/>
<text x="602.0" y="175" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">48 chat / 235 embed</text>
<text x="60" y="255" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#032b22">Cognee, matched</text>
<rect x="290" y="233" width="51.9" height="34" fill="#bf1370"/>
<rect x="341.9" y="233" width="199.3" height="34" fill="#032b22" fill-opacity="0.35"/>
<text x="553.2367491166078" y="255" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">49 chat / 188 embed</text>
<text x="60" y="335" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#032b22">Mem0, matched</text>
<rect x="290" y="313" width="50.9" height="34" fill="#bf1370"/>
<rect x="340.9" y="313" width="146.3" height="34" fill="#032b22" fill-opacity="0.35"/>
<text x="499.17314487632507" y="335" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">48 chat / 138 embed</text>
<text x="60" y="415" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#032b22">OpenViking</text>
<rect x="290" y="393" width="110.2" height="34" fill="#bf1370"/>
<rect x="400.2" y="393" width="231.1" height="34" fill="#032b22" fill-opacity="0.35"/>
<text x="643.3427561837456" y="415" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">104 chat / 218 embed</text>
<text x="60" y="495" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#032b22">HotMem</text>
<rect x="290" y="473" width="3" height="34" fill="#032b22"/>
<text x="304" y="495" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">0 (embeds locally)</text>
<rect x="60" y="552" width="14" height="14" fill="#bf1370"/>
<text x="84" y="564" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">chat calls</text>
<rect x="300" y="552" width="14" height="14" fill="#032b22" fill-opacity="0.35"/>
<text x="324" y="564" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">embedding calls</text>
<line x1="960" y1="560" x2="1500" y2="560" stroke="#032b22" stroke-width="1.5"/>
<rect x="1010" y="193.7" width="150" height="366.3" fill="#bf1370"/>
<rect x="1250" y="367.7" width="150" height="192.3" fill="none" stroke="#032b22" stroke-width="2"/>
<text x="1085" y="181.68" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="24.3" fill="#032b22">96%</text>
<text x="1325" y="355.72" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="24.3" fill="#032b22">51%</text>
<text x="1085" y="592" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">Default models</text>
<text x="1085" y="614" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">Luna +</text>
<text x="1085" y="636" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">OpenAI embeddings</text>
<text x="1325" y="592" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">Matched models</text>
<text x="1325" y="614" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">gpt-oss-120b +</text>
<text x="1325" y="636" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#032b22">Titan embeddings</text>
<text x="800" y="668" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#032b22">Both models changed between the two bars, so the swing cannot be pinned on one.</text>
<text x="800" y="690" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#032b22">Source: our benchmark run, 500 histories. Calls are proxy totals divided by 500.</text>
</svg>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 700" class="fig-art fig-dark" role="img" aria-label="Calls per history and the Cognee swing between two model stacks">
<defs>
<linearGradient id="f3d-hair" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#ffafda"/><stop offset="100%" stop-color="#40ffb5"/></linearGradient>
<marker id="f3d-aw" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#ffafda"/></marker>
<marker id="f3d-ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#40ffb5"/></marker>
</defs>
<line x1="800" y1="24" x2="800" y2="676" stroke="url(#f3d-hair)" stroke-width="1.5"/>
<text x="400" y="62" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="30" fill="#efede7">Calls per history</text>
<text x="1200" y="62" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="30" fill="#efede7">Same tool, two model stacks</text>
<g transform="translate(1532,54)" fill="none" stroke="#efede7" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M 0 -8 L 0 10"/><path d="M 0 -8 C -3 -15, -7 -17, -9 -16"/><path d="M 0 -8 C 3 -15, 7 -17, 9 -16"/><path d="M 0 -4 C -12 -14, -22 -10, -18 0 C -14 6, -4 3, 0 0"/><path d="M 0 -4 C 12 -14, 22 -10, 18 0 C 14 6, 4 3, 0 0"/><path d="M 0 1 C -10 2, -16 10, -10 14 C -5 16, -2 9, 0 6"/><path d="M 0 1 C 10 2, 16 10, 10 14 C 5 16, 2 9, 0 6"/><circle cx="-10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/><circle cx="10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/></g>
<text x="60" y="175" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#efede7">Cognee, default</text>
<rect x="290" y="153" width="50.9" height="34" fill="#ffafda"/>
<rect x="340.9" y="153" width="249.1" height="34" fill="#efede7" fill-opacity="0.35"/>
<text x="602.0" y="175" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">48 chat / 235 embed</text>
<text x="60" y="255" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#efede7">Cognee, matched</text>
<rect x="290" y="233" width="51.9" height="34" fill="#ffafda"/>
<rect x="341.9" y="233" width="199.3" height="34" fill="#efede7" fill-opacity="0.35"/>
<text x="553.2367491166078" y="255" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">49 chat / 188 embed</text>
<text x="60" y="335" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#efede7">Mem0, matched</text>
<rect x="290" y="313" width="50.9" height="34" fill="#ffafda"/>
<rect x="340.9" y="313" width="146.3" height="34" fill="#efede7" fill-opacity="0.35"/>
<text x="499.17314487632507" y="335" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">48 chat / 138 embed</text>
<text x="60" y="415" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#efede7">OpenViking</text>
<rect x="290" y="393" width="110.2" height="34" fill="#ffafda"/>
<rect x="400.2" y="393" width="231.1" height="34" fill="#efede7" fill-opacity="0.35"/>
<text x="643.3427561837456" y="415" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">104 chat / 218 embed</text>
<text x="60" y="495" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#efede7">HotMem</text>
<rect x="290" y="473" width="3" height="34" fill="#efede7"/>
<text x="304" y="495" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">0 (embeds locally)</text>
<rect x="60" y="552" width="14" height="14" fill="#ffafda"/>
<text x="84" y="564" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">chat calls</text>
<rect x="300" y="552" width="14" height="14" fill="#efede7" fill-opacity="0.35"/>
<text x="324" y="564" text-anchor="start" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">embedding calls</text>
<line x1="960" y1="560" x2="1500" y2="560" stroke="#efede7" stroke-width="1.5"/>
<rect x="1010" y="193.7" width="150" height="366.3" fill="#ffafda"/>
<rect x="1250" y="367.7" width="150" height="192.3" fill="none" stroke="#efede7" stroke-width="2"/>
<text x="1085" y="181.68" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="24.3" fill="#efede7">96%</text>
<text x="1325" y="355.72" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="24.3" fill="#efede7">51%</text>
<text x="1085" y="592" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">Default models</text>
<text x="1085" y="614" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">Luna +</text>
<text x="1085" y="636" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">OpenAI embeddings</text>
<text x="1325" y="592" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">Matched models</text>
<text x="1325" y="614" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">gpt-oss-120b +</text>
<text x="1325" y="636" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="18.9" fill="#efede7">Titan embeddings</text>
<text x="800" y="668" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#efede7">Both models changed between the two bars, so the swing cannot be pinned on one.</text>
<text x="800" y="690" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="17.6" fill="#efede7">Source: our benchmark run, 500 histories. Calls are proxy totals divided by 500.</text>
</svg>
</div>
<figcaption>Figure 3. Left: chat and embedding calls per history for each tool. Right: the same tool with two model stacks. Source: our benchmark runs, 500 histories.</figcaption>
</figure>

The stores differ in size too: 12.7 GB against 6.3 GB for the same 500 histories. What got written was different, not just how well it was read.

Under gpt-oss, almost every extraction reply (98% for Cognee, all of them for Mem0) was not valid JSON until our test proxy cleaned it up. Under Luna, none needed it. That is probably part of the story. We did not test it.

Here is what this means in practice. Memory built by one model does not move when you change the model. You rebuild it and pay for the calls again. If the model that built it got a link wrong, the link stays wrong until someone notices.

### 4. The links are where it hurts, and nobody is counting

The hard part is not merely retrieving a vector. It is reliably mapping retrieved text chunks to canonical graph entities and then selecting which relationships are trustworthy enough to traverse.

If entity resolution is weak, graph expansion amplifies errors:

one bad entity match =  
→ wrong neighborhood  
→ wrong multi-hop evidence  
→ plausible but unsupported answer

Here is a made-up example. One record says: "Paid 12,400 to Acme Ltd under contract C-118." Another says: "Contract C-118 amended: maximum raised to 40,000. Supplier: ACME Limited (UK)." The question is whether the payment was within the contract's maximum on 3 March.

A vector search finds records that look like the question. The link between the payment and the amendment is not about looks. A graph builder tries to write that link at ingestion. If it links Acme Ltd to the wrong supplier, or misses the amendment, no reader can recover it later.

Our runs recorded cost and recall. They did not record how often a link was right, or how often two records were merged that should have stayed apart. We do not have that number for any tool, ours included. Measuring it is the first thing on our list, and we are looking forward to it.

### 5. Keeping the graph and the vectors in step

A graph store and a vector store are two systems that have to agree. That creates consistency problems:

* What happens when a source document is deleted?
* Are graph edges tombstoned immediately?
* How are re-embedded chunks reconciled?
* Can graph nodes be updated transactionally with vector points?
* How are partial ingestion failures recovered?
* Can a query observe graph and vector versions from different ingestion epochs?

Credit where it is due: the Cognee team wrote many of these limits down themselves, in their public documentation and in comments in their own code. That is how we found them. We keep the two apart.

**What the public documentation says:**

* **Deleted is not erased.** The [forget page](https://docs.cognee.ai/core-concepts/main-operations/forget) says forget "does not scrub the bytes from the storage engines". [LanceDB](https://lancedb.github.io/lancedb/) keeps deleted rows until compaction, and the embedded graph file "has no user-facing compaction". A byte-level erasure guarantee, it says, needs the engine's own compaction or vacuum, or a new store.
* **Identity by name needs a merge step.** The [deduplication guide](https://docs.cognee.ai/guides/memify-entity-deduplication) says name matching makes "U.S.A." match "USA". Merging near-duplicates is a separate pipeline, and the guide calls it destructive: dry-run it first, and back up both stores.
* **The old delete is deprecated.** The [legacy delete page](https://docs.cognee.ai/core-concepts/main-operations/legacy-operations/delete) says the delete endpoint is deprecated, and that most users should use forget() instead.

**What the source code says, and the documentation does not:**

* **The two stores fail separately.** The write code says the graph and vector stores "fail independently", and it orders the writes so one failure is recoverable. The other order, it says, leaves a vector point that "nothing can discover again" and that retrieval still serves, "permanently".
* **Entity ids are by name.** A comment in the consolidation code says "U.S.A." and "USA" get different node ids by default. The merge step above is what joins them.
* **Locks stop at the process.** The dataset lock is "process-local only" and does not protect multiple processes or workers. Its docstring says it is to be replaced later by a cross-process mechanism.
* **Hard delete is dangerous.** A comment in the dataset code reads "Don't use 'hard', it is dangerous."

The code references are in the sources list at the end.

These are not faults peculiar to Cognee. They follow from the mapping itself: one write goes to two stores, identity is settled when the record is written, and the lock is a stop-gap. Any graph-plus-vector design carries them. We use Cognee as the example because we ran it end to end under two model stacks, so we can show what the mapping costs in numbers. Our runs did not exercise these failure paths directly.

## A better path: memory as its own layer

The problems share a cause. The mapping is written once, by a model, into a store shaped by that model's habits, and nothing outside can see it or fix it. The way out is to move the mapping out of the model and into a layer the owner controls.

<figure class="fig-inline">
<div class="fig-art-wrap">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 700" class="fig-art fig-light" role="img" aria-label="The mapping inside the model, against the mapping in a layer">
<defs>
<linearGradient id="f4l-hair" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#ffafda"/><stop offset="100%" stop-color="#9fe3c8"/></linearGradient>
<marker id="f4l-aw" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#bf1370"/></marker>
<marker id="f4l-ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#00634d"/></marker>
</defs>
<line x1="800" y1="24" x2="800" y2="676" stroke="url(#f4l-hair)" stroke-width="1.5"/>
<text x="400" y="62" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="30" fill="#032b22">Mapping inside the model</text>
<text x="1200" y="62" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="30" fill="#032b22">Mapping in a layer you own</text>
<g transform="translate(1532,54)" fill="none" stroke="#032b22" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M 0 -8 L 0 10"/><path d="M 0 -8 C -3 -15, -7 -17, -9 -16"/><path d="M 0 -8 C 3 -15, 7 -17, 9 -16"/><path d="M 0 -4 C -12 -14, -22 -10, -18 0 C -14 6, -4 3, 0 0"/><path d="M 0 -4 C 12 -14, 22 -10, 18 0 C 14 6, 4 3, 0 0"/><path d="M 0 1 C -10 2, -16 10, -10 14 C -5 16, -2 9, 0 6"/><path d="M 0 1 C 10 2, 16 10, 10 14 C 5 16, 2 9, 0 6"/><circle cx="-10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/><circle cx="10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/></g>
<rect x="190" y="120" width="420" height="64" fill="none" stroke="#032b22" stroke-width="2"/>
<text x="400.0" y="157.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#032b22">Model maps each record</text>
<path d="M400 184 L400 236" fill="none" stroke="#bf1370" stroke-width="2" stroke-linecap="square" marker-end="url(#f4l-aw)"/>
<rect x="190" y="236" width="420" height="64" fill="none" stroke="#032b22" stroke-width="2"/>
<text x="400.0" y="262.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#032b22">Links and vectors</text>
<text x="400.0" y="284.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#032b22">inside the store</text>
<path d="M400 300 L400 352" fill="none" stroke="#00634d" stroke-width="2" stroke-linecap="square" marker-end="url(#f4l-ar)"/>
<rect x="190" y="352" width="420" height="64" fill="none" stroke="#032b22" stroke-width="2"/>
<text x="400.0" y="389.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#032b22">Search returns what was written</text>
<path d="M400 416 L400 468" fill="none" stroke="#00634d" stroke-width="2" stroke-linecap="square" marker-end="url(#f4l-ar)"/>
<rect x="190" y="468" width="420" height="64" fill="none" stroke="#032b22" stroke-width="2"/>
<text x="400.0" y="505.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#032b22">Reader</text>
<rect x="990" y="120" width="420" height="64" fill="none" stroke="#032b22" stroke-width="2"/>
<text x="1200.0" y="157.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#032b22">Records in</text>
<path d="M1200 184 L1200 236" fill="none" stroke="#bf1370" stroke-width="2" stroke-linecap="square" marker-end="url(#f4l-aw)"/>
<rect x="990" y="236" width="420" height="64" fill="none" stroke="#032b22" stroke-width="2"/>
<text x="1200.0" y="262.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#032b22">Layer holds the links,</text>
<text x="1200.0" y="284.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#032b22">owned and testable</text>
<path d="M1200 300 L1200 352" fill="none" stroke="#00634d" stroke-width="2" stroke-linecap="square" marker-end="url(#f4l-ar)"/>
<rect x="990" y="352" width="420" height="64" fill="none" stroke="#032b22" stroke-width="2"/>
<text x="1200.0" y="389.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#032b22">Search over the layer</text>
<path d="M1200 416 L1200 468" fill="none" stroke="#00634d" stroke-width="2" stroke-linecap="square" marker-end="url(#f4l-ar)"/>
<rect x="990" y="468" width="420" height="64" fill="none" stroke="#032b22" stroke-width="2"/>
<text x="1200.0" y="505.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#032b22">Reader, called when needed</text>
<text x="800" y="610" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="21.6" fill="#032b22">Same records. The difference is where the mapping lives.</text>
</svg>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 700" class="fig-art fig-dark" role="img" aria-label="The mapping inside the model, against the mapping in a layer">
<defs>
<linearGradient id="f4d-hair" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#ffafda"/><stop offset="100%" stop-color="#40ffb5"/></linearGradient>
<marker id="f4d-aw" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#ffafda"/></marker>
<marker id="f4d-ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9 z" fill="#40ffb5"/></marker>
</defs>
<line x1="800" y1="24" x2="800" y2="676" stroke="url(#f4d-hair)" stroke-width="1.5"/>
<text x="400" y="62" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="30" fill="#efede7">Mapping inside the model</text>
<text x="1200" y="62" text-anchor="middle" font-family="'Cormorant Garamond', Georgia, serif" font-style="italic" font-size="30" fill="#efede7">Mapping in a layer you own</text>
<g transform="translate(1532,54)" fill="none" stroke="#efede7" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M 0 -8 L 0 10"/><path d="M 0 -8 C -3 -15, -7 -17, -9 -16"/><path d="M 0 -8 C 3 -15, 7 -17, 9 -16"/><path d="M 0 -4 C -12 -14, -22 -10, -18 0 C -14 6, -4 3, 0 0"/><path d="M 0 -4 C 12 -14, 22 -10, 18 0 C 14 6, 4 3, 0 0"/><path d="M 0 1 C -10 2, -16 10, -10 14 C -5 16, -2 9, 0 6"/><path d="M 0 1 C 10 2, 16 10, 10 14 C 5 16, 2 9, 0 6"/><circle cx="-10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/><circle cx="10" cy="-4" r="1.5" fill="#ffafda" stroke="none"/></g>
<rect x="190" y="120" width="420" height="64" fill="none" stroke="#efede7" stroke-width="2"/>
<text x="400.0" y="157.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#efede7">Model maps each record</text>
<path d="M400 184 L400 236" fill="none" stroke="#ffafda" stroke-width="2" stroke-linecap="square" marker-end="url(#f4d-aw)"/>
<rect x="190" y="236" width="420" height="64" fill="none" stroke="#efede7" stroke-width="2"/>
<text x="400.0" y="262.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#efede7">Links and vectors</text>
<text x="400.0" y="284.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#efede7">inside the store</text>
<path d="M400 300 L400 352" fill="none" stroke="#40ffb5" stroke-width="2" stroke-linecap="square" marker-end="url(#f4d-ar)"/>
<rect x="190" y="352" width="420" height="64" fill="none" stroke="#efede7" stroke-width="2"/>
<text x="400.0" y="389.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#efede7">Search returns what was written</text>
<path d="M400 416 L400 468" fill="none" stroke="#40ffb5" stroke-width="2" stroke-linecap="square" marker-end="url(#f4d-ar)"/>
<rect x="190" y="468" width="420" height="64" fill="none" stroke="#efede7" stroke-width="2"/>
<text x="400.0" y="505.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#efede7">Reader</text>
<rect x="990" y="120" width="420" height="64" fill="none" stroke="#efede7" stroke-width="2"/>
<text x="1200.0" y="157.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#efede7">Records in</text>
<path d="M1200 184 L1200 236" fill="none" stroke="#ffafda" stroke-width="2" stroke-linecap="square" marker-end="url(#f4d-aw)"/>
<rect x="990" y="236" width="420" height="64" fill="none" stroke="#efede7" stroke-width="2"/>
<text x="1200.0" y="262.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#efede7">Layer holds the links,</text>
<text x="1200.0" y="284.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#efede7">owned and testable</text>
<path d="M1200 300 L1200 352" fill="none" stroke="#40ffb5" stroke-width="2" stroke-linecap="square" marker-end="url(#f4d-ar)"/>
<rect x="990" y="352" width="420" height="64" fill="none" stroke="#efede7" stroke-width="2"/>
<text x="1200.0" y="389.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#efede7">Search over the layer</text>
<path d="M1200 416 L1200 468" fill="none" stroke="#40ffb5" stroke-width="2" stroke-linecap="square" marker-end="url(#f4d-ar)"/>
<rect x="990" y="468" width="420" height="64" fill="none" stroke="#efede7" stroke-width="2"/>
<text x="1200.0" y="505.0" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="20.2" fill="#efede7">Reader, called when needed</text>
<text x="800" y="610" text-anchor="middle" font-family="'IBM Plex Mono', Menlo, monospace" font-size="21.6" fill="#efede7">Same records. The difference is where the mapping lives.</text>
</svg>
</div>
<figcaption>Figure 4. Same records. The difference is where the mapping lives. Schematic, no data.</figcaption>
</figure>

Four things follow.

**Changing the model does not rewrite memory.** The Cognee swing from 96% to 51% shows what happens when the mapping is tied to the models behind it. A layer that does not depend on a model has no such swing to suffer.

**The mapping becomes cheap enough to redo.** HotMem took 2.6 minutes of ingestion in total for all 500 histories, 16 CPU minutes for the whole run, no model calls, and at most 0.7 MB per history. When writing is that cheap, a wrong mapping is a rerun, not a project.

**Links can be owned, checked and corrected.** When the layer holds the links, you can test them and fix one in place without rebuilding the rest. We have not measured this. It is the direction, not a result.

**Models are used where they help.** At question time, when a question needs one, rather than per record at write time.

The mapping is the one part of memory that nobody reads back, which is why it is the part most likely to be wrong, and the part we most want to get right.

### What we did not measure

Here is the honest list, and the one we are keenest to shorten.

* How often a link is right, or how often a wrong merge happens. We have no link accuracy for any tool.
* Correction in real time. Nothing we ran tests it.
* Clean timing for every tool on one isolated lane. The model-based timings came from parallel runs.
* Which model mattered in the Cognee swing. Two models changed together.
* Whether the layer holds up on a public benchmark with the same reader that the others were given. That comparison has not been run.

Each of these is an experiment we would happily run next. If you have already run one, we would love to compare notes.

## How we measured

For readers who like to check the working. We have tried to say plainly what we did, and just as plainly what it does not show.

* **Data.** 500 chat histories from the LongMemEval benchmark, with the questions asked about them. Each history is a long, multi-session chat, and each question depends on facts from earlier sessions.
* **Metric.** Session recall at five: the share of questions where every session needed to answer the question appears in the top five retrieved sessions. This measures the search step only. No language model judges an answer in these results.
* **Tools and versions.** Cognee 1.6.12, Mem0 2.2.1, OpenViking, Hindsight, and HotMem 0.2.7. HotMem is our own store, documented in [its retrieval notes](https://docs.knowguardai.com/retrieval-quality/). Its semantic setting uses potion-base-8M through [model2vec](https://github.com/MinishLab/model2vec). In 0.2.7 the hash embedder was HotMem's default; later releases default to potion-base-8M. The versions are recorded in each run's metadata.
* **Models.** "Default" means each tool's own defaults. Cognee's default run used a frontier chat model (Luna) with OpenAI's large embedding model at 3072 dimensions. "Matched" means every tool that accepts them used the same chat model (gpt-oss-120b) and the same embedding model (Amazon Titan Text Embeddings v2, 1024 dimensions).
* **Counting calls.** Every tool's model calls passed through a counting proxy. Call counts are totals over six parallel shards, divided by 500 histories. Store size is bytes on disk per history: the average and the largest.
* **Timing.** The tools ran in parallel on one machine, so the timings are ranges, not speeds. Only HotMem was also timed with the machine to itself. Its isolated ingest took 0.18 seconds per history.
* **Prompts.** We did not write prompts for the graph tools. Each used its own default extraction prompt. The prompt text is not reproduced here.
* **Figures.** Figures 2 and 3 are drawn directly from the numbers above. Figures 1 and 4 are schematics with no data. The figures are inline SVG, so the fonts and the dark theme follow the site.
* **Limits.** Each system ran once on the 500 histories. The results describe these tools, these versions and these settings. They are not a ranking for any other workload.
* **What is public.** The benchmark and the tools named above are public. Our run outputs and the layer code are not published with this piece.

## Sources

1. Wu et al. *LongMemEval: Benchmarking Chat Assistants on Long-Term Interactive Memory.* arXiv:2410.10813. <https://arxiv.org/abs/2410.10813>
2. Cognee documentation: forget. <https://docs.cognee.ai/core-concepts/main-operations/forget>
3. Cognee documentation: legacy delete. <https://docs.cognee.ai/core-concepts/main-operations/legacy-operations/delete>
4. Cognee documentation: entity deduplication. <https://docs.cognee.ai/guides/memify-entity-deduplication>
5. Cognee source code, version 1.6.12. <https://github.com/topoteretes/cognee>
6. Mem0 source code. <https://github.com/mem0ai/mem0>
7. OpenViking source code. <https://github.com/volcengine/OpenViking>
8. Hindsight source code. <https://github.com/vectorize-io/hindsight>
9. Hindsight, ACL 2026 demo track. <https://aclanthology.org/2026.acl-demo.27/>
10. potion-base-8M model card, MinishLab. <https://huggingface.co/minishlab/potion-base-8M>
11. model2vec, MinishLab. <https://github.com/MinishLab/model2vec>
12. HotMem documentation: retrieval quality and the default embedder by release. <https://docs.knowguardai.com/retrieval-quality/>

**Code references for section 5** (Cognee 1.6.12, file paths in the source repository):

* `cognee/tasks/storage/add_data_points.py`: write order for graph and vector stores.
* `cognee/infrastructure/locks/dataset_lock.py`: the process-local dataset lock.
* `cognee/api/v1/datasets/datasets.py`: the comment on hard delete.
* `cognee/tasks/memify/consolidate_entities.py`: the note on name-based entity ids.
* `cognee/api/v1/forget/forget.py`: the docstring on bytes that stay on disk.
