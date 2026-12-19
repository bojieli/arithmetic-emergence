import numpy as np
from pathlib import Path
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1040 570" font-family="Helvetica,Arial,sans-serif" fill="#162e41"><rect width="1040" height="570" fill="#fafbfd"/>']
add=out.append
def label(x,y,s,size=15,c='#162e41',a='start'):
 add(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{a}">{s}</text>')
label(40,40,'Long-lived clocks can lose energy after an apparent plateau',26)
label(40,70,'Energy within radius 100 relative to its early median   ·   125 fields   ·   spherical symmetry   ·   time step 0.05',16)
def panel(left,end,title,series):
 label(left,113,title,19)
 def xy(t,v):return left+t/end*405,158+(1-v)*730
 for k in range(5):
  x,y=xy(0,1-k*.1)
  add(f'<path d="M{x} {y}h405" stroke="#c7d3dc"/>')
  label(x-9,y+5,str(100-k*10)+'%',13,a='end')
  label(x+k/4*405,477,f'{end*k/4e6:g}',14,a='middle')
 label(left+204,504,'Time (millions)',14,a='middle')
 for name,f,color,offset in series:
  d=np.loadtxt(f);t=d[:,0];e=d[:,6];e/=np.median(e[(t>=5000)&(t<=20000)])
  pts=' '.join('%.2f,%.2f'%xy(a,b) for a,b in zip(t[::5],e[::5]))
  add(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2.3"/>')
  label(left+offset,138,name,14,color)
panel(77,2200000,'Original arithmetic, three preparations',[(k,'../../round629/boundary/'+k+'_1e-05_.05.txt',c,x) for k,c,x in [('pure','#a44b14',0),('mixed','#2856a3',90),('weak','#137663',190)]])
panel(588,1500000,'Commuting models, same linear masses',[(k,'../../round625/fine/mixed_'+k+'_1e-05_.05.txt',c,x) for k,c,x in [('uniform','#944078',0),('swap','#137663',160)]])
label(40,546,'Left: R629, h = 1, outer radius 800.    Right: R625, h = 0.5, outer radius 400.    Time ranges differ.    Both use a 10⁻⁵ perturbation.',14)
add('</svg>')
Path('energy.svg').write_text(''.join(out))
