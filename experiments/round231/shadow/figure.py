from run import *
from html import escape
from math import log10
d=evaluate(True) if '--partial' in sys.argv else json.loads(Path('results.json').read_text())
rows=[r for r in d['rows'] if r['group'] in ('primary','finer')]
ink='#122e44';mid='#465e72';teal='#00756d';warm='#b34917';grid='#c9dce4';bg='#f8fcfb';violet='#67498a';blue='#2e67a7'
a=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1540" height="1090" viewBox="0 0 1540 1090" font-family="Arial,sans-serif"><rect width="1540" height="1090" fill="{bg}"/>']
def text(x,y,s,c=ink,size=23,bold=400,anchor='start'):
    a.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{bold}" text-anchor="{anchor}">{escape(str(s))}</text>')
def line(x,y,x1,y1,c=grid,w=2,dash=''):
    a.append(f'<line x1="{x}" x2="{x1}" y1="{y}" y2="{y1}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{dash}"/>')
def dot(x,y,c,r=7):
    a.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{bg}" stroke-width="2"/>')
import subprocess
p=next(r for r in rows if r['index']==38)
text(58,61,'R231    /    ENERGY IN A PERIODICALLY DRIVEN FIELD',teal,23,700)
text(58,128,'How much of the energy transfer can we account for?',ink,48,700)
text(58,182,'A correction derived from the four time steps predicts much smaller energy errors for smooth waves.',mid,27)
text(58,221,'Both panels divide the unexplained energy change by the peak energy of the emitted wave.',mid,27)
text(401,300,'Two moving packets at n = 4',ink,30,700,'middle')
text(1126,300,'Six preparations at each resolution',ink,30,700,'middle')
text(401,342,'Accumulated error, parts per million',mid,24,400,'middle')
text(1126,342,'Peak fractional error, logarithmic scale',mid,24,400,'middle')
x=lambda t:138+t*13.7
y=lambda v:792-v*1.34
for t in [0,10,20,30,40]:text(x(t),832,t,mid,23,400,'middle')
for v in [0,50,100,150,200,250,300]:
    line(132,y(v),700,y(v))
    text(116,y(v)+8,v,mid,22,400,'end')
for key,c,k in [('centered',warm,1),('improved',teal,1000)]:
    H=p['history'];pts=' '.join(f'{x(z["time"])},{y(k*1e6*(z[key]-H[0][key])/p["transfer"])}' for z in H)
    a.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="5"/>')
    dot(x(40),y(k*1e6*(H[-1][key]-H[0][key])/p['transfer']),c,8)
text(408,876,'Time in the model',mid,23,400,'middle')
X=lambda n:920+log2(n)*129
Y=lambda v:381+50.8*(-log10(v)-2)
for n in (1,2,4,8,16):text(X(n),832,n,mid,23,400,'middle')
for i,s in enumerate(['10⁻²','10⁻³','10⁻⁴','10⁻⁵','10⁻⁶','10⁻⁷','10⁻⁸','10⁻⁹','10⁻¹⁰']):
    line(894,381+i*50.8,1454,381+i*50.8)
    text(879,389+i*50.8,s,mid,22,400,'end')
for key,c in [('centered',warm),('improved',teal)]:
    for r in [z for z in rows if z['n']==1]:
        pts=[(X(z['n']),Y(z['estimates'][key]['vs_neutral'])) for z in rows if z['q']==r['q'] and z['law']==r['law']]
        v=' '.join(f'{x0},{y0}' for x0,y0 in pts)
        a.append(f'<polyline points="{v}" fill="none" stroke="{c}" stroke-width="2.5" opacity=".66"/>')
        for x0,y0 in pts:dot(x0,y0,c,6)
text(1158,876,'Refinement factor n',mid,23,400,'middle')
for xx,c,label in [(76,warm,'Original'),(294,teal,'Corrected error × 1,000'),(868,warm,'Original'),(1108,teal,'Corrected')]:
    line(xx,932,xx+45,932,c,6)
    text(xx+61,940,label,c,24,700)
line(56,982,1474,982)
text(58,1032,'The corrected error falls by about 16× when both grid spacing and time step are halved.',ink,28,700)
text(58,1072,'The estimate is approximate. Exact conservation already fails in a five-site calculation.',mid,24)
Path('shadow.svg').write_text(''.join(a)+'</svg>')
subprocess.run(['rsvg-convert','shadow.svg','-o','shadow.png'],check=True)
