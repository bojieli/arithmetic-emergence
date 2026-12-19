"""Run from this directory with Python 3, numpy and Pillow."""
from pathlib import Path
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont,ImageColor
import numpy as np
iv,navy,teal,rust,grid='#fcfaf5','#122f42','#087f76','#ba4c2c','#d6ded9'
rgb=lambda c: np.array(ImageColor.getrgb(c))
@lru_cache(None)
def font(size,name):
 return ImageFont.truetype('/System/Library/Fonts/Supplemental/'+name+'.ttf',size)
def page(h):
 global im,d
 im=Image.new('RGB',(1000,h),iv)
 d=ImageDraw.Draw(im)
def text(x,y,s,size=28,color=navy,style='Arial',anchor='mm'):
 d.text((x,y),s,font=font(size,style),fill=color,anchor=anchor)
def dot(x,y,color):
 d.ellipse((x-9,y-9,x+9,y+9),color,iv,2)
def header(s):
 text(40,50,s,43,navy,'Georgia Bold','lm')
root=Path('../../..')
def history(p):
 return np.loadtxt(root/p/'gaussian_1e-05_.05.txt')
a,b=history('round654/formation'),history('round661/gaussian')
assert np.array_equal(a[::10],b[:2001])
ref=np.median(a[60:81,6])
assert np.array_equal(a[60:81,0],np.arange(30000,40001,500))
page(640)
header('How much of the core survives?')
text(40,109,'Energy within radius 100, relative to the newly formed core',30,anchor='lm')
xx=lambda t:116+t*8.25
yy=lambda p:186+(100-p)*13
for p in range(75,101,5):
 y=yy(p)
 d.line((116,y,941,y),grid,2)
 text(99,y,f'{p}%',27,anchor='rm')
for t in [0,20,40,60,80,100]:
 text(xx(t),545,str(t))
text(530,599,'Elapsed time (millions of simulation units)',30,navy,'Arial Bold')
def rolling(data,n):
 return data[n-1:,0]/1e6, np.convolve(data[:,6]/ref*100,np.ones(n)/n,'valid')
t1,p1=rolling(a,200)
t2,p2=rolling(b,20)
sel=t2>10
t,p=np.r_[t1,t2[sel]],np.r_[p1,p2[sel]]
assert np.all(np.diff(t)>0) and abs(p1[-1]-99.325)<.001 and abs(p[-1]-78.334)<.001
print('retention 10M 100M, first <90%',p1[-1],p[-1],t[np.argmax(p<90)])
d.line(list(zip(xx(t),yy(p))),teal,5)
for x,y,c in [(xx(10),yy(p1[-1]),teal),(xx(100),yy(p[-1]),rust)]:
 dot(x,y,c)
d.line((xx(10),yy(p1[-1])+10,xx(10),211),teal,2)
text(xx(10),239,f'{p1[-1]:.1f}%',42,teal,'Arial Bold')
text(xx(10),282,'at 10 million',28)
d.line((941,yy(p[-1])-11,941,365,917,365),rust,2)
text(900,361,f'{p[-1]:.1f}%',42,rust,'Arial Bold','rm')
text(900,407,'at 100 million',28,anchor='rm')
im.save('survival.png')
# Profiles are radial energy per unit radius, including 4 pi r². Recover volume density.
N=400
coord=(np.arange(N)-(N-1)/2)*1.
radius=np.hypot(coord[:,None],coord[None,:])
r=np.arange(1,301)
data=[]
for name in ['original','linear']:
 h=np.loadtxt(name+'.txt')
 shell=np.fromfile(name+'.f64').reshape(81,300)
 np.testing.assert_allclose(shell.cumsum(1)[:,[49,99,149]],h[:,1:4],rtol=0,atol=6e-11)
 if name=='original':np.testing.assert_allclose(h[::10,1:4],a[:9,5:8]*4*np.pi,atol=6e-11,rtol=0)
 assert np.array_equal(h[:,0],np.arange(81)*50) and shell.min()>=0
 data.append((h[:,1],shell/(4*np.pi*r**2)))
print('formation',np.array([x[[0,30,80]] for x,_ in data]))
peak=max(density.max() for _,density in data)
print('upper density',peak)
# Shared nonlinear scale. Fixed palette also includes the text and trace colors.
def ramp(c0,c1,n):
 return np.round(np.linspace(rgb(c0),rgb(c1),n)).astype('uint8')
heat=ramp(iv,navy,88)
pal=Image.new('P',(1,1))
pal.putpalette(np.vstack([heat,ramp(iv,teal,48),ramp(iv,rust,48),ramp(navy,teal,36),ramp(navy,rust,36)]).flatten().tolist())
frames=[]
for i in range(81):
 page(856)
 header('One cloud, two evolutions')
 text(952,51,f't = {50*i:,}',34,navy,'Arial Bold','rm')
 d.line((40,97,960,97),grid,2)
 d.line((40,97,40+920*i/80,97),navy,3)
 for (trace,density),cx,label,color in zip(data,[265,735],['Original field','Free waves'],[teal,rust]):
  text(cx,143,label,36,color,'Arial Bold')
  v=np.interp(radius,r,density[i])
  ix=np.round(87*np.arcsinh(v/2e-7)/np.arcsinh(peak/2e-7)).astype(int)
  im.paste(Image.fromarray(heat[ix]),(cx-200,174))
  rr=50
  box=(cx-rr,374-rr,cx+rr,374+rr)
  for angle in range(0,360,15):
   d.arc(box,angle,angle+9,iv,5)
   d.arc((box[0]+1,box[1]+1,box[2]-1,box[3]-1),angle,angle+9,navy,3)
  text(cx,604,f'{trace[i]:.2f}',47,color,'Arial Bold')
 text(500,658,'Energy inside the circle (radius 50)',31,navy,'Arial Bold')
 for y in (708,823):d.line((60,y,940,y),grid,2)
 for (trace,_),col in zip(data,[teal,rust]):
  pts=[(60+11*k,823-e*9) for k,e in enumerate(trace[:i+1])]
  if i:d.line(pts,col,5)
  dot(*pts[-1],col)
 text(500,212,'Darker = denser',26)
 if i==30:im.save('formation.png')
 frames.append(im.quantize(palette=pal,dither=Image.Dither.NONE))
frames[0].save('formation.gif',save_all=True,append_images=frames[1:],duration=[600]+[90]*79+[1000],loop=0,disposal=1,optimize=False)
with Image.open('formation.gif') as g:
 assert g.n_frames==81
 ms=0
 for i in range(81):
  g.seek(i)
  ms+=g.info['duration']
  assert np.array_equal(np.asarray(g.convert('RGB')),np.asarray(frames[i].convert('RGB')))
 print('gif',g.size,ms,Path('formation.gif').stat().st_size)
 assert 6000<=ms<=10000 and Path('formation.gif').stat().st_size<5000000
