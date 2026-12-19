from pathlib import Path
p=Path('article.md')
s=p.read_text()
i=s.index('**TL;DR**');j=s.index('## 1.',i)
s=s[:i]+'''**TL;DR** A cyclic counter predicts how accurately weak waves conserve a measurable quantity, but the multiplication rule alone determines neither the number of spatial dimensions nor how gravity bends light.

'''+s[j:]
s=s.replace('**Does the same interaction predict the correct bending?** Let','## 20. What determines how far a wave bends?\n\nLet').replace('|θ| ≈','θ toward source ≈')
s=s.replace('**Can the packet lose its energy to other waves?** The binding','## 21. Can arithmetic explain approximate conservation?\n\nThe binding')
s=s.replace('**Does a packet stay together when the field has to build up?** We returned','''**Where can the signal go?** Around a five-state counter, a real oscillation has a uniform part and two independent patterns. The first completes one cycle around the labels. The second completes two. Each can rotate in either direction. Denote the signed angular quantities of these patterns by J₁ and J₂. Each quantity is proportional to the signed area swept per unit time by its two displacement components, using coordinates with ordinary quadratic kinetic energy.

    J = J₁ + 2J₂

Two first-pattern waves can feed the second pattern. The index balance 1 + 1 − 2 = 0 lets this exchange change J₁ while preserving J. The counter also permits 1 + 2 + 2 = 5 because five steps return to the original label. This process can change J.

Suppose the first oscillation has small amplitude a and the second is generated at order a². Then the product associated with 1 + 2 + 2 has size a × a² × a² = a⁵. More generally, any term that changes J must carry a nonzero multiple of five units of index. The first possible contribution to its rate of change is therefore fifth order.

In ten initial patterns the median absolute rate scaled as a raised to the power 4.99. If we gave the second oscillation the same initial order as the first, the exponent fell to 3.00. We also changed the interaction to depend on the absolute label while keeping every free wave unchanged. This independently reduced the exponent to 3.00.

![](art/torque.svg)

The fifth-order suppression survived removal of the multiplication loop. The relevant arithmetic here is addition modulo five. This result applies at weak amplitude over fixed times. It gives no guarantee that small changes stay small indefinitely.

## 22. Can a localized object persist?

We returned''')
i=s.index('The radial approximation missed');j=s.index('## 20. Does the universe compute?',i)
s=s[:i]+'''**Why the measurement matters.** With no initial mean field, the central signal in the first oscillation alone was about 83% of its initial total around four binding times. Using the weighted angular quantity in section 21 gave about 97% over a surrounding interval. The two measurements use different coordinates and account differently for the second pattern. Treating the missing first-pattern signal as escaped matter would overstate the loss.

SHELL

'''+s[j:].replace('## 20. Does the universe compute?', '## 23. Does the universe compute?')
i=s.index('The strongest result is a prediction');j=s.index('**What follows',i)
s=s[:i]+'''Our strongest evidence connects an arithmetic symmetry to two physical measurements. The loop operation predicts cancellations at particular detectors. Cyclic symmetry predicts how quickly a weighted quantity can change as the wave amplitude decreases. The second prediction survives even when the loop ceases to multiply.

'''+s[j:]
s=s.replace('The strongest results about binding, moving clocks and gravity come from different equations. Even the improved free wave operator uses a prescribed four-stage background that the earlier nonlinear construction no longer supplies. Combining their successes would overstate the evidence.', 'The seven-term model now connects the counter, the weak conservation law and finite-time localization. It assumes three spatial axes and continuous time. Earlier results using discrete updates or explicitly relativistic equations cannot establish that these properties emerge in the seven-term model.')
s=s.replace('SHELL',Path('shell.md').read_text().strip())
p.write_text(s)
