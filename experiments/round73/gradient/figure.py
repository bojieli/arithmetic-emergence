from pathlib import Path
import json
rows=json.loads(Path('results.json').read_text())
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="625" viewBox="0 0 1120 625"><rect width="1120" height="625" rx="20" fill="#102d40"/>']
def text(x,y,t,n=23,c='white',a='start'):
 s.append(f'<text x="{x}" y="{y}" fill="{c}" font-family="Arial" font-size="{n}" text-anchor="{a}">{t}</text>')
def line(x,y,u,v,c,w=1):
 s.append(f'<path d="M{x} {y} L{u} {v}" stroke="{c}" stroke-width="{w}"/>')
text(40,56,'When does the gradient follow an inverse square?',38)
text(40,99,'Measured gradient divided by the prediction. A ratio of 1 means agreement.',25,'#cce3ec')
for n,c,x in [(400,'#ffac76',163),(800,'#70e3bc',575)]:
 line(x,154,x+60,154,c,6);text(x+78,162,str(n)+' sites per axis',26)
def X(r):return 123+56*(r-8)
def Y(r):return 475-132*(r+.5)
for y in [-.5,0,.5,1,1.5]:
 line(123,Y(y),1020,Y(y),'#486272')
 text(100,Y(y)+7,str(y),23,'#cce3ec','end')
for r in range(8,25,2):
 text(X(r),516,str(r),22,'#cce3ec','middle')
for n,c in [(400,'#ffac76'),(800,'#70e3bc')]:
 a=next(v for v in rows if v['k']==0 and v['N']==n and v['end']==320)
 xy=[(X(t['r']),Y(t['ratio'])) for t in a['samples'] if t['j']==1]
 print(n,min(y for x,y in xy),max(y for x,y in xy))
 s.append('<polyline points="'+' '.join(f'{x},{y}' for x,y in xy)+f'" fill="none" stroke="{c}" stroke-width="5"/>')
text(570,555,'Distance from the source',23,'white','middle')
text(40,599,'One axis, ticks 281–320. Signals can return sooner in the smaller periodic box.',23,'#cce3ec')
Path('gradient.svg').write_text(''.join(s)+'</svg>')
