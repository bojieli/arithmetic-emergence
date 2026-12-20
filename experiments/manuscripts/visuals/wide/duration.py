"""Section 5. Relabel the archived R535 frames C,A,B as A,B,C in time order."""
from canvas import *
from functools import lru_cache
import itertools

@lru_cache(None)
def face(size):
 return ImageFont.truetype('/System/Library/Fonts/Hiragino Sans GB.ttc',2*size,index=2)
def say(x,y,en,cn,col=W,size=34,anchor='mm'):
 if zh:g.d.text((2*x,2*y),cn,font=face(size),fill=col,anchor=anchor)
 else:label(x,y,en,col,size,anchor)

def base(num,en,cn,foot,cnfoot):
 g.S=2
 g.im=Image.new('RGB',(2880,1620),BG);g.d=ImageDraw.Draw(g.im)
 line(62,50,112,50,C,6)
 say(132,50,num[0],num[1],C,28,'lm')
 say(62,125,en,cn,W,49,'lm')
 line(62,720,1378,720,D,2)
 say(720,765,foot,cnfoot,M,30)

record=json.loads((VIS/'clocks/data.json').read_text())['order']
order=np.argsort(record['t'])
assert list(order)==[2,0,1]
gaps=np.diff(np.array(record['t'])[order])
fit=np.array(record['solve'][:2])
assert np.allclose(gaps,[1,.875]) and np.allclose(fit,[.99724,.87341],atol=.00001)
waves=np.array(record['waves'])[order,::5][:,np.arange(-4,11)]
assert list(waves.argmax(1))==[6,7,8]
colors={'A':C,'B':A,'C':V}
def snapshots():
 base(('THREE SNAPSHOTS','三张照片'),'Which frame came second?','三张照片，哪张排在中间？',
      'The dots mark the crests. All three panels show the same stretch of track.','三张照片拍的是同一段轨道。亮点标出了波峰的位置。')
 for i,k in enumerate('CAB'):
  x=265+i*455;c=colors[k]
  rect(x-207,210,x+207,660,shade(BG,c,.055),D,2,20)
  label(x,285,k,c,60,'mm')
  xx=np.linspace(x-178,x+178,15)
  for u in xx[::2]:line(u,355,u,580,D,1)
  line(xx[0],476,xx[-1],476,D,2)
  z=waves['ABC'.index(k)];y=476-120*z/waves.max()
  path(list(zip(xx,y)),c,6)
  for u,v in zip(xx,y):circle(u,v,6,c)
  p=z.argmax();line(xx[p],y[p],xx[p],600,c,3)
  circle(xx[p],y[p],14,W,c,5)
  for j in range(5,10):circle(xx[j],601,8 if j==p else 5,c if j==p else M)

def choices():
 base(('ORDER','排列顺序'),'Six orders, three possible middle frames','六种排法，哪两种符合运动方程？',
      'Each row pairs a sequence with its reverse. Only the two with B in the middle fit.','每行的两种排法互为倒序。只有中间是 B 的两种排法符合方程。')
 seen=set()
 for j,seq in enumerate(['BAC','ABC','ACB']):
  y=274+164*j;ok=j==1;col=C if ok else M
  rect(58,y-68,1382,y+68,'#0a373e' if ok else '#101f35',C if ok else D,3,18)
  for x,perm in [(165,seq),(672,seq[::-1])]:
   seen.add(perm)
   for i,k in enumerate(perm):
    u=x+i*146
    circle(u,y,42,colors[k] if ok else '#22334e')
    label(u,y,k,BG if ok else M,44,'mm')
    if i<2:arrow(u+53,y,u+93,y,col,4,13)
  line(1083,y-43,1083,y+43,D,3)
  say(1234,y,'Fits' if ok else 'Ruled out','符合' if ok else '排除',col,40)
 assert seen==set(map(''.join,itertools.permutations('ABC')))

def timeline(progress,force=False):
 if force:
  base(('TIME SCALE','时间尺度'),'Same snapshots, twice the speed','力增至四倍，同样的运动要花多久？',
       'Both gaps shrink by half. Their ratio stays the same.','两段时间都缩短了一半，长短之比没有变。')
 else:
  base(('ELAPSED TIME','拍摄间隔'),'How close were our estimates?','从振子的运动推算拍摄间隔，能算多准？',
       'Times are in simulation units. The program never saw the timestamps.','单位是模拟时间。程序看不到时间戳，算完以后才核对答案。')
 for i in range(2):
  y=313+238*i
  gaps_i=([gaps,gaps/2][i] if force else [fit,gaps][i])
  title=(('Original force','原来的力'),('4× force','四倍的力')) if force else (('Estimated','推算值'),('Recorded','实际值'))
  say(167,y,*title[i],M,34)
  x=330
  for k in range(2):
   x2=x+gaps_i[k]*526
   line(x,y,x2,y,D,6)
   fraction=min(1,max(0,(progress*gaps.sum()-sum(gaps_i[:k]))/gaps_i[k]))
   line(x,y,x+fraction*(x2-x),y,C,7)
   label((x+x2)/2,y+71,f'{gaps_i[k]:.4f}'.rstrip('0').rstrip('.') if force else f'{gaps_i[k]:.3f}',W,36,'mm')
   x=x2
  for k,letter in enumerate('ABC'):
   u=330+sum(gaps_i[:k])*526
   label(u,y-68,letter,colors[letter],46,'mm')
   circle(u,y,15,colors[letter] if progress*gaps.sum()>=sum(gaps_i[:k]) else BG,colors[letter],4)
  circle(330+min(progress*gaps.sum(),sum(gaps_i))*526,y,8,W)

if __name__=='__main__':
 for zh in (True,False):
  dest=HERE.parents[1]/'zh/figures' if zh else HERE
  for name,fn in [('snapshots',snapshots),('sequences',choices)]:
   fn();frame().save(dest/(name+'.png'))
  for name in ['duration','forceclock']:
   fs=[]
   for j in range(31):
    timeline(j/30,name=='forceclock')
    im=frame()
    fs.append(im.quantize(128,dither=Image.Dither.NONE))
   im.save(dest/(name+'.png'))
   fs[0].save(dest/(name+'.gif'),save_all=True,append_images=fs[1:],loop=0,duration=[550]+[88]*29+[2500],optimize=False,disposal=1)
