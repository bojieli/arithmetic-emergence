from decimal import Decimal as D,getcontext
from costs import quartets
from direct import refine,jobs
import csv,math
getcontext().prec=170
data={}
with open('direct.csv') as f:
 for r in csv.DictReader(f):
    key=int(r['N']),int(r['label']),int(r['j']),format(D(r['dt']),'f').lstrip('0'),int(r['digits'])
    data[key]=D(r['eps'])
assert set(data)==set(jobs())
errs=[]
print('N k pred j10_eps p9 p13 p13_halfdt max_peak_dt_err')
for N in range(11,20,2):
 for k in range(1,N//2+1):
    get=lambda j,t='.05',p=140:data[N,k,j,t,p]
    ratio=lambda j,t='.05':math.log2(get(j,t)/get(j+1,t))
    p=quartets(N,k)[0]-2
    print(N,k,p,f'{get(10):.8g}',f'{ratio(9):.8f}',end=' ')
    if (N,k) in refine:
        print(f'{ratio(13):.8f}',f'{ratio(13,".025"):.8f}',f'{max(abs(get(j)/get(j,".025")-1) for j in (13,14)):.4g}')
        errs.extend([abs(ratio(13,t)-p) for t in ('.05','.025')])
    else:
        print()
        errs.append(abs(ratio(9)-p))
    if (N,k) in [(19,1),(19,7)]:
        dp=abs(get(14)/get(14,p=170)-1)
        print('  precision',f'{dp:.6g}','eps14',f'{get(14):.9g}')
        assert dp<D('1e-12')
print('max power error',max(errs))
assert max(errs)<.1
