from kit import *
import kit as g
import random
random.seed(10)
def cover(height):
 g.S=1
 g.im=Image.new('RGB',(1920,height),BG);g.d=ImageDraw.Draw(g.im)
 x=1420;y=height/2
 glow(x,y,790,'#11578c',.8)
 for i in range(630):
  xx=random.randint(0,1920);yy=random.randint(0,height)
  if xx<925 and 105<yy<height-110:continue
  circle(xx,yy,random.random()*2,shade(D,M,random.random()*.45))
 for j in range(2):
  col=[C,A][j]
  for b in range(27):
   pts=[]
   for n in range(240):
    f=n/239
    xx=805+f*1180;yy=y+(-1)**j*(95+math.sin(6.5*f-.54+b*.023)*(40+247*f)+b*4)
    pts.append((xx,yy))
   path(pts,shade(BG,col,.11+.26*b/26),2)
 for j in range(4):circle(x,y,303+18*j,None,shade(D,C,.5-.15*j),2)
 for j in range(60):
  a=j*math.tau/60
  def p(r):return (x+math.sin(a)*r,y-math.cos(a)*r)
  line(*p(261 if j%5==0 else 279),*p(293),W if j%5==0 else C,6 if j%5==0 else 3)
 pts=[]
 for j in range(125):
  a=math.tau*j/125
  r=174+39*math.cos(5*a+1)
  pts.append((x+r*math.cos(a),y+r*math.sin(a)))
 for j in range(125):
  line(*pts[j],*pts[(j+25)%125],shade(BG,C,.22),2)
 for j,p in enumerate(pts):orb(*p,8,C)
 glow(x,y,198,A,.65)
 for angle,r in [(-2.4,140),(-.95,227)]:
  u=x+r*math.cos(angle);v=y+r*math.sin(angle);line(x,y,u,v,A,15);orb(u,v,17,A)
 orb(x,y,32,A)
 txt(115,y-278,'GPT-6.3 ASTRA   /   32 GPUs',53,A,anchor='lm')
 txt(108,y-104,'Is the universe',105,W,anchor='lm')
 txt(108,y+21,'a computation?',105,W,anchor='lm')
 txt(110,y+172,'Simulating several universes',54,C,anchor='lm')
 return g.im
cover(1080).save(folder.parents[1]/'cover.png')
