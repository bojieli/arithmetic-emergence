import numpy as np,csv
from pathlib import Path
def metrics(p,x,t):
    cross=np.where(abs(p)>1e-7)[0]
    return [np.max(abs(p)),np.max(abs(x)),np.linalg.norm(p-x)/np.linalg.norm(x),np.max(abs(p-x))/np.max(abs(x)),np.dot(p,x)/(np.linalg.norm(p)*np.linalg.norm(x)),t[cross[0]] if len(cross) else np.nan,t[np.argmax(abs(p))],t[np.argmax(abs(x))]]
with open('scores.csv','w') as out:
 w=csv.writer(out);w.writerow('D h model predicted measured rel_l2 rel_max cosine crosses1e7 predicted_time measured_time'.split())
 for D in [100,180,280]:
    for h in ['.2','.1','.05']:
        txt=f'{D}_{h}.txt'
        Y=np.loadtxt('../../round710/relay/'+txt)
        born=np.loadtxt('data/b_'+txt)
        t=born[:,0];K=t>=D
        b,p,m=Y[:len(t),1:].reshape(len(t),5,3).transpose(2,0,1)
        z=(p+m)/2-b
        k=born[:,1]*.03**3
        full=z[:,0];halfA=4*z[:,1];halfB=2*z[:,2]
        extrap=(4*halfB-full)/3
        both=extrap+(4/3)*(halfA-full)
        for name,x in [('full',full),('halfA',halfA),('halfB',halfB),('extraB',extrap),('both',both)]:
            w.writerow([D,h,name,*metrics(k[K],x[K],t[K])])
        print('null',D,h,*(np.max(abs(item)) for item in [born[:,4]*.03**3,born[:,5]*.03,z[:,3],z[:,4],k[t<D-8]]))
        file=Path('data/n_'+txt)
        if file.exists():
            M=np.loadtxt(file)
            for l,(name,x,rate) in enumerate([('full',full,1),('halfA',halfA,4),('halfB',halfB,2)]):
                w.writerow([D,h,'transfer_'+name,*metrics(M[K,1+l]*rate,x[K],t[K])])
