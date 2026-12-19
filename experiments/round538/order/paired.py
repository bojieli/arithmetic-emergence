from pathlib import Path
import numpy as np,csv
old=Path('../../round535/order/infer.py').read_text().split("with open('orders.csv'")[0]
def record(x,perm,kind,grad,times,noise,center,i,status):
    # The decision itself sees x only, with rows as provided in the shuffle.
    d=(np.roll(x,1,axis=0)-np.roll(x,-1,axis=0))**2
    def guess(n):
        scores=d[:,np.arange(n)*(625//n)].sum(axis=1)
        return int(scores.argmax())
    aligned=(perm[d.argmax(axis=0)]==1).mean()
    out.append([kind,grad,times,noise,center,i,status,*[int(perm[guess(n)]==1) for n in [625,25,5,1]],aligned])
out=[]
assert old.count('tests.append([status')==1
exec(old.replace('tests.append([status','record(x,perm,kind,grad,times,noise,center,i,status);tests.append([status'))
with open('../../round535/order/orders.csv') as file:
    historic=list(csv.DictReader(file))
assert len(historic)==len(out)==1920
assert all(a['status']==b[6] for a,b in zip(historic,out))
with open('paired.csv','w') as file:
    wri=csv.writer(file)
    wri.writerow('kind grad times noise center trial status all n25 n5 first scalar_mean'.split())
    wri.writerows(out)
for kind in ['mixed','wave']:
    for times in [1,10]:
        for noise in [0.,1.e-5]:
            sel=[v for v in out if v[0]==kind and v[2]==times and v[3]==noise]
            y=np.array([v[7:] for v in sel])
            dyn=np.array([v[6]=='single' for v in sel])
            print('panel',kind,times,noise,len(sel),'R535, distance hits 625/25/5/1, expected random scalar count, dynamic-only, distance-only',sum(dyn),*y.sum(axis=0),sum(dyn&(y[:,0]==0)),sum(~dyn&(y[:,0]==1)))
