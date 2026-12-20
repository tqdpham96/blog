[category]: <> (Math)
[date]: <> (2025/01/15)
[title]: <> (Fourier Transform and the FFT (Every signal is a chord))
[pandoc]: <> (--mathjax)

If I had to pick one piece of mathematics that quietly runs the modern world, it would be the Fourier transform. It's in the MP3 you listened to this morning, the JPEG photos on your phone, the MRI scan at the hospital, the Wi-Fi carrying this page, the weather forecast, and the code that multiplies huge numbers for cryptography. Most people who use it every day have never heard of it.

This is the first post of a small series on the mathematics that shows up everywhere in today's science and engineering. Not the most beautiful math, but the most *useful*: Fourier analysis, matrix decompositions, optimization, differential equations, Monte Carlo, finite elements, filtering, graphs. One idea per post, with code you can run.

## The idea: every signal is a chord

When you play a chord on a piano, the air pressure at your ear is one wiggly curve. Yet your brain hears three notes. Fourier's claim, made in 1807 while studying how heat spreads through metal, was that *any* reasonable signal can be written as a sum of pure sine waves of different frequencies.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 310" role="img" aria-label="Three pure sine waves of different frequency and loudness add up to one messy-looking signal. The Fourier transform turns that signal back into a spectrum with three bars, one per wave" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<path d="M20.0 40.0 L21.0 37.5 L22.0 35.0 L23.0 32.6 L24.0 30.3 L25.0 28.2 L26.0 26.3 L27.0 24.5 L28.0 23.1 L29.0 21.9 L30.1 20.9 L31.1 20.3 L32.1 20.0 L33.1 20.1 L34.1 20.4 L35.1 21.0 L36.1 22.0 L37.1 23.2 L38.1 24.7 L39.1 26.5 L40.1 28.4 L41.1 30.6 L42.1 32.9 L43.1 35.3 L44.1 37.8 L45.1 40.3 L46.1 42.8 L47.1 45.3 L48.1 47.7 L49.1 50.0 L50.2 52.1 L51.2 54.0 L52.2 55.7 L53.2 57.1 L54.2 58.3 L55.2 59.2 L56.2 59.7 L57.2 60.0 L58.2 59.9 L59.2 59.5 L60.2 58.9 L61.2 57.9 L62.2 56.6 L63.2 55.1 L64.2 53.3 L65.2 51.3 L66.2 49.1 L67.2 46.8 L68.2 44.4 L69.2 41.9 L70.3 39.4 L71.3 36.9 L72.3 34.4 L73.3 32.0 L74.3 29.8 L75.3 27.7 L76.3 25.8 L77.3 24.1 L78.3 22.7 L79.3 21.6 L80.3 20.8 L81.3 20.2 L82.3 20.0 L83.3 20.1 L84.3 20.5 L85.3 21.2 L86.3 22.3 L87.3 23.6 L88.3 25.2 L89.3 27.0 L90.4 29.0 L91.4 31.2 L92.4 33.5 L93.4 35.9 L94.4 38.4 L95.4 40.9 L96.4 43.5 L97.4 45.9 L98.4 48.3 L99.4 50.5 L100.4 52.6 L101.4 54.4 L102.4 56.0 L103.4 57.4 L104.4 58.5 L105.4 59.3 L106.4 59.8 L107.4 60.0 L108.4 59.9 L109.4 59.4 L110.5 58.6 L111.5 57.6 L112.5 56.2 L113.5 54.6 L114.5 52.8 L115.5 50.8 L116.5 48.6 L117.5 46.2 L118.5 43.8 L119.5 41.3 L120.5 38.7 L121.5 36.2 L122.5 33.8 L123.5 31.4 L124.5 29.2 L125.5 27.2 L126.5 25.4 L127.5 23.8 L128.5 22.4 L129.5 21.4 L130.6 20.6 L131.6 20.1 L132.6 20.0 L133.6 20.2 L134.6 20.7 L135.6 21.5 L136.6 22.6 L137.6 24.0 L138.6 25.6 L139.6 27.4 L140.6 29.5 L141.6 31.7 L142.6 34.1 L143.6 36.5 L144.6 39.1 L145.6 41.6 L146.6 44.1 L147.6 46.5 L148.6 48.8 L149.6 51.0 L150.7 53.0 L151.7 54.8 L152.7 56.4 L153.7 57.7 L154.7 58.8 L155.7 59.5 L156.7 59.9 L157.7 60.0 L158.7 59.8 L159.7 59.2 L160.7 58.4 L161.7 57.3 L162.7 55.9 L163.7 54.2 L164.7 52.3 L165.7 50.2 L166.7 48.0 L167.7 45.6 L168.7 43.1 L169.7 40.6 L170.8 38.1 L171.8 35.6 L172.8 33.2 L173.8 30.9 L174.8 28.7 L175.8 26.7 L176.8 24.9 L177.8 23.4 L178.8 22.1 L179.8 21.1 L180.8 20.5 L181.8 20.1 L182.8 20.0 L183.8 20.3 L184.8 20.8 L185.8 21.7 L186.8 22.9 L187.8 24.3 L188.8 26.0 L189.8 27.9 L190.9 30.0 L191.9 32.3 L192.9 34.7 L193.9 37.2 L194.9 39.7 L195.9 42.2 L196.9 44.7 L197.9 47.1 L198.9 49.4 L199.9 51.6 L200.9 53.5 L201.9 55.3 L202.9 56.8 L203.9 58.0 L204.9 59.0 L205.9 59.6 L206.9 59.9 L207.9 60.0 L208.9 59.7 L209.9 59.1 L211.0 58.1 L212.0 56.9 L213.0 55.5 L214.0 53.7 L215.0 51.8 L216.0 49.7 L217.0 47.4 L218.0 45.0 L219.0 42.5 L220.0 40.0" style="fill:none;stroke:var(--blue);stroke-width:2"/>
<text x="230" y="44" text-anchor="start" font-size="11" font-weight="600" style="fill:var(--blue)">4 cycles, loud</text>
<path d="M20.0 95.0 L21.0 91.3 L22.0 87.9 L23.0 85.3 L24.0 83.6 L25.0 83.0 L26.0 83.6 L27.0 85.4 L28.0 88.1 L29.0 91.5 L30.1 95.2 L31.1 98.9 L32.1 102.2 L33.1 104.9 L34.1 106.5 L35.1 107.0 L36.1 106.3 L37.1 104.5 L38.1 101.8 L39.1 98.4 L40.1 94.6 L41.1 90.9 L42.1 87.6 L43.1 85.0 L44.1 83.5 L45.1 83.0 L46.1 83.7 L47.1 85.6 L48.1 88.4 L49.1 91.8 L50.2 95.6 L51.2 99.3 L52.2 102.5 L53.2 105.1 L54.2 106.6 L55.2 107.0 L56.2 106.2 L57.2 104.3 L58.2 101.5 L59.2 98.0 L60.2 94.2 L61.2 90.6 L62.2 87.3 L63.2 84.8 L64.2 83.4 L65.2 83.0 L66.2 83.9 L67.2 85.8 L68.2 88.7 L69.2 92.2 L70.3 95.9 L71.3 99.6 L72.3 102.8 L73.3 105.3 L74.3 106.7 L75.3 107.0 L76.3 106.0 L77.3 104.0 L78.3 101.1 L79.3 97.6 L80.3 93.9 L81.3 90.2 L82.3 87.0 L83.3 84.6 L84.3 83.3 L85.3 83.1 L86.3 84.0 L87.3 86.1 L88.3 89.0 L89.3 92.6 L90.4 96.3 L91.4 100.0 L92.4 103.1 L93.4 105.5 L94.4 106.8 L95.4 106.9 L96.4 105.9 L97.4 103.8 L98.4 100.8 L99.4 97.3 L100.4 93.5 L101.4 89.9 L102.4 86.8 L103.4 84.5 L104.4 83.2 L105.4 83.1 L106.4 84.2 L107.4 86.3 L108.4 89.4 L109.4 92.9 L110.5 96.7 L111.5 100.3 L112.5 103.4 L113.5 105.6 L114.5 106.8 L115.5 106.9 L116.5 105.7 L117.5 103.5 L118.5 100.5 L119.5 96.9 L120.5 93.1 L121.5 89.5 L122.5 86.5 L123.5 84.3 L124.5 83.1 L125.5 83.2 L126.5 84.4 L127.5 86.6 L128.5 89.7 L129.5 93.3 L130.6 97.1 L131.6 100.6 L132.6 103.7 L133.6 105.8 L134.6 106.9 L135.6 106.8 L136.6 105.5 L137.6 103.2 L138.6 100.1 L139.6 96.5 L140.6 92.7 L141.6 89.2 L142.6 86.2 L143.6 84.1 L144.6 83.1 L145.6 83.2 L146.6 84.5 L147.6 86.9 L148.6 90.0 L149.6 93.7 L150.7 97.4 L151.7 101.0 L152.7 103.9 L153.7 106.0 L154.7 106.9 L155.7 106.7 L156.7 105.4 L157.7 103.0 L158.7 99.8 L159.7 96.1 L160.7 92.4 L161.7 88.9 L162.7 86.0 L163.7 84.0 L164.7 83.0 L165.7 83.3 L166.7 84.7 L167.7 87.2 L168.7 90.4 L169.7 94.1 L170.8 97.8 L171.8 101.3 L172.8 104.2 L173.8 106.1 L174.8 107.0 L175.8 106.6 L176.8 105.2 L177.8 102.7 L178.8 99.4 L179.8 95.8 L180.8 92.0 L181.8 88.5 L182.8 85.7 L183.8 83.8 L184.8 83.0 L185.8 83.4 L186.8 84.9 L187.8 87.5 L188.8 90.7 L189.8 94.4 L190.9 98.2 L191.9 101.6 L192.9 104.4 L193.9 106.3 L194.9 107.0 L195.9 106.5 L196.9 105.0 L197.9 102.4 L198.9 99.1 L199.9 95.4 L200.9 91.6 L201.9 88.2 L202.9 85.5 L203.9 83.7 L204.9 83.0 L205.9 83.5 L206.9 85.1 L207.9 87.8 L208.9 91.1 L209.9 94.8 L211.0 98.5 L212.0 101.9 L213.0 104.6 L214.0 106.4 L215.0 107.0 L216.0 106.4 L217.0 104.7 L218.0 102.1 L219.0 98.7 L220.0 95.0" style="fill:none;stroke:var(--green);stroke-width:2"/>
<text x="230" y="99" text-anchor="start" font-size="11" font-weight="600" style="fill:var(--green)">10 cycles, medium</text>
<path d="M20.0 150.0 L21.0 146.4 L22.0 143.8 L23.0 143.0 L24.0 144.1 L25.0 146.9 L26.0 150.6 L27.0 154.0 L28.0 156.4 L29.0 157.0 L30.1 155.6 L31.1 152.6 L32.1 148.9 L33.1 145.5 L34.1 143.4 L35.1 143.1 L36.1 144.8 L37.1 147.9 L38.1 151.6 L39.1 154.9 L40.1 156.8 L41.1 156.7 L42.1 154.8 L43.1 151.5 L44.1 147.8 L45.1 144.7 L46.1 143.1 L47.1 143.4 L48.1 145.6 L49.1 149.0 L50.2 152.7 L51.2 155.6 L52.2 157.0 L53.2 156.4 L54.2 154.0 L55.2 150.4 L56.2 146.8 L57.2 144.1 L58.2 143.0 L59.2 143.9 L60.2 146.5 L61.2 150.1 L62.2 153.7 L63.2 156.2 L64.2 157.0 L65.2 155.8 L66.2 153.0 L67.2 149.3 L68.2 145.9 L69.2 143.6 L70.3 143.1 L71.3 144.5 L72.3 147.5 L73.3 151.2 L74.3 154.6 L75.3 156.6 L76.3 156.8 L77.3 155.1 L78.3 152.0 L79.3 148.3 L80.3 145.0 L81.3 143.2 L82.3 143.3 L83.3 145.3 L84.3 148.6 L85.3 152.3 L86.3 155.3 L87.3 156.9 L88.3 156.5 L89.3 154.3 L90.4 150.9 L91.4 147.2 L92.4 144.3 L93.4 143.0 L94.4 143.7 L95.4 146.1 L96.4 149.7 L97.4 153.3 L98.4 156.0 L99.4 157.0 L100.4 156.0 L101.4 153.4 L102.4 149.8 L103.4 146.2 L104.4 143.7 L105.4 143.0 L106.4 144.3 L107.4 147.1 L108.4 150.8 L109.4 154.2 L110.5 156.5 L111.5 156.9 L112.5 155.4 L113.5 152.4 L114.5 148.7 L115.5 145.4 L116.5 143.3 L117.5 143.2 L118.5 145.0 L119.5 148.1 L120.5 151.9 L121.5 155.0 L122.5 156.8 L123.5 156.7 L124.5 154.6 L125.5 151.3 L126.5 147.6 L127.5 144.6 L128.5 143.1 L129.5 143.5 L130.6 145.8 L131.6 149.2 L132.6 152.9 L133.6 155.7 L134.6 157.0 L135.6 156.3 L136.6 153.8 L137.6 150.2 L138.6 146.6 L139.6 144.0 L140.6 143.0 L141.6 144.0 L142.6 146.7 L143.6 150.3 L144.6 153.9 L145.6 156.3 L146.6 157.0 L147.6 155.7 L148.6 152.8 L149.6 149.1 L150.7 145.7 L151.7 143.5 L152.7 143.1 L153.7 144.7 L154.7 147.7 L155.7 151.4 L156.7 154.7 L157.7 156.7 L158.7 156.8 L159.7 155.0 L160.7 151.7 L161.7 148.0 L162.7 144.9 L163.7 143.2 L164.7 143.4 L165.7 145.4 L166.7 148.8 L167.7 152.5 L168.7 155.5 L169.7 156.9 L170.8 156.4 L171.8 154.1 L172.8 150.7 L173.8 147.0 L174.8 144.2 L175.8 143.0 L176.8 143.8 L177.8 146.3 L178.8 149.9 L179.8 153.5 L180.8 156.1 L181.8 157.0 L182.8 155.9 L183.8 153.2 L184.8 149.6 L185.8 146.0 L186.8 143.6 L187.8 143.0 L188.8 144.4 L189.8 147.3 L190.9 151.0 L191.9 154.4 L192.9 156.6 L193.9 156.9 L194.9 155.3 L195.9 152.2 L196.9 148.5 L197.9 145.2 L198.9 143.3 L199.9 143.2 L200.9 145.1 L201.9 148.4 L202.9 152.1 L203.9 155.2 L204.9 156.9 L205.9 156.6 L206.9 154.5 L207.9 151.1 L208.9 147.4 L209.9 144.4 L211.0 143.0 L212.0 143.6 L213.0 146.0 L214.0 149.4 L215.0 153.1 L216.0 155.9 L217.0 157.0 L218.0 156.2 L219.0 153.6 L220.0 150.0" style="fill:none;stroke:var(--red);stroke-width:2"/>
<text x="230" y="154" text-anchor="start" font-size="11" font-weight="600" style="fill:var(--red)">17 cycles, quiet</text>
<text x="170" y="210" text-anchor="middle" font-size="12" font-weight="600" style="fill:var(--muted)">three pure waves</text>
<line x1="330" y1="105" x2="370" y2="105" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="350" y="95" text-anchor="middle" font-size="11" font-weight="600" style="fill:var(--muted)">add</text>
<path d="M380.0 105.0 L380.5 100.5 L381.0 96.2 L381.5 92.2 L382.0 88.6 L382.5 85.6 L383.0 83.3 L383.5 81.7 L384.0 80.7 L384.5 80.4 L385.0 80.8 L385.5 81.6 L386.0 82.8 L386.5 84.3 L387.0 86.0 L387.5 87.7 L388.0 89.2 L388.5 90.6 L389.0 91.7 L389.5 92.5 L390.0 93.0 L390.5 93.2 L391.0 93.2 L391.5 92.9 L392.0 92.6 L392.5 92.2 L393.0 91.9 L393.5 91.7 L394.0 91.7 L394.5 92.0 L395.0 92.5 L395.5 93.3 L396.0 94.2 L396.5 95.3 L397.0 96.5 L397.5 97.7 L398.0 98.7 L398.5 99.6 L399.0 100.2 L399.5 100.5 L400.1 100.4 L400.6 99.9 L401.1 99.0 L401.6 97.9 L402.1 96.5 L402.6 94.9 L403.1 93.4 L403.6 91.9 L404.1 90.8 L404.6 90.0 L405.1 89.7 L405.6 90.1 L406.1 91.0 L406.6 92.7 L407.1 95.0 L407.6 98.0 L408.1 101.5 L408.6 105.4 L409.1 109.6 L409.6 113.9 L410.1 118.2 L410.6 122.2 L411.1 125.9 L411.6 129.2 L412.1 131.8 L412.6 133.8 L413.1 135.0 L413.6 135.6 L414.1 135.5 L414.6 134.8 L415.1 133.7 L415.6 132.1 L416.1 130.3 L416.6 128.3 L417.1 126.4 L417.6 124.5 L418.1 122.8 L418.6 121.3 L419.1 120.0 L419.6 119.0 L420.1 118.3 L420.6 117.7 L421.1 117.3 L421.6 116.9 L422.1 116.4 L422.6 115.9 L423.1 115.2 L423.6 114.2 L424.1 113.1 L424.6 111.6 L425.1 110.0 L425.6 108.2 L426.1 106.3 L426.6 104.5 L427.1 102.7 L427.6 101.1 L428.1 99.8 L428.6 98.9 L429.1 98.4 L429.6 98.4 L430.1 98.9 L430.6 99.7 L431.1 101.0 L431.6 102.6 L432.1 104.3 L432.6 106.1 L433.1 107.7 L433.6 109.2 L434.1 110.2 L434.6 110.8 L435.1 110.8 L435.6 110.1 L436.1 108.8 L436.6 106.8 L437.1 104.3 L437.6 101.2 L438.1 97.8 L438.6 94.1 L439.1 90.3 L439.6 86.6 L440.2 83.2 L440.7 80.1 L441.2 77.5 L441.7 75.4 L442.2 74.1 L442.7 73.4 L443.2 73.4 L443.7 74.0 L444.2 75.2 L444.7 76.8 L445.2 78.7 L445.7 80.9 L446.2 83.2 L446.7 85.5 L447.2 87.7 L447.7 89.7 L448.2 91.6 L448.7 93.2 L449.2 94.5 L449.7 95.7 L450.2 96.7 L450.7 97.7 L451.2 98.6 L451.7 99.7 L452.2 100.9 L452.7 102.2 L453.2 103.8 L453.7 105.6 L454.2 107.7 L454.7 109.9 L455.2 112.2 L455.7 114.6 L456.2 116.8 L456.7 118.9 L457.2 120.6 L457.7 122.0 L458.2 122.9 L458.7 123.2 L459.2 123.0 L459.7 122.3 L460.2 121.0 L460.7 119.3 L461.2 117.3 L461.7 115.1 L462.2 112.8 L462.7 110.5 L463.2 108.5 L463.7 106.9 L464.2 105.7 L464.7 105.2 L465.2 105.2 L465.7 105.9 L466.2 107.2 L466.7 109.1 L467.2 111.4 L467.7 114.2 L468.2 117.1 L468.7 120.2 L469.2 123.1 L469.7 125.9 L470.2 128.2 L470.7 130.1 L471.2 131.4 L471.7 132.1 L472.2 132.2 L472.7 131.7 L473.2 130.6 L473.7 129.0 L474.2 127.0 L474.7 124.8 L475.2 122.4 L475.7 119.9 L476.2 117.5 L476.7 115.2 L477.2 113.1 L477.7 111.2 L478.2 109.5 L478.7 108.1 L479.2 106.8 L479.7 105.6 L480.3 104.4 L480.8 103.2 L481.3 101.9 L481.8 100.5 L482.3 98.8 L482.8 96.9 L483.3 94.8 L483.8 92.5 L484.3 90.1 L484.8 87.6 L485.3 85.2 L485.8 83.0 L486.3 81.0 L486.8 79.4 L487.3 78.3 L487.8 77.8 L488.3 77.9 L488.8 78.6 L489.3 79.9 L489.8 81.8 L490.3 84.1 L490.8 86.9 L491.3 89.8 L491.8 92.9 L492.3 95.8 L492.8 98.6 L493.3 100.9 L493.8 102.8 L494.3 104.1 L494.8 104.8 L495.3 104.8 L495.8 104.3 L496.3 103.1 L496.8 101.5 L497.3 99.5 L497.8 97.2 L498.3 94.9 L498.8 92.7 L499.3 90.7 L499.8 89.0 L500.3 87.7 L500.8 87.0 L501.3 86.8 L501.8 87.1 L502.3 88.0 L502.8 89.4 L503.3 91.1 L503.8 93.2 L504.3 95.4 L504.8 97.8 L505.3 100.1 L505.8 102.3 L506.3 104.4 L506.8 106.2 L507.3 107.8 L507.8 109.1 L508.3 110.3 L508.8 111.4 L509.3 112.3 L509.8 113.3 L510.3 114.3 L510.8 115.5 L511.3 116.8 L511.8 118.4 L512.3 120.3 L512.8 122.3 L513.3 124.5 L513.8 126.8 L514.3 129.1 L514.8 131.3 L515.3 133.2 L515.8 134.8 L516.3 136.0 L516.8 136.6 L517.3 136.6 L517.8 135.9 L518.3 134.6 L518.8 132.5 L519.3 129.9 L519.8 126.8 L520.4 123.4 L520.9 119.7 L521.4 115.9 L521.9 112.2 L522.4 108.8 L522.9 105.7 L523.4 103.2 L523.9 101.2 L524.4 99.9 L524.9 99.2 L525.4 99.2 L525.9 99.8 L526.4 100.8 L526.9 102.3 L527.4 103.9 L527.9 105.7 L528.4 107.4 L528.9 109.0 L529.4 110.3 L529.9 111.1 L530.4 111.6 L530.9 111.6 L531.4 111.1 L531.9 110.2 L532.4 108.9 L532.9 107.3 L533.4 105.5 L533.9 103.7 L534.4 101.8 L534.9 100.0 L535.4 98.4 L535.9 96.9 L536.4 95.8 L536.9 94.8 L537.4 94.1 L537.9 93.6 L538.4 93.1 L538.9 92.7 L539.4 92.3 L539.9 91.7 L540.4 91.0 L540.9 90.0 L541.4 88.7 L541.9 87.2 L542.4 85.5 L542.9 83.6 L543.4 81.7 L543.9 79.7 L544.4 77.9 L544.9 76.3 L545.4 75.2 L545.9 74.5 L546.4 74.4 L546.9 75.0 L547.4 76.2 L547.9 78.2 L548.4 80.8 L548.9 84.1 L549.4 87.8 L549.9 91.8 L550.4 96.1 L550.9 100.4 L551.4 104.6 L551.9 108.5 L552.4 112.0 L552.9 115.0 L553.4 117.3 L553.9 119.0 L554.4 119.9 L554.9 120.3 L555.4 120.0 L555.9 119.2 L556.4 118.1 L556.9 116.6 L557.4 115.1 L557.9 113.5 L558.4 112.1 L558.9 111.0 L559.4 110.1 L559.9 109.6 L560.5 109.5 L561.0 109.8 L561.5 110.4 L562.0 111.3 L562.5 112.3 L563.0 113.5 L563.5 114.7 L564.0 115.8 L564.5 116.7 L565.0 117.5 L565.5 118.0 L566.0 118.3 L566.5 118.3 L567.0 118.1 L567.5 117.8 L568.0 117.4 L568.5 117.1 L569.0 116.8 L569.5 116.8 L570.0 117.0 L570.5 117.5 L571.0 118.3 L571.5 119.4 L572.0 120.8 L572.5 122.3 L573.0 124.0 L573.5 125.7 L574.0 127.2 L574.5 128.4 L575.0 129.2 L575.5 129.6 L576.0 129.3 L576.5 128.3 L577.0 126.7 L577.5 124.4 L578.0 121.4 L578.5 117.8 L579.0 113.8 L579.5 109.5 L580.0 105.0" style="fill:none;stroke:var(--muted);stroke-width:2"/>
<text x="480" y="160" text-anchor="middle" font-size="12" font-weight="600" style="fill:var(--muted)">what you actually record</text>
<line x1="480" y1="170" x2="480" y2="205" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="490" y="192" text-anchor="start" font-size="11" font-weight="600" style="fill:var(--muted)">Fourier transform</text>
<line x1="380" y1="285" x2="580" y2="285" style="stroke:var(--muted);stroke-width:1.5"/>
<rect x="415.0" y="225.0" width="10" height="60.0" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:1.5"/>
<rect x="475.0" y="249.0" width="10" height="36.0" style="fill:var(--green-soft);stroke:var(--green);stroke-width:1.5"/>
<rect x="545.0" y="264.0" width="10" height="21.0" style="fill:var(--red-soft);stroke:var(--red);stroke-width:1.5"/>
<text x="480" y="303" text-anchor="middle" font-size="11" font-weight="400" style="fill:var(--muted)">frequency</text>
<text x="170" y="285" text-anchor="middle" font-size="12" font-weight="600" style="fill:var(--muted)">the spectrum: which notes, how loud</text>
<line x1="300" y1="280" x2="370" y2="270" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5" stroke-dasharray="5 4"/>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">A signal is a chord. The Fourier transform tells you which notes are in it and how loud each is.</figcaption>
</figure>

The **Fourier transform** goes from the wiggly curve to the list of notes: for each frequency, how much of it is in the signal (amplitude) and when its peaks happen (phase). The **inverse transform** goes back. Nothing is lost; it's the same information, written in a different alphabet.

Why would you want the other alphabet? Because many things that are messy in time are simple in frequency. Noise spreads thinly over all frequencies while a signal concentrates in a few. A blur is a complicated averaging in space but just a multiplication in frequency. A vibrating bridge has a handful of natural frequencies. Choosing the right alphabet turns hard problems into easy ones, and that is the theme of this whole series.

## The math, for sampled signals

Computers don't store continuous curves, they store samples: $x_0, x_1, \dots, x_{N-1}$. The **discrete Fourier transform** (DFT) is

$$X_k = \sum_{n=0}^{N-1} x_n\, e^{-2\pi i\, kn/N}, \qquad k = 0, 1, \dots, N-1.$$

That complex exponential is just a compact way of writing a cosine and a sine together, thanks to Euler's formula $e^{i\theta} = \cos\theta + i\sin\theta$. So $X_k$ measures how much the signal looks like a wave that completes $k$ cycles over the whole record. Its magnitude $|X_k|$ is the amplitude of that note and its angle is the phase.

The inverse is almost the same formula:

$$x_n = \frac{1}{N}\sum_{k=0}^{N-1} X_k\, e^{+2\pi i\, kn/N}.$$

Here is the linear-algebra way to see why this works, which I find the most illuminating. Think of the signal as a vector $\mathbf{x} \in \mathbb{C}^N$. The vectors $\mathbf{w}_k$ with entries $e^{2\pi i kn/N}$ are **orthogonal**:

$$\langle \mathbf{w}_j, \mathbf{w}_k \rangle = \sum_{n=0}^{N-1} e^{2\pi i (k-j)n/N} = \begin{cases} N & j = k \\ 0 & j \neq k \end{cases}$$

(a geometric series whose terms go around the unit circle and cancel). So the $\mathbf{w}_k$ form a basis, and $X_k = \langle \mathbf{x}, \mathbf{w}_k\rangle$ is simply the coordinate of $\mathbf{x}$ along basis vector $k$. The Fourier transform is a change of basis, from "value at each time" to "amount of each frequency". Every trick below follows from that.

## Example: find the notes, remove the noise

I generated one second of a signal sampled 1000 times: three sine waves at 50, 120 and 200 Hz with amplitudes 1, 0.6 and 0.35, plus a lot of random noise (standard deviation 0.8, bigger than the quietest wave). In time, it looks hopeless. In frequency:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 270" role="img" aria-label="The amplitude spectrum of the noisy recording: three sharp peaks at 50, 120 and 200 hertz standing far above a low, flat noise floor" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="20" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="215" x2="80" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="80" y="234" text-anchor="middle" font-size="11" font-weight="400">0</text>
<line x1="176" y1="215" x2="176" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="176" y="234" text-anchor="middle" font-size="11" font-weight="400">100</text>
<line x1="272" y1="215" x2="272" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="272" y="234" text-anchor="middle" font-size="11" font-weight="400">200</text>
<line x1="368" y1="215" x2="368" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="368" y="234" text-anchor="middle" font-size="11" font-weight="400">300</text>
<line x1="464" y1="215" x2="464" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="464" y="234" text-anchor="middle" font-size="11" font-weight="400">400</text>
<line x1="560" y1="215" x2="560" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="560" y="234" text-anchor="middle" font-size="11" font-weight="400">500</text>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="215" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="219" text-anchor="end" font-size="11" font-weight="400">0</text>
<line x1="80" y1="170.7" x2="560" y2="170.7" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="170.7" x2="80" y2="170.7" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="174.7" text-anchor="end" font-size="11" font-weight="400">0.25</text>
<line x1="80" y1="126.4" x2="560" y2="126.4" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="126.4" x2="80" y2="126.4" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="130.4" text-anchor="end" font-size="11" font-weight="400">0.5</text>
<line x1="80" y1="82" x2="560" y2="82" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="82" x2="80" y2="82" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="86" text-anchor="end" font-size="11" font-weight="400">0.75</text>
<line x1="80" y1="37.7" x2="560" y2="37.7" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="37.7" x2="80" y2="37.7" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="41.7" text-anchor="end" font-size="11" font-weight="400">1</text>
<text x="320" y="253" text-anchor="middle" font-size="12" font-weight="400">frequency (Hz)</text>
<text x="32" y="117.5" text-anchor="middle" font-size="12" font-weight="400" transform="rotate(-90 32 117.5)">amplitude</text>
<path d="M80 201.4 L81 209.6 L81.9 210.2 L82.9 201.2 L83.8 207.9 L84.8 205.2 L85.8 203.3 L86.7 213.4 L87.7 208.2 L88.6 207.1 L89.6 202 L90.6 211.2 L91.5 207.8 L92.5 210 L93.4 207.2 L94.4 206.2 L95.4 206.7 L96.3 212.3 L97.3 211.4 L98.2 211 L99.2 207.6 L100.2 208.2 L101.1 192.3 L102.1 210.1 L103 208.8 L104 201.9 L105 210 L105.9 212.8 L106.9 205.6 L107.8 211.7 L108.8 210.8 L109.8 204.3 L110.7 203.5 L111.7 203.6 L112.6 206.6 L113.6 212 L114.6 207.9 L115.5 213.2 L116.5 209.3 L117.4 196.7 L118.4 208 L119.4 208.3 L120.3 205.2 L121.3 202.8 L122.2 204.4 L123.2 207.9 L124.2 203.8 L125.1 207.1 L126.1 205.6 L127 211.9 L128 35.3 L129 208.9 L129.9 208.5 L130.9 199.3 L131.8 214.6 L132.8 209.3 L133.8 197.5 L134.7 206.2 L135.7 203.1 L136.6 209.4 L137.6 209.8 L138.6 205.6 L139.5 204.8 L140.5 204.7 L141.4 205.3 L142.4 204.3 L143.4 202.8 L144.3 210.5 L145.3 199.4 L146.2 210.7 L147.2 204.4 L148.2 209.5 L149.1 208.6 L150.1 201.6 L151 209.7 L152 206.6 L153 210.6 L153.9 207.7 L154.9 209.5 L155.8 212.1 L156.8 205.6 L157.8 212.7 L158.7 210.1 L159.7 213.8 L160.6 203.4 L161.6 212.4 L162.6 202.3 L163.5 212.7 L164.5 213.2 L165.4 204.1 L166.4 199.3 L167.4 211.2 L168.3 205.3 L169.3 207.9 L170.2 204 L171.2 210.9 L172.2 206.7 L173.1 207.8 L174.1 214.7 L175 206 L176 213.5 L177 205.6 L177.9 203.7 L178.9 209.1 L179.8 209.4 L180.8 209.9 L181.8 204.9 L182.7 208.6 L183.7 210.1 L184.6 203.1 L185.6 207.4 L186.6 208 L187.5 205.8 L188.5 201.4 L189.4 211 L190.4 197.9 L191.4 211.2 L192.3 204.2 L193.3 208.4 L194.2 209.4 L195.2 104.7 L196.2 213.2 L197.1 195.9 L198.1 207.4 L199 203.4 L200 209.8 L201 212 L201.9 207 L202.9 213.7 L203.8 201.6 L204.8 190.8 L205.8 206.3 L206.7 204.5 L207.7 208.6 L208.6 210.5 L209.6 211.4 L210.6 208.5 L211.5 206.3 L212.5 204.8 L213.4 211.1 L214.4 207.6 L215.4 211.7 L216.3 204.7 L217.3 213 L218.2 205.8 L219.2 198.3 L220.2 202.9 L221.1 206.3 L222.1 210.6 L223 207.4 L224 212.3 L225 211.7 L225.9 204.4 L226.9 208.9 L227.8 211.5 L228.8 210.9 L229.8 207.9 L230.7 206.8 L231.7 204.8 L232.6 210.5 L233.6 210.7 L234.6 208.7 L235.5 211.2 L236.5 208.5 L237.4 208.2 L238.4 208.8 L239.4 196.1 L240.3 204.9 L241.3 206.1 L242.2 201.9 L243.2 203.2 L244.2 205.9 L245.1 207.8 L246.1 205.8 L247 203.8 L248 205.4 L249 208.3 L249.9 197.4 L250.9 209.5 L251.8 204.6 L252.8 210.5 L253.8 208.8 L254.7 203.2 L255.7 206.9 L256.6 208.1 L257.6 210.3 L258.6 213.3 L259.5 208 L260.5 208 L261.4 212.7 L262.4 205.2 L263.4 209.3 L264.3 206.9 L265.3 206.6 L266.2 207.8 L267.2 207.2 L268.2 203.2 L269.1 208.2 L270.1 212 L271 210 L272 160.3 L273 209.1 L273.9 206.8 L274.9 206.5 L275.8 213.7 L276.8 207 L277.8 204.7 L278.7 205.5 L279.7 208.1 L280.6 212.5 L281.6 201.5 L282.6 207.6 L283.5 202.9 L284.5 205.5 L285.4 210.9 L286.4 208.1 L287.4 204.1 L288.3 203.7 L289.3 204.3 L290.2 211.6 L291.2 203.6 L292.2 208.5 L293.1 207.4 L294.1 205.2 L295 209.6 L296 212.8 L297 210.3 L297.9 208.1 L298.9 208.6 L299.8 213.1 L300.8 204.2 L301.8 207.3 L302.7 210.3 L303.7 204.6 L304.6 214.3 L305.6 206.4 L306.6 205.6 L307.5 212.6 L308.5 206.9 L309.4 213.1 L310.4 203 L311.4 208.5 L312.3 203.5 L313.3 205.7 L314.2 205 L315.2 195.7 L316.2 205.9 L317.1 211.4 L318.1 209.6 L319 206.1 L320 205.8 L321 208.8 L321.9 210.8 L322.9 198.8 L323.8 204.3 L324.8 201.3 L325.8 209.2 L326.7 207.3 L327.7 209.5 L328.6 209 L329.6 209.8 L330.6 206.8 L331.5 203.7 L332.5 206.9 L333.4 213.8 L334.4 193.6 L335.4 207.7 L336.3 207.3 L337.3 209.8 L338.2 203.2 L339.2 210 L340.2 211.2 L341.1 207.4 L342.1 205.1 L343 209.4 L344 207.9 L345 202.1 L345.9 212.6 L346.9 201.7 L347.8 204.1 L348.8 205.8 L349.8 211.3 L350.7 209.6 L351.7 205.7 L352.6 213.2 L353.6 207.1 L354.6 210.3 L355.5 194.1 L356.5 206.8 L357.4 199.3 L358.4 202.4 L359.4 205.8 L360.3 214.4 L361.3 200.6 L362.2 212.2 L363.2 209.4 L364.2 207 L365.1 208.7 L366.1 211.2 L367 211.9 L368 207.3 L369 210.4 L369.9 206.4 L370.9 192.7 L371.8 206.7 L372.8 205 L373.8 208.9 L374.7 206.3 L375.7 208.3 L376.6 207.4 L377.6 214 L378.6 206.5 L379.5 197.2 L380.5 204.7 L381.4 210.1 L382.4 201.9 L383.4 206.4 L384.3 210.8 L385.3 203 L386.2 210 L387.2 205.4 L388.2 207.4 L389.1 211.5 L390.1 210.1 L391 208.9 L392 210.7 L393 208.9 L393.9 200 L394.9 209.9 L395.8 207.4 L396.8 205.4 L397.8 210.4 L398.7 200.3 L399.7 202.7 L400.6 213.7 L401.6 207.9 L402.6 206.8 L403.5 203.9 L404.5 213.1 L405.4 204.7 L406.4 203.7 L407.4 204.1 L408.3 210.4 L409.3 214 L410.2 204.2 L411.2 211.9 L412.2 205.4 L413.1 204.5 L414.1 211.5 L415 202.7 L416 210.1 L417 208.7 L417.9 203.9 L418.9 208.4 L419.8 210.4 L420.8 208.6 L421.8 209.2 L422.7 205.6 L423.7 202.4 L424.6 212 L425.6 212.9 L426.6 213.4 L427.5 213.1 L428.5 212.4 L429.4 207.6 L430.4 213.1 L431.4 205.1 L432.3 201.7 L433.3 207.8 L434.2 209.6 L435.2 208.7 L436.2 204.2 L437.1 210 L438.1 207.5 L439 204.4 L440 209.4 L441 212.3 L441.9 211.3 L442.9 204.3 L443.8 203.2 L444.8 204.9 L445.8 211.8 L446.7 205.3 L447.7 204.9 L448.6 200.4 L449.6 204.6 L450.6 205.7 L451.5 206 L452.5 207.8 L453.4 209.9 L454.4 213.1 L455.4 212 L456.3 204.1 L457.3 200 L458.2 211 L459.2 210.9 L460.2 210 L461.1 207.4 L462.1 206.7 L463 206.6 L464 195 L465 208.6 L465.9 206.8 L466.9 208.4 L467.8 209.5 L468.8 200.1 L469.8 201.9 L470.7 201.1 L471.7 205.6 L472.6 210 L473.6 209.9 L474.6 211.3 L475.5 203.9 L476.5 213 L477.4 204.6 L478.4 208.1 L479.4 202.5 L480.3 205.8 L481.3 202.1 L482.2 208.7 L483.2 207 L484.2 200.9 L485.1 212.2 L486.1 208.3 L487 208.4 L488 204.9 L489 212.4 L489.9 211.2 L490.9 210.7 L491.8 199.6 L492.8 206.7 L493.8 208 L494.7 213.8 L495.7 212.9 L496.6 206.1 L497.6 213.1 L498.6 208.2 L499.5 205.2 L500.5 210.6 L501.4 211.1 L502.4 209.6 L503.4 202.3 L504.3 212.2 L505.3 204.9 L506.2 210.8 L507.2 209.6 L508.2 200.7 L509.1 208.8 L510.1 206.8 L511 210 L512 201.2 L513 208.7 L513.9 206.7 L514.9 212.5 L515.8 201.7 L516.8 211.2 L517.8 208.1 L518.7 209.7 L519.7 212.7 L520.6 212.4 L521.6 204.9 L522.6 214 L523.5 211.3 L524.5 205.5 L525.4 207.8 L526.4 205.2 L527.4 203.1 L528.3 200.8 L529.3 210.1 L530.2 196.3 L531.2 211.8 L532.2 206.1 L533.1 213.4 L534.1 201.1 L535 210.2 L536 206.8 L537 211.7 L537.9 200.7 L538.9 204.7 L539.8 210.5 L540.8 210.3 L541.8 206 L542.7 209.5 L543.7 204.6 L544.6 199.2 L545.6 206.2 L546.6 212.9 L547.5 210.3 L548.5 199 L549.4 202.1 L550.4 206.4 L551.4 209.5 L552.3 208.2 L553.3 213 L554.2 207.9 L555.2 205.1 L556.2 204.3 L557.1 210.7 L558.1 210.9 L559 205.3 L560 203.7" style="fill:none;stroke:var(--green);stroke-width:1.5"/>
<text x="136" y="39.3" text-anchor="start" font-size="11" font-weight="600" style="fill:var(--green)">50 Hz</text>
<text x="203.2" y="108.7" text-anchor="start" font-size="11" font-weight="600" style="fill:var(--green)">120 Hz</text>
<text x="280" y="164.3" text-anchor="start" font-size="11" font-weight="600" style="fill:var(--green)">200 Hz</text>
<text x="416" y="170.7" text-anchor="middle" font-size="11" font-weight="400" style="fill:var(--muted)">noise floor: every frequency a little</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">The spectrum of the noisy signal. In time the noise hides everything; in frequency the three notes stick out.</figcaption>
</figure>

The three peaks come out at exactly 50, 120 and 200 Hz, with estimated amplitudes 1.01, 0.62 and 0.31. Noise, being random, has a little energy at every frequency; the signal has a lot of energy at three.

That suggests a filter: transform, keep only the three biggest coefficients, set the rest to zero, transform back.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 270" role="img" aria-label="The first tenth of a second of a noisy recording, the true signal, and the result of keeping only the three strongest frequencies, which lies almost on top of the true signal" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="20" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="215" x2="80" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="80" y="234" text-anchor="middle" font-size="11" font-weight="400">0</text>
<line x1="200" y1="215" x2="200" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="200" y="234" text-anchor="middle" font-size="11" font-weight="400">0.025</text>
<line x1="320" y1="215" x2="320" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="320" y="234" text-anchor="middle" font-size="11" font-weight="400">0.05</text>
<line x1="440" y1="215" x2="440" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="440" y="234" text-anchor="middle" font-size="11" font-weight="400">0.075</text>
<line x1="560" y1="215" x2="560" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="560" y="234" text-anchor="middle" font-size="11" font-weight="400">0.1</text>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="215" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="219" text-anchor="end" font-size="11" font-weight="400">-4</text>
<line x1="80" y1="166.2" x2="560" y2="166.2" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="166.2" x2="80" y2="166.2" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="170.2" text-anchor="end" font-size="11" font-weight="400">-2</text>
<line x1="80" y1="117.5" x2="560" y2="117.5" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="117.5" x2="80" y2="117.5" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="121.5" text-anchor="end" font-size="11" font-weight="400">0</text>
<line x1="80" y1="68.8" x2="560" y2="68.8" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="68.8" x2="80" y2="68.8" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="72.8" text-anchor="end" font-size="11" font-weight="400">2</text>
<line x1="80" y1="20" x2="560" y2="20" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="20" x2="80" y2="20" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="24" text-anchor="end" font-size="11" font-weight="400">4</text>
<text x="320" y="253" text-anchor="middle" font-size="12" font-weight="400">time (seconds)</text>
<text x="32" y="117.5" text-anchor="middle" font-size="12" font-weight="400" transform="rotate(-90 32 117.5)">signal</text>
<path d="M80 115 L84.8 94.4 L89.6 71.1 L94.4 89.5 L99.2 111 L104 94.7 L108.8 75.1 L113.6 86.6 L118.4 125.5 L123.2 135.7 L128 115.7 L132.8 102.9 L137.6 166.8 L142.4 151.9 L147.2 186.3 L152 170.1 L156.8 150.2 L161.6 134.7 L166.4 116.5 L171.2 98.5 L176 111.4 L180.8 77 L185.6 122.4 L190.4 110.5 L195.2 94.8 L200 91.3 L204.8 90.7 L209.6 96.1 L214.4 105.8 L219.2 112 L224 145.8 L228.8 135.4 L233.6 142.3 L238.4 135.3 L243.2 137.6 L248 121 L252.8 132.1 L257.6 129.3 L262.4 126.9 L267.2 117.3 L272 156 L276.8 79.4 L281.6 68.3 L286.4 75.2 L291.2 82.9 L296 90.7 L300.8 59.6 L305.6 65.8 L310.4 87.7 L315.2 102.4 L320 110.5 L324.8 130.5 L329.6 112.3 L334.4 118.2 L339.2 172.1 L344 142.8 L348.8 138.6 L353.6 131 L358.4 163.6 L363.2 139 L368 112.1 L372.8 111.4 L377.6 58.9 L382.4 117.8 L387.2 109.2 L392 112.1 L396.8 62.4 L401.6 63.4 L406.4 83.5 L411.2 146.7 L416 107.9 L420.8 105.4 L425.6 118.5 L430.4 168.9 L435.2 123.3 L440 167.6 L444.8 135.5 L449.6 99.4 L454.4 124.6 L459.2 92.3 L464 122.4 L468.8 128.6 L473.6 117.9 L478.4 127.7 L483.2 120.3 L488 66.9 L492.8 61.6 L497.6 62.1 L502.4 128.3 L507.2 98.4 L512 137 L516.8 93.3 L521.6 131.6 L526.4 144.2 L531.2 129.6 L536 113.2 L540.8 131.3 L545.6 154.9 L550.4 177.6 L555.2 170.5" style="fill:none;stroke:var(--muted);stroke-width:1"/>
<path d="M80 117.5 L84.8 91.8 L89.6 83.6 L94.4 91.5 L99.2 100.6 L104 101.7 L108.8 100.6 L113.6 105.1 L118.4 111.8 L123.2 111 L128 103.6 L132.8 103.7 L137.6 121.4 L142.4 147.6 L147.2 162 L152 155.8 L156.8 139.6 L161.6 128.6 L166.4 124.5 L171.2 118.8 L176 108.9 L180.8 103.7 L185.6 109.4 L190.4 117.4 L195.2 112.4 L200 93.1 L204.8 76.2 L209.6 78.2 L214.4 96.9 L219.2 116.2 L224 126.1 L228.8 131.3 L233.6 139.2 L238.4 145.9 L243.2 141.8 L248 128 L252.8 119.3 L257.6 126.8 L262.4 142.2 L267.2 146.4 L272 131.4 L276.8 108.9 L281.6 94.5 L286.4 90.4 L291.2 88.1 L296 84.5 L300.8 88 L305.6 104 L310.4 122.8 L315.2 128.1 L320 117.5 L324.8 106.9 L329.6 112.2 L334.4 131 L339.2 147 L344 150.5 L348.8 146.9 L353.6 144.6 L358.4 140.5 L363.2 126.1 L368 103.6 L372.8 88.6 L377.6 92.8 L382.4 108.2 L387.2 115.7 L392 107 L396.8 93.2 L401.6 89.1 L406.4 95.8 L411.2 103.7 L416 108.9 L420.8 118.8 L425.6 138.1 L430.4 156.8 L435.2 158.8 L440 141.9 L444.8 122.6 L449.6 117.6 L454.4 125.6 L459.2 131.3 L464 126.1 L468.8 116.2 L473.6 110.5 L478.4 106.4 L483.2 95.4 L488 79.2 L492.8 73 L497.6 87.4 L502.4 113.6 L507.2 131.3 L512 131.4 L516.8 124 L521.6 123.2 L526.4 129.9 L531.2 134.4 L536 133.3 L540.8 134.4 L545.6 143.5 L550.4 151.4 L555.2 143.2" style="fill:none;stroke:var(--blue);stroke-width:2.5"/>
<path d="M80 116.6 L84.8 91.7 L89.6 83.4 L94.4 90.8 L99.2 100.2 L104 102.5 L108.8 101.9 L113.6 105.3 L118.4 110.2 L123.2 108.9 L128 102.8 L132.8 104.7 L137.6 122.8 L142.4 148.3 L147.2 162.3 L152 156.4 L156.8 140.3 L161.6 128.4 L166.4 123.1 L171.2 117.6 L176 109.4 L180.8 105.6 L185.6 110.8 L190.4 117 L195.2 110.9 L200 91.9 L204.8 75.8 L209.6 77.9 L214.4 96.3 L219.2 116 L224 127.2 L228.8 133 L233.6 139.8 L238.4 144.7 L243.2 140.1 L248 127.6 L252.8 120.6 L257.6 128.3 L262.4 142.9 L267.2 146.4 L272 131.7 L276.8 109.2 L281.6 93.9 L286.4 88.6 L291.2 86.5 L296 84.7 L300.8 89.7 L305.6 105.3 L310.4 122.4 L315.2 126.7 L320 116.6 L324.8 106.9 L329.6 112.4 L334.4 130.8 L339.2 147.2 L344 151.9 L348.8 148.9 L353.6 145.3 L358.4 139.3 L363.2 124.2 L368 102.9 L372.8 89.4 L377.6 93.8 L382.4 108.3 L387.2 115.3 L392 106.9 L396.8 93.3 L401.6 88.4 L406.4 94.1 L411.2 102.3 L416 109.4 L420.8 120.8 L425.6 139.8 L430.4 156.9 L435.2 157.9 L440 141.3 L444.8 122.8 L449.6 117.9 L454.4 125.4 L459.2 131.3 L464 127.2 L468.8 117.8 L473.6 110.8 L478.4 104.8 L483.2 93.1 L488 78.1 L492.8 73.5 L497.6 88.3 L502.4 113.8 L507.2 131.1 L512 131.6 L516.8 124.5 L521.6 122.9 L526.4 128.6 L531.2 133.5 L536 134.1 L540.8 136.7 L545.6 145.3 L550.4 151.5 L555.2 142" style="fill:none;stroke:var(--red);stroke-width:2" stroke-dasharray="5 4"/>
<line x1="92" y1="14" x2="114" y2="14" style="stroke:var(--muted);stroke-width:2.5"/>
<text x="120" y="18" text-anchor="start" font-size="11" font-weight="400">noisy recording</text>
<line x1="242" y1="14" x2="264" y2="14" style="stroke:var(--blue);stroke-width:2.5"/>
<text x="270" y="18" text-anchor="start" font-size="11" font-weight="400">true signal</text>
<line x1="392" y1="14" x2="414" y2="14" style="stroke:var(--red);stroke-width:2.5" stroke-dasharray="5 4"/>
<text x="420" y="18" text-anchor="start" font-size="11" font-weight="400">after keeping 3 frequencies</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Noise spreads over all frequencies; the signal lives in three. Keeping only those three lifts the signal-to-noise ratio from 0.8 dB to about 26 dB.</figcaption>
</figure>

The signal-to-noise ratio goes from 0.8 dB to about 26 dB, roughly a 400-fold reduction in noise power. Real denoisers are subtler (they don't know there are exactly three notes) but the principle is the same, and it's the principle behind **compression** too. JPEG cuts an image into 8×8 blocks, takes a cousin of the Fourier transform (the discrete cosine transform), and throws away the small high-frequency coefficients your eye barely notices. MP3 does the same for sound, using a model of which frequencies your ear can't hear.

## The convolution theorem: why engineers love this

Many physical processes are **convolutions**: each output value is a weighted average of nearby input values, with the same weights everywhere. Blurring a photo, echo in a room, a smoothing filter, the response of a circuit, the spread of a drop of ink. Written out,

$$(f * g)_n = \sum_m f_m\, g_{n-m}.$$

That costs $N$ multiplications per output, $N^2$ in total. The **convolution theorem** says

$$\mathcal{F}(f * g) = \mathcal{F}(f)\cdot\mathcal{F}(g),$$

convolution in time becomes plain multiplication, frequency by frequency. The proof is a two-line substitution, and the reason is that sine waves are the eigenvectors of every shift-invariant operation: shifting a sine wave just changes its phase. So in the Fourier basis, every such operation is diagonal.

This is why you can sharpen a blurred photo (divide by the blur's transform, carefully), why the equations of heat and waves become simple in frequency (Fourier's original motivation), and why convolutional neural networks on large inputs are sometimes computed through FFTs.

## The FFT: the algorithm that made it practical

Computing the DFT straight from the formula takes $N^2$ multiplications. For one second of CD audio, $N = 44{,}100$, that's about two billion. For a 1000×1000 image you need it in two dimensions. In 1965 James Cooley and John Tukey published the **fast Fourier transform**, which does the same job in about $N \log_2 N$ operations. (Gauss had found essentially the same trick around 1805 for computing asteroid orbits, but never published it in a form people noticed.)

The trick is divide and conquer. Split the sum into even and odd samples:

$$X_k = \underbrace{\sum_{m} x_{2m}\, e^{-2\pi i\, km/(N/2)}}_{E_k:\ \text{DFT of even samples}} + e^{-2\pi i k/N} \underbrace{\sum_{m} x_{2m+1}\, e^{-2\pi i\, km/(N/2)}}_{O_k:\ \text{DFT of odd samples}}.$$

Two DFTs of half the size. And because $E_k$ and $O_k$ repeat with period $N/2$, while the twiddle factor $e^{-2\pi i k/N}$ just flips sign after $N/2$:

$$X_k = E_k + e^{-2\pi i k/N} O_k, \qquad X_{k+N/2} = E_k - e^{-2\pi i k/N} O_k.$$

Each half-size problem splits again, $\log_2 N$ times, and each level costs about $N$ operations. Hence $N\log_2 N$.

| $N$ | $N^2$ | $N \log_2 N$ | speed-up |
|---|---|---|---|
| 1,000 | $10^6$ | $10^4$ | 100× |
| 1,000,000 | $10^{12}$ | $2\times 10^7$ | 50,000× |
| 1,000,000,000 | $10^{18}$ | $3 \times 10^{10}$ | 33 million× |

On my laptop, at $N = 2048$, the textbook DFT took about 130 ms and NumPy's FFT about 17 µs, a 7,600× difference, and the gap keeps growing with $N$. A billion-point problem that would take centuries the slow way takes seconds. The FFT is regularly listed among the most important algorithms of the 20th century, and this table is why.

## Two things to be careful about

**Aliasing.** If you sample at rate $f_s$, you can only see frequencies up to $f_s/2$, the **Nyquist frequency**. Anything faster masquerades as a slower frequency, like a car wheel that seems to spin backwards in a film. That's why audio is sampled at 44.1 kHz: humans hear up to about 20 kHz, and $2\times 20 = 40$, plus a margin. Before sampling, you must filter out what's above Nyquist, or it pollutes everything below.

**Uncertainty.** A signal can't be sharply localized in both time and frequency. A short click contains almost all frequencies; a pure tone must last a long time. Precisely, the spreads satisfy

$$\Delta t \cdot \Delta f \ge \frac{1}{4\pi},$$

the same mathematics as Heisenberg's uncertainty principle in quantum mechanics (where position and momentum are a Fourier pair). In practice: to tell apart two frequencies 1 Hz apart, you need to listen for about a second. When you need both "when" and "which frequency", you use short windows (the spectrogram) or wavelets, which trade the two off on purpose.

## Where you'll meet it

A partial list, to show how far one change of basis reaches:

- **Medical imaging.** An MRI scanner doesn't take a picture. It measures the 2D Fourier transform of the tissue directly ("k-space"), and an inverse FFT produces the image.
- **Communications.** 4G, 5G and Wi-Fi use OFDM, which sends data on thousands of narrow frequency channels at once, created and decoded with FFTs.
- **Physics and engineering.** Solving heat, wave and Schrödinger equations; finding the vibration modes of structures; spectroscopy, where each chemical has a frequency fingerprint.
- **Fast arithmetic.** Multiplying two $N$-digit numbers or polynomials is a convolution of their coefficients, so FFTs give near-linear multiplication. That is used for computing billions of digits of $\pi$ and in some cryptography.
- **Machine learning.** Position encodings in transformers use sines and cosines of many frequencies, and some long-sequence models are built around FFT convolutions.

## What I take from this

**Fourier = change of basis.** Sine waves are an orthogonal basis; the transform reads off coordinates. Nothing is lost.

**Choose the basis where your problem is simple.** Shift-invariant operations (blur, echo, filters, heat flow) become multiplication in the frequency basis.

**The FFT made it usable.** $N^2 \to N\log N$ turns impossible computations into instant ones.

**Respect Nyquist and uncertainty.** Sample fast enough, and know you can't pin down time and frequency at once.

Next post: a different change of basis, one that adapts to the data instead of being fixed in advance. The singular value decomposition.

<p class="code-note"><span class="code-tag">Code</span> The noisy chord, the spectrum, the filter, a check that the FFT matches the textbook DFT, and the timing comparison are in <a href="https://github.com/tqdpham96/blog/blob/main/code/m01_fourier.py"><code>m01_fourier.py</code></a>. Timings depend on your machine.</p>

**References**

1. Fourier, J. (1822). *Théorie analytique de la chaleur*. Paris: Firmin Didot.
2. Cooley, J. W., & Tukey, J. W. (1965). An algorithm for the machine calculation of complex Fourier series. *Mathematics of Computation*, 19(90), 297-301.
3. Heideman, M. T., Johnson, D. H., & Burrus, C. S. (1984). Gauss and the history of the fast Fourier transform. *IEEE ASSP Magazine*, 1(4), 14-21.
4. Strang, G. (1994). Wavelets. *American Scientist*, 82(3), 250-255. (And his *Introduction to Linear Algebra*, chapter on the Fourier matrix.)
5. Shannon, C. E. (1949). Communication in the presence of noise. *Proceedings of the IRE*, 37(1), 10-21. (The sampling theorem.)
6. Wallace, G. K. (1992). The JPEG still picture compression standard. *IEEE Transactions on Consumer Electronics*, 38(1), xviii-xxxiv.
7. Bracewell, R. N. (2000). *The Fourier Transform and Its Applications* (3rd ed.). McGraw-Hill.
8. Dongarra, J., & Sullivan, F. (2000). Guest editors' introduction: The top 10 algorithms. *Computing in Science & Engineering*, 2(1), 22-23.
