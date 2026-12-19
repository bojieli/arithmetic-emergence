from pathlib import Path
from statistics import median
import re
exec(Path('plots.py').read_text().split('def clock(')[0])
def receivers(label,s):
 for i,(title,col,val,caption)in enumerate([('One receiver',orange,.848,'Below 0.848 for one rival'),('Two receivers',teal,31.15,'Above 31.15 for every rival')]):
  y=171+i*111
  label(36,y,title,23,weight=700)
  label(966,y,caption,23,col,'end',700)
  s.append(f'<path d="M245 {y-9}h{val*11}" stroke="{col}" stroke-width="26"/>')
 s.append('<path d="M267 110v212" stroke="#173a54" stroke-dasharray="6 5" stroke-width="3"/>')
 label(267,355,'2',23,a='middle',weight=700)
 label(36,410,'Two readings can coincide if each has an error of 1 and they differ by at most 2.',22)
svg('receivers','How different are the predicted signals?','Largest difference during the observation, in millionths of the starting amplitude.',receivers)
data=[list(map(float,x.split()))for x in Path('../match/speed.txt').read_text().splitlines()]
def test(label,s):
 for j,(head,key,col) in enumerate([('Conservation error',8,orange),('Amplitude error',12,teal)]):
  x=38+485*j
  label(x,145,head,25,col,weight=700)
  for i,order in enumerate((4,6)):
   def m(n):return median(t[key]for t in data if t[:3]==[order,n,2]and t[4]==2)
   y=199+i*97
   label(x,y,'Order '+str(order),23)
   label(x+395,y,'%.1f ×'%(m(16)/m(32)),24,col,'end',700)
   s.append(f'<rect x="{x}" y="{y+15}" width="395" height="19" rx="5" fill="#dce7ea"/><rect x="{x}" y="{y+15}" width="{395*m(16)/m(32)/70}" height="19" rx="5" fill="{col}"/>')
 label(38,414,'Each bar compares the median at n = 16 with the median at n = 32.',22)
svg('matched','How much did halving the spacing reduce each error?','24 moving collisions with unequal incoming energies and fixed emitted momentum.',test)
p=Path('../../round337/article/article.md').read_text()
p=p.replace('**TL;DR** The arithmetic of a simulated space predicts when waves cancel, yet systems with exactly that arithmetic can disagree on travel time, clock rates and how matter responds to a field.', '**TL;DR** The same transformations can produce modular arithmetic and predict when waves cancel, but they leave several physical laws undecided, including how fast signals travel and how matter couples to gravity.')
p=p.replace('## 4. Can the arithmetic', '''## How much can a distant observer recover?

The local experiment lets us control individual counter values. Suppose we can only prepare one wave and record its return. Could we still tell which arithmetic the wave obeys?

In the multiplication rule, a northward step adds 0, 1, 2, 3 or 4 to the counter as we move east across five columns. A competing rule adds 0, 1, 2, 1 or 4. In the fourth column they differ by two. We tested these and other rules using a wave that repeats every five columns and rows. Along a third axis its starting shape is an unknown sum of cosines.

**What the receiver measures.** Group the five counter values into two oscillating patterns by measuring how strongly they vary once and twice around the counter. We compared both recordings at every time from 0 to 32 in the continuous-time model. The rival rules use the same initial shape.

![](art/receivers.svg)

With perfect precision the two rules are distinguishable. With an error of one millionth, a receiver at the origin can miss the difference even if it records continuously. Adding a second calibrated receiver eight units along the third axis separated the target from all 84 alternatives, even allowing the two patterns to exchange names.

These are numerical bounds for this family of rules and starting waves. We used nonnegative cosine weights summing to one, wavenumbers from zero to two, and zero initial velocity. Recovering the rule depends on what the observer can prepare and where they can measure.

## 4. Can the arithmetic''')
p=p.replace('## 15. Does the universe compute?', '''## 15. Can one wave equation improve both predictions?

A small conservation error still leaves a question about the amount of radiation. We tested whether one choice of wave equation could predict both the conservation condition and the amplitude of the emitted wave.

A five-site step contributes 25 times as much to the squared speed of a long wave as a one-site step of equal strength. Let J and k denote the strengths of these two steps. Holding their sum fixed as the grid changes alters the speed.

    Squared speed ∝ 25J + k

We kept this combination fixed for long waves. Applying the change at every wavelength made some short waves grow spontaneously. We therefore reduced the change for short waves and checked the stability bound over the full range of free waves.

**How we tested the interaction.** We calculated the correction to each wave’s amplitude from its free equation. We then applied it wherever that wave enters an interaction, including the gravitational field’s interaction with itself. We compared the resulting radiation with the continuum calculation for the same collision.

![](art/matched.svg)

The two versions use successively more accurate approximations to spatial and temporal derivatives. In the sixth-order version, halving the spacing reduced both errors roughly 66-fold. Exact conservation still fails at finite spacing. We also supplied the matter and gravitational interactions. This test shows how accurately a local rule can reproduce those equations. It leaves their origin unexplained.

## 16. Does the universe compute?''')
p=p.replace('## How much can a distant observer recover?', '## 3b. How much can a distant observer recover?').replace('## 3. Can an observer','## 3a. Can an observer')
Path('article.md').write_text(p)
