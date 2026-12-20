[category]: <> (Math)
[date]: <> (2026/05/20)
[title]: <> (The Kalman Filter (Guessing where things are from noisy clues))
[pandoc]: <> (--mathjax)

In 1960, engineers at NASA's Ames Research Center had a problem. The Apollo spacecraft would have to navigate to the Moon and back using a small onboard computer, a few noisy sensors and occasional radio fixes from Earth. Each measurement on its own was too imprecise. Stanley Schmidt's group took a paper Rudolf Kálmán had just published, turned it into something that could run on the flight computer, and it guided Apollo to the Moon.

Today the **Kalman filter** is running in your phone (blending GPS, accelerometer and gyroscope so the blue dot doesn't jump around), in every aircraft and drone autopilot, in self-driving cars tracking pedestrians, in weather forecasting (in a giant form called data assimilation), in economics, and in robot vacuum cleaners. It answers one question very well: **given a model of how something moves, and noisy measurements of where it is, what's the best estimate of where it is now, and how sure should I be?**

The previous posts were deterministic. This one is about reasoning under uncertainty, and it ties together several earlier ideas: linear algebra, least squares, Gaussian probability and ODE time-stepping.

## The core idea: combining two uncertain guesses

Suppose your model predicts the object is at 7 m, give or take 2.5 m (standard deviation). A sensor says 12 m, give or take 1.8 m. Both are Gaussian. What should you believe?

The answer, from Bayes' rule with two Gaussians, is another Gaussian:

$$\hat x = x_{\text{pred}} + K\,(z - x_{\text{pred}}), \qquad K = \frac{\sigma_{\text{pred}}^2}{\sigma_{\text{pred}}^2 + \sigma_z^2}, \qquad \sigma^2 = (1-K)\,\sigma^2_{\text{pred}}.$$

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 260" role="img" aria-label="Three bell curves: a wide blue prediction centred at 7, a narrower green measurement centred at 12, and a taller, narrower red combined estimate between them, closer to the measurement" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="60" y1="220" x2="560" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="60" y1="20" x2="60" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="60" y1="220" x2="60" y2="225" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="60" y="239" text-anchor="middle" font-size="11" font-weight="400">0</text>
<line x1="185" y1="220" x2="185" y2="225" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="185" y="239" text-anchor="middle" font-size="11" font-weight="400">5</text>
<line x1="310" y1="220" x2="310" y2="225" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="310" y="239" text-anchor="middle" font-size="11" font-weight="400">10</text>
<line x1="435" y1="220" x2="435" y2="225" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="435" y="239" text-anchor="middle" font-size="11" font-weight="400">15</text>
<line x1="560" y1="220" x2="560" y2="225" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="560" y="239" text-anchor="middle" font-size="11" font-weight="400">20</text>
<text x="310" y="258" text-anchor="middle" font-size="12" font-weight="400">position (m)</text>
<text x="12" y="120" text-anchor="middle" font-size="12" font-weight="400" transform="rotate(-90 12 120)"></text>
<path d="M60 218 L61.3 217.9 L62.5 217.8 L63.8 217.7 L65 217.5 L66.3 217.4 L67.5 217.2 L68.8 217.1 L70 216.9 L71.3 216.8 L72.5 216.6 L73.8 216.4 L75 216.2 L76.3 216 L77.5 215.8 L78.8 215.6 L80.1 215.4 L81.3 215.2 L82.6 214.9 L83.8 214.7 L85.1 214.4 L86.3 214.1 L87.6 213.8 L88.8 213.5 L90.1 213.2 L91.3 212.9 L92.6 212.6 L93.8 212.2 L95.1 211.9 L96.3 211.5 L97.6 211.1 L98.8 210.7 L100.1 210.3 L101.4 209.9 L102.6 209.4 L103.9 209 L105.1 208.5 L106.4 208 L107.6 207.5 L108.9 207 L110.1 206.4 L111.4 205.9 L112.6 205.3 L113.9 204.7 L115.1 204.1 L116.4 203.5 L117.6 202.9 L118.9 202.2 L120.2 201.6 L121.4 200.9 L122.7 200.2 L123.9 199.4 L125.2 198.7 L126.4 197.9 L127.7 197.2 L128.9 196.4 L130.2 195.6 L131.4 194.7 L132.7 193.9 L133.9 193 L135.2 192.1 L136.4 191.2 L137.7 190.3 L138.9 189.4 L140.2 188.4 L141.5 187.5 L142.7 186.5 L144 185.5 L145.2 184.5 L146.5 183.4 L147.7 182.4 L149 181.3 L150.2 180.2 L151.5 179.2 L152.7 178.1 L154 176.9 L155.2 175.8 L156.5 174.7 L157.7 173.5 L159 172.4 L160.3 171.2 L161.5 170 L162.8 168.9 L164 167.7 L165.3 166.5 L166.5 165.3 L167.8 164.1 L169 162.9 L170.3 161.7 L171.5 160.4 L172.8 159.2 L174 158 L175.3 156.8 L176.5 155.6 L177.8 154.4 L179 153.2 L180.3 152 L181.6 150.8 L182.8 149.6 L184.1 148.5 L185.3 147.3 L186.6 146.1 L187.8 145 L189.1 143.9 L190.3 142.7 L191.6 141.6 L192.8 140.6 L194.1 139.5 L195.3 138.5 L196.6 137.4 L197.8 136.4 L199.1 135.4 L200.4 134.5 L201.6 133.5 L202.9 132.6 L204.1 131.7 L205.4 130.9 L206.6 130 L207.9 129.2 L209.1 128.5 L210.4 127.7 L211.6 127 L212.9 126.3 L214.1 125.7 L215.4 125.1 L216.6 124.5 L217.9 123.9 L219.1 123.4 L220.4 122.9 L221.7 122.5 L222.9 122.1 L224.2 121.8 L225.4 121.4 L226.7 121.1 L227.9 120.9 L229.2 120.7 L230.4 120.5 L231.7 120.4 L232.9 120.3 L234.2 120.3 L235.4 120.3 L236.7 120.3 L237.9 120.4 L239.2 120.5 L240.5 120.6 L241.7 120.8 L243 121.1 L244.2 121.3 L245.5 121.7 L246.7 122 L248 122.4 L249.2 122.8 L250.5 123.3 L251.7 123.8 L253 124.3 L254.2 124.9 L255.5 125.5 L256.7 126.1 L258 126.8 L259.2 127.5 L260.5 128.2 L261.8 129 L263 129.8 L264.3 130.6 L265.5 131.5 L266.8 132.3 L268 133.3 L269.3 134.2 L270.5 135.1 L271.8 136.1 L273 137.1 L274.3 138.1 L275.5 139.2 L276.8 140.2 L278 141.3 L279.3 142.4 L280.6 143.5 L281.8 144.7 L283.1 145.8 L284.3 146.9 L285.6 148.1 L286.8 149.3 L288.1 150.5 L289.3 151.6 L290.6 152.8 L291.8 154 L293.1 155.2 L294.3 156.4 L295.6 157.7 L296.8 158.9 L298.1 160.1 L299.3 161.3 L300.6 162.5 L301.9 163.7 L303.1 164.9 L304.4 166.1 L305.6 167.3 L306.9 168.5 L308.1 169.7 L309.4 170.9 L310.6 172 L311.9 173.2 L313.1 174.3 L314.4 175.5 L315.6 176.6 L316.9 177.7 L318.1 178.8 L319.4 179.9 L320.7 181 L321.9 182.1 L323.2 183.1 L324.4 184.2 L325.7 185.2 L326.9 186.2 L328.2 187.2 L329.4 188.1 L330.7 189.1 L331.9 190 L333.2 191 L334.4 191.9 L335.7 192.8 L336.9 193.6 L338.2 194.5 L339.4 195.3 L340.7 196.1 L342 196.9 L343.2 197.7 L344.5 198.5 L345.7 199.2 L347 200 L348.2 200.7 L349.5 201.4 L350.7 202 L352 202.7 L353.2 203.3 L354.5 204 L355.7 204.6 L357 205.2 L358.2 205.7 L359.5 206.3 L360.8 206.8 L362 207.3 L363.3 207.9 L364.5 208.3 L365.8 208.8 L367 209.3 L368.3 209.7 L369.5 210.2 L370.8 210.6 L372 211 L373.3 211.4 L374.5 211.7 L375.8 212.1 L377 212.5 L378.3 212.8 L379.5 213.1 L380.8 213.4 L382.1 213.7 L383.3 214 L384.6 214.3 L385.8 214.6 L387.1 214.8 L388.3 215.1 L389.6 215.3 L390.8 215.5 L392.1 215.8 L393.3 216 L394.6 216.2 L395.8 216.4 L397.1 216.5 L398.3 216.7 L399.6 216.9 L400.9 217.1 L402.1 217.2 L403.4 217.4 L404.6 217.5 L405.9 217.6 L407.1 217.8 L408.4 217.9 L409.6 218 L410.9 218.1 L412.1 218.2 L413.4 218.3 L414.6 218.4 L415.9 218.5 L417.1 218.6 L418.4 218.7 L419.6 218.7 L420.9 218.8 L422.2 218.9 L423.4 218.9 L424.7 219 L425.9 219.1 L427.2 219.1 L428.4 219.2 L429.7 219.2 L430.9 219.3 L432.2 219.3 L433.4 219.4 L434.7 219.4 L435.9 219.4 L437.2 219.5 L438.4 219.5 L439.7 219.5 L441 219.6 L442.2 219.6 L443.5 219.6 L444.7 219.6 L446 219.7 L447.2 219.7 L448.5 219.7 L449.7 219.7 L451 219.7 L452.2 219.8 L453.5 219.8 L454.7 219.8 L456 219.8 L457.2 219.8 L458.5 219.8 L459.7 219.8 L461 219.9 L462.3 219.9 L463.5 219.9 L464.8 219.9 L466 219.9 L467.3 219.9 L468.5 219.9 L469.8 219.9 L471 219.9 L472.3 219.9 L473.5 219.9 L474.8 219.9 L476 219.9 L477.3 219.9 L478.5 219.9 L479.8 220 L481.1 220 L482.3 220 L483.6 220 L484.8 220 L486.1 220 L487.3 220 L488.6 220 L489.8 220 L491.1 220 L492.3 220 L493.6 220 L494.8 220 L496.1 220 L497.3 220 L498.6 220 L499.8 220 L501.1 220 L502.4 220 L503.6 220 L504.9 220 L506.1 220 L507.4 220 L508.6 220 L509.9 220 L511.1 220 L512.4 220 L513.6 220 L514.9 220 L516.1 220 L517.4 220 L518.6 220 L519.9 220 L521.2 220 L522.4 220 L523.7 220 L524.9 220 L526.2 220 L527.4 220 L528.7 220 L529.9 220 L531.2 220 L532.4 220 L533.7 220 L534.9 220 L536.2 220 L537.4 220 L538.7 220 L539.9 220 L541.2 220 L542.5 220 L543.7 220 L545 220 L546.2 220 L547.5 220 L548.7 220 L550 220 L551.2 220 L552.5 220 L553.7 220 L555 220 L556.2 220 L557.5 220 L558.7 220 L560 220" style="fill:none;stroke:var(--blue);stroke-width:2.5"/>
<path d="M60 220 L61.3 220 L62.5 220 L63.8 220 L65 220 L66.3 220 L67.5 220 L68.8 220 L70 220 L71.3 220 L72.5 220 L73.8 220 L75 220 L76.3 220 L77.5 220 L78.8 220 L80.1 220 L81.3 220 L82.6 220 L83.8 220 L85.1 220 L86.3 220 L87.6 220 L88.8 220 L90.1 220 L91.3 220 L92.6 220 L93.8 220 L95.1 220 L96.3 220 L97.6 220 L98.8 220 L100.1 220 L101.4 220 L102.6 220 L103.9 220 L105.1 220 L106.4 220 L107.6 220 L108.9 220 L110.1 220 L111.4 220 L112.6 220 L113.9 220 L115.1 220 L116.4 220 L117.6 220 L118.9 220 L120.2 220 L121.4 220 L122.7 220 L123.9 220 L125.2 220 L126.4 220 L127.7 220 L128.9 220 L130.2 220 L131.4 220 L132.7 220 L133.9 220 L135.2 220 L136.4 220 L137.7 220 L138.9 220 L140.2 220 L141.5 220 L142.7 220 L144 220 L145.2 220 L146.5 220 L147.7 220 L149 220 L150.2 220 L151.5 220 L152.7 220 L154 220 L155.2 220 L156.5 220 L157.7 220 L159 220 L160.3 220 L161.5 220 L162.8 220 L164 220 L165.3 220 L166.5 220 L167.8 220 L169 220 L170.3 220 L171.5 220 L172.8 220 L174 220 L175.3 220 L176.5 220 L177.8 220 L179 220 L180.3 220 L181.6 219.9 L182.8 219.9 L184.1 219.9 L185.3 219.9 L186.6 219.9 L187.8 219.9 L189.1 219.9 L190.3 219.9 L191.6 219.9 L192.8 219.9 L194.1 219.8 L195.3 219.8 L196.6 219.8 L197.8 219.8 L199.1 219.8 L200.4 219.7 L201.6 219.7 L202.9 219.7 L204.1 219.7 L205.4 219.6 L206.6 219.6 L207.9 219.5 L209.1 219.5 L210.4 219.4 L211.6 219.4 L212.9 219.3 L214.1 219.3 L215.4 219.2 L216.6 219.1 L217.9 219.1 L219.1 219 L220.4 218.9 L221.7 218.8 L222.9 218.7 L224.2 218.5 L225.4 218.4 L226.7 218.3 L227.9 218.1 L229.2 218 L230.4 217.8 L231.7 217.6 L232.9 217.4 L234.2 217.2 L235.4 217 L236.7 216.8 L237.9 216.5 L239.2 216.2 L240.5 215.9 L241.7 215.6 L243 215.3 L244.2 214.9 L245.5 214.6 L246.7 214.2 L248 213.8 L249.2 213.3 L250.5 212.8 L251.7 212.3 L253 211.8 L254.2 211.3 L255.5 210.7 L256.7 210 L258 209.4 L259.2 208.7 L260.5 208 L261.8 207.2 L263 206.4 L264.3 205.6 L265.5 204.7 L266.8 203.8 L268 202.8 L269.3 201.9 L270.5 200.8 L271.8 199.7 L273 198.6 L274.3 197.4 L275.5 196.2 L276.8 194.9 L278 193.6 L279.3 192.3 L280.6 190.8 L281.8 189.4 L283.1 187.9 L284.3 186.3 L285.6 184.7 L286.8 183.1 L288.1 181.4 L289.3 179.6 L290.6 177.9 L291.8 176 L293.1 174.2 L294.3 172.2 L295.6 170.3 L296.8 168.3 L298.1 166.2 L299.3 164.1 L300.6 162 L301.9 159.9 L303.1 157.7 L304.4 155.5 L305.6 153.3 L306.9 151 L308.1 148.7 L309.4 146.4 L310.6 144.1 L311.9 141.8 L313.1 139.5 L314.4 137.1 L315.6 134.8 L316.9 132.5 L318.1 130.1 L319.4 127.8 L320.7 125.5 L321.9 123.2 L323.2 120.9 L324.4 118.7 L325.7 116.5 L326.9 114.3 L328.2 112.1 L329.4 110 L330.7 108 L331.9 106 L333.2 104 L334.4 102.1 L335.7 100.3 L336.9 98.5 L338.2 96.8 L339.4 95.2 L340.7 93.6 L342 92.2 L343.2 90.8 L344.5 89.5 L345.7 88.3 L347 87.2 L348.2 86.1 L349.5 85.2 L350.7 84.4 L352 83.7 L353.2 83 L354.5 82.5 L355.7 82.1 L357 81.8 L358.2 81.6 L359.5 81.5 L360.8 81.5 L362 81.6 L363.3 81.8 L364.5 82.2 L365.8 82.6 L367 83.2 L368.3 83.8 L369.5 84.5 L370.8 85.4 L372 86.3 L373.3 87.4 L374.5 88.5 L375.8 89.7 L377 91.1 L378.3 92.5 L379.5 94 L380.8 95.5 L382.1 97.2 L383.3 98.9 L384.6 100.6 L385.8 102.5 L387.1 104.4 L388.3 106.4 L389.6 108.4 L390.8 110.4 L392.1 112.6 L393.3 114.7 L394.6 116.9 L395.8 119.1 L397.1 121.4 L398.3 123.7 L399.6 125.9 L400.9 128.3 L402.1 130.6 L403.4 132.9 L404.6 135.3 L405.9 137.6 L407.1 139.9 L408.4 142.3 L409.6 144.6 L410.9 146.9 L412.1 149.2 L413.4 151.5 L414.6 153.7 L415.9 155.9 L417.1 158.1 L418.4 160.3 L419.6 162.5 L420.9 164.6 L422.2 166.6 L423.4 168.7 L424.7 170.7 L425.9 172.6 L427.2 174.5 L428.4 176.4 L429.7 178.2 L430.9 180 L432.2 181.7 L433.4 183.4 L434.7 185.1 L435.9 186.6 L437.2 188.2 L438.4 189.7 L439.7 191.1 L441 192.5 L442.2 193.9 L443.5 195.2 L444.7 196.4 L446 197.7 L447.2 198.8 L448.5 199.9 L449.7 201 L451 202.1 L452.2 203 L453.5 204 L454.7 204.9 L456 205.8 L457.2 206.6 L458.5 207.4 L459.7 208.1 L461 208.8 L462.3 209.5 L463.5 210.2 L464.8 210.8 L466 211.4 L467.3 211.9 L468.5 212.4 L469.8 212.9 L471 213.4 L472.3 213.8 L473.5 214.3 L474.8 214.6 L476 215 L477.3 215.4 L478.5 215.7 L479.8 216 L481.1 216.3 L482.3 216.6 L483.6 216.8 L484.8 217 L486.1 217.3 L487.3 217.5 L488.6 217.7 L489.8 217.8 L491.1 218 L492.3 218.2 L493.6 218.3 L494.8 218.4 L496.1 218.6 L497.3 218.7 L498.6 218.8 L499.8 218.9 L501.1 219 L502.4 219.1 L503.6 219.1 L504.9 219.2 L506.1 219.3 L507.4 219.4 L508.6 219.4 L509.9 219.5 L511.1 219.5 L512.4 219.6 L513.6 219.6 L514.9 219.6 L516.1 219.7 L517.4 219.7 L518.6 219.7 L519.9 219.7 L521.2 219.8 L522.4 219.8 L523.7 219.8 L524.9 219.8 L526.2 219.8 L527.4 219.9 L528.7 219.9 L529.9 219.9 L531.2 219.9 L532.4 219.9 L533.7 219.9 L534.9 219.9 L536.2 219.9 L537.4 219.9 L538.7 219.9 L539.9 220 L541.2 220 L542.5 220 L543.7 220 L545 220 L546.2 220 L547.5 220 L548.7 220 L550 220 L551.2 220 L552.5 220 L553.7 220 L555 220 L556.2 220 L557.5 220 L558.7 220 L560 220" style="fill:none;stroke:var(--green);stroke-width:2.5"/>
<path d="M60 220 L61.3 220 L62.5 220 L63.8 220 L65 220 L66.3 220 L67.5 220 L68.8 220 L70 220 L71.3 220 L72.5 220 L73.8 220 L75 220 L76.3 220 L77.5 220 L78.8 220 L80.1 220 L81.3 220 L82.6 220 L83.8 220 L85.1 220 L86.3 220 L87.6 220 L88.8 220 L90.1 220 L91.3 220 L92.6 220 L93.8 220 L95.1 220 L96.3 220 L97.6 220 L98.8 220 L100.1 220 L101.4 220 L102.6 220 L103.9 220 L105.1 220 L106.4 220 L107.6 220 L108.9 220 L110.1 220 L111.4 220 L112.6 220 L113.9 220 L115.1 220 L116.4 220 L117.6 220 L118.9 220 L120.2 220 L121.4 220 L122.7 220 L123.9 220 L125.2 220 L126.4 220 L127.7 220 L128.9 220 L130.2 220 L131.4 220 L132.7 220 L133.9 220 L135.2 220 L136.4 220 L137.7 220 L138.9 220 L140.2 220 L141.5 220 L142.7 220 L144 220 L145.2 220 L146.5 220 L147.7 220 L149 220 L150.2 220 L151.5 220 L152.7 220 L154 220 L155.2 220 L156.5 220 L157.7 220 L159 220 L160.3 220 L161.5 220 L162.8 220 L164 220 L165.3 220 L166.5 220 L167.8 220 L169 220 L170.3 219.9 L171.5 219.9 L172.8 219.9 L174 219.9 L175.3 219.9 L176.5 219.9 L177.8 219.9 L179 219.9 L180.3 219.9 L181.6 219.8 L182.8 219.8 L184.1 219.8 L185.3 219.8 L186.6 219.7 L187.8 219.7 L189.1 219.6 L190.3 219.6 L191.6 219.5 L192.8 219.5 L194.1 219.4 L195.3 219.4 L196.6 219.3 L197.8 219.2 L199.1 219.1 L200.4 219 L201.6 218.9 L202.9 218.7 L204.1 218.6 L205.4 218.4 L206.6 218.3 L207.9 218.1 L209.1 217.9 L210.4 217.7 L211.6 217.4 L212.9 217.1 L214.1 216.8 L215.4 216.5 L216.6 216.2 L217.9 215.8 L219.1 215.4 L220.4 215 L221.7 214.5 L222.9 214 L224.2 213.4 L225.4 212.8 L226.7 212.2 L227.9 211.5 L229.2 210.7 L230.4 209.9 L231.7 209.1 L232.9 208.2 L234.2 207.2 L235.4 206.2 L236.7 205.1 L237.9 203.9 L239.2 202.7 L240.5 201.4 L241.7 200 L243 198.5 L244.2 197 L245.5 195.4 L246.7 193.7 L248 191.9 L249.2 190 L250.5 188 L251.7 186 L253 183.8 L254.2 181.6 L255.5 179.3 L256.7 176.9 L258 174.4 L259.2 171.8 L260.5 169.1 L261.8 166.4 L263 163.5 L264.3 160.6 L265.5 157.6 L266.8 154.5 L268 151.4 L269.3 148.2 L270.5 144.9 L271.8 141.6 L273 138.2 L274.3 134.8 L275.5 131.3 L276.8 127.8 L278 124.3 L279.3 120.7 L280.6 117.2 L281.8 113.6 L283.1 110.1 L284.3 106.6 L285.6 103.1 L286.8 99.6 L288.1 96.2 L289.3 92.8 L290.6 89.5 L291.8 86.2 L293.1 83.1 L294.3 80 L295.6 77 L296.8 74.1 L298.1 71.4 L299.3 68.8 L300.6 66.3 L301.9 64 L303.1 61.8 L304.4 59.7 L305.6 57.9 L306.9 56.2 L308.1 54.6 L309.4 53.3 L310.6 52.2 L311.9 51.2 L313.1 50.4 L314.4 49.9 L315.6 49.5 L316.9 49.3 L318.1 49.4 L319.4 49.6 L320.7 50 L321.9 50.6 L323.2 51.5 L324.4 52.5 L325.7 53.7 L326.9 55.1 L328.2 56.7 L329.4 58.4 L330.7 60.3 L331.9 62.4 L333.2 64.7 L334.4 67.1 L335.7 69.6 L336.9 72.2 L338.2 75 L339.4 77.9 L340.7 80.9 L342 84 L343.2 87.2 L344.5 90.5 L345.7 93.8 L347 97.2 L348.2 100.7 L349.5 104.1 L350.7 107.7 L352 111.2 L353.2 114.7 L354.5 118.3 L355.7 121.8 L357 125.4 L358.2 128.9 L359.5 132.4 L360.8 135.8 L362 139.2 L363.3 142.6 L364.5 145.9 L365.8 149.2 L367 152.4 L368.3 155.5 L369.5 158.5 L370.8 161.5 L372 164.4 L373.3 167.2 L374.5 170 L375.8 172.6 L377 175.2 L378.3 177.6 L379.5 180 L380.8 182.3 L382.1 184.5 L383.3 186.6 L384.6 188.7 L385.8 190.6 L387.1 192.4 L388.3 194.2 L389.6 195.9 L390.8 197.5 L392.1 199 L393.3 200.4 L394.6 201.8 L395.8 203.1 L397.1 204.3 L398.3 205.4 L399.6 206.5 L400.9 207.5 L402.1 208.5 L403.4 209.4 L404.6 210.2 L405.9 211 L407.1 211.7 L408.4 212.4 L409.6 213 L410.9 213.6 L412.1 214.1 L413.4 214.6 L414.6 215.1 L415.9 215.5 L417.1 215.9 L418.4 216.3 L419.6 216.6 L420.9 216.9 L422.2 217.2 L423.4 217.5 L424.7 217.7 L425.9 217.9 L427.2 218.1 L428.4 218.3 L429.7 218.5 L430.9 218.6 L432.2 218.8 L433.4 218.9 L434.7 219 L435.9 219.1 L437.2 219.2 L438.4 219.3 L439.7 219.4 L441 219.4 L442.2 219.5 L443.5 219.6 L444.7 219.6 L446 219.7 L447.2 219.7 L448.5 219.7 L449.7 219.8 L451 219.8 L452.2 219.8 L453.5 219.8 L454.7 219.9 L456 219.9 L457.2 219.9 L458.5 219.9 L459.7 219.9 L461 219.9 L462.3 219.9 L463.5 219.9 L464.8 220 L466 220 L467.3 220 L468.5 220 L469.8 220 L471 220 L472.3 220 L473.5 220 L474.8 220 L476 220 L477.3 220 L478.5 220 L479.8 220 L481.1 220 L482.3 220 L483.6 220 L484.8 220 L486.1 220 L487.3 220 L488.6 220 L489.8 220 L491.1 220 L492.3 220 L493.6 220 L494.8 220 L496.1 220 L497.3 220 L498.6 220 L499.8 220 L501.1 220 L502.4 220 L503.6 220 L504.9 220 L506.1 220 L507.4 220 L508.6 220 L509.9 220 L511.1 220 L512.4 220 L513.6 220 L514.9 220 L516.1 220 L517.4 220 L518.6 220 L519.9 220 L521.2 220 L522.4 220 L523.7 220 L524.9 220 L526.2 220 L527.4 220 L528.7 220 L529.9 220 L531.2 220 L532.4 220 L533.7 220 L534.9 220 L536.2 220 L537.4 220 L538.7 220 L539.9 220 L541.2 220 L542.5 220 L543.7 220 L545 220 L546.2 220 L547.5 220 L548.7 220 L550 220 L551.2 220 L552.5 220 L553.7 220 L555 220 L556.2 220 L557.5 220 L558.7 220 L560 220" style="fill:none;stroke:var(--red);stroke-width:3"/>
<text x="72.5" y="112.8" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--blue)">prediction: 7 m, sd 2.5</text>
<text x="395" y="100.2" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--green)">measurement: 12 m, sd 1.8</text>
<text x="332.3" y="46.2" text-anchor="start" font-size="12" font-weight="600" style="fill:var(--red)">combined: 10.3 m, sd 1.5</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Combining two uncertain guesses. The result sits between them, nearer the more certain one, and is more certain than either.</figcaption>
</figure>

$K$, the **Kalman gain**, is a number between 0 and 1 saying how much to trust the measurement. If the sensor is perfect ($\sigma_z = 0$), $K=1$ and you just believe it. If it's useless, $K = 0$ and you keep your prediction. Here $K = 0.66$: the combined estimate is 10.3 m, closer to the more precise sensor, with standard deviation 1.5 m, *smaller than either input*. Two imperfect clues beat one.

Equivalently, in precisions (one over variance), $1/\sigma^2 = 1/\sigma^2_{\text{pred}} + 1/\sigma_z^2$: information adds. That's the whole filter in one dimension. The rest is bookkeeping for vectors and time.

## The model: state, motion, measurement

Describe the system by a **state vector** $\mathbf{x}_k$ at time step $k$. For tracking a car in 2D: position and velocity, $\mathbf{x} = (p_x, p_y, v_x, v_y)$. Two equations:

$$\mathbf{x}_{k} = F\,\mathbf{x}_{k-1} + \mathbf{w}_k, \qquad \mathbf{w}_k\sim\mathcal{N}(0, Q) \qquad\text{(how it moves)}$$

$$\mathbf{z}_k = H\,\mathbf{x}_k + \mathbf{v}_k, \qquad \mathbf{v}_k \sim\mathcal{N}(0, R) \qquad\text{(what we measure)}$$

For constant velocity with time step $\Delta t$, $F$ says "position += velocity × $\Delta t$". $Q$, the **process noise**, admits the model is imperfect: the car accelerates, brakes and turns, which the model doesn't know about. $H$ picks out the position, because GPS measures position, not velocity. $R$ is the GPS noise.

Notice that velocity is never measured. The filter will infer it anyway, from how positions change, and use it to predict.

## The algorithm: predict, then update

The filter keeps a Gaussian belief about the state: a mean $\hat{\mathbf x}$ and a covariance matrix $P$. Each time step has two halves.

**Predict.** Push the belief through the motion model:

$$\hat{\mathbf x}^- = F\hat{\mathbf x}, \qquad P^- = F P F^\top + Q.$$

The mean moves; the uncertainty is carried along (stretched by $F$) and grows by $Q$. Without measurements, you get less and less sure.

**Update.** A measurement arrives. Compare it to what you expected:

$$\begin{aligned}
\mathbf{y} &= \mathbf z - H\hat{\mathbf x}^- && \text{(innovation: the surprise)}\\
S &= HP^-H^\top + R && \text{(how big the surprise should be)}\\
K &= P^- H^\top S^{-1} && \text{(Kalman gain)}\\
\hat{\mathbf x} &= \hat{\mathbf x}^- + K\mathbf{y}, \qquad P = (I - KH)P^-.
\end{aligned}$$

This is exactly the 1D formula, with matrices. The gain $K$ is "uncertainty in prediction" divided by "uncertainty in prediction plus measurement", and it also spreads the surprise into the unmeasured parts of the state: if the car is further east than predicted, the filter nudges its eastward *velocity* estimate up too, through the correlations in $P$.

That's it: a handful of matrix multiplications per step, with memory of only the current mean and covariance. That's why it could run on a 1960s flight computer.

## Why it's optimal

For a linear model with Gaussian noise, the Kalman filter's estimate is exactly the conditional mean $\mathbb{E}[\mathbf x_k\mid \mathbf z_1,\dots,\mathbf z_k]$: the best possible estimate in the mean-squared sense, using all past measurements, computed recursively. Even without the Gaussian assumption, it's the best *linear* estimator. And you can read it as the recursive solution of a weighted least-squares problem, which connects it straight back to the optimization post. The covariance $P$ isn't a heuristic either: if the model is right, it *is* the actual uncertainty of the estimate.

## Tracking through noise and outages

I simulated an object moving at around 6 m/s with random accelerations, a GPS fix every second with 8 m noise in each direction, and a 20-second GPS outage in the middle:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 340" role="img" aria-label="A curving true path of a moving object, a scatter of noisy GPS points around it with a gap, and a dashed Kalman estimate that follows the path closely, drifting during the gap where growing circles show its uncertainty" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="60" y1="300" x2="560" y2="300" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="60" y1="20" x2="60" y2="300" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="64.9" y1="300" x2="64.9" y2="305" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="64.9" y="319" text-anchor="middle" font-size="11" font-weight="400">0</text>
<line x1="184.7" y1="300" x2="184.7" y2="305" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="184.7" y="319" text-anchor="middle" font-size="11" font-weight="400">200</text>
<line x1="304.5" y1="300" x2="304.5" y2="305" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="304.5" y="319" text-anchor="middle" font-size="11" font-weight="400">400</text>
<line x1="424.2" y1="300" x2="424.2" y2="305" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="424.2" y="319" text-anchor="middle" font-size="11" font-weight="400">600</text>
<line x1="544" y1="300" x2="544" y2="305" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="544" y="319" text-anchor="middle" font-size="11" font-weight="400">800</text>
<line x1="60" y1="297.4" x2="560" y2="297.4" style="stroke:var(--divider);stroke-width:1"/>
<line x1="55" y1="297.4" x2="60" y2="297.4" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="52" y="301.4" text-anchor="end" font-size="11" font-weight="400">-0</text>
<line x1="60" y1="265.4" x2="560" y2="265.4" style="stroke:var(--divider);stroke-width:1"/>
<line x1="55" y1="265.4" x2="60" y2="265.4" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="52" y="269.4" text-anchor="end" font-size="11" font-weight="400">100</text>
<line x1="60" y1="233.3" x2="560" y2="233.3" style="stroke:var(--divider);stroke-width:1"/>
<line x1="55" y1="233.3" x2="60" y2="233.3" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="52" y="237.3" text-anchor="end" font-size="11" font-weight="400">200</text>
<line x1="60" y1="201.2" x2="560" y2="201.2" style="stroke:var(--divider);stroke-width:1"/>
<line x1="55" y1="201.2" x2="60" y2="201.2" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="52" y="205.2" text-anchor="end" font-size="11" font-weight="400">300</text>
<line x1="60" y1="169.1" x2="560" y2="169.1" style="stroke:var(--divider);stroke-width:1"/>
<line x1="55" y1="169.1" x2="60" y2="169.1" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="52" y="173.1" text-anchor="end" font-size="11" font-weight="400">400</text>
<line x1="60" y1="137.1" x2="560" y2="137.1" style="stroke:var(--divider);stroke-width:1"/>
<line x1="55" y1="137.1" x2="60" y2="137.1" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="52" y="141.1" text-anchor="end" font-size="11" font-weight="400">500</text>
<line x1="60" y1="105" x2="560" y2="105" style="stroke:var(--divider);stroke-width:1"/>
<line x1="55" y1="105" x2="60" y2="105" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="52" y="109" text-anchor="end" font-size="11" font-weight="400">600</text>
<line x1="60" y1="72.9" x2="560" y2="72.9" style="stroke:var(--divider);stroke-width:1"/>
<line x1="55" y1="72.9" x2="60" y2="72.9" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="52" y="76.9" text-anchor="end" font-size="11" font-weight="400">700</text>
<line x1="60" y1="40.8" x2="560" y2="40.8" style="stroke:var(--divider);stroke-width:1"/>
<line x1="55" y1="40.8" x2="60" y2="40.8" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="52" y="44.8" text-anchor="end" font-size="11" font-weight="400">800</text>
<text x="310" y="338" text-anchor="middle" font-size="12" font-weight="400">east (m)</text>
<text x="12" y="160" text-anchor="middle" font-size="12" font-weight="400" transform="rotate(-90 12 160)">north (m)</text>
<circle cx="66" cy="295.9" r="2" style="fill:var(--muted)"/>
<circle cx="69.3" cy="296" r="2" style="fill:var(--muted)"/>
<circle cx="73.3" cy="296.2" r="2" style="fill:var(--muted)"/>
<circle cx="76.2" cy="293.8" r="2" style="fill:var(--muted)"/>
<circle cx="80.8" cy="293.3" r="2" style="fill:var(--muted)"/>
<circle cx="87.6" cy="292.1" r="2" style="fill:var(--muted)"/>
<circle cx="84" cy="288.4" r="2" style="fill:var(--muted)"/>
<circle cx="100.5" cy="286.4" r="2" style="fill:var(--muted)"/>
<circle cx="97.2" cy="288.9" r="2" style="fill:var(--muted)"/>
<circle cx="95.4" cy="291.3" r="2" style="fill:var(--muted)"/>
<circle cx="106.3" cy="289.3" r="2" style="fill:var(--muted)"/>
<circle cx="108.8" cy="285.9" r="2" style="fill:var(--muted)"/>
<circle cx="109.3" cy="284.2" r="2" style="fill:var(--muted)"/>
<circle cx="114.8" cy="288.4" r="2" style="fill:var(--muted)"/>
<circle cx="117" cy="280" r="2" style="fill:var(--muted)"/>
<circle cx="125.6" cy="280.4" r="2" style="fill:var(--muted)"/>
<circle cx="130.7" cy="279.2" r="2" style="fill:var(--muted)"/>
<circle cx="128.7" cy="278.9" r="2" style="fill:var(--muted)"/>
<circle cx="135.3" cy="278.7" r="2" style="fill:var(--muted)"/>
<circle cx="143.2" cy="275" r="2" style="fill:var(--muted)"/>
<circle cx="142.1" cy="278.8" r="2" style="fill:var(--muted)"/>
<circle cx="141.3" cy="274.8" r="2" style="fill:var(--muted)"/>
<circle cx="156.5" cy="271.2" r="2" style="fill:var(--muted)"/>
<circle cx="154.8" cy="271.7" r="2" style="fill:var(--muted)"/>
<circle cx="152.3" cy="268.4" r="2" style="fill:var(--muted)"/>
<circle cx="159.2" cy="273.5" r="2" style="fill:var(--muted)"/>
<circle cx="164.8" cy="268.9" r="2" style="fill:var(--muted)"/>
<circle cx="165.8" cy="270.5" r="2" style="fill:var(--muted)"/>
<circle cx="173" cy="264.2" r="2" style="fill:var(--muted)"/>
<circle cx="162.7" cy="264.2" r="2" style="fill:var(--muted)"/>
<circle cx="173.3" cy="260.8" r="2" style="fill:var(--muted)"/>
<circle cx="169.4" cy="264" r="2" style="fill:var(--muted)"/>
<circle cx="176" cy="260.5" r="2" style="fill:var(--muted)"/>
<circle cx="177.9" cy="255.6" r="2" style="fill:var(--muted)"/>
<circle cx="186.8" cy="252.3" r="2" style="fill:var(--muted)"/>
<circle cx="191.7" cy="252.7" r="2" style="fill:var(--muted)"/>
<circle cx="195.9" cy="257.5" r="2" style="fill:var(--muted)"/>
<circle cx="204.6" cy="251" r="2" style="fill:var(--muted)"/>
<circle cx="209" cy="244.7" r="2" style="fill:var(--muted)"/>
<circle cx="191.6" cy="250.1" r="2" style="fill:var(--muted)"/>
<circle cx="218.2" cy="245" r="2" style="fill:var(--muted)"/>
<circle cx="214.1" cy="243.9" r="2" style="fill:var(--muted)"/>
<circle cx="213.4" cy="241.6" r="2" style="fill:var(--muted)"/>
<circle cx="214.9" cy="241.1" r="2" style="fill:var(--muted)"/>
<circle cx="216.6" cy="240.4" r="2" style="fill:var(--muted)"/>
<circle cx="222.3" cy="236.2" r="2" style="fill:var(--muted)"/>
<circle cx="233" cy="235" r="2" style="fill:var(--muted)"/>
<circle cx="229.6" cy="234.6" r="2" style="fill:var(--muted)"/>
<circle cx="241.5" cy="228" r="2" style="fill:var(--muted)"/>
<circle cx="236.1" cy="225.7" r="2" style="fill:var(--muted)"/>
<circle cx="247" cy="225.8" r="2" style="fill:var(--muted)"/>
<circle cx="248.2" cy="224.7" r="2" style="fill:var(--muted)"/>
<circle cx="249.5" cy="222.2" r="2" style="fill:var(--muted)"/>
<circle cx="251.9" cy="218.6" r="2" style="fill:var(--muted)"/>
<circle cx="261.4" cy="218.1" r="2" style="fill:var(--muted)"/>
<circle cx="266.8" cy="216.2" r="2" style="fill:var(--muted)"/>
<circle cx="264.1" cy="212.8" r="2" style="fill:var(--muted)"/>
<circle cx="272.4" cy="211.6" r="2" style="fill:var(--muted)"/>
<circle cx="275.9" cy="211.9" r="2" style="fill:var(--muted)"/>
<circle cx="286.6" cy="205.2" r="2" style="fill:var(--muted)"/>
<circle cx="283.4" cy="208.2" r="2" style="fill:var(--muted)"/>
<circle cx="293.8" cy="204.7" r="2" style="fill:var(--muted)"/>
<circle cx="301.3" cy="199.7" r="2" style="fill:var(--muted)"/>
<circle cx="297.4" cy="199" r="2" style="fill:var(--muted)"/>
<circle cx="301.5" cy="196.1" r="2" style="fill:var(--muted)"/>
<circle cx="313.7" cy="194.6" r="2" style="fill:var(--muted)"/>
<circle cx="314.4" cy="191.2" r="2" style="fill:var(--muted)"/>
<circle cx="315.8" cy="187.6" r="2" style="fill:var(--muted)"/>
<circle cx="324.4" cy="195.8" r="2" style="fill:var(--muted)"/>
<circle cx="335.6" cy="186.3" r="2" style="fill:var(--muted)"/>
<circle cx="425.7" cy="128.3" r="2" style="fill:var(--muted)"/>
<circle cx="430.2" cy="123" r="2" style="fill:var(--muted)"/>
<circle cx="429.3" cy="123.2" r="2" style="fill:var(--muted)"/>
<circle cx="436.1" cy="111" r="2" style="fill:var(--muted)"/>
<circle cx="445.2" cy="112.7" r="2" style="fill:var(--muted)"/>
<circle cx="441.1" cy="104.8" r="2" style="fill:var(--muted)"/>
<circle cx="456" cy="107.8" r="2" style="fill:var(--muted)"/>
<circle cx="450.2" cy="100.1" r="2" style="fill:var(--muted)"/>
<circle cx="459.2" cy="100.9" r="2" style="fill:var(--muted)"/>
<circle cx="456.2" cy="94" r="2" style="fill:var(--muted)"/>
<circle cx="469.6" cy="88.8" r="2" style="fill:var(--muted)"/>
<circle cx="474" cy="87.4" r="2" style="fill:var(--muted)"/>
<circle cx="465.6" cy="87" r="2" style="fill:var(--muted)"/>
<circle cx="486" cy="78.1" r="2" style="fill:var(--muted)"/>
<circle cx="484.7" cy="75.4" r="2" style="fill:var(--muted)"/>
<circle cx="493" cy="71.3" r="2" style="fill:var(--muted)"/>
<circle cx="492.2" cy="69.4" r="2" style="fill:var(--muted)"/>
<circle cx="499.8" cy="70.1" r="2" style="fill:var(--muted)"/>
<circle cx="510.2" cy="62.1" r="2" style="fill:var(--muted)"/>
<circle cx="504.8" cy="58.5" r="2" style="fill:var(--muted)"/>
<circle cx="509" cy="53.7" r="2" style="fill:var(--muted)"/>
<circle cx="516.3" cy="52.6" r="2" style="fill:var(--muted)"/>
<circle cx="522.8" cy="49.1" r="2" style="fill:var(--muted)"/>
<circle cx="532.1" cy="45.5" r="2" style="fill:var(--muted)"/>
<circle cx="532.7" cy="41" r="2" style="fill:var(--muted)"/>
<circle cx="541.2" cy="39.9" r="2" style="fill:var(--muted)"/>
<circle cx="545.4" cy="34.4" r="2" style="fill:var(--muted)"/>
<circle cx="544.3" cy="33.9" r="2" style="fill:var(--muted)"/>
<circle cx="553.5" cy="31.3" r="2" style="fill:var(--muted)"/>
<circle cx="554" cy="23.2" r="2" style="fill:var(--muted)"/>
<path d="M68.6 296.8 L72.3 296.1 L75.9 295.4 L79.4 294.7 L83 293.9 L86.6 293.1 L90 292.3 L93.5 291.5 L97.3 290.5 L101.1 289.6 L104.7 288.6 L108.5 287.6 L112.5 286.6 L116.6 285.6 L120.6 284.4 L124.4 283.1 L128.3 281.7 L132.1 280.5 L135.7 279.2 L139.2 278 L142.8 276.8 L146.3 275.5 L149.8 274.2 L153.1 272.7 L156.2 271.2 L159.2 269.7 L162.3 268.2 L165.4 266.7 L168.6 265.2 L172 263.6 L175.4 262.1 L178.7 260.6 L182.1 259 L185.6 257.4 L189.1 255.8 L192.7 254.1 L196.3 252.4 L199.8 250.6 L203.2 248.8 L206.5 247.1 L209.8 245.5 L213.1 243.8 L216.6 242.1 L220 240.2 L223.4 238.2 L227 236.1 L230.9 234.1 L234.7 232 L238.5 230 L242.1 227.9 L245.8 225.7 L249.5 223.5 L253.3 221.5 L257.2 219.4 L261.1 217.3 L265.1 215.3 L269.1 213.4 L273.3 211.6 L277.8 209.7 L282.6 207.8 L287.3 205.8 L292 203.7 L296.8 201.6 L301.6 199.3 L306.4 197.1 L311.1 194.9 L316.1 192.7 L321.1 190.5 L326 188.2 L330.7 185.9 L335.3 183.5 L339.6 181.1 L343.8 178.6 L348.2 176.1 L352.7 173.6 L357.2 171 L361.8 168.4 L366.1 165.6 L370.4 162.8 L374.6 159.9 L378.9 156.9 L383.1 153.8 L387.3 150.8 L391.5 147.7 L395.6 144.7 L399.8 141.6 L404.1 138.4 L408.6 135.2 L413 131.9 L417.4 128.5 L421.9 125.1 L426.3 121.7 L430.8 118.3 L435.4 114.9 L440.1 111.5 L444.9 108 L449.6 104.6 L454.4 101.2 L459 97.7 L463.7 94.2 L468.2 90.7 L472.7 87.3 L477.2 83.9 L481.7 80.4 L486.2 77 L490.5 73.6 L494.8 70.2 L499.3 66.9 L503.6 63.5 L508.1 60 L512.6 56.6 L517 53 L521.4 49.4 L525.9 45.9 L530.4 42.4 L534.9 39 L539.4 35.6 L543.5 32.3 L547.5 28.9 L551.4 25.6" style="fill:none;stroke:var(--blue);stroke-width:2"/>
<path d="M66 295.9 L68.3 296 L72 296.2 L75.4 294.8 L79.4 293.9 L84.8 292.8 L86.5 290.6 L93.8 288.4 L97.6 287.8 L99.5 288.2 L104.1 287.9 L108.1 286.8 L111.2 285.5 L114.8 285.6 L118.1 283.6 L122.7 282.1 L127.5 280.6 L130.7 279.4 L134.7 278.4 L139.7 276.8 L143.3 276.4 L145.8 275.2 L151.2 273.4 L155.1 272.1 L157.5 270.3 L160.7 270.1 L164.5 269 L167.6 268.5 L171.6 266.7 L172.3 265.2 L175 263.3 L176.1 262.5 L178.3 261.1 L180.3 258.8 L183.9 256.2 L187.9 254.2 L192.1 253.7 L197.5 252 L202.9 249.1 L203 248 L209.1 246.1 L213.1 244.3 L215.9 242.4 L218.4 240.8 L220.5 239.4 L223.4 237.4 L228.1 235.5 L231.1 234 L236.1 231.3 L238.8 228.6 L243.4 226.4 L247.3 224.5 L250.6 222.5 L253.7 220 L258.2 218 L263 216 L266.2 213.7 L270.5 211.6 L274.7 210.1 L280.5 207.4 L284.3 206 L289.7 204.2 L295.7 201.6 L299.6 199.4 L303.4 197.1 L309.1 194.9 L313.8 192.4 L317.8 189.6 L322.8 189.4 L329.3 187.1 L334.1 185.1 L338.9 183.1 L343.7 181.1 L348.5 179 L353.3 177 L358.1 175 L362.9 173 L367.7 171 L372.5 168.9 L377.4 166.9 L382.2 164.9 L387 162.9 L391.8 160.9 L396.6 158.9 L401.4 156.8 L406.2 154.8 L411 152.8 L415.8 150.8 L420.6 148.8 L425.4 146.7 L426.1 129.7 L430.5 124.9 L432.9 122.4 L437 117 L442.4 113.5 L445.4 108.9 L451.3 106.1 L454.4 102.1 L458.9 99.3 L461.4 95.5 L466.5 91.3 L471.6 87.7 L473.3 84.9 L479.5 80.6 L484 76.7 L489.5 72.7 L493.5 69.1 L498.4 66.6 L504.6 62.9 L508.3 59.2 L511.9 55.1 L516.3 51.8 L521.3 48.5 L527.3 45.1 L532.2 41.4 L537.9 38.3 L543.4 34.8 L547.4 31.9 L552.5 29.2 L556.6 25.2" style="fill:none;stroke:var(--red);stroke-width:2" stroke-dasharray="5 4"/>
<circle cx="334.1" cy="185.1" r="5.4" style="fill:none;stroke:var(--red);stroke-width:1;opacity:0.6"/>
<circle cx="353.3" cy="177.0" r="8.9" style="fill:none;stroke:var(--red);stroke-width:1;opacity:0.6"/>
<circle cx="372.5" cy="168.9" r="13.4" style="fill:none;stroke:var(--red);stroke-width:1;opacity:0.6"/>
<circle cx="391.8" cy="160.9" r="18.5" style="fill:none;stroke:var(--red);stroke-width:1;opacity:0.6"/>
<circle cx="411.0" cy="152.8" r="24.3" style="fill:none;stroke:var(--red);stroke-width:1;opacity:0.6"/>
<text x="544" y="242.9" text-anchor="end" font-size="11" font-weight="600" style="fill:var(--muted)">GPS lost for 20 s:</text>
<text x="544" y="250.9" text-anchor="end" font-size="11" font-weight="400" style="fill:var(--muted)">uncertainty circles grow</text>
<line x1="484.1" y1="234.9" x2="411.4" y2="176.8" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="72" y1="36" x2="94" y2="36" style="stroke:var(--muted);stroke-width:2.5"/>
<text x="100" y="40" text-anchor="start" font-size="11" font-weight="400">GPS fixes (sd 8 m)</text>
<line x1="72" y1="56" x2="94" y2="56" style="stroke:var(--blue);stroke-width:2.5"/>
<text x="100" y="60" text-anchor="start" font-size="11" font-weight="400">true path</text>
<line x1="72" y1="76" x2="94" y2="76" style="stroke:var(--red);stroke-width:2.5" stroke-dasharray="5 4"/>
<text x="100" y="80" text-anchor="start" font-size="11" font-weight="400">Kalman estimate</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Two minutes of tracking. The filter's estimate hugs the true path; during the outage it keeps going on its last known velocity and honestly reports that it is less and less sure.</figcaption>
</figure>

Raw GPS is off by 10.3 m on average (in 2D). The filter's estimate is off by 5.7 m, nearly halving the error, using nothing but a constant-velocity model. In steady state it settles on a gain of about 0.24 for position: it trusts each new GPS fix only a quarter, because the prediction (built from all previous fixes) is already better than any single fix.

During the outage the filter keeps going on its last velocity estimate (pure prediction steps), and its covariance grows: from 5.5 m to 34 m by the end of the gap. The actual error reached 58 m, which is within two of the filter's own standard deviations. When GPS comes back, the first few fixes get high gain and the estimate snaps back.

The covariance is honest in general, not just in the outage:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 280" role="img" aria-label="East position error over two minutes. Raw GPS errors scatter widely; the Kalman error stays small and inside a shaded band that widens sharply during the outage and shrinks once fixes return" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="230" x2="560" y2="230" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="20" x2="80" y2="230" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="230" x2="80" y2="235" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="80" y="249" text-anchor="middle" font-size="11" font-weight="400">0</text>
<line x1="200" y1="230" x2="200" y2="235" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="200" y="249" text-anchor="middle" font-size="11" font-weight="400">30</text>
<line x1="320" y1="230" x2="320" y2="235" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="320" y="249" text-anchor="middle" font-size="11" font-weight="400">60</text>
<line x1="440" y1="230" x2="440" y2="235" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="440" y="249" text-anchor="middle" font-size="11" font-weight="400">90</text>
<line x1="560" y1="230" x2="560" y2="235" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="560" y="249" text-anchor="middle" font-size="11" font-weight="400">120</text>
<line x1="80" y1="230" x2="560" y2="230" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="230" x2="80" y2="230" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="234" text-anchor="end" font-size="11" font-weight="400">-80</text>
<line x1="80" y1="177.5" x2="560" y2="177.5" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="177.5" x2="80" y2="177.5" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="181.5" text-anchor="end" font-size="11" font-weight="400">-40</text>
<line x1="80" y1="125" x2="560" y2="125" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="125" x2="80" y2="125" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="129" text-anchor="end" font-size="11" font-weight="400">0</text>
<line x1="80" y1="72.5" x2="560" y2="72.5" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="72.5" x2="80" y2="72.5" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="76.5" text-anchor="end" font-size="11" font-weight="400">40</text>
<line x1="80" y1="20" x2="560" y2="20" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="20" x2="80" y2="20" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="24" text-anchor="end" font-size="11" font-weight="400">80</text>
<text x="320" y="268" text-anchor="middle" font-size="12" font-weight="400">time (s)</text>
<text x="32" y="125" text-anchor="middle" font-size="12" font-weight="400" transform="rotate(-90 32 125)">east error (m)</text>
<rect x="360.0" y="20.0" width="80.0" height="210.0" style="fill:var(--yellow-soft)"/>
<path d="M80.0 107.2 L84.0 107.3 L88.0 108.1 L92.0 109.1 L96.0 110.0 L100.0 110.8 L104.0 111.5 L108.0 112.1 L112.0 112.6 L116.0 113.0 L120.0 113.4 L124.0 113.7 L128.0 113.9 L132.0 114.1 L136.0 114.3 L140.0 114.4 L144.0 114.5 L148.0 114.6 L152.0 114.6 L156.0 114.7 L160.0 114.7 L164.0 114.7 L168.0 114.7 L172.0 114.7 L176.0 114.7 L180.0 114.7 L184.0 114.7 L188.0 114.7 L192.0 114.7 L196.0 114.7 L200.0 114.7 L204.0 114.7 L208.0 114.7 L212.0 114.7 L216.0 114.7 L220.0 114.7 L224.0 114.7 L228.0 114.7 L232.0 114.7 L236.0 114.7 L240.0 114.7 L244.0 114.7 L248.0 114.7 L252.0 114.7 L256.0 114.7 L260.0 114.7 L264.0 114.7 L268.0 114.7 L272.0 114.7 L276.0 114.7 L280.0 114.7 L284.0 114.7 L288.0 114.7 L292.0 114.7 L296.0 114.7 L300.0 114.7 L304.0 114.7 L308.0 114.7 L312.0 114.7 L316.0 114.7 L320.0 114.7 L324.0 114.7 L328.0 114.7 L332.0 114.7 L336.0 114.7 L340.0 114.7 L344.0 114.7 L348.0 114.7 L352.0 114.7 L356.0 114.7 L360.0 113.2 L364.0 111.5 L368.0 109.7 L372.0 107.6 L376.0 105.5 L380.0 103.2 L384.0 100.8 L388.0 98.3 L392.0 95.7 L396.0 93.0 L400.0 90.2 L404.0 87.4 L408.0 84.4 L412.0 81.4 L416.0 78.2 L420.0 75.0 L424.0 71.8 L428.0 68.4 L432.0 65.0 L436.0 61.5 L440.0 105.0 L444.0 110.1 L448.0 112.3 L452.0 113.4 L456.0 114.1 L460.0 114.4 L464.0 114.5 L468.0 114.5 L472.0 114.5 L476.0 114.5 L480.0 114.5 L484.0 114.5 L488.0 114.5 L492.0 114.5 L496.0 114.5 L500.0 114.6 L504.0 114.6 L508.0 114.6 L512.0 114.6 L516.0 114.7 L520.0 114.7 L524.0 114.7 L528.0 114.7 L532.0 114.7 L536.0 114.7 L540.0 114.7 L544.0 114.7 L548.0 114.7 L552.0 114.7 L556.0 114.7 L556.0 135.3 L552.0 135.3 L548.0 135.3 L544.0 135.3 L540.0 135.3 L536.0 135.3 L532.0 135.3 L528.0 135.3 L524.0 135.3 L520.0 135.3 L516.0 135.3 L512.0 135.4 L508.0 135.4 L504.0 135.4 L500.0 135.4 L496.0 135.5 L492.0 135.5 L488.0 135.5 L484.0 135.5 L480.0 135.5 L476.0 135.5 L472.0 135.5 L468.0 135.5 L464.0 135.5 L460.0 135.6 L456.0 135.9 L452.0 136.6 L448.0 137.7 L444.0 139.9 L440.0 145.0 L436.0 188.5 L432.0 185.0 L428.0 181.6 L424.0 178.2 L420.0 175.0 L416.0 171.8 L412.0 168.6 L408.0 165.6 L404.0 162.6 L400.0 159.8 L396.0 157.0 L392.0 154.3 L388.0 151.7 L384.0 149.2 L380.0 146.8 L376.0 144.5 L372.0 142.4 L368.0 140.3 L364.0 138.5 L360.0 136.8 L356.0 135.3 L352.0 135.3 L348.0 135.3 L344.0 135.3 L340.0 135.3 L336.0 135.3 L332.0 135.3 L328.0 135.3 L324.0 135.3 L320.0 135.3 L316.0 135.3 L312.0 135.3 L308.0 135.3 L304.0 135.3 L300.0 135.3 L296.0 135.3 L292.0 135.3 L288.0 135.3 L284.0 135.3 L280.0 135.3 L276.0 135.3 L272.0 135.3 L268.0 135.3 L264.0 135.3 L260.0 135.3 L256.0 135.3 L252.0 135.3 L248.0 135.3 L244.0 135.3 L240.0 135.3 L236.0 135.3 L232.0 135.3 L228.0 135.3 L224.0 135.3 L220.0 135.3 L216.0 135.3 L212.0 135.3 L208.0 135.3 L204.0 135.3 L200.0 135.3 L196.0 135.3 L192.0 135.3 L188.0 135.3 L184.0 135.3 L180.0 135.3 L176.0 135.3 L172.0 135.3 L168.0 135.3 L164.0 135.3 L160.0 135.3 L156.0 135.3 L152.0 135.4 L148.0 135.4 L144.0 135.5 L140.0 135.6 L136.0 135.7 L132.0 135.9 L128.0 136.1 L124.0 136.3 L120.0 136.6 L116.0 137.0 L112.0 137.4 L108.0 137.9 L104.0 138.5 L100.0 139.2 L96.0 140.0 L92.0 140.9 L88.0 141.9 L84.0 142.7 L80.0 142.8 Z" style="fill:var(--red-soft);stroke:none"/>
<circle cx="80" cy="130.6" r="2" style="fill:var(--muted)"/>
<circle cx="84" cy="131.5" r="2" style="fill:var(--muted)"/>
<circle cx="88" cy="130.7" r="2" style="fill:var(--muted)"/>
<circle cx="92" cy="132" r="2" style="fill:var(--muted)"/>
<circle cx="96" cy="129.8" r="2" style="fill:var(--muted)"/>
<circle cx="100" cy="122.7" r="2" style="fill:var(--muted)"/>
<circle cx="104" cy="138.2" r="2" style="fill:var(--muted)"/>
<circle cx="108" cy="109.7" r="2" style="fill:var(--muted)"/>
<circle cx="112" cy="125" r="2" style="fill:var(--muted)"/>
<circle cx="116" cy="137.4" r="2" style="fill:var(--muted)"/>
<circle cx="120" cy="121.5" r="2" style="fill:var(--muted)"/>
<circle cx="124" cy="124.5" r="2" style="fill:var(--muted)"/>
<circle cx="128" cy="131.9" r="2" style="fill:var(--muted)"/>
<circle cx="132" cy="129" r="2" style="fill:var(--muted)"/>
<circle cx="136" cy="132.9" r="2" style="fill:var(--muted)"/>
<circle cx="140" cy="122.4" r="2" style="fill:var(--muted)"/>
<circle cx="144" cy="119.7" r="2" style="fill:var(--muted)"/>
<circle cx="148" cy="132.5" r="2" style="fill:var(--muted)"/>
<circle cx="152" cy="125.8" r="2" style="fill:var(--muted)"/>
<circle cx="156" cy="116.1" r="2" style="fill:var(--muted)"/>
<circle cx="160" cy="126.4" r="2" style="fill:var(--muted)"/>
<circle cx="164" cy="136" r="2" style="fill:var(--muted)"/>
<circle cx="168" cy="110.3" r="2" style="fill:var(--muted)"/>
<circle cx="172" cy="121.1" r="2" style="fill:var(--muted)"/>
<circle cx="176" cy="133.4" r="2" style="fill:var(--muted)"/>
<circle cx="180" cy="125.1" r="2" style="fill:var(--muted)"/>
<circle cx="184" cy="119.6" r="2" style="fill:var(--muted)"/>
<circle cx="188" cy="124.1" r="2" style="fill:var(--muted)"/>
<circle cx="192" cy="115.4" r="2" style="fill:var(--muted)"/>
<circle cx="196" cy="145.3" r="2" style="fill:var(--muted)"/>
<circle cx="200" cy="129.6" r="2" style="fill:var(--muted)"/>
<circle cx="204" cy="145.4" r="2" style="fill:var(--muted)"/>
<circle cx="208" cy="138.5" r="2" style="fill:var(--muted)"/>
<circle cx="212" cy="141.9" r="2" style="fill:var(--muted)"/>
<circle cx="216" cy="130" r="2" style="fill:var(--muted)"/>
<circle cx="220" cy="127.1" r="2" style="fill:var(--muted)"/>
<circle cx="224" cy="125.8" r="2" style="fill:var(--muted)"/>
<circle cx="228" cy="114.5" r="2" style="fill:var(--muted)"/>
<circle cx="232" cy="112.4" r="2" style="fill:var(--muted)"/>
<circle cx="236" cy="157.6" r="2" style="fill:var(--muted)"/>
<circle cx="240" cy="106.5" r="2" style="fill:var(--muted)"/>
<circle cx="244" cy="122.9" r="2" style="fill:var(--muted)"/>
<circle cx="248" cy="132" r="2" style="fill:var(--muted)"/>
<circle cx="252" cy="136.2" r="2" style="fill:var(--muted)"/>
<circle cx="256" cy="139.9" r="2" style="fill:var(--muted)"/>
<circle cx="260" cy="135.2" r="2" style="fill:var(--muted)"/>
<circle cx="264" cy="120.3" r="2" style="fill:var(--muted)"/>
<circle cx="268" cy="136.2" r="2" style="fill:var(--muted)"/>
<circle cx="272" cy="118.3" r="2" style="fill:var(--muted)"/>
<circle cx="276" cy="138.2" r="2" style="fill:var(--muted)"/>
<circle cx="280" cy="122.3" r="2" style="fill:var(--muted)"/>
<circle cx="284" cy="127.8" r="2" style="fill:var(--muted)"/>
<circle cx="288" cy="133.4" r="2" style="fill:var(--muted)"/>
<circle cx="292" cy="136.6" r="2" style="fill:var(--muted)"/>
<circle cx="296" cy="124.3" r="2" style="fill:var(--muted)"/>
<circle cx="300" cy="121.2" r="2" style="fill:var(--muted)"/>
<circle cx="304" cy="135.9" r="2" style="fill:var(--muted)"/>
<circle cx="308" cy="127" r="2" style="fill:var(--muted)"/>
<circle cx="312" cy="129.1" r="2" style="fill:var(--muted)"/>
<circle cx="316" cy="116.1" r="2" style="fill:var(--muted)"/>
<circle cx="320" cy="133.6" r="2" style="fill:var(--muted)"/>
<circle cx="324" cy="121.2" r="2" style="fill:var(--muted)"/>
<circle cx="328" cy="115.1" r="2" style="fill:var(--muted)"/>
<circle cx="332" cy="134.1" r="2" style="fill:var(--muted)"/>
<circle cx="336" cy="135.6" r="2" style="fill:var(--muted)"/>
<circle cx="340" cy="119.4" r="2" style="fill:var(--muted)"/>
<circle cx="344" cy="128.8" r="2" style="fill:var(--muted)"/>
<circle cx="348" cy="136.8" r="2" style="fill:var(--muted)"/>
<circle cx="352" cy="128.4" r="2" style="fill:var(--muted)"/>
<circle cx="356" cy="114.3" r="2" style="fill:var(--muted)"/>
<circle cx="440" cy="116.5" r="2" style="fill:var(--muted)"/>
<circle cx="444" cy="116.6" r="2" style="fill:var(--muted)"/>
<circle cx="448" cy="128.4" r="2" style="fill:var(--muted)"/>
<circle cx="452" cy="123.5" r="2" style="fill:var(--muted)"/>
<circle cx="456" cy="113.8" r="2" style="fill:var(--muted)"/>
<circle cx="460" cy="133.2" r="2" style="fill:var(--muted)"/>
<circle cx="464" cy="111" r="2" style="fill:var(--muted)"/>
<circle cx="468" cy="134.1" r="2" style="fill:var(--muted)"/>
<circle cx="472" cy="124.6" r="2" style="fill:var(--muted)"/>
<circle cx="476" cy="141.4" r="2" style="fill:var(--muted)"/>
<circle cx="480" cy="122.1" r="2" style="fill:var(--muted)"/>
<circle cx="484" cy="122.3" r="2" style="fill:var(--muted)"/>
<circle cx="488" cy="150.4" r="2" style="fill:var(--muted)"/>
<circle cx="492" cy="115.6" r="2" style="fill:var(--muted)"/>
<circle cx="496" cy="128.4" r="2" style="fill:var(--muted)"/>
<circle cx="500" cy="119.5" r="2" style="fill:var(--muted)"/>
<circle cx="504" cy="130.7" r="2" style="fill:var(--muted)"/>
<circle cx="508" cy="123.9" r="2" style="fill:var(--muted)"/>
<circle cx="512" cy="110.7" r="2" style="fill:var(--muted)"/>
<circle cx="516" cy="132.1" r="2" style="fill:var(--muted)"/>
<circle cx="520" cy="132.9" r="2" style="fill:var(--muted)"/>
<circle cx="524" cy="126.6" r="2" style="fill:var(--muted)"/>
<circle cx="528" cy="121.9" r="2" style="fill:var(--muted)"/>
<circle cx="532" cy="111.3" r="2" style="fill:var(--muted)"/>
<circle cx="536" cy="119.9" r="2" style="fill:var(--muted)"/>
<circle cx="540" cy="111.3" r="2" style="fill:var(--muted)"/>
<circle cx="544" cy="111.7" r="2" style="fill:var(--muted)"/>
<circle cx="548" cy="123.4" r="2" style="fill:var(--muted)"/>
<circle cx="552" cy="111.9" r="2" style="fill:var(--muted)"/>
<circle cx="556" cy="119.2" r="2" style="fill:var(--muted)"/>
<path d="M80 130.6 L84 133.6 L88 133.6 L92 133.8 L96 132.8 L100 128.9 L104 132.6 L108 124.3 L112 124.3 L116 128.5 L120 126.5 L124 125.9 L128 128 L132 128.9 L136 130.4 L140 128.7 L144 126.6 L148 127.9 L152 127.1 L156 123.8 L160 123.8 L164 126.1 L168 121.8 L172 120.5 L176 122.2 L180 121.8 L184 120.3 L188 120.2 L192 118.3 L196 124.3 L200 125.8 L204 130.8 L208 133.5 L212 136.6 L216 136.4 L220 135.4 L224 134.1 L228 130.1 L232 125.8 L236 132.7 L240 126.5 L244 125.2 L248 126.4 L252 128.6 L256 131.2 L260 132.8 L264 130.9 L268 133 L272 130.2 L276 132.2 L280 130.2 L284 129.8 L288 131 L292 132.8 L296 131.4 L300 129.5 L304 131.4 L308 131.1 L312 131.8 L316 129.5 L320 131.6 L324 130.1 L328 127.3 L332 129.5 L336 131.5 L340 129.4 L344 130 L348 132.4 L352 132.1 L356 128.2 L360 127.6 L364 126.4 L368 125.3 L372 124.3 L376 123.6 L380 123.1 L384 122.5 L388 121.5 L392 120.2 L396 118.9 L400 117.8 L404 116.6 L408 115.3 L412 113.8 L416 112.3 L420 110.9 L424 109.9 L428 109.1 L432 108.2 L436 107.4 L440 115.7 L444 116 L448 120.4 L452 121.7 L456 120 L460 123.8 L464 121.4 L468 124.9 L472 125.4 L476 129.9 L480 128.7 L484 127.5 L488 133.5 L492 129.9 L496 129.9 L500 127.3 L504 127.9 L508 126.9 L512 122.8 L516 124.6 L520 126.4 L524 126.4 L528 125.3 L532 121.9 L536 121.1 L540 118.4 L544 116.1 L548 116.5 L552 113.9 L556 113.6" style="fill:none;stroke:var(--red);stroke-width:2"/>
<text x="400" y="33.1" text-anchor="middle" font-size="11" font-weight="600" style="fill:var(--yellow)">GPS outage</text>
<text x="92" y="211.6" text-anchor="start" font-size="11" font-weight="400" style="fill:var(--red)">shaded: the filter's own 95% band</text>
<text x="460" y="211.6" text-anchor="start" font-size="11" font-weight="400" style="fill:var(--muted)">grey: raw GPS error</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">The filter doesn't just give an estimate, it gives an error bar. Here the true error stayed inside the 95% band 95% of the time.</figcaption>
</figure>

The east-position error stayed within the filter's own 95% band 95% of the time. A filter that knows how wrong it is can be combined with other filters, can raise an alarm when a measurement is implausibly far off (a big innovation relative to $S$ flags a faulty sensor), and can decide when to ask for more data.

## Tuning: the art part

The math is exact *if* you know $Q$ and $R$. You rarely do. $R$ can be measured from the sensor's spec sheet. $Q$, how much the real world deviates from your model, usually has to be tuned. I ran 40 random tracks with the filter told the wrong process noise:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 270" role="img" aria-label="Tracking error against the assumed process noise on a log scale: a U-shaped curve with its minimum at the true value, rising steeply for too little assumed noise and gently for too much" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="220" x2="560" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="20" x2="80" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="101.8" y1="220" x2="101.8" y2="225" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="101.8" y="239" text-anchor="middle" font-size="11" font-weight="400">0.01x</text>
<line x1="210.9" y1="220" x2="210.9" y2="225" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="210.9" y="239" text-anchor="middle" font-size="11" font-weight="400">0.1x</text>
<line x1="320" y1="220" x2="320" y2="225" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="320" y="239" text-anchor="middle" font-size="11" font-weight="400">1x</text>
<line x1="429.1" y1="220" x2="429.1" y2="225" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="429.1" y="239" text-anchor="middle" font-size="11" font-weight="400">10x</text>
<line x1="538.2" y1="220" x2="538.2" y2="225" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="538.2" y="239" text-anchor="middle" font-size="11" font-weight="400">100x</text>
<line x1="80" y1="201.8" x2="560" y2="201.8" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="201.8" x2="80" y2="201.8" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="205.8" text-anchor="end" font-size="11" font-weight="400">5</text>
<line x1="80" y1="110.9" x2="560" y2="110.9" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="110.9" x2="80" y2="110.9" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="114.9" text-anchor="end" font-size="11" font-weight="400">10</text>
<line x1="80" y1="20" x2="560" y2="20" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="20" x2="80" y2="20" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="24" text-anchor="end" font-size="11" font-weight="400">15</text>
<text x="320" y="258" text-anchor="middle" font-size="12" font-weight="400">assumed process noise, relative to the truth (log scale)</text>
<text x="32" y="120" text-anchor="middle" font-size="12" font-weight="400" transform="rotate(-90 32 120)">tracking error (m)</text>
<path d="M101.8 38.8 L153.9 106.1 L210.9 158.2 L263 183.1 L320 190 L372 185.4 L429.1 174.5 L481.1 162.1 L538.2 147.3" style="fill:none;stroke:var(--blue);stroke-width:2.5"/>
<circle cx="101.8" cy="38.8" r="4" style="fill:var(--blue)"/>
<circle cx="153.9" cy="106.1" r="4" style="fill:var(--blue)"/>
<circle cx="210.9" cy="158.2" r="4" style="fill:var(--blue)"/>
<circle cx="263" cy="183.1" r="4" style="fill:var(--blue)"/>
<circle cx="320" cy="190" r="4" style="fill:var(--blue)"/>
<circle cx="372" cy="185.4" r="4" style="fill:var(--blue)"/>
<circle cx="429.1" cy="174.5" r="4" style="fill:var(--blue)"/>
<circle cx="481.1" cy="162.1" r="4" style="fill:var(--blue)"/>
<circle cx="538.2" cy="147.3" r="4" style="fill:var(--blue)"/>
<text x="129.1" y="30.9" text-anchor="start" font-size="11" font-weight="600" style="fill:var(--muted)">too confident in the model:</text>
<text x="129.1" y="47.3" text-anchor="start" font-size="11" font-weight="400" style="fill:var(--muted)">lags behind turns</text>
<text x="429.1" y="118.2" text-anchor="start" font-size="11" font-weight="600" style="fill:var(--muted)">too nervous:</text>
<text x="429.1" y="136.4" text-anchor="start" font-size="11" font-weight="400" style="fill:var(--muted)">chases the noise</text>
<text x="330.9" y="201.8" text-anchor="start" font-size="11" font-weight="600" style="fill:var(--blue)">tuned right</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Average over 40 runs. Telling the filter the object moves more smoothly than it really does costs more than the reverse.</figcaption>
</figure>

Too small a $Q$ means the filter believes its model too much: it becomes sluggish, ignores measurements, and lags behind every turn (13.9 m error at 1/100 of the true value). Too large a $Q$ means it trusts each noisy fix too much and wiggles (8 m at 100 times). The minimum is at the true value, and the curve is lopsided: overconfidence in the model costs more. When in doubt, err on the side of a larger $Q$.

## Beyond linear

Real systems are rarely linear: a radar measures range and angle, not $x$ and $y$; a robot turns. Three standard extensions:

- **Extended Kalman filter (EKF)**: linearize $F$ and $H$ with Jacobians at the current estimate each step. This is what Apollo flew, and what most GPS/IMU fusion still uses.
- **Unscented Kalman filter (UKF)**: push a handful of carefully chosen sample points through the true nonlinear functions and fit a Gaussian to the results. Usually more accurate than the EKF, with no Jacobians.
- **Particle filters**: represent the belief with thousands of weighted samples (Monte Carlo again, with the importance weights from the Monte Carlo post). They handle multimodal beliefs, like "I'm in one of these two corridors", at a higher cost.

And at the giant end, weather forecasting: the state is the atmosphere on a global grid, $10^8$ or more numbers, far too many for a covariance matrix. Ensemble Kalman filters estimate $P$ from a few dozen simulated forecasts, and variational methods solve the equivalent least-squares problem over a time window. Every forecast you've ever seen started with this.

## What I take from this

**Combine uncertain clues by their precisions.** The gain $K$ weighs prediction against measurement; the result is more certain than either.

**Predict, then update.** Uncertainty grows with $FPF^\top + Q$ and shrinks with each measurement.

**Unmeasured states come for free.** Correlations in $P$ let position measurements teach the filter about velocity.

**It knows how wrong it is.** The covariance is a real error bar, if $Q$ and $R$ are honest; tune $Q$ on the generous side.

Next, the last post in this series: when the "space" isn't a line or a plane but a network. Graph Laplacians, PageRank and spectral clustering.

<p class="code-note"><span class="code-tag">Code</span> The simulated track, the filter, the outage, the error band and the tuning sweep are in <a href="https://github.com/tqdpham96/blog/blob/main/code/m07_kalman.py"><code>m07_kalman.py</code></a>. The filter itself is about 15 lines.</p>

**References**

1. Kalman, R. E. (1960). A new approach to linear filtering and prediction problems. *Journal of Basic Engineering*, 82(1), 35-45.
2. McGee, L. A., & Schmidt, S. F. (1985). Discovery of the Kalman filter as a practical tool for aerospace and industry. NASA Technical Memorandum 86847.
3. Grewal, M. S., & Andrews, A. P. (2010). Applications of Kalman filtering in aerospace 1960 to the present. *IEEE Control Systems Magazine*, 30(3), 69-78.
4. Welch, G., & Bishop, G. (2006). An introduction to the Kalman filter. UNC Chapel Hill, TR 95-041.
5. Simon, D. (2006). *Optimal State Estimation: Kalman, H∞, and Nonlinear Approaches*. Wiley.
6. Julier, S. J., & Uhlmann, J. K. (2004). Unscented filtering and nonlinear estimation. *Proceedings of the IEEE*, 92(3), 401-422.
7. Evensen, G. (2009). *Data Assimilation: The Ensemble Kalman Filter* (2nd ed.). Springer.
8. Thrun, S., Burgard, W., & Fox, D. (2005). *Probabilistic Robotics*. MIT Press.
