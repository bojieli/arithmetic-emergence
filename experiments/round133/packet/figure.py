from run import *
from html import escape
import subprocess
data=evaluate(True) if '--partial' in sys.argv else json.loads(Path('results.json').read_text())
ink='#152a43';grey='#516375';teal='#00776b';red='#bc4925';grid='#d5dfe9';bg='#f7fafc'
buf=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1560" height="960" viewBox="0 0 1560 960" font-family="Arial, sans-serif"><rect width="1560" height="960" fill="{bg}"/>']
def text(x,y,s,c=ink,size=23,bold=400,anchor='start'):
    buf.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{bold}" text-anchor="{anchor}">{escape(str(s))}</text>')
def dot(x,y,c,r=7,hollow=False):
    buf.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" stroke="{c}" stroke-width="3" fill="{bg if hollow else c}"/>')
def line(x,y,w,z,c=grid,k=2):
    buf.append(f'<line x1="{x}" y1="{y}" x2="{w}" y2="{z}" stroke="{c}" stroke-width="{k}"/>')
text(56,54,'R133    /    MATCHED MOVING PACKETS',teal,23,700)
text(56,118,'Which response stays constant as the clocks move?',ink,47,700)
text(56,171,'The packets travel at the same speeds in the same prescribed field. Only the interaction density changes.',grey,26)
for x,c,s in [(56,teal,'Steps 1 and 4'),(353,red,'Full density, steps 1 and 5')]:
    line(x,226,x+65,226,c,5)
    text(x+80,234,s,ink,24,700)
for i,s in enumerate(['Harmonic 1','Harmonic 2']):
    dot(868+i*258,226,ink,7,i==1)
    text(891+i*258,234,s)
for j,m in enumerate(['clock','impulse']):
    left=55+763*j
    text(left,308,['Clock slowing per unit field','Impulse per unit carrier energy'][j],ink,30,700)
    text(left,347,['Normalized by the resting response scale','Per unit field gradient and resting response scale'][j],grey,22)
    x=lambda b:left+72+600*b/.8
    y=lambda v:729-v*(114 if j==0 else 287)
    for v in ([0,1,2,3] if j==0 else [0,.25,.5,.75,1,1.2]):
        text(x(0)-17,y(v)+8,f'{v:g}',grey,22,400,'end');line(x(0),y(v),x(.8),y(v))
    for b in [0,.2,.4,.5,.68,.8]:
        text(x(b),763,f'{b:g}',grey,21,400,'middle')
    text(x(.4),808,'Speed as a fraction of neutral wave speed',grey,23,400,'middle')
    for law,col in [('full',red),('blend',teal)]:
        def value(b):
            s=1-b*b
            return (s if j else 1) if law=='blend' else (1 if j else 1/s)
        pts=' '.join(f'{x(b/250):.2f},{y(value(b/250)):.2f}' for b in range(201))
        buf.append(f'<polyline points="{pts}" stroke="{col}" fill="none" stroke-width="4"/>')
        for row in data['rows']:
            if row['n']!=8 or row['law']!=law:continue
            for z in reversed(row['components']):
                dot(x(row['beta']),y(z['obs'][m]/g),col,8 if z['r']==2 else 4,z['r']==2)
line(771,283,771,814)
line(56,850,1494,850)
text(56,892,'Lines show the limiting predictions. Points show both simulated clocks at spacing 0.025.',ink,25,700)
text(56,931,'Carrier energy means launch action times carrier frequency. Clock slowing uses the measured unforced detector rate.',grey,22)
Path('responses.svg').write_text('\n'.join(buf+['</svg>'])+'\n')
subprocess.run(['rsvg-convert','responses.svg','-o','responses.png'],check=True)
