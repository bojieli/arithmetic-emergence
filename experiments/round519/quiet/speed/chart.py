from pathlib import Path
import csv
exec(Path('../diagram.py').read_text().split("text(44,39")[0].replace('from measure import *',''))
rows=[{k:float(v) if k not in ('profile','path','timing','reunion') else v for k,v in r.items()} for r in csv.DictReader(open('data.csv')) if r['path']=='e150']
text(44,48,'The clock discrepancy shrinks with the accumulated lag',27)
text(44,81,'Each mark is an independent trip with the same impulse timing. The fastest trip fails spatial return for C and D.',16)
cols=['#196777','#c45317','#8454a4','#548227']
for x,title,metric,scale,ticks in [(105,'Peak discrepancy in milliradians','absolute',1000,[0,4,8,12,16]),(625,'Peak as a percentage of path lag','moving',100,[0,2,4,6,8,10])]:
 text(x,147,title,21)
 Y=lambda r:600-390*r/ticks[-1]
 for tick in ticks:
    line(x,Y(tick),x+355,Y(tick),'#becace' if tick else '#39526a')
    text(x-13,Y(tick)+5,str(tick),16,'end')
 for j,v in enumerate([.008,.016,.024,.032]):
    text(x+355*j/3,634,str(v),16,'middle')
 text(x+177,673,'Nominal speed',15,'middle')
 for label,color in zip('ABCD',cols):
    values=[r[metric]*scale for r in rows if r['profile']==label]
    xy=[(x+355*j/3,Y(val)) for j,val in enumerate(values)]
    for (u,v),(U,V) in zip(xy,xy[1:]):line(u,v,U,V,color,2.7)
    for u,v in xy:parts.append(f'<circle cx="{u}" cy="{v}" r="5" fill="{color}"/>')
    text(u+11,v+5,label,17,'start',color)
for j,(k,c,w) in enumerate(zip('ABCD',cols,['.394591845','.407','.38798','.3894'])):
 x=84+j*247
 line(x,733,x+27,733,c,4);text(x+35,739,k+'    ω = '+w,16)
text(44,778,'Measured on the energy centroid inside radius 150. Pulses last 180 and start at 0, 525 and 1050. Readout ends at 1350.')
open('speed.svg','w').write(''.join(parts+['</g></svg>']))
