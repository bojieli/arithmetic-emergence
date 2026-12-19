import numpy as np
from pathlib import Path
from score import read,pair,line
from contextlib import redirect_stdout
from scipy.signal import savgol_filter
import io
def slope(t,y):
 return np.dot(t-t.mean(),y-y.mean())/np.sum((t-t.mean())**2)
def report(rest,moving):
 with redirect_stdout(io.StringIO()):
  x,y=read(rest),read(moving)
 t=np.arange(len(y['phase']))
 use=t>=2000;T=t[use]
 def proper(d,w):
  vel=savgol_filter(d['peak'],w,2,deriv=1)
  assert abs(vel).max()<1
  f=np.sqrt(1-vel*vel)
  return np.r_[0,np.cumsum((f[1:]+f[:-1])*.5)]
 V=y['params'][3]
 G=1/np.sqrt(1-V*V)
 a=slope(T,x['peak'][use]);b=slope(T,y['peak'][use])
 g=np.sqrt((1-a*a)/(1-b*b))
 srt=slope(T,x['phase'][use]);smt=slope(T,y['phase'][use])
 sr=slope(T,x['track'][use]);sm=slope(T,y['track'][use])
 print(rest,moving,'velocities',a,b,'maximum peak drifts',abs(x['peak']).max(),abs(y['peak']-V*t).max())
 print('ppm same lab interval: nominal path/nominal gamma; nominal path/fitted gamma; measured path/nominal gamma; measured path/fitted gamma',*((factor*mov/ref-1)*1e6 for mov,ref,factor in [(smt,srt,G),(smt,srt,g),(sm,sr,G),(sm,sr,g)]))
 print('direct velocity correction (ppm)',(g/G-1)*1.e6,'track shift (ppm)',(sm/sr-smt/srt)*G*1.e6)
 def evaluate(name,T0,tau,px,py):
  phase=np.interp(tau,T0,px)
  actual=py[use]
  diff=(actual-phase[use]);diff-=diff[0]
  resid=(slope(T,actual)/slope(T,phase[use])-1)*1e6
  e=(actual[-1]-actual[0])/(phase[-1]-phase[2000])-1
  print(name,'slope ppm',resid,'end ppm',e*1e6,'RMS rad',np.sqrt(np.mean(diff**2)),'end rad',diff[-1],'rest age8k',tau[-1])
 evaluate('nominal',t,t/G,x['phase'],y['phase'])
 evaluate('tracks nominal age',t,t/G,x['track'],y['track'])
 for w in [201,501,1001]:
  evaluate('measured age '+str(w),proper(x,w),proper(y,w),x['track'],y['track'])
for r,v in [('rest','moving'),('freer','freem'),('timer','timem'),('finer','finem'),('wider','widem'),('symr','symm'),('rest','match'),('wider','widematch'),('timer','timematch'),('tr','tm'),('tr','tmatch')]:
 if all(Path('compact/'+tag+'.npz').exists() for tag in [r,v]):report(r,v)
