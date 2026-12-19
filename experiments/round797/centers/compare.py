from pathlib import Path
import numpy as np
from scipy.linalg import qr
from scipy.ndimage import gaussian_filter1d
from collections import defaultdict
c=.712768189823743
Q=.8879636367810232
t=np.arange(761)
def core(y,phase,start,kind,D):
    stop=740 if kind=='smooth' else 760
    sl=slice(start,stop+1)
    u=np.linspace(-1,1,stop-start+1)
    P=np.polynomial.legendre.legvander(u,2)
    X=P
    a=2*c**3*Q/(D-y)**2
    integral=lambda x:np.cumsum(x)-.5*(x+x[0])
    gauge=integral(integral(a))
    if kind in ('phase','fixed','multi'):
        arg=2*(.407*t[sl] if kind=='fixed' else phase[sl])
        if kind=='multi':arg=np.polyval(np.polyfit(u,arg,3),u)
        for n in range(1,3 if kind=='multi' else 2):
            X=np.column_stack((X,np.sin(n*arg)[:,None]*P,np.cos(n*arg)[:,None]*P))
    if kind=='smooth':y,gauge=[gaussian_filter1d(v,5)for v in [y,gauge]]
    q,r=qr(X,mode='economic')
    v=q.T@y[sl]
    coeff=np.linalg.solve(r,v)
    acc=coeff[2]*12/(stop-start)**2
    ratio=coeff[2]/np.linalg.solve(r,q.T@gauge[sl])[2]
    return [acc*1e6,ratio,np.mean((y[sl]-q@v)**2)**.5,np.hypot(coeff[3],coeff[6])if X.shape[1]>3 else np.nan]
def measure(f):
    law,job,h,T,dr=f.stem.split('_')
    D=int(job[4:]);dr=int(dr)
    vol=np.loadtxt(f).reshape(761,2,3,10)
    assert np.all(vol[:,:,:,0]==t[:,None,None]) and np.all(vol[:,:,:,2]==[32,40,44]) and np.isfinite(vol).all()
    assert np.all(vol[:,:,:,9]==vol[:,:,0:1,9])
    phase=None
    data={}
    if dr==2 and law!='uniform':
        R=dict(tour=769,rotor=770,xy=771)[law]
        x=np.loadtxt(f'../../round{R}/distances/tour_{job}_.04_760_2.txt').reshape(761,2,3,8)
        phase=x[:,:,1,6].mean(axis=1)
        for j,R in enumerate([28,36,42]):data['axis',R]=x[:,0,j,3]-x[:,1,j,3]
    data['box',48]=vol[:,0,0,9]-vol[:,1,0,9]
    for j,R in enumerate([32,40,44]):
        for k,label in [(3,'pos'),(6,'both')]:
            data[label,R]=vol[:,0,j,k]-vol[:,1,j,k]
    rows={}
    for lo in [560,600]:
        for kind in (['phase','multi'] if phase is not None else [])+['fixed','bare','smooth']:
            m={k:core(y,phase,lo,kind,D)for k,y in data.items()}
            for (label,R),res in m.items():
                print(law,D,dr,lo,kind,label,R,*res)
            rows[lo,kind]=m
    return (law,D,dr),rows,vol
if __name__=='__main__':
 import contextlib
 with open('full.txt','w')as out,contextlib.redirect_stdout(out):
    print('law D dr start mode type aperture accelMicro Koverc2 rms amp2')
    data={}
    for root in [789,790]:
        for f in sorted(Path(f'../../round{root}/volume').glob('*_pair*_.04_760_*.txt')):
            k,rows,vol=measure(f)
            data[k]=rows,vol
 for (law,D,dr),(rows,vol)in data.items():
    print(law,D,dr)
    for (lo,mode),m in rows.items():
        def A(key):return m.get(key,[np.nan])[0]
        def spread(label):return 100*np.ptp([v[0]for k,v in m.items() if k[0]==label])/A((label,40))
        axis=A(('axis',36));p=A(('pos',40));b=A(('both',40));box=A(('box',48))
        print(lo,mode,'axis box P B %P/axis %B/P %spreadP %spreadB Kp Kb',*(f'{x:.7f}' for x in [axis,box,p,b,100*(p/axis-1),100*(b/p-1),spread('pos'),spread('both'),m['pos',40][1],m['both',40][1]]))
    for col in [4,7]:
        print('end power,width',col,vol[-1,:,:,col:col+2].mean(0)/vol[0,:,:,col:col+2].mean(0))
 for dr in [2,1]:
    for D in [200,320]:
        if not all((a,D,dr)in data for a in ['tour','xy']):continue
        for k,m in data['xy',D,dr][0].items():
            n=data['tour',D,dr][0][k]
            print('xy/tour',D,dr,*k,'P B ratios',*(m[L,40][0]/n[L,40][0]for L in ['pos','both']))
