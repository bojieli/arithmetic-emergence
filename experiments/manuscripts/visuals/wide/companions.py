"""Bilingual companion illustrations. Run with no arguments or selected basenames."""
from canvas import *
import duration as d
def say(x,y,en,cn,col=W,size=34,anchor='mm',width=1300):
 while (d.face(size).getlength(cn) if d.zh else g.font(size).getlength(en))>width*2:size-=1
 d.say(x,y,en,cn,col,size,anchor)
def page(num,topic,title,note):
 g.S=2;g.im=Image.new('RGB',(2880,1620),BG);g.d=ImageDraw.Draw(g.im)
 line(62,50,112,50,C,6);say(132,50,*topic,C,27,'lm',1040)
 label(1378,50,num+'   /   27',M,26,'rm')
 say(60,125,*title,W,50,'lm');line(62,720,1378,720,D,2);say(62,765,*note,M,31,'lm')
def card(x,y,t,col=W,w=96):
 rect(x-w/2,y-40,x+w/2,y+40,shade(BG,col,.1),col,3,13);label(x,y,t,col,38,'mm')
def recover(j):
 page('04b',('Detectors   /   Worked example','探测器   /   算例'),('How do we recover five missing readings?','少了五个读数，怎么补回来？'),
 ('The source is excluded. The remaining values come in pairs.','先去掉激发源的读数。剩下的读数都成对出现。'))
 say(75,248,'Readings','读数',M,32,'lm',250)
 for i,v in enumerate(['1','1','2','2' if j else '?','4' if j>=4 else '?','4' if j>=4 else '?','6' if j>=4 else '?','6' if j>=4 else '?']):
  card(357+120*i+34*(i//2),245,v,M if i<3 else D if v=='?' else C)
 say(720,350,*[('One 2 is missing its partner.','有一个 2 落了单。'),('Fill in the other 2. Two pairs are still missing.','补上另一个 2，还缺两对。'),('Count each missing pair once. What could the two numbers be?','每对只取一个数。这两个数各是多少？'),('Both pairs add up to 10. Only one has a sum of squares of 52.','两组数的和都是 10，只有一组的平方和是 52。'),('The missing readings are 2, 4, 4, 6 and 6.','五个缺失的读数分别是 2、4、4、6、6。')][j],C,35)
 for i,(x,a,b) in enumerate([(390,3,7),(1050,4,6)]):
  col=(R if i==0 else C) if j>=3 else M
  rect(x-299,420,x+299,658,shade(BG,col,.05),col if j>=3 else D)
  label(x,485,f'{a} + {b} = 10' if j>=2 else '? + ? = 10',W,42,'mm')
  label(x,590,f'{a}² + {b}² = {a*a+b*b}' if j>=3 else '?² + ?² = 52',col,43,'mm')
def ring(x,y,r,n,a,phase=None,amp=1,col=C):
 circle(x,y,r,None,D,4)
 for i in range(n):
  u=i*tau/n-pi/2
  circle(x+r*cos(u),y+r*sin(u),min(18,180/n),BG,M,3)
 for i in range(n):
  u=i*tau/n-pi/2+a
  val=1 if phase==None else (.5+.5*cos(i*tau/n-phase))**2*amp
  circle(x+r*cos(u),y+r*sin(u),min(13,140/n),shade(D,col,val))
def rotation(j):
 if j<26:
  page('04c',('Internal rotation   /   Illustration','内部旋转   /   示意'),('Two motions in a single wave','同一列波，两种运动'),('The dials stay in place. Their brightness tracks the reading.','表盘的位置固定不动，亮度随读数变化。'))
  say(720,232,'The peak travels around each ring.','每个盒子里，读数的峰值绕圈移动。',C,37)
  for k in range(5):
   x=190+265*k;v=4*j/25
   if k:line(x-150,421,x-115,421,M,6)
   rect(x-115,301,x+115,541,shade(BG,C,.09*math.exp(-(k-v)**2)),D)
   ring(x,425,78,5,0,j*tau/13-k*1.3,.25+.75*math.exp(-.75*(k-v)**2))
  arrow(115,603,1325,603,A,4);circle(190+265*v,603,14,A)
  say(720,666,'The pulse travels from box to box.','波包沿轨道从一个盒子传到下一个盒子。',A,34)
 elif j<41:
  page('04c',('Discrete symmetry','离散旋转对称性'),('Which rotation lines up with the original sites?','转多少度，五个位置能重新对齐？'),('The outlines mark the original positions. Colored dots show the rotated positions.','空心圆标出原来的位置，实心点表示旋转后的位置。'))
  for x,deg,col in [(383,72,C),(1057,20,A)]:
   angle=deg*g.ease((j-26)/14)
   ring(x,420,161,5,angle*pi/180,col=col)
   label(x,420,f'{angle:.0f}°',col,59,'mm')
   if j==40:say(x,660,*[('All five line up','五个位置都能对齐'),('Between sites','落在两个位置之间')][deg==20],col,36)
 else:
  page('04c',('Rotational symmetry','旋转对称性'),('How far to the next matching position?','最少要转多少度，才能重新对齐？'),('A uniform continuous ring has rotational symmetry at every angle.','均匀、连续的圆环转过任意角度都能与自身重合。'))
  for i,n in enumerate([5,10,20,0]):
   x=210+i*340;col=C if n else A
   say(x,247,f'{n} dials' if n else 'Continuous',f'{n} 个表盘' if n else '连续圆环',M)
   if n:ring(x,429,116,n,tau/n*g.ease((j-41)/12))
   else:circle(x,429,116,None,A,13)
   say(x,635,f'{360//n}°' if n else 'Any angle',f'{360//n}°' if n else '任意角度',col,42)
def springs(j):
 page('09b',('Effective stiffness   /   Illustration','等效刚度   /   示意'),('Does the order of springs matter?','弹簧换个顺序，整串能多拉长一点吗？'),('Each spring carries the same force. The extensions add up in any order.','串联的弹簧受力相同。各段伸长量加起来，和排列顺序无关。'))
 t=g.ease(j/24)
 say(390,230,'Soft spring','软弹簧',C,34);say(720,230,'Stiff spring','硬弹簧',A,34);say(1050,230,'Same pull','拉力相同',W,34)
 for y,order in [(368,[0,0,1,1]),(563,[1,0,1,0])]:
  x=137;line(x,y-64,x,y+64,M,9)
  for k in order:
   l=175+t*[132,33][k];col=[C,A][k]
   path([(x+l*u,y+38*sin(tau*7*u)) for u in np.linspace(0,1,190)],col,6)
   x+=l;circle(x,y,9,W)
  arrow(x+17,y,x+57+105*t,y,W,5)
 dashed(837,276,837,627,M,2);dashed(x,276,x,627,W,3)
 say(720,665,'Both chains stretch by the same amount.','两串弹簧的总伸长量相同。',C,35)
def wavefront(j):
 # Explanatory profiles, not measured amplitudes. A narrower tail beyond ct.
 page('09c',('Energy transport   /   Illustration','能量传播   /   示意'),('How much energy gets past the line?','有多少能量能越过这条线？'),('The dashed line moves slightly faster than a long wave. The tails are exaggerated.','虚线比长波稍快。为了看清差别，图中夸大了波前的微弱扰动。'))
 t=j/38;front=546+690*t;limit=546+742*t
 for k,y in enumerate([324,490,656]):
  say(66,y-65,['Coarse','Finer','Finest'][k],['粗网格','较细网格','细网格'][k],M,32,'lm')
  h=[38,19,9.5][k]
  for x in np.arange(260,1375,h):line(x,y,x,y+9,D,2)
  line(260,y,1375,y,D,2)
  def energy(x):
   if x<=front:return 117*sin(pi*max(0,1+(x-front)/284))**2 + t*[44,18,5][k]*math.exp(-((x-front)/45)**2)
   return t*[44,18,5][k]*math.exp(-(x-front)/(h*3))
  for x in range(260,1376,2):
   e=energy(x)
   if e>.7:line(x,y-e,x,y,shade(BG,C if x<=limit else A,.55 if x<=limit else 1),2)
  path([(x,y-energy(x)) for x in range(260,int(front),2)],C,4)
 for y in range(201,674,25):line(limit,y,limit,y+14,W,4)
 say(64,191,'Orange marks energy beyond the line','橙色表示越过虚线的能量',A,28,'lm')
def threshold(j):
 # Refined budget rows (E, J) in round406/lift/results.txt.
 m=.4156269377774533
 page('14b',('Energy and charge   /   Modified model','能量与荷   /   修改后的模型'),('Can free waves carry away all the charge?','自由波能带走全部的荷吗？'),('The dots show total energy. At the same charge, free waves need at least the energy on the line.','橙点表示波团的总能量。携带同样多的荷，自由波至少需要青线上对应的能量。'))
 X=lambda q:149+(q-36)*81
 Y=lambda e:622-(e-14.5)*84
 for e in range(15,20):
  line(149,Y(e),959,Y(e),D,2);label(123,Y(e),str(e),M,27,'rm')
 for q in range(36,47,2):label(X(q),652,str(q),M,27,'mm')
 say(149,187,'Energy','能量',W,30,'lm');say(555,690,'Charge','荷',W,30)
 poly([(149,218),(959,218),(959,Y(46*m)),(149,Y(36*m))],shade(BG,C,.11))
 line(149,Y(36*m),959,Y(46*m),C,5)
 say(215,294,'Free-wave minimum','自由波的能量下限',C,32,'lm')
 label(215,350,'E = 0.415627 J',C,33)
 say(1190,247,'Below the minimum','比下限低多少？',M,31,'mm',360)
 for i,(e,q) in enumerate([(15.702349331816315,38.3957817250052),(18.075529515383177,44.477067597142224)]):
  x,y=X(q),Y(e);h=100*(1-e/(m*q));assert round(h,3)==[1.604,2.220][i]
  line(x,y,x,Y(m*q),A,4);circle(x,Y(m*q),6,C);circle(x,y,11,A,BG,2)
  label(x+20,y+24,'AB'[i],A,32)
  yy=358+164*i
  rect(1010,yy-62,1370,yy+62,shade(BG,A,.07),D)
  label(1050,yy,'AB'[i],A,39);label(1325,yy,f'{h:.3f}%',W,45,'rm')
def horizon(j):
 page('24b',('One-dimensional memory   /   Spacetime','一维空间里的记忆   /   时空图'),('Could the boundary affect the reading?','实验结束前，边界能影响探测器吗？'),('The shaded region could receive a signal from the boundary. No absorbing layer in the far run.','阴影表示边界信号可能到达的区域。右图的实验还去掉了吸收层。'))
 t=j/36
 for k,x in enumerate([177,850]):
  left=x;right=x+486;top=277;bottom=588;radius=[1600,44000][k]
  say(x+243,215,'Boundary at '+f'{radius:,}',f'边界距中心 {radius:,}',W,34)
  line(left,top,left,bottom,C,5);line(right,top,right,bottom,A,5)
  line(left,bottom,right,bottom,D,3);dashed(left,top,right,top,M,2)
  if k==0:
   label(x-17,top,'40,000',M,25,'rm');label(x-17,bottom,'0',M,25,'rm')
   say(87,423,'Time','时间',M,28)
   arrow(87,388,87,334,M,3)
  end=bottom-(bottom-top)*t
  travel=(radius-10)/40000
  edge=right-486*min(1,t/travel)
  hit=bottom-(bottom-top)*travel
  pts=[(right,bottom),(right,end),(edge,end)]
  if t>=travel:pts.append((left,hit))
  poly(pts,shade(BG,A,.15));line(right,bottom,edge,max(end,hit),A,4)
  line(left,end,right,end,M,2)
  circle(left,end,10,C)
  say(x,622,'Detector','探测器',C,26,'lm')
  say(right,622,'Boundary','边界',A,26,'rm')
  if j==36:say(x+243,675,*[('Bit readable','能读出这个比特'),('All late readings blank','后期读数全部为空白')][k],[C,A][k],32)
  else:say(x+243,675,'Distance','距离',M,29)
def shared(j):
 page('27b',('What can we infer?','从观测反推规律'),('Three multiplication rules, one speed limit','三套乘法规则，同一个速度上限'),('Colors represent five stiffnesses. The sequences are schematic. The speed is calculated.','五种颜色表示五种刚度。排列顺序为示意，极限波速为计算结果。'))
 for i,(x,en,cn) in enumerate([(199,'Rule','乘法规则'),(586,'Link order','连线的排列'),(1148,'Limiting speed','极限波速')]):
  say(x,234,en,cn,M,33)
 for i,y in enumerate([329,456,583]):
  card(199,y,'ABC'[i],W,158)
  arrow(302,y,371,y,M,4)
  for a,k in enumerate([[0,1,2,3,4,3,2,1,4,0],[3,1,0,2,0,4,2,1,4,3],[4,0,3,2,1,4,3,0,1,2]][i]):
   x=395+39*a
   rect(x,y-28,x+32,y+28,[C,A,V,R,M][k],r=6)
  path([(800,y),(862,y),(936,456)],M,4)
 arrow(934,456,976,456,M,4)
 rect(985,378,1353,534,shade(BG,C,.08),C,3)
 speed=np.mean(np.array([.45,.65,.90,1.10,1.45])**-2)**-.5
 label(1169,456,f'{speed:.6f}…',C,48,'mm')
 say(720,678,'Each stiffness accounts for one fifth of the links in the long run.','在足够长的轨道上，每种连线所占的比例都趋近五分之一。',W,31)
def render(f,n,holds):
 dest=HERE.parents[1]/'zh/figures' if d.zh else HERE
 fs=[]
 for j in range(n):
  f(j);im=frame()
  if n>1:fs.append(im.quantize(128,dither=Image.Dither.NONE))
 im.save(dest/(f.__name__+'.png'))
 if fs:fs[0].save(dest/(f.__name__+'.gif'),save_all=True,append_images=fs[1:],loop=0,duration=[holds.get(i,115 if i else 850) for i in range(n)],optimize=False,disposal=1)
 print(dest/f.__name__,flush=True)
if __name__=='__main__':
 for d.zh in (True,False):
  for f,n,h in [(threshold,1,{}),(shared,1,{}),(recover,5,dict(enumerate([1900,1800,2100,2100,2800]))),(rotation,54,{25:1350,26:700,40:2400,41:700,53:2600}),(springs,25,{24:2300}),(wavefront,39,{38:2600}),(horizon,37,{36:2900})]:
   if len(sys.argv)==1 or f.__name__ in sys.argv[1:]:render(f,n,h)
