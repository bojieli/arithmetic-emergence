from pathlib import Path
from html import escape
import json,subprocess,math
d=json.loads(Path('results.json').read_text())
ink='#142941';mid='#516476';teal='#006a68';bg='#f7fafb';grid='#d2e1e8';amber='#b94516';purple='#6b4789'
a=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1530" height="950" viewBox="0 0 1530 950" font-family="Arial, sans-serif"><rect width="1530" height="950" fill="{bg}"/>']
def text(x,y,s,c=ink,size=23,bold=400,anchor='start'):
    a.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{bold}" text-anchor="{anchor}">{escape(str(s))}</text>')
def line(x,y,x1,y1,c=grid,w=2,dash=''):
    a.append(f'<line x1="{x}" x2="{x1}" y1="{y}" y2="{y1}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{dash}"/>')
def dot(x,y,c,r=7):
    a.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{bg}" stroke-width="2"/>')
text(58,54,'R133    /    TRANSVERSE MOMENTUM',teal,22,700)
text(58,116,'Does changing the measurement change the result?',ink,48,700)
text(58,168,'The same fields are measured with several spatial derivatives. Their motion stays fixed.',mid,26)
text(58,205,'All values are fractions. Each point is a maximum across the encounters at that resolution.',mid,26)
def x(left,k):
    return left+60+164*k
for j in range(2):
    left=148+j*730
    top=331
    y=lambda e:top+90*(-3-e)
    text(left+235,265,['Change in final probe impulse','Residual of the momentum sum'][j],ink,31,700,'middle')
    for e in range(-3,-8,-1):
        line(left-8,y(e),left+595,y(e))
        text(left-25,y(e)+7,['10⁻³','10⁻⁴','10⁻⁵','10⁻⁶','10⁻⁷'][-3-e],mid,23,400,'end')
    series=([('max',teal)] if not j else [('2',amber),('4',teal),('floor',purple)])
    for s,c in series:
        xy=[]
        for i,n in enumerate(['2','4','8','16']):
            g=d[n]
            v=max(g[k]['max_change'] for k in ('4','6','8')) if s=='max' else g['floor'][1] if s=='floor' else g[s]['peak'][1]
            xy.append((x(left,i),y(math.log10(v))))
        for p,q in zip(xy,xy[1:]):line(*p,*q,c,4,'8 6' if s=='floor' else '')
        for p in xy:dot(*p,c,9)
    for i,n in enumerate(['2','4','8','16*']):
        text(x(left,i),732,n,mid,24,400,'middle')
    text(left+299,774,'Resolution n',mid,24,400,'middle')
for xp,c,s in [(60,teal,'Orders 4, 6, 8 vs 2'),(793,amber,'Order 2'),(995,teal,'Order 4'),(1190,purple,'Rounding check')]:
    dot(xp+10,821,c,10)
    text(xp+32,829,s,c,22,700)
text(58,884,'The residual includes the ordinary wave and both angular modes. It is scaled by peak probe impulse.',ink,25,700)
text(58,925,'* Only the fastest pair was repeated at n = 16. The rounding check compares two equivalent sums.',mid,23)
Path('balance.svg').write_text('\n'.join(a+['</svg>'])+'\n')
subprocess.run(['rsvg-convert','balance.svg','-o','balance.png'],check=True)
