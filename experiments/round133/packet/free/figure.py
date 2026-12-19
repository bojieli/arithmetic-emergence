from run import *
from math import log10
from html import escape
d=evaluate(True) if '--partial' in sys.argv else json.loads(Path('results.json').read_text())
rows=[r for r in d['rows'] if r['beta']==.8 and r['group'] in ('primary','fine') and r['law']=='blend']
a=max([r for r in rows if r['n']<=8],key=lambda r:r['n'])
ref=maxabs(a['probe']['momentum'])
ink='#172d46';grey='#506476';blue='#215bad';teal='#007567';red='#b74525';grid='#d6dfe7';bg='#f8fafc'
buf=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1560" height="960" viewBox="0 0 1560 960" font-family="Arial, sans-serif"><rect width="1560" height="960" fill="{bg}"/>']
def text(x,y,s,c=ink,size=23,bold=400,anchor='start'):
    buf.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{bold}" text-anchor="{anchor}">{escape(str(s))}</text>')
def dot(x,y,c,r=7):
    buf.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" stroke="{c}" stroke-width="2" fill="{c}"/>')
def line(x,y,w,z,c=grid,k=2):
    buf.append(f'<line x1="{x}" y1="{y}" x2="{w}" y2="{z}" stroke="{c}" stroke-width="{k}"/>')
def draw(pts,c):
    vertices=' '.join(f'{x:.2f},{y:.2f}' for x,y in pts)
    buf.append(f'<polyline points="{vertices}" stroke="{c}" stroke-width="5" fill="none" stroke-linejoin="round"/>')
text(56,54,'R133    /    FREE TWO-PACKET ENCOUNTER',teal,23,700)
text(56,117,'Where does the rest of the momentum go?',ink,49,700)
text(56,170,'Two initially separate waves interact through the ordinary field they generate. There is no external drive.',grey,26)
text(56,242,'Transverse momentum changes',ink,29,700)
text(56,280,f'Fraction of peak probe impulse at spacing {.2/a["n"]:g}',grey,22)
x=lambda i:132+9.1*i
y=lambda q:529-190*q
for v in [-1,-.5,0,.5,1]:
    line(x(0),y(v),x(64),y(v),grey if v==0 else grid)
    text(x(0)-17,y(v)+8,f'{v:g}',grey,22,400,'end')
for t in [0,16,32,48,64]:text(x(t),755,f'{.8*t:g}',grey,22,400,'middle')
for k,c in [('probe',blue),('source',red),('ordinary',teal)]:
    v=a[k]['momentum'] if k!='ordinary' else a['neutral']
    draw([(x(i),y(t/ref)) for i,t in enumerate(v)],c)
    dot(x(64),y(v[-1]/ref),c,5)
text(377,375,'Probe',blue,25,700)
text(366,688,'Source',red,25,700)
text(611,590,'Ordinary field',teal,21,700)
line(674,568,674,550,teal,2)
text(x(32),803,'Elapsed time',grey,23,400,'middle')
line(784,218,784,805)
text(829,242,'Largest remaining imbalance',ink,29,700)
text(829,280,'Fraction of peak probe impulse, logarithmic scale',grey,22)
x=lambda i:960+158*i
y=lambda q:313-61*log10(q)
for j,label in [(1,'0.1'),(2,'0.01'),(3,'0.001'),(4,'0.0001'),(5,'0.00001'),(6,'0.000001')]:
    line(x(0),y(10**-j),x(3),y(10**-j))
    text(x(0)-17,y(10**-j)+8,label,grey,21,400,'end')
for j in range(4):text(x(j),755,f'{.1/2**j:g}',grey,22,400,'middle')
for k,c in [('omitted',red),('balance',teal)]:
    pts=[(x(i),y(r['checks'][k])) for i,r in enumerate(rows)]
    draw(pts,c)
    for a1,a2 in pts:dot(a1,a2,c)
text(1000,342,'Two angular waves only',red,23,700)
text(981,495,'Ordinary field included',teal,23,700)
text(1215,803,'Lattice spacing',grey,23,400,'middle')
line(56,840,1492,840)
text(56,885,'The ordinary field carries momentum. The residual depends on how translations are measured.',ink,26,700)
text(56,928,'One/four interaction at 80% of neutral speed. Each trace subtracts the corresponding isolated evolutions.',grey,23)
Path('exchange.svg').write_text('\n'.join(buf+['</svg>'])+'\n')
subprocess.run(['rsvg-convert','exchange.svg','-o','exchange.png'],check=True)
