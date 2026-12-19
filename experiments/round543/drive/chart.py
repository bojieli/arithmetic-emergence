from validate import *
exec(Path('../../round519/quiet/diagram.py').read_text().split("text(44,39")[0].replace('from measure import *',''))
text(44,45,'Smoother reversal reduces peak timing error in all four clocks',25)
text(44,78,'The 1,350-unit experiment keeps the original field law, stationary controls and force calibration.',16)
colors=['#c15a24','#056b76']
a,u,z=history(np.arange(0,1230.1,.5))
c=np.loadtxt('selected.txt')
for j,(x,b,scale,title,tick) in enumerate([(95,a,160,'Prescribed acceleration  × 10⁴',4),(605,u,16,'Prescribed speed with direction  × 10³',20)]):
 text(x,132,title,18)
 y=lambda val:268-97*val/tick
 for v in [-tick,-tick/2,0,tick/2,tick]:
    line(x,y(v),x+400,y(v),'#b5bcc3' if v==0 else '#d9dbdb')
    text(x-10,y(v)+5,str(int(v)),13,'end')
 for k,h in enumerate([np.eye(n)[0],c]):
    pts=' '.join(f'{x+i*400/2700:.1f},{y(v):.2f}' for i,v in enumerate(b@h*scale) if i%3==0)
    pts+=f' {x+400},268'
    dash='stroke-dasharray="6 3"' if not k else ''
    parts.append(f'<polyline points="{pts}" stroke="{colors[k]}" stroke-width="2.5" fill="none" {dash}/>')
 for v in [0,270,540,810,1080,1350]:text(x+v*400/1350,395,str(v),13,'middle')
 text(x+200,420,'Time',15,'middle')
text(45,476,'Peak moving phase discrepancy as a percentage of path lag',21)
text(45,504,'Extrapolation from two speeds at fixed mesh. The dots show the predictions for the new drive.',15)
rows=[r for r in csv.DictReader(open('extrapolation.csv')) if r['key']=='e150']
for j,r in enumerate(rows):
 y=542+48*j
 text(70,y+6,r['profile'],17)
 for k,key in enumerate(['baseline','winner']):
    v=float(r[key])*100
    rect(110,y-16+18*k,v*92,14,colors[k])
    text(118+v*92,y-4+18*k,f'{v:.2f}%',14)
 v=float(r['forecast'])*100
 parts.append(f'<circle cx="{110+v*92}" cy="{y+9}" r="4.6" fill="#f9f7ec" stroke="#173e5c" stroke-width="2"/>')
for x,k,label in [(100,0,'Original pulses'),(405,1,'New waveform')]:
 rect(x,744,35,12,colors[k]);text(x+45,755,label,16)
text(732,755,'E150 centroid   ·   h = 1, dt = .05',15)
open('drive.svg','w').write(''.join(parts+['</g></svg>']))
