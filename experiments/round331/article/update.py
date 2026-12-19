from pathlib import Path
from statistics import median
exec(Path('plots.py').read_text().split('def clock(')[0])
r=[list(map(float,x.split()))for x in Path('../local/blind.txt').read_text().splitlines()]
def figure(label,s):
 for i,n in enumerate([32,64,128]):
  x=310+i*250
  label(x,117,'n = '+str(n),23,a='middle',weight=700)
 for e in range(1,7):
  y=158+45*(e-1)
  label(115,y+8,'10⁻'+'¹²³⁴⁵⁶'[e-1],21,a='end')
  s.append(f'<path d="M135 {y}H940" stroke="#c5d5dd"/>')
 for mode,color in [(0,orange),(1,teal)]:
  prev=None
  for i,n in enumerate((32,64,128)):
   v=median(t[9]for t in r if t[0]==n and t[1]==-1 and t[5]==mode)
   x=310+i*250;y=158+45*(-math.log10(v)-1)
   if prev:s.append(f'<path d="M{prev} L{x} {y}" stroke="{color}" stroke-width="4"/>')
   prev=f'{x} {y}'
   s.append(f'<circle cx="{x}" cy="{y}" r="8" fill="{color}"/>')
   label(x,y+28 if mode==0 else y-15,format(v,'.3g')if not mode else format(v*1e6,'.3g')+' × 10⁻⁶',22,color,'middle',700)
 label(95,430,'Original interaction',23,orange,weight=700)
 label(462,430,'With trace correction',23,teal,weight=700)
svg('recoil','How much of the conservation error remains?','Median over 48 pairs of matter waves. Each grid line represents a tenfold change.',figure)
src=Path('../../round317/article/article.md').read_text()
src=src.replace('The comparison uses angles modulo a full turn. It tests the predicted phase drift. It cannot establish the exact number of turns between readings or conservation of a universal interacting energy.','These angles are measured modulo a turn. A separate calculation found a positive, locally conserved quantity for waves that vary around the counter. Its value weights different wave modes unequally. Under our finite-range assumptions, equal weights for every mode are impossible. Conservation alone cannot identify the generator of time evolution.')
src=src.replace('## 13. Does the universe compute?', '''## 13. Can a test with free waves miss a failure of gravity?

**Yes.** We constructed two interactions that give exactly the same source for any pair of freely propagating waves. They disagree once the gravitational field changes the motion of matter.

To see why, let F measure how far a wave is from satisfying its free equation. For a wave with phase advance p₀ per sample, expected free phase θ and sample duration H, define

    F(p) = 2[cos(p₀) − cos(θ)] / H².

We changed the interaction by a term proportional to F(p) + F(q), where p and q label two waves. This changes the trace of the stress, the part proportional to the spacetime metric. It vanishes for free waves. During recoil, a forced response contains a factor 1/F(p). Multiplying by F(p) cancels that denominator, leaving a finite contribution.

**A controlled comparison.** We kept the other gravitational interactions fixed and tested 48 new pairs of incoming matter waves. Doubling n halves the spacing. The original error stayed near 0.114. With the trace correction it fell by a factor of four at each step.

![](art/recoil.svg)

The change that fixed the central detector in section 12 could not fix this error. Conversely, the trace correction leaves that detector unchanged because it measures a polarization whose trace is zero.

Both corrections use a finite neighborhood of the counter-averaged wave. In 72 simulations retaining just two matter waves and one gravitational wave, the same interaction drove the field and made matter recoil. Extending this to every wave and deriving the other gravitational terms remain open problems.

## 14. Does the universe compute?''')
Path('article.md').write_text(src)
