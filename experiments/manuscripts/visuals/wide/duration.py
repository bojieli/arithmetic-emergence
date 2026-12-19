"""Companion to figure 12. A traveling sine solves u_tt = c² u_xx.
The illustrative phase gaps 1 and 2 are not data from the lattice runs.
"""
from canvas import *
from functools import lru_cache

@lru_cache(None)
def face(size):
 return ImageFont.truetype('/System/Library/Fonts/Hiragino Sans GB.ttc',2*size,index=2)
def say(x,y,en,cn,col=W,size=34,anchor='mm'):
 if zh:g.d.text((2*x,2*y),cn,font=face(size),fill=col,anchor=anchor)
 else:label(x,y,en,col,size,anchor)
def wave(x,y,w,h,t,col):
 line(x,y,x+w,y,D,2)
 path([(x+w*u,y-h*sin(6*u-t)) for u in np.linspace(0,1,230)],col,6)
def draw(j):
 g.S=2
 g.im=Image.new('RGB',(2880,1620),BG);g.d=ImageDraw.Draw(g.im)
 line(62,50,112,50,C,6)
 say(132,50,'TIME   /   ILLUSTRATION','时间   /   原理示意',C,27,'lm')
 label(1378,50,'12b   /   27',M,26,'rm')
 line(62,720,1378,720,D,2)
 if j<=20:
  p=g.ease(j/20)
  say(62,126,'Can one pair of intervals fit all three sensors?','怎样的拍摄间隔能同时解释三个测点的读数？',W,49,'lm')
  ts=[0,1,3];guess=[0,2-p,2.45+.55*p]
  for k,t in enumerate(ts):
   x=68+452*k
   say(x+196,242,'Frame '+str(k+1),['第一帧','第二帧','第三帧'][k],M,33)
   wave(x,419,392,107,t,D)
   if j:wave(x,419,392,107,guess[k],C)
   for u in [.17,.5,.83]:
    a=x+392*u;b=419-107*sin(6*u-t)
    line(a,290,a,550,D,2)
    if j:circle(a,419-107*sin(6*u-guess[k]),12,BG,C,4)
    circle(a,b,8,A)
  for i,x in enumerate([490,942]):
   line(x-190,625,x+190,625,D,4)
   for a in (x-190,x+190):line(a,612,a,638,M,3)
   label(x,590,'?' if not j else f'{guess[i+1]-guess[i]:.1f}',C,37,'mm')
  say(720,765,'Gold dots show readings at three fixed locations.' if not j else 'Adjust the gaps until the predicted wave passes through every gold dot.',
      '三个测点的位置固定，橙色圆点表示实测值。' if not j else '调整两段时间间隔，让预测的波形穿过每一个橙色圆点。',M,31)
 else:
  say(62,126,'Same three frames, twice the speed','同样三帧画面，播放速度相差一倍',W,50,'lm')
  for k,col in enumerate([C,A]):
   y=318+k*248
   t=min(3,3*(j-21)/42*(1+k))
   say(65,y-36,['Original force','4× force'][k],['原来的力','力变为四倍'][k],col,34,'lm')
   label(65,y+30,['T','T / 2'][k],W,45,'lm')
   x=368;w=940
   wave(x,y-23,w,75,t,col)
   a=x+w*(pi/2+t)/6
   circle(a,y-98,10,W)
   for i,phase in enumerate([0,1,3]):
    b=x+w*(pi/2+phase)/6
    line(b,y-108,b,y+86,D,2)
    circle(b,y+86,7,col if t>=phase else D)
    say(b,y+119,'Frame '+str(i+1),['第一帧','第二帧','第三帧'][i],col if t>=phase else M,26)
   line(x+w*pi/12,y+86,a,y+86,col,5)
  say(720,765,'Quadruple the force and the wave takes half as long to make the same trip.','力变为原来的四倍，波峰走过同样的距离，所需时间减半。',M,31)
if __name__=='__main__':
 for zh in [True,False]:
  dest=HERE.parents[1]/'zh/figures' if zh else HERE
  fs=[]
  for j in range(64):
   draw(j)
   im=frame()
   if j in [0,10,20,42,63]:im.resize((640,360)).save(f'/tmp/clock-{zh}-{j}.png')
   fs.append(im.quantize(128,dither=Image.Dither.NONE))
  im.save(dest/'duration.png')
  fs[0].save(dest/'duration.gif',save_all=True,append_images=fs[1:],loop=0,duration=[2100]+[110]*19+[1800,700]+[90]*41+[2200],optimize=False,disposal=1)
