from canvas import *
def order():
 def draw(t):
  start(1,'Arithmetic','Two routes to the same point','Moving up adds the current horizontal position to the counter.')
  for i,(cx,c) in enumerate([(390,C),(1050,A)]):
   label(cx,214,['Right, then up','Up, then right'][i],c,40,'mm')
   a=(cx-116,538);b=(cx+116,294);p=(b[0],a[1]) if not i else (a[0],b[1])
   for x in [a[0],b[0]]:
    for y in [a[1],b[1]]:circle(x,y,12,D)
   for j,(u,v) in enumerate([(a,p),(p,b)]):
    arrow(*u,*v,D,5,20);q=g.ease(2*t-j)
    if q>0:
     pos=tuple(np.array(u)+q*(np.array(v)-u));line(*u,*pos,c,9)
     if q<1 or j==1:orb(*pos,22,c)
   if t==0:orb(*a,22,c)
   label(cx,633,'Counter    '+str(int(i==0 and t>=.99)),W,44,'mm')
  line(720,204,720,660,D,2)
 animate('order',draw,39)
def product():
 def draw(t):
  start(2,'Arithmetic','Where does multiplication enter?','The counter has five positions. Six steps around it leave the pointer at one.')
  pts=[(145,578),(302,578),(459,578),(616,578),(616,416),(616,254)]
  for x in [145,302,459,616]:
   for y in [254,416,578]:circle(x,y,9,D)
  for k in range(5):
   a,b=pts[k:k+2];q=g.ease(t*5-k)
   if q:line(*a,*(np.array(a)+q*(np.array(b)-a)),C if k<3 else A,8)
  x,y=np.array(pts).T
  orb(np.interp(t*5,range(6),x),np.interp(t*5,range(6),y),22,W)
  for i in (1,2):label(662,659-162*i,'+3',A if 5*t>=i+3 else M,36)
  label(386,661,'3 right    ×    2 up',C,36,'mm')
  cx,cy=1070,411
  circle(cx,cy,153,None,D,4)
  def tip(z,r):return cx+sin(z*tau/5)*r,cy-cos(z*tau/5)*r
  count=3*(g.ease(t*5-3)+g.ease(t*5-4))
  for j in range(5):
   label(*tip(j,202),str(j),A if abs(count-round(count))<.1 and j==round(count)%5 else W,36,'mm')
   circle(*tip(j,153),9,M)
  arrow(cx,cy,*tip(count,143),A,8,26);orb(cx,cy,17,A)
  label(cx,665,'Counter    '+str(round(count)%5),A,36,'mm')
 animate('product',draw,56)
def race():
 import speeds
 speeds.setup_race()
 def draw(t):
  start(8,'Signal speed','What if the links have different strengths?','Each dot follows a pulse peak. The numbers are speeds measured over the full run.')
  for k,(title,col) in enumerate(zip(['Weak links','Strong links','Mixture A','Mixture B'],[V,A,C,W])):
   y=286+122*k
   label(62,y-32,title,col,32);label(260,y-32,f'{speeds.speed[k]:.5f}',col,31)
   x=436+909*(speeds.xpos-191)/719
   p=speeds.curves[k,round(t*96)]
   for j,a in enumerate(speeds.tracks[k]):line(436+j*14.2,y,449+j*14.2,y,shade(BG,M,.18+.5*np.sqrt(a)),10)
   path(list(zip(x,y-78*p)),col,5)
   orb(x[p.argmax()],y-78*p.max(),11,col)
 animate('race',draw,49)
def fronts():
 import speeds
 data=speeds.tensors()
 th=np.linspace(0,tau,241)
 def draw(t):
  start(9,'Direction','Can the arrangement of links stretch a circle?','Both fronts travel for the same time. The dotted circle gives a common reference.')
  for i,(s,Q) in enumerate(data):
   x,y=380+680*i,435;c=[C,A][i]
   label(x,208,['Independent lines','Shared diagonals'][i],c,36,'mm')
   for r in range(46,186,46):circle(x,y,r,None,D,2)
   for a in np.arange(0,pi,pi/4):line(x-195*cos(a),y-195*sin(a),x+195*cos(a),y+195*sin(a),D,2)
   for a in np.arange(0,tau,.1):circle(x+184*cos(a),y+184*sin(a),2.8,M)
   for j in range(3,-1,-1):
    if t>j*.175:
     u=np.array([[x],[y]])+217*(t-.175*j)*np.diag([1,-1])@Q@np.diag(s)@np.array([np.cos(th),np.sin(th)])
     path(list(map(tuple,u.T)),shade(c,BG,.2*j),7 if not j else 3)
   orb(x,y,10,c)
   label(x,678,['Equal speeds','30.65% speed gap'][i],W,34,'mm')
 animate('fronts',draw,40)
def formation():
 import matter
 def draw(t):
  i=round(t*80)
  start(12,'Matter','Can a wave hold itself together?',f'Time   {50*i:,}     /     4,000        •        Each circle marks radius 50. Brightness shows energy density.')
  for j,((energy,rho),col) in enumerate(zip(matter.clouds,[C,A])):
   x=380+680*j
   label(x,211,['Interacting waves','Free waves'][j],col,37,'mm')
   matter.cloud(x,445,rho[i],col)
   label(x,670,f'Energy inside    {energy[i]:.2f}',W,34,'mm')
 animate('formation',draw,41,145)
def dilation():
 from timeplots import cycles,stop,time,dial
 def draw(t):
  start(15,'Clocks','Two clocks, one laboratory interval','We prepared the moving clock with a relativistic transformation at 75% of the limiting speed.')
  for k,c in enumerate([C,A]):
   x=387+666*k
   label(x,219,['At rest','In motion'][k],c,38,'mm')
   n=np.interp(t*stop,time,cycles[k])
   dial(x,440,164,c,n);label(x,661,f'{n:.2f} cycles',W,40,'mm')
 animate('dilation',draw,61,95)
def gravity():
 v=np.loadtxt(VIS/'gravity/centers.csv',delimiter=',',skiprows=1)
 def draw(t):
  j=round(760*t)
  start(21,'Gravity','Two concentrations of waves draw closer','The motion above is enlarged 30 times. The graph shows the measured separation.')
  for i,c in enumerate([C,A]):
   a=254+932*i;x=a+v[j,i+1]*932*30/200
   circle(a,295,70,None,D,3);glow(x,295,128,c,.32)
   for r in [46,63,80]:circle(x,295,r,None,shade(c,BG,r/100),3)
   orb(x,295,35,c)
  label(720,276,'Separation',M,32,'mm');label(720,332,f'{v[j,3]:.3f}',W,50,'mm')
  X=lambda z:165+z*1120/760;Y=lambda z:424+(200-z)*47
  for a in [200,198,196]:
   line(165,Y(a),1285,Y(a),D,2);label(135,Y(a),a,M,31,'rm')
  if j:path(list(zip(X(v[:j+1,0]),Y(v[:j+1,3]))),C,6)
  circle(X(j),Y(v[j,3]),10,W)
  for x,z in [(165,'0'),(725,'Simulation time'),(1285,'760')]:label(x,670,z,M,31,'mm')
 animate('gravity',draw,49)
def light():
 def draw(t):
  start(23,'Gravity','Would a passing signal bend?','The curved path illustrates weak gravitational bending, exaggerated for visibility.')
  glow(620,498,220,A,.3);orb(620,498,84,A)
  for r in [110,140,178]:circle(620,498,r,None,shade(A,BG,.8),2)
  x=np.linspace(90,1340,320);u=x-620
  y=270+.14*(np.hypot(u,228)+u)
  for a,c in [(np.full_like(x,y[0]),C),(y,V)]:
   k=1+int(t*(len(x)-1))
   if k>1:path(list(zip(x[:k],a[:k])),c,6)
   orb(x[k-1],a[k-1],13,c)
  label(1340,223,'Scalar model',C,37,'rm');label(1340,544,'General relativity',V,37,'rm')
  label(620,640,'Mass',W,32,'mm')
 animate('light',draw,42)
if __name__=='__main__':run([order,product,race,fronts,formation,dilation,gravity,light])
