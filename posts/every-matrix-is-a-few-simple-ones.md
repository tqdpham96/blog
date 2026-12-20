[category]: <> (Math)
[date]: <> (2025/04/16)
[title]: <> (SVD and PCA (Every matrix is a few simple ones added up))
[pandoc]: <> (--mathjax)

In the [last post](https://tqdpham96.github.io/blog/general/2025/01/15/every-signal-is-a-chord.html) the trick was to rewrite a signal in a better basis, sine waves, where the important part takes only a few numbers. The catch is that the sine basis is fixed in advance. It's great for sound, decent for images, and useless for, say, a table of which customers bought which products.

The **singular value decomposition** (SVD) finds the best basis *for your particular data*. It's the most useful fact in linear algebra, as far as I'm concerned, and you meet it under a dozen names: principal component analysis in statistics, latent semantic analysis in search, proper orthogonal decomposition in fluid dynamics, empirical orthogonal functions in climate science, the Karhunen–Loève transform in signal processing, low-rank adaptation (LoRA) when fine-tuning language models. All the same idea.

## What any matrix does to a circle

Take any matrix $A$ (2×2, to draw it) and apply it to every point on a unit circle. You always get an ellipse. That means $A$ can always be described in three steps: rotate, stretch along two perpendicular axes, rotate again.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 175" role="img" aria-label="A unit circle is rotated, then stretched into an ellipse along two perpendicular axes, then rotated again. Any matrix acts on the plane this way" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<path d="M110.0 85.0 L109.9 81.8 L109.5 78.7 L108.9 75.5 L108.0 72.5 L106.9 69.5 L105.5 66.6 L104.0 63.9 L102.2 61.2 L100.2 58.8 L98.0 56.4 L95.6 54.3 L93.1 52.4 L90.5 50.6 L87.7 49.1 L84.8 47.8 L81.8 46.8 L78.7 46.0 L75.5 45.4 L72.4 45.1 L69.2 45.0 L66.0 45.2 L62.9 45.6 L59.8 46.3 L56.7 47.3 L53.8 48.4 L50.9 49.8 L48.2 51.5 L45.6 53.3 L43.2 55.3 L40.9 57.6 L38.8 60.0 L36.9 62.5 L35.2 65.2 L33.8 68.1 L32.5 71.0 L31.5 74.0 L30.8 77.1 L30.3 80.2 L30.0 83.4 L30.0 86.6 L30.3 89.8 L30.8 92.9 L31.5 96.0 L32.5 99.0 L33.8 101.9 L35.2 104.8 L36.9 107.5 L38.8 110.0 L40.9 112.4 L43.2 114.7 L45.6 116.7 L48.2 118.5 L50.9 120.2 L53.8 121.6 L56.7 122.7 L59.8 123.7 L62.9 124.4 L66.0 124.8 L69.2 125.0 L72.4 124.9 L75.5 124.6 L78.7 124.0 L81.8 123.2 L84.8 122.2 L87.7 120.9 L90.5 119.4 L93.1 117.6 L95.6 115.7 L98.0 113.6 L100.2 111.2 L102.2 108.8 L104.0 106.1 L105.5 103.4 L106.9 100.5 L108.0 97.5 L108.9 94.5 L109.5 91.3 L109.9 88.2 L110.0 85.0 Z" style="fill:none;stroke:var(--muted);stroke-width:2.5"/>
<line x1="70" y1="85" x2="110" y2="85" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="70" y="160" text-anchor="middle" font-size="12" font-weight="600">unit circle</text>
<path d="M253.0 62.4 L251.1 59.9 L249.0 57.5 L246.7 55.3 L244.3 53.2 L241.7 51.4 L239.0 49.8 L236.1 48.4 L233.1 47.2 L230.1 46.3 L227.0 45.6 L223.8 45.2 L220.7 45.0 L217.5 45.1 L214.3 45.4 L211.2 46.0 L208.1 46.8 L205.1 47.9 L202.2 49.2 L199.4 50.7 L196.8 52.4 L194.2 54.4 L191.9 56.5 L189.7 58.9 L187.7 61.3 L186.0 64.0 L184.4 66.8 L183.1 69.6 L182.0 72.6 L181.1 75.7 L180.5 78.8 L180.1 82.0 L180.0 85.1 L180.1 88.3 L180.5 91.5 L181.2 94.6 L182.1 97.6 L183.2 100.6 L184.5 103.5 L186.1 106.3 L187.9 108.9 L189.9 111.4 L192.1 113.7 L194.5 115.8 L197.0 117.7 L199.7 119.4 L202.5 121.0 L205.4 122.2 L208.4 123.3 L211.5 124.1 L214.6 124.6 L217.8 124.9 L220.9 125.0 L224.1 124.8 L227.3 124.3 L230.4 123.6 L233.4 122.7 L236.3 121.5 L239.2 120.1 L241.9 118.5 L244.5 116.6 L246.9 114.6 L249.2 112.3 L251.3 109.9 L253.2 107.4 L254.8 104.6 L256.3 101.8 L257.5 98.9 L258.5 95.9 L259.2 92.8 L259.7 89.6 L260.0 86.5 L260.0 83.3 L259.7 80.1 L259.2 77.0 L258.4 73.9 L257.4 70.9 L256.2 67.9 L254.7 65.1 L253.0 62.4 Z" style="fill:var(--blue-soft);stroke:var(--blue);stroke-width:2.5"/>
<line x1="220" y1="85" x2="253" y2="62.4" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="220" y="160" text-anchor="middle" font-size="12" font-weight="600">rotate (V transposed)</text>
<line x1="132" y1="85" x2="158" y2="85" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<path d="M422.8 73.7 L419.8 72.4 L416.4 71.2 L412.8 70.1 L408.9 69.1 L404.7 68.2 L400.3 67.4 L395.7 66.7 L391.0 66.1 L386.1 65.6 L381.2 65.3 L376.1 65.1 L371.0 65.0 L366.0 65.0 L360.9 65.2 L355.9 65.5 L351.0 65.9 L346.2 66.4 L341.5 67.1 L337.1 67.8 L332.8 68.7 L328.8 69.7 L325.0 70.8 L321.6 71.9 L318.4 73.2 L315.5 74.5 L313.0 75.9 L310.9 77.3 L309.1 78.8 L307.8 80.3 L306.8 81.9 L306.2 83.5 L306.0 85.1 L306.2 86.7 L306.8 88.2 L307.9 89.8 L309.3 91.3 L311.1 92.8 L313.3 94.2 L315.8 95.6 L318.7 96.9 L321.9 98.2 L325.4 99.3 L329.1 100.4 L333.2 101.4 L337.5 102.2 L341.9 103.0 L346.6 103.6 L351.4 104.1 L356.3 104.5 L361.3 104.8 L366.4 105.0 L371.5 105.0 L376.6 104.9 L381.6 104.7 L386.6 104.3 L391.4 103.8 L396.2 103.3 L400.7 102.5 L405.1 101.7 L409.2 100.8 L413.1 99.8 L416.7 98.7 L420.1 97.5 L423.1 96.2 L425.7 94.8 L428.1 93.4 L430.0 91.9 L431.6 90.4 L432.8 88.9 L433.6 87.3 L434.0 85.7 L433.9 84.1 L433.5 82.6 L432.7 81.0 L431.5 79.4 L429.9 77.9 L427.9 76.5 L425.5 75.1 L422.8 73.7 Z" style="fill:var(--green-soft);stroke:var(--green);stroke-width:2.5"/>
<line x1="370" y1="85" x2="422.8" y2="73.7" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="370" y="160" text-anchor="middle" font-size="12" font-weight="600">stretch (Sigma)</text>
<line x1="282" y1="85" x2="308" y2="85" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<path d="M573.0 95.2 L570.7 92.8 L568.1 90.4 L565.2 88.0 L562.0 85.5 L558.5 83.0 L554.8 80.6 L550.8 78.2 L546.7 75.8 L542.4 73.5 L538.0 71.2 L533.4 69.1 L528.8 67.0 L524.1 65.0 L519.3 63.2 L514.6 61.5 L509.9 60.0 L505.3 58.6 L500.8 57.4 L496.4 56.4 L492.1 55.5 L488.0 54.9 L484.1 54.4 L480.5 54.1 L477.1 54.0 L473.9 54.1 L471.1 54.4 L468.6 54.9 L466.4 55.6 L464.5 56.5 L463.0 57.5 L461.8 58.7 L461.0 60.1 L460.6 61.7 L460.6 63.4 L460.9 65.2 L461.6 67.2 L462.7 69.2 L464.1 71.4 L465.9 73.7 L468.1 76.0 L470.5 78.4 L473.3 80.8 L476.4 83.3 L479.7 85.7 L483.3 88.2 L487.2 90.6 L491.2 93.0 L495.4 95.4 L499.8 97.7 L504.3 99.9 L508.9 102.0 L513.6 104.0 L518.3 105.9 L523.0 107.6 L527.7 109.2 L532.4 110.7 L537.0 112.0 L541.5 113.1 L545.8 114.1 L550.0 114.8 L554.0 115.4 L557.7 115.8 L561.3 116.0 L564.5 116.0 L567.5 115.8 L570.2 115.4 L572.6 114.8 L574.6 114.0 L576.3 113.0 L577.7 111.9 L578.6 110.6 L579.2 109.1 L579.5 107.5 L579.3 105.7 L578.8 103.8 L577.9 101.8 L576.6 99.7 L575.0 97.5 L573.0 95.2 Z" style="fill:var(--red-soft);stroke:var(--red);stroke-width:2.5"/>
<line x1="520" y1="85" x2="573" y2="95.2" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="520" y="160" text-anchor="middle" font-size="12" font-weight="600">rotate (U)</text>
<line x1="432" y1="85" x2="458" y2="85" marker-end="url(#ah)" style="stroke:var(--muted);stroke-width:1.5"/>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">What every matrix does to a circle: rotate, stretch along perpendicular axes, rotate. The stretch factors are the singular values.</figcaption>
</figure>

In symbols, for any $m\times n$ matrix:

$$A = U\,\Sigma\,V^{\top},$$

where $U$ ($m\times m$) and $V$ ($n\times n$) are orthogonal (rotations, maybe with a reflection) and $\Sigma$ is diagonal with non-negative entries $\sigma_1 \ge \sigma_2 \ge \dots \ge 0$, the **singular values**. This works for every matrix: not just square ones, not just symmetric ones, not just invertible ones. That universality is why it's everywhere.

Multiply out the product and you get a second, more useful reading:

$$A = \sigma_1\, \mathbf{u}_1 \mathbf{v}_1^{\top} + \sigma_2\, \mathbf{u}_2 \mathbf{v}_2^{\top} + \dots + \sigma_r\, \mathbf{u}_r \mathbf{v}_r^{\top}.$$

Each term $\mathbf{u}_i\mathbf{v}_i^\top$ is a **rank-one** matrix: a column times a row, the simplest possible matrix, where every row is a multiple of the same pattern. So *any matrix is a weighted sum of simple ones*, sorted from most important to least. The weights are the singular values.

Where do they come from? Look at $A^\top A$. It is symmetric, so it has orthogonal eigenvectors, and

$$A^\top A = V\,\Sigma^\top\Sigma\, V^\top,$$

so the $\mathbf{v}_i$ are the eigenvectors of $A^\top A$ and $\sigma_i^2$ its eigenvalues. Similarly the $\mathbf{u}_i$ are eigenvectors of $AA^\top$. (Numerical libraries don't actually compute it this way, because forming $A^\top A$ squares the condition number and loses precision; they use cleverer orthogonal transformations. But it's the right way to think about it.)

## Keep the big pieces: Eckart–Young

Now the reason the SVD is useful. If you want the best approximation of $A$ using only rank $k$, meaning $k$ simple pieces, the answer is just to keep the first $k$ terms:

$$A_k = \sum_{i=1}^{k} \sigma_i\, \mathbf{u}_i\mathbf{v}_i^\top, \qquad \|A - A_k\|_F^2 = \sum_{i>k}\sigma_i^2 = \min_{\operatorname{rank}(B)\le k} \|A - B\|_F^2.$$

This is the **Eckart–Young theorem** (1936). "Best" here is in the sum-of-squared-errors sense (the Frobenius norm), and also in the worst-direction sense (the spectral norm, where the error is $\sigma_{k+1}$). No cleverer rank-$k$ matrix exists. The error is exactly the singular values you dropped.

Let's try it on a photo, a 512×512 grayscale image, which is just a matrix of brightness values.

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 165" role="img" aria-label="A grayscale photo of a man with a camera rebuilt from its first 1, 5, 20 and 50 singular components, next to the original. Rank 1 is a blur of stripes, rank 20 is recognisable, rank 50 looks nearly perfect" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<image x="10" y="10" width="108" height="108" href="data:image/png;base64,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"/>
<text x="64" y="136" text-anchor="middle" font-size="12" font-weight="600">rank 1</text>
<text x="64" y="152" text-anchor="middle" font-size="11" font-weight="400" style="fill:var(--muted)">0.4% storage</text>
<image x="128" y="10" width="108" height="108" href="data:image/png;base64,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"/>
<text x="182" y="136" text-anchor="middle" font-size="12" font-weight="600">rank 5</text>
<text x="182" y="152" text-anchor="middle" font-size="11" font-weight="400" style="fill:var(--muted)">2.0% storage</text>
<image x="246" y="10" width="108" height="108" href="data:image/png;base64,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"/>
<text x="300" y="136" text-anchor="middle" font-size="12" font-weight="600">rank 20</text>
<text x="300" y="152" text-anchor="middle" font-size="11" font-weight="400" style="fill:var(--muted)">7.8% storage</text>
<image x="364" y="10" width="108" height="108" href="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAGwAAABsCAAAAACqDQgRAAAeF0lEQVR4XmV6Wcxl2XXWGvZwzrnn3vsPNXZXdVW73UN6wnHcatuNA06cGSUoEoqQICIvSAgJ8YKQeIZHeEDiIQIECUJEEBNCwDKxice4Y3e3u3pwu9tdPbu65n+4wxn2sBba9/+r3BGl0r3nP+eetdZe017rWxu/g6CKoFC+oXwiACgAAJbPzYPylyrgncvj783to8/y0vFfd66Pnm2IHP1CzTGBzY9x8//46s730Y+PnmN5BfX4+0iSo49joncFPXqp8D0WrFyZzZ0jFliWdkT3L3G4s0o8+iGiFtJ0xAULgQ3RsobNWo4FPiZypK0NQXNH6M1Ky5tHBDcCl7fvqOF46UePP6KDovpj9neYHH0fi3Ksws29osZj4v+/JgvLze2N6Mdq/Iiaj2//hPkdGnfVd4f/0T9z1053jbchcWzWjZk2wh8xO17nRgMf5V7UcJf1HZI/uXFEQ83GgMc2O17DRisbDR4Z9+j6I8Y4VtLm3t0/jtznaHFH7I7ZbzxqI5ohAjlmeGzmY7Pdsd2xBx35wpEPH8fHR4xz5GRHEm089o6nfdQ2WpjdDYU7rrhZ0EZslDveuXHazcddge/6wTHtjzrPXX3/RDGAR3F2x/XvLueOcMXBNxFxJPldzR2b5U6c3TXDkbrvBuadMDrWyZGDbBjeyRqbV+8E//GT49Wg0h0j3rH10ct3NHos00/+fSTmEMxRKrrrA0dmvePqR2F3RP+YzbEkx25wLNWRO9xhsVHLcQr8S2FlNlnvOAsecz2OpI0T6YbVEXtELQnymO5PiP/EOe+Y4zjVHHG/Y4SSQQRoY3mhTcI6ysvlDgHmEhsCrJrz0K3MpK7Kj8ovQTNtpCeQQrt8KAkUM1N5ViTc5KByeZQKDYdcAwKLCKsZQw3CmlRAWevAAQizzSb96K0PrvHs3IPb23OBRKSFpyBmBGTkHgVtgmoAqQQkKxWZEbICs8LGqcVglZSBTEchmXGYTLucRZWJI4AYJ8nZ4K7/6fOrGzFgffb8J548xSRIQMhDFXmszUCGSBlU1K9RY1kSGRXFnMEQS9EWKuMrDAnEaGbpLUjFSRIhWoIEAYgieknv/sElbtI62UHz7PFf+UwOJQLNyCbj2OqCKyXBRFo0nDKABbGYFSSDYcliioHIQGY7SEan3izcJPdsDJBIFERyKaNN9vZ//rPZjAUrtKHX791yj5bXBCyKG2xQU6u6QRQFshMHmQhChMTIKAJIoCpYHDolROtI0tDschYgNRJjF9lazqqeafgv36Yth9jWFjOhvvH7PxrAsNEJS68ccYpBV5idZOSYVQlTRiJnnbEWVdAZKmmRSNNoSEkNLKdNREs5QjBNRTEoFpL67B/3tO6DWOubxmk2r/3+hyGByQMoTdhkHZAj2GwnqsQ5Y1lFyXRJgSxLEkHDhZ9zicsTxuEWzwgREzWbLMIE4Aa89LsLZNMQJutnpxol4hd/7yqoUBI2AAyDs2SEuBBXexQZhTZKTECZ+SjPCLGxJisyqa37fUFEQ+Wpoi2u03q89MHE2oNbB5pGqOuKVMf0rT+MkIizNWOAiQIHVsCEleHMrMXTmUEtgKhhVioxoAZFHGYsGnUggpHJ5mxExWcw9mvf5OeGVoaQCJ0ZyrKSMcDPfu4pdaPVCJbEpGwdrRMlZkkeNBkIaKkYJQAJYd5ULYZitiYLkkLxI0HlrFagEhXuvvjFd21GkKSoh+3ATQXeu/Egrf/k0ZkQRXEmCmN0MW6cT4lEoKJsYiZlFN4UMsBCJEbYyEiQS/pBLLkruqAGNGd67StfDS2sUzTCYuLS7lS4oNkiG4A3lqeXFsEwAFadXUdjicwIXGFn/YjJ47IYFKMqClNJqyYBB6yQ1WbKJMw5RCuOQqbhj75Ds/WYmUV63LKBYkfhsK6uOrbkQsmhxQSSfERnWDiRcEqTvFKjJ5u3IZMxmi1qzhYjlv2sERFCMFlARF2VXHjvrXeuj6vXhkkPMu/GfvfB/Q+pzis/v+f96/WFD6vpjiefiILPapJan2i0WcBhxDWLAXtzh7NBSYaKG4qKkqlzBI4lZUdEcZlJl2+/8f3L+0HC1lzwoNIMO79y6p18Y+mmJx9+4EcvrfTenzkztMWNrAYiO0oWu65GtFljBZJ8lupAsGQrBhDJTKKsRtiuCSkLOtLkXLj2g5df/BDQ2OR8SnXTDdPV6aevLO7X1fmfPVGfuu+T3317+fQzYxN94DobI5nNQLmJ7KIdy3brcD3fmkiXM2XOYCVvCmAwgdCaoGRQUHxav/7sa28vmCsGHEdW1dgA9dqc3L6x9dQDq71hhy4ML3+/zVsT16xu9X1sf/jkeUvZdtVgRpcjFWc2nmISyhqKBxkhSoDGJfXJASYQxd5f+oO3B61YIyRMRu3I28sh7h98OgLLKeffeh2u71w48eKNC4+Fky0vNM94d0VG/GqWDFgxiDlawBSzioKPBJFRJWGpQSyrgiAJqU6+/ntXggUgGcEkzAyK/slvW7j08/e/eHEvDuc/9vAr55549JUf+/DDt37nseXHYdz5X1/73KeWmjCiGwlTyUEIOUkGqyWZEYqQlg3QGJRspGwHFOoP/uCticsIgxIiV0MlBId/66HfPf/K717sLpz3Gnc+5h+6QI9f+dJnm1/YDlUO9srsFq+TV9OXnFdKA5aSvtGYsmUTJIMGM0gpUoNiFrSIqRp/7w2zMsiZgCDA4EjEL579R1+d4Dffvi+5g6q/bc4Pt+stc9P57fSeEYTb9E/OiRHITRKGbBUoQybMiBHQJcMjJC1be6TRWhTrOMfovvrlPhTLJWIM7HxJOOPk6/bvQHOmiDeuFz0tbw449PanpssufXhr78Zq3c4dDkopl03SIiiNkomZDUFKOTpL7G3J+Fw2cQ3CMrn+3w/baBLVqVfrbZI4EIy7V775W3++YtPpzCyt4XRjXT08vvCv8MmZMTL4MTz/7c9PJ9H03lnM+2X/qKLJmpLPQ5cIt6jsb6JMhKWUK/vzqee/7tnq2Cf1FXR7wbF3oV25P7nvs63Zf+v2CiDFxe69L5x9yB26nz8lZfeSBfynf/dCbeTS1WsHXT86RyZuKjyLQzDdwXIxlB1NWZKJna24p51YyZdpE5IgGEs9KaampQGavvzyb1/6MaY9X3w4/cB94TP54j/45gdn78tbzi9pxauv/0b8Vj7pPRM24829ewbRHLisZoyuer9vTk9MNmIcvLlQ2n0A8T987fStYVblqM6NiSVKDi2MqN1X//HPfnDbdu9v0WEz2x2/sD3u/NNHvnXpR2JC8/jbBm/X829c/sLWHHgKHZ+eEfVsFRNgZxFWr3aTy6eetojmx9PF+9ke1u69fylwshtLtZ2L5yMwLlZ+mo18o8Fffnbv1mhmWdaL6oWtTPHkY6/u03b3PH93unuf+dL1i21jaru+1jb1blwf6s0FQssodnETqryX34nozbOmakebXtz7r++60VYaWpOENZqk5HcOJxDFhIqr01f2D+3FJ8/Cl9YP11lz/Wev8/WLzSOY5ZC/f7617zWu81e76f7hhK7srX64n+0jDzvcvxkhhvrgz/upN/OQUz1f5r+43vRharzpK07Io7Ehip3bjgDTU/zeFy+d2Mo/vrm1216cqdNUn7g9yg8mj02mB+PsY1PtDj62urVzokr9B123xLAHRq7OZp5O1332030qm9uWgW564r1Ll0M16foWekwqq8olIsjInXdZP8QHLu/fu9PGTvMQ55Qyc3zkp949eVsOmjizs3ty8+6tB1/z70yHE4vrwR74lGM1oVtJ5yStWBMO9DCZPaT6Vlp/84BS1az2t+bjQHMJpZWKlBsPQcz1N2/883Qi98kmyyAHEaJbvKGP735w66Tsnff3yWAO+tdkvX0FTpm1Z5GGZX5m3hCICtXWbd2+cXvPnBwEh/Ub70vWkbeGrnE4rrzDLGOejat5zk7w97v3zqCqJaKtfHl2Uc6sv/ie/zhc7h4xp4fudO2uj+ba9tp35rDlvTNDnT7Yn18/c89Oq5Fk6E066BfJKIq5t/tuyZ2ZYpVGb3U9+gqxDaPGwYHU/k0zHx1kBEq9X15Ow9P/490qv35i9/DmFtRnd1av3axo3J9CE8H0bAa3fOdye7qeP3Lx3KSrrulqva4PsvkK0YPTH/zAZfY6+Eg+Q2WGCEpuxEY7ixPbhNz0ydgMCItqu1r55RvODRr+/pcun+u3Tu8PV7a11UlV2aUHqNVLOtPXZ4fD9xbDvZr3mlGB5535et658H9+FMYqRleph5gzWcxrRci1TvbWcfh4L1mQV84xLNcaJvd9euvRlxWzue/snt68/3ApPAyD2V2EsDdpL2BMcuLcA65N2aR09cSVpZFZlWejeWidDr/bmVHrpRWhUnOlpABOa7OqQsO8XkBq08htiBkOF9R/+PCUuyhMYW1NvN/d2nnUvNrtnc1Bw1pn1eStmGF6se+mZlC4rrdCdYgYCMxvube+tWhNSNMOhaW0xqVWbzobs5dco6HrF2LnAls79usFCcJj/Iffn2Rksz7/0u7f7Wa/9oj58nPJ79ye+aVO+zCZ4Zr2u1BPELIb2A82JICzJvj0Sux0lCjBa9kDcuIKhhF9Ej+NDHYc7W07uFGzCSqhOmi+8d9saveA4/ycuz88fF9YPb4XFE4l3hZZsTe5gU69HBZY4JCoxyCClYH3nhsojmzKrltKd2XKwQohGUfJ54izRT3J494u9IqlZx6/8pXg0qOT63RFwij29Xc8a4biGR01w0kNWNqXxCriGDgzRGuKJui1y2gNr4W21kLEGdjnIY9VpWwlCjilMNQhmMNt3assS5D/GZzNl//txX9zdf7wWQNNktTbDShToXjRSkig+JkIsSaLUsCJzObV7181IWXJfb0iLiiIBkIkz1I6qWwUkvPLIUmfV9ljg0OMROyu//CpcewvXlyTaO6sipVSIRccpOA7WIoRFcLkORGrklXz/C3DVR6Rs05Km00JlEwkKu5TsXOHRRW2y51NpjahNqNwnYPgv35mB4eXnxiJUqq8FPzECAUfmEs/VrAQ2YAhGoUhMaN5UyqrnVLuciVIiK4APkbEmYCJEhTUAeqUgvWOcqJeDfl1Qvvjf1F94cafdMiD1CFxtCCqGUPpVbjIzbk0ggapwEdaLg2kwZRCOatKaecKIlPwKWJMZDEhcUxYQVdBQZYQJ4NAVgPVszu/udr78EwETtVoxCXKRFKQJCCNZAoyqaqyeaukHyOSFFIBrgSAyGiWDVyMiiaIHPWNmW0FnIAKzrRBelFMDlFCCGNJz0zESAWCsyXbIilb3qAfG5QNkRCAyqIobbTL6ArUWWAgg5tqOYpmtBCsDrqp+QSS2KQ2AaIortPkc+dGtAm7nKRQIVRwIlkLEpZFyULpYgsyTCpm0y6JEdHSmULGol1RYNngftkQDqV/Iko2BlTlBBiEiWBs45nPOVSbI7oStblsX5hFVCQL5A14KQW6yQUWFaME6SgeJAY0BJIZIROA5iPgE9zEyV7Q0kkrEqqaHpRAY4u1SbUgakU2UjKImEsjgSCRtUBjxYxHcwYkNKXfBE3oWAyCSBUpF/1iaRqdkEPTyL5dEKCLSdDkgmcVeEV++aHVyay8HKfQGcUBh0lIFfVVLJYKRQjFTJRyRAbWbCZdotILRCMxV5nGyI40l+WCNcGP6G/13VaLRD+//9yN6CdeFki2r37nmfcTTfwy1U5yYCTkUSFSGsVTLMBo6fBSwQZ5A3+CGauxxLzJkpCzKc2bZIaELOpT0jgsU/BMyT3xS939L718S+eoMOpP/dZFQpAR4gy/t+o+Oc8slNmuqBoIDRIwxIxSvN9C8RcUwzmylO46WihAUeNC5FDGT6BDSBEpJVtBsOapHp564vJXX7gJCOd/6ZnJgZ/FEPzOje++Ob95rs2MiSG2PdR5DJ5g5AKagZgkBd3IBkxKJD0wFB/EUSsnUOUScsJDyKSZW1h3NeunzmYc7EPnPvfSW/Tpp0+MBwLXZ3rYfu2l9m+cow4CavLGZBss+lick4grjdkGMJLYEeKZ6Ezek9JUZ6O6bUuHRokxRpFkC8bkuY75E79Zw6gsvo6B6rVoZf/0zx+bRvviJ/5aNZi66yYJyuocJqcJgi2ZHEK1GULk4nRqkimd00BVAdNFl4Y1CGUsQZgtCO9QhqQXn65Mly1aWUfwS8wZr/zfej+4+Mxncm/GDHa0JZSTOoib6ZkUVNtwSiWoyaSC4LpcukRKmuuEOSSiUldqYhDmAFygLmyfuQBYcnNxVMlZyTVXU5QPF49SJBIeaxo4SBUYcmdLszRYTMXTciw7FxMLU12QRwXOibIaT5qisVpaVimgjyJFJffpR6wZGJaZwHtOo5ImO3vi5plf6nZpmUY1EEyR2iKLB0pJcQy5QBLqyhwrdEkjxQxMs2oExjHFklGxcCpJFRC5gMJuPP9ZyuPIXFXGGT+13lhKW3/zH17BPfnkIwM44IEcYzoY+rFHIbJsXTPbmXhnCMvWQWnoCXqQZOZeGdDmHtEZyNmpAE22JgSVmr76a4jDKuZYyQBjBrWcpL758dfW337vr7+K96qxNuUU0Fqsm0mqRMEqI0ZjysRDSV3lmxkVoJgFGTJxdiyaIxgMWE/nta38lJd7i1940KTKK7oANLo0AveB3P4jz10883N/5eDauWXUWGsSQO/TKjEYkpz6xXp/BTmWmUYOA5iSGwVc0lZK/5frFRmGJKZ1m3mMiT3mX/ncgGa/chHiPK80T+sw7+TKpMl/74Er/aPf+u17DjWxL1AtaZu6sUHAwHYDWJX0kMoqN2UIG0oI1LDNLg+MGgbcOuMLTt6vxtjCZ39dxtxMKDmeWDuttyRyTH7vgT2spjJ4//oDqx5jgOUgKwKjrkSMJqRgG0ypOC9DiQsz8lE51FZhTXVsSjXUVKHsuWCjr8MDv+bWsy6eXA7zcLBva5W0qNm1N598r+XBWH30ew/cc0jsEtjkQykBwEoBqY0thQiMVlis2Wg3oykI08i+TVJizNoUowEUuvdWgtO/7m+22AxipqGDadWtcGdrNLIazl7aHrDhoZm8/PRX3UjsI9cFLxtGD2MFnffalVLUZGGLJduzylhgH9WYc6UJfApEs5QDwiELf/7jsdZVU62sIeNMpcj91GJ6a1v2dyJ0O9o/dOkTp4YC/DL3Fpk8I9QoXjPZaGJCE7tQp97QSFryByDYdVx36Jky4DogOdPhwc9+tpOUJmOWLsXcr5bOJtNjnnePvrVtGHKAMZ74i8cWMAyIKutEzMZ6z6ChzzRtmlqEKB9GChSYKAZPBLA9wTj0q9xiIhhjNPXqM7/YrYIt80E3cdaR01G1mXQUbjzw5olkbEhDXp64ce00Mg8hjtiLTzF1KaJkBymuBjOGSAaiYaqzjIjZsOcyTtCkOiob1pGwO/8bae19Y3uDXJFEKrMUGvbz8IGbv3NiGMRWU1fF2asPFlgT4ontiXTq1irg2u1aN01lrWq5nhhXQLjIIEohC1nJyWAiGTlLNQ6tGbCZrcQk4iEr0GibQN1sdAcPX5W5h7yVe3SxeX118tqEMEuOKbuCnY5lPpcBbVjVVMZQucCCGnIZDkX10xqcy32s9WBYrerY08GyJVrnel7B4WArn7tVTlBJtX3w6CtnV4OXZRKE2eTEcw9SHAa93o0DhzRKGEfIy1FgXZBTAog5lsw/lDIYiFO0jvyUxiBmMvewqKbDB/sclyEEXU0qFuCteSCiJKv1PW/M0Yw5i5O40HuuXrnYR0xO5lvJa137ahjZemO0nmIcLBpPRMbVVRgUS93dhQHrST7Arelkkisjm2rJ6RDI5bE33lWUVWpur+3mD85X3jrTDywdNfe+fKJ1LrZ1CGyMD+IazJMWMvT9ekzrLq9yLHPYZIwWPIxVnGTbGsGwP1LNFJYz9ROOeTWPQt2IFCPIGIY3H3ujhsNlGoX7XqvbBzvLm6ew51AHqochrvtO+9V6uR4dkalbZsTKUJbQg7NJjCnDTwrSTKk/HO0WGbBXBhnydFfpVt6yDINaa3kVaPng86dC0KD9bGrLsZJ08pWdRRj7vSTjNFaTWeNRQyDrnDEWK06OlQK6VlJpphKSJOtzNL6d7E4yRMmLMKkOAiijubXXNvFWtjn59rDdeu30dHtSIS6F7eila29dezDoHLykXgMKhHy4Nq1fr8Mw9KVVGQvOnct4HojKrp4DGx2XpmaI7JAOruaR5dCu0tRM+6XDEK11ePWBW6uT+31mMNmMsVvs9/3Zl++dNthUE+6kG+MQzLRiFYaog2RwrpT9oH05vpWFuU8WxiQSSu3ihtGbfoVp7i1MZv2JGsXYIYsmufbwC3YLF3Etpu1wPOH9tDqhrz9kBFcp2aa11onOqziOxkAB/ftVTyWWgdFsejURiqVo9M2YKiKbu2R54rHXAdhqIgaqMNAq6MXvnSsTxpxinrWTYcYppZOvzwWG/tqBinelLsilvijY6OYwWtiAwVoatKJK9DKSN863oQSQWg+hAx59HAbhZdShVFzK9eFULl84DDEzjAer2xBDWup+O75yz23Ftu3SoMs1jbfXJKFbY0SSZkLqqHRvkLA0bprJO41JTRpLBSvMenhjPwxmp4l2AmEMtL/g1eT6E2/2W6L1JFEDhyCTuLWbmtX9P9x26oFjzBlJwJDR9brMcjNgdJtjFgxgmbNCafTWg3UQw5I8mdyVfQaMjP2aun2MaWymsxr2D574i53t+SQEiHE+nzGghDTQvHnjE/vm9tJHgKbVZspq2+1tM2loEleeYxmfoKRUDjUQSBlrS2gekYMEwVcY4Z5tY2gB/Xod63mD81nYxbp9/v6JelZKzlgfY7oNkHl/51W3vZxaPO0qP2ucqybWb9dYtc3E4kDe6KYmLSV2Nk4shZHx9M8Mb7kJJJ85H3bGUr397qSpxgZShIkefuz29acXa2m6FrXXPcJZ8l3TNdm8/OQ3tnMMMKSBolEeXAkyW/dDNbRUjnCUYwBUDkuMsoEFxJz5/LklWA4oiVO/PDi8NW/TaGMMOK7s4eMv5XuBKqiMdVNwGgU6XLGhC6/Bx7E6r4zem4ZjqPvrS0h9SjKblNMSXHpfKQdFkGI2jpD8cPEXdw5KCyXJEhrK113Mgw5rqZ0Zh/u+vv/G7g4mzmPoB2+ayooCrsFPn3twkdaAzbTNHDhXW9g2DKtQlwgozX8sDX6EMiokEyPAVONjf1UOKWPVm61z8517T/Oq3iJvmxR2b07SpfROX9ldK5VPlc7qutl2k65O4cLb+w+mvb6PQ29tnphQn2yDm9hBVmFMBImqXGotFRCFghFQpcPyp59cmYJXcBtoyrvAAXy71Tq9/cHjb7x1Gv7j92JKomYrr9Qv9vox5jGb6dln719WIa0WvfZOGHoKzqCf2WnryYRNE1bAlcRqsa84c5Wd8NMf3prz2PcQ1m03NVVaFTRymQ+6h7+187cfeuHStz917db7Wz+3O+SQV9xAu9zNe/X314vYuJGZhwI6pjFySGjUSSaquMNy0iWWHliTyzHZ1hINu59UIBdDINdhjf20zZCY5tX2+ZeeeKR55nd+9d0XW1jcXIbVbbvjjYzzjnEb/zdfbUZboKJxwGQK8sJtSYtYpniOcjboMiVUx6rB8xqt1I/94IY3yDBUDexXzWi2PMru+ssHn7p2z/6VPOj97cXJtM1ra7xsHTTgzHQu933nxklmMLgATdbyUqouhopKGi5oYKxiOSMlxuRcEk1rJGjd+Z/+40HlNm7ZDoc4j3bQOMxffGH2R6f679R217dPrbk9qHYD5DVM8OSVe1M4vPfXbnzuSrsmj1Qt9m1lrXpHRj3llbFZXdmXImTbkZSW0sVyYEvzgzs3zyZvrO7pfbBuYloNZjE2H5s896tnZmsfcdX6lUo89NmFkfa3PpwdaP34Nb5wnaLfkUUt4dD16qIJprflwBIW7AUCqB8Ja5OjbFtM0Efe+mnJOp30vcW3h3UYcHpia16LXKWHzaoUgDGmShF32iX7Gvvl+qBM3CevbLN345WbewPaCshkHLgaDntvIqcM5MFTT4AS2ZjdkRyyg/TkN/bvudZSU5cTF0sdW19VJ/+Z+fcPGL+odH61wMVO1Fi3iru5ya1wuG2b8OGJH/uUceqCqfus0iZ0pwqSimAt5sRdgVk1MnNVl6pSNeLWPW/0SSzdnl68MU7TtD+c4v7nw7hldvKBicZ0Exmdbt3eXprVwan64MRNbwW2bjyUkjNrbkaUgSoJlHqwEP8fhOQdZINzKD4AAAAASUVORK5CYII="/>
<text x="418" y="136" text-anchor="middle" font-size="12" font-weight="600">rank 50</text>
<text x="418" y="152" text-anchor="middle" font-size="11" font-weight="400" style="fill:var(--muted)">19.6% storage</text>
<image x="482" y="10" width="108" height="108" href="data:image/png;base64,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"/>
<text x="536" y="136" text-anchor="middle" font-size="12" font-weight="600">original</text>
<text x="536" y="152" text-anchor="middle" font-size="11" font-weight="400" style="fill:var(--muted)">100% storage</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">The same 512 by 512 photo rebuilt from its first k rank-one pieces. Storage counts the numbers you'd keep: k(m+n+1) instead of mn.</figcaption>
</figure>

| rank $k$ | numbers stored | relative error | "energy" $\sum_{i\le k}\sigma_i^2 / \sum\sigma_i^2$ |
|---|---|---|---|
| 1 | 0.4% | 36% | 87.0% |
| 5 | 2.0% | 17% | 97.0% |
| 20 | 7.8% | 10% | 99.0% |
| 50 | 19.6% | 6.4% | 99.6% |

Rank 1 is a single outer product, so it can only draw a pattern of horizontal and vertical stripes. By rank 20 the scene is clear; by 50 it's hard to tell from the original. Rank $k$ costs $k(m+n+1)$ numbers instead of $mn$.

Honestly, SVD isn't how you should compress photos (JPEG does better, by working in small blocks), but it shows clearly why low-rank approximation works at all: **real data is very far from random**. Look at how fast the singular values fall:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 270" role="img" aria-label="Singular values of the photo fall steeply from the first, by a factor of a thousand, while the singular values of a same-size matrix of random noise stay within a factor of a few" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="215" x2="560" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="20" x2="80" y2="215" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="215" x2="80" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="80" y="234" text-anchor="middle" font-size="11" font-weight="400">1</text>
<line x1="257.2" y1="215" x2="257.2" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="257.2" y="234" text-anchor="middle" font-size="11" font-weight="400">10</text>
<line x1="434.3" y1="215" x2="434.3" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="434.3" y="234" text-anchor="middle" font-size="11" font-weight="400">100</text>
<line x1="560" y1="215" x2="560" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="560" y="234" text-anchor="middle" font-size="11" font-weight="400">512</text>
<line x1="80" y1="187.1" x2="560" y2="187.1" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="187.1" x2="80" y2="187.1" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="191.1" text-anchor="end" font-size="11" font-weight="400">0.001</text>
<line x1="80" y1="131.4" x2="560" y2="131.4" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="131.4" x2="80" y2="131.4" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="135.4" text-anchor="end" font-size="11" font-weight="400">0.01</text>
<line x1="80" y1="75.7" x2="560" y2="75.7" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="75.7" x2="80" y2="75.7" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="79.7" text-anchor="end" font-size="11" font-weight="400">0.1</text>
<line x1="80" y1="20" x2="560" y2="20" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="20" x2="80" y2="20" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="24" text-anchor="end" font-size="11" font-weight="400">1</text>
<text x="320" y="253" text-anchor="middle" font-size="12" font-weight="400">index k (log scale)</text>
<text x="32" y="117.5" text-anchor="middle" font-size="12" font-weight="400" transform="rotate(-90 32 117.5)">size relative to the first</text>
<path d="M80 20 L133.3 54.5 L164.5 60.5 L186.7 70.4 L203.8 80.3 L217.9 87.6 L229.7 91.3 L240 93 L249.1 93.4 L257.2 96.3 L264.5 98.9 L271.2 99.9 L277.4 101 L283.1 104.1 L288.4 105.3 L293.3 105.7 L298 108.5 L302.4 109 L306.6 110.2 L310.5 110.5 L314.3 110.9 L317.8 112.2 L321.3 112.9 L324.5 113.7 L327.7 114.3 L330.7 115.9 L333.6 117.2 L336.4 118.1 L339.1 118.8 L341.7 120 L344.2 120.3 L346.7 121.6 L349 121.9 L351.3 122.3 L353.6 123 L355.7 123.5 L357.8 124.7 L359.9 125.3 L361.9 125.8 L363.8 126.1 L365.7 126.7 L367.6 127.1 L369.4 127.5 L371.2 127.7 L372.9 128.1 L374.6 128.5 L376.2 128.8 L377.9 128.9 L379.5 129.2 L381 129.9 L382.5 130.2 L384 130.6 L385.5 130.9 L386.9 131.4 L388.3 131.9 L389.7 132.3 L391.1 132.5 L392.4 132.8 L393.7 133.7 L395 134 L396.3 134.3 L397.6 134.5 L398.8 134.9 L400 135.6 L401.2 135.7 L402.4 136.1 L403.5 136.8 L404.7 136.9 L405.8 137 L406.9 137.5 L408 137.8 L409.1 138.1 L410.1 138.5 L411.2 139.1 L412.2 139.3 L413.2 139.7 L414.2 140 L415.2 140.6 L416.2 141 L417.2 141.1 L418.1 141.5 L419.1 141.9 L420 142.2 L420.9 142.6 L421.8 142.7 L422.7 143.2 L423.6 143.3 L424.5 143.5 L425.4 143.8 L426.2 143.8 L427.1 144.3 L427.9 144.6 L428.8 145 L429.6 145.3 L430.4 145.6 L431.2 145.6 L432 145.8 L432.8 146.1 L433.6 146.2 L434.3 146.3 L435.1 146.7 L435.9 146.8 L436.6 147.2 L437.4 147.4 L438.1 147.7 L438.8 147.8 L439.5 148.1 L440.3 148.3 L441 148.5 L441.7 148.6 L442.4 149.1 L443.1 149.4 L443.7 149.6 L444.4 149.7 L445.1 149.8 L445.8 150.1 L446.4 150.2 L447.1 150.4 L447.7 150.5 L448.4 150.6 L449 150.7 L449.6 150.9 L450.3 151.2 L450.9 151.4 L451.5 151.6 L452.1 151.7 L452.7 151.8 L453.3 152 L453.9 152.2 L454.5 152.3 L455.1 152.4 L455.7 152.5 L456.3 152.9 L456.9 153.1 L457.4 153.3 L458 153.5 L458.6 153.6 L459.1 153.9 L459.7 154.3 L460.2 154.4 L460.8 154.5 L461.3 154.6 L461.9 154.9 L462.4 155 L462.9 155.1 L463.5 155.3 L464 155.6 L464.5 155.8 L465 155.9 L465.5 156.2 L466 156.3 L466.6 156.6 L467.1 156.7 L467.6 156.8 L468.1 157.1 L468.6 157.3 L469 157.5 L469.5 157.8 L470 157.9 L470.5 158.2 L471 158.3 L471.5 158.4 L471.9 158.6 L472.4 158.8 L472.9 159 L473.3 159.2 L473.8 159.3 L474.3 159.4 L474.7 159.6 L475.2 159.8 L475.6 160.1 L476.1 160.2 L476.5 160.3 L477 160.5 L477.4 160.5 L477.8 160.9 L478.3 161.2 L478.7 161.3 L479.1 161.3 L479.6 161.6 L480 161.7 L480.4 161.9 L480.8 162.1 L481.3 162.2 L481.7 162.5 L482.1 162.7 L482.5 162.8 L482.9 163 L483.3 163.2 L483.7 163.4 L484.1 163.6 L484.5 163.9 L484.9 164 L485.3 164.1 L485.7 164.3 L486.1 164.5 L486.5 164.6 L486.9 164.9 L487.3 165.2 L487.7 165.2 L488.1 165.4 L488.4 165.5 L488.8 165.6 L489.2 165.9 L489.6 166.1 L489.9 166.4 L490.3 166.7 L490.7 166.8 L491.1 166.9 L491.4 167 L491.8 167.2 L492.2 167.4 L492.5 167.6 L492.9 168.1 L493.2 168.2 L493.6 168.3 L493.9 168.5 L494.3 168.6 L494.7 169.1 L495 169.3 L495.4 169.3 L495.7 169.4 L496 169.7 L496.4 169.8 L496.7 170.1 L497.1 170.2 L497.4 170.3 L497.8 170.5 L498.1 170.7 L498.4 170.9 L498.8 171 L499.1 171 L499.4 171.2 L499.8 171.3 L500.1 171.7 L500.4 171.9 L500.7 172 L501.1 172.3 L501.4 172.4 L501.7 172.6 L502 172.6 L502.3 173 L502.7 173.2 L503 173.5 L503.3 173.8 L503.6 173.9 L503.9 174 L504.2 174 L504.5 174.4 L504.8 174.6 L505.1 174.8 L505.5 175 L505.8 175.2 L506.1 175.4 L506.4 175.7 L506.7 175.9 L507 176 L507.3 176.3 L507.6 176.4 L507.9 176.9 L508.2 177 L508.4 177.1 L508.7 177.2 L509 177.5 L509.3 177.9 L509.6 178 L509.9 178.2 L510.2 178.3 L510.5 178.6 L510.8 178.9 L511 179 L511.3 179.1 L511.6 179.3 L511.9 179.6 L512.2 179.7 L512.5 179.9 L512.7 180.1 L513 180.5 L513.3 180.7 L513.6 180.9 L513.8 181 L514.1 181.3 L514.4 181.4 L514.7 181.7 L514.9 181.7 L515.2 182 L515.5 182.2 L515.7 182.4 L516 182.8 L516.3 183 L516.5 183.2 L516.8 183.4 L517.1 183.7 L517.3 183.8 L517.6 184.1 L517.8 184.2 L518.1 184.6 L518.4 184.8 L518.6 185.1 L518.9 185.2 L519.1 185.3 L519.4 185.4 L519.6 185.6 L519.9 186.1 L520.1 186.3 L520.4 186.6 L520.6 186.7 L520.9 187.1 L521.1 187.3 L521.4 187.5 L521.6 187.7 L521.9 187.9 L522.1 188 L522.4 188.1 L522.6 188.6 L522.9 188.8 L523.1 189.1 L523.4 189.3 L523.6 189.5 L523.8 189.6 L524.1 189.7 L524.3 190 L524.6 190.1 L524.8 190.4 L525 190.7 L525.3 191.1 L525.5 191.2 L525.7 191.6 L526 191.9 L526.2 192.1 L526.4 192.2 L526.7 192.4 L526.9 192.7 L527.1 193 L527.4 193.2 L527.6 193.4 L527.8 193.7 L528 194 L528.3 194.1 L528.5 194.3 L528.7 194.7 L529 194.7 L529.2 195 L529.4 195.5 L529.6 195.6 L529.8 195.7 L530.1 196.2 L530.3 196.6 L530.5 196.7 L530.7 197.1 L531 197.2 L531.2 197.5 L531.4 197.6 L531.6 197.7 L531.8 198.5 L532 198.8 L532.3 198.8 L532.5 198.9 L532.7 199.2 L532.9 199.7 L533.1 199.9 L533.3 200.2 L533.5 200.6 L533.7 200.8 L534 201.3 L534.2 201.6 L534.4 202 L534.6 202.2 L534.8 202.6 L535 202.7 L535.2 203.1 L535.4 203.6 L535.6 203.7 L535.8 204.3 L536 205 L536.2 205.2 L536.4 205.5 L536.7 205.7 L536.9 205.8 L537.1 206.1 L537.3 206.2 L537.5 206.9 L537.7 207 L537.9 207.2 L538.1 207.7 L538.3 208.2 L538.5 208.5 L538.7 209 L538.9 209.2 L539.1 209.6 L539.3 209.9 L539.5 210.1 L539.6 211 L539.8 211.5 L540 211.9 L540.2 212" style="fill:none;stroke:var(--blue);stroke-width:2.5"/>
<path d="M80 20 L133.3 20.3 L164.5 20.3 L186.7 20.5 L203.8 20.5 L217.9 20.6 L229.7 20.9 L240 21 L249.1 21.1 L257.2 21.1 L264.5 21.3 L271.2 21.4 L277.4 21.5 L283.1 21.7 L288.4 21.7 L293.3 21.9 L298 22 L302.4 22 L306.6 22.2 L310.5 22.3 L314.3 22.5 L317.8 22.5 L321.3 22.5 L324.5 22.6 L327.7 22.7 L330.7 22.7 L333.6 22.8 L336.4 22.9 L339.1 23 L341.7 23.1 L344.2 23.2 L346.7 23.3 L349 23.4 L351.3 23.5 L353.6 23.5 L355.7 23.7 L357.8 23.7 L359.9 23.9 L361.9 23.9 L363.8 24.1 L365.7 24.1 L367.6 24.2 L369.4 24.2 L371.2 24.4 L372.9 24.5 L374.6 24.5 L376.2 24.6 L377.9 24.7 L379.5 24.8 L381 24.9 L382.5 24.9 L384 25 L385.5 25 L386.9 25.1 L388.3 25.2 L389.7 25.3 L391.1 25.4 L392.4 25.5 L393.7 25.5 L395 25.6 L396.3 25.6 L397.6 25.7 L398.8 25.8 L400 25.8 L401.2 25.9 L402.4 26 L403.5 26 L404.7 26.1 L405.8 26.2 L406.9 26.3 L408 26.4 L409.1 26.5 L410.1 26.5 L411.2 26.6 L412.2 26.7 L413.2 26.7 L414.2 26.8 L415.2 26.9 L416.2 27 L417.2 27.2 L418.1 27.2 L419.1 27.2 L420 27.3 L420.9 27.3 L421.8 27.4 L422.7 27.5 L423.6 27.6 L424.5 27.6 L425.4 27.7 L426.2 27.7 L427.1 27.8 L427.9 27.9 L428.8 28 L429.6 28.1 L430.4 28.1 L431.2 28.2 L432 28.3 L432.8 28.4 L433.6 28.4 L434.3 28.6 L435.1 28.7 L435.9 28.7 L436.6 28.8 L437.4 28.8 L438.1 28.9 L438.8 29.1 L439.5 29.1 L440.3 29.2 L441 29.2 L441.7 29.3 L442.4 29.4 L443.1 29.5 L443.7 29.6 L444.4 29.7 L445.1 29.8 L445.8 29.8 L446.4 29.9 L447.1 30 L447.7 30 L448.4 30.1 L449 30.1 L449.6 30.3 L450.3 30.4 L450.9 30.4 L451.5 30.4 L452.1 30.5 L452.7 30.6 L453.3 30.7 L453.9 30.8 L454.5 30.8 L455.1 31 L455.7 31 L456.3 31.1 L456.9 31.1 L457.4 31.2 L458 31.3 L458.6 31.4 L459.1 31.4 L459.7 31.5 L460.2 31.6 L460.8 31.7 L461.3 31.7 L461.9 31.8 L462.4 31.9 L462.9 31.9 L463.5 32 L464 32 L464.5 32.2 L465 32.3 L465.5 32.3 L466 32.4 L466.6 32.5 L467.1 32.6 L467.6 32.6 L468.1 32.7 L468.6 32.7 L469 33 L469.5 33 L470 33.1 L470.5 33.2 L471 33.2 L471.5 33.3 L471.9 33.3 L472.4 33.4 L472.9 33.5 L473.3 33.6 L473.8 33.6 L474.3 33.8 L474.7 33.9 L475.2 33.9 L475.6 34 L476.1 34 L476.5 34.1 L477 34.1 L477.4 34.2 L477.8 34.2 L478.3 34.5 L478.7 34.6 L479.1 34.6 L479.6 34.7 L480 34.8 L480.4 34.8 L480.8 34.9 L481.3 35 L481.7 35.1 L482.1 35.2 L482.5 35.3 L482.9 35.3 L483.3 35.4 L483.7 35.5 L484.1 35.5 L484.5 35.6 L484.9 35.8 L485.3 35.9 L485.7 35.9 L486.1 36 L486.5 36.1 L486.9 36.2 L487.3 36.2 L487.7 36.3 L488.1 36.5 L488.4 36.6 L488.8 36.6 L489.2 36.7 L489.6 36.8 L489.9 36.9 L490.3 36.9 L490.7 37 L491.1 37.1 L491.4 37.3 L491.8 37.3 L492.2 37.4 L492.5 37.5 L492.9 37.6 L493.2 37.7 L493.6 37.7 L493.9 37.8 L494.3 37.9 L494.7 38.1 L495 38.2 L495.4 38.3 L495.7 38.4 L496 38.5 L496.4 38.6 L496.7 38.7 L497.1 38.7 L497.4 38.8 L497.8 38.9 L498.1 39 L498.4 39.1 L498.8 39.2 L499.1 39.3 L499.4 39.4 L499.8 39.5 L500.1 39.6 L500.4 39.7 L500.7 39.8 L501.1 39.9 L501.4 39.9 L501.7 40 L502 40.2 L502.3 40.3 L502.7 40.3 L503 40.4 L503.3 40.5 L503.6 40.5 L503.9 40.8 L504.2 40.8 L504.5 40.9 L504.8 41.1 L505.1 41.1 L505.5 41.3 L505.8 41.3 L506.1 41.3 L506.4 41.5 L506.7 41.5 L507 41.6 L507.3 41.8 L507.6 41.9 L507.9 42 L508.2 42.1 L508.4 42.2 L508.7 42.2 L509 42.2 L509.3 42.4 L509.6 42.5 L509.9 42.6 L510.2 42.8 L510.5 43 L510.8 43.1 L511 43.2 L511.3 43.3 L511.6 43.4 L511.9 43.5 L512.2 43.5 L512.5 43.7 L512.7 43.8 L513 43.8 L513.3 43.9 L513.6 44.1 L513.8 44.1 L514.1 44.3 L514.4 44.4 L514.7 44.5 L514.9 44.5 L515.2 44.6 L515.5 44.8 L515.7 44.9 L516 45 L516.3 45.2 L516.5 45.3 L516.8 45.4 L517.1 45.5 L517.3 45.6 L517.6 45.7 L517.8 45.9 L518.1 46 L518.4 46.1 L518.6 46.3 L518.9 46.3 L519.1 46.4 L519.4 46.6 L519.6 46.8 L519.9 46.8 L520.1 46.9 L520.4 47 L520.6 47.1 L520.9 47.2 L521.1 47.5 L521.4 47.6 L521.6 47.8 L521.9 47.9 L522.1 47.9 L522.4 48.1 L522.6 48.2 L522.9 48.3 L523.1 48.4 L523.4 48.5 L523.6 48.8 L523.8 48.9 L524.1 49 L524.3 49.1 L524.6 49.2 L524.8 49.4 L525 49.5 L525.3 49.6 L525.5 49.8 L525.7 49.9 L526 50 L526.2 50 L526.4 50.2 L526.7 50.3 L526.9 50.5 L527.1 50.6 L527.4 50.8 L527.6 50.9 L527.8 51.1 L528 51.2 L528.3 51.3 L528.5 51.6 L528.7 51.7 L529 51.7 L529.2 51.8 L529.4 52.1 L529.6 52.2 L529.8 52.4 L530.1 52.6 L530.3 52.7 L530.5 52.8 L530.7 53 L531 53.4 L531.2 53.5 L531.4 53.6 L531.6 53.8 L531.8 53.9 L532 54.1 L532.3 54.2 L532.5 54.3 L532.7 54.5 L532.9 54.7 L533.1 54.8 L533.3 54.9 L533.5 55 L533.7 55.2 L534 55.4 L534.2 55.8 L534.4 55.9 L534.6 56.1 L534.8 56.2 L535 56.4 L535.2 56.5 L535.4 56.6 L535.6 56.9 L535.8 57 L536 57.2 L536.2 57.5 L536.4 57.6 L536.7 57.9 L536.9 58.1 L537.1 58.3 L537.3 58.4 L537.5 58.7 L537.7 58.7 L537.9 58.9 L538.1 59.3 L538.3 59.4 L538.5 59.7 L538.7 59.9 L538.9 60 L539.1 60.4 L539.3 60.6 L539.5 60.9 L539.6 60.9 L539.8 61.1 L540 61.3 L540.2 61.4 L540.4 61.5 L540.6 61.7 L540.8 61.8 L541 62 L541.2 62.1 L541.4 62.3 L541.6 62.8 L541.8 62.9 L542 63.1 L542.2 63.3 L542.3 63.6 L542.5 63.9 L542.7 64 L542.9 64.4 L543.1 64.5 L543.3 64.8 L543.5 65 L543.7 65.1 L543.8 65.5 L544 65.9 L544.2 66.1 L544.4 66.2 L544.6 66.7 L544.8 66.9 L544.9 67.3 L545.1 67.7 L545.3 67.8 L545.5 68.1 L545.7 68.3 L545.9 68.4 L546 68.7 L546.2 68.9 L546.4 69.2 L546.6 69.6 L546.7 69.7 L546.9 70.3 L547.1 70.4 L547.3 70.9 L547.5 71.3 L547.6 71.9 L547.8 72 L548 72.2 L548.2 72.9 L548.3 73.1 L548.5 73.9 L548.7 74.2 L548.9 74.4 L549 74.9 L549.2 75.2 L549.4 75.3 L549.6 75.5 L549.7 75.6 L549.9 76 L550.1 76.4 L550.2 77 L550.4 77.6 L550.6 77.9 L550.7 78.1 L550.9 78.6 L551.1 79 L551.3 79.2 L551.4 80.1 L551.6 80.3 L551.8 80.7 L551.9 81.2 L552.1 81.4 L552.3 82.2 L552.4 82.5 L552.6 83.4 L552.8 83.8 L552.9 84.2 L553.1 84.8 L553.3 85.5 L553.4 85.7 L553.6 86 L553.7 86.4 L553.9 88.1 L554.1 88.7 L554.2 89.2 L554.4 89.4 L554.6 90 L554.7 90.7 L554.9 91.7 L555 92.9 L555.2 93.7 L555.4 93.7 L555.5 94.6 L555.7 96.6 L555.8 96.7 L556 97.8 L556.1 98.5 L556.3 100.6 L556.5 100.9 L556.6 101.8 L556.8 103.1 L556.9 104.2 L557.1 106.4 L557.2 107.4 L557.4 108.2 L557.6 109.6 L557.7 110.5 L557.9 112.5 L558 114.5 L558.2 117.3" style="fill:none;stroke:var(--red);stroke-width:2" stroke-dasharray="5 4"/>
<text x="292.6" y="45.4" text-anchor="start" font-size="11" font-weight="600" style="fill:var(--red)">pure noise: everything matters a bit</text>
<text x="168.6" y="142.6" text-anchor="start" font-size="11" font-weight="600" style="fill:var(--blue)">the photo: a few pieces dominate</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Why compression works: a photo's singular values fall off fast. Random noise has no such structure, so you can't throw anything away.</figcaption>
</figure>

For random noise, the singular values are all roughly the same size, so dropping any of them loses as much as any other. For the photo, the first is about 200 times larger than the hundredth. Most of the matrix lives in a few directions. That pattern, fast-decaying singular values, turns up in almost every real dataset, and it's what makes huge problems tractable.

## PCA: the same thing, for data

Now take a dataset: $n$ samples, each with $d$ measurements, as an $n\times d$ matrix $X$. Subtract the mean of each column. **Principal component analysis** asks: which direction in $d$-dimensional space has the most variance? Which has the most variance perpendicular to that? And so on.

The variance along a unit direction $\mathbf{w}$ is

$$\frac{1}{n}\|X\mathbf{w}\|^2 = \mathbf{w}^\top \underbrace{\left(\tfrac{1}{n}X^\top X\right)}_{\text{covariance } C}\mathbf{w},$$

and maximizing $\mathbf{w}^\top C\mathbf{w}$ over unit vectors gives the top eigenvector of $C$ (a Lagrange-multiplier exercise worth doing once). Since $C = \frac1n X^\top X$, these eigenvectors are exactly the right singular vectors $\mathbf{v}_i$ of $X$, and the variance along each one is $\sigma_i^2/n$. **PCA is the SVD of the centered data matrix.** The principal directions are the $\mathbf{v}_i$; the coordinates of each sample along them are the columns of $U\Sigma$.

Here are 1,797 handwritten digits, each an 8×8 image, so a point in 64 dimensions. I projected them onto their first two principal components, without telling the algorithm which digit is which:

<figure style="margin:1.8em 0;text-align:center">
<svg viewBox="0 0 600 350" role="img" aria-label="Handwritten digits 0, 1, 4 and 7 projected onto their first two principal components form four mostly separate clouds of points" font-family="Roboto, sans-serif" fill="currentColor">
<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" style="fill:var(--muted)"/></marker></defs>
<line x1="80" y1="300" x2="420" y2="300" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="80" y1="20" x2="80" y2="300" style="stroke:var(--muted);stroke-width:1.5"/>
<line x1="104.3" y1="300" x2="104.3" y2="305" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="104.3" y="319" text-anchor="middle" font-size="11" font-weight="400">-30</text>
<line x1="177.1" y1="300" x2="177.1" y2="305" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="177.1" y="319" text-anchor="middle" font-size="11" font-weight="400">-15</text>
<line x1="250" y1="300" x2="250" y2="305" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="250" y="319" text-anchor="middle" font-size="11" font-weight="400">0</text>
<line x1="322.9" y1="300" x2="322.9" y2="305" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="322.9" y="319" text-anchor="middle" font-size="11" font-weight="400">15</text>
<line x1="395.7" y1="300" x2="395.7" y2="305" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="395.7" y="319" text-anchor="middle" font-size="11" font-weight="400">30</text>
<line x1="80" y1="280" x2="420" y2="280" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="280" x2="80" y2="280" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="284" text-anchor="end" font-size="11" font-weight="400">-30</text>
<line x1="80" y1="220" x2="420" y2="220" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="220" x2="80" y2="220" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="224" text-anchor="end" font-size="11" font-weight="400">-15</text>
<line x1="80" y1="160" x2="420" y2="160" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="160" x2="80" y2="160" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="164" text-anchor="end" font-size="11" font-weight="400">0</text>
<line x1="80" y1="100" x2="420" y2="100" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="100" x2="80" y2="100" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="104" text-anchor="end" font-size="11" font-weight="400">15</text>
<line x1="80" y1="40" x2="420" y2="40" style="stroke:var(--divider);stroke-width:1"/>
<line x1="75" y1="40" x2="80" y2="40" style="stroke:var(--muted);stroke-width:1.5"/>
<text x="72" y="44" text-anchor="end" font-size="11" font-weight="400">30</text>
<text x="250" y="338" text-anchor="middle" font-size="12" font-weight="400">first component</text>
<text x="32" y="160" text-anchor="middle" font-size="12" font-weight="400" transform="rotate(-90 32 160)">second component</text>
<circle cx="256.1" cy="245.1" r="2" style="fill:var(--blue)"/>
<circle cx="195.5" cy="227.7" r="2" style="fill:var(--blue)"/>
<circle cx="218.7" cy="237.9" r="2" style="fill:var(--blue)"/>
<circle cx="248.8" cy="266.4" r="2" style="fill:var(--blue)"/>
<circle cx="220.2" cy="223.6" r="2" style="fill:var(--blue)"/>
<circle cx="225.6" cy="243.1" r="2" style="fill:var(--blue)"/>
<circle cx="230.9" cy="243.5" r="2" style="fill:var(--blue)"/>
<circle cx="199.9" cy="216" r="2" style="fill:var(--blue)"/>
<circle cx="219.4" cy="240.4" r="2" style="fill:var(--blue)"/>
<circle cx="266.7" cy="251.4" r="2" style="fill:var(--blue)"/>
<circle cx="256.1" cy="255.2" r="2" style="fill:var(--blue)"/>
<circle cx="208.4" cy="254.1" r="2" style="fill:var(--blue)"/>
<circle cx="212.8" cy="244.4" r="2" style="fill:var(--blue)"/>
<circle cx="240.2" cy="256.5" r="2" style="fill:var(--blue)"/>
<circle cx="232.7" cy="246.1" r="2" style="fill:var(--blue)"/>
<circle cx="210.7" cy="249.1" r="2" style="fill:var(--blue)"/>
<circle cx="220.7" cy="243.4" r="2" style="fill:var(--blue)"/>
<circle cx="229.2" cy="250.3" r="2" style="fill:var(--blue)"/>
<circle cx="236.4" cy="257.1" r="2" style="fill:var(--blue)"/>
<circle cx="197.6" cy="224.7" r="2" style="fill:var(--blue)"/>
<circle cx="198.2" cy="245.8" r="2" style="fill:var(--blue)"/>
<circle cx="222.3" cy="257.7" r="2" style="fill:var(--blue)"/>
<circle cx="178.1" cy="225.1" r="2" style="fill:var(--blue)"/>
<circle cx="195" cy="242.5" r="2" style="fill:var(--blue)"/>
<circle cx="249.3" cy="260.3" r="2" style="fill:var(--blue)"/>
<circle cx="211.4" cy="252.8" r="2" style="fill:var(--blue)"/>
<circle cx="222.6" cy="235.2" r="2" style="fill:var(--blue)"/>
<circle cx="234.7" cy="243.3" r="2" style="fill:var(--blue)"/>
<circle cx="246.9" cy="243.3" r="2" style="fill:var(--blue)"/>
<circle cx="221.7" cy="234" r="2" style="fill:var(--blue)"/>
<circle cx="265.4" cy="235.9" r="2" style="fill:var(--blue)"/>
<circle cx="232.2" cy="242.2" r="2" style="fill:var(--blue)"/>
<circle cx="253" cy="259.4" r="2" style="fill:var(--blue)"/>
<circle cx="244.6" cy="245.3" r="2" style="fill:var(--blue)"/>
<circle cx="240.4" cy="242.9" r="2" style="fill:var(--blue)"/>
<circle cx="233.3" cy="258.3" r="2" style="fill:var(--blue)"/>
<circle cx="247.5" cy="232" r="2" style="fill:var(--blue)"/>
<circle cx="244.2" cy="241.3" r="2" style="fill:var(--blue)"/>
<circle cx="238" cy="256.3" r="2" style="fill:var(--blue)"/>
<circle cx="275.6" cy="260" r="2" style="fill:var(--blue)"/>
<circle cx="253.9" cy="259.8" r="2" style="fill:var(--blue)"/>
<circle cx="227.9" cy="256.1" r="2" style="fill:var(--blue)"/>
<circle cx="213.5" cy="228" r="2" style="fill:var(--blue)"/>
<circle cx="262.9" cy="250.3" r="2" style="fill:var(--blue)"/>
<circle cx="236.4" cy="266.1" r="2" style="fill:var(--blue)"/>
<circle cx="223.9" cy="245.9" r="2" style="fill:var(--blue)"/>
<circle cx="276.2" cy="264.6" r="2" style="fill:var(--blue)"/>
<circle cx="239.5" cy="235.4" r="2" style="fill:var(--blue)"/>
<circle cx="254.4" cy="255.4" r="2" style="fill:var(--blue)"/>
<circle cx="249.6" cy="268.3" r="2" style="fill:var(--blue)"/>
<circle cx="236.1" cy="249.7" r="2" style="fill:var(--blue)"/>
<circle cx="247" cy="249.3" r="2" style="fill:var(--blue)"/>
<circle cx="267.1" cy="256" r="2" style="fill:var(--blue)"/>
<circle cx="249.4" cy="247.8" r="2" style="fill:var(--blue)"/>
<circle cx="281.4" cy="233.2" r="2" style="fill:var(--blue)"/>
<circle cx="249" cy="248.7" r="2" style="fill:var(--blue)"/>
<circle cx="280.3" cy="252.7" r="2" style="fill:var(--blue)"/>
<circle cx="262.2" cy="258.7" r="2" style="fill:var(--blue)"/>
<circle cx="274.2" cy="276.7" r="2" style="fill:var(--blue)"/>
<circle cx="232.3" cy="244.8" r="2" style="fill:var(--blue)"/>
<circle cx="241.7" cy="235.6" r="2" style="fill:var(--blue)"/>
<circle cx="291.9" cy="232.2" r="2" style="fill:var(--blue)"/>
<circle cx="258.4" cy="240.7" r="2" style="fill:var(--blue)"/>
<circle cx="292.3" cy="236.9" r="2" style="fill:var(--blue)"/>
<circle cx="264.3" cy="258.6" r="2" style="fill:var(--blue)"/>
<circle cx="234.9" cy="253.7" r="2" style="fill:var(--blue)"/>
<circle cx="254.4" cy="206.1" r="2" style="fill:var(--blue)"/>
<circle cx="213.3" cy="244.5" r="2" style="fill:var(--blue)"/>
<circle cx="226" cy="237.4" r="2" style="fill:var(--blue)"/>
<circle cx="250.3" cy="260" r="2" style="fill:var(--blue)"/>
<circle cx="212.6" cy="249.6" r="2" style="fill:var(--blue)"/>
<circle cx="250.2" cy="212.8" r="2" style="fill:var(--blue)"/>
<circle cx="179.2" cy="197.6" r="2" style="fill:var(--blue)"/>
<circle cx="209.1" cy="240.2" r="2" style="fill:var(--blue)"/>
<circle cx="222.1" cy="231.2" r="2" style="fill:var(--blue)"/>
<circle cx="231.2" cy="252.7" r="2" style="fill:var(--blue)"/>
<circle cx="229.5" cy="250.4" r="2" style="fill:var(--blue)"/>
<circle cx="233.7" cy="229.1" r="2" style="fill:var(--blue)"/>
<circle cx="265.8" cy="238.8" r="2" style="fill:var(--blue)"/>
<circle cx="269.9" cy="266.1" r="2" style="fill:var(--blue)"/>
<circle cx="229.3" cy="232.3" r="2" style="fill:var(--blue)"/>
<circle cx="230.9" cy="261.1" r="2" style="fill:var(--blue)"/>
<circle cx="232.7" cy="254.2" r="2" style="fill:var(--blue)"/>
<circle cx="241.2" cy="231.2" r="2" style="fill:var(--blue)"/>
<circle cx="223.9" cy="229.1" r="2" style="fill:var(--blue)"/>
<circle cx="232.2" cy="246.9" r="2" style="fill:var(--blue)"/>
<circle cx="217.2" cy="249.6" r="2" style="fill:var(--blue)"/>
<circle cx="193.4" cy="212.5" r="2" style="fill:var(--blue)"/>
<circle cx="275" cy="245" r="2" style="fill:var(--blue)"/>
<circle cx="263.9" cy="251" r="2" style="fill:var(--blue)"/>
<circle cx="217" cy="243.7" r="2" style="fill:var(--blue)"/>
<circle cx="267.7" cy="259.8" r="2" style="fill:var(--blue)"/>
<circle cx="271.6" cy="251" r="2" style="fill:var(--blue)"/>
<circle cx="246.7" cy="257.9" r="2" style="fill:var(--blue)"/>
<circle cx="281.3" cy="251.2" r="2" style="fill:var(--blue)"/>
<circle cx="272.3" cy="251.8" r="2" style="fill:var(--blue)"/>
<circle cx="300" cy="256.3" r="2" style="fill:var(--blue)"/>
<circle cx="284" cy="239.3" r="2" style="fill:var(--blue)"/>
<circle cx="284.9" cy="255.8" r="2" style="fill:var(--blue)"/>
<circle cx="270.1" cy="252" r="2" style="fill:var(--blue)"/>
<circle cx="310" cy="240.4" r="2" style="fill:var(--blue)"/>
<circle cx="245.1" cy="244.5" r="2" style="fill:var(--blue)"/>
<circle cx="231.8" cy="265.2" r="2" style="fill:var(--blue)"/>
<circle cx="239.6" cy="251.6" r="2" style="fill:var(--blue)"/>
<circle cx="263.8" cy="255.9" r="2" style="fill:var(--blue)"/>
<circle cx="215.4" cy="262.6" r="2" style="fill:var(--blue)"/>
<circle cx="227.1" cy="233.5" r="2" style="fill:var(--blue)"/>
<circle cx="248.5" cy="240.2" r="2" style="fill:var(--blue)"/>
<circle cx="274.7" cy="269.5" r="2" style="fill:var(--blue)"/>
<circle cx="266.1" cy="248.7" r="2" style="fill:var(--blue)"/>
<circle cx="243.2" cy="272.1" r="2" style="fill:var(--blue)"/>
<circle cx="253.3" cy="280.4" r="2" style="fill:var(--blue)"/>
<circle cx="253.7" cy="247.5" r="2" style="fill:var(--blue)"/>
<circle cx="251.7" cy="264.7" r="2" style="fill:var(--blue)"/>
<circle cx="248" cy="250.7" r="2" style="fill:var(--blue)"/>
<circle cx="238.8" cy="232.9" r="2" style="fill:var(--blue)"/>
<circle cx="238.6" cy="230.5" r="2" style="fill:var(--blue)"/>
<circle cx="254.7" cy="208.7" r="2" style="fill:var(--blue)"/>
<circle cx="235.6" cy="250.9" r="2" style="fill:var(--blue)"/>
<circle cx="253.7" cy="251.4" r="2" style="fill:var(--blue)"/>
<circle cx="251.6" cy="237.6" r="2" style="fill:var(--blue)"/>
<circle cx="247.5" cy="226.3" r="2" style="fill:var(--blue)"/>
<circle cx="236.7" cy="214.9" r="2" style="fill:var(--blue)"/>
<circle cx="268.5" cy="207.1" r="2" style="fill:var(--blue)"/>
<circle cx="266.7" cy="228.6" r="2" style="fill:var(--blue)"/>
<circle cx="237.5" cy="236.9" r="2" style="fill:var(--blue)"/>
<circle cx="262.6" cy="189.5" r="2" style="fill:var(--blue)"/>
<circle cx="234.8" cy="256.4" r="2" style="fill:var(--blue)"/>
<circle cx="209.8" cy="257.5" r="2" style="fill:var(--blue)"/>
<circle cx="224.6" cy="271.6" r="2" style="fill:var(--blue)"/>
<circle cx="263.4" cy="275.9" r="2" style="fill:var(--blue)"/>
<circle cx="204.6" cy="214.6" r="2" style="fill:var(--blue)"/>
<circle cx="218.7" cy="264.6" r="2" style="fill:var(--blue)"/>
<circle cx="218.4" cy="261.2" r="2" style="fill:var(--blue)"/>
<circle cx="253.1" cy="258.5" r="2" style="fill:var(--blue)"/>
<circle cx="225.7" cy="241.3" r="2" style="fill:var(--blue)"/>
<circle cx="256.9" cy="248.7" r="2" style="fill:var(--blue)"/>
<circle cx="254.4" cy="250.9" r="2" style="fill:var(--blue)"/>
<circle cx="224.8" cy="267.1" r="2" style="fill:var(--blue)"/>
<circle cx="205.1" cy="226.6" r="2" style="fill:var(--blue)"/>
<circle cx="285.5" cy="239.8" r="2" style="fill:var(--blue)"/>
<circle cx="267.7" cy="236.8" r="2" style="fill:var(--blue)"/>
<circle cx="256.8" cy="232.6" r="2" style="fill:var(--blue)"/>
<circle cx="252.7" cy="242.9" r="2" style="fill:var(--blue)"/>
<circle cx="258.7" cy="246.3" r="2" style="fill:var(--blue)"/>
<circle cx="258.2" cy="250.9" r="2" style="fill:var(--blue)"/>
<circle cx="268.4" cy="241.3" r="2" style="fill:var(--blue)"/>
<circle cx="275.8" cy="274.5" r="2" style="fill:var(--blue)"/>
<circle cx="277.9" cy="257.3" r="2" style="fill:var(--blue)"/>
<circle cx="282.1" cy="267.9" r="2" style="fill:var(--blue)"/>
<circle cx="254.8" cy="242.8" r="2" style="fill:var(--blue)"/>
<circle cx="262.1" cy="251.7" r="2" style="fill:var(--blue)"/>
<circle cx="266.3" cy="237.8" r="2" style="fill:var(--blue)"/>
<circle cx="217.7" cy="255" r="2" style="fill:var(--blue)"/>
<circle cx="217.8" cy="254" r="2" style="fill:var(--blue)"/>
<circle cx="213" cy="236" r="2" style="fill:var(--blue)"/>
<circle cx="152.4" cy="178.4" r="2" style="fill:var(--blue)"/>
<circle cx="230.4" cy="260.3" r="2" style="fill:var(--blue)"/>
<circle cx="173.2" cy="212.1" r="2" style="fill:var(--blue)"/>
<circle cx="247.9" cy="215.2" r="2" style="fill:var(--blue)"/>
<circle cx="198.5" cy="238.9" r="2" style="fill:var(--blue)"/>
<circle cx="165.7" cy="220.9" r="2" style="fill:var(--blue)"/>
<circle cx="238.5" cy="275.2" r="2" style="fill:var(--blue)"/>
<circle cx="195.7" cy="243.1" r="2" style="fill:var(--blue)"/>
<circle cx="237.4" cy="243.8" r="2" style="fill:var(--blue)"/>
<circle cx="262.1" cy="244.9" r="2" style="fill:var(--blue)"/>
<circle cx="249.9" cy="254.2" r="2" style="fill:var(--blue)"/>
<circle cx="238.4" cy="242.9" r="2" style="fill:var(--blue)"/>
<circle cx="250.2" cy="255.3" r="2" style="fill:var(--blue)"/>
<circle cx="199.8" cy="240.9" r="2" style="fill:var(--blue)"/>
<circle cx="245" cy="233.7" r="2" style="fill:var(--blue)"/>
<circle cx="233.1" cy="252.5" r="2" style="fill:var(--blue)"/>
<circle cx="203.5" cy="202.4" r="2" style="fill:var(--blue)"/>
<circle cx="241.2" cy="227.6" r="2" style="fill:var(--blue)"/>
<circle cx="230.1" cy="233.3" r="2" style="fill:var(--blue)"/>
<circle cx="257.1" cy="232.1" r="2" style="fill:var(--blue)"/>
<circle cx="201.2" cy="228" r="2" style="fill:var(--blue)"/>
<circle cx="218.6" cy="242.3" r="2" style="fill:var(--blue)"/>
<circle cx="211.3" cy="76.9" r="2" style="fill:var(--red)"/>
<circle cx="235.4" cy="112" r="2" style="fill:var(--red)"/>
<circle cx="249.9" cy="118.7" r="2" style="fill:var(--red)"/>
<circle cx="236.3" cy="122.9" r="2" style="fill:var(--red)"/>
<circle cx="242" cy="117" r="2" style="fill:var(--red)"/>
<circle cx="234.2" cy="121.6" r="2" style="fill:var(--red)"/>
<circle cx="211.6" cy="116.6" r="2" style="fill:var(--red)"/>
<circle cx="249.1" cy="97.7" r="2" style="fill:var(--red)"/>
<circle cx="213.6" cy="76.5" r="2" style="fill:var(--red)"/>
<circle cx="234.8" cy="103.6" r="2" style="fill:var(--red)"/>
<circle cx="189" cy="79.1" r="2" style="fill:var(--red)"/>
<circle cx="153.2" cy="83.2" r="2" style="fill:var(--red)"/>
<circle cx="253.8" cy="123.1" r="2" style="fill:var(--red)"/>
<circle cx="269" cy="175.3" r="2" style="fill:var(--red)"/>
<circle cx="236.4" cy="130.9" r="2" style="fill:var(--red)"/>
<circle cx="260.8" cy="149.9" r="2" style="fill:var(--red)"/>
<circle cx="261.2" cy="146.4" r="2" style="fill:var(--red)"/>
<circle cx="259.3" cy="174.6" r="2" style="fill:var(--red)"/>
<circle cx="240" cy="130.4" r="2" style="fill:var(--red)"/>
<circle cx="215" cy="120.5" r="2" style="fill:var(--red)"/>
<circle cx="243" cy="138.2" r="2" style="fill:var(--red)"/>
<circle cx="244.8" cy="117.3" r="2" style="fill:var(--red)"/>
<circle cx="257.9" cy="159" r="2" style="fill:var(--red)"/>
<circle cx="213.2" cy="116.4" r="2" style="fill:var(--red)"/>
<circle cx="231" cy="116" r="2" style="fill:var(--red)"/>
<circle cx="203.7" cy="120.9" r="2" style="fill:var(--red)"/>
<circle cx="197.3" cy="75" r="2" style="fill:var(--red)"/>
<circle cx="207.4" cy="85.7" r="2" style="fill:var(--red)"/>
<circle cx="184.8" cy="87.9" r="2" style="fill:var(--red)"/>
<circle cx="181.2" cy="84.8" r="2" style="fill:var(--red)"/>
<circle cx="202.8" cy="92.6" r="2" style="fill:var(--red)"/>
<circle cx="222.8" cy="113.8" r="2" style="fill:var(--red)"/>
<circle cx="194.7" cy="78.4" r="2" style="fill:var(--red)"/>
<circle cx="209.8" cy="58.6" r="2" style="fill:var(--red)"/>
<circle cx="216.6" cy="77.5" r="2" style="fill:var(--red)"/>
<circle cx="196.9" cy="67.6" r="2" style="fill:var(--red)"/>
<circle cx="200.8" cy="77.1" r="2" style="fill:var(--red)"/>
<circle cx="233.2" cy="59" r="2" style="fill:var(--red)"/>
<circle cx="176.1" cy="109.6" r="2" style="fill:var(--red)"/>
<circle cx="279.4" cy="169.7" r="2" style="fill:var(--red)"/>
<circle cx="237.8" cy="118.2" r="2" style="fill:var(--red)"/>
<circle cx="228.1" cy="126.1" r="2" style="fill:var(--red)"/>
<circle cx="256.3" cy="146.3" r="2" style="fill:var(--red)"/>
<circle cx="242.7" cy="128.9" r="2" style="fill:var(--red)"/>
<circle cx="251.2" cy="146.6" r="2" style="fill:var(--red)"/>
<circle cx="252.3" cy="127.7" r="2" style="fill:var(--red)"/>
<circle cx="218.8" cy="109" r="2" style="fill:var(--red)"/>
<circle cx="188.5" cy="111.7" r="2" style="fill:var(--red)"/>
<circle cx="251.7" cy="117.5" r="2" style="fill:var(--red)"/>
<circle cx="243.2" cy="115.1" r="2" style="fill:var(--red)"/>
<circle cx="243.6" cy="136.6" r="2" style="fill:var(--red)"/>
<circle cx="239" cy="145.5" r="2" style="fill:var(--red)"/>
<circle cx="254.3" cy="137.4" r="2" style="fill:var(--red)"/>
<circle cx="251.1" cy="144" r="2" style="fill:var(--red)"/>
<circle cx="242.1" cy="134.2" r="2" style="fill:var(--red)"/>
<circle cx="214" cy="145.5" r="2" style="fill:var(--red)"/>
<circle cx="191.9" cy="148.7" r="2" style="fill:var(--red)"/>
<circle cx="203" cy="148.3" r="2" style="fill:var(--red)"/>
<circle cx="191.2" cy="155.6" r="2" style="fill:var(--red)"/>
<circle cx="209.9" cy="138.8" r="2" style="fill:var(--red)"/>
<circle cx="225.9" cy="141.1" r="2" style="fill:var(--red)"/>
<circle cx="206.6" cy="153" r="2" style="fill:var(--red)"/>
<circle cx="247.9" cy="122.8" r="2" style="fill:var(--red)"/>
<circle cx="211.6" cy="113.8" r="2" style="fill:var(--red)"/>
<circle cx="251" cy="135" r="2" style="fill:var(--red)"/>
<circle cx="200" cy="55.6" r="2" style="fill:var(--red)"/>
<circle cx="183.5" cy="96" r="2" style="fill:var(--red)"/>
<circle cx="161.9" cy="115.4" r="2" style="fill:var(--red)"/>
<circle cx="200.2" cy="71.2" r="2" style="fill:var(--red)"/>
<circle cx="199.6" cy="81.8" r="2" style="fill:var(--red)"/>
<circle cx="247.2" cy="63.2" r="2" style="fill:var(--red)"/>
<circle cx="176.4" cy="103.3" r="2" style="fill:var(--red)"/>
<circle cx="246.8" cy="54.8" r="2" style="fill:var(--red)"/>
<circle cx="210.9" cy="100.3" r="2" style="fill:var(--red)"/>
<circle cx="202" cy="92.4" r="2" style="fill:var(--red)"/>
<circle cx="182.8" cy="86.1" r="2" style="fill:var(--red)"/>
<circle cx="178.1" cy="89.9" r="2" style="fill:var(--red)"/>
<circle cx="197.8" cy="71.1" r="2" style="fill:var(--red)"/>
<circle cx="237.8" cy="52.8" r="2" style="fill:var(--red)"/>
<circle cx="262.2" cy="78.2" r="2" style="fill:var(--red)"/>
<circle cx="229.6" cy="54.9" r="2" style="fill:var(--red)"/>
<circle cx="189.8" cy="122.1" r="2" style="fill:var(--red)"/>
<circle cx="213.4" cy="84.2" r="2" style="fill:var(--red)"/>
<circle cx="250.2" cy="147.9" r="2" style="fill:var(--red)"/>
<circle cx="245.9" cy="74" r="2" style="fill:var(--red)"/>
<circle cx="196.5" cy="108.8" r="2" style="fill:var(--red)"/>
<circle cx="204.7" cy="81.2" r="2" style="fill:var(--red)"/>
<circle cx="199.8" cy="58.8" r="2" style="fill:var(--red)"/>
<circle cx="206.2" cy="70" r="2" style="fill:var(--red)"/>
<circle cx="222.2" cy="55.9" r="2" style="fill:var(--red)"/>
<circle cx="219.8" cy="55.5" r="2" style="fill:var(--red)"/>
<circle cx="235.9" cy="136.9" r="2" style="fill:var(--red)"/>
<circle cx="259.1" cy="132" r="2" style="fill:var(--red)"/>
<circle cx="212.3" cy="139.1" r="2" style="fill:var(--red)"/>
<circle cx="288.3" cy="163.9" r="2" style="fill:var(--red)"/>
<circle cx="275.2" cy="170" r="2" style="fill:var(--red)"/>
<circle cx="251.4" cy="159.6" r="2" style="fill:var(--red)"/>
<circle cx="274.7" cy="146" r="2" style="fill:var(--red)"/>
<circle cx="262.3" cy="150.6" r="2" style="fill:var(--red)"/>
<circle cx="231.6" cy="141.8" r="2" style="fill:var(--red)"/>
<circle cx="259.5" cy="138.2" r="2" style="fill:var(--red)"/>
<circle cx="260.7" cy="136.6" r="2" style="fill:var(--red)"/>
<circle cx="269.1" cy="154.3" r="2" style="fill:var(--red)"/>
<circle cx="251.8" cy="156.4" r="2" style="fill:var(--red)"/>
<circle cx="218.2" cy="96.3" r="2" style="fill:var(--red)"/>
<circle cx="207" cy="92" r="2" style="fill:var(--red)"/>
<circle cx="207.8" cy="61" r="2" style="fill:var(--red)"/>
<circle cx="205.5" cy="81" r="2" style="fill:var(--red)"/>
<circle cx="188.9" cy="70.9" r="2" style="fill:var(--red)"/>
<circle cx="166.7" cy="113.4" r="2" style="fill:var(--red)"/>
<circle cx="216.4" cy="59" r="2" style="fill:var(--red)"/>
<circle cx="186" cy="83.1" r="2" style="fill:var(--red)"/>
<circle cx="224.7" cy="64.9" r="2" style="fill:var(--red)"/>
<circle cx="243.9" cy="70.9" r="2" style="fill:var(--red)"/>
<circle cx="211.3" cy="66.8" r="2" style="fill:var(--red)"/>
<circle cx="179.9" cy="97.5" r="2" style="fill:var(--red)"/>
<circle cx="193.5" cy="73.4" r="2" style="fill:var(--red)"/>
<circle cx="222.2" cy="101.6" r="2" style="fill:var(--red)"/>
<circle cx="220" cy="116.2" r="2" style="fill:var(--red)"/>
<circle cx="209.3" cy="97.6" r="2" style="fill:var(--red)"/>
<circle cx="224" cy="70.3" r="2" style="fill:var(--red)"/>
<circle cx="226.2" cy="93.3" r="2" style="fill:var(--red)"/>
<circle cx="216.2" cy="54.2" r="2" style="fill:var(--red)"/>
<circle cx="201.4" cy="90.6" r="2" style="fill:var(--red)"/>
<circle cx="223.3" cy="52.6" r="2" style="fill:var(--red)"/>
<circle cx="249.4" cy="78.6" r="2" style="fill:var(--red)"/>
<circle cx="197.7" cy="69.8" r="2" style="fill:var(--red)"/>
<circle cx="189.7" cy="82.6" r="2" style="fill:var(--red)"/>
<circle cx="179" cy="128.6" r="2" style="fill:var(--red)"/>
<circle cx="184.5" cy="146.3" r="2" style="fill:var(--red)"/>
<circle cx="258.2" cy="168" r="2" style="fill:var(--red)"/>
<circle cx="217.4" cy="91.5" r="2" style="fill:var(--red)"/>
<circle cx="262.6" cy="188.8" r="2" style="fill:var(--red)"/>
<circle cx="200.1" cy="65.8" r="2" style="fill:var(--red)"/>
<circle cx="222.4" cy="52.5" r="2" style="fill:var(--red)"/>
<circle cx="240.4" cy="166.8" r="2" style="fill:var(--red)"/>
<circle cx="230" cy="62.2" r="2" style="fill:var(--red)"/>
<circle cx="228.8" cy="128.9" r="2" style="fill:var(--red)"/>
<circle cx="243.1" cy="80.1" r="2" style="fill:var(--red)"/>
<circle cx="237.5" cy="58.6" r="2" style="fill:var(--red)"/>
<circle cx="212.7" cy="67.3" r="2" style="fill:var(--red)"/>
<circle cx="197.6" cy="72.4" r="2" style="fill:var(--red)"/>
<circle cx="195.8" cy="88.5" r="2" style="fill:var(--red)"/>
<circle cx="273.8" cy="154.5" r="2" style="fill:var(--red)"/>
<circle cx="276.9" cy="178.8" r="2" style="fill:var(--red)"/>
<circle cx="265.1" cy="156.7" r="2" style="fill:var(--red)"/>
<circle cx="274.9" cy="201.4" r="2" style="fill:var(--red)"/>
<circle cx="283" cy="202.8" r="2" style="fill:var(--red)"/>
<circle cx="287" cy="202" r="2" style="fill:var(--red)"/>
<circle cx="285.6" cy="201.8" r="2" style="fill:var(--red)"/>
<circle cx="287.5" cy="216.4" r="2" style="fill:var(--red)"/>
<circle cx="291.6" cy="159" r="2" style="fill:var(--red)"/>
<circle cx="264.5" cy="160.7" r="2" style="fill:var(--red)"/>
<circle cx="285.7" cy="184.8" r="2" style="fill:var(--red)"/>
<circle cx="275.5" cy="216.9" r="2" style="fill:var(--red)"/>
<circle cx="287" cy="177.6" r="2" style="fill:var(--red)"/>
<circle cx="201.8" cy="65.2" r="2" style="fill:var(--red)"/>
<circle cx="204.5" cy="84.9" r="2" style="fill:var(--red)"/>
<circle cx="166.1" cy="103.2" r="2" style="fill:var(--red)"/>
<circle cx="220.2" cy="57.8" r="2" style="fill:var(--red)"/>
<circle cx="205.2" cy="67.9" r="2" style="fill:var(--red)"/>
<circle cx="171.3" cy="79.1" r="2" style="fill:var(--red)"/>
<circle cx="180.3" cy="70.2" r="2" style="fill:var(--red)"/>
<circle cx="199.4" cy="69.2" r="2" style="fill:var(--red)"/>
<circle cx="227.1" cy="70.2" r="2" style="fill:var(--red)"/>
<circle cx="214" cy="54.8" r="2" style="fill:var(--red)"/>
<circle cx="207.4" cy="56.8" r="2" style="fill:var(--red)"/>
<circle cx="219.6" cy="54" r="2" style="fill:var(--red)"/>
<circle cx="225.4" cy="63.2" r="2" style="fill:var(--red)"/>
<circle cx="197" cy="123.2" r="2" style="fill:var(--red)"/>
<circle cx="171.2" cy="91.8" r="2" style="fill:var(--red)"/>
<circle cx="193.3" cy="118.8" r="2" style="fill:var(--red)"/>
<circle cx="206.2" cy="110.7" r="2" style="fill:var(--red)"/>
<circle cx="198.1" cy="78.8" r="2" style="fill:var(--red)"/>
<circle cx="199.9" cy="95.9" r="2" style="fill:var(--red)"/>
<circle cx="200.3" cy="86" r="2" style="fill:var(--red)"/>
<circle cx="187.8" cy="114.9" r="2" style="fill:var(--red)"/>
<circle cx="240.8" cy="86.5" r="2" style="fill:var(--red)"/>
<circle cx="228" cy="69.4" r="2" style="fill:var(--red)"/>
<circle cx="166.7" cy="100.4" r="2" style="fill:var(--red)"/>
<circle cx="189" cy="107.4" r="2" style="fill:var(--red)"/>
<circle cx="199" cy="103.4" r="2" style="fill:var(--red)"/>
<circle cx="136.8" cy="177.1" r="2" style="fill:var(--green)"/>
<circle cx="131.2" cy="170.6" r="2" style="fill:var(--green)"/>
<circle cx="164.8" cy="178.5" r="2" style="fill:var(--green)"/>
<circle cx="128.4" cy="163.1" r="2" style="fill:var(--green)"/>
<circle cx="113.1" cy="189.7" r="2" style="fill:var(--green)"/>
<circle cx="155.5" cy="142.4" r="2" style="fill:var(--green)"/>
<circle cx="161.6" cy="107.1" r="2" style="fill:var(--green)"/>
<circle cx="140.4" cy="162.7" r="2" style="fill:var(--green)"/>
<circle cx="139.4" cy="179.9" r="2" style="fill:var(--green)"/>
<circle cx="168.2" cy="154.4" r="2" style="fill:var(--green)"/>
<circle cx="158.9" cy="170.8" r="2" style="fill:var(--green)"/>
<circle cx="168.8" cy="111.5" r="2" style="fill:var(--green)"/>
<circle cx="131" cy="164.9" r="2" style="fill:var(--green)"/>
<circle cx="160.5" cy="100.2" r="2" style="fill:var(--green)"/>
<circle cx="141.1" cy="116.5" r="2" style="fill:var(--green)"/>
<circle cx="154.6" cy="110.3" r="2" style="fill:var(--green)"/>
<circle cx="126.9" cy="109.6" r="2" style="fill:var(--green)"/>
<circle cx="151" cy="118.2" r="2" style="fill:var(--green)"/>
<circle cx="147.5" cy="108.9" r="2" style="fill:var(--green)"/>
<circle cx="122.5" cy="112.8" r="2" style="fill:var(--green)"/>
<circle cx="129.3" cy="107.6" r="2" style="fill:var(--green)"/>
<circle cx="149" cy="108.5" r="2" style="fill:var(--green)"/>
<circle cx="141.9" cy="96" r="2" style="fill:var(--green)"/>
<circle cx="164.8" cy="127.1" r="2" style="fill:var(--green)"/>
<circle cx="139.8" cy="106.9" r="2" style="fill:var(--green)"/>
<circle cx="148.4" cy="153.6" r="2" style="fill:var(--green)"/>
<circle cx="121.5" cy="144.2" r="2" style="fill:var(--green)"/>
<circle cx="136.4" cy="155.9" r="2" style="fill:var(--green)"/>
<circle cx="116.1" cy="176.5" r="2" style="fill:var(--green)"/>
<circle cx="109.7" cy="171" r="2" style="fill:var(--green)"/>
<circle cx="123.9" cy="170.3" r="2" style="fill:var(--green)"/>
<circle cx="121.7" cy="143.3" r="2" style="fill:var(--green)"/>
<circle cx="102.3" cy="191.2" r="2" style="fill:var(--green)"/>
<circle cx="149.5" cy="134.4" r="2" style="fill:var(--green)"/>
<circle cx="106.9" cy="197.5" r="2" style="fill:var(--green)"/>
<circle cx="113.5" cy="157.2" r="2" style="fill:var(--green)"/>
<circle cx="109.9" cy="166.7" r="2" style="fill:var(--green)"/>
<circle cx="119.6" cy="155.1" r="2" style="fill:var(--green)"/>
<circle cx="163.6" cy="144.9" r="2" style="fill:var(--green)"/>
<circle cx="143.2" cy="121.1" r="2" style="fill:var(--green)"/>
<circle cx="142.7" cy="127.5" r="2" style="fill:var(--green)"/>
<circle cx="156.8" cy="134.5" r="2" style="fill:var(--green)"/>
<circle cx="140.3" cy="140.8" r="2" style="fill:var(--green)"/>
<circle cx="151.8" cy="135.4" r="2" style="fill:var(--green)"/>
<circle cx="165.7" cy="164.2" r="2" style="fill:var(--green)"/>
<circle cx="146.6" cy="142.1" r="2" style="fill:var(--green)"/>
<circle cx="149" cy="131.5" r="2" style="fill:var(--green)"/>
<circle cx="177.4" cy="146.5" r="2" style="fill:var(--green)"/>
<circle cx="145.2" cy="143.6" r="2" style="fill:var(--green)"/>
<circle cx="151.3" cy="152.6" r="2" style="fill:var(--green)"/>
<circle cx="157.6" cy="122" r="2" style="fill:var(--green)"/>
<circle cx="155.9" cy="134.3" r="2" style="fill:var(--green)"/>
<circle cx="192.5" cy="129.4" r="2" style="fill:var(--green)"/>
<circle cx="141.6" cy="154.7" r="2" style="fill:var(--green)"/>
<circle cx="156.9" cy="148.7" r="2" style="fill:var(--green)"/>
<circle cx="129.8" cy="149.9" r="2" style="fill:var(--green)"/>
<circle cx="178.8" cy="123.4" r="2" style="fill:var(--green)"/>
<circle cx="168.2" cy="134.1" r="2" style="fill:var(--green)"/>
<circle cx="159.9" cy="151.8" r="2" style="fill:var(--green)"/>
<circle cx="153.7" cy="145.8" r="2" style="fill:var(--green)"/>
<circle cx="174" cy="160.9" r="2" style="fill:var(--green)"/>
<circle cx="131.5" cy="156.7" r="2" style="fill:var(--green)"/>
<circle cx="189.7" cy="135" r="2" style="fill:var(--green)"/>
<circle cx="176.9" cy="142.7" r="2" style="fill:var(--green)"/>
<circle cx="137" cy="118.2" r="2" style="fill:var(--green)"/>
<circle cx="118.1" cy="122.9" r="2" style="fill:var(--green)"/>
<circle cx="167.1" cy="145.2" r="2" style="fill:var(--green)"/>
<circle cx="160.8" cy="117.5" r="2" style="fill:var(--green)"/>
<circle cx="173.6" cy="136.4" r="2" style="fill:var(--green)"/>
<circle cx="141.4" cy="133.2" r="2" style="fill:var(--green)"/>
<circle cx="127.7" cy="133" r="2" style="fill:var(--green)"/>
<circle cx="155.2" cy="137.6" r="2" style="fill:var(--green)"/>
<circle cx="212.3" cy="112.8" r="2" style="fill:var(--green)"/>
<circle cx="177.4" cy="157.3" r="2" style="fill:var(--green)"/>
<circle cx="172.3" cy="120.5" r="2" style="fill:var(--green)"/>
<circle cx="136.3" cy="170.3" r="2" style="fill:var(--green)"/>
<circle cx="182.9" cy="114.7" r="2" style="fill:var(--green)"/>
<circle cx="112.9" cy="172.5" r="2" style="fill:var(--green)"/>
<circle cx="105.2" cy="143.3" r="2" style="fill:var(--green)"/>
<circle cx="125" cy="169.9" r="2" style="fill:var(--green)"/>
<circle cx="109.4" cy="172.6" r="2" style="fill:var(--green)"/>
<circle cx="119" cy="156.4" r="2" style="fill:var(--green)"/>
<circle cx="109.8" cy="157.1" r="2" style="fill:var(--green)"/>
<circle cx="127.1" cy="214.6" r="2" style="fill:var(--green)"/>
<circle cx="126.6" cy="169.4" r="2" style="fill:var(--green)"/>
<circle cx="125.3" cy="177.5" r="2" style="fill:var(--green)"/>
<circle cx="117.5" cy="157.8" r="2" style="fill:var(--green)"/>
<circle cx="110.3" cy="158.6" r="2" style="fill:var(--green)"/>
<circle cx="106.4" cy="175.7" r="2" style="fill:var(--green)"/>
<circle cx="121.6" cy="198" r="2" style="fill:var(--green)"/>
<circle cx="112.9" cy="198.5" r="2" style="fill:var(--green)"/>
<circle cx="110.3" cy="187.7" r="2" style="fill:var(--green)"/>
<circle cx="150.8" cy="182" r="2" style="fill:var(--green)"/>
<circle cx="139.7" cy="174.6" r="2" style="fill:var(--green)"/>
<circle cx="168.5" cy="186.8" r="2" style="fill:var(--green)"/>
<circle cx="153.4" cy="159.4" r="2" style="fill:var(--green)"/>
<circle cx="144.8" cy="216.1" r="2" style="fill:var(--green)"/>
<circle cx="183.6" cy="186.8" r="2" style="fill:var(--green)"/>
<circle cx="140.9" cy="154.1" r="2" style="fill:var(--green)"/>
<circle cx="117.7" cy="172.5" r="2" style="fill:var(--green)"/>
<circle cx="150.3" cy="179.4" r="2" style="fill:var(--green)"/>
<circle cx="183.9" cy="144.4" r="2" style="fill:var(--green)"/>
<circle cx="131.3" cy="148.6" r="2" style="fill:var(--green)"/>
<circle cx="167.4" cy="152.6" r="2" style="fill:var(--green)"/>
<circle cx="179.6" cy="164.2" r="2" style="fill:var(--green)"/>
<circle cx="146.7" cy="164.1" r="2" style="fill:var(--green)"/>
<circle cx="170" cy="186.6" r="2" style="fill:var(--green)"/>
<circle cx="162.1" cy="160.6" r="2" style="fill:var(--green)"/>
<circle cx="225.2" cy="128.7" r="2" style="fill:var(--green)"/>
<circle cx="165.8" cy="154" r="2" style="fill:var(--green)"/>
<circle cx="151.9" cy="134.9" r="2" style="fill:var(--green)"/>
<circle cx="136.7" cy="171.6" r="2" style="fill:var(--green)"/>
<circle cx="123.5" cy="196.7" r="2" style="fill:var(--green)"/>
<circle cx="180.3" cy="172.8" r="2" style="fill:var(--green)"/>
<circle cx="134.6" cy="172.9" r="2" style="fill:var(--green)"/>
<circle cx="164.6" cy="131.2" r="2" style="fill:var(--green)"/>
<circle cx="120" cy="167.5" r="2" style="fill:var(--green)"/>
<circle cx="117.4" cy="196.1" r="2" style="fill:var(--green)"/>
<circle cx="147.9" cy="164.1" r="2" style="fill:var(--green)"/>
<circle cx="114" cy="200.8" r="2" style="fill:var(--green)"/>
<circle cx="122.9" cy="210.7" r="2" style="fill:var(--green)"/>
<circle cx="117.1" cy="175.2" r="2" style="fill:var(--green)"/>
<circle cx="109.2" cy="164.8" r="2" style="fill:var(--green)"/>
<circle cx="115" cy="186.1" r="2" style="fill:var(--green)"/>
<circle cx="106.6" cy="187.2" r="2" style="fill:var(--green)"/>
<circle cx="134" cy="184.5" r="2" style="fill:var(--green)"/>
<circle cx="104.4" cy="192" r="2" style="fill:var(--green)"/>
<circle cx="113.4" cy="200" r="2" style="fill:var(--green)"/>
<circle cx="170.5" cy="167" r="2" style="fill:var(--green)"/>
<circle cx="136.1" cy="204.3" r="2" style="fill:var(--green)"/>
<circle cx="150.3" cy="231.4" r="2" style="fill:var(--green)"/>
<circle cx="160.8" cy="189.1" r="2" style="fill:var(--green)"/>
<circle cx="130.8" cy="209.8" r="2" style="fill:var(--green)"/>
<circle cx="136.3" cy="203" r="2" style="fill:var(--green)"/>
<circle cx="106.8" cy="186.7" r="2" style="fill:var(--green)"/>
<circle cx="129.8" cy="201.2" r="2" style="fill:var(--green)"/>
<circle cx="148" cy="213" r="2" style="fill:var(--green)"/>
<circle cx="109.9" cy="168" r="2" style="fill:var(--green)"/>
<circle cx="127.6" cy="205" r="2" style="fill:var(--green)"/>
<circle cx="121.5" cy="204.8" r="2" style="fill:var(--green)"/>
<circle cx="126.8" cy="196.2" r="2" style="fill:var(--green)"/>
<circle cx="110.9" cy="198.9" r="2" style="fill:var(--green)"/>
<circle cx="162.1" cy="148.2" r="2" style="fill:var(--green)"/>
<circle cx="124.7" cy="157.8" r="2" style="fill:var(--green)"/>
<circle cx="128.4" cy="145.2" r="2" style="fill:var(--green)"/>
<circle cx="120.4" cy="162.7" r="2" style="fill:var(--green)"/>
<circle cx="135.2" cy="151.1" r="2" style="fill:var(--green)"/>
<circle cx="125" cy="149.9" r="2" style="fill:var(--green)"/>
<circle cx="120.1" cy="163.9" r="2" style="fill:var(--green)"/>
<circle cx="128.1" cy="143.6" r="2" style="fill:var(--green)"/>
<circle cx="131.4" cy="140" r="2" style="fill:var(--green)"/>
<circle cx="120.1" cy="160.1" r="2" style="fill:var(--green)"/>
<circle cx="159.7" cy="130.4" r="2" style="fill:var(--green)"/>
<circle cx="118.8" cy="150.8" r="2" style="fill:var(--green)"/>
<circle cx="116.3" cy="138" r="2" style="fill:var(--green)"/>
<circle cx="141.9" cy="154.2" r="2" style="fill:var(--green)"/>
<circle cx="133" cy="157.9" r="2" style="fill:var(--green)"/>
<circle cx="150.3" cy="151.5" r="2" style="fill:var(--green)"/>
<circle cx="117.5" cy="164.7" r="2" style="fill:var(--green)"/>
<circle cx="171.6" cy="134.8" r="2" style="fill:var(--green)"/>
<circle cx="284.4" cy="88.1" r="2" style="fill:var(--green)"/>
<circle cx="255.9" cy="92" r="2" style="fill:var(--green)"/>
<circle cx="112.6" cy="177.3" r="2" style="fill:var(--green)"/>
<circle cx="122.3" cy="147.8" r="2" style="fill:var(--green)"/>
<circle cx="134.6" cy="160.6" r="2" style="fill:var(--green)"/>
<circle cx="169.9" cy="121" r="2" style="fill:var(--green)"/>
<circle cx="287.7" cy="104.1" r="2" style="fill:var(--green)"/>
<circle cx="120.4" cy="163" r="2" style="fill:var(--green)"/>
<circle cx="181.3" cy="148.5" r="2" style="fill:var(--green)"/>
<circle cx="108.7" cy="177.8" r="2" style="fill:var(--green)"/>
<circle cx="115" cy="181.3" r="2" style="fill:var(--green)"/>
<circle cx="118.4" cy="168.7" r="2" style="fill:var(--green)"/>
<circle cx="109.2" cy="159" r="2" style="fill:var(--green)"/>
<circle cx="127.8" cy="160.8" r="2" style="fill:var(--green)"/>
<circle cx="135.3" cy="184.4" r="2" style="fill:var(--green)"/>
<circle cx="111.9" cy="209" r="2" style="fill:var(--green)"/>
<circle cx="135.4" cy="173.6" r="2" style="fill:var(--green)"/>
<circle cx="151.7" cy="169.5" r="2" style="fill:var(--green)"/>
<circle cx="119.8" cy="168.9" r="2" style="fill:var(--green)"/>
<circle cx="113.1" cy="191.1" r="2" style="fill:var(--green)"/>
<circle cx="96" cy="171.1" r="2" style="fill:var(--green)"/>
<circle cx="264.3" cy="75.7" r="2" style="fill:var(--yellow)"/>
<circle cx="222.7" cy="108.3" r="2" style="fill:var(--yellow)"/>
<circle cx="226.8" cy="139.3" r="2" style="fill:var(--yellow)"/>
<circle cx="222.5" cy="118.5" r="2" style="fill:var(--yellow)"/>
<circle cx="267.3" cy="84.3" r="2" style="fill:var(--yellow)"/>
<circle cx="216.5" cy="106.7" r="2" style="fill:var(--yellow)"/>
<circle cx="226.8" cy="113" r="2" style="fill:var(--yellow)"/>
<circle cx="243.5" cy="81.5" r="2" style="fill:var(--yellow)"/>
<circle cx="218.3" cy="145.1" r="2" style="fill:var(--yellow)"/>
<circle cx="250.8" cy="90.1" r="2" style="fill:var(--yellow)"/>
<circle cx="232.1" cy="114.6" r="2" style="fill:var(--yellow)"/>
<circle cx="238.5" cy="89.4" r="2" style="fill:var(--yellow)"/>
<circle cx="248.6" cy="96.2" r="2" style="fill:var(--yellow)"/>
<circle cx="244.8" cy="88.1" r="2" style="fill:var(--yellow)"/>
<circle cx="226.3" cy="78.4" r="2" style="fill:var(--yellow)"/>
<circle cx="231.3" cy="81.5" r="2" style="fill:var(--yellow)"/>
<circle cx="249.4" cy="80" r="2" style="fill:var(--yellow)"/>
<circle cx="260.8" cy="81.8" r="2" style="fill:var(--yellow)"/>
<circle cx="246.2" cy="71.2" r="2" style="fill:var(--yellow)"/>
<circle cx="206.7" cy="75.7" r="2" style="fill:var(--yellow)"/>
<circle cx="244.5" cy="65.5" r="2" style="fill:var(--yellow)"/>
<circle cx="222.2" cy="80.9" r="2" style="fill:var(--yellow)"/>
<circle cx="258" cy="73" r="2" style="fill:var(--yellow)"/>
<circle cx="251" cy="76.5" r="2" style="fill:var(--yellow)"/>
<circle cx="223.2" cy="78.1" r="2" style="fill:var(--yellow)"/>
<circle cx="277.7" cy="70.6" r="2" style="fill:var(--yellow)"/>
<circle cx="244.8" cy="88.9" r="2" style="fill:var(--yellow)"/>
<circle cx="213.6" cy="102.4" r="2" style="fill:var(--yellow)"/>
<circle cx="270.5" cy="89.1" r="2" style="fill:var(--yellow)"/>
<circle cx="243.4" cy="105.1" r="2" style="fill:var(--yellow)"/>
<circle cx="275.5" cy="81.8" r="2" style="fill:var(--yellow)"/>
<circle cx="240.8" cy="93.4" r="2" style="fill:var(--yellow)"/>
<circle cx="237.2" cy="103" r="2" style="fill:var(--yellow)"/>
<circle cx="245.3" cy="103.2" r="2" style="fill:var(--yellow)"/>
<circle cx="259.6" cy="90.4" r="2" style="fill:var(--yellow)"/>
<circle cx="228.8" cy="91.9" r="2" style="fill:var(--yellow)"/>
<circle cx="249.3" cy="96" r="2" style="fill:var(--yellow)"/>
<circle cx="224.9" cy="112.3" r="2" style="fill:var(--yellow)"/>
<circle cx="237.6" cy="125.8" r="2" style="fill:var(--yellow)"/>
<circle cx="233.6" cy="138.1" r="2" style="fill:var(--yellow)"/>
<circle cx="219.6" cy="141.2" r="2" style="fill:var(--yellow)"/>
<circle cx="215" cy="152.3" r="2" style="fill:var(--yellow)"/>
<circle cx="271.1" cy="93.6" r="2" style="fill:var(--yellow)"/>
<circle cx="237.7" cy="131.6" r="2" style="fill:var(--yellow)"/>
<circle cx="220" cy="157.4" r="2" style="fill:var(--yellow)"/>
<circle cx="207.1" cy="162.8" r="2" style="fill:var(--yellow)"/>
<circle cx="275.7" cy="103.5" r="2" style="fill:var(--yellow)"/>
<circle cx="257.5" cy="150.9" r="2" style="fill:var(--yellow)"/>
<circle cx="226.6" cy="135.1" r="2" style="fill:var(--yellow)"/>
<circle cx="236" cy="150.7" r="2" style="fill:var(--yellow)"/>
<circle cx="256.8" cy="115.1" r="2" style="fill:var(--yellow)"/>
<circle cx="278.3" cy="86.1" r="2" style="fill:var(--yellow)"/>
<circle cx="285.1" cy="71.1" r="2" style="fill:var(--yellow)"/>
<circle cx="261.9" cy="96" r="2" style="fill:var(--yellow)"/>
<circle cx="231.7" cy="93.6" r="2" style="fill:var(--yellow)"/>
<circle cx="271" cy="79.3" r="2" style="fill:var(--yellow)"/>
<circle cx="277.9" cy="93.4" r="2" style="fill:var(--yellow)"/>
<circle cx="256.8" cy="82.7" r="2" style="fill:var(--yellow)"/>
<circle cx="276.6" cy="76.3" r="2" style="fill:var(--yellow)"/>
<circle cx="260.2" cy="76.4" r="2" style="fill:var(--yellow)"/>
<circle cx="237" cy="82.5" r="2" style="fill:var(--yellow)"/>
<circle cx="272.5" cy="78.4" r="2" style="fill:var(--yellow)"/>
<circle cx="264.4" cy="90.1" r="2" style="fill:var(--yellow)"/>
<circle cx="281" cy="71.1" r="2" style="fill:var(--yellow)"/>
<circle cx="257.7" cy="89.3" r="2" style="fill:var(--yellow)"/>
<circle cx="239.7" cy="84.3" r="2" style="fill:var(--yellow)"/>
<circle cx="230.5" cy="108.5" r="2" style="fill:var(--yellow)"/>
<circle cx="179" cy="131.1" r="2" style="fill:var(--yellow)"/>
<circle cx="211.3" cy="126.5" r="2" style="fill:var(--yellow)"/>
<circle cx="230" cy="95.1" r="2" style="fill:var(--yellow)"/>
<circle cx="247.3" cy="91.8" r="2" style="fill:var(--yellow)"/>
<circle cx="231.6" cy="105.8" r="2" style="fill:var(--yellow)"/>
<circle cx="202.5" cy="120.4" r="2" style="fill:var(--yellow)"/>
<circle cx="212.5" cy="101.6" r="2" style="fill:var(--yellow)"/>
<circle cx="222.3" cy="110" r="2" style="fill:var(--yellow)"/>
<circle cx="188.3" cy="127.1" r="2" style="fill:var(--yellow)"/>
<circle cx="261.6" cy="80.5" r="2" style="fill:var(--yellow)"/>
<circle cx="261.4" cy="95.1" r="2" style="fill:var(--yellow)"/>
<circle cx="264" cy="74.8" r="2" style="fill:var(--yellow)"/>
<circle cx="283.2" cy="68.9" r="2" style="fill:var(--yellow)"/>
<circle cx="289.6" cy="87.7" r="2" style="fill:var(--yellow)"/>
<circle cx="265.2" cy="91.8" r="2" style="fill:var(--yellow)"/>
<circle cx="236.4" cy="94.2" r="2" style="fill:var(--yellow)"/>
<circle cx="285.9" cy="77.6" r="2" style="fill:var(--yellow)"/>
<circle cx="275.5" cy="85.2" r="2" style="fill:var(--yellow)"/>
<circle cx="246.1" cy="90.6" r="2" style="fill:var(--yellow)"/>
<circle cx="255.8" cy="75" r="2" style="fill:var(--yellow)"/>
<circle cx="250" cy="85.6" r="2" style="fill:var(--yellow)"/>
<circle cx="261.2" cy="83" r="2" style="fill:var(--yellow)"/>
<circle cx="288.1" cy="79.4" r="2" style="fill:var(--yellow)"/>
<circle cx="224.8" cy="125.8" r="2" style="fill:var(--yellow)"/>
<circle cx="265.1" cy="104.3" r="2" style="fill:var(--yellow)"/>
<circle cx="248.4" cy="107.6" r="2" style="fill:var(--yellow)"/>
<circle cx="232.9" cy="100.9" r="2" style="fill:var(--yellow)"/>
<circle cx="236.4" cy="109" r="2" style="fill:var(--yellow)"/>
<circle cx="238.3" cy="109.3" r="2" style="fill:var(--yellow)"/>
<circle cx="247.3" cy="103.9" r="2" style="fill:var(--yellow)"/>
<circle cx="262.5" cy="89.1" r="2" style="fill:var(--yellow)"/>
<circle cx="224" cy="103.5" r="2" style="fill:var(--yellow)"/>
<circle cx="234.2" cy="110.7" r="2" style="fill:var(--yellow)"/>
<circle cx="257.1" cy="100" r="2" style="fill:var(--yellow)"/>
<circle cx="243.7" cy="103" r="2" style="fill:var(--yellow)"/>
<circle cx="276" cy="86.8" r="2" style="fill:var(--yellow)"/>
<circle cx="250.2" cy="96" r="2" style="fill:var(--yellow)"/>
<circle cx="256.1" cy="102.1" r="2" style="fill:var(--yellow)"/>
<circle cx="274.1" cy="98.9" r="2" style="fill:var(--yellow)"/>
<circle cx="264.7" cy="100.9" r="2" style="fill:var(--yellow)"/>
<circle cx="277" cy="99.3" r="2" style="fill:var(--yellow)"/>
<circle cx="268.5" cy="81" r="2" style="fill:var(--yellow)"/>
<circle cx="271.9" cy="96.2" r="2" style="fill:var(--yellow)"/>
<circle cx="238.8" cy="98.8" r="2" style="fill:var(--yellow)"/>
<circle cx="242.9" cy="96.9" r="2" style="fill:var(--yellow)"/>
<circle cx="287.6" cy="81.8" r="2" style="fill:var(--yellow)"/>
<circle cx="260.6" cy="100.3" r="2" style="fill:var(--yellow)"/>
<circle cx="286" cy="87.5" r="2" style="fill:var(--yellow)"/>
<circle cx="284.2" cy="84.1" r="2" style="fill:var(--yellow)"/>
<circle cx="256.8" cy="91.9" r="2" style="fill:var(--yellow)"/>
<circle cx="252.8" cy="96.4" r="2" style="fill:var(--yellow)"/>
<circle cx="278.7" cy="93.1" r="2" style="fill:var(--yellow)"/>
<circle cx="279.3" cy="80" r="2" style="fill:var(--yellow)"/>
<circle cx="258.5" cy="77.7" r="2" style="fill:var(--yellow)"/>
<circle cx="271" cy="83.9" r="2" style="fill:var(--yellow)"/>
<circle cx="288.6" cy="91.7" r="2" style="fill:var(--yellow)"/>
<circle cx="262.9" cy="92" r="2" style="fill:var(--yellow)"/>
<circle cx="260.9" cy="85.1" r="2" style="fill:var(--yellow)"/>
<circle cx="293.1" cy="91.6" r="2" style="fill:var(--yellow)"/>
<circle cx="253.7" cy="84.9" r="2" style="fill:var(--yellow)"/>
<circle cx="286.5" cy="75" r="2" style="fill:var(--yellow)"/>
<circle cx="272.4" cy="86" r="2" style="fill:var(--yellow)"/>
<circle cx="293" cy="91.1" r="2" style="fill:var(--yellow)"/>
<circle cx="311.6" cy="86.4" r="2" style="fill:var(--yellow)"/>
<circle cx="294.3" cy="107.9" r="2" style="fill:var(--yellow)"/>
<circle cx="311.7" cy="95.9" r="2" style="fill:var(--yellow)"/>
<circle cx="298.8" cy="83.4" r="2" style="fill:var(--yellow)"/>
<circle cx="280.7" cy="83.5" r="2" style="fill:var(--yellow)"/>
<circle cx="290.7" cy="78" r="2" style="fill:var(--yellow)"/>
<circle cx="257.2" cy="86.1" r="2" style="fill:var(--yellow)"/>
<circle cx="249.9" cy="98.3" r="2" style="fill:var(--yellow)"/>
<circle cx="263.5" cy="90.1" r="2" style="fill:var(--yellow)"/>
<circle cx="246.7" cy="100" r="2" style="fill:var(--yellow)"/>
<circle cx="282.3" cy="87" r="2" style="fill:var(--yellow)"/>
<circle cx="221.5" cy="116.4" r="2" style="fill:var(--yellow)"/>
<circle cx="241.8" cy="118.4" r="2" style="fill:var(--yellow)"/>
<circle cx="238" cy="108.4" r="2" style="fill:var(--yellow)"/>
<circle cx="264.7" cy="100.7" r="2" style="fill:var(--yellow)"/>
<circle cx="223.2" cy="121.8" r="2" style="fill:var(--yellow)"/>
<circle cx="219.4" cy="115" r="2" style="fill:var(--yellow)"/>
<circle cx="254.2" cy="92.9" r="2" style="fill:var(--yellow)"/>
<circle cx="272.4" cy="115.2" r="2" style="fill:var(--yellow)"/>
<circle cx="257.3" cy="105.6" r="2" style="fill:var(--yellow)"/>
<circle cx="261.4" cy="113.1" r="2" style="fill:var(--yellow)"/>
<circle cx="241.7" cy="126.7" r="2" style="fill:var(--yellow)"/>
<circle cx="252" cy="107.8" r="2" style="fill:var(--yellow)"/>
<circle cx="238.3" cy="118.3" r="2" style="fill:var(--yellow)"/>
<circle cx="285" cy="85" r="2" style="fill:var(--yellow)"/>
<circle cx="289.2" cy="74.3" r="2" style="fill:var(--yellow)"/>
<circle cx="249.1" cy="88.4" r="2" style="fill:var(--yellow)"/>
<circle cx="265.7" cy="101.1" r="2" style="fill:var(--yellow)"/>
<circle cx="218.9" cy="127.9" r="2" style="fill:var(--yellow)"/>
<circle cx="284.4" cy="92.4" r="2" style="fill:var(--yellow)"/>
<circle cx="249.9" cy="88.5" r="2" style="fill:var(--yellow)"/>
<circle cx="242.5" cy="103.4" r="2" style="fill:var(--yellow)"/>
<circle cx="294.6" cy="96.5" r="2" style="fill:var(--yellow)"/>
<circle cx="208.3" cy="86.8" r="2" style="fill:var(--yellow)"/>
<circle cx="228.1" cy="83.2" r="2" style="fill:var(--yellow)"/>
<circle cx="260.8" cy="106.8" r="2" style="fill:var(--yellow)"/>
<circle cx="264.7" cy="72.9" r="2" style="fill:var(--yellow)"/>
<circle cx="207.7" cy="106.9" r="2" style="fill:var(--yellow)"/>
<circle cx="250.1" cy="67.6" r="2" style="fill:var(--yellow)"/>
<circle cx="227.3" cy="102.3" r="2" style="fill:var(--yellow)"/>
<circle cx="231.7" cy="96.4" r="2" style="fill:var(--yellow)"/>
<circle cx="228.1" cy="87.6" r="2" style="fill:var(--yellow)"/>
<circle cx="229.3" cy="90.8" r="2" style="fill:var(--yellow)"/>
<circle cx="196.5" cy="96.9" r="2" style="fill:var(--yellow)"/>
<circle cx="188.5" cy="84.1" r="2" style="fill:var(--yellow)"/>
<circle cx="253.1" cy="76.8" r="2" style="fill:var(--yellow)"/>
<circle cx="265.2" cy="65.2" r="2" style="fill:var(--yellow)"/>
<circle cx="233.7" cy="82.5" r="2" style="fill:var(--yellow)"/>
<circle cx="231.1" cy="85" r="2" style="fill:var(--yellow)"/>
<line x1="440" y1="36" x2="462" y2="36" style="stroke:var(--blue);stroke-width:2.5"/>
<text x="468" y="40" text-anchor="start" font-size="11" font-weight="400">digit 0</text>
<line x1="440" y1="58" x2="462" y2="58" style="stroke:var(--red);stroke-width:2.5"/>
<text x="468" y="62" text-anchor="start" font-size="11" font-weight="400">digit 1</text>
<line x1="440" y1="80" x2="462" y2="80" style="stroke:var(--green);stroke-width:2.5"/>
<text x="468" y="84" text-anchor="start" font-size="11" font-weight="400">digit 4</text>
<line x1="440" y1="102" x2="462" y2="102" style="stroke:var(--yellow);stroke-width:2.5"/>
<text x="468" y="106" text-anchor="start" font-size="11" font-weight="400">digit 7</text>
<text x="500" y="160" text-anchor="middle" font-size="11" font-weight="600" style="fill:var(--muted)">2 of 64 directions</text>
<text x="500" y="176" text-anchor="middle" font-size="11" font-weight="400" style="fill:var(--muted)">keep 29% of variance</text>
</svg>
<figcaption style="font-size:.85rem;color:var(--muted)">Each 8 by 8 digit is a point in 64 dimensions. Projected onto the two directions of largest variance, the digits already sort themselves into groups, with no labels used.</figcaption>
</figure>

Two directions out of 64 keep 29% of the variance; 10 keep 74%; 20 keep 89%. And the clouds already separate: zeros on one side, sevens and fours elsewhere, ones in between. PCA is usually the first thing to try on any new dataset: to see its shape, to remove noise, or to shrink it before a slower method.

A few cautions that bite people in practice:

- **Scale matters.** If one column is in metres and another in millimetres, the millimetre column dominates the variance. Standardize columns first unless the units are comparable.
- **Variance isn't importance.** The direction that varies most isn't necessarily the one that predicts what you care about. PCA is unsupervised.
- **It's linear.** It finds flat subspaces. Data on a curved surface (a Swiss roll) needs nonlinear methods, though those often start with PCA anyway.

## Filling in missing entries: the Netflix trick

From 2006 to 2009 Netflix offered a million dollars to whoever could best predict how users would rate films. The ratings matrix (users × films) was about 99% empty. The winning methods leaned heavily on one assumption: the full matrix is **approximately low-rank**. People's tastes are described by a few hidden factors (how much they like action, romance, older films) and each film has a few hidden traits; a rating is roughly the dot product:

$$R_{ij} \approx \mathbf{p}_i^\top \mathbf{q}_j, \qquad \mathbf{p}_i, \mathbf{q}_j \in \mathbb{R}^k.$$

A toy version: 200 users, 100 items, true rank 3, and you only see 20% of the entries. Fill the gaps with zeros, take the rank-3 SVD, copy the known entries back in, repeat. After 200 rounds, the error on the 80% of entries you never saw is about 0.1% of their spread. Guessing the average gives 100%. It works because 3×(200+100) = 900 unknown numbers are pinned down by 4,000 observations.

Real ratings are noisy and not exactly low-rank, so real systems add regularization and fit $\mathbf{p}, \mathbf{q}$ by gradient descent, but the core is this. The same idea recovers missing sensor readings, completes gene-expression tables and fills holes in images.

## Why LoRA works

A modern connection. Fine-tuning a large language model means changing weight matrices that are, say, 4096×4096: 16 million numbers each. **LoRA** (Hu et al., 2021) bets that the *change* needed for a new task is low-rank, so it learns

$$W' = W + BA, \qquad B\in\mathbb{R}^{4096\times r},\ A\in\mathbb{R}^{r\times 4096},$$

with $r$ maybe 8 or 16. At $r=8$ that's 65,536 trainable numbers per matrix instead of 16.8 million, 256 times fewer. It works about as well as full fine-tuning on many tasks, which is itself evidence that the useful updates live in a few directions, exactly the fast-decaying-spectrum story from above.

## What I take from this

**Every matrix is rotate–stretch–rotate.** Equivalently, a sorted sum of rank-one pieces, $A = \sum \sigma_i \mathbf{u}_i\mathbf{v}_i^\top$.

**Truncating is optimal.** Eckart–Young: keeping the top $k$ pieces is the best rank-$k$ approximation, with error equal to what you dropped.

**Real data is low-rank-ish.** Singular values fall fast, which is why compression, denoising, PCA and recommendation all work.

**PCA = SVD of centered data.** Principal directions are right singular vectors; variances are $\sigma_i^2/n$.

Next time: we've been finding the "best" approximation by a formula. Most problems don't have a formula, and you have to search. That's optimization.

<p class="code-note"><span class="code-tag">Code</span> Photo compression, the singular value decay, PCA on digits and the ratings completion are in <a href="https://github.com/tqdpham96/blog/blob/main/code/m02_svd_pca.py"><code>m02_svd_pca.py</code></a>. It uses the photo and the digits that ship with scikit-image and scikit-learn.</p>

**References**

1. Eckart, C., & Young, G. (1936). The approximation of one matrix by another of lower rank. *Psychometrika*, 1(3), 211-218.
2. Pearson, K. (1901). On lines and planes of closest fit to systems of points in space. *Philosophical Magazine*, 2(11), 559-572.
3. Golub, G. H., & Van Loan, C. F. (2013). *Matrix Computations* (4th ed.). Johns Hopkins University Press.
4. Strang, G. (2016). *Introduction to Linear Algebra* (5th ed.). Wellesley-Cambridge Press. (Chapter 7, the SVD.)
5. Koren, Y., Bell, R., & Volinsky, C. (2009). Matrix factorization techniques for recommender systems. *Computer*, 42(8), 30-37.
6. Candès, E. J., & Recht, B. (2009). Exact matrix completion via convex optimization. *Foundations of Computational Mathematics*, 9(6), 717-772.
7. Jolliffe, I. T., & Cadima, J. (2016). Principal component analysis: a review and recent developments. *Philosophical Transactions of the Royal Society A*, 374(2065), 20150202.
8. Hu, E. J., et al. (2021). LoRA: Low-rank adaptation of large language models. arXiv:2106.09685.
