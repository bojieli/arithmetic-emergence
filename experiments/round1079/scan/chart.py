from pathlib import Path
import csv
rows=[{k:float(r[k]) for k in ('d','unitPct','second','first','raw','fixed','cap','dt')}|dict(q=r['q']) for r in csv.DictReader(open('main.csv'))]
exec(Path('../../round519/quiet/diagram.py').read_text().split("text(44,39")[0].replace('from measure import *',''))
text(45,46,'The complete trip and the second half test different clock properties',24)
text(45,80,'All clocks use the same +.046H correction and a measurement window from 880 to 960.',17)
colors=['#1c6e6f','#b54c25','#595294']
for i,(label,color) in enumerate(zip(['W · weak','M · mixed','P · pure'],colors)):
 x=65+i*180
 line(x,119,x+27,119,color,3)
 text(x+35,124,label,16)
for left,key,tit,unit,ticks,limits in [(98,'unitPct','Corrected gain vs measured path','Error as a percentage of the path prediction',[-1,0,1,2,3],(-1.25,3.1)),(620,'second','Corrected gain after 450 vs half budget','Excess above the point bound in microtime',[-300,-200,-100,0,100],(-335,125))]:
 text(left,188,tit,19);text(left,216,unit,15)
 X=lambda d:left+(d-60)/140*380
 Y=lambda y:648-390*(y-limits[0])/(limits[1]-limits[0])
 if key=='unitPct':rect(left,Y(1),380,Y(-1)-Y(1),'#e1eee8')
 else:rect(left,Y(limits[1]),380,Y(0)-Y(limits[1]),'#f6e1d3')
 for tick in ticks:
    yy=Y(tick)
    line(left,yy,left+380,yy,'#547182' if tick==0 else '#bfccd1',1.3 if tick==0 else 1)
    text(left-10,yy+5,str(tick),14,'end')
 for d in [60,80,100,120,140,160,200]:
    line(X(d),648,X(d),653,'#8899a0')
    text(X(d),676,str(d),14,'middle')
 text(left+190,710,'Pulse width',16,'middle')
 for q,color in zip('lmp',colors):
    pts=[(X(r['d']),Y(r[key])) for r in rows if r['q']==q and r['dt']==.02]
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]):
        if x1-x0<56:line(x0,y0,x1,y1,color,2.5)
    for x,y in pts:parts.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{color}"/>')
text(45,760,'Left shading marks the 1% tolerance. Right shading marks impossible second-half gains for a point clock.',16)
text(45,787,'Evaluated at h=.04, dt=.02 with R36 tracking. Lines join adjacent completed samples only.',14)
open('width.svg','w').write(''.join(parts+['</g></svg>']))
