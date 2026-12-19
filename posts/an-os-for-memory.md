[category]: <> (Agents)
[date]: <> (2026/06/23)
[title]: <> (MemGPT, Memory Hierarchies and What Agents Should Remember (An operating system for memory))
[pandoc]: <> (--mathjax)

An LLM has two kinds of memory and neither is the kind you want. Its **weights** remember the whole internet but can't learn that you prefer Python to R. Its **context** remembers everything in the conversation perfectly, then forgets all of it the moment the conversation ends.

For a chatbot that's fine. For an agent that works with you for months (your coding assistant, a research assistant, a customer support agent that should remember the customer's last three tickets) it's a real problem. This post is about how people bolt memory onto agents, what can go wrong, and an old idea from operating systems that turned out to be a good way to think about it.

## What kind of memory?

Psychologists distinguish several memory systems, and the CoALA paper (Sumers et al., 2023) argued that the same distinctions are useful for agents:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 135" role="img" aria-label="Four kinds of agent memory: working memory, the context window; episodic, past conversations and runs; semantic, facts and preferences; procedural, skills, rules files and code" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="10" y="20" width="138" height="100" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="79" y="53.5" text-anchor="middle" font-size="14" font-weight="600">working</text><text x="79" y="68.5" text-anchor="middle" font-size="10" font-weight="400">what am I doing now?</text><text x="79" y="82.5" text-anchor="middle" font-size="10" font-weight="400"></text><text x="79" y="96.5" text-anchor="middle" font-size="10" font-weight="400">the context window</text>
<rect x="158" y="20" width="138" height="100" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="227" y="53.5" text-anchor="middle" font-size="14" font-weight="600">episodic</text><text x="227" y="68.5" text-anchor="middle" font-size="10" font-weight="400">what happened before?</text><text x="227" y="82.5" text-anchor="middle" font-size="10" font-weight="400"></text><text x="227" y="96.5" text-anchor="middle" font-size="10" font-weight="400">past conversations, runs</text>
<rect x="306" y="20" width="138" height="100" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="375" y="53.5" text-anchor="middle" font-size="14" font-weight="600">semantic</text><text x="375" y="68.5" text-anchor="middle" font-size="10" font-weight="400">what is true?</text><text x="375" y="82.5" text-anchor="middle" font-size="10" font-weight="400"></text><text x="375" y="96.5" text-anchor="middle" font-size="10" font-weight="400">facts, user preferences</text>
<rect x="454" y="20" width="138" height="100" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="523" y="53.5" text-anchor="middle" font-size="14" font-weight="600">procedural</text><text x="523" y="68.5" text-anchor="middle" font-size="10" font-weight="400">how do I do it?</text><text x="523" y="82.5" text-anchor="middle" font-size="10" font-weight="400"></text><text x="523" y="96.5" text-anchor="middle" font-size="10" font-weight="400">skills, rules files, code</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Four kinds of memory, borrowed from cognitive psychology via the CoALA framework.</figcaption>
</figure>

- **Working memory** is what's active right now: the context window.
- **Episodic memory** stores experiences: "last Tuesday the deployment failed because of a missing environment variable."
- **Semantic memory** stores facts with the episode stripped away: "the user's production database is Postgres 16."
- **Procedural memory** stores *how* to do things. For an LLM that's partly the weights, but increasingly it's text too: a `CLAUDE.md` or `AGENTS.md` file with the project's conventions, or a library of skills the agent can load (post 2).

The distinction matters because each kind needs a different policy. Episodes pile up and need summarising. Facts change and need updating. Procedures should be stable and carefully reviewed, because a bad one gets applied every time.

## MemGPT: the context window as RAM

The most influential paper here is **MemGPT** (Packer et al., October 2023), now the open-source project Letta. Its core idea is a metaphor from operating systems. A computer has a small fast memory (RAM) and a big slow one (disk), and the OS moves data between them so programs *feel* like they have unlimited memory. That's **virtual memory**, with paging.

MemGPT does the same with an LLM:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 285" role="img" aria-label="MemGPT&#x27;s memory hierarchy: a main context with system instructions, editable core memory blocks and a queue of recent messages; and external recall and archival storage that the model searches and writes to with function calls" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="10" y="25" width="300" height="225" rx="10" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/>
<text x="160" y="45" text-anchor="middle" font-size="13" font-weight="600">main context (like RAM)</text>
<rect x="25" y="60" width="270" height="40" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="160" y="76.5" text-anchor="middle" font-size="12" font-weight="600">system instructions</text><text x="160" y="91.5" text-anchor="middle" font-size="10" font-weight="400">fixed, read-only</text>
<rect x="25" y="110" width="270" height="50" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="160" y="131.5" text-anchor="middle" font-size="12" font-weight="600">core memory blocks</text><text x="160" y="146.5" text-anchor="middle" font-size="10" font-weight="400">user profile, agent persona: editable</text>
<rect x="25" y="170" width="270" height="66" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="160" y="193" text-anchor="middle" font-size="12" font-weight="600">recent messages (FIFO queue)</text><text x="160" y="208" text-anchor="middle" font-size="10" font-weight="400">oldest get evicted with a summary</text><text x="160" y="222" text-anchor="middle" font-size="10" font-weight="400">when the window fills up</text>
<text x="470" y="45" text-anchor="middle" font-size="13" font-weight="600">external storage (like disk)</text>
<rect x="370" y="60" width="210" height="70" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="475" y="85" text-anchor="middle" font-size="12" font-weight="600">archival storage</text><text x="475" y="100" text-anchor="middle" font-size="10" font-weight="400">facts, documents,</text><text x="475" y="114" text-anchor="middle" font-size="10" font-weight="400">vector + keyword index</text>
<rect x="370" y="165" width="210" height="70" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="475" y="190" text-anchor="middle" font-size="12" font-weight="600">recall storage</text><text x="475" y="205" text-anchor="middle" font-size="10" font-weight="400">every past message,</text><text x="475" y="219" text-anchor="middle" font-size="10" font-weight="400">searchable</text>
<line x1="310" y1="200" x2="370" y2="200" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="340" y="192" text-anchor="middle" font-size="11" font-weight="600" style="fill:var(--muted)">evict</text>
<line x1="370" y1="100" x2="310" y2="100" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5" stroke-dasharray="5 4"/>
<text x="340" y="92" text-anchor="middle" font-size="11" font-weight="600" style="fill:var(--muted)">search</text>
<text x="295" y="272" text-anchor="middle" font-size="11" font-weight="600" style="fill:var(--muted)">the LLM moves data itself, with function calls such as archival insert and recall search</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">MemGPT treats the context window like RAM and external stores like disk. The model itself decides what to page in and out.</figcaption>
</figure>

- The **main context** (RAM) holds the system instructions, a few editable **core memory blocks** (who the user is, who the agent is), and a queue of recent messages.
- **External storage** (disk) holds every past message (*recall storage*) and an open-ended store of facts and documents (*archival storage*), searchable by keyword and embedding.
- When the context fills up, old messages are evicted, with a recursive summary left behind.

The twist compared to an OS: **the model manages its own memory.** It gets functions like `core_memory_replace`, `archival_memory_insert` and `archival_memory_search`, and decides when to call them. If the user says "actually my name is Thinh, not Tim", the model calls `core_memory_replace`. If it needs something from three weeks ago, it searches. Memory management becomes just another tool in the loop.

## Three strategies, one simulation

To see the trade-offs, I simulated a long relationship: a user mentions 600 facts over 600 turns ("my sister lives in Melbourne", "the API key rotates monthly"), and about 15% of them get updated later ("I moved to Hanoi"). At the end, I ask about every fact and check whether the agent gives the *current* value. Four strategies:

1. **Window**: keep the last 120 turns verbatim and drop the rest.
2. **Rolling summary**: every 60 turns, compress the history; each compaction keeps any given fact with probability 0.85.
3. **Retrieval**: store every statement; when asked, retrieve the relevant ones (92% recall).
4. **Retrieval with recency**: same, but when several memories are equally relevant, the newer one wins.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 270" role="img" aria-label="Share of facts answered with their current value, by age. A 120-turn window forgets everything older; a rolling summary decays steadily; retrieval holds up with age but returns stale values for recently updated facts unless recency is part of the score" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="20" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="215" x2="80" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="80" y="234" text-anchor="middle" font-size="11" font-weight="400">0</text>
<line x1="160" y1="215" x2="160" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="160" y="234" text-anchor="middle" font-size="11" font-weight="400">100</text>
<line x1="240" y1="215" x2="240" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="240" y="234" text-anchor="middle" font-size="11" font-weight="400">200</text>
<line x1="320" y1="215" x2="320" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="320" y="234" text-anchor="middle" font-size="11" font-weight="400">300</text>
<line x1="400" y1="215" x2="400" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="400" y="234" text-anchor="middle" font-size="11" font-weight="400">400</text>
<line x1="480" y1="215" x2="480" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="480" y="234" text-anchor="middle" font-size="11" font-weight="400">500</text>
<line x1="560" y1="215" x2="560" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="560" y="234" text-anchor="middle" font-size="11" font-weight="400">600</text>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="215" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="219" text-anchor="end" font-size="11" font-weight="400">0%</text>
<line x1="80" y1="166.2" x2="560" y2="166.2" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="166.2" x2="80" y2="166.2" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="170.2" text-anchor="end" font-size="11" font-weight="400">25%</text>
<line x1="80" y1="117.5" x2="560" y2="117.5" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="117.5" x2="80" y2="117.5" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="121.5" text-anchor="end" font-size="11" font-weight="400">50%</text>
<line x1="80" y1="68.8" x2="560" y2="68.8" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="68.8" x2="80" y2="68.8" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="72.8" text-anchor="end" font-size="11" font-weight="400">75%</text>
<line x1="80" y1="20" x2="560" y2="20" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="20" x2="80" y2="20" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="24" text-anchor="end" font-size="11" font-weight="400">100%</text>
<text x="320" y="253" text-anchor="middle" font-size="12" font-weight="400">turns since the fact (or its latest update) was mentioned</text>
<text x="32" y="117.5" text-anchor="middle" font-size="12" font-weight="400" transform="rotate(-90 32 117.5)">answered with the current value</text>
<path d="M104 29.8 L152.1 29.8 L200.2 215 L248.3 215 L296.4 215 L344.4 215 L392.5 215 L440.6 215 L488.7 215 L536.8 215" style="fill:none;stroke:var(--red);stroke-width:2.5"/>
<circle cx="104" cy="29.8" r="3.5" style="fill:var(--red)"/>
<circle cx="152.1" cy="29.8" r="3.5" style="fill:var(--red)"/>
<circle cx="200.2" cy="215" r="3.5" style="fill:var(--red)"/>
<circle cx="248.3" cy="215" r="3.5" style="fill:var(--red)"/>
<circle cx="296.4" cy="215" r="3.5" style="fill:var(--red)"/>
<circle cx="344.4" cy="215" r="3.5" style="fill:var(--red)"/>
<circle cx="392.5" cy="215" r="3.5" style="fill:var(--red)"/>
<circle cx="440.6" cy="215" r="3.5" style="fill:var(--red)"/>
<circle cx="488.7" cy="215" r="3.5" style="fill:var(--red)"/>
<circle cx="536.8" cy="215" r="3.5" style="fill:var(--red)"/>
<path d="M104 30.1 L152.1 57.9 L200.2 81.5 L248.3 101.5 L296.4 118.6 L344.4 132.8 L392.5 145.4 L440.6 155.8 L488.7 164.7 L536.8 172.2" style="fill:none;stroke:var(--yellow);stroke-width:2.5"/>
<circle cx="104" cy="30.1" r="3.5" style="fill:var(--yellow)"/>
<circle cx="152.1" cy="57.9" r="3.5" style="fill:var(--yellow)"/>
<circle cx="200.2" cy="81.5" r="3.5" style="fill:var(--yellow)"/>
<circle cx="248.3" cy="101.5" r="3.5" style="fill:var(--yellow)"/>
<circle cx="296.4" cy="118.6" r="3.5" style="fill:var(--yellow)"/>
<circle cx="344.4" cy="132.8" r="3.5" style="fill:var(--yellow)"/>
<circle cx="392.5" cy="145.4" r="3.5" style="fill:var(--yellow)"/>
<circle cx="440.6" cy="155.8" r="3.5" style="fill:var(--yellow)"/>
<circle cx="488.7" cy="164.7" r="3.5" style="fill:var(--yellow)"/>
<circle cx="536.8" cy="172.2" r="3.5" style="fill:var(--yellow)"/>
<path d="M104 65.2 L152.1 60.6 L200.2 60.7 L248.3 38.9 L296.4 38.4 L344.4 35.5 L392.5 44.9 L440.6 30.8 L488.7 31.7 L536.8 31.7" style="fill:none;stroke:var(--blue);stroke-width:2.5"/>
<circle cx="104" cy="65.2" r="3.5" style="fill:var(--blue)"/>
<circle cx="152.1" cy="60.6" r="3.5" style="fill:var(--blue)"/>
<circle cx="200.2" cy="60.7" r="3.5" style="fill:var(--blue)"/>
<circle cx="248.3" cy="38.9" r="3.5" style="fill:var(--blue)"/>
<circle cx="296.4" cy="38.4" r="3.5" style="fill:var(--blue)"/>
<circle cx="344.4" cy="35.5" r="3.5" style="fill:var(--blue)"/>
<circle cx="392.5" cy="44.9" r="3.5" style="fill:var(--blue)"/>
<circle cx="440.6" cy="30.8" r="3.5" style="fill:var(--blue)"/>
<circle cx="488.7" cy="31.7" r="3.5" style="fill:var(--blue)"/>
<circle cx="536.8" cy="31.7" r="3.5" style="fill:var(--blue)"/>
<path d="M104 39 L152.1 49.8 L200.2 40.4 L248.3 29.4 L296.4 34.7 L344.4 26.2 L392.5 36.6 L440.6 27.2 L488.7 27.8 L536.8 31.7" style="fill:none;stroke:var(--green);stroke-width:2.5"/>
<circle cx="104" cy="39" r="3.5" style="fill:var(--green)"/>
<circle cx="152.1" cy="49.8" r="3.5" style="fill:var(--green)"/>
<circle cx="200.2" cy="40.4" r="3.5" style="fill:var(--green)"/>
<circle cx="248.3" cy="29.4" r="3.5" style="fill:var(--green)"/>
<circle cx="296.4" cy="34.7" r="3.5" style="fill:var(--green)"/>
<circle cx="344.4" cy="26.2" r="3.5" style="fill:var(--green)"/>
<circle cx="392.5" cy="36.6" r="3.5" style="fill:var(--green)"/>
<circle cx="440.6" cy="27.2" r="3.5" style="fill:var(--green)"/>
<circle cx="488.7" cy="27.8" r="3.5" style="fill:var(--green)"/>
<circle cx="536.8" cy="31.7" r="3.5" style="fill:var(--green)"/>
<text x="248" y="203.3" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--red)">keep the last 120 turns</text>
<text x="344" y="129.2" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--yellow)">rolling summary</text>
<text x="208" y="78.5" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--blue)">retrieval by relevance only</text>
<text x="344" y="16" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--green)">retrieval with a recency term</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">600 simulated facts, 15% of them updated later ("I moved to Hanoi"). Retrieval without recency picks the old or new version at random.</figcaption>
</figure>

The shapes are the point, not the exact numbers:

- The **window** is perfect and then falls off a cliff. Anything older than the window is gone.
- The **summary** decays geometrically: a fact that has been through $k$ compactions survives with probability $0.85^k$. That's the compounding from post 1 in a new costume. Ten compactions keep only 20%. Summaries are lossy, and losses compound.
- **Retrieval** barely cares about age, but it has a subtle failure: when a fact was updated, both "I live in Sydney" and "I moved to Hanoi" are in the store and both are relevant. Relevance alone can't tell which is current, so it's a coin flip. That's why plain retrieval does *worst* on recent facts in the chart (77%): recently stated values are disproportionately updates.
- Adding **recency** to the score fixes most of that (92% overall, 88% on updated facts).

## Scoring memories: recency, importance, relevance

The **Generative Agents** paper (Park et al., 2023), the one with 25 simulated characters living in a little town, gave the cleanest retrieval formula I know. Each memory $m$ gets a score

$$\text{score}(m) = \alpha_1 \cdot \underbrace{\gamma^{\,\Delta t(m)}}_{\text{recency}} + \alpha_2 \cdot \underbrace{\frac{\text{imp}(m)}{10}}_{\text{importance}} + \alpha_3 \cdot \underbrace{\cos\big(E(q), E(m)\big)}_{\text{relevance}},$$

where $\Delta t$ is the hours since the memory was last accessed, $\gamma = 0.995$, and importance is a 1-to-10 rating the LLM assigns when the memory is created ("ate breakfast" is a 1, "got engaged" is a 9). The top-scoring memories go into the context.

Each term fixes a different failure: relevance finds the right topic, recency prefers the current version, importance keeps rare but significant events from being buried by trivia. With $\gamma = 0.995$, recency halves every $\ln 2 / -\ln 0.995 \approx 138$ hours, about six days.

There's a nice echo of human memory research here. The **ACT-R** cognitive architecture (Anderson and colleagues) models how easy a memory is to recall with a *base-level activation*

$$B = \ln \sum_{j=1}^{n} t_j^{-d},$$

summing over the $n$ past times $t_j$ the memory was used, with decay $d \approx 0.5$. Memories used often and recently are easy to recall, and the decay is a power law rather than exponential, matching Ebbinghaus's forgetting curves. A memory used once an hour ago has activation 0; once 100 hours ago, $-2.3$; five times with the last use 100 hours ago, $-1.0$. Repetition partly makes up for age. If I were building a memory system from scratch, I'd seriously consider this power-law form over the exponential one.

## Writing is harder than reading

Most discussion focuses on *retrieval*, but the harder problem is *writing*: what should be stored, in what form, and when should something be updated or deleted?

A few systems worth knowing:

- **Mem0** (Chhikara et al., 2025) runs an extraction step after each exchange that proposes candidate memories, then for each one decides between ADD, UPDATE, DELETE or do nothing by comparing it with similar existing memories. That explicit update step is exactly what fixes the stale-fact problem in my simulation.
- **A-MEM** (Xu et al., 2025) organises memories like a Zettelkasten: each note gets keywords, tags and links to related notes, and adding a note can update the notes it links to.
- **ChatGPT** got saved memories in 2024 and, from April 2025, the ability to reference past chats; Claude and Gemini added similar features during 2025. In all of them you can view and delete what's stored, which tells you how sensitive this is.

And the benchmarks agree it's hard. **LongMemEval** (Wu et al., 2024) tests five abilities over long chat histories: extracting information, reasoning across sessions, temporal reasoning ("what did I say *before* I moved?"), handling knowledge updates, and abstaining when the answer was never given. Commercial assistants and long-context models both dropped substantially compared to reading the relevant sessions directly. Knowledge updates and temporal reasoning were among the hardest, matching the simulation above.

## What can go wrong

Memory makes agents more useful and also creates new failure modes:

- **Stale facts**, as above. Every memory needs a timestamp, and updates should replace, not just add.
- **Over-generalisation.** "The user asked for a short answer once" becomes "the user always wants short answers". Episodic-to-semantic consolidation needs evidence thresholds.
- **Memory poisoning.** If an agent writes memories based on content it reads (a web page, an email), an attacker can plant instructions that persist across sessions. That's prompt injection (post 11) with a long fuse.
- **Privacy.** A memory system is a profile of a person. What's stored, for how long, and who can see it are design decisions, not afterthoughts.

## A practical recipe

For most agents I'd start simple:

1. **Procedural memory as files**: a rules file the agent reads at start-up and that humans review, like a `CLAUDE.md`.
2. **A small, structured core memory** in the context: user profile, current project, open tasks. The agent edits it with tools and every edit is logged.
3. **Episodes in a searchable store** (BM25 plus embeddings, as in post 3), retrieved with relevance and recency.
4. **Compaction with a checklist**: when summarising, keep decisions, constraints, open questions and identifiers, and explicitly note what changed.

Then measure on your own long conversations, especially the facts that changed.

## What I take from this

**The context window is RAM, not memory.** Anything that must outlive a session needs to be written somewhere and found again.

**Summaries leak geometrically.** A fact that survives each compaction with probability $s$ survives $k$ of them with probability $s^k$.

**Relevance isn't enough; time matters.** Without recency, retrieval can't tell the old value from the new one.

**Writing is the hard part.** Deciding what to store, update and forget is where memory systems actually differ.

Next post: instead of one agent with a big memory, what about many agents with small ones? Multi-agent systems, and the math of when adding agents helps and when it makes things worse.

<p class="code-note"><span class="code-tag">Code</span> The memory simulation, the Generative Agents score and the ACT-R activation are in <a href="https://github.com/tqdpham96/blog/blob/main/code/a07_memory.py"><code>a07_memory.py</code></a>.</p>

**References**

1. Packer, C., Wooders, S., Lin, K., et al. (2023). MemGPT: Towards LLMs as operating systems. *arXiv:2310.08560*.
2. Sumers, T. R., Yao, S., Narasimhan, K., & Griffiths, T. L. (2023). Cognitive architectures for language agents. *arXiv:2309.02427*; *TMLR* (2024).
3. Park, J. S., O'Brien, J. C., Cai, C. J., et al. (2023). Generative agents: Interactive simulacra of human behavior. *UIST 2023*; *arXiv:2304.03442*.
4. Anderson, J. R., & Schooler, L. J. (1991). Reflections of the environment in memory. *Psychological Science*, 2(6), 396-408.
5. Ebbinghaus, H. (1885). *Über das Gedächtnis*. Leipzig: Duncker & Humblot.
6. Chhikara, P., Khant, D., Aryan, S., Singh, T., & Yadav, D. (2025). Mem0: Building production-ready AI agents with scalable long-term memory. *arXiv:2504.19413*.
7. Xu, W., Liang, Z., Mei, K., et al. (2025). A-MEM: Agentic memory for LLM agents. *arXiv:2502.12110*.
8. Wu, D., Wang, H., Yu, W., et al. (2024). LongMemEval: Benchmarking chat assistants on long-term interactive memory. *arXiv:2410.10813*; *ICLR 2025*.
9. OpenAI (2025). Memory and new controls for ChatGPT (update on referencing chat history). *OpenAI blog*, April 10.
10. Denning, P. J. (1970). Virtual memory. *ACM Computing Surveys*, 2(3), 153-189.
