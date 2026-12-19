from pathlib import Path
import json,math
z=json.loads(Path('results.json').read_text())['runs']['2']
data=[list(map(float,l.split()[1:])) for l in Path('packet2.txt').read_text().splitlines() if l.startswith('total ')]
v=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1400 856" width="1400" height="856">','<rect width="1400" height="856" fill="#faf9f5"/>']
ink='#132c43';teal='#017268';salmon='#c04426';gray='#617588'
def label(x,y,t,size=22,c=ink,weight=400,a='start'):
 v.append(f'<text font-family="Helvetica Neue, Helvetica, Arial, sans-serif" x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{weight}" text-anchor="{a}">{t}</text>')
def line(x,y,x1,y1,c,w=1):
 v.append(f'<path d="M{x} {y} L{x1} {y1}" stroke="{c}" stroke-width="{w}"/>')
def curve(x,vals,c,w=3):
 d=' '.join(('M' if not j else 'L')+f'{x+540*t/512:.2f},{550-290*a:.2f}' for j,(t,a) in enumerate(vals))
 v.append(f'<path fill="none" stroke="{c}" stroke-width="{w}" d="{d}"/>')
label(55,65,'How much of each wave returns after a collision?',43,ink,700)
label(55,110,'Two identical waves travel toward each other along the same axis. Both start with amplitude 70.',24)
label(55,151,'Periodic boundaries   •   500 × 500 × 1,200 spatial sites   •   Equal counter phases   •   No external drive or damping',20,gray)
label(100,215,'Overlap at the center of the box',25,ink,700)
label(100,245,'Central contrast divided by initial total contrast',21,gray)
for j in range(5):
 y=550-290*j/4;line(100,y,640,y,'#c8d1d9')
 label(87,y+7,str(j*25)+'%',19,gray,400,'end')
 label(100+135*j,585,str(j*128),19,gray,400,'middle')
curve(100,[(x[0]*.2,x[9]/data[0][4]) for x in data],teal,4)
label(370,622,'Elapsed model time',20,gray,400,'middle')
label(436,294,'93.3% at peak',20,teal,600)
label(735,215,'Error in the outgoing wave at time 512',25,ink,700)
label(735,245,'Relative to an independently evolved pair',21,gray)
q=z['fits'][-1]
for i,(name,val) in enumerate([('Direct comparison',q['unaligned']),('Allow a phase shift',q['unshifted']),('Allow phase and position shifts',q['residual'])]):
 y=301+111*i
 label(735,y,name,22,ink,500)
 v.append(f'<rect x="735" y="{y+15}" width="{val*2200:.3f}" height="26" fill="{salmon if not i else teal}"/>')
 label(748+val*2200,y+36,f'{val*100:.2f}%',22,ink,600)
label(735,623,'The fitted position changes by 0.4 spatial units.',20,gray)
line(54,660,1346,660,'#aabac4')
label(55,711,'The outgoing cores retain 99.63% of the projected action in the independent comparison.',26,ink,700)
label(55,757,'This ratio uses the evolved reference at the same time. The two waves also change when propagated separately.',22,gray)
label(55,801,'The finite observation cannot distinguish reflection from transmission of identical waves or establish stability.',22,gray)
Path('collision.svg').write_text('\n'.join(v+['</svg>'])+'\n')
