from run import *
from html import escape
d=json.loads(Path('results.json').read_text())
obs={(r['source'],r['probe']):r['measured']['impulse'] for r in d['rows'] if r['group']=='grid'}
qs=sorted(set(s for s,p in obs))
pred={(r['source_beta'],r['beta']):product(r['eta']) for r in schedule() if r['group']=='grid'}
ink='#142941';mid='#516476';teal='#006a68';bg='#f7fafb';grid='#d2e1e8'
a=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1560" height="1050" viewBox="0 0 1560 1050" font-family="Arial, sans-serif"><rect width="1560" height="1050" fill="{bg}"/>']
def text(x,y,s,c=ink,size=23,bold=400,anchor='start'):
    a.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{bold}" text-anchor="{anchor}">{escape(str(s))}</text>')
def color(v):
    v=max(0,min(1,v))
    return 'rgb('+','.join(str(round(x*(1-v)+y*v)) for x,y in zip([239,249,242],[0,81,90]))+')'
def rect(x,y,w,h,v):
    a.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{color(v)}"/>')
text(56,53,'R133    /    TWO INDEPENDENT VELOCITIES',teal,22,700)
text(56,113,'How do both velocities affect the impulse ratio?',ink,48,700)
text(56,166,'Each cell divides the probe impulse under the one/four law by its value under the full law.',mid,26)
text(56,203,'The source and probe move along W. The impulse is measured across their paths.',mid,26)
for j,data in enumerate([obs,pred]):
    left=65+j*739
    text(left+324,284,['Measured after the encounter','Predicted from the initial packets'][j],ink,29,700,'middle')
    text(left+375,332,'Probe velocity',mid,23,400,'middle')
    a.append(f'<text transform="translate({left+10},612) rotate(-90)" fill="{mid}" font-size="23" text-anchor="middle">Source velocity</text>')
    for col,q in enumerate(qs):
        text(left+165+106*col,379,f'{q:g}',mid,23,400,'middle')
    for row,q in enumerate(qs):
        y=397+row*82
        text(left+98,y+46,f'{q:g}',mid,23,400,'end')
        for col,t in enumerate(qs):
            x=left+114+col*106
            v=data[q,t]
            rect(x,y,102,78,v)
            text(x+51,y+48,f'{v:.3f}',ink if v<.59 else '#ffffff',26,700,'middle')
text(56,883,'Ratio',mid,23,700)
for k in range(100):rect(148+3.8*k,862,4.3,24,k/100)
text(148,913,'0',mid,19,400,'middle')
text(528,913,'1',mid,19,400,'middle')
text(586,883,'Velocities are fractions of the neutral wave speed.',mid,24)
text(56,975,'The prediction multiplies the two initial ratios of spatial difference energy.',ink,26,700)
text(56,1014,'This comparison uses no fitted coefficient. The two interactions share the same initial wave packets.',mid,23)
name='matrix'
Path(name+'.svg').write_text('\n'.join(a+['</svg>'])+'\n')
subprocess.run(['rsvg-convert',name+'.svg','-o',name+'.png'],check=True)
