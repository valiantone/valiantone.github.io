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
author = "Zubin J"
+++

*A vector index answers "what looks like this?" An agent has to answer "what was true when I asked?" Those are different questions, and most memory stacks only answer the first.*

Ask a memory-backed agent which rule applied on a given date. It will usually find a rule. It may even find the right document. Then it picks the passage that reads most like the question, and that passage may have stopped applying last spring.

That failure is easy to miss, because the answer reads fluently, and a wrong answer in good grammar is the hardest kind to catch. The agent is not making things up. It is retrieving what is closest in meaning and presenting it as current. Nobody lied. The index simply answered a different question than the one you asked.

## The short version

- A vector index ranks by similarity, and similarity has no idea what year it is.
- In a small run of ours, two popular graph-and-vector stacks answered about half of the time-dependent questions correctly.
- A memory system needs four things a vector index does not give you. They are listed at the end, so skip ahead if you like.

## Memory is becoming infrastructure

The most useful framing I have read comes from [the MemOS paper](https://arxiv.org/abs/2507.03724). It argues that large language models lack well-defined memory management, and it proposes treating memory as a manageable system resource. Its basic unit carries content plus metadata such as provenance and versioning, and memories can be composed, migrated and fused over time.

I agree with the framing, and it changes the questions. Once memory is a resource, you stop asking how to find a passage and start asking operational questions. Who wrote this? When did it become true? When did it stop? What replaced it? Which of two conflicting records wins, and why?

A vector index can help with the first part of that. It was never designed to answer the rest.

## Similarity is one operation

A vector index ranks by how close a passage is in meaning to a query. It does not read dates. It does not know that a record was superseded, or that a term ended on a Friday. Nothing in the ranking carries the idea that a fact has a window of validity.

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

Similarity tells you what to look at. An agent still has to know what was true when it asked.

---

*These runs were scored by our own code from our own logs, with no outside testers. We are building a memory system of our own, so weigh my opinions accordingly. This post is about the problem it has to solve, and I would rather you argue with the problem than take my word for the product.*

**Sources:** [MemOS (arXiv 2507.03724)](https://arxiv.org/abs/2507.03724); [Zep (arXiv 2501.13956)](https://arxiv.org/abs/2501.13956); [LongMemEval (arXiv 2410.10813)](https://arxiv.org/abs/2410.10813); the two stacks, [Cognee](https://github.com/topoteretes/cognee) and [Mem0](https://github.com/mem0ai/mem0).
