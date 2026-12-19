import math,json,cmath
from pathlib import Path
rs=json.loads(Path('../phase/ratio.json').read_text())
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="566" viewBox="0 0 1120 566"><rect width="1120" height="566" fill="#102d40" rx="16"/>']
def text(x,y,z,n=22,c='#c2dde6',anc='start'):
 s.append(f'<text x="{x}" y="{y}" font-size="{n}" font-family="Arial" fill="{c}" text-anchor="{anc}">{z}</text>')
def dot(x,y,r,c):
 s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity=".84"/>')
pal=['#e9f8ff','#ffb758','#53e8c4','#baabff','#fb848b']
text(40,56,'Can the senders start at different phases?',37,'white')
text(40,96,'Same 200 launches. Colors indicate the expected product modulo five.',24)
for j,x in enumerate([283,831]):
 text(x,154,['Original two-frequency reading','Using both references'][j],25,'white','middle')
 y=326
 s.append(f'<circle cx="{x}" cy="{y}" r="107" fill="none" stroke="#547787" stroke-width="2"/>')
 for k in range(5):
  a=2*math.pi*k/5
  text(x+149*math.cos(a),y+149*math.sin(-a)+8,k,23,pal[k],'middle')
 hits=0
 for r in rs:
  if r['name']!='mask3':continue
  for z in r['runs']:
   if z['t']==None:continue
   pred,phi,old,mags=z['frames'][z['t']]
   if not j:
    i=r['runs'].index(z)
    from array import array
    n=r['N']
    raw=array('d',Path('../phase/'+str(n)+'-mask3.bin').read_bytes())
    v=raw[(7*i+z['t'])*n:(7*i+z['t']+1)*n]
    def f(k):return sum(a*cmath.exp(-2j*math.pi*k*w/n) for w,a in enumerate(v))
    phi=3*cmath.phase(f(1)**2*f(2).conjugate())
   k=z['target'];hits+=(pred if j else old)==k
   # slight deterministic radial separation between records
   t=92+(i if not j else r['runs'].index(z))*17%31
   dot(x+t*math.cos(phi),y-t*math.sin(phi),3.8,pal[k])
 text(x,503,f'{hits} of 200 correct',25,'white','middle')
text(560,546,'Only angle carries the reading. Radial offsets separate overlapping points.',20,'#c2dde6','middle')
Path('art/phases.svg').write_text(''.join(s)+'</svg>')
