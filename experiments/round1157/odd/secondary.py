from sites import *
import inspect
# Change the launch alone. The charge still includes all positive labels.
source=inspect.getsource(run).replace('n=omega(K)','n=omega(2)').replace('k*K%N','k*2%N').replace('K*n*b*b','2*n*b*b')
exec(source.replace('def run(','def second('))
source=inspect.getsource(run).replace('coeff=dt*dt','v=[D(0)]*N\n    coeff=dt*dt').replace('assert abs(cur/J0-1)','assert abs(cur/J0)').replace('cur/initial-1','cur/J0').replace('check/(N*N*dt)/cur-1','(check/(N*N*dt)-cur)/J0')
exec(source.replace('def run(','def still('))
for N in [5,7,9]:
 for h in [1,2]:
    v=[second((N,h,'.1',j,'.05',80))['eps'] for j in [10,11,12]]
    exp=2**((N-3)//2)
    a,b=v[0]/v[1],v[1]/v[2]
    u=still((N,h,'0',12,'.05',80))['eps']
    print(N,h,'second peak',f'{v[2]:.10g}','ratios',f'{a:.8f}',f'{b:.8f}','reflection abs',u)
    assert max(abs(a/exp-1),abs(b/exp-1))<D('.02')
    assert u<D('1e-50')
