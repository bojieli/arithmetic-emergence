import csv
from pathlib import Path
exec(Path('../../round519/quiet/diagram.py').read_text().split("text(44,39")[0].replace('from measure import *',''))
rows=[r for r in csv.DictReader(open('rates.csv')) if r['width']=='40' and r['dt']=='0.05' and r['start']=='900' and (r['p'][0]!=r['p'][1] or r['side']=='0')]
text(52,53,'Freely falling clocks with two different internal laws',26)
text(52,85,'Observed slowdown beyond the retarded scalar prediction, divided by the velocity correction.',17)
text(52,114,'A ratio of 1 means the extra slowdown matches the prediction. All 16 comparisons use the same estimator.',15)
X=lambda v:250+(v-.90)*3000
for j in range(6):
 v=.9+j*.05
 line(X(v),172,X(v),671,'#768da1' if j==2 else '#d2d5d7',2 if j==2 else 1)
 text(X(v),156,f'{v:.2f}',15,'middle')
text(50,159,'D',15);text(120,159,'Receiver / source',14)
for i,label in enumerate(['p/p','p/w','w/p','w/w']*2):
 y=197+i*61
 text(50,y+5,str(220 if i<4 else 260),16)
 text(148,y+5,label,16)
 for rule,dy,color in [('native',-9,'#b4531b'),('abelian',9,'#056b76')]:
    pair=label.replace('/','')
    if rule=='native':pair=pair.translate(str.maketrans('pw','ab'))
    r,=[r for r in rows if r['rule']==rule and r['D']==('220' if i<4 else '260') and r['p'][::1-2*int(r['side'])]==pair]
    v=float(r['ratio']);x=X(v)
    line(X(1),y+dy,x,y+dy,color,2)
    parts.append(f'<circle cx="{x}" cy="{y+dy}" r="5" fill="{color}"/>')
    text(x+11,y+dy+5,f'{v:.4f}',14,'start',color)
 line(48,y+30,1000,y+30,'#bbced2' if i==3 else '#e6e5df')
for x,title,c in [(60,'Native R496','#b4531b'),(300,'Commuting R613','#056b76')]:
 line(x,712,x+36,712,c,4);text(x+49,717,title,16)
text(60,751,'p is the compact profile and w is the broad profile in each law. D is the initial separation.',15)
text(60,777,'In-phase pairs, t = 900–1100, h = 2, dt = .05. The axis is expanded around 1 to show deviations.',15)
open('transfer.svg','w').write(''.join(parts+['</g></svg>']))
