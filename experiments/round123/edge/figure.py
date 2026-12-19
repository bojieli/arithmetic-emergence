from pathlib import Path
from html import escape
import json,subprocess,sys
if '--partial' in sys.argv:
    from check import *
    schedule=json.loads(Path('schedule.json').read_text())
    rows=[trial(c,schedule) for c in settings() if Path(f"raw{401+2*c['index']}.txt").exists()]
    obs=summary_check(rows)
else:
    rows=json.loads(Path('results.json').read_text())['rows']
    obs=json.loads(Path('check.json').read_text())
traces={r['index']:r for r in obs['histories']}
cases={r['case']['index']:r for r in rows}
ink='#142944';gray='#526477';teal='#007568';red='#b24429';blue='#235da1';grid='#d3dde5';bg='#f7fafb'
buf=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1520" height="930" viewBox="0 0 1520 930" font-family="Arial, sans-serif"><rect width="1520" height="930" fill="{bg}"/>']
def text(x,y,msg,c=ink,w=400,size=23,anchor='start'):
    buf.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{w}" text-anchor="{anchor}">{escape(str(msg))}</text>')
def line(a,b,x,y,c=grid,w=2):
    buf.append(f'<line x1="{a}" y1="{b}" x2="{x}" y2="{y}" stroke="{c}" stroke-width="{w}"/>')
text(56,52,'R123    /    TWO CLOCKS IN ONE NONLINEAR FIELD',teal,700,22)
text(56,115,'Both clocks slow down. They bend in opposite directions.',ink,700,47)
text(56,166,'Swapping the frequency bands reverses which harmonic moves toward a positive source.',gray,400,28)
for k,i in enumerate([1,2]):
    base=56+729*k
    text(base,238,['First harmonic in the upper band','Second harmonic in the upper band'][k],ink,700,29)
    text(base,280,'Signed transverse displacement × 1,000',gray,400,23)
    px=lambda a:base+57+555*a/38.4
    py=lambda b:480-b*51
    for v in [3,2,1,0,-1,-2,-3,-4]:
        text(base+41,py(v)+8,v,gray,400,21,'end')
        line(px(0),py(v),px(38.4),py(v),ink if v==0 else grid)
    for v in [0,9.6,19.2,28.8,38.4]:
        text(px(v),722,v,gray,400,22,'middle')
    text(px(19.2),758,'Elapsed time',gray,400,22,'middle')
    for item,z in zip(traces[i]['components'],cases[i]['components']):
        color=red if item['high'] else teal
        pts=' '.join(f'{px(1.6*t):.1f},{py(v*1000):.1f}' for t,v in enumerate(item['x']))
        buf.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="5"/>')
        for t,v in enumerate(item['x']):
            if t%4==0:buf.append(f'<circle cx="{px(1.6*t)}" cy="{py(v*1000)}" r="5" fill="{color}"/>')
        name='Upper' if item['high'] else 'Lower'
        lag=-1000*z['direct']['phase']
        text(base+65,617 if item['high'] else 363,f'{name} band · Harmonic {item["r"]}',color,700,22)
        text(base+65,649 if item['high'] else 395,f'{lag:.3f} mrad phase lag',color,400,22)
line(749,215,749,755)
line(56,788,1464,788)
text(56,838,'The lower band bends toward the source. The upper band bends away.',ink,700,28)
text(56,884,'Box side 72. Each curve shows half the difference between opposite drives. Both components start at rest.',gray,400,23)
Path('edge.svg').write_text('\n'.join(buf+['</svg>'])+'\n')
subprocess.run(['rsvg-convert','edge.svg','-o','edge.png'],check=True)
