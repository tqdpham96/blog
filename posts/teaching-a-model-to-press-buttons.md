[category]: <> (Agents)
[date]: <> (2026/03/24)
[title]: <> (Function Calling, Constrained Decoding and the Model Context Protocol (Teaching a model to press buttons))
[pandoc]: <> (--mathjax)

A language model produces text. That's all it can ever do. Yet agents book flights, merge pull requests and query databases. The bridge between "produces text" and "does things" is surprisingly thin: the model writes text in an agreed format, and some ordinary code reads it and acts.

This post is about that bridge. How tool calling works, why a model's JSON can be guaranteed valid, why giving an agent *more* tools can make it *worse*, and what the Model Context Protocol (MCP) actually standardises. MCP went from an Anthropic side project in November 2024 to an industry standard run by a Linux Foundation project in December 2025, which is fast even by AI standards.

## Function calling is just structured output

Here's the whole mechanism:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 310" role="img" aria-label="Sequence of a tool call: the app sends messages and tool schemas to the LLM; the LLM replies with a structured call; the app runs the function and sends the result back; the LLM answers or calls another tool" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="15" y="10" width="150" height="34" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="90" y="31.3" text-anchor="middle" font-size="12" font-weight="600">your app</text>
<line x1="90" y1="44" x2="90" y2="300" style="stroke:var(--muted);stroke-width:1.5" stroke-dasharray="5 4"/>
<rect x="225" y="10" width="150" height="34" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="300" y="31.3" text-anchor="middle" font-size="12" font-weight="600">LLM</text>
<line x1="300" y1="44" x2="300" y2="300" style="stroke:var(--muted);stroke-width:1.5" stroke-dasharray="5 4"/>
<rect x="435" y="10" width="150" height="34" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="510" y="31.3" text-anchor="middle" font-size="12" font-weight="600">the tool (your code)</text>
<line x1="510" y1="44" x2="510" y2="300" style="stroke:var(--muted);stroke-width:1.5" stroke-dasharray="5 4"/>
<line x1="90" y1="72" x2="300" y2="72" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="125.6" y="52" width="138.8" height="16" style="fill:var(--bg)"/>
<text x="195" y="65" text-anchor="middle" font-size="11" font-weight="400">messages + tool schemas</text>
<line x1="300" y1="112" x2="90" y2="112" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="100.4" y="92" width="189.2" height="16" style="fill:var(--bg)"/>
<text x="195" y="105" text-anchor="middle" font-size="11" font-weight="400">tool call: weather(city = Hanoi)</text>
<line x1="90" y1="152" x2="510" y2="152" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="136.2" y="132" width="127.6" height="16" style="fill:var(--bg)"/>
<text x="200" y="145" text-anchor="middle" font-size="11" font-weight="400">app runs the function</text>
<line x1="510" y1="192" x2="90" y2="192" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="141.8" y="172" width="116.4" height="16" style="fill:var(--bg)"/>
<text x="200" y="185" text-anchor="middle" font-size="11" font-weight="400">result: 31 C, humid</text>
<line x1="90" y1="232" x2="300" y2="232" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="97.6" y="212" width="194.8" height="16" style="fill:var(--bg)"/>
<text x="195" y="225" text-anchor="middle" font-size="11" font-weight="400">result appended as a tool message</text>
<line x1="300" y1="272" x2="90" y2="272" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="94.8" y="252" width="200.4" height="16" style="fill:var(--bg)"/>
<text x="195" y="265" text-anchor="middle" font-size="11" font-weight="400">final answer, or another tool call</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">The model never runs anything. It writes a structured request; your code decides whether and how to execute it.</figcaption>
</figure>

1. Your app sends the conversation plus a list of tools. Each tool has a name, a description in plain English, and a **JSON Schema** for its arguments.
2. The model either answers normally or emits a **tool call**: a name plus arguments that match the schema.
3. Your code runs the function (or refuses to), and sends the result back as a new message.
4. The model continues, possibly calling more tools.

The model never executes anything. That separation is a feature: your code is a checkpoint where you can validate arguments, ask the user for permission, rate-limit, log, or sandbox.

How does a model learn to do this? Early papers like **Toolformer** (Schick et al., February 2023) showed a model could teach itself when to insert API calls by keeping the ones that reduced its loss on the following text. Then OpenAI shipped function calling in its API in June 2023, and since then it's been a standard part of post-training: models are fine-tuned on many examples of conversations with tool schemas and correct calls, then refined with RL on tasks where calling the right tool is what earns the reward.

## Making the JSON valid by construction

A tool call is useless if it doesn't parse. Suppose the model emits each token of a 60-token call correctly-formatted with probability $p$. Then the whole call is valid with probability $p^{60}$, the same compounding as in the first post:

| per-token validity $p$ | 0.99 | 0.995 | 0.999 |
|---|---|---|---|
| valid 60-token call | 54.7% | 74.0% | 94.2% |

Modern models are better than this per token, but the lesson stands: across thousands of calls, "almost always valid" means "breaks every day".

**Constrained decoding** removes the problem completely. At each step the model produces a distribution $p(t \mid \text{prefix})$ over the vocabulary. Given the schema, we can compute the set $\mathcal{V}_{\text{ok}}(\text{prefix})$ of tokens that keep the output a valid prefix of *some* string the schema accepts. Then we sample from the renormalised distribution

$$\tilde p(t \mid \text{prefix}) = \frac{p(t \mid \text{prefix})\,\mathbf{1}[t \in \mathcal{V}_{\text{ok}}]}{\sum_{t' \in \mathcal{V}_{\text{ok}}} p(t' \mid \text{prefix})}.$$

In practice, you set the logits of forbidden tokens to $-\infty$ before the softmax. Invalid output becomes impossible, not just unlikely.

The clever part is computing $\mathcal{V}_{\text{ok}}$ fast. A JSON Schema (without recursion) can be compiled into a regular expression, and a regular expression into a **finite-state machine**. Willard and Louf (2023) showed you can precompute, for every FSM state, which vocabulary tokens are allowed, so each decoding step costs one table lookup. Recursive schemas need a pushdown automaton (a context-free grammar), which is harder but also solved. OpenAI's "structured outputs" (August 2024) and similar features from other providers are built on this idea.

One subtlety I like: masking guarantees the *format*, not the *content*. And forcing a model down a path it didn't want can make the content worse. If the model wanted to write a comment before the JSON and you forbid it, the probability mass gets pushed onto tokens it considered unlikely. That's why good implementations let the model reason first and constrain only the final call.

## More tools, more confusion

Give an agent 5 tools and it picks well. Give it 500 and it gets lost. Two separate reasons.

**Cost.** Each tool definition takes tokens: a name, a description, a schema, maybe 100 to 300 tokens. A thousand tools at 150 tokens each is 150,000 tokens of context before the user has typed anything. Post 2 explained why that's expensive, and why it dilutes attention.

**Confusion.** Choosing a tool is a noisy argmax. Model it like this: the right tool has a "match score" $X^\ast \sim \mathcal{N}(\mu, 1)$, every other tool has $X_j \sim \mathcal{N}(0, 1)$, and the model picks the highest. With $N$ tools,

$$P(\text{correct}) = P\Big(X^\ast > \max_{j \le N-1} X_j\Big) = \int \phi(x - \mu)\, \Phi(x)^{N-1}\, dx,$$

where $\phi$ and $\Phi$ are the standard normal density and CDF. That alone decays slowly, because the maximum of $N$ standard normals grows only like $\sqrt{2 \ln N}$. The real killer is **near-duplicates**: `search_issues` versus `search_pull_requests` versus `list_issues`. In big tool collections a few percent of tools look almost exactly like the right one. Here is my toy model with a margin $\mu = 4$ and 3% of tools being near-duplicates (scored only 0.5 lower than the right tool):

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 270" role="img" aria-label="Toy model of tool choice: with every definition in the context, accuracy falls from 95 percent at 5 tools to 45 percent at 100 and 8 percent at 1000. Searching for a shortlist of 5 first keeps it above 80 percent" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="20" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="215" x2="80" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="80" y="234" text-anchor="middle" font-size="11" font-weight="400">1</text>
<line x1="240" y1="215" x2="240" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="240" y="234" text-anchor="middle" font-size="11" font-weight="400">10</text>
<line x1="400" y1="215" x2="400" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="400" y="234" text-anchor="middle" font-size="11" font-weight="400">100</text>
<line x1="560" y1="215" x2="560" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="560" y="234" text-anchor="middle" font-size="11" font-weight="400">1000</text>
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
<text x="320" y="253" text-anchor="middle" font-size="12" font-weight="400">number of tools available (log scale)</text>
<text x="32" y="117.5" text-anchor="middle" font-size="12" font-weight="400" transform="rotate(-90 32 117.5)">right tool chosen</text>
<path d="M80 20 L128.2 22.7 L156.3 25.2 L191.8 29.6 L215.2 31.4 L240 33.3 L258.2 34.8 L284.6 36.8 L306.4 38.5 L330.9 40.3 L353.2 42.1 L376.2 43.8 L400 45.7 L422.4 47.4 L445.7 49.2 L468.5 50.9 L491.3 52.7 L514.2 54.5 L537.1 56.2 L560 58" style="fill:none;stroke:var(--green);stroke-width:2.5"/>
<path d="M80 20 L128.2 22.7 L156.3 25.2 L191.8 29.6 L215.2 33.8 L240 39.9 L258.2 45.8 L284.6 56.5 L306.4 67.7 L330.9 81 L353.2 96 L376.2 112.1 L400 128.3 L422.4 144.3 L445.7 158.1 L468.5 169.3 L491.3 179.3 L514.2 187.6 L537.1 193.5 L560 198.5" style="fill:none;stroke:var(--red);stroke-width:2.5"/>
<text x="412.7" y="35.6" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--green)">search for 5 tools, then choose</text>
<text x="364.5" y="144.8" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--red)">all tool definitions in the context</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">A noisy-argmax model where 3% of tools are near-duplicates of the right one. The exact numbers are made up; the shape is the point.</figcaption>
</figure>

With all definitions in context, accuracy drops from 95% at 5 tools to 45% at 100. If instead the agent first *searches* for tools (BM25 or embeddings over tool descriptions, exactly the retrieval of the last post) and then chooses among a shortlist of 5, it stays above 80% even with a thousand tools. My toy is a bit generous to tool search, because in reality the near-duplicates also tend to make the shortlist. But the direction matches what people report, and it's why Anthropic added a "tool search" feature to its API last November.

Practical rules that follow:

- **Write tool descriptions for the model, like docs for a new colleague.** Say when to use the tool *and when not to*. The description is part of the score $X^\ast$.
- **Merge or remove near-duplicates.** One `search(query, type)` tool beats four almost-identical ones.
- **Return useful errors.** "Invalid date format, expected YYYY-MM-DD" lets the agent fix itself (the detection rate $d$ from post 1). A stack trace usually doesn't.
- **Return small results.** Paginate, truncate, summarise. A tool that dumps 50,000 tokens is a context bomb.

## MCP: a USB port for tools

Before MCP, every combination of app and service needed its own integration. Ten AI apps and a hundred services meant up to a thousand connectors. The Model Context Protocol, released by Anthropic in November 2024, turns that $M \times N$ problem into $M + N$: each service implements one **MCP server**, each app implements one **MCP client**, and any client can talk to any server.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 275" role="img" aria-label="MCP architecture: a host application contains the LLM and one MCP client per server. Each client talks JSON-RPC to one server, such as GitHub, Postgres or a file system server, which exposes tools, resources and prompts" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="10" y="30" width="220" height="210" rx="10" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/>
<text x="120" y="52" text-anchor="middle" font-size="12" font-weight="600">host (chat app, IDE, agent)</text>
<rect x="40" y="70" width="160" height="40" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="120" y="94.3" text-anchor="middle" font-size="12" font-weight="600">LLM</text>
<rect x="40" y="130" width="160" height="28" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="120" y="148" text-anchor="middle" font-size="11" font-weight="600">MCP client 1</text>
<rect x="40" y="165" width="160" height="28" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="120" y="183" text-anchor="middle" font-size="11" font-weight="600">MCP client 2</text>
<rect x="40" y="200" width="160" height="28" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="120" y="218" text-anchor="middle" font-size="11" font-weight="600">MCP client 3</text>
<rect x="370" y="40" width="210" height="52" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="475" y="62.5" text-anchor="middle" font-size="12" font-weight="600">GitHub server</text><text x="475" y="77.5" text-anchor="middle" font-size="10" font-weight="400">tools: open PR, search issues</text>
<line x1="200" y1="144" x2="370" y2="66" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="370" y1="72" x2="200" y2="150" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5" stroke-dasharray="5 4"/>
<rect x="370" y="110" width="210" height="52" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="475" y="132.5" text-anchor="middle" font-size="12" font-weight="600">Postgres server</text><text x="475" y="147.5" text-anchor="middle" font-size="10" font-weight="400">resources: tables, rows</text>
<line x1="200" y1="179" x2="370" y2="136" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="370" y1="142" x2="200" y2="185" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5" stroke-dasharray="5 4"/>
<rect x="370" y="180" width="210" height="52" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="475" y="202.5" text-anchor="middle" font-size="12" font-weight="600">files server</text><text x="475" y="217.5" text-anchor="middle" font-size="10" font-weight="400">prompts, resources: files</text>
<line x1="200" y1="214" x2="370" y2="206" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="370" y1="212" x2="200" y2="220" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5" stroke-dasharray="5 4"/>
<text x="285" y="262" text-anchor="middle" font-size="11" font-weight="600" style="fill:var(--muted)">JSON-RPC over stdio (local) or HTTP (remote)</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Model Context Protocol: one client per server inside the host. A server written once works with every host that speaks the protocol.</figcaption>
</figure>

The design borrows from the Language Server Protocol, which did the same thing for programming-language support in editors. Under the hood it's **JSON-RPC 2.0** messages, carried over standard input/output for local servers or HTTP for remote ones. A server can offer three kinds of things:

- **Tools**: functions the model can call (open a pull request, run a query). Model-controlled.
- **Resources**: data the app can read and put into context (a file, a table, a document). App-controlled.
- **Prompts**: reusable templates the user can pick (like a slash command). User-controlled.

The distinction between who controls what is the interesting design choice. A resource doesn't let the model do anything; a tool does. That makes it easier for a host app to decide what needs the user's permission.

The timeline was quick:

- **November 2024**: Anthropic open-sources MCP with servers for GitHub, Slack, Postgres and others.
- **March 2025**: a spec revision adds a streamable HTTP transport and OAuth-based authorization for remote servers. OpenAI announces support the same month, Google soon after.
- **June 2025**: structured tool outputs, and "elicitation", letting a server ask the user for input mid-call.
- **November 2025**: a release adding asynchronous long-running operations, better support for stateless servers, server identity and official extensions, plus a community registry of servers.
- **December 2025**: Anthropic donates MCP to the new Agentic AI Foundation under the Linux Foundation, co-founded with Block and OpenAI.

The surprise twist came in November, when Anthropic published a post about **code execution with MCP**. Instead of loading every tool definition into the context and making one model call per tool call, you present MCP servers to the agent as a folder of code modules. The agent lists the folder, reads only the definitions it needs, and writes a short program that calls several tools and filters the results *before* anything reaches the context. In their example, that cut a workflow from about 150,000 tokens to about 2,000, a 98.7% saving. Cloudflare reported the same idea under the name "Code Mode". It's the tool-search argument above taken to its conclusion, and it's a preview of post 6, where agents that act in code beat agents that act in JSON.

## Tools as an interface for a strange new user

The framing I find most useful: **tools are a user interface, and the user is an LLM.** Good UI design principles carry over almost unchanged. Make the common thing easy and the dangerous thing hard. Use clear names. Give feedback after every action. Don't show 300 buttons at once. Make errors explain how to recover.

In *Building effective agents*, Anthropic's engineers wrote that while building their SWE-bench agent they spent more time optimising the tools than the overall prompt. Having built a few small agents now, I believe it.

## What I take from this

**A tool call is structured text.** The model proposes, your code disposes. Every safety and reliability check lives in that gap.

**Constrained decoding makes format errors impossible.** Mask invalid tokens, renormalise. But it fixes the format, not the judgement.

**Tool choice is a noisy argmax, and near-duplicates are what break it.** Fewer, clearer tools, or a search step before choosing.

**MCP standardised the plug, not the intelligence.** It solved the $M \times N$ integration problem. What the agent does with a thousand plugs is still up to context engineering.

Next post: once you have a model, tools and retrieval, how do you wire them together? Two very different philosophies: LangGraph's explicit state machines and DSPy's "programming, not prompting".

<p class="code-note"><span class="code-tag">Code</span> The JSON-validity arithmetic and the tool-choice simulation are in <a href="https://github.com/tqdpham96/blog/blob/main/code/a04_tool_selection.py"><code>a04_tool_selection.py</code></a>.</p>

**References**

1. Schick, T., Dwivedi-Yu, J., Dessì, R., et al. (2023). Toolformer: Language models can teach themselves to use tools. *arXiv:2302.04761*.
2. OpenAI (2023). Function calling and other API updates. *OpenAI blog*, June 13.
3. Willard, B. T., & Louf, R. (2023). Efficient guided generation for large language models. *arXiv:2307.09702*.
4. Patil, S. G., Zhang, T., Wang, X., & Gonzalez, J. E. (2023). Gorilla: Large language model connected with massive APIs. *arXiv:2305.15334*. (And the Berkeley Function Calling Leaderboard.)
5. Anthropic (2024). Introducing the Model Context Protocol. *Anthropic news*, November 25.
6. Model Context Protocol specification, revisions 2025-03-26, 2025-06-18 and 2025-11-25. *modelcontextprotocol.io*.
7. Anthropic (2025). Code execution with MCP: Building more efficient agents. *Anthropic Engineering*, November 4.
8. Anthropic (2025). Donating the Model Context Protocol and establishing the Agentic AI Foundation. *Anthropic news*, December 9.
9. Anthropic (2025). Writing effective tools for agents, with agents. *Anthropic Engineering*, September.
10. Thurstone, L. L. (1927). A law of comparative judgment. *Psychological Review*, 34(4), 273-286.
