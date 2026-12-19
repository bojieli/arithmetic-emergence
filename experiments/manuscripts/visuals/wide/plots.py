from canvas import *
def network():
 start(3,'Local rules','What does one number interact with?','Each location holds 125 real values. The diagram shows a few connections from one of them.')
 for j,cx in enumerate([374,1066]):
  label(cx,214,['Here','One step away'][j],W,36,'mm')
  for k in range(5):
   for i in range(5):
    for l in range(5):
     x=cx+(i-2)*71+(k-2)*29;y=466+(l-2)*71-(k-2)*20
     circle(x,y,6,shade(D,M,.15*k))
 line(374,466,1066,466,A,5)
 label(720,425,'Same label',A,33,'mm')
 for a,b,s in [(0,-130,'Y'),(0,130,'Y−'),(140,0,'X'),(-140,0,'X−')]:
  u,v=374+a,466+b
  line(374,466,u,v,C,6);circle(u,v,34,BG,C,3);label(u,v,s,C,27,'mm')
 for x,c in [(374,W),(1066,A)]:orb(x,466,26,c)
 save('network')
def detector():
 start(4,'Hidden arithmetic','Same frequencies, different fingerprints','Each dot is one detector. Flat stretches are detectors with identical readings.')
 data=read(VIS/'algebra/detectors.csv')
 for j,(k,c,title) in enumerate([('heisenberg',C,'Original group'),('carry',A,'Alternative group')]):
  y=np.sort([float(r[k]) for r in data])
  u=len(np.unique(y.round(9)));assert u==[18,39][j]
  left=141+685*j
  X,Y=axes((1,125),(-1,1),[1,63,125],[-1,0,1],title,(left,290,left+500,601))
  label(left,241,f'{u} distinct values',c,38)
  for x,v in zip(X(np.arange(1,126)),Y(y)):circle(x,v,5,c)
 label(722,684,'Detector rank by signed response',M,29,'mm')
 save('detector')
def resolution():
 start(5,'Spatial resolution','What changes when the grid gets finer?','Same physical length and initial packet. Each step doubles the cell count.')
 vals=sorted((int(r['n']),float(r['peak'])*1e6) for r in read(ROOT/'round1177/full/results.csv') if (r['phase'],r['ratio'],r['uniform'],r['j'])==('0','2','0','-6'))
 assert len(vals)==7
 x,y=np.array(vals).T
 X,Y=axes((1000,64000),(1,1200),[(a,f'{int(a/1000)}k') for a in x],[1,10,100,1000],'Peak fractional charge change  /  parts per million',(175,258,1270,600),True,True)
 trace(X,Y,x,y)
 for i,(u,v) in enumerate(vals):
  label(X(u)+(-20 if i==6 else 17),Y(v)-33,f'{v:.2f}' if v<10 else f'{v:.1f}',C,30,'rm' if i==6 else 'lm')
 label(720,684,'Spatial cells',M,29,'mm')
 save('resolution')
def scaling():
 data={}
 for row in (ROOT/'round1160/cycles/data.log').read_text().splitlines():
  n,w,b,d,dt,z,_=row.split()
  if float(w)==0 and b=='0' and float(dt)==.05:data[int(n),int(d)]=float(z)
 ns=(5,7,9,11)
 colors=(C,A,V,R)
 measured=[f'{data[n,16]/data[n,32]:.3f}×' for n in ns]
 assert measured==['8.005×','31.970×','127.945×','512.969×'],measured
 def draw(t):
  start(6,'Halving the wave amplitude','How much smaller did the drift get?','Each step right halves the amplitude. The factors compare the final two points.')
  X,Y=axes((0,5),(1e-27,1e-5),list(enumerate(['1','½','¼','1/8','1/16','1/32'])),[(10.**-i,'') for i in range(5,26,5)],'Peak fractional charge change',(150,248,702,592),ly=True,sz=29)
  for m in range(5,26,5):
   label(77,Y(10.**-m),'10',M,34,'rm')
   label(78,Y(10.**-m)-13,'−'+str(m),M,23)
  label(426,687,'Relative wave amplitude',M,29,'mm')
  for x,s in zip([826,1026,1260],['Dials','Predicted','Measured']):label(x,240,s,M,34,'mm')
  for i,(n,c) in enumerate(zip(ns,colors)):
   z=[data[n,2**j] for j in range(6)]
   u=min(5,max(0,(t*4-i)*5))
   if u>0:
    j=int(u)
    xs=list(range(j+1))
    path([(X(q),Y(z[q])) for q in xs]+[(X(u),Y(10**np.interp(u,np.arange(6),np.log10(z))))],c,6)
    for q in xs:circle(X(q),Y(z[q]),10,BG,c,5)
   y=326+94*i
   line(764,y-47,1378,y-47,D,2)
   for x,s in zip([826,1026,1260],[str(n),f'{2**(n-2)}×',measured[i] if u==5 else '?']):label(x,y,s,c,42,'mm')
 animate('scaling',draw,65,105)
def sampling():
 start(7,'Discrete symmetry','Five samples can hide five oscillations','The curve completes a full turn between adjacent detectors. All five readings are identical.')
 th=np.linspace(0,tau,501)
 for r in [108,153,198]:circle(340,437,r,None,D,2)
 r=153+45*np.cos(5*th)
 path(list(zip(340+r*np.sin(th),437-r*np.cos(th))),C,5)
 u=np.arange(5)*tau/5
 for a in u:orb(340+198*sin(a),437-198*cos(a),13,A)
 arrow(579,435,688,435,M,5,17)
 label(341,675,'Internal cycle',C,33,'mm')
 label(1042,675,'The same cycle unrolled',C,33,'mm')
 line(740,437,1340,437,D,2);dashed(740,299,1340,299,A)
 path(list(zip(740+600*th/tau,437-138*np.cos(5*th))),C,5)
 for i in range(5):orb(740+120*i,299,13,A)
 circle(1340,299,12,BG,A,3);label(1040,236,'Detector readings',A,32,'mm')
 save('sampling')
def exchange():
 start(10,'Common speed','How close do 125 waves come to agreeing?','Doubling the exchange rate roughly quarters the largest gap in this long-wave test.')
 rows=read(ROOT/'round1178/exchange/dispersion.csv')
 p=sorted((int(r['r']),float(r['maxGap'])*1e6) for r in rows if (r['n'],r['varying'],r['kind'])==('8','0','exchange'))
 assert len(p)==4
 X,Y=axes((8,64),(2,512),[8,16,32,64],[2,8,32,128,512],'Largest speed coefficient gap  /  parts per million',(157,245,1255,596),True,True)
 trace(X,Y,*np.array(p).T,C)
 for i,(x,y) in enumerate(p):label(X(x)+22,Y(y)-26,f'{y:.2f}',C,35)
 label(710,680,'Exchange rate',M,30,'mm');save('exchange')
def snapshots():
 from timeplots import wave
 start(11,'Time','Which snapshot belongs in the middle?','One component is shown. The force test uses all the nearby values and also works in reverse.')
 for k,c in enumerate([C,A,V]):
  x=272+448*k
  rect(x-201,231,x+201,630,shade(BG,c,.05),D,2,22)
  label(x,295,'ABC'[k],c,53,'mm')
  u=wave[k,np.arange(-4,11)];xx=np.linspace(x-165,x+165,15)
  yy=554-182*u/wave.max()
  line(xx[0],554,xx[-1],554,D,3)
  path(list(zip(xx,yy)),c,5)
  for a,b in zip(xx,yy):circle(a,b,7,W)
  orb(xx[u.argmax()],yy.min(),13,c)
 save('snapshots')
from discovery import survival
def entropy():
 import matter
 start(14,'Entropy','Energy gathers in space as internal motion spreads','Same run, two measurements. Brighter cells show more energy within each panel.')
 sites,shares=matter.entropy_data()[0]
 for k,(a,col,title) in enumerate([(sites,C,'Energy at 128 positions'),(shares,A,'Kinetic share in three patterns')]):
  l=169+624*k
  label(l,216,title,col,32)
  for i,row in enumerate(a):
   for j,v in enumerate(row):
    frac=(v/sites.max())**.65 if not k else v
    x=l+509*j/len(row);y=265+340*i/81
    rect(x,y,x+509/len(row)+.5,y+4.7,shade('#101e36',col,frac),r=0)
  if k:
   for i in [1,2]:line(l+509*i/3,265,l+509*i/3,605,BG,4)
   for j,v in enumerate(shares[-1]):label(l+509*(j+.5)/3,650,f'{100*v:.0f}%',A,35,'mm')
  else:
   for v in [0,200,400]:label(145,265+340*v/400,v,M,29,'rm')
   label(l+255,650,'Position',M,31,'mm');label(145,216,'Time',M,29,'rm')
 save('entropy')
def driven():
 start(16,'Moving clocks','How far did each clock drift from its path?','After 80 laboratory units, the two readings differ by just 0.0013 time units.')
 data=[r for r in read(ROOT/'round1211/together/traces.csv') if r['h']=='0.0625' and r['kind']=='1' and 128<=float(r['t'])<=208]
 X,Y=axes((0,80),(-7,1),[0,20,40,60,80],[0,-2,-4,-6],'Reading minus path prediction  /  thousandths',(139,251,1327,608))
 for k,c in enumerate([C,A]):
  legend(901+232*k,195,c,f'Clock {k+1}')
  x,y=np.array([(float(r['t'])-128,1000*(float(r[['first','second'][k]])-float(r['proper']))) for r in data]).T
  trace(X,Y,x,y,c,False,4);circle(X(x[-1]),Y(y[-1]),10,c)
 label(729,683,'Laboratory time since release',M,30,'mm')
 save('driven')
def retention():
 start(17,'Binding','What keeps the clock together?','Energy inside radius 24 as a fraction of the initial internal energy across all space.')
 X,Y=axes((0,768),(0,1),[0,192,384,576,768],[(t/100,str(t)+'%') for t in range(0,101,25)],'Internal energy nearby',(160,247,1120,605))
 for k,c in zip(['gauss','freegauss'],[C,A]):
  d=np.genfromtxt(ROOT/f'round1242/binding/{k}_0.5_4_768.csv',delimiter=',',names=True)
  y=d['inner']/d['non'][0];trace(X,Y,d['t'],y,c,False,5)
  circle(X(768),Y(y[-1]),9,c)
  label(1155,Y(y[-1])-23,('Free' if k=='freegauss' else 'Interacting'),c,32)
  label(1155,Y(y[-1])+24,f'{100*y[-1]:.1f}%',W,38)
 label(639,682,'Simulation time',M,30,'mm');save('retention')
def drift():
 start(18,'Prediction','Could we predict the drift after a stronger wave?','Clock error in time units. Each point averages 24 time units. The forecast uses the same averaging.')
 legend(810,198,C,'Forecast');circle(1112,198,10,A);label(1136,198,'Measured',A,30)
 for i,(name,title) in enumerate([('opposed','Opposite pulses'),('wide','One long pulse')]):
  t,y,_,z=np.loadtxt(ROOT/f'round1266/quadratic/{name}.csv',delimiter=',',skiprows=1).T
  t,y,z=[v[:3744].reshape(-1,48).mean(1) for v in (t,y,z)]
  x=157+1150*(t-1200)/1872;base=408+68*i
  label(155,[198,647][i],title,W,32)
  for v in [0,(-1)**i*.1]:
   a=base-v*1390
   line(157,a,1307,a,D,2);label(131,a,f'{v:+.1f}' if v else '0',M,28,'rm')
  path(list(zip(x,base-z*1390)),C,6)
  for u,v in zip(x[::2],y[::2]):circle(u,base-v*1390,6,A)
 for x,v in [(157,'1,200'),(732,'Time'),(1307,'3,072')]:label(x,442,v,M,26,'mm')
 save('drift')
if __name__=='__main__':run([network,detector,resolution,scaling,sampling,exchange,snapshots,survival,entropy,driven,retention,drift])
