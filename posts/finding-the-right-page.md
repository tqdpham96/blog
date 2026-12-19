[category]: <> (Agents)
[date]: <> (2026/02/24)
[title]: <> (BM25, Dense Retrieval, Reciprocal Rank Fusion and Agentic RAG (Finding the right page))
[pandoc]: <> (--mathjax)

An LLM knows a lot, but it doesn't know *your* things: your company's policies, last week's meeting notes, the code in your repository, the paper that came out yesterday. The standard fix has a slightly clunky name, **retrieval-augmented generation** (RAG): before the model answers, search for relevant text and paste it into the context.

Every few months someone declares RAG dead because context windows got bigger. The last post explained why that doesn't follow: a million-token window is not a million tokens of attention, and you pay for every token on every call. Search is still the "select" part of context engineering, and it's still most of the battle.

This post goes from the 1990s formula that still powers most search engines, through neural embeddings, to the newer idea of letting the agent do the searching itself. And because I like testing things on real data, I built a tiny search engine over this blog's own posts.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 255" role="img" aria-label="A retrieval pipeline: the query goes to BM25 and a dense retriever, results are fused with reciprocal rank fusion, reranked, and given to the LLM. In agentic RAG the LLM can loop back and search again with a new query" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<rect x="10" y="95" width="90" height="50" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="55" y="124.7" text-anchor="middle" font-size="13" font-weight="600">query</text>
<rect x="140" y="45" width="110" height="46" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="195" y="64" text-anchor="middle" font-size="13" font-weight="600">BM25</text><text x="195" y="80" text-anchor="middle" font-size="11" font-weight="400">exact words</text>
<rect x="140" y="150" width="110" height="46" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="195" y="169" text-anchor="middle" font-size="13" font-weight="600">dense</text><text x="195" y="185" text-anchor="middle" font-size="11" font-weight="400">meaning</text>
<line x1="100" y1="112" x2="140" y2="70" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="100" y1="128" x2="140" y2="172" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="290" y="95" width="90" height="50" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/><text x="335" y="116" text-anchor="middle" font-size="13" font-weight="600">fuse</text><text x="335" y="132" text-anchor="middle" font-size="11" font-weight="400">RRF</text>
<line x1="250" y1="70" x2="290" y2="112" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="250" y1="172" x2="290" y2="128" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="415" y="95" width="80" height="50" rx="8" style="fill:var(--surface);stroke:var(--divider);stroke-width:1.5"/><text x="455" y="116" text-anchor="middle" font-size="13" font-weight="600">rerank</text><text x="455" y="132" text-anchor="middle" font-size="11" font-weight="400">top 50</text>
<line x1="380" y1="120" x2="415" y2="120" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="525" y="95" width="65" height="50" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="557.5" y="124.7" text-anchor="middle" font-size="13" font-weight="600">LLM</text>
<line x1="495" y1="120" x2="525" y2="120" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<path d="M557 145 C557 250, 55 250, 55 145" style="fill:none;stroke:var(--muted);stroke-width:1.5" stroke-dasharray="5 4" marker-end="url(#ah)"/>
<text x="305" y="238" text-anchor="middle" font-size="12" font-weight="600" style="fill:var(--muted)">agentic RAG: not enough yet? the model rewrites the query and searches again</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Classic RAG is the straight line. Agentic RAG adds the dashed loop.</figcaption>
</figure>

## Lexical search: BM25

Start with the oldest idea: a document is relevant if it contains the query's words, especially the rare ones.

**Inverse document frequency.** If a word appears in almost every document ("model", "the"), finding it tells you little. If it appears in 3 out of 10,000 ("Kybalion"), finding it tells you a lot. With $N$ documents and $n(w)$ of them containing word $w$, BM25 uses

$$\text{IDF}(w) = \ln\!\left(1 + \frac{N - n(w) + 0.5}{n(w) + 0.5}\right).$$

That odd-looking ratio isn't arbitrary. It comes from the Robertson-Spärck Jones probabilistic model: it's (a smoothed version of) the log-odds that a word appears in a relevant document versus an irrelevant one, under the assumption that relevant documents are rare. It's the same "weight of evidence" idea as the log-odds post in my probability series, just applied to words.

**Term frequency, with saturation.** A document that mentions "Kybalion" ten times is probably more about it than one that mentions it once, but not ten times more. BM25 scores a document $D$ for a query $Q$ as

$$\text{BM25}(D, Q) = \sum_{w \in Q} \text{IDF}(w)\cdot \frac{f(w, D)\,(k_1 + 1)}{f(w, D) + k_1\left(1 - b + b\,\dfrac{|D|}{\text{avgdl}}\right)},$$

where $f(w,D)$ is how many times $w$ appears in $D$, $|D|$ is the document length, and avgdl is the average length. Two knobs:

- $k_1$ (usually 1.2 to 2) controls **saturation**. As $f \to \infty$ the fraction approaches $k_1 + 1$, so the score from one word is capped.
- $b$ (usually 0.75) controls **length normalisation**. A long document mentions everything a few times by chance, so its counts are discounted.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 270" role="img" aria-label="BM25 term frequency saturation: the contribution of a word grows quickly for the first few occurrences and then levels off at k1 plus 1, while a raw count keeps growing. Longer documents get a smaller contribution for the same count" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="20" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="215" x2="80" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="80" y="234" text-anchor="middle" font-size="11" font-weight="400">0</text>
<line x1="200" y1="215" x2="200" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="200" y="234" text-anchor="middle" font-size="11" font-weight="400">5</text>
<line x1="320" y1="215" x2="320" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="320" y="234" text-anchor="middle" font-size="11" font-weight="400">10</text>
<line x1="440" y1="215" x2="440" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="440" y="234" text-anchor="middle" font-size="11" font-weight="400">15</text>
<line x1="560" y1="215" x2="560" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="560" y="234" text-anchor="middle" font-size="11" font-weight="400">20</text>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="215" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="219" text-anchor="end" font-size="11" font-weight="400">0</text>
<line x1="80" y1="176" x2="560" y2="176" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="176" x2="80" y2="176" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="180" text-anchor="end" font-size="11" font-weight="400">0.5</text>
<line x1="80" y1="137" x2="560" y2="137" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="137" x2="80" y2="137" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="141" text-anchor="end" font-size="11" font-weight="400">1</text>
<line x1="80" y1="98" x2="560" y2="98" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="98" x2="80" y2="98" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="102" text-anchor="end" font-size="11" font-weight="400">1.5</text>
<line x1="80" y1="59" x2="560" y2="59" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="59" x2="80" y2="59" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="63" text-anchor="end" font-size="11" font-weight="400">2</text>
<line x1="80" y1="20" x2="560" y2="20" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="20" x2="80" y2="20" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="24" text-anchor="end" font-size="11" font-weight="400">2.5</text>
<text x="320" y="253" text-anchor="middle" font-size="12" font-weight="400">times the word appears in the document</text>
<text x="32" y="117.5" text-anchor="middle" font-size="12" font-weight="400" transform="rotate(-90 32 117.5)">contribution to the score</text>
<path d="M80 215 L320 20" style="fill:none;stroke:var(--muted);stroke-width:2" stroke-dasharray="5 4"/>
<path d="M80 215 L84 193.9 L88.1 177.5 L92.1 164.2 L96.1 153.4 L100.2 144.3 L104.2 136.6 L108.2 130 L112.3 124.3 L116.3 119.3 L120.3 114.9 L124.4 110.9 L128.4 107.4 L132.4 104.2 L136.5 101.4 L140.5 98.7 L144.5 96.3 L148.6 94.2 L152.6 92.1 L156.6 90.3 L160.7 88.5 L164.7 86.9 L168.7 85.4 L172.8 84.1 L176.8 82.7 L180.8 81.5 L184.9 80.4 L188.9 79.3 L192.9 78.3 L197 77.3 L201 76.4 L205 75.5 L209.1 74.7 L213.1 73.9 L217.1 73.2 L221.2 72.5 L225.2 71.8 L229.2 71.2 L233.3 70.5 L237.3 70 L241.3 69.4 L245.4 68.9 L249.4 68.3 L253.4 67.8 L257.5 67.4 L261.5 66.9 L265.5 66.5 L269.6 66 L273.6 65.6 L277.6 65.2 L281.7 64.8 L285.7 64.5 L289.7 64.1 L293.8 63.8 L297.8 63.4 L301.8 63.1 L305.9 62.8 L309.9 62.5 L313.9 62.2 L318 61.9 L322 61.6 L326.1 61.4 L330.1 61.1 L334.1 60.9 L338.2 60.6 L342.2 60.4 L346.2 60.2 L350.3 59.9 L354.3 59.7 L358.3 59.5 L362.4 59.3 L366.4 59.1 L370.4 58.9 L374.5 58.7 L378.5 58.5 L382.5 58.3 L386.6 58.1 L390.6 58 L394.6 57.8 L398.7 57.6 L402.7 57.5 L406.7 57.3 L410.8 57.1 L414.8 57 L418.8 56.8 L422.9 56.7 L426.9 56.6 L430.9 56.4 L435 56.3 L439 56.1 L443 56 L447.1 55.9 L451.1 55.8 L455.1 55.6 L459.2 55.5 L463.2 55.4 L467.2 55.3 L471.3 55.2 L475.3 55.1 L479.3 54.9 L483.4 54.8 L487.4 54.7 L491.4 54.6 L495.5 54.5 L499.5 54.4 L503.5 54.3 L507.6 54.2 L511.6 54.1 L515.6 54 L519.7 53.9 L523.7 53.9 L527.7 53.8 L531.8 53.7 L535.8 53.6 L539.8 53.5 L543.9 53.4 L547.9 53.3 L551.9 53.3 L556 53.2 L560 53.1" style="fill:none;stroke:var(--blue);stroke-width:2.5"/>
<path d="M80 215 L84 205.9 L88.1 197.7 L92.1 190.3 L96.1 183.6 L100.2 177.5 L104.2 171.8 L108.2 166.7 L112.3 161.9 L116.3 157.5 L120.3 153.4 L124.4 149.6 L128.4 146 L132.4 142.7 L136.5 139.6 L140.5 136.6 L144.5 133.9 L148.6 131.3 L152.6 128.8 L156.6 126.5 L160.7 124.3 L164.7 122.2 L168.7 120.3 L172.8 118.4 L176.8 116.6 L180.8 114.9 L184.9 113.3 L188.9 111.7 L192.9 110.2 L197 108.8 L201 107.4 L205 106.1 L209.1 104.8 L213.1 103.6 L217.1 102.5 L221.2 101.4 L225.2 100.3 L229.2 99.2 L233.3 98.2 L237.3 97.3 L241.3 96.3 L245.4 95.4 L249.4 94.6 L253.4 93.7 L257.5 92.9 L261.5 92.1 L265.5 91.4 L269.6 90.6 L273.6 89.9 L277.6 89.2 L281.7 88.5 L285.7 87.9 L289.7 87.3 L293.8 86.6 L297.8 86 L301.8 85.4 L305.9 84.9 L309.9 84.3 L313.9 83.8 L318 83.3 L322 82.7 L326.1 82.2 L330.1 81.8 L334.1 81.3 L338.2 80.8 L342.2 80.4 L346.2 79.9 L350.3 79.5 L354.3 79.1 L358.3 78.7 L362.4 78.3 L366.4 77.9 L370.4 77.5 L374.5 77.1 L378.5 76.7 L382.5 76.4 L386.6 76 L390.6 75.7 L394.6 75.4 L398.7 75 L402.7 74.7 L406.7 74.4 L410.8 74.1 L414.8 73.8 L418.8 73.5 L422.9 73.2 L426.9 72.9 L430.9 72.6 L435 72.3 L439 72.1 L443 71.8 L447.1 71.5 L451.1 71.3 L455.1 71 L459.2 70.8 L463.2 70.5 L467.2 70.3 L471.3 70.1 L475.3 69.8 L479.3 69.6 L483.4 69.4 L487.4 69.2 L491.4 69 L495.5 68.7 L499.5 68.5 L503.5 68.3 L507.6 68.1 L511.6 67.9 L515.6 67.7 L519.7 67.5 L523.7 67.4 L527.7 67.2 L531.8 67 L535.8 66.8 L539.8 66.6 L543.9 66.5 L547.9 66.3 L551.9 66.1 L556 65.9 L560 65.8" style="fill:none;stroke:var(--green);stroke-width:2.5"/>
<path d="M80 43.4 L560 43.4" style="fill:none;stroke:var(--blue);stroke-width:1" stroke-dasharray="5 4"/>
<text x="339.2" y="35.6" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--blue)">BM25, average length (ceiling 2.2)</text>
<text x="368" y="122" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--green)">BM25, document 3x longer</text>
<text x="324.8" y="23.9" text-anchor="start" font-size="11" font-weight="400" style="fill:var(--muted)">raw count</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">The BM25 term-frequency curve with k1 = 1.2, b = 0.75. The tenth mention of a word adds almost nothing, and long documents are discounted.</figcaption>
</figure>

BM25 has no training, no GPU, and it's hard to beat on queries that contain specific terms: product codes, function names, error messages, people's names. That last point matters a lot for agents, which often search for exactly such strings.

Its weakness is obvious: it only matches words. "How do I get my money back?" shares no words with a page titled "Refund policy".

## Dense search: embeddings

The neural approach maps every text to a vector $\mathbf{e} = E(\text{text}) \in \mathbb{R}^d$ (typically $d$ between 384 and 3072), so that texts with similar *meaning* get similar vectors. Relevance is cosine similarity:

$$s(q, d) = \frac{E(q)\cdot E(d)}{\|E(q)\|\,\|E(d)\|}.$$

The encoder $E$ is trained with a **contrastive loss**. Take a query $q$, a document $d^+$ that answers it, and a batch of other documents $d^-_1, \dots, d^-_m$ that don't. Minimise

$$\mathcal{L} = -\ln \frac{e^{s(q, d^+)/\tau}}{e^{s(q, d^+)/\tau} + \sum_{j=1}^{m} e^{s(q, d^-_j)/\tau}},$$

which is just cross-entropy for "pick the right document out of $m+1$". The temperature $\tau$ controls how sharply it separates them. This is the InfoNCE loss, and it's behind essentially every modern embedding model.

The big practical advantage: document vectors are computed *once*, offline. At query time you embed the query and find the nearest vectors. With an approximate nearest-neighbour index (HNSW is the usual choice) that takes roughly logarithmic time even over a billion vectors.

The weaknesses are the mirror image of BM25's. Embeddings blur exact strings: "error E1043" and "error E1034" land in almost the same place. They also struggle with things the encoder never saw in training (your internal project codenames), and with negation ("hotels *without* a pool" lands near hotels with pools).

## A tiny experiment on this blog

I indexed the 45 posts I wrote before this series (probability, cryptography, LLMs, psychology), without their titles. Then I used each post's casual subtitle as a query, for example "Hot and cold are the same thing" or "Five stars from three people", and asked: does the search engine put the right post first?

For the dense retriever I used the poor student's version: **latent semantic analysis** (LSA), from 1990. Build the TF-IDF matrix (posts × words), take a truncated SVD, and keep the top 40 singular directions. Words that co-occur end up close together, so a query can match a post without sharing its exact words. It's much weaker than a modern neural encoder, but it's the same geometry, and it runs anywhere with numpy.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 250" role="img" aria-label="Recall at k on this blog&#x27;s 45 earlier posts, using each post&#x27;s casual subtitle as the query: BM25 finds the right post first 56% of the time, the dense retriever 51% and their fusion 60%" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="30" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="215" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="219" text-anchor="end" font-size="11" font-weight="400">0%</text>
<line x1="80" y1="168.8" x2="560" y2="168.8" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="168.8" x2="80" y2="168.8" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="172.8" text-anchor="end" font-size="11" font-weight="400">25%</text>
<line x1="80" y1="122.5" x2="560" y2="122.5" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="122.5" x2="80" y2="122.5" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="126.5" text-anchor="end" font-size="11" font-weight="400">50%</text>
<line x1="80" y1="76.2" x2="560" y2="76.2" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="76.2" x2="80" y2="76.2" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="80.2" text-anchor="end" font-size="11" font-weight="400">75%</text>
<line x1="80" y1="30" x2="560" y2="30" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="30" x2="80" y2="30" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="34" text-anchor="end" font-size="11" font-weight="400">100%</text>
<text x="320" y="253" text-anchor="middle" font-size="12" font-weight="400"></text>
<text x="32" y="122.5" text-anchor="middle" font-size="12" font-weight="400" transform="rotate(-90 32 122.5)">share of posts found in the top k</text>
<rect x="96.8" y="112.2" width="26.4" height="102.8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/>
<rect x="216.8" y="62.9" width="26.4" height="152.1" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/>
<rect x="336.8" y="54.7" width="26.4" height="160.3" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/>
<rect x="456.8" y="42.3" width="26.4" height="172.7" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/>
<rect x="126.8" y="120.4" width="26.4" height="94.6" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/>
<rect x="246.8" y="71.1" width="26.4" height="143.9" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/>
<rect x="366.8" y="58.8" width="26.4" height="156.2" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/>
<rect x="486.8" y="42.3" width="26.4" height="172.7" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/>
<rect x="156.8" y="104" width="26.4" height="111" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/>
<rect x="276.8" y="62.9" width="26.4" height="152.1" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/>
<rect x="396.8" y="58.8" width="26.4" height="156.2" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/>
<rect x="516.8" y="42.3" width="26.4" height="172.7" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/>
<text x="140" y="234" text-anchor="middle" font-size="12" font-weight="600">top 1</text>
<text x="260" y="234" text-anchor="middle" font-size="12" font-weight="600">top 3</text>
<text x="380" y="234" text-anchor="middle" font-size="12" font-weight="600">top 5</text>
<text x="500" y="234" text-anchor="middle" font-size="12" font-weight="600">top 10</text>
<line x1="92" y1="14" x2="114" y2="14" style="stroke:var(--blue);stroke-width:2.5"/>
<text x="120" y="18" text-anchor="start" font-size="11" font-weight="400">BM25 (MRR 0.69)</text>
<line x1="252" y1="14" x2="274" y2="14" style="stroke:var(--red);stroke-width:2.5"/>
<text x="280" y="18" text-anchor="start" font-size="11" font-weight="400">LSA dense (MRR 0.65)</text>
<line x1="412" y1="14" x2="434" y2="14" style="stroke:var(--green);stroke-width:2.5"/>
<text x="440" y="18" text-anchor="start" font-size="11" font-weight="400">RRF (MRR 0.72)</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Finding each of this blog's 45 earlier posts from its casual subtitle alone. Fusion helps most at the very top of the list.</figcaption>
</figure>

A few things I found interesting:

- BM25 found the right post first 56% of the time. Not bad for subtitles written to be cute rather than descriptive.
- LSA was slightly worse overall but won on different queries. "Keep score on yourself" (the scoring rules post) was ranked third by BM25 and first by LSA, because the post talks about "scoring" and "forecasts" rather than "keeping score".
- When the two disagreed about the top spot, fusing them got it right in 8 of 10 cases.

## Hybrid search: reciprocal rank fusion

How do you combine two retrievers? Adding the scores doesn't work, because BM25 scores are unbounded (a 12 might be great) and cosine similarities live in $[-1, 1]$. The fix from Cormack, Clarke and Büttcher (2009) is to throw away the scores and use only the ranks:

$$\text{RRF}(d) = \sum_{r \in \text{retrievers}} \frac{1}{k + \text{rank}_r(d)}, \qquad k = 60.$$

A document ranked first by one retriever and tenth by the other gets $1/61 + 1/70$. The constant $k$ damps the difference between rank 1 and rank 2, so a document both retrievers like beats one that only one retriever loves. It has no parameters to learn and works annoyingly well. In my test, fusion found the right post first 60% of the time and had the best mean reciprocal rank (0.72), though at "top 5" BM25 alone was slightly better. Small data, honest result.

## Reranking: spend compute where it matters

Both retrievers above are **bi-encoders**: query and document are processed separately and only meet in a dot product. That's what makes them fast, and also what limits them: the model never reads the query and document *together*.

A **cross-encoder** reranker takes the pair $(q, d)$ as one input and outputs a relevance score. It's much more accurate, and much more expensive: a full transformer pass per pair, nothing precomputed. So you use it only on the shortlist:

$$\underbrace{10^7 \text{ documents}}_{\text{BM25 + ANN, milliseconds}} \;\to\; \underbrace{50 \text{ candidates}}_{\text{cross-encoder, 50 passes}} \;\to\; \underbrace{5 \text{ passages}}_{\text{into the context}}.$$

This cascade (cheap and broad, then expensive and precise) is the same shape as the speculative decoding trick from my LLM series: let the cheap thing propose and the expensive thing check.

## Measuring retrieval

The two numbers I report most:

- **Recall@k**: the fraction of queries whose relevant document appears in the top $k$. For RAG this is what matters most, because the LLM will read all $k$; it just needs the answer to be among them.
- **MRR** (mean reciprocal rank): the average of $1/\text{rank}$ of the first relevant result. Rank 1 gives 1, rank 2 gives 0.5, rank 10 gives 0.1.

When there are several relevant documents with different degrees of relevance, people use **nDCG**:

$$\text{DCG@}k = \sum_{i=1}^{k} \frac{2^{\text{rel}_i} - 1}{\log_2(i + 1)}, \qquad \text{nDCG@}k = \frac{\text{DCG@}k}{\text{DCG@}k \text{ of the ideal ranking}}.$$

The logarithm is a model of attention going down the list: position 1 counts fully, position 3 counts half.

## Chunking, and what a chunk forgets

Documents are usually split into chunks of a few hundred tokens before indexing. Small chunks give precise matches but lose context; large chunks keep context but dilute the embedding (one vector has to summarise many ideas, and we're back to post 2's attention problem in a different form).

The worst failure is the orphaned chunk. "Revenue grew 3% over the previous quarter" is useless if the chunk doesn't say which company or which quarter. Anthropic's **contextual retrieval** idea (September 2024) is simple: before indexing, have an LLM write one or two sentences situating each chunk in its document, and prepend them. They reported 49% fewer retrieval failures from combining contextual embeddings with contextual BM25, and 67% fewer once a reranker was added.

## Agentic RAG: let the model search

Everything so far is a single shot: one query in, $k$ passages out, answer. That breaks on questions like

> *Which university did the author of the paper that introduced BM25 study at?*

The query doesn't contain the author's name, so no retriever can find the second document until the first one has been read. If a single-shot retriever finds the first document with probability $r_1$ and the second (from the original query alone) with a small $r_2$, it succeeds with roughly $r_1 r_2$. An agent that searches, reads, and searches again with what it learned succeeds with roughly $r_1 r_2'$, where $r_2'$ is the recall of a query that *does* contain the name, close to 1. For multi-hop questions that's the difference between "almost never" and "usually".

In agentic RAG, retrieval is just a tool. The model decides *whether* to search, *what* to search for, whether the results are good enough, and when to stop. A few milestones:

- **Self-RAG** (Asai et al., 2023) trained a model to emit special tokens deciding when to retrieve and whether a passage was relevant.
- **Corrective RAG** (Yan et al., 2024) added a grader that triggers a web search when the retrieved passages look poor.
- **Search-R1** (Jin et al., 2025) used RL with verifiable rewards, the GRPO recipe from my LLM series, to teach models to interleave reasoning and search calls, with the reward being only whether the final answer was right.
- The "deep research" products of 2025, which run dozens of searches over many minutes.

A surprising lesson came from coding agents. Several teams tried vector databases over codebases and went back to plain `grep`, `find` and reading files. The agent can do multi-hop search itself (find the function, then find its callers, then read the test), and exact-match tools are precisely what code needs. Agentic search with dumb tools beat clever single-shot retrieval. I wouldn't generalise that to every domain, but it shows how much the "agentic" part changes the trade-offs.

## What I take from this

**BM25 is still a strong baseline.** It costs nothing and wins on exact strings, which agents search for all the time.

**Dense and lexical fail differently, so combine them.** Reciprocal rank fusion needs no tuning, because ranks are comparable when scores aren't.

**Cascade your compute.** Cheap retrieval for recall, an expensive reranker for precision, and only a handful of passages into the context.

**Multi-hop needs a loop.** When the next query depends on what you just read, retrieval becomes a tool in the agent's loop rather than a step before it.

Next post: tools in general. How does a model "call" a function at all, and what is MCP actually standardising?

<p class="code-note"><span class="code-tag">Code</span> The BM25 implementation, the LSA retriever, rank fusion and the recall numbers are in <a href="https://github.com/tqdpham96/blog/blob/main/code/a03_bm25_dense_rrf.py"><code>a03_bm25_dense_rrf.py</code></a>. Run it from the code folder; it reads the posts in this repo, so the numbers can shift a little as the blog grows.</p>

**References**

1. Robertson, S., & Zaragoza, H. (2009). The probabilistic relevance framework: BM25 and beyond. *Foundations and Trends in Information Retrieval*, 3(4), 333-389.
2. Robertson, S. E., & Spärck Jones, K. (1976). Relevance weighting of search terms. *Journal of the American Society for Information Science*, 27(3), 129-146.
3. Deerwester, S., Dumais, S. T., Furnas, G. W., Landauer, T. K., & Harshman, R. (1990). Indexing by latent semantic analysis. *JASIS*, 41(6), 391-407.
4. Karpukhin, V., Oguz, B., Min, S., et al. (2020). Dense passage retrieval for open-domain question answering. *EMNLP*.
5. Lewis, P., Perez, E., Piktus, A., et al. (2020). Retrieval-augmented generation for knowledge-intensive NLP tasks. *NeurIPS*.
6. Cormack, G. V., Clarke, C. L. A., & Büttcher, S. (2009). Reciprocal rank fusion outperforms Condorcet and individual rank learning methods. *SIGIR*.
7. Khattab, O., & Zaharia, M. (2020). ColBERT: Efficient and effective passage search via contextualized late interaction over BERT. *SIGIR*.
8. Anthropic (2024). Introducing contextual retrieval. *Anthropic blog*, September 19.
9. Asai, A., Wu, Z., Wang, Y., Sil, A., & Hajishirzi, H. (2023). Self-RAG: Learning to retrieve, generate, and critique through self-reflection. *arXiv:2310.11511*.
10. Yan, S.-Q., Gu, J.-C., Zhu, Y., & Ling, Z.-H. (2024). Corrective retrieval augmented generation. *arXiv:2401.15884*.
11. Jin, B., Zeng, H., Yue, Z., et al. (2025). Search-R1: Training LLMs to reason and leverage search engines with reinforcement learning. *arXiv:2503.09516*.
12. Malkov, Y. A., & Yashunin, D. A. (2018). Efficient and robust approximate nearest neighbor search using hierarchical navigable small world graphs. *IEEE TPAMI*.
