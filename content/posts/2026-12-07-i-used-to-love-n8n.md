+++
title = "I used to love n8n. In 2026, I can't justify it."
date = 2026-12-07T10:00:00Z
slug = "i-used-to-love-n8n"
description = "I spent two and a half years building my consulting practice on n8n. One weekend back inside and I'm out."
draft = false

[taxonomies]
tags = ["n8n", "automation", "ai-agents", "security", "opinion"]

[extra]
mirror = ["devto"]
featured = false
author = "Zubin J"
+++

*n8n just became Germany's most valuable AI startup. I spent two and a half years building my business on it. After one weekend back inside, I'm out.*

There's a particular kind of loyalty you develop toward software you've sold to other people. For two and a half years, n8n was that software for me. As a fractional CTO, I built my client offering around it, and my pitch barely changed: "Try Make, it's good to start. When you have more advanced needs, I'd be happy to set you up on n8n."

It was fiddly. It was also free to self-host, it ran on servers I controlled, and it was built in Berlin. I liked the idea of a European automation company beating Silicon Valley at its own game.

By the numbers, it has. In May, [SAP invested at a $5.2 billion valuation](https://www.bloomberg.com/news/articles/2026-05-12/sap-invests-in-ai-automation-startup-n8n-at-5-2-billion-value), more than double the [$2.5 billion it reached in its October 2025 Series C](https://www.bloomberg.com/news/articles/2025-10-09/ai-agent-startup-n8n-nets-2-5-billion-valuation-with-backing-from-nvidia). [The Next Web called it Germany's most valuable AI company](https://thenextweb.com/news/n8n-sap-joule-studio-workflow-automation). Seven years after it started as a Berlin side project, n8n is the success story Europe kept saying it couldn't produce.

So this weekend, I booted it up again. A job I used to finish in an afternoon ate most of my weekend. By Sunday night I had my verdict: n8n has become bloatware. It is heavier, harder and riskier than the jobs most people bring to it.

**From side project to $5.2 billion**

n8n's valuation across its last three rounds, in US dollars.

- **Series B**, Mar 2025: ~$0.3B\*
- **Series C**, Oct 2025, led by Accel: $2.5B
- **SAP investment**, May 2026: $5.2B

That is growth of 15 to 19 times in about 14 months, depending on which Series B figure you use.

\*Reported Series B valuations range from $270M (CB Insights) to $355M (Sifted). Sources: Bloomberg, Sifted, CB Insights, n8n.

## It's a different product now

Every hot startup eventually faces the same question: who is this actually for? For most of its life, n8n's answer was builders. People who wanted to wire one app to another without paying Zapier per task, and who didn't mind getting their hands dirty to do it.

That answer has changed. n8n now [calls itself an "AI orchestration platform"](https://tech.eu/2025/10/09/hyped-ai-business-automation-startup-n8n-raises-180m-valuing-it-at-2bn/), and its marquee deal is [being embedded inside SAP's Joule Studio](https://blog.n8n.io/n8n-sap/). The pitch has moved from "connect your apps" to "build AI agents," and the product has followed the money.

You can feel it in the release cycle. [n8n 2.0 shipped in December 2025](https://blog.n8n.io/introducing-n8n-2-0) with a [list of breaking changes](https://docs.n8n.io/2-0-breaking-changes/) long enough that the company built a migration-report tool just to help admins find what would break. Saving and publishing a workflow are now separate steps. And n8n says it is [targeting one to two major releases a year](https://contabo.com/blog/n8n-2-0-is-now-available-in-our-1-click-image/) from here on. Translation: more breaking changes, more often.

You can feel it in the pricing, too. When n8n moved to execution-based plans, its own forum turned sharp. "Making business self hosted edition limited is just plain dumb. We use our own computing power and n8n servers are not used," [one user wrote](https://community.n8n.io/t/new-plan-no-active-workflow-limits-introducing-n8n-new-pricing/163840). Another, [in a thread on self-hosted pricing](https://community.n8n.io/t/feedback-self-hosted-pricing/22727?page=5), said an enterprise license quote came in "in the Range of 600k to 1Mio € per year."

The way I see it, n8n has walked away from people like me: the consultants and agencies who set it up for clients and spread it by word of mouth. Its growth is coming from bigger buyers. YipitData found its [mid-market customer count rose more than tenfold in a year](https://www.yipitdata.com/resources/blog/n8n-vs-zapier-workflow-automation), from 12 to 122. The product now feels pulled two ways: routine back-office automation for large institutions on one side, a one-size-fits-all entry-level tool on the other. Neither is built for the builder in the middle.

## Simple jobs now take a weekend

Here's the thing nobody tells you about "low-code": the code doesn't disappear. It moves into expressions, JSON paths and node settings, where it's harder to read and harder to fix. In n8n, a task you could describe in one sentence can sprawl across a canvas of boxes and arrows.

I'm not the only one who has hit that wall. A thread on n8n's own forum is titled, with admirable bluntness, ["Great idea, terrible software."](https://community.n8n.io/t/great-idea-terrible-software/29304) "For a simple write to text file action you have to use at least 3 nodes," one user wrote. Another: "I expected good software and lost 3 days." An n8n team member replied that building an automation platform is "a complicated challenge" and that "for sure there are still rough edges." G2's own summary of n8n reviews says [41 reviews flag a "steep learning curve"](https://www.g2.com/products/N8N/reviews).

That was tolerable when n8n was the best free option. In 2026, AI changed the math. One automation agency that tested both approaches wrote that [workflows that took five hours to build in n8n could be created in about five minutes](https://growwstacks.com/blog/why-i-switched-from-n8n-to-agentic-workflows/) by describing them in plain English to an AI agent. A newsletter that built [the same AI research agent in n8n and in Claude Code](https://genaiunplugged.substack.com/p/n8n-vs-claude-code-comparison) scored Claude Code ahead. And one user who ran more than 15 n8n workflows on his own server [posted that an AI rebuilt every one of them in 20 minutes total](https://profile.google.com/@kaostyl). Minutes versus a weekend isn't a feature gap. It's a different era.

## The free alternatives are better at the basics

n8n's founding promise was freedom: your code, your servers, your rules. But it has never been open source in the strict sense, and it has always been a little touchy about that. It launched under Apache 2.0 with the Commons Clause, which [an Open Source Initiative mailing-list member called](https://lists.opensource.org/pipermail/license-discuss_lists.opensource.org/2020-July/021812.html) "just a rebranding of the Commons Clause" that "cannot be made OSI-compliant." Since 2022 it has used its own [Sustainable Use License](https://docs.n8n.io/n8n-community-license/sustainable-use-license), which bars reselling or hosting n8n for others.

**Open source? Read the license.**

n8n's code is public, but its license limits commercial use. Its closest self-hosted rival uses a standard open-source license.

**n8n**

- 2019 to Mar 2022: Apache 2.0 with the Commons Clause. Not open source by the Open Source Initiative's definition.
- Mar 2022 to today: Sustainable Use License. Source-available. Free for internal use; no reselling or hosting n8n for others.
- Free cloud tier: none

**Activepieces**

- Community edition: MIT license. Open source by the OSI definition. Free to self-host, modify and embed.
- Enterprise features: a separate commercial license for the enterprise folder only.
- Free cloud tier: 100 credits a day

Sources: n8n documentation, Open Source Initiative license-discuss list, Activepieces GitHub repository, Rework. As of December 2026.

Meanwhile, the field caught up. [Activepieces](https://github.com/activepieces/activepieces) ships its community edition under the MIT license and can be self-hosted for free. n8n's own comparison page describes it as ["focused heavily on usability, rapid setup, and strict open-source licensing"](https://n8n.io/vs/activepieces/), which is a fair summary of exactly what I wanted this weekend. Developers who want code-first or AI-first tools point to [Windmill and Flowise](https://composio.dev/content/top-n8n-alternatives). And n8n still has [no free cloud tier](https://resources.rework.com/de/tools/automation/best-activepieces-alternatives).

The people who know n8n best are leaving too. A software engineer on n8n's own forum, after months of heavy use, wrote that it would be ["way easier to rebuild everything I've made with n8n in code"](https://community.n8n.io/t/is-it-actually-possible-to-build-production-grade-automations/270192), and moved those workflows to Temporal. Another developer explained [why he stopped using n8n and wrote his own automation in Python](https://dev.to/dgmh10uk/why-i-stopped-using-n8n-and-wrote-my-own-automation-in-python-3k1g). Not every n8n feature has a better free equivalent. But for the jobs most people actually bring to it, there's now a shorter road.

## A tool that holds every key keeps getting broken into

To do its job, an automation platform has to hold the keys to everything it touches: your CRM, your inbox, your cloud accounts, your AI providers. That makes it one of the most valuable targets in a company's stack, and it means security failures don't stay contained. In the first five months of 2026, n8n had a lot of them.

- **January:** a flaw nicknamed "Ni8mare" was published with [the maximum CVSS score of 10.0](https://www.rapid7.com/blog/post/etr-ni8mare-n8scape-flaws-multiple-critical-vulnerabilities-affecting-n8n/). Cyera, which found it, said [more than 100,000 n8n servers were vulnerable](https://www.endorlabs.com/learn/n8mare-on-auth-street-supply-chain-attack-targets-n8n-ecosystem).
- **January:** attackers uploaded [eight npm packages posing as n8n integrations to steal OAuth credentials](https://thehackernews.com/2026/01/n8n-supply-chain-attack-abuses.html). Community nodes have "no sandboxing or isolation" from the n8n runtime.
- **February:** new critical flaws turned out to [bypass n8n's December fix](https://www.theregister.com/2026/02/05/n8n_security_woes_roll_on/) for an earlier code-execution bug.
- **March:** CISA confirmed that bug was [being exploited in the wild](https://www.theregister.com/2026/03/12/cisa_n8n_rce/), with [24,607 instances still unpatched](https://www.scworld.com/news/cisa-adds-n8n-rce-flaw-to-list-of-known-exploited-vulnerabilities) as of February.
- **April:** Cisco Talos reported that [phishing emails containing n8n webhook links rose 686 percent](https://blog.talosintelligence.com/the-n8n-n8mare/), as attackers used n8n's cloud to deliver malware.
- **May:** another [patch bypass](https://www.csa.gov.sg/alerts-and-advisories/alerts/al-2026-057/) meant some systems that had been patched could still be vulnerable.

**Six months of critical flaws**

n8n holds the keys to every app it connects. Here is how often those keys were at risk.

- **Dec 2025:** Code-execution flaw patched. CVE-2025-68613, rated 9.9 out of 10.
- **Jan 2026:** "Ni8mare" disclosed at the maximum score, 10.0. Cyera counted more than 100,000 vulnerable servers.
- **Jan 2026:** Eight fake integrations on npm posed as n8n nodes to steal OAuth credentials.
- **Feb 2026:** The December fix is bypassed. One batch adds six more critical flaws.
- **Mar 2026:** CISA confirms attacks in the wild. 24,607 instances were still unpatched in February.
- **Apr 2026:** Phishing via n8n webhooks up 686%, Cisco Talos reports, as attackers use n8n's cloud to deliver malware.
- **May 2026:** Another patch bypass. Some systems that were already patched could still be vulnerable.

Sources: n8n security advisories, Rapid7, Endor Labs, The Hacker News, The Register, SC World, Cisco Talos, Cyber Security Agency of Singapore.

The Cloud Security Alliance [laid out why this matters](https://labs.cloudsecurityalliance.org/research/csa-research-note-n8n-rce-ai-pipeline-attack-surface-2026031/). Once an attacker can run code on an n8n server, they can pull its encryption key and decrypt every stored credential. One compromised box becomes a skeleton key.

**One server, every key**

An automation server stores the credentials for every app it touches.

1. An attacker exploits a critical flaw to run code on an n8n server.
2. The attacker pulls the server's encryption key.
3. That key decrypts every stored credential: the CRM, the email inbox, cloud accounts and AI providers.

Code execution on an n8n server can expose its encryption key, and with it every stored credential.

Source: Cloud Security Alliance research note, March 2026.

For a fractional CTO, that's the end of the conversation. I can't hand a client a tool and tell them to patch it every few weeks, and hope the patches hold.

## Verdict: bloatware

n8n solved a real problem in 2019: automation without Zapier's bills or lock-in. It deserved to win, and it did. But the product that won isn't the one that earned the loyalty. In 2026, the free alternatives are simpler, AI tools are faster for small jobs, and n8n has piled on complexity, cost and a steady stream of security patches.

If you have a platform team that can run it, patch it and lock it down, n8n may still earn its place. For the small businesses and solo builders who made it famous, I can't recommend it anymore. I wanted a European success story. What I found was a product built for its investors, not for me.
