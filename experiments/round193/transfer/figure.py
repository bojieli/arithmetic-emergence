from run import *
from html import escape
d=json.loads(Path('results.json').read_text()) if '--partial' not in sys.argv else evaluate(True)
pairs=[t for t in d['paired'] if t['m'] and not t['uniform']]
assert len(pairs)==9
ink='#132d43';mid='#4b6072';teal='#00726b';warm='#b04516';purple='#68498a';grid='#c8dbe3';bg='#f8fbfb'
a=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1540" height="1040" viewBox="0 0 1540 1040" font-family="Arial,sans-serif"><rect width="1540" height="1040" fill="{bg}"/>']
def text(x,y,s,c=ink,size=23,bold=400,anchor='start'):
    a.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{bold}" text-anchor="{anchor}">{escape(str(s))}</text>')
def line(x,y,x1,y1,c=grid,w=2,dash=''):
    a.append(f'<line x1="{x}" x2="{x1}" y1="{y}" y2="{y1}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{dash}"/>')
def dot(x,y,c,r=7,fill=None):
    a.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill or c}" stroke="{c}" stroke-width="4"/>')
text(60,53,'R193    /    MOVING PROBES',teal,22,700)
text(60,116,'Does the direction of the moving probe matter?',ink,49,700)
text(60,167,'Compare transverse impulses at equal and opposite velocities along W. A positive contrast means',mid,26)
text(60,206,'that the probe moving toward positive W receives a larger transverse impulse.',mid,26)
for i,l in enumerate(laws):
    left=345+i*605
    x=lambda v:left+v*215
    text(left+200,275,['One/four interaction','Full interaction'][i],ink,30,700,'middle')
    for v in (0,.5,1.,1.5,2.):
        line(x(v),309,x(v),820,ink if not v else grid,2)
        text(x(v),855,f'{v:g}',mid,23,400,'middle')
    for j,r in enumerate(pairs):
        y=337+55*j
        if j in (3,6):line(left-20,y-28,left+510,y-28,grid,2)
        if not i:
            text(55,y+8,f"m = {r['m']}",ink,22,700)
            text(302,y+8,['Positive sign','Phase π/2','Phase π'][r['phase']],mid,22,400,'end')
        g=r[l]['impulse']
        line(x(0),y,x(g['contrast']),y,teal,6)
        dot(x(g['predicted']),y,warm,11,bg)
        dot(x(g['contrast']),y,ink,4)
        text(x(g['contrast'])+23,y+8,f"{g['contrast']:.2f}",ink,21,700)
dot(75,909,ink,5)
text(102,917,'Measured contrast',ink,24,700)
dot(433,909,warm,10,bg)
text(462,917,'Cycle-weighted forecast',warm,24,700)
text(900,917,'Contrast = 2(Y₊ − Y₋) / (Y₊ + Y₋)',mid,24)
text(60,977,'The localized source begins at W = 14. Each m gives the number of source phase cycles around W.',mid,24)
text(60,1014,'Probe speeds are 0.64 times the neutral speed. The prediction uses a resting calibration.',mid,23)
Path('transfer.svg').write_text('\n'.join(a+['</svg>'])+'\n')
subprocess.run(['rsvg-convert','transfer.svg','-o','transfer.png'],check=True)
