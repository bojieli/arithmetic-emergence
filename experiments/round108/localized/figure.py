from run import *
from html import escape
import subprocess
ink='#132841';mid='#465f74';coral='#be4b25';teal='#007667';blue='#235ca1';gold='#a4690a';grey='#d7e1ea';paper='#f7fafb'
W,H=1520,920
def begin(label,title,subtitle):
    global buf
    buf=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Arial, sans-serif">',f'<rect width="{W}" height="{H}" fill="{paper}"/>']
    text(60,54,label,23,teal,700)
    text(60,118,title,46,ink,700)
    text(60,165,subtitle,26,mid)
def save(name):
    Path(name+'.svg').write_text('\n'.join(buf+['</svg>'])+'\n')
    subprocess.run(['rsvg-convert',name+'.svg','-o',name+'.png'],check=True)
def text(x,y,msg,size=23,c=ink,bold=400,anchor='start'):
    buf.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{bold}" text-anchor="{anchor}">{escape(str(msg))}</text>')
def line(a,b,x,y,c=grey,w=2,dash='none'):
    buf.append(f'<line x1="{a}" y1="{b}" x2="{x}" y2="{y}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{dash}"/>')
def dot(x,y,c,r=5,hollow=False):
    buf.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="{r}" stroke="{c}" stroke-width="2.5" fill="{paper if hollow else c}"/>')
def chart(data):
    begin('R108    /    FINITE PACKETS','Both clocks slow down and both trajectories bend','Absolute prediction error across 24 measurements per row, with the same coupling fixed before the experiment.')
    def x(t):return 465+24*t
    for t in range(0,36,5):
        line(x(t),247,x(t),739,coral if t==20 else grey,2,'5 6' if t==20 else 'none')
        text(x(t),230,f'{t}%',22,coral if t==20 else mid,400,'middle')
    text(1460,230,'Worst',23,ink,700,'end')
    labels=[('Broad phase','Single carrier frequency','phase','gradient'),('Broad phase','Rate along the detector path','phase','proper'),('Narrow phase','Single carrier frequency','thin','gradient'),('Transverse bend','Mean field gradient','bend','gradient'),('Transverse bend','Circular position weighting','bend','cosine')]
    for j,(k,t,obs,model) in enumerate(labels):
        y=296+j*97
        text(60,y-4,k,25,ink,700)
        text(60,y+27,t,22,mid)
        vals=[]
        for i,r in enumerate(data['rows'][:12]):
            for h,z in enumerate(r['components']):
                v=100*abs(z['pred'][obs][model]/z['values']['direct'][obs]-1)
                vals.append(v)
                dot(x(v),y+(i//4-1)*20+(-4 if h==0 else 4),[blue,teal,gold][i//4],5,h==1)
        text(1460,y+9,f'{max(vals):.2f}%',27,coral if max(vals)>20 else ink,700,'end')
    for i,n in enumerate([72,96,120]):
        dot(68+190*i,787,[blue,teal,gold][i],7)
        text(86+190*i,795,f'Box side {n}',22)
    for h in (0,1):
        dot(670+190*h,787,ink,7,h==1)
        text(688+190*h,795,f'Harmonic {h+1}',22)
    line(1072,788,1112,788,coral,3,'5 4')
    text(1123,795,'20% primary threshold',22,coral)
    line(60,825,1460,825)
    text(60,865,'The primary forecast missed four bends. Choosing a different detector changes the measured phase.',25,ink,700)
    save('clocks')
def energy(spread,overlap):
    begin('R108    /    LINEAR ENERGY AND NONLINEAR RESPONSE','The source depends on how the energy is distributed','The same spatial density predicts phase lag and momentum transfer when the field varies slowly.')
    text(60,242,'Source per unit linear energy',29,ink,700)
    text(60,279,'Infinite-time average for a single mode',23,mid)
    text(829,242,'Largest terminal errors',29,ink,700)
    text(829,279,'24 comparisons with the full nonlinear model',23,mid)
    low=design(1,0.)['base']
    def x(l):return 155+l/14.5*565
    def y(v):return 698-(v-1)*4950
    for v in [1.,1.02,1.04,1.06]:
        text(130,y(v)+8,f'{v:.2f}',23,mid,400,'end')
        line(x(0),y(v),x(14.5),y(v))
    pts=[]
    for i in range(1001):
        l=low+(C-2*low)*i/1000
        ratio=-800*lapse.slope(l)/angle(l)
        pts.append(f'{x(l):.2f},{y(ratio):.2f}')
    buf.append('<polyline fill="none" stroke="'+blue+'" stroke-width="5" points="'+' '.join(pts)+'"/>')
    for t in [0,3,6,9,12]:
        text(x(t),735,t,22,mid,400,'middle')
    text(437,780,'Spatial eigenvalue',24,mid,400,'middle')
    for l,c in [(low,teal),(C-low,coral)]:
        p=-800*lapse.slope(l)/angle(l)
        dot(x(l),y(p),c,8)
    text(690,344,'Upper edge   1.06980',24,coral,700,'end')
    text(172,553,'Lower edge   1.00073',24,teal,700)
    line(176,570,165,674,teal)
    line(772,220,772,780)
    text(1324,337,'Phase',23,blue,700,'end')
    text(1466,337,'Impulse',23,teal,700,'end')
    for j,(label,t) in enumerate([('Single frequency','lapse'),('Full energy','energy'),('Spatial density','individual')]):
        b=391+j*103
        line(829,b-34,1466,b-34)
        text(829,b,label,24,ink,700)
        text(829,b+35,['Carrier frequency × action','All bands, both temporal signs','Field applied to each site'][j],21,mid)
        for k,m in enumerate(['phase','momentum']):
            v=spread['primary'][m+'_error']['range'][1] if t=='energy' else overlap['primary'][m][t]['maximum']
            text([1324,1466][k],b+7,f'{100*v:.4g}%',24,[blue,teal][k],700,'end')
    text(829,714,'The phase comparison uses a whole-packet',23,mid)
    text(829,748,'reference. The impulse uses translation momentum.',23,mid)
    line(60,810,1460,810)
    text(60,856,'Equal energies give distinct sources on opposite edges of the spectrum.',26,ink,700)
    text(60,891,'The energy here is a conserved quantity of the linearized dynamics with a specified frequency branch.',23,mid)
    save('energy')
if __name__=='__main__':
    readout=lambda k:json.loads(Path(k+'.json').read_text())
    if '--partial' in sys.argv:chart(score(True))
    else:
        chart(readout('results'))
        energy(readout('spread'),readout('overlap'))
