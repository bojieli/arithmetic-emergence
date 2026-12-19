from pathlib import Path
import json
data=list(json.loads(Path('../../round110/flux/results.json').read_text()).values())[-1]
s=['<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="580" viewBox="0 0 1160 580"><rect width="1160" height="580" fill="#102d40" rx="18"/>']
def text(x,y,t,size=22,c='#d0e4ec',a='start'):
 s.append(f'<text x="{x}" y="{y}" font-family="Arial" font-size="{size}" fill="{c}" text-anchor="{a}">{t}</text>')
def line(x,y,X,Y,c,w):
 s.append(f'<path d="M{x},{y} L{X},{Y}" stroke="{c}" stroke-width="{w}" />')
text(38,52,'A fourth direction can become hard to detect',38,'white')
text(38,94,'How quickly the field gradient falls when distance doubles',24)
def x(i):return 160+185*i
def y(t):return 446-(t-1.5)*166
for t in [1.5,2,2.5,3]:
 line(130,y(t),930,y(t),'#416377',2)
 text(105,y(t)+8,str(t),24,a='end')
for i,R in enumerate([40,80,160,320]):
 text(x(i),485,str(R),23,a='middle')
text(430,529,'Starting distance in sites',23,a='middle')
text(39,138,'Exponent',20)
for j,c,name,l in [(2,'#fec260','4 large axes',3.02),(6,'#baabff','3 large + 1 short',2.42),(1,'#55e6bf','3 large axes',1.91)]:
 z=data[j]['exponent'][1:]
 for i,u in enumerate(z):
  if i:line(x(i-1),y(z[i-1]),x(i),y(u),c,5)
  s.append(f'<circle cx="{x(i)}" cy="{y(u)}" r="7" fill="{c}"/>')
 line(x(3)+9,y(z[3]),832,y(l),c,2)
 text(847,y(l)+7,name,25,c)
text(846,y(2.42)+38,'400-site cycle',20)
text(38,565,'Exponent 2 means one quarter of the gradient remains. Each large axis has 24,000 sites.',20)
Path('art/dimension.svg').write_text(''.join(s)+'</svg>')
