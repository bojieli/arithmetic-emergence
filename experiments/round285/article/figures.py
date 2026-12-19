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
def compare(label,s):
 for j,(title,shade) in enumerate([('Original',orange),('Revised',teal)]):
  data=json.loads(Path(f'../../round{128+j}/boost/results.json').read_text())
  data=[r for r in data if r['r']==1 and r['fraction']==1 and r['speed']==.68]
  for i,r in enumerate(data):
   x=120+i*222+88*j;y=352-24*r['binding_ratio']
   s.append(f'<rect x="{x}" y="{y}" height="{352-y}" width="78" rx="4" fill="{shade}"/>')
   label(x+39,y-8,f"{r['binding_ratio']:.3f}",22,shade,'middle',700)
   if not j:label(x+85,382,'1'if i==0 else '1/'+str(round(1/r['eps'])),21,a='middle')
  label(123+259*j,429,title,23,shade,'start',700)
 label(615,429,'Target     0.7332',23,weight=700)
 s.append('<path d="M60 334.4H954" stroke="#16354b" stroke-width="2" stroke-dasharray="5 6"/>')
svg('binding','Do bound waves keep the same time when moving?','Binding phase correction relative to rest at 0.68c, by scale ε',compare)
def lens(label,s):
 data=json.loads(Path('../../round130/exchange/lens.json').read_text())
 cases=[r for r in data if r['speed']==.8 and r['n']==2048][::2]
 for i,(r,t) in enumerate(zip(cases,['Same direction','Across the ray','Opposite direction'])):
  y=138+i*92
  label(34,y+17,t,21,weight=700)
  for j,(v,c) in enumerate([(r['original'],orange),(r['cov'],teal)]):
   w=71*v;yy=y-17+j*32
   s.append(f'<rect x="268" y="{yy}" height="23" width="{w}" fill="{c}" rx="3"/>')
   label(278+w,yy+19,f'{v:.2f}×',21,c,'start',700)
 label(34,423,'Energy alone',22,orange,'start',700);label(352,423,'Energy, momentum and stress',22,teal,'start',700)
svg('lens','How does a moving source change ray bending?','Source speed 0.8c    /    each prediction divided by its static result',lens)
def collision(label,s):
 rows=json.loads(Path('../../round134/encounter/arrival.json').read_text())
 label(37,140,'Initial distance',21,weight=700)
 label(272,140,'Peak signal by row b, divided by threshold',21,weight=700)
 for j,D in enumerate([5.5,7,9]):
  y=195+68*j
  label(40,y,D,26,weight=700)
  for b in range(5):
   v=max(max(r[2] for r in rs)for job,rs in rows if job[-1]==D and job[2:4]==[2,b])*1e12
   x=266+134*b
   s.append(f'<rect x="{x}" y="{y-35}" width="123" height="52" rx="6" fill="{teal if v>1 else orange}"/>')
   label(x+61,y,f'{v:.3g}',25,'white','middle',700)
 for i in range(5):label(327+i*134,384,f'b = {i}',21,a='middle')
 label(37,430,'Teal exceeds the threshold. Orange gives no reading by time 14.',22)
svg('collision','How far can the product travel?','Fixed first input a = 2    /    coupling 0.25    /    clock intensity at 0.1 time intervals',collision)
def packet(label,s):
 rows=json.loads(Path('../../round139/transport/focus.json').read_text())
 for j in [0,1]:
  r=next(rr for job,rr in rows if job[2:5]==[2,2,1]and job[-1]==j and job[6])
  color=[orange,teal][j]
  pts=' '.join(f'{100+24*x[0]},{367-235*x[6]}' for x in r)
  s.append(f'<polyline points="{pts}" stroke="{color}" stroke-width="4" fill="none"/>')
  label(160+350*j,432,['Unfocused','Focused'][j],24,color,weight=700)
 for i in [0,.5,1]:
  y=367-235*i
  label(86,y+7,str(int(i*100))+'%',21,a='end')
  s.append(f'<path d="M98 {y}H925" stroke="#345364" stroke-width="1" stroke-dasharray="6 4"/>')
 for i in [0,5,10,15,20,25,30]:
  label(100+24*i,397,i,20,a='middle')
 label(935,397,'Time',20,a='end')
 s.append('<path d="M793.6 115V367" stroke="#345364" stroke-width="2" stroke-dasharray="4 5"/>')
 label(780,132,'Focused reading at 28.9',19,a='end')
svg('focus','How much of the clock stays near the detector?','Fraction of signed charge within four units of its center    /    2 × 2 modulo 5',packet)
def joint(label,s):
 z=json.loads(Path('../../round141/local/sensitivity.json').read_text())
 for i,(row,text) in enumerate(zip([z[0],z[5],z[4]],['Primary test','Half as often','100× threshold'])):
  y=154+87*i
  label(36,y+6,text,23,weight=700)
  for j in range(25):
   c=teal if j<row['enclosed'] else orange if j<row['correct'] else '#c8d6db'
   s.append(f'<rect x="{252+j*24}" y="{y-17}" width="20" height="33" rx="4" fill="{c}"/>')
  label(878,y+6,str(row['enclosed'])+'/25',24,weight=700)
 label(36,400,'Teal    correct and concentrated',22,teal,weight=700)
 label(487,400,'Orange    correct but dispersed',22,orange,weight=700)
 label(36,435,'Gray    no confirmed answer by time 34',20)
svg('agreement','How sensitive is the result to the detector?','Identical field histories    /    one block per input pair, grouped by result',joint)
def received(label,s):
 z=json.loads(Path('../../round143/delivery/groups.json').read_text())['ordinary']
 rows=[w for w in z if w['want']!=5 and w['job'][2]==2]
 for k in range(27,33):
  x=200+145*(k-27)
  s.append(f'<path d="M{x} 130V360" stroke="#c7d9da"/>')
  label(x,388,k,20,a='middle')
 for j,r in enumerate(sorted(rows,key=lambda w:w['job'][3])):
  y=154+46*j
  b=r['job'][3]
  u=r['normal'][0]
  label(34,y+6,f'2 × {b}  →  {r["want"]}',21,weight=700)
  a,c=[200+145*(u[t]['time']-27)for t in ['source','report']]
  s.append(f'<path d="M{a} {y}H{c}" stroke="#689293" stroke-width="5"/><circle cx="{a}" cy="{y}" r="8" fill="{orange}"/><circle cx="{c}" cy="{y}" r="8" fill="{teal}"/>')
  label(c+18,y+6,round(u['report']['time'],1),19,teal,weight=700)
 label(40,428,'Orange    samples taken',22,orange,weight=700)
 label(434,428,'Teal    answer available to the observer',22,teal,weight=700)
svg('received','When could the observer know the product?','Five input pairs    /    elapsed time from launch    /    products modulo five',received)
def timing(label,s):
 data=json.loads(Path('../../round149/speed/results.json').read_text())
 trials=[x for x in data if x['g'] and x['a']==2 and x['k']]
 for i,title in enumerate(['Isolated reference','Reference with senders']):
  label(35,167+i*130,title,23,weight=700)
  for j,(color,law) in enumerate([(teal,'Square root'),(orange,'Quadratic')]):
   val=1000*math.sqrt(sum((x['age'][i]['measured']-x[['D','Q'][j]])**2 for x in trials)/len(trials))
   y=118+i*130+j*49
   label(342,y+24,law,21,color,'end')
   s.append(f'<rect x="363" y="{y}" width="{val*84}" height="32" rx="5" fill="{color}"/>')
   label(378+val*84,y+24,f'{val:.2f}',22,color,weight=700)
 label(35,409,'Shorter bars indicate smaller errors. The preferred formula changes.',24,weight=700)
svg('timing','Which formula fits the final clock reading?','RMS error in thousandths of a time unit    /    10 moving trials    /    time 30',timing)
def sources(label,s):
 for j,(folder,title) in enumerate([('152/equalenergy','Initial quadratic energy'),('153/branchenergy','Free oscillation energy'),('154/charges','Initial source strength')]):
  trials=list(json.loads(Path('../../round'+folder+'/results.json').read_text())['cases'].values())
  def value(h):return next(t['results']['30']['active']['dv'] for t in trials if t['width']==12 and t['high']==h)
  ratio=value(1)/value(0);y=138+j*87
  label(32,y+7,title,23,weight=700)
  color=[orange,orange,teal][j]
  s.append(f'<rect x="335" y="{y-17}" width="{ratio*475}" height="34" fill="{color}" rx="6"/>')
  label(347+ratio*475,y+7,f'{ratio:.3f}',23,color,weight=700)
 s.append('<path d="M810 101V350" stroke="#143748" stroke-width="2" stroke-dasharray="6 5"/>')
 label(810,383,'Equal response',21,a='middle')
 label(32,423,'Only the source preparation changes. The probe stays the same.',22,teal,weight=700)
svg('sourceweights','What makes two sources act alike?','Upper band response divided by lower band response    /    width 12    /    distance 30',sources)
def causal(label,s):
 data=json.loads(Path('../../round158/smooth/results.json').read_text())
 for j,(name,mode) in enumerate([('Same sample time',0),('Latest signals',1),('Fractional delay',2),('Common delay',3)]):
  vals=next(r[4]for r in data if r[:2]==['track_flat',mode])
  y=143+j*63
  label(30,y+7,name,22,weight=700)
  for i,v in enumerate(vals):
   q=v[1]*1e6;x=422+365*i;color=teal if q>0 else orange
   s.append(f'<rect x="{x+min(0,q*.265)}" y="{y-13}" width="{abs(q*.265)}" height="26" rx="4" fill="{color}"/>')
   label(x+q*.265+(10 if q>0 else -10),y+7,f'{q:+.0f}',20,color,'start'if q>0 else 'end',700)
 for x,t in [(422,'k = 0.05'),(787,'k = 0.10')]:
  label(x,111,t,20,a='middle',weight=700)
  s.append(f'<path d="M{x} 119v235" stroke="#123547" stroke-width="2"/>')
 label(30,393,'Positive means the sender slows the clock more for positive momentum.',21)
 label(30,429,'Only the last three readings can be collected by time 30.',22,teal,weight=700)
svg('collection','One field, four ways to read the clock','Difference in sender delays, in millionths of a time unit    /    radius 4    /    time 30',causal)
def drift(label,s):
 data=json.loads(Path('../../round162/drift/results.json').read_text())
 opt=json.loads(Path('../../round163/schedule/results.json').read_text())
 for j,(name,(records,bits)) in enumerate([('Three readings',data['panel4-diff2'][0]),('Four consecutive',data['panel4-diff3'][0]),('Four spaced apart',opt[0])]):
  y=148+87*j
  label(31,y+10,name,23,weight=700)
  for k,(val,col) in enumerate([(sum(a==b!=5 for a,b,_ in records),teal),(bits[1],orange)]):
   for idx in range(25):
    s.append(f'<rect x="{275+24*idx}" y="{y-20+30*k}" width="19" height="22" rx="3" fill="{col if idx<val else "#dce6e8"}"/>')
   label(893,y-1+30*k,str(val),22,col,weight=700)
 label(32,415,'Full phase precision',22,teal,weight=700)
 label(431,415,'Phase rounded to 16 values',22,orange,weight=700)
svg('drift','Which measurements recover a product?','Correct answers out of 25    /    quadratic drift    /    simulated clock intensity',drift)
def meetings(label,s):
 X=lambda x:303+16*x
 Y=lambda t:412-(t-22)*16
 def line(x,y,u,v,color,w=4,dash=''):
  s.append(f'<path d="M{X(x)} {Y(y)}L{X(u)} {Y(v)}" stroke="{color}" stroke-width="{w}" stroke-dasharray="{dash or "none"}" fill="none"/>')
 c=1.099509;t1=30/c;t2=34.4/c;t3=38.8/c
 line(0,22,0,40,'#657e88',2,'5 6')
 line(c*22-30,22,c*39-30,39,teal,6)
 line(30-c*22,22,30-c*39,39,orange,5)
 line(38.8-c*22,22,0,t3,orange,5)
 line(4.4,t2,0,t3,'#273971',6,'8 5')
 for x,t in [(0,t1),(4.4,t2),(0,t3)]:
  s.append(f'<circle cx="{X(x)}" cy="{Y(t)}" r="8" fill="#173548" stroke="white" stroke-width="2"/>')
 label(32,137,'Time ↑',21);label(32,433,'Position →',21)
 for x,t in [(0,t1),(4.4,t2),(0,t3)]:label(X(x)-(48 if x else 26),Y(t)-2,f'{t:.1f}',19,'#123547','end',700)
 for x,name,color in [(22*c-30,'a',teal),(30-22*c,'b',orange),(38.8-22*c,'v',orange)]:label(X(x),439,name,24,color,'middle',700)
 label(608,150,'One pulse carries a',25,teal,weight=700)
 label(608,189,'It meets b at the origin,',21)
 label(608,222,'then v at position +4.4.',21)
 label(608,276,'A signal can travel back',23,'#273971',weight=700)
 label(608,312,'The dashed path reaches',21)
 label(608,345,'the origin near time 35.3.',21)
 label(608,404,'Actual readouts occur later.',21)
svg('meetings','Can a single pulse contribute to two products?','Equal-speed estimate in one spatial direction    /    origin shown by the vertical line',meetings)
def directional(label,s):
 data=json.loads(Path('../../round150/universality/checkpoint169/summary.json').read_text())
 for j,(name,k) in enumerate([('Approaching at 0.25c','-25'),('Initially at rest','0'),('Receding at 0.25c','25'),('Receding at 0.50c','50')]):
  y=135+65*j
  label(28,y+11,name,21,weight=700)
  for m,(field,col) in enumerate([('one',teal),('two',orange)]):
   q=data['fine']['interharmonic'][k]['intact']['dv'][field]*1e7;x=767
   s.append(f'<rect x="{x+min(0,q*59)}" y="{y-18+25*m}" width="{abs(q*59)}" height="20" rx="3" fill="{col}"/>')
   label(x+q*59+(10 if q>0 else -10),y-1+25*m,f'{q:+.2f}',19,col,'start'if q>0 else 'end',700)
 s.append('<path d="M767 105V364" stroke="#123547" stroke-width="2"/>')
 label(35,414,'First harmonic',21,teal,weight=700)
 label(245,414,'Second harmonic',21,orange,weight=700)
 label(540,414,'Negative points toward the source.',21)
svg('directional','Does the same source move both probes alike?','Change in velocity relative to a source-free run    /    units of 10⁻⁷    /    finer grid',directional)
def branch(label,s):
 data=json.loads(Path('../../round178/feedback/results.json').read_text())
 x=next(x for x in data if (x['a'],x['b'])==(2,1))
 assert x['first']==[2,2] and [v['response'][39][1][0] for v in x['branches']]==[4,1,5]
 for i,(t,a)in enumerate([('29.4','Read 2 × 1'),('30.3','Choose input'),('34.5','Send pulse'),('38.4','Read again')]):
  xx=[44,253,521,755][i]
  label(xx,143,t,25,teal,'start',700);label(xx,174,a,21)
 for j,text in enumerate(['Row 2','Row 3','No pulse']):
  y=221+j*67
  s.append(f'<path d="M356 288 L490 {y} H505 M654 {y} H732" stroke="{teal if j<2 else orange}" fill="none" stroke-width="3"/>')
  label(522,y+7,text,23,teal if j<2 else orange)
  label(755,y+7,['2 × 2 = 4','2 × 3 ≡ 1','No answer'][j],24,weight=700)
 s.append('<path d="M155 288 H246" stroke="#006f69" stroke-width="4"/>')
 label(49,296,'2',32,weight=700);label(253,296,'j = 2',27,weight=700)
 label(38,420,'Each continuation starts from the same saved field and momentum.',22)
svg('decision','What changes when the next input is chosen later?','Example with a = 2 and b = 1. Arithmetic uses remainders modulo five.',branch)
def mixture(label,s):
 data=json.loads(Path('../../round179/analog/results.json').read_text())
 basis=json.loads(Path('../../round180/basis/results.json').read_text())
 for i,(name,ch)in enumerate([('Mean',1),('Clock',0)]):
  yy=163+127*i
  label(34,yy+22,name,24,teal,'start',700)
  for j,desc in enumerate(['Equal strengths','Measured rows']):
   y=yy+44*j
   count=sum(abs(d['results'][ch]['error'])<=.05 for d in data) if not j else sum(abs(d[4])<=.05 for d in basis if d[2]==ch)
   label(154,y+6,desc,21)
   for k in range(25):
    s.append(f'<rect x="{343+21*k}" y="{y-13}" width="17" height="26" rx="3" fill="{(teal if j else orange)if k<count else "#d0dfe2"}"/>')
   label(884,y+8,f'{count} / 25',22,weight=700)
 label(36,415,'The second calculation uses five separate measurements for each initial state.',21)
svg('mixture','How well can we predict the change in phase?','Number of input pairs within 0.05 radians of the predicted response',mixture)
def detsignal(label,s):
 rows=json.loads(Path('../../round188/pairs/results.json').read_text())
 assert all(x[0]and x[1]for x in rows[0][1])
 from math import sin,cos,pi
 import cmath
 rot=lambda i:cmath.exp(2j*pi*i/5)
 colors=['#006f69','#3263a3','#864c94','#ad441e','#8a671c']
 for q in range(5):
  z=rot(q)+cmath.exp(.181j);c=colors[q]
  s.append(f'<circle cx="245" cy="267" r="{78*abs(z)}" fill="none" stroke="{c}" stroke-opacity=".47" stroke-width="1.8"/>')
  for k in range(5):
   v=z*rot(k);s.append(f'<circle cx="{245+78*v.real}" cy="{267-78*v.imag}" r="6.7" fill="{c}"/>')
  y=142+52*q
  label(500,y,'q = '+str(q),23,c,weight=700)
  s.append(f'<rect x="590" y="{y-17}" width="{124*abs(z)}" height="18" rx="4" fill="{c}"/>')
  label(870,y,f'{abs(z):.3f}',23,c)
 label(495,422,'Radius gives the difference q.',24,teal,weight=700)
svg('circles','Which result survives a change of phase?','Predicted signals for 25 pairs of products. Each dot is one pair, modulo five.',detsignal)
def snap(label,s):
 a=json.loads(Path('../../round186/snapshot/results.json').read_text())[0][2]
 for j in range(5):
  n=sum(row[0]==row[1][j]for row in a)
  x=130+j*182;c=teal if j==2 else '#385870'
  y=344-180*n/625
  s.append(f'<rect x="{x-52}" y="{y}" width="104" height="{344-y}" fill="{c}" rx="5"/>')
  label(x,y-13,n,26,c,'middle',700);label(x,378,j+795,24,c,'middle',700)
 label(500,427,'Observation tick    /    0.025 time units per tick',22,teal,'middle')
svg('snapshot','How precisely must the observation be timed?','Correct product differences from all 625 input combinations at five adjacent ticks',snap)
def moving(label,s):
 for j,(h,vals)in enumerate([('Revised',[.867,2.585,.867]),('Original',[2.966,3.071,2.986])]):
  x=94+444*j
  for k,n in enumerate(vals):
   y=342-55*n;c=[teal,orange,'#36566f'][k]
   s.append(f'<rect x="{x+119*k}" y="{y}" width="89" height="{342-y}" fill="{c}" rx="4"/>')
   label(x+44+119*k,y-12,f'{n:.3f}',21,c,'middle',700)
   label(x+44+119*k,370,['Observed','Energy','Spatial'][k],19,c,'middle')
  label(x+164,418,h+' interaction',24,teal,'middle',700)
svg('opposite','Can energy predict the motion of a probe?','Transverse impulse per unit probe action in 10⁻¹⁰ units. Two waves move apart.',moving)
def images(label,s):
 for j,(L,v,w)in enumerate([(100,.8883,-4.3431),(120,1.0262,-.0401),(150,1.0265,0)]):
  x=746;y=163+j*87
  label(35,y+8,f'Side {L}',25,weight=700)
  s.append(f'<rect x="{x+97*w}" y="{y-15}" width="{-97*w}" height="30" fill="{orange}"/><rect x="{x}" y="{y-15}" width="{97*v}" height="30" fill="{teal}"/>')
  label(200,y+8,f'{v+w:+.3f}',24,orange if v+w<0 else teal,'start',700)
 s.append('<path d="M746 108 V375" stroke="#143945" stroke-width="2"/>')
 label(36,415,'Numbers show the sum.',22);label(343,415,'Periodic return',23,orange,'start',700);label(642,415,'Central contribution',23,teal,'start',700)
svg('images','Can a small periodic box reverse a force?','Calculated velocity changes in 10⁻⁷ units. Source speed 0.60c, detector 30 units behind.',images)
def returngate(label,s):
 for j,(file,txt)in enumerate([('../../round192/scale/results.json','Shape'),('../../round193/event/results.json','Shape and contrast')]):
  trials=json.loads(Path(file).read_text())[-1 if j==0 else 0][1]
  assert len(trials)==25
  y=164+118*j
  label(36,y+9,txt,22,teal,'start',700)
  for k,(want,events,_)in enumerate(trials):
   repeated=len(events)>1
   assert any(t[0]==797 and t[2]==want for t in events)
   x=288+26*k
   s.append(f'<rect x="{x}" y="{y-13}" width="21" height="28" rx="4" fill="{teal}"/>')
   if repeated:s.append(f'<circle cx="{x+10.5}" cy="{y+38}" r="8.5" fill="{orange}"/>')
  label(37,y+42,str(sum(len(t[1])>1 for t in trials))+' repeats',21,orange)
 label(35,390,'Green marks a correct reading at tick 797 in each of 25 runs.',22)
 label(35,423,'Orange marks a later trigger in the same run, including blank readings.',21)
svg('event','Can the detector recognize when to read?','Identical input conditions over 32,001 ticks, with independent strength errors up to 25%.',returngate)
def ranging(t,s):
 for i in range(4):
  x=[110,305,695,890][i];c=[orange,teal,teal,orange][i];d=1 if i<2 else -1
  t(x,142,['−(6+s₂)','−(3+s₁)','3+s₁','6+s₂'][i],23,c,'middle',700)
  s.append(f'<path d="M{x-48} 229 Q{x-24} 229 {x-15} 190 Q{x} 140 {x+15} 190 Q{x+24} 229 {x+48} 229" fill="{c}"/><path d="M{x} 250 h{d*62} l{-d*12} -8 m0 16 l{d*12} -8" fill="none" stroke="{c}" stroke-width="4"/>')
  t(x,295,'cabd'[i],26,c,'middle',700)
 for x in range(460,541,20):s.append(f'<rect x="{x-6}" y="184" width="12" height="62" fill="#123547" rx="4"/>')
 t(500,295,'Sensors',22,'#123547','middle')
 t(35,365,'One fitted shift',23,orange,weight=700);t(300,365,'625 accurate forecasts     •     21 complete recoveries',23)
 t(35,411,'Two fitted shifts',23,teal,weight=700);t(300,411,'625 accurate forecasts     •   625 complete recoveries',23)
svg('ranging','Four pulses approach five sampling positions','Same 625 records, including the two cases reanalyzed with all start times.',ranging)
def hidden(t,s):
 for i in range(2):
  y=159+117*i
  t(36,y+7,['Graph I','Graph II'][i],25,teal if not i else orange,weight=700)
  for j in range(11):
   x=195+55*j
   if j:s.append(f'<path d="M{x-55} {y}h55" stroke="#93aeb4" stroke-width="4"/>')
   s.append(f'<circle cx="{x}" cy="{y}" r="14" fill="{orange if i and j==10 else teal}"/>')
  t(195,y+50,'x',22,teal,'middle');t(745,y+50,['x','x + 10'][i],22,teal if not i else orange,'middle')
  t(806,y+7,['Returns','Displaced'][i],22,weight=700)
 t(35,384,'If the field repeats every ten columns, both endpoints have the same value.',23)
 t(35,422,'A wave that changes sign after ten columns distinguishes them.',23,teal,weight=700)
svg('hidden','Ten steps along the third direction','Dots mark successive positions. Color marks the starting or shifted column.',hidden)
def echoes(t,s):
 for j,(title,early,late) in enumerate([('One pulse, 0.47',48,58),('One pulse, 0.01',54,62),('Two pulses, ±0.47',62,62)]):
  x=315;y=153+86*j
  t(34,y+14,title,24,weight=700)
  for n,c,offset in [(early,orange,0),(late,teal,29)]:
   s.append(f'<rect x="{x}" y="{y+offset-19}" width="{9*n}" height="21" rx="4" fill="{c}"/>')
   t(x+9*n+13,y+offset,n,22,c,weight=700)
 t(315,412,'Through tick 70',22,orange,weight=700);t(610,412,'Through tick 140',22,teal,weight=700)
svg('echoes','Can one site identify the length and the wrap?','Correct identifications out of 62 possible graphs, using a linear prediction.',echoes)
def nine(t,s):
 for j in range(3):
  x=176+322*j
  for i in range(3):
   h=142+77*i
   s.append(f'<circle cx="{x}" cy="{h}" r="25" fill="{teal}"/>')
   t(x,h+8,3*i+j,23,'white','middle',700)
   if i<2:s.append(f'<path d="M{x} {h+26} v22 l-5 -6 m5 6 l5 -6" fill="none" stroke="{teal}" stroke-width="3"/>')
  s.append(f'<path d="M{x+26} 296 c75 0 75 -154 0 -154 l8 -6 m-8 6 l8 6" stroke="{teal}" stroke-width="3" fill="none"/>')
 t(38,374,'Add 1 with carry',23,orange,weight=700);t(380,374,'0 → 1 → 2 → 3',25)
 t(38,419,'Advance the second digit',23,orange,weight=700);t(380,419,'0 → 1 → 2 → 0',25)
svg('nine','Nine states, three observable cycles','Both proposals move down each column. They disagree on an extra operation.',nine)
def scales(t,s):
 for j,v in enumerate([3.312,3.258,3.370,4.192,5.897]):
  y=135+53*j
  t(38,y+7,'s = '+str([1,2,4,16,64][j]),21)
  s.append(f'<rect x="172" y="{y-15}" width="{v*110}" height="29" rx="5" fill="{teal if j<3 else orange}"/>')
  t(189+v*110,y+7,f'{v:.3f}',22,weight=700)
 s.append('<path d="M502 104 V370" stroke="#193649" stroke-width="2" stroke-dasharray="5 5"/>')
 t(38,419,'Each filter weights the same return history over a different time interval.',22)
svg('scales','Dimension depends on the scale of observation','One point impulse on a graph with three spatial axes. The dashed line marks three.',scales)
def single(t,s):
 for i,(name,x,y) in enumerate([('All slots counted',120,176),('Loop order recovered',120,282)]):
  t(x,y-12,name,22,teal,weight=700)
  for j in range(12):
   color=teal if i==0 or j%2==0 else '#d4e1e5'
   s.append(f'<circle cx="{451+40*j}" cy="{y-20}" r="15" fill="{color}"/>')
  t(902,y+24,['12 states','6 visited'][i],21,teal,'end',700)
 t(42,352,'Example with twelve counter states and a step of two around a unit square.',22)
 t(42,400,'The interaction averages all slots. Linear motion stays in one cycle.',22)
svg('single','What one detector can measure','Two opposite strong launches reveal the total. Two weak returns reveal the cycle.',single)
def power(t,s):
 base=Path('../../round233/echoenergy')
 weights=json.loads((base/'robust.json').read_text())
 val=[]
 for u,e in zip((base/'hold.txt').read_text().splitlines()[:48],(base/'henergy.txt').read_text().splitlines()[:48]):
  truth=float(e.split()[0]);pred=math.fsum(a*b for a,b in zip([1]+list(map(float,u.split())),weights))
  val.append((truth,1000*(pred-truth)))
 low=min(a for a,b in val);hi=max(a for a,b in val)
 for j in [-.4,-.2,0,.2,.4]:
  y=242-j*290
  s.append(f'<path d="M126 {y}H940" stroke="{teal if j==0 else "#becfd3"}" stroke-width="2"/>')
  t(103,y+7,f'{j:+.1f}',20,a='end')
 for a,b in val:
  x=147+(a-low)*764/(hi-low)
  s.append(f'<circle cx="{x}" cy="{242-b*290}" r="6.5" fill="{orange}" fill-opacity=".67"/>')
 for j in range(5):t(147+191*j,389,f'{low+(hi-low)*j/4:.3f}',19,a='middle')
 t(520,431,'Free energy from the full spectrum',21,teal,'middle',700)
svg('power','Energy error from a single detector','Estimate minus reference in thousandths of an energy unit. Some of the 48 points overlap.',power)
def contrast(t,s):
 for i,(speed,values) in enumerate([('0.80c',(.99828,.35938)),('0.95c',(.99858,.09736)),('Massless wave',(1.00109,0.))]):
  y=143+i*90
  t(34,y+19,speed,22,weight=700)
  for j,(v,c) in enumerate(zip(values,[teal,orange])):
   yy=y+j*30
   s.append(f'<rect x="245" y="{yy-15}" width="{max(2,v*570)}" height="21" fill="{c}" rx="3"/>')
   t(260+v*570,yy+2,f'{v:.4f}' if v else 'below 0.000001',20,c,weight=700)
 t(245,418,'Original interaction',22,teal,weight=700);t(595,418,'Revised interaction',22,orange,weight=700)
svg('contrast','The two interactions predict different motion','Normalized transverse response in a prescribed weak gradient. One massive branch is shown.',contrast)
def predict(label,s):
 rows=json.loads(Path('../../round251/metric/results.json').read_text())
 for i,k in enumerate(('full','short','split')):
  r=next(x for x in rows if x['law']==k and x['method']=='direct' and x['d']==64 and x['r']==1)
  y=154+i*91
  label(34,y+8,['Original','Revised','Counter split'][i],24,weight=700)
  for j,key in enumerate(('forecast','observed')):
   a=r[key];c=(orange,teal)[j];yy=y-20+j*31
   s.append(f'<rect x="250" y="{yy}" width="{550*a}" height="22" rx="3" fill="{c}"/>')
   label(264+550*a,yy+19,f'{a:.5f}',22,c,weight=700)
 label(34,422,'Predicted from rest and light',23,orange,weight=700)
 label(510,422,'Measured on the moving wave',23,teal,weight=700)
svg('metrichold','Can one geometry predict the moving response?','First massive wave near 0.90c   •   fractional frequency shift relative to the resting shift',predict)
def aging(label,s):
 for i,(name,a,b) in enumerate([('Relativistic preparation',1.00377,100),('Momentum shift',1.13957,7),('Fitted trajectory',None,0)]):
  y=177+i*85
  label(30,y,name,23,weight=700)
  c=teal if i==0 else orange
  for n in range(100):
   x=335+5*n
   s.append(f'<rect x="{x}" y="{y-22}" width="4" height="30" fill="{c if n<b else "#cfdde2"}"/>')
  label(858,y,str(b)+' / 100',23,c,weight=700)
 label(32,416,'The fitted path used the timing data itself. The derivative check detected the change.',21)
svg('agecheck','Does the phase change correctly in space and time?','Number of samples passing both derivative tests on the free packet at nominal speed 0.20c',aging)
def return_times(label,s):
 data=json.loads(Path('../../round271/echo/results.json').read_text())
 for j,(name,k,v) in enumerate([('Prism space','Prism','T / 30'),('Poincaré homology sphere','Poincare','T / 5'),('Projective space','RP3','T'),('Three-sphere','S3','2T')]):
  y=142+j*71
  label(32,y+8,name,21,weight=700)
  t=data[k]['80']['center']
  x=393+458*math.log(t*30)/math.log(60)
  s.append(f'<path d="M385 {y}H865" stroke="#b9cfd4" stroke-width="4"/><circle cx="{x}" cy="{y}" r="11" fill="{teal if j<2 else orange}"/>')
  label(950,y+7,v,23,teal if j<2 else orange,'end',700)
 label(32,425,'Time is shown on a logarithmic scale. The pulse is launched and read at one point.',21)
svg('echoes','The first return distinguishes four closed spaces','The background repeats after the same time T in each space. Dots mark echo centers.',return_times)
def binding_test(label,s):
 r=json.loads(Path('../../round269/binding/results.json').read_text())
 data=[x for x in r if x['n']==512 and x['axis']==[0,0,1] and x['r']==1]
 for i,row in enumerate(data):
  x=208+306*i
  for j,k in enumerate(['instant','tensor']):
   a=row[k]['binding'];c=[orange,teal][j]
   y=344-190*a
   s.append(f'<rect x="{x-99+102*j}" y="{y}" width="94" height="{344-y}" fill="{c}" rx="5"/>')
   label(x-52+102*j,y-11,f'{a:.4f}',22,c,'middle',700)
  label(x,377,f"{row['v0']}c",23,weight=700,a='middle')
 label(85,425,'Instantaneous interaction',22,orange,weight=700)
 label(522,425,'Propagating interaction',22,teal,weight=700)
svg('propagating','What changes when the field carries momentum?','Calculated binding shift / relativistic prediction    •    one massive band    •    target 1',binding_test)
def frame_test(label,s):
 rows=json.loads(Path('../../round268/scatter/full.json').read_text())
 for j,(name,col) in enumerate([('Original stress',0),('Spatial correction',1),('Averaging only',2),('Both changes',3)]):
  y=148+j*70
  label(33,y+7,name,21,weight=700)
  c=teal if j==3 else orange
  a=max(x['errors'][col]for x in rows if x['n']==512)
  x=268+507*(math.log10(a)+5)/6
  s.append(f'<path d="M268 {y}H775" stroke="#cbdadd" stroke-width="4"/><circle cx="{x}" cy="{y}" r="11" fill="{c}"/>')
  label(961,y+8,f'{a:.6f}' if a<.1 else f'{a:.3f}',23,c,'end',700)
 for x,v in [(268,'0.00001'),(437,'0.001'),(606,'0.1'),(775,'10')]:label(x,416,v,20,a='middle')
svg('framecheck','Two changes were needed in the exchange test','Largest error relative to the continuum value across 96 events    •    logarithmic scale',frame_test)
def product(label,s):
 rows=json.loads(Path('../two/example.json').read_text())
 mx=max(rows['0']);mn=min(rows['0'])
 for i,letter in enumerate(['0','3']):
  y=214+i*145
  r=rows[letter];c=[teal,orange][i]
  label(39,y-43,['Reference b = 0','Input b = 3'][i],23,c,'start',700)
  label(39,y-10,['Peak at index 0','Peak at index 2'][i],20)
  for j,x in enumerate(r):
   X=290+145*j;h=20+(x-mn)/(mx-mn)*66
   s.append(f'<rect x="{X-36}" y="{y-h}" width="72" height="{h}" rx="5" fill="{c}" opacity="{1 if x==max(r) else .52}"/>')
   label(X,y+25,str(j),20,a='middle')
 label(36,428,'The peak moves back three positions around the five-step cycle. Both traces use a = 2.',21)
svg('product','One detector, five choices of launch phase','Mean field at tick 32    •    same vertical scale in both rows, starting at 0.0033152',product)
def coupled(label,s):
 data=json.loads(Path('../../round283/backreaction/results.json').read_text())
 for i,g in enumerate((.004,.002,.001,.0005)):
  A=[t for x in data if x['g']==g for t in x['edges']]
  v=max(t['C']for t in A)
  y=140+i*69
  label(48,y+6,str(g),23,weight=700)
  width=(math.log10(v)+12)*145
  s.append(f'<rect x="188" y="{y-16}" width="{width}" height="29" rx="5" fill="{orange}"/>')
  label(766,y+7,f'{v:.2e}',24,teal,weight=700)
 label(38,427,'Each halving of the coupling reduces the error by a factor close to eight.',22)
svg('coupled','The field fails a consistency check','Coupling strength and largest tensor constraint error over 32 updates    •    logarithmic bars',coupled)
