from pathlib import Path
import json
p=Path(__file__).resolve()
a,b=json.loads(p.with_name('results.json').read_text())
assert a['amp']=='.01' and b['amp']=='.005'
v=['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="620" viewBox="0 0 1200 620"><rect width="1200" height="620" fill="#f3f7f6"/>']
def txt(x,y,t,size=25,c='#18324a',w=400,a='start'):
 v.append(f'<text x="{x}" y="{y}" font-family="Arial" font-size="{size}" fill="{c}" font-weight="{w}" text-anchor="{a}">{t}</text>')
def rect(x,y,w,h,c):
 v.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>')
txt(40,57,'A correct product can outlast its concentration in the pulse',36,w=700)
txt(40,103,'Number of input pairs out of 25 that passed at each observation')
for i,(t,c) in enumerate([('Decoded','#b54b2b'),('Decoded and concentrated','#00756a')]):
 x=290+i*270;rect(x,138,23,23,c);txt(x+34,158,t,24,c,700)
for j,r in enumerate([a,b]):
 y=202+j*164
 txt(36,y+49,'Input size',23);txt(36,y+85,'0'+r['amp'],28,w=700)
 for i,z in enumerate(r['measurements']):
  assert z['eligible']
  x=198+40*i
  rect(x,y,32,110,'#d8e2e3')
  for k,c in [('strip','#b54b2b'),('joint','#00756a')]:
   h=110*z[k]/25
   rect(x,y+110-h,32,h,c)
  if j==1 and (i%3==0 or i==23):txt(x+16,y+144,int(z['t']),21,a='middle')
 for t in [0,25]:txt(184,y+119-110*t/25,t,21,a='end')
txt(655,555,'Elapsed time since the second input',24,a='middle')
txt(40,598,'The spatial test requires a majority of the projected signal and comparisons with three controls.',22)
p.with_name('retention-time.svg').write_text(''.join(v)+'</svg>')
