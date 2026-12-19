from score import *
from scipy.special import eval_legendre,eval_jacobi
from numpy.polynomial.legendre import leggauss
def drive_test():
 z,w=leggauss(12)
 for l in [1,3,5,7,9]:
  worst=0.
  for t in [0,225,227.3,279,300,371,375,440,720]:
   for r in [1,3,23,52,83,127,300,600]:
    nodes=np.unique(np.clip([-1,(225-t)/r,(375-t)/r,1],-1,1))
    a=b=0
    for lo,hi in zip(nodes[:-1],nodes[1:]):
     mu=.5*(hi+lo+z*(hi-lo))
     u=np.clip((t+r*mu-225)/150,0,1)
     a+=.5*(hi-lo)*np.sum(w*eval_legendre(l,mu)*u**3*(10+u*(-15+6*u)))
     if l>=3 and np.max(u)>0 and np.min(u)<1:
      b+=.5*(hi-lo)*np.sum(w*eval_jacobi(l-3,3,3,mu)*(1-mu**2)**3*(1-6*u+6*u**2))
    a*=-(2*l+1)*.5
    if l==1:
     def AH(x):
      u=np.clip((x-225)/150,0,1)
      return (150*u**4*(2.5+u*(-3+u))+max(0,x-375),150**2*u**5*(.5+u*(-.5+u/7))+.5*max(0,x-375)*(x-225))
     A,H=AH(t+r);C,E=AH(t-r)
     b=-1.5*(A+C-(H-E)/r)/r
    else:b*=-(2*l+1)/(16*l*(l-1)*(l-2))*60*(r/150)**3
    worst=max(worst,abs(a-b))
  print('projection ℓ, max error vs direct Gauss',l,worst)
def main():
 drive_test()
 for tag in ['weak','mixed','pure']:
  print('sensitivity',tag,'added order on dipole, normalized speed, high err, monopole shift')
  for folder in ['.','high','l5','l7','l9']:
   p=Path(folder)/f'{tag}_1.0_0.125_720.npz'
   q=list(rows(p))[8]
   print(folder,*np.round([q[k] for k in ['v','high_err','m']],10))
 print('high tag h dt T R lo hi v raw speedstd x680 lag low_rate low_err high_rate high_err')
 for p in sorted(Path('high').glob('*.npz')):
  for q in rows(p):
   if q['it']!=6 or q['R']!=36 and q['lo']!=480 or q['hi']==580:continue
   if q['lo'] not in [480,900,1300]:continue
   print('high',q['tag'],*[round(q[k],8) for k in 'h dt T R lo hi v raw speedstd x680 lag low_rate low_err high_rate high_err'.split()])
if __name__=='__main__':main()
