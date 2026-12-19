import sys,numpy as np
sys.path.insert(0,'../../round815/disorder')
from ensemble import fast,T,idx,N,c
ref={}
for line in open('../../round819/relax/paths.txt').readlines()[1:]:
 t=line.split()
 if list(map(int,t[2:6]))==[6,0,0,0] and t[0]=='125':ref[int(t[1])]=t[-1]
def evaluate(files,dest='data.txt'):
 with open(dest,'w') as out:
    for i,src in enumerate(files):
        with open(src) as f:
            head=next(f)
            if i==0:print(*head.split()[:-1],'gap distinct Wrms Wmax allMax speciesMax',file=out)
            for line in f:
                t=line.split()
                p=np.frombuffer(bytes.fromhex(t[-1]),'u1')
                if t[11]=='0':assert ref[int(t[0])]==t[-1]
                assert len(p)==N and (idx[:,p]==np.roll(p,-1)).any(0).all()
                v=1/(1/T[p]).mean(0);K=v.mean()
                assert abs(float(t[-2])-K)<1e-13
                a=fast(v)
                print(*t[:-1],K/(c*c)-1,len(set(p)),a[3],a[4],a[9],a[11],file=out)
 return np.genfromtxt(dest,names=True)
def report(d):
 print('entries',len(d),'maximum accounting and strain error',max(d['maxerr']),max(d['strain']))
 assert np.all(d['least']>=0) and np.all(d['heat']>=0)
 assert max(abs(d['initial']-d['E']-d['cash']-d['heat']))<1e-10
 assert np.all(d['requested']==d['accepted']+d['broke'])
 assert np.all(d['returned']==0)
 print('eq ticks width eta mode, medians (attempts proposed broke accepted uphill work dissipation remaining_store heat Kgap distinct Wrms allMax), total uphill/accepted, W<1%, Wmax_all<1%, improved K/W/both vs start, improved K/W/both vs neutral')
 def check(a,b):
    assert np.array_equal(a['seed'],b['seed'])
    k=a['K']<b['K']-1e-13
    w=a['Wrms']<b['Wrms']-1e-13
    return [sum(k),sum(w),sum(k&w)]
 for e,n,r,h in sorted(set(zip(d['eq'],d['ticks'],d['window'],d['eta']))):
    part=d[(d['eq']==e)&(d['ticks']==n)&(d['window']==r)&(d['eta']==h)]
    init=part[(part['sensor']==0)&(part['sweep']==0)]
    base=part[(part['sensor']==0)&(part['sweep']==10)]
    for mode in [0,1]:
        z=part[(part['sensor']==mode)&(part['sweep']==10)]
        assert len(z)==16
        vals=[np.median(z[x]) for x in 'attempts requested broke accepted uphill spent diss cash heat gap distinct Wrms allMax'.split()]
        print(int(e),int(n),int(r),h,mode,*('%.6g'%x for x in vals),int(z['uphill'].sum()),int(z['accepted'].sum()),sum(z['Wrms']<.01),sum(z['allMax']<.01),*check(z,init),*check(z,base))
if __name__=='__main__':report(evaluate(sys.argv[1:]))
