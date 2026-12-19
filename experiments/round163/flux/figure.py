from run import *
from html import escape
d=json.loads(Path('results.json').read_text()) if '--partial' not in sys.argv else evaluate(True)
cases=[r for r in d['rows'] if r['index']==0 or (r['model']=='energy' and r['group']=='primary' and not r['bw'] and not r['current'])]
assert len(cases)==4
ink='#122e44';mid='#465e72';teal='#00756d';warm='#b34917';grid='#c9dce4';bg='#f8fcfb'
a=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1540" height="1000" viewBox="0 0 1540 1000" font-family="Arial,sans-serif"><rect width="1540" height="1000" fill="{bg}"/>']
def text(x,y,s,c=ink,size=23,bold=400,anchor='start'):
    a.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{bold}" text-anchor="{anchor}">{escape(str(s))}</text>')
def line(x,y,x1,y1,c=grid,w=2,dash=''):
    a.append(f'<line x1="{x}" x2="{x1}" y1="{y}" y2="{y1}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{dash}"/>')
def dot(x,y,c,r=7,fill=None):
    a.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill or c}" stroke="{c}" stroke-width="4"/>')
text(60,53,'R163    /    LOW-FREQUENCY SOURCES',teal,22,700)
text(60,118,'Do equal energies produce the same attraction?',ink,49,700)
text(60,169,'Four sources have equal free energy and zero net axial momentum. They generate different impulses.',mid,27)
text(60,208,'Both predictions use the same evolving source intensity and a single calibration at q = 0.',mid,25)
for i,l in enumerate(laws):
    x0=110+i*746
    y=lambda v:740-96*v
    text(x0+285,286,['One/four interaction','Full interaction'][i],ink,33,700,'middle')
    for v in range(5):
        line(x0-5,y(v),x0+600,y(v))
        text(x0-23,y(v)+8,v,mid,22,400,'end')
    for mode,c in [('energy',warm),('bond',teal),('actual',ink)]:
        prev=None
        for r in cases:
            x=x0+22+760*r['q'];s=r['data'][l]
            v=1e10*(s['obs']['impulse'] if mode=='actual' else s['results']['impulse'][mode]['value'])
            if mode=='actual':
                dot(x,y(v),ink,5)
                text(x,y(v)+40,f'{v:.2f}',ink,22,700,'middle')
                text(x,y(0)+37,f"{r['q']:g}",mid,23,400,'middle')
            else:
                if prev:line(*prev,x,y(v),c,5,'12 7' if mode=='energy' else '')
                dot(x,y(v),c,11,bg)
                prev=x,y(v)
    text(x0+295,820,'Constituent wave number q',mid,24,400,'middle')
dot(108,874,ink,5)
text(132,882,'Measured impulse per action',ink,24,700)
for x,c,label in [(555,warm,'Energy prediction'),(965,teal,'Spatial bond prediction')]:
    line(x,874,x+60,874,c,5,'12 7' if c==warm else '')
    text(x+78,882,label,c,24,700)
text(60,944,'Impulse is in units of 10⁻¹⁰. The moving constituents travel in opposite directions with equal weight.',mid,24)
text(60,980,'A slab simulation at resolution n = 4. Each panel uses its own interaction law and reference impulse.',mid,23)
Path('flux.svg').write_text('\n'.join(a+['</svg>'])+'\n')
subprocess.run(['rsvg-convert','flux.svg','-o','flux.png'],check=True)
