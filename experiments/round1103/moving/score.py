import numpy as np
from pathlib import Path
m=np.sqrt((2-2*np.cos(2*np.pi/5))/8)
J0=.009208151015845567**2*np.exp(-1/49)
def read(tag):
 d=dict(np.load('compact/'+tag+'.npz'));T,h,dt,v,b=d['params']
 t=np.arange(len(d['peak']))
 q=d['nominal'][:,0]+1j*d['nominal'][:,1]
 p=d['nominal'][:,2]+1j*d['nominal'][:,3]
 d['decode']=-4*b*np.imag(q.conj()*p)/m/J0
 d['field']=q
 d['phase']=-b*np.unwrap(np.angle(q))
 d['track']=-b*np.unwrap(np.angle(d['observed'][:,0]+1j*d['observed'][:,1]))
 d['ok']=abs(q[2000:]).min()/abs(q[0])
 late=d['decode'][6000::100];EL=d['energies'][60:]
 E=d['energies'];Top=d['top']
 q0=t*v
 print(tag,'E0',d['total'],'E100 initial',E[0,1],'late fractions',np.median(EL,axis=0)/d['total'],'late E100 / initial',np.median(EL[:,1])/E[0,1],'peak E100 fraction',np.median(Top[60:])/d['total'])
 print('J/J0 at t0, late median, late threshold counts, any negative, min rel amplitude',d['decode'][0],np.median(late),(late>.1).sum(),d['decode'].min()<0,d['ok'])
 print('peak fit v, late deviations, E100 fit v and max deviation, edge count',line(d['peak'],2000,8000),np.percentile(d['peak'][6000:]-q0[6000:],[0,50,100]),np.polyfit(t[2000::100],d['zmax'][20:],1)[0],max(abs(d['zmax']-q0[::100])),d['edge'].sum())
 return d
def line(y,a,b):
 t=np.arange(len(y)); i=(t>=a)&(t<=b)
 return np.polyfit(t[i],y[i],1)[0]
def pair(x,y):
 G=(1-y['params'][3]**2)**-.5
 def residual(a,b,name='phase',A=1):
  r=line(x[name],a/A,b/A);s=line(y[name],a,b)
  return 1e6*(G*s/r-1)
 e=residual(2000,8000)
 print('nominal slope rest, moving',line(x['phase'],2000,8000),line(y['phase'],2000,8000))
 print('ppm all,early,late,age matched,tracked',e,residual(2000,5000),residual(5000,8000),residual(2000,8000,A=G),residual(2000,8000,'track'))
 print('usable',min(x['ok'],y['ok'])>.05,'timing',abs(e)<=500 and min(x['ok'],y['ok'])>.05)
def radial(d,index):
 a=np.loadtxt('../../round1101/memory/'+str(index)+'_1.txt')[:81]
 e=d['energies'][:,1]
 j=d['decode'][::100]
 print('R1101 check',index,'initial E100, J/J0 discrepancies',e[0]-a[0,5],j[0]-a[0,1]/J0)
 print('late median E100 GPU vs R1101',np.median(e[60:]),np.median(a[60:,5]),'max abs E100 delta',max(abs(e-a[:,5])))
 print('late median J/J0 GPU vs R1101',np.median(j[60:]),np.median(a[60:,1]/J0),'J/J0 RMS error',np.mean((j-a[:,1]/J0)**2)**.5)
if __name__=='__main__':
 data={}
 for rest,moving,index in [('rest','moving',2),('freer','freem',5),('timer','timem',7),('finer','finem',None),('wider','widem',8),('symr','symm',None),('rest','match',None),('wider','widematch',None),('timer','timematch',None),('tr','tm',None),('tr','tmatch',None)]:
  if min(Path('compact/'+tag+'.npz').exists() for tag in [rest,moving]):
   data[rest]=x=read(rest);data[moving]=y=read(moving)
   pair(x,y)
   if index is not None:radial(x,index)
 if Path('compact/minus.npz').exists():
  z=read('minus');y=data['moving']
  print('max chirality symmetry discrepancies E100, q, phase, J/J0',max(abs(y['energies'][:,1]-z['energies'][:,1])),max(abs(y['field']-z['field'].conj())),max(abs(y['phase']-z['phase'])),max(abs(y['decode']-z['decode'])))
