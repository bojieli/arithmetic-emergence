"""Article reveals based on archived results. Fractional keys insert panels in the original sequence."""
from canvas import *

def controls():
 start(5.5,'Two experiments','Who gets to change the grid?','The two tests used different tracks. Only the transmitter was available from inside.')
 for i,(x,c) in enumerate([(379,C),(1061,A)]):
  rect(x-312,205,x+312,663,shade(BG,c,.045),D,2,23)
  label(x,261,['Outside the simulation','Inside the simulation'][i],c,39,'mm')
  for k,y in enumerate([374,524]):
   n=12 if i or not k else 24
   amp=56 if not i or not k else 18
   line(x-264,y,x+264,y,D,2)
   for j in range(n+1):
    u=x-264+528*j/n
    v=y-amp*sin(tau*j/n)
    line(u,y,u,v,shade(BG,c,.45),3)
    circle(u,y,4,M)
    circle(u,v,7,c)
   path([(x-264+528*t,y-amp*sin(tau*t)) for t in np.linspace(0,1,150)],c,3)
  label(x,618,['Same wave, finer grid','Same grid, weaker wave'][i],W,35,'mm')
 save('controls')

def survival():
 import matter
 a,b=[np.loadtxt(ROOT/p/'gaussian_1e-05_.05.txt') for p in ('round654/formation','round661/gaussian')]
 ref=np.median(a[60:81,6])
 y=b[1:,6].reshape(-1,20).mean(1)*100/ref;x=b[20::20,0]/1e6
 marks=np.array(matter.survival_data())*100
 def draw(t):
  end=10+90*g.ease(min(1,max(0,(t-.46)/.51)))
  lim=10+90*g.ease(min(1,max(0,(t-.27)/.19)))
  if t<.27:end=max(.3,10*min(1,t/.12))
  start(13,'Persistence','Would you call this stable?' if t<.27 else 'What if we watch ten times longer?', 'Energy inside radius 100 relative to the early core. Each point averages the preceding 100,000 time units.')
  xs=[0,2,4,6,8,10] if lim==10 else [v for v in [0,20,40,60,80,100] if v<=lim]
  X,Y=axes((0,lim),(74,103),xs,[(v,str(v)+'%') for v in (75,80,85,90,95,100)],'Share of early energy retained',(165,252,1314,600))
  mask=x<=end
  trace(X,Y,x[mask],y[mask],C,False,5)
  for xx,yy in zip([10,100],marks):
   if end<xx:continue
   dashed(X(xx),Y(yy),X(xx),600,M,2);circle(X(xx),Y(yy),11,A)
   left=X(xx)>760
   label(X(xx)+(-24 if left else 24),Y(yy)+(48 if xx==100 else -28),f'{yy:.1f}% at {xx} million',A,32,'rm' if left else 'lm')
  label(739,682,'Time in millions of units',M,30,'mm')
 animate('survival',draw,75,135)

def symmetry():
 vals={}
 for l in (ROOT/'round1818/duration/late.txt').read_text().splitlines():
  tag,end=l.split()[:2]
  if end=='2300':vals[tag]=max(map(float,l.split('[')[1].strip(']').split()))
 def draw(t):
  start(19,'Clock agreement','Can both sets of clocks pass on a finer grid?','Worst rate disagreement after the pulse, in parts per million. We kept the time step fixed.')
  for k,(x,c) in enumerate([(375,C),(1065,R)]):
   label(x,224,['Shared symmetry','Changed inertia'][k],c,41,'mm')
   for j,h in enumerate([.125,.0625]):
    y=346+192*j
    v=vals[f'{h}_0.03125_72{1-k}']
    label(x-282,y-37,['First grid','Finer grid'][j],M,33)
    n=10 if not j else 20
    line(x-280,y+26,x-10,y+26,D,3)
    for i in range(n+1):
     if j and i%2 and t<.28+.32*i/n:continue
     circle(x-280+i*270/n,y+26,5 if j else 7,c)
    show=not j or t>.63+.16*k
    label(x+159,y-29,f'{v:,.0f}' if show else '?',W,52,'mm')
    if show:label(x+159,y+29,'Pass' if v<=500 else 'Fail',C if v<=500 else R,33,'mm')
   line(x-290,438,x+290,438,D,2)
  line(720,205,720,600,D,2)
  label(720,665,'To pass, all four rhythms must agree within 500 parts per million.',W,33,'mm')
 animate('symmetry',draw,44,155)

def window():
 rows=read(ROOT/'round1094/observer/controls.csv')
 def scores(step,primary):
  r=[v for v in rows if v['law']=='native' and (8<=int(v['id'])<40)==primary and float(v['noise'])==1e-7 and int(v['step'])==step and v['channels']=='125' and v['train']=='256']
  def passed(v):return float(v['order'])>=.95 and float(v['graph'])>=.95 and int(v['classok'])
  return len(r),sum(float(v['order'])==1 for v in r),sum(passed(v) for v in r)
 assert scores(1,True)==(32,32,32) and scores(4,True)==(32,32,0)
 assert all(scores(s,False)==(16,16,16) for s in [1,4])
 def draw(t):
  start(24.5,'Observation','What can enter between two snapshots?','Schematic of the central site’s possible inputs. The observer measures only the three highlighted sites.')
  for k,(x,c,n) in enumerate([(379,C,1),(1061,A,4)]):
   label(x,220,['One step apart','Four steps apart'][k],c,41,'mm')
   rect(x-89,269,x+89,538,shade(BG,c,.1),c,2,12)
   for j in range(-4,5):
    u=x+j*60
    circle(u,306,10,c if abs(j)<=1 else M)
    if abs(j)<=n:
     f=min(1,t*1.6)
     line(u,306,u-j*60*f,306+201*f,c if abs(j)<=1 else R,4)
   circle(x,507,12,W)
   label(x,580,['All inputs in view','Outside sites can contribute'][k],W,34,'mm')
   if t>.66: label(x,653,f'{scores(n,True)[2]} of 32 passed',c,40,'mm')
 animate('window',draw,45,132)
if __name__=='__main__':run([controls,survival,symmetry,window])
