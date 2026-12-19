from kit import *
import csv,json
from random import Random
base=folder.parents[2]
data=json.loads((folder.parent/'clocks/posters.json').read_text())
def face(x,y,r,angle,col):
 glow(x,y,r*1.5,col,.24)
 circle(x,y,r,'#0e2038',col,5)
 for j in range(60):
  a=j*math.pi/30
  v,u=math.sin(a),-math.cos(a)
  L=.8 if j%5==0 else .9
  line(x+.96*r*v,y+.96*r*u,x+L*r*v,y+L*r*u,col if j%5==0 else D,4)
 arrow(x,y,x+.73*r*math.sin(angle),y-.73*r*math.cos(angle),col,7,20)
 orb(x,y,12,col)
def tracking():
 start('Where should we read a wave clock?')
 txt(480,179,'The wave moves and changes shape.',37,M)
 for x,col,title,off in [(250,A,'Raw center',72),(710,C,'Smoothed center',4)]:
  txt(x,266,title,39,col)
  for j in range(5):
   path([(x+u,444-math.exp(-((u-12*j+24)/82)**2)*(90+14*j)-15*math.sin(u*.08+j)) for u in range(-184,185,3)],shade(D,col,.2*j),5)
  line(x-186,462,x+186,462,D)
  line(x+off,305,x+off,481,col,5)
  circle(x+off,386,13,col)
 txt(480,536,'Timing error for the same three waves',38)
 for j,(z,name) in enumerate(zip(list(data.values())[0],['Weak','Mixed','Pure'])):
  y=607+67*j
  txt(230,y,f'{z[3]:.3f}%',43,A)
  txt(730,y,f'{z[4]:.3f}%',43,C)
  txt(480,y,name,34,M)
 end('Following the recent motion reduced\nthe error for every clock.')
 save('comparison')
def forecast():
 start('Could we predict the clock error?')
 txt(480,180,'Four pulse durations, from 80 to 160',36,M,maxw=885)
 txt(480,267,'Extra time in millionths of a unit',38)
 for x,col,s in [(300,A,'Prediction'),(682,C,'Measured')]:
  txt(x,344,s,39,col)
 for j,(w,p,m,err) in enumerate(list(data.values())[1]):
  y=412+j*99
  txt(72,y,int(w),34,M)
  x=162
  for l,v,col in [(-1,p,A),(1,m,C)]:
   rect(x,y+17*l-11,x+v*9.3,y+17*l+11,col,r=7)
   txt(x+v*9.3+15,y+18*l,f'{v:.2f}',32,col,anchor='lm')
 end('The predicted and measured gains\ndiffered by about one millionth.')
 save('forecast')
def persistence():
 start('Can a spreading wave keep time?')
 rng=Random(449)
 rows=list(csv.DictReader((base/'round1092/persistence/pairs.csv').open()))
 txt(480,181,'Two simulations. The same accuracy test.',37,M)
 for x,c,case,name in [(245,C,'C','Spreading'),(715,A,'D','Concentrated')]:
  q,=[r for r in rows if r['case']==case and abs(float(r['loc_min'])-(.06961 if case=='C' else .96119))<.000005 and r['h']=='1.25' and r['dt']=='0.05']
  txt(x,263,name,42,c)
  y=470;v=float(q['loc_min'])
  glow(x,y,200,c,.17+.7*v)
  for i in range(225):
   a=rng.random()*math.tau;rad=98*rng.random()**.58 if i<round(v*225) else 111+rng.random()*94
   circle(x+math.cos(a)*rad,y+math.sin(a)*rad,rng.uniform(2,6),shade(D,c,rng.random()))
  circle(x,y,107,None,W,3)
  rect(x-158,646,x+158,700,BG,r=11)
  txt(x,671,f'{v:.0%} kept inside',36,W)
  txt(x,745,f"{float(q['ppm']):.0f} ppm error",43,c)
 end('The target was under 500 parts per million.\nOnly the spreading wave passed.')
 save('persistence')
def shared():
 start('Same route. How much time gained?')
 txt(480,184,'Both clocks start at zero.',40,M)
 for j,(n,col,label) in enumerate([(85.5,A,'Faster rhythm'),(.6,C,'Slower rhythm')]):
  x=243+474*j
  txt(x,269,label,41,col)
  face(x,489,168,math.tau*n/100,col)
  txt(x,727,f'+{n:.1f}',71,col)
 txt(480,610,'',34)
 end('After 5,351 units of travel time, one clock\nhad gained almost 85 more than the other.')
 save('shared')
def prep():
 start('How do you start a moving clock?')
 txt(480,187,'A spreading wave changes shape as it ticks.',37,M)
 rows=list(csv.DictReader((base/'round1203/tilt/pairs.csv').open()))
 for k in range(2):
  x=244+472*k;col=[A,C][k]
  txt(x,265,['One snapshot','Five moments'][k],40,col)
  for j in range(5):
   y=387+j*58 if k else 536
   pts=[]
   for i in range(-185,186,2):
    a=j if k else 2
    pts.append((x+i,y-(66-6*a)*math.exp(-(i/(62+13*a))**2)))
   if k or j==0:path(pts,shade(D,col,.72),5)
   i=-148+j*74
   p=min(pts,key=lambda q:abs(q[0]-x-i))
   if k and j:line(prev[0],prev[1],*p,col,3)
   orb(*p,10,col);prev=p
  gap,=[abs(float(r['peak'])) for r in rows if (r['mode'],r['edge'],r['div'],r['quality'],float(r['h']))==(str(2-k),'1','8','2',1/32)]
  txt(x,712,(f'{gap:,.0f}' if k==0 else f'{gap:.2f}')+' ppm',52,col)
 end('Peak clock disagreement fell below one\npart per million with the full history.')
 save('preparation')
def driven():
 rows=[r for r in csv.DictReader((base/'round1211/together/traces.csv').open()) if r['h']=='0.0625' and r['kind']=='1' and 128<=float(r['t'])<=208]
 animate('driven',lambda t:run_clock(rows[round(t*(len(rows)-1))]),81,95,3300)
def run_clock(a):
 start('Two clocks get the same push')
 lab=float(a['t'])-128
 txt(480,182,f'Laboratory time   {lab:.0f}',48,M)
 v=[float(a[k]) for k in ('proper','first','second')]
 for i,(label,col) in enumerate([('Path prediction',W),('Clock 1',C),('Clock 2',A)]):
  y=327+i*163
  face(134,y,68,math.tau*v[i]/20,col)
  txt(245,y,label,41,col,anchor='lm')
  txt(895,y,f'{v[i]:.4f}',63,col,anchor='rm')
 if lab<80:end('Watch both clocks fall behind the lab.\nOne turn equals 20 time units.')
 else:end('Both slow down. Their readings differ\nby just 0.0013 time units.')

def evidence():
 start('What did the experiments show?')
 for i,(title,sub,col) in enumerate([('Recovering arithmetic','Hidden connections revealed by waves',C),('Clock agreement','Two rhythms kept nearly the same time',A),('Persistent matter','A core survived but kept losing energy',V)]):
  y=264+194*i
  if i==0:
   pts=[(133+69*math.cos(j*math.tau/5),y+69*math.sin(j*math.tau/5)) for j in range(5)]
   for j,p in enumerate(pts):line(*p,*pts[(j+2)%5],col,4);orb(*p,14,col)
  if i==1:face(133,y,68,1,col)
  if i==2:
   glow(133,y,120,col,.8);orb(133,y,36,col)
   for j in range(70):
    a=j*2.4;circle(133+math.cos(a)*(42+j*.6),y+math.sin(a)*(42+j*.6),3,shade(col,D,j/75))
  txt(246,y-34,title,45,col,anchor='lm')
  txt(246,y+32,sub,35,W,False,'lm',670)
 end('Could one set of rules produce all three\nand a common speed limit?')
 save('evidence')
if __name__=='__main__':
 tracking();forecast();persistence();shared();prep();driven();evidence()
