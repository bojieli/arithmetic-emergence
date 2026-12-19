from pathlib import Path
from scipy.interpolate import PchipInterpolator
import numpy as np,sys,csv
sys.path.insert(0,'../../round1108/path')
from scan import scan
s=np.sqrt(.91);t=np.arange(8001);T=t*s
paths=[Path('../../round1128/width/compact'),Path('compact')]
m=np.sqrt((2-2*np.cos(4*np.pi/5))/8)
k=m*.3/s
def freq(h):
 a=np.sin(k*h/2)**2
 return 40*np.arcsin(.025*np.sqrt(m*m+4*a*(1+a/3)/h**2))
def rate(x,i=2000,j=8000):
 return np.polyfit(t[i:j+1],x[i:j+1],1)[0]
def sensor(path,tag):
 d=np.load(path/(tag+'-modes.npz'))['nominal']
 x=d[:,5]+1j*d[:,6]
 p=np.r_[0,np.angle(x[:-1]*x[1:].conj()).cumsum()]
 assert (np.diff(p)>0).all() and len(p)==8001
 e=np.load(path/(tag+'.npz'))
 a=np.load(path/(tag+'-aperture.npz'))['E']/float(e['total'])
 J=-4*(x.conj()*(d[:,7]+1j*d[:,8])).imag/m/.009208151015845567**2/np.exp(-100/70**2)
 y=abs(d[:,0]+1j*d[:,1])/abs(x)
 return p,dict(tag=tag,h=e['params'][1],e0=e['total'],energy100=np.median(a[0,60:]),energy70=np.median(a[1,60:]),energyphi=np.median(a[2,60:]),minamp=min(abs(x[2000:]))/abs(x[0]),maxamp=max(abs(x[2000:]))/abs(x[0]),minstep=min(np.diff(p)),maxstep=max(np.diff(p)),mix=np.median(y[6000:]),jmed=np.median(J[6000::100]),hits=sum(J[6000::100]>.1),early=rate(p,0,100),late=rate(p))
def stats(age,dt):
 lo=1e12;hi=-1e12;n=0;sum2=0
 for i in range(2000,8001-dt):
  e=(age[i+dt:]-age[i])/(T[dt:len(age)-i])*1e6
  low=e.argmin();high=e.argmax()
  if e[low]<lo:lo=e[low];li=i;lj=i+dt+low
  if e[high]>hi:hi=e[high];ui=i;uj=i+dt+high
  sum2+=e@e;n+=len(e)
 return [float(lo),int(li),int(lj),float(hi),int(ui),int(uj),float(np.sqrt(sum2/n)),int(n)]
def write(name,rows):
 with open(name+'.csv','w') as g:
  q=csv.DictWriter(g,fieldnames=rows[0]);q.writeheader();q.writerows(rows)
def main():
 rows=[];phases=[]
 for path in paths:
  arr=[]
  for name in ['rest','axial']:
   p,r=sensor(path,name);rows.append(r);arr.append(p)
  phases.append(arr)
 write('measurements',rows)
 print('dispersion estimate',freq(.5)-freq(1.),'measured early, late',rows[3]['early']-rows[1]['early'],rows[3]['late']-rows[1]['late'])
 print('rest early, late',rows[2]['early']-rows[0]['early'],rows[2]['late']-rows[0]['late'])
 print('max abs phase changes rest motion',np.max(abs(np.array(phases[0])-np.array(phases[1])),axis=1))
 rates=[];ages={}
 for i,j in [(0,0),(1,1),(0,1),(1,0)]:
  p,q=phases[i][0],phases[j][1]
  age=PchipInterpolator(p,t,extrapolate=False)(q)
  assert np.isfinite(age).all()
  ages[i,j]=age
  ppm=lambda a,b:1e6*((age[b]-age[a])/(T[b]-T[a])-1)
  for gap in [1000,3000]:
   rec=dict(rest_h=1/(1+i),moving_h=1/(1+j),lab=1e6*(rate(q)/rate(p)/s-1),matched=1e6*(rate(q)/rate(np.interp(T,t,p))-1),whole=ppm(2000,8000),original=ppm(2174,3256),gap=gap,**scan(age,T,gap))
   rates.append(rec)
   print('rates',i,j,gap,*[round(rec[k],5) for k in ['lab','matched','whole','original','worst','i','j']])
 write('rates',rates)
 for gap in [1000,3000]:
  for ij in [(1,1),(1,0),(0,1)]:
   print('signed change min/max and endpoints, RMS, n',gap,ij,stats(ages[ij]-ages[0,0],int(np.ceil(gap/s))))
 def checkcritical(c):
  y=ages[c];return (y[3256]-y[2174])/(T[3256]-T[2174])
 r=lambda i,j:checkcritical((i,j))
 print('winner mean contributions rest, motion',.5e6*(r(1,0)-r(0,0)+r(1,1)-r(0,1)),.5e6*(r(0,1)-r(0,0)+r(1,1)-r(1,0)))
if __name__=='__main__':main()
