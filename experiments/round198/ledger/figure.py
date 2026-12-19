from run import *
from html import escape
from math import log10
d=evaluate(True) if '--partial' in sys.argv else json.loads(Path('results.json').read_text())
rows=[r for r in d['rows'] if r['group'] in ('primary','finer')]
p=next(r for r in rows if r['index']==18)
ink='#122e44';mid='#465e72';teal='#00756d';warm='#b34917';grid='#c9dce4';bg='#f8fcfb';violet='#67498a';blue='#2e67a7'
a=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1540" height="1090" viewBox="0 0 1540 1090" font-family="Arial,sans-serif"><rect width="1540" height="1090" fill="{bg}"/>']
def text(x,y,s,c=ink,size=23,bold=400,anchor='start'):
    a.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{bold}" text-anchor="{anchor}">{escape(str(s))}</text>')
def line(x,y,x1,y1,c=grid,w=2,dash=''):
    a.append(f'<line x1="{x}" x2="{x1}" y1="{y}" y2="{y1}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{dash}"/>')
def dot(x,y,c,r=7):
    a.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{bg}" stroke-width="2"/>')
text(54,54,'R198    /    ENERGY TRANSFER IN AN INTERACTING FIELD',teal,22,700)
text(54,119,'What balances the energy of an emitted wave?',ink,48,700)
text(54,171,'An angular packet produces an ordinary wave. The negative interaction energy accounts for much',mid,26)
text(54,208,'of the increase. The remaining imbalance decreases with finer spatial and temporal resolution.',mid,26)
text(398,282,'Energy changes during emission',ink,31,700,'middle')
text(1138,282,'Peak imbalance across four trials',ink,31,700,'middle')
x=lambda t:130+t*13.8
y=lambda v:548-v*214
for t in [0,10,20,30,40]:
    text(x(t),823,t,mid,23,400,'middle')
for v in [-1,-.5,0,.5,1]:
    line(119,y(v),699,y(v),ink if not v else grid,2)
    text(102,y(v)+8,f'{v:g}',mid,22,400,'end')
for key,c in [('nonuniform',teal),('charged',blue),('uniform',violet),('interaction',warm)]:
    H=p['history'];pts=' '.join(f'{x(z["time"])},{y((z[key]-H[0][key])/p["transfer"])}' for z in H)
    a.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="5"/>')
    dot(x(40),y((H[-1][key]-H[0][key])/p['transfer']),c,8)
text(405,861,'Time',mid,23,400,'middle')
X=lambda n:906+log2(n)*126
Y=lambda v:340-86*log10(v)
for n in (1,2,4,8,16):text(X(n),823,n,mid,23,400,'middle')
for i,label in enumerate(['1','10⁻¹','10⁻²','10⁻³','10⁻⁴','10⁻⁵']):
    line(880,Y(10**-i),1440,Y(10**-i))
    text(861,Y(10**-i)+7,label,mid,22,400,'end')
for key,c in [('free',ink),('instant',violet),('centered',teal)]:
    prev=None
    for n in (1,2,4,8,16):
        s=[r['estimates'][key]['vs_neutral'] for r in rows if r['n']==n]
        if len(s)<4:continue
        px=X(n);py=Y(max(s))
        if prev:line(*prev,px,py,c,4)
        dot(px,py,c,8);prev=px,py
text(1156,861,'Resolution n',mid,23,400,'middle')
for px,py,c,label in [(57,914,teal,'Nonuniform ordinary'),(395,914,violet,'Uniform ordinary'),(57,952,blue,'Angular packet'),(395,952,warm,'Interaction'),(765,914,ink,'Free sum'),(970,914,violet,'+ instantaneous potential'),(765,952,teal,'Free sum + time-centered potential')]:
    line(px,py-6,px+38,py-6,c,5);text(px+52,py,label,c,22,700)
text(54,1019,'Every vertical value is divided by peak nonuniform ordinary energy for the same trial.',ink,25,700)
text(54,1059,'Left uses one/four coupling at rest, n = 8. Right uses the largest residual over two laws and two speeds.',mid,23)
Path('energy.svg').write_text('\n'.join(a+['</svg>'])+'\n')
subprocess.run(['rsvg-convert','energy.svg','-o','energy.png'],check=True)
