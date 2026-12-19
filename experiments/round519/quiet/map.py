import csv,numpy as np
rows=list(csv.DictReader(open('grid.csv')))
parts=['<svg xmlns="http://www.w3.org/2000/svg" width="1090" height="676" viewBox="0 0 1090 676"><rect width="1090" height="676" fill="#faf9f4"/><g font-family="sans-serif" fill="#142f47" font-size="14">']
def text(x,y,t,size=14,anchor='start',color='#142f47'):
 parts.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" text-anchor="{anchor}">{t}</text>')
def rect(x,y,w,h,color,stroke='none',thick=1):
 parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}" stroke="{stroke}" stroke-width="{thick}"/>')
def color(v):
 u=min(1,abs(v)/.3)
 c=(1-u)*np.array([251,246,231])+u*np.array([159,60,18] if v>=0 else [19,92,122])
 return '#%02x%02x%02x'%tuple(c.astype(int))
text(42,39,'A drive that cancels timing error in one clock can amplify it in another',25)
text(42,68,'Predicted phase error 120 units after release, as a percentage of kinematic lag. Nominal speed 0.016.')
for j,w in enumerate(['0.394591845','0.407']):
 x0=93+532*j
 text(x0+210,111,['A   ·   ω = .394592','B   ·   ω = .407'][j],18,'middle')
 for i in range(14):text(x0+30*i+15,537,str(400+i*25),12,'middle')
 for i in range(11):text(x0-9,149+36*i,str(100+i*20),13,'end')
 for r in rows:
    if r['w']!=w:continue
    s,d=map(int,r['code'].split('d'))
    v=float(r['end'])
    x=x0+(s-400)//25*30;y=128+(d-100)//20*36
    rect(x,y,29,35,color(v))
    text(x+14.5,y+22,str(round(v*100)).replace('-','−'),11,'middle','white' if abs(v)>.19 else '#142f47')
    if r['code']==open('selected.txt').read().strip():
        rect(x+1,y+1,27,33,'none','#070a20',3)
 text(x0+210,563,'Pulse spacing S',15,'middle')
 text(x0-27,114,'D',14,'middle')
for i in range(200):rect(51+i*1.65,599,1.7,13,color(.003*i-.3))
for i in range(5):text(51+i*82.5,633,['≤−30','−15','0','15','≥30'][i],13,'middle')
text(436,608,'Boxed choice minimizes a combined endpoint, last-60 and path error score.')
text(436,633,'D is the pulse duration. Negative errors mean more lag than predicted.')
open('landscape.svg','w').write(''.join(parts+['</g></svg>']))
