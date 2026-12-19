import sys
sys.path.insert(0,'../../round855/motion')
from score import *
z=np.arange(-360,361)*.5
r=2*np.arange(38)
def track(e,initial,R):
 x=initial.copy()
 for i in range(6):
  d=np.hypot(r[None,:,None],z[None,None,:]-x[:,None,None])
  w=(e*np.clip((R-d)/4,0,1)).sum(1)
  assert (w.sum(1)>0).all()
  old=x
  x=(w@z)/w.sum(1)
 return x,abs(x-old).max()
def load(g):
 p=prefix('.48',g)
 a=np.loadtxt(p+'.txt')
 assert abs(a-np.loadtxt(control('.48',g))).max()<1e-7
 e=np.load(p+'.npy')
 assert e.shape==(241,38,721)
 folder='847/volume' if g=='0' else '855/motion'
 bank=open_bank('../../round'+folder+'/'+p+'.npy')
 return a,e,bank
def main():
 raw={g:load(g) for g in ['0']+sgn}
 rest=axis('0','0')
 for R in [55,40,65]:
  for sub in [False,True]:
   data=[rest]
   for g,(a,e,bank) in raw.items():
    base=.5*float(g)**2*.5080384924246152*2*np.pi*np.where(r==0,.25,r)[:,None]
    x,dx=track(e-base*sub,a[:,1],R)
    print(R,sub,g,'last iterate change',dx,'shift',abs(x-a[:,1]).max())
    data.append(series(x,vol.sample(bank,x)))
   for lo in windows:
    q=metrics(*(regress(v,lo) for v in data))
    print(R,sub,lo,*[f'{k}={q[k]:.8g}' for k in ['v','accErr','aPlainErr','rateErr','phaseErr','cCausalErr','valid','joint']])
if __name__=='__main__':
 try:main()
 except FileNotFoundError as e:print('pending',e)
