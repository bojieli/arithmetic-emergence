from run import *
from html import escape
d=json.loads(Path('results.json').read_text()) if '--partial' not in sys.argv else evaluate(True)
chosen=[r for r in d['rows'] if r['group']=='balanced' and not r['bw'] and r['q'] in (0.,.71)]
assert len(chosen)==8
ink='#132d43';mid='#4b6072';teal='#00726b';warm='#b04516';purple='#68498a';grid='#c8dbe3';bg='#f8fbfb'
a=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1540" height="1000" viewBox="0 0 1540 1000" font-family="Arial,sans-serif"><rect width="1540" height="1000" fill="{bg}"/>']
def text(x,y,s,c=ink,size=23,bold=400,anchor='start'):
    a.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{bold}" text-anchor="{anchor}">{escape(str(s))}</text>')
def line(x,y,x1,y1,c=grid,w=2,dash=''):
    a.append(f'<line x1="{x}" x2="{x1}" y1="{y}" y2="{y1}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{dash}"/>')
def dot(x,y,c,r=7,fill=None):
    a.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill or c}" stroke="{c}" stroke-width="4"/>')
text(60,53,'R165    /    TEMPORAL PHASE',teal,22,700)
text(60,116,'Can a source attract when its initial displacement is zero?',ink,47,700)
text(60,167,'Every source has the same free energy and zero signed action. Changing relative temporal phase',mid,26)
text(60,206,'varies the initial displacement. The previous slice still carries information about the motion.',mid,26)
for i,q in enumerate([0.,.71]):
    cases=[r for r in chosen if r['q']==q]
    left=115+737*i
    x=lambda j:left+28+j*172
    y=lambda v:742-v*(60 if not i else 121)
    text(left+285,275,'Spatial wave number q = '+str(q),ink,30,700,'middle')
    a.append(f'<rect x="{x(2)-48}" y="314" width="96" height="428" fill="#fff0df"/>')
    for v in range(8 if not i else 4):
        line(left,y(v),left+570,y(v))
        text(left-17,y(v)+7,v,mid,22,400,'end')
    for j,label in enumerate(['0','π/2','π','3π/2']):
        text(x(j),783,label,warm if j==2 else mid,24,700 if j==2 else 400,'middle')
    for mode,c,w,style in [('energy',purple,4,'4 7'),('initial',warm,4,'13 7'),('cycle',teal,5,''),('actual',ink,0,'')]:
        prev=None
        for r in cases:
            g=r['data']['blend'];v=(g['obs']['impulse'] if mode=='actual' else g['results']['impulse'][mode]['value'])*1e10
            j=r['phase'];px=x(j);py=y(v)
            if prev and w:line(*prev,px,py,c,w,style)
            prev=px,py
            if mode=='actual':
                dot(px,py,ink,5)
                text(px,py+42,f'{v:.2f}',ink,22,700,'middle')
            else:dot(px,py,c,11 if mode=='cycle' else 6,bg)
    text(left+285,823,'Relative temporal phase',mid,24,400,'middle')
dot(90,878,ink,5)
text(115,886,'Measured impulse',ink,24,700)
for p,c,label,dash in [(405,warm,'Initial bonds','12 7'),(713,purple,'Free energy','4 7'),(1045,teal,'Cycle-averaged bonds','')]:
    line(p,878,p+62,878,c,5,dash);text(p+80,886,label,c,24,700)
text(60,946,'At phase π the initial bond strength is zero. The probe still receives an impulse.',ink,25,700)
text(60,980,'One/four interaction at n = 4. Impulse per probe action in units of 10⁻¹⁰. Vertical scales differ.',mid,23)
Path('quadrature.svg').write_text('\n'.join(a+['</svg>'])+'\n')
subprocess.run(['rsvg-convert','quadrature.svg','-o','quadrature.png'],check=True)
