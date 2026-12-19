from calc import *
import sys,os,importlib.util
cwd=Path.cwd()
def load_module(path,key):
 spec=importlib.util.spec_from_file_location(key,path);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod
age=load_module('../../round928/matrix/score.py','matrix').age
calc=load_module('../../round931/retarded/blind.py','blind').calc
pred={}
for line in open('transfer.txt'):
 d,s,r,w,*a=line.split()
 pred[int(d),r[0]+s[0],w]=float(a[-1])
errors={'late':[],'post':[]}
for d in [200,240,300]:
 for s in ['weak','mixed','pure']:
  for r in ['mixed','pure']:
   pair=r[0]+s[0]
   if d==200 and pair!='mw':continue
   try:
    os.chdir('../../round928/matrix')
    a=age(pair,d,1)-age('w'+s[0],d,1)
   except FileNotFoundError:
    print(d,pair,'pending');continue
   finally:os.chdir(cwd)
   z=np.load({'mw':'../../round902/roundtrip/pilot1.0_0.125.npz','mm':'../../round920/swap/wave1pilot1.0_0.125.npz'}.get(pair,f'../../round928/matrix/{pair}pilot1.0_0.125.npz'))
   h=z['R'][:,list(z['D']).index(d),1,:1073]
   try:
    os.chdir('../../round931/retarded')
    old=calc(d,s,r)
   finally:os.chdir(cwd)
   t,y,x,v,g=run(d,r,s)
   _,u,*_=run(d,'weak',s)
   a=cs(np.arange(1073),(h[1]-h[0]-a)*1e6)
   b=cs(np.arange(1081),old)
   g=cs(t,np.sum(y-u,axis=0)*1e6)
   for key,v in [('late',np.arange(900,1073)),('post',2*d/c+np.arange(40,161))]:
    rates=np.polyfit(v,np.c_[a(v),b(v)[[0,-1]].T,g(v)],1)[0]
    if d!=200:assert abs(rates[-1]-pred[d,pair,key])<1e-6
    print(d,pair,key,'observed linear retarded coupled, remaining',np.round(rates,5),np.round(rates[0]-rates[-1],5))
    if pair!='mw':errors[key].append(rates[0]-rates[1:])
for key,x in errors.items():
 if len(x)==10:print(key,'RMS linear retarded coupled',np.mean(np.array(x)**2,0)**.5)
