from kit import *
import csv
src=folder.parents[2]/'round1255/nativeecho'
with (src/'scores.csv').open() as f:
 a=[r for r in csv.DictReader(f) if r['h']=='0.5' and r['method']=='positive' and r['start']=='0' and r['sign'] in ('pos','neg')]
peaks=[max(abs(float(r['peak'])) for r in a if int(r['lag'])==lag) for lag in (0,360,720)]
def draw(t):
 start('Can a second pulse reduce drift?')
 txt(480,178,'Same size of predicted time shift',40,M)
 txt(247,257,'Incoming field',36,W);txt(697,257,'Peak error (ppm)',36,W)
 line(495,295,495,744,D,3)
 for i,delay in enumerate([0,360,720]):
  y=385+146*i
  x=np.arange(1301)
  def ramp(q):
   u=np.clip(q/96,0,1)
   return u**3*(10-15*u+6*u*u)
  def pulse(x):return ramp(x-112)-ramp(x-368)
  z=(pulse(x)+pulse(x-delay))*.5
  f=clamp((t-.04-i*.235)/.19)
  n=round(1300*f)
  col=C if i==1 else A
  line(55,y,440,y,D,3)
  if n>0:
   path(list(zip(55+x[:n+1]*385/1300,y-77*z[:n+1])),col,6)
   orb(55+385*f,y-77*z[n],7,col)
  txt(247,y+35,['One pulse','360 apart','720 apart'][i],35,M)
  b=ease((t-.16-i*.235)/.16)
  if b:
   w=peaks[i]*.414*b
   rect(539,y-53,539+w,y+3,col,r=7)
   if b>.96:txt(560+w,y-25,str(round(peaks[i])),43,col,anchor='lm')
 if t<.65:end('Split one pulse into two weaker ones.\nChange only the delay between them.')
 else:end('A delay of 360 kept the error below 500.\nWaiting twice as long missed the target.')
if __name__=='__main__':animate('delay',draw,78,100,3350)
