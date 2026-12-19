from pathlib import Path
from statistics import median
exec(Path('plots.py').read_text().split('def clock(')[0])
def read(name):
 return [list(map(float,x.split()))for x in Path('../radiation/'+name+'.txt').read_text().splitlines()]
a=b=[list(map(float,x.split())) for x in Path('../angular/angle.txt').read_text().splitlines() if x.startswith('1 ') and float(x.split()[4])==.01]
def chart(label,s):
 for j,(title,data,idx,skip)in enumerate([('Long-wavelength limit',a,5,1),('Fixed emitted momentum',b,6,1)]):
  x=35+490*j;color=[teal,orange][j]
  label(x,133,title,24,color,weight=700)
  vals=[median(r[idx]for r in data if r[1]==n and r[0]>=skip)for n in (4,16,64)]
  for i in range(2):
   ratio=vals[i]/vals[i+1]
   y=186+99*i
   label(x,y,'n = '+str(4**(i+1))+' → '+str(4**(i+2)),21)
   label(x+389,y,'%.1f ×'%ratio,24,color,'end',700)
   s.append(f'<rect x="{x}" y="{y+14}" width="390" height="20" rx="4" fill="#dce7ea"/><rect x="{x}" y="{y+14}" width="{ratio*390/265}" height="20" rx="4" fill="{color}"/>')
 label(35,391,'Each step divides the grid spacing by four. Bars show the reduction in median error.',21)
 label(35,426,'Both panels measure the norm of the source divergence in the same moving collision.',21)
svg('soft','How fast does the remaining error decrease?','The same two waves emit radiation in 12 directions. The fixed momentum is 0.01.',chart)
p=Path('../../round331/article/article.md').read_text()
p=p.replace('**Yes.** We constructed two interactions that give exactly the same source for any pair of freely propagating waves. They disagree once the gravitational field changes the motion of matter.', 'We constructed two interactions that give exactly the same source for any pair of freely propagating waves. When matter recoils, the result also depends on how it couples directly to two gravitational waves at once. Physicists call this a contact interaction.')
p=p[:p.index('The change that fixed the central detector')]+'''**What actually changes the prediction?** In 32 collisions we calculated the two polarizations of an outgoing gravitational wave. With contact fixed, changing the trace shifted the predicted amplitude vector by a median of 4.95% in the continuum calculation.

Changing how we describe the matter wave also changes the contact interaction. When we applied both changes together, the total sources agreed to within 5 × 10⁻¹⁶ relative to the sum of the separate contributions. The earlier test identified an inconsistent combination of terms. It could not choose a unique definition of matter stress.

## 14. Can a larger simulation restore conservation?

Consider two incoming matter waves that scatter and emit a long gravitational wave. Its leading amplitude depends on how each incoming and outgoing wave propagates. We can calculate that part from the free wave equation and the scattering strength without simulating the emitted wave.

**A symmetry hid an error.** Our first pairs traveled with opposite momenta. Some errors canceled. For a moving pair, exact conservation would require four vectors derived from the free wave equation to sum to zero after weighting. Each vector describes how the equation changes with frequency and momentum.

In one family of collisions we bounded the determinant of those four vectors away from zero at five grid spacings. This means no choice of nonzero weights can make the sum vanish. Enlarging the box at the same spacing leaves this problem in the wave equation.

**Why refinement helps.** For a phase advance θ per sample, the time component contains sin θ. The phases themselves add in these collisions. We therefore adjusted how each wave couples to gravity using a local approximation to the square root of θ/sin θ.

    x = 1 − cos θ          P(x) = 1 + x/6 + 19x²/360

![](art/soft.svg)

With the correction, the long-wavelength error fell about sixteenfold per halving of the spacing. At fixed emitted momentum it fell about fourfold on the finer grids. The calculation concerns a supplied gravitational interaction and assumes all other contributions remain finite as the emitted frequency approaches zero.

## 15. Does the universe compute?'''+p.split('## 14. Does the universe compute?')[1]
Path('article.md').write_text(p)
