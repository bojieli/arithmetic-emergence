import csv,numpy as np
from pathlib import Path
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1050 705"><rect width="1050" height="705" fill="white"/>']
def label(x,y,s,size=14,c='#193047',bold=400,anc='start'):
 out.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{bold}" text-anchor="{anc}" font-family="Arial,sans-serif">{s}</text>')
def line(x,y,u,v,c='#dbe4ea',w=1,dash=''):
 out.append(f'<path d="M{x} {y}L{u} {v}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{dash}"/>')
def dot(x,y,c,rad):
 out.append(f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{c}"/>')
a,b,c='#076f78','#b14d17','#665293'
from general import calibration,get550,get,predict
def measured(k):
 return np.array([float(row['observed']) for row in csv.DictReader(open('sixty/timing.csv')) if row['label']==k]).reshape(5,3)
z,F,G,P,C=calibration()
p=get(540,'mirror')
c60=(measured('both')+p)/2-measured('mixed')
c90=(get550('ii')+p)/2-get550('i1')
label(50,50,'The interaction between two exterior waves depends on phase',25,bold=700)
label(50,82,'Clock shifts in ppm after removing the incoming scalar and matched uniform control',17)
x=lambda q:120+4.55*q
y=lambda v:150-v*5600
label(50,120,'Interaction contrast',17,bold=700)
for v in np.arange(0,-.06001,-.01):
 line(105,y(v),940,y(v));label(94,y(v)+5,f'{v:.2f}',15,anc='end')
for q in range(0,181,30):label(x(q),511,str(q)+'°',16,anc='middle')
d=' '.join(f'{x(t)},{y(C[:,1].mean()*(1-np.cos(np.radians(t))))}' for t in range(181))
out.append(f'<polyline points="{d}" fill="none" stroke="{b}" stroke-width="3"/>')
for q,vals in [(0,C*0),(60,c60),(90,c90),(180,2*C)]:
 v=vals[:,1].mean();color=a if q in (60,90) else c
 dot(x(q),y(v),color,7)
 if q:label(x(q)-8,y(v)+33 if q<180 else y(v)-22,f'{v:.5f}',16,color,600,'end')
label(525,546,'Relative phase of the two exterior waves',17,anc='middle')
dot(98,593,c,6);label(114,599,'Real-sign calibration',16)
dot(373,593,a,6);label(390,599,'Held-out phases',16)
line(629,593,665,593,b,3);label(681,599,'Cosine forecast',16)
label(50,641,'Contrast equals the mean of the two equal-phase shifts minus the mixed-phase shift.',16)
label(50,669,'Each point averages five common translations at separation 260 and shell radius 88.',16)
out.append('</svg>')
Path('phase.svg').write_text(''.join(out))
