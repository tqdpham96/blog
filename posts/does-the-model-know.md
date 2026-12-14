[category]: <> (LLMs)
[date]: <> (2026/09/15)
[title]: <> (Calibration, Semantic Entropy and Hallucination (Does the model know that it doesn't know?))
[pandoc]: <> (--mathjax)

Ask a language model for the citation of a paper that doesn't exist and you'll often get one anyway: plausible authors, a plausible journal, a plausible year. Lawyers have been sanctioned for filing briefs with invented case law. In my own work, the failure that scares me isn't a model that's wrong. It's a model that's wrong *in the same confident voice* it uses when it's right.

This is what people call **hallucination**, and I want to look at it the way I'd look at any forecasting system: as a calibration problem. Does the model's confidence mean anything? Can we tell, from the outside, when it's guessing? And why would training produce a guesser in the first place? Last month I wrote about proper scoring rules and keeping score on yourself; this post is that idea applied to LLMs.

## Calibration: does 80% mean 80%?

A forecaster is **calibrated** if, among all the times it says "80%", it's right about 80% of the time. For a model producing answers with probabilities, the standard summary is the expected calibration error,

$$\mathrm{ECE} = \sum_{b} \frac{|B_b|}{n}\, \big|\mathrm{acc}(B_b) - \mathrm{conf}(B_b)\big|$$

where the predictions are grouped into confidence bins $B_b$. Interestingly, pretrained language models are often quite well calibrated on multiple-choice questions: Saurav Kadavath and colleagues at Anthropic showed in 2022 that big models "mostly know what they know", in the sense that their token probabilities track their accuracy. The GPT-4 technical report showed the same, and also showed that calibration got noticeably *worse* after RLHF. Preference training rewards sounding helpful and confident, and that's not the same thing as being calibrated.

For free-form answers there's a deeper problem: there's no single probability to read off. The model's probability of the exact string "Canberra" is diluted across "It's Canberra.", "Canberra, ACT" and every other way of saying it.

## Semantic entropy: uncertainty over meanings

In 2024, Sebastian Farquhar, Jannik Kossen, Lorenz Kuhn and Yarin Gal published a neat fix in Nature. Sample several answers to the same question. Group them by **meaning**, using another model to check bidirectional entailment (does A imply B and B imply A?). Then compute entropy over the meaning clusters $c$ instead of over strings:

$$\mathrm{SE}(x) = -\sum_{c} p(c \mid x) \log p(c \mid x), \qquad p(c \mid x) \approx \frac{\#\{\text{samples in } c\}}{N}$$

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 250" role="img" aria-label="Semantic entropy: ten sampled answers are grouped by meaning. When the model knows, many different wordings fall into one cluster, so semantic entropy is low even if string entropy is high. When it does not know, answers split across several meanings" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<text x="150" y="20" text-anchor="middle" font-size="12" font-weight="600" style="fill:var(--green)">model knows (Q: capital of Australia?)</text>
<rect x="40" y="35" width="220" height="110" rx="8" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/>
<text x="150" y="58" text-anchor="middle" font-size="11" font-weight="400">"Canberra."</text><text x="150" y="77" text-anchor="middle" font-size="11" font-weight="400">"It's Canberra."</text><text x="150" y="96" text-anchor="middle" font-size="11" font-weight="400">"Canberra, ACT"</text><text x="150" y="115" text-anchor="middle" font-size="11" font-weight="400">"The capital is Canberra"</text><text x="150" y="134" text-anchor="middle" font-size="11" font-weight="400">"Canberra"</text>
<text x="150" y="170" text-anchor="middle" font-size="12" font-weight="600">5 wordings, 1 meaning</text>
<text x="150" y="190" text-anchor="middle" font-size="12" font-weight="600" style="fill:var(--green)">semantic entropy: 0</text>
<text x="450" y="20" text-anchor="middle" font-size="12" font-weight="600" style="fill:var(--red)">model is guessing</text>
<rect x="300" y="45" width="90" height="36" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="345" y="68" text-anchor="middle" font-size="11" font-weight="400">"1987"</text><rect x="400" y="45" width="90" height="36" rx="8" style="fill:var(--yellow-soft);stroke:var(--yellow);stroke-width:1.5"/><text x="445" y="68" text-anchor="middle" font-size="11" font-weight="400">"1989"</text><rect x="500" y="45" width="90" height="36" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="545" y="68" text-anchor="middle" font-size="11" font-weight="400">"in 1991"</text><rect x="300" y="95" width="90" height="36" rx="8" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/><text x="345" y="118" text-anchor="middle" font-size="11" font-weight="400">"1987."</text><rect x="500" y="95" width="90" height="36" rx="8" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/><text x="545" y="118" text-anchor="middle" font-size="11" font-weight="400">"1991"</text>
<text x="450" y="170" text-anchor="middle" font-size="12" font-weight="600">5 wordings, 3 meanings</text>
<text x="450" y="190" text-anchor="middle" font-size="12" font-weight="600" style="fill:var(--red)">semantic entropy: high</text>
<text x="300" y="232" text-anchor="middle" font-size="12" font-weight="400" style="fill:var(--muted)">cluster by bidirectional entailment, then take the entropy over clusters</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Uncertainty about words is not uncertainty about facts. Farquhar and colleagues measure entropy over meanings instead.</figcaption>
</figure>

If the model knows the answer, its samples may be worded five different ways but they all mean the same thing: high entropy over strings, zero entropy over meanings. If it's guessing, the samples disagree about the *fact*. Semantic entropy flags exactly the second case. They called the resulting errors "confabulations" and showed semantic entropy detected them much better than naive methods across several datasets and models.

I simulated the idea. Three thousand questions; on each the model has some true probability of knowing the answer, and a random tendency to rephrase things (between one and six phrasings), unrelated to whether it's right. Ten samples per question, and the answer we'd give is the most common meaning.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 310" role="img" aria-label="Left: ROC curves for detecting wrong answers; semantic entropy has area 0.78 and naive string entropy 0.66. Right: expected score of the best action against confidence; with binary grading answering always pays, while with a penalty of 3 per wrong answer it only pays above 75 percent confidence" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="60" y1="220" x2="270" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="60" y1="220" x2="60" y2="225" style="stroke:var(--muted);stroke-width:1.5"/><text x="60" y="239" text-anchor="middle" font-size="11" font-weight="400">0</text>
<line x1="165" y1="220" x2="165" y2="225" style="stroke:var(--muted);stroke-width:1.5"/><text x="165" y="239" text-anchor="middle" font-size="11" font-weight="400">0.5</text>
<line x1="270" y1="220" x2="270" y2="225" style="stroke:var(--muted);stroke-width:1.5"/><text x="270" y="239" text-anchor="middle" font-size="11" font-weight="400">1</text>
<text x="165" y="257" text-anchor="middle" font-size="12" font-weight="400">false alarms</text>
<line x1="60" y1="20" x2="60" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="55" y1="220" x2="60" y2="220" style="stroke:var(--muted);stroke-width:1.5"/><text x="52" y="224" text-anchor="end" font-size="11" font-weight="400">0</text>
<line x1="55" y1="120" x2="60" y2="120" style="stroke:var(--muted);stroke-width:1.5"/><text x="52" y="124" text-anchor="end" font-size="11" font-weight="400">0.5</text>
<line x1="55" y1="20" x2="60" y2="20" style="stroke:var(--muted);stroke-width:1.5"/><text x="52" y="24" text-anchor="end" font-size="11" font-weight="400">1</text>
<text x="0" y="0" transform="translate(16 120) rotate(-90)" text-anchor="middle" font-size="12">errors caught</text>
<line x1="60" y1="220" x2="270" y2="20" style="stroke:var(--muted);stroke-width:1" stroke-dasharray="4 4"/>
<path d="M60 220L70.9 198.8L86.9 162.8L90.7 152.2L103.9 128L121.3 113.4L125.3 111.2L141.7 95.4L147.8 91.8L153 87.2L159.3 79.4L170.7 73.2L174.7 69L180.3 66.6L187.3 63.4L189.6 61L196.1 58L203.2 52L207.8 48.6L212.7 43.6L220 40.2L226.1 35.8L233.3 32.4L234.1 30.2L237.5 28.2L240.8 26.6L247.5 23L251.5 21.4L257 20.6L270 20" style="fill:none;stroke:var(--red);stroke-width:2.5"/>
<path d="M60 220L60 220L60.6 216.4L63.2 211.6L65.7 204.4L65.7 204.2L66.7 198.6L68.6 196.4L68.6 195L70.9 191L74.3 185.8L78.1 161.2L82.9 152.6L87.5 139.8L91.7 130.8L93.4 130.8L103.1 108L109.4 98.8L118.6 81.8L124.9 77.8L128.3 70.8L130.6 64.8L136.9 60.4L141.3 58.2L156.8 42.8L166.7 39.6L170.7 33.6L189.4 29L208.1 23.2L270 20" style="fill:none;stroke:var(--green);stroke-width:2.5"/>
<text x="266" y="190" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--green)">semantic: 0.78</text>
<text x="266" y="208" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--red)">naive: 0.66</text>
<line x1="360" y1="220" x2="570" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="360" y1="220" x2="360" y2="225" style="stroke:var(--muted);stroke-width:1.5"/><text x="360" y="239" text-anchor="middle" font-size="11" font-weight="400">0</text>
<line x1="465" y1="220" x2="465" y2="225" style="stroke:var(--muted);stroke-width:1.5"/><text x="465" y="239" text-anchor="middle" font-size="11" font-weight="400">50%</text>
<line x1="517.5" y1="220" x2="517.5" y2="225" style="stroke:var(--muted);stroke-width:1.5"/><text x="517.5" y="239" text-anchor="middle" font-size="11" font-weight="400">75%</text>
<line x1="570" y1="220" x2="570" y2="225" style="stroke:var(--muted);stroke-width:1.5"/><text x="570" y="239" text-anchor="middle" font-size="11" font-weight="400">100%</text>
<text x="465" y="257" text-anchor="middle" font-size="12" font-weight="400">model confidence p</text>
<line x1="360" y1="20" x2="360" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="355" y1="210.5" x2="360" y2="210.5" style="stroke:var(--muted);stroke-width:1.5"/><text x="352" y="214.5" text-anchor="end" font-size="11" font-weight="400">0</text>
<line x1="355" y1="115.2" x2="360" y2="115.2" style="stroke:var(--muted);stroke-width:1.5"/><text x="352" y="119.2" text-anchor="end" font-size="11" font-weight="400">0.5</text>
<line x1="355" y1="20" x2="360" y2="20" style="stroke:var(--muted);stroke-width:1.5"/><text x="352" y="24" text-anchor="end" font-size="11" font-weight="400">1</text>
<text x="0" y="0" transform="translate(316 120) rotate(-90)" text-anchor="middle" font-size="12">expected score</text>
<path d="M360 210.5L361.1 209.5L362.1 208.6L363.2 207.6L364.2 206.7L365.3 205.7L366.3 204.8L367.4 203.8L368.4 202.9L369.5 201.9L370.5 201L371.6 200L372.6 199L373.7 198.1L374.7 197.1L375.8 196.2L376.8 195.2L377.9 194.3L378.9 193.3L380 192.4L381 191.4L382.1 190.5L383.1 189.5L384.2 188.6L385.2 187.6L386.3 186.7L387.3 185.7L388.4 184.8L389.4 183.8L390.5 182.9L391.5 181.9L392.6 181L393.6 180L394.7 179L395.7 178.1L396.8 177.1L397.8 176.2L398.9 175.2L399.9 174.3L401 173.3L402 172.4L403.1 171.4L404.1 170.5L405.2 169.5L406.2 168.6L407.3 167.6L408.3 166.7L409.4 165.7L410.4 164.8L411.5 163.8L412.5 162.9L413.6 161.9L414.6 161L415.7 160L416.7 159L417.8 158.1L418.8 157.1L419.9 156.2L420.9 155.2L422 154.3L423 153.3L424.1 152.4L425.1 151.4L426.2 150.5L427.2 149.5L428.3 148.6L429.3 147.6L430.4 146.7L431.4 145.7L432.5 144.8L433.5 143.8L434.6 142.9L435.6 141.9L436.7 141L437.7 140L438.8 139L439.8 138.1L440.9 137.1L441.9 136.2L443 135.2L444 134.3L445.1 133.3L446.1 132.4L447.2 131.4L448.2 130.5L449.3 129.5L450.3 128.6L451.4 127.6L452.4 126.7L453.5 125.7L454.5 124.8L455.6 123.8L456.6 122.9L457.7 121.9L458.7 121L459.8 120L460.8 119L461.9 118.1L462.9 117.1L464 116.2L465 115.2L466.1 114.3L467.1 113.3L468.2 112.4L469.2 111.4L470.3 110.5L471.3 109.5L472.4 108.6L473.4 107.6L474.5 106.7L475.5 105.7L476.6 104.8L477.6 103.8L478.7 102.9L479.7 101.9L480.8 101L481.8 100L482.9 99L483.9 98.1L485 97.1L486 96.2L487.1 95.2L488.1 94.3L489.2 93.3L490.2 92.4L491.3 91.4L492.3 90.5L493.4 89.5L494.4 88.6L495.5 87.6L496.5 86.7L497.6 85.7L498.6 84.8L499.7 83.8L500.7 82.9L501.8 81.9L502.8 81L503.9 80L504.9 79L506 78.1L507 77.1L508.1 76.2L509.1 75.2L510.2 74.3L511.2 73.3L512.3 72.4L513.3 71.4L514.4 70.5L515.4 69.5L516.5 68.6L517.5 67.6L518.6 66.7L519.6 65.7L520.7 64.8L521.7 63.8L522.8 62.9L523.8 61.9L524.9 61L525.9 60L527 59L528 58.1L529.1 57.1L530.1 56.2L531.2 55.2L532.2 54.3L533.3 53.3L534.3 52.4L535.4 51.4L536.4 50.5L537.5 49.5L538.5 48.6L539.6 47.6L540.6 46.7L541.7 45.7L542.7 44.8L543.8 43.8L544.8 42.9L545.9 41.9L546.9 41L548 40L549 39L550.1 38.1L551.1 37.1L552.2 36.2L553.2 35.2L554.3 34.3L555.3 33.3L556.4 32.4L557.4 31.4L558.5 30.5L559.5 29.5L560.6 28.6L561.6 27.6L562.7 26.7L563.7 25.7L564.8 24.8L565.8 23.8L566.9 22.9L567.9 21.9L569 21L570 20" style="fill:none;stroke:var(--red);stroke-width:2.5"/>
<path d="M360 210.5L361.1 210.5L362.1 210.5L363.2 210.5L364.2 210.5L365.3 210.5L366.3 210.5L367.4 210.5L368.4 210.5L369.5 210.5L370.5 210.5L371.6 210.5L372.6 210.5L373.7 210.5L374.7 210.5L375.8 210.5L376.8 210.5L377.9 210.5L378.9 210.5L380 210.5L381 210.5L382.1 210.5L383.1 210.5L384.2 210.5L385.2 210.5L386.3 210.5L387.3 210.5L388.4 210.5L389.4 210.5L390.5 210.5L391.5 210.5L392.6 210.5L393.6 210.5L394.7 210.5L395.7 210.5L396.8 210.5L397.8 210.5L398.9 210.5L399.9 210.5L401 210.5L402 210.5L403.1 210.5L404.1 210.5L405.2 210.5L406.2 210.5L407.3 210.5L408.3 210.5L409.4 210.5L410.4 210.5L411.5 210.5L412.5 210.5L413.6 210.5L414.6 210.5L415.7 210.5L416.7 210.5L417.8 210.5L418.8 210.5L419.9 210.5L420.9 210.5L422 210.5L423 210.5L424.1 210.5L425.1 210.5L426.2 210.5L427.2 210.5L428.3 210.5L429.3 210.5L430.4 210.5L431.4 210.5L432.5 210.5L433.5 210.5L434.6 210.5L435.6 210.5L436.7 210.5L437.7 210.5L438.8 210.5L439.8 210.5L440.9 210.5L441.9 210.5L443 210.5L444 210.5L445.1 210.5L446.1 210.5L447.2 210.5L448.2 210.5L449.3 210.5L450.3 210.5L451.4 210.5L452.4 210.5L453.5 210.5L454.5 210.5L455.6 210.5L456.6 210.5L457.7 210.5L458.7 210.5L459.8 210.5L460.8 210.5L461.9 210.5L462.9 210.5L464 210.5L465 210.5L466.1 210.5L467.1 210.5L468.2 210.5L469.2 210.5L470.3 210.5L471.3 210.5L472.4 210.5L473.4 210.5L474.5 210.5L475.5 210.5L476.6 210.5L477.6 210.5L478.7 210.5L479.7 210.5L480.8 210.5L481.8 210.5L482.9 210.5L483.9 210.5L485 210.5L486 210.5L487.1 210.5L488.1 210.5L489.2 210.5L490.2 210.5L491.3 210.5L492.3 210.5L493.4 210.5L494.4 210.5L495.5 210.5L496.5 210.5L497.6 210.5L498.6 210.5L499.7 210.5L500.7 210.5L501.8 210.5L502.8 210.5L503.9 210.5L504.9 210.5L506 210.5L507 210.5L508.1 210.5L509.1 210.5L510.2 210.5L511.2 210.5L512.3 210.5L513.3 210.5L514.4 210.5L515.4 210.5L516.5 210.5L517.5 210.5L518.6 206.7L519.6 202.9L520.7 199L521.7 195.2L522.8 191.4L523.8 187.6L524.9 183.8L525.9 180L527 176.2L528 172.4L529.1 168.6L530.1 164.8L531.2 161L532.2 157.1L533.3 153.3L534.3 149.5L535.4 145.7L536.4 141.9L537.5 138.1L538.5 134.3L539.6 130.5L540.6 126.7L541.7 122.9L542.7 119L543.8 115.2L544.8 111.4L545.9 107.6L546.9 103.8L548 100L549 96.2L550.1 92.4L551.1 88.6L552.2 84.8L553.2 81L554.3 77.1L555.3 73.3L556.4 69.5L557.4 65.7L558.5 61.9L559.5 58.1L560.6 54.3L561.6 50.5L562.7 46.7L563.7 42.9L564.8 39L565.8 35.2L566.9 31.4L567.9 27.6L569 23.8L570 20" style="fill:none;stroke:var(--blue);stroke-width:2.5"/>
<text x="375" y="36" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--red)">binary grading: always answer</text>
<text x="535" y="134.3" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--blue)">penalty 3: abstain</text>
<text x="535" y="153.3" text-anchor="end" font-size="12" font-weight="600" style="fill:var(--blue)">below 75%</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Spotting errors (left) and the incentive to guess (right). Clustering answers by meaning gives a much better error signal; grading that punishes wrong answers makes "I don't know" rational. <a class="fig-code" href="https://github.com/tqdpham96/blog/blob/main/code/l14_semantic_entropy.py">See the code</a></figcaption>
</figure>

Always answering, the model is wrong 29% of the time. Naive entropy over distinct strings detects those errors with an AUROC of 0.66: better than chance, but polluted by the style variation. Semantic entropy gets 0.78. Same samples, much better signal, just by asking "do these answers *mean* different things?"

It's not free: you need several samples per question, plus an entailment check. That's why follow-up work trained cheap probes on the model's hidden states to predict semantic entropy from a single forward pass, which seems to work surprisingly well. The model's internals already carry much of the information.

## Turning uncertainty into abstention

An uncertainty score is only useful if you act on it. The natural action: **abstain** (say "I'm not sure") when uncertainty is high. Choose the threshold on a calibration set to hit a target accuracy. In my toy:

- To be right 90% of the time when answering, answer only when semantic entropy is at most 0.80. On held-out questions that answers 41% of them, at 93% accuracy.
- For 95%, the threshold drops to 0.50: answer 26% of questions, at 97% accuracy.

That's a stark trade-off, and it's the honest one. **Conformal prediction** formalizes this kind of threshold-picking with finite-sample guarantees: if the calibration questions and the new ones are exchangeable, choosing the threshold as the right quantile of calibration scores guarantees the error rate on new questions with high probability, without any assumptions about the model. Christopher Mohri and Tatsunori Hashimoto applied this in 2024 to remove unsupported claims from long answers until a target factuality level is guaranteed.

## Why models guess: they were graded like students

Here's the part that I think is the most important, and it's an argument OpenAI researchers (Adam Kalai and colleagues) made a year ago in "Why Language Models Hallucinate". Think about how models are evaluated. Most benchmarks score answers as right (1 point) or wrong (0 points). "I don't know" also scores 0. Under that rule, what's the best strategy for a question you're 10% sure about?

Guess. Always. The expected score of guessing is 0.1; the expected score of abstaining is 0. A model optimized for benchmark accuracy should never say "I don't know", just like a student on a multiple-choice exam with no penalty for wrong answers.

Now change the rule: right is +1, wrong is $-\frac{t}{1-t}$, abstain is 0. Answering has expected score $p - (1 - p)\frac{t}{1-t}$, which is positive exactly when $p > t$. So the penalty sets a confidence threshold:

- no penalty: answer whenever $p > 0$, i.e. always;
- penalty 1: answer when $p > 50\%$;
- penalty 3: answer when $p > 75\%$;
- penalty 9: answer when $p > 90\%$.

That's the right-hand panel above. Their point was that hallucination isn't a mysterious bug. It's partly a rational response to how we grade, and fixing it means changing the leaderboards, not just the models. Some benchmarks already do this (OpenAI's SimpleQA reports "not attempted" separately), but most of the evaluations that drive the field don't. If you read my post on proper scoring rules, this is exactly the point: binary accuracy is not a proper scoring rule for confidence, so it doesn't reward honesty about uncertainty.

## What I take from this

**Confidence has to be earned and measured.** A model's tone tells you nothing. Calibration is a property you have to measure on data, per domain, and re-measure after every round of fine-tuning, because preference training can quietly break it.

**Measure uncertainty about the right thing.** Uncertainty about wording is noise; uncertainty about meaning is signal. Most of the gain in my toy came from that one change of perspective.

**Incentives create hallucination.** If the scoring rule never rewards "I don't know", don't be surprised when you never hear it. That's true of language models, analysts and forecasting teams alike. In my own team, the most valuable habit we built was making "I'm not confident in this number" a respectable answer.

<p class="code-note"><span class="code-tag">Code</span> The toy experiments and numbers in this post can be reproduced with <a href="https://github.com/tqdpham96/blog/blob/main/code/l14_semantic_entropy.py"><code>l14_semantic_entropy.py</code></a> in this blog's GitHub repo. They are small simulations meant to show the mechanism, not to imitate a real model.</p>

**References**

1. Farquhar, S., Kossen, J., Kuhn, L., and Gal, Y. (2024). Detecting hallucinations in large language models using semantic entropy. *Nature*, 630, 625-630.
2. Kadavath, S., Conerly, T., Askell, A., et al. (2022). Language models (mostly) know what they know. *arXiv:2207.05221*.
3. OpenAI (2023). GPT-4 technical report. *arXiv:2303.08774*.
4. Kalai, A. T., Nachum, O., Vempala, S. S., and Zhang, E. (2025). Why language models hallucinate. *arXiv:2509.04664*.
5. Angelopoulos, A. N., and Bates, S. (2023). Conformal prediction: A gentle introduction. *Foundations and Trends in Machine Learning*, 16(4), 494-591.
6. Mohri, C., and Hashimoto, T. (2024). Language models with conformal factuality guarantees. *ICML 2024*.
7. Kossen, J., Han, J., Razzak, M., et al. (2024). Semantic entropy probes: Robust and cheap hallucination detection in LLMs. *arXiv:2406.15927*.
8. Guo, C., Pleiss, G., Sun, Y., and Weinberger, K. Q. (2017). On calibration of modern neural networks. *ICML 2017*.
