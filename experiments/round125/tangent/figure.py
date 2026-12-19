import json
from pathlib import Path
from xml.etree import ElementTree
s=json.load(open('summary.json'))['rows']
r=json.load(open('dynamic.json'))['blind']['rows']
g=['<svg xmlns="http://www.w3.org/2000/svg" width="1250" height="612" viewBox="0 0 1250 612"><rect width="100%" height="100%" fill="#fbfbfa"/><g fill="#13273d" font-family="Arial, sans-serif">']
def text(x,y,a,h=19,anchor='start',bold='normal'):
 g.append(f'<text x="{x}" y="{y}" font-size="{h}" text-anchor="{anchor}" font-weight="{bold}">{a}</text>')
def line(x,y,a,b,c='#d0d8e2',w=1):
 g.append(f'<path d="M{x} {y} L{a} {b}" stroke="{c}" stroke-width="{w}"/>')
def circle(x,y):
 g.append(f'<circle cx="{x}" cy="{y}" r="6" fill="#b14a23"/>')
def rect(x,y):
 g.append(f'<rect x="{x-8}" y="{y-8}" width="16" height="16" fill="none" stroke="#065c62" stroke-width="3"/>')
text(48,51,'The phase shift can look static while the wave front still affects motion',32,bold='bold')
text(48,95,'Measured or predicted response divided by the static approximation',21)
rect(785,88);text(805,95,'Retarded field');circle(995,88);text(1015,95,'Full simulation')
for j,(field,name) in enumerate([('phase','Central phase shift'),('slope','Phase slope'),('centroid','Intensity displacement')]):
 x0=95+405*j
 text(x0+150,165,name,23,'middle','bold')
 Y=lambda a:470-(a-.8)*234
 for y in [.8,1.,1.2,1.4,1.6,1.8,2.]:
  text(x0-12,Y(y)+6,f'{y:.1f}',17,'end')
  line(x0,Y(y),x0+300,Y(y),'#566981' if y==1 else '#d0d8e2',2 if y==1 else 1)
 for i,key in enumerate(('4.5@44','8.5@44','4.5@56','8.5@56')):
  x=x0+33+i*78
  obs=1+s[key][field]['errors']['taper']
  exp=obs/(1+r[key][field])
  rect(x-8,Y(exp));circle(x+8,Y(obs))
  text(x,499,key.split('@')[0],18,'middle')
 text(x0+72,537,'d = 44',18,'middle')
 text(x0+228,537,'d = 56',18,'middle')
 line(x0+5,511,x0+139,511);line(x0+161,511,x0+295,511)
text(625,588,'Each pair compares probe widths 4.5 and 8.5 at a fixed distance d from the source.',20,'middle')
g.append('</g></svg>')
out='\n'.join(g)
ElementTree.fromstring(out)
Path('front.svg').write_text(out)
