import json,math
from pathlib import Path
def init(title,sub):
 s.clear()
 s.append('<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="578" viewBox="0 0 1120 578"><rect width="1120" height="578" rx="18" fill="#102d40"/>')
 text(42,58,title,36,'white')
 text(42,101,sub,23)
def text(x,y,t,n=22,c='#c3dce4',a='start'):
 s.append(f'<text x="{x}" y="{y}" font-family="Arial" font-size="{n}" fill="{c}" text-anchor="{a}">{t}</text>')
def dot(x,y,r,c):
 s.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def line(x,y,a,b,c='#48687a',w=2):
 s.append(f'<path d="M{x} {y} L{a} {b}" stroke="{c}" stroke-width="{w}"/>')
def save(name):Path('../../round7/art/'+name+'.svg').write_text(''.join(s)+'</svg>')
s=[]
init('A product survives averaging over the counter','Each cell shows the result decoded from the phase of one long wave.')
rows=json.loads(Path('../../round80/cubic/results.json').read_text())['loops'][-1]['rows']
palette=['#d4e3ed','#ffbd66','#47e0ca','#b7a3fd','#fe8593']
for i in range(5):
 text(140+i*65,162,i,22,'white','middle')
 text(78,213+i*65,i,22,'white','middle')
text(76,162,'a / b',20,'white','middle')
for r in rows:
 x,y=140+65*r['b'],205+65*r['a']
 v=r['read'];dot(x,y,26,palette[v]);text(x,y+9,v,26,'#102d40','middle')
line(490,157,490,496)
x,y=784,322
s.append(f'<circle cx="{x}" cy="{y}" r="122" fill="none" stroke="#98bbc9" stroke-width="2"/>')
for i in range(5):
 l=next(r for r in rows if r['read']==i)['amplitude']
 a=math.atan2(-l[1],-l[0])
 u,v=math.cos(a),-math.sin(a)
 line(x,y,x+122*u,y+122*v,palette[i],3)
 dot(x+122*u,y+122*v,10,palette[i])
 text(x+157*u,y+157*v+9,i,28,palette[i],'middle')
text(x,y+8,'',23)
text(784,508,'Five predicted phase classes',22,'white','middle')
text(42,551,'Period 838  •  416 ticks  •  25 input pairs  •  Largest phase error 0.0035 radians',22)
save('neutral')
init('Twenty sites change the response','Both periods start with a single sine wave. The spatial average stays exactly zero.')
rows=json.loads(Path('nonlinear.json').read_text())
def X(v):return 320+202*math.log10(v)
for k in range(4):
 x=X(10**k);line(x,141,x,441);text(x,474,f'{10**k:,}×',21,'white','middle')
for i,(n,p) in enumerate([(3660,-3),(3660,3),(3680,0),(3680,-3),(3680,3)]):
 r=next(r for r in rows if r['N']==n and r['ppm']==p)
 v=r['observed'];x=X(v);y=173+59*i
 c='#42dcc7' if v<2 else '#ffbf6b'
 text(44,y+7,f'{n:,} sites',23,'white');text(272,y+7,f'{p:+} ppm' if p else 'tuned',21,'#c3dce4','end')
 line(320,y,x,y,c,6);dot(x,y,9,c);text(x+19,y+7,(f'{v:,.0f}' if v>10 else f'{v:.3f}')+'×',22,c)
text(42,518,'Peak sine amplitude divided by launch amplitude over 2,327,120 ticks. Logarithmic scale.',21)
text(42,552,'The offset in parts per million (ppm) applies to the alternating background.',21)
save('resonance')
