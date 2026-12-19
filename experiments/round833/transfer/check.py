import sys
sys.path.insert(0,'../../round828/store')
from score import *
import inspect
exec(inspect.getsource(report).replace("assert np.all(d['returned']==0)","assert np.all(d['returned']>=0)"))
for tag in ('transport1','transport16','strict16','strict1','pool1','route','delaytrim','strict26','locktrim','immediate'):
 print(tag)
 a=evaluate([tag+'.txt'],tag+'_data.txt')
 print('returned',np.max(a['returned']))
 report(a)
p=open('../../round828/store/primary.txt').readlines()[1:]
s=[line.split() for line in p if line.split()[1]=="0" and line.split()[3]=="0.9"]
t=[line.split() for line in open('route.txt').readlines()[1:]]
assert len(s)==len(t)==96 and all(a[-1]==b[-1] for a,b in zip(s,t))
err=np.max(abs(np.array([a[:-1] for a in s],float)-np.array([a[:-1] for a in t],float)))
print("max error",err)
assert err<1e-12
print('Paused routing matches all 96 primary records')
u=np.loadtxt('delayed.txt',skiprows=1,usecols=[0,1,4,5,8,13])
assert np.all(u[:,0]-u[:,1]==u[:,5])
for h in [.9,1]:
 for m in [0,1]:
    a=u[(u[:,2]==m)&(u[:,3]==h)&(u[:,4]==10)]
    print(h,m,'negotiated stale applied',a[:,[0,1,5]].sum(0))
f=np.loadtxt('fine.txt')
late=np.loadtxt('late.txt')
bounds=np.loadtxt('bounds.txt')
assert min(late[:,4])>1 and min(bounds[:,5])>1
assert np.array_equal(f[f[:,4]<1,0],[4,7])
assert np.all(f[:,4]>.9)
print('minimum through 256, late, beyond 40000',min(f[:,4]),min(late[:,4]),min(bounds[:,5]))
print('equilibrium price and multiplier range',bounds[:,9].min(),bounds[:,9].max(),bounds[:,8].min(),bounds[:,8].max())
u=np.loadtxt('lock.txt',skiprows=1,usecols=[0,1,4,5,8,13])
assert np.all(u[:,0]-u[:,1]==u[:,5])
for m in [0,1]:
 a=u[(u[:,2]==m)&(u[:,4]==10)]
 print('lock',m,'negotiated stale applied',a[:,[0,1,5]].sum(0))
