from pathlib import Path
import json,math
def svg(name,head,sub,draw):
 s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 455" font-family="Arial" fill="#123547"><rect width="1000" height="455" rx="18" fill="#f2f7f8"/>']
 def label(x,y,t,size=22,c='#123547',a='start',weight=400):
  s.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{a}" font-weight="{weight}" fill="{c}">{t}</text>')
 label(34,46,head,31,weight=700);label(34,83,sub,21)
 draw(label,s);Path('art/'+name+'.svg').write_text(''.join(s)+'</svg>')
teal='#006f69';orange='#ad441e'
def phase(label,s):
 for j,k in enumerate((1,5)):
  label(34,144+134*j,['Slow waves','Coherent steps'][j],23,teal,'start',700)
  label(34,177+134*j,['25 of 25','5 of 25'][j])
  for i in range(25):
   x=236+29.7*i;y=144+134*j
   s.append(f'<circle cx="{x}" cy="{y}" r="12" fill="{teal if i%k==0 else "#cddcdf"}"/>')
   if i%5==0:label(x,y+44,i,21,teal,'middle')
 label(34,375,'Each dot represents a counter harmonic, indexed 0 to 24.',24)
 label(34,416,'The five surviving phases distinguish products modulo five.',24,teal,'start',700)
svg('selection','Two restrictions from the same multiplication rule','25 counter states    /    long step of length 5    /    unit twist',phase)
def clock(label,s):
 for j,(h,n) in enumerate([('Time 0.8',0),('Time 3.2',150),('Time 3.2',30)]):
  y=146+94*j;label(35,y,h,24,weight=700);label(35,y+28,['10⁻¹² rad','10⁻¹² rad','10⁻¹⁰ rad'][j],21)
  s.append(f'<rect x="210" y="{y-17}" width="578" height="33" rx="5" fill="#d4e2e5"/><rect x="210" y="{y-17}" width="{578*n/150}" height="33" rx="5" fill="{orange if j==2 else teal}"/>')
  label(819,y+9,f'{n} / 150',26,teal,'start',700)
 label(35,419,'All 282 missing-input or interaction-off clock controls stayed silent.',23)
svg('clock','When could the clock read the product?','Correct phase readings at two observation times and two detection thresholds',clock)
def flux(label,s):
 data=json.loads(Path('../../round125/dilute/results.json').read_text())
 for p,c in [(5,teal),(3,orange)]:
  pts=[]
  for v in data:
   if v['N']==1 and v['p']==p and v['h']==.01:
    x=150+29*(v['hi']-9);y=336-194*v['flux'];pts.append((x,y))
    label(x,y-16,f"{100*v['flux']:.1f}%",22,c,'middle',700)
    if p==3:label(x,371,v['hi'],21,'#123547','middle')
  s.append(f'<polyline points="{" ".join(f"{x},{y}"for x,y in pts)}" fill="none" stroke="{c}" stroke-width="4"/>')
  for x,y in pts:s.append(f'<circle cx="{x}" cy="{y}" r="7" fill="{c}"/>')
  label(805,pts[-1][1]+7,'Sixth power' if p==5 else 'Fourth power',22,c,'start',700)
 label(34,424,'Horizontal axis shows log of outer radius relative to the starting width.',21)
svg('flux','How much of the original source is visible far away?','Fraction of radial flux remaining in three dimensions at fixed scaled action N = 1',flux)
def retention(label,s):
 data=json.loads(Path('../../round126/matched/results.json').read_text())
 for j in [100,75,50,25,0]:
  y=350-2.17*j
  label(87,y+7,str(j)+'%',19,a='end')
  s.append(f'<path d="M100 {y}H930" stroke="#c7d5db"/>')
 for k,c in [('7',teal),('8',orange)]:
  pts=[(100+830*r['t']/160,350-217*r['core']) for r in data[k]]
  s.append(f'<polyline points="{" ".join(f"{x},{y}" for x,y in pts)}" fill="none" stroke="{c}" stroke-width="5"/>')
 for t in range(0,161,40):label(100+830*t/160,383,t,20,a='middle')
 label(100,425,'Coupled at t = 160     99.68%',23,teal,'start',700)
 label(550,425,'Free at t = 160     16.78%',23,orange,'start',700)
svg('retention','How much of the wave stays within radius 25?','Same 10% expansion at launch    /    N = 1    /    time in scaled units',retention)
def dilation(label,s):
 data=json.loads(Path('../composite/results.json').read_text())
 for j in [0,3,6,9]:
  y=340-23*j
  label(78,y+6,str(j)+'×',20,a='end')
  s.append(f'<path d="M93 {y}H804" stroke="#cad9dc"/>')
 for i,(name,c) in enumerate([('Binding',orange),('Universal',teal)]):
  pts=[]
  for r in data:
   if r['N']!=.0625 or r['h']!=.01:continue
   v=r['v'];x=100+995*v;y=340-23*r['measured' if not i else 'control']
   pts.append((x,y))
   if i==0:label(x,377,str(v),20,a='middle')
  s.append(f'<polyline fill="none" stroke-width="4" stroke="{c}" points="{" ".join(f"{x},{y}"for x,y in pts)}"/>')
  for x,y in pts:s.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{c}"/>')
  label(809,pts[-1][1]+7,name,23,c,weight=700)
 label(35,423,'Horizontal axis shows speed as a fraction of the limiting wave speed.',21)
svg('binding','Motion changes the binding correction','Magnitude relative to rest    /    reduced model at N = 1/16',dilation)
