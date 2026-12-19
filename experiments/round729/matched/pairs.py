from pathlib import Path
import sys,csv,numpy as np
sys.path.insert(0,'../../round727/flying')
from score import mass,c,read,theory,x
def verify():
    E=set()
    for i in range(4):
        rows=Path(f'lane{i}.txt').read_text().splitlines()
        for row in rows:E.add(Path(f'data{i}')/('_'.join(row.split())+'.dat'))
        assert Path(f'lane{i}.log').read_text().strip().endswith('DONE')
    assert set(Path('.').glob('data[0-3]/*.dat'))==E
    print('verified',len(E))
def run():
    ver={}
    for path in sorted(Path('.').glob('data[0-3]/*.dat')):
        m,k,h,q,w,dt=map(float,path.stem.split('_'))
        y=np.fromfile(path,np.complex128).reshape(81,250)
        assert np.isfinite(y).all()
        assert np.max(abs(y[0]-1.e-5*np.exp(-.5*(x/w)**2-1j*q*x)))<1.e-16
        r=round(q/mass[k],3)
        assert np.isclose(r*mass[k],q)
        ver[int(m),int(k),h,r,dt]=read(y),theory(k,q,w)
    with open('pairs.csv','w') as f:
        out=csv.writer(f)
        out.writerow('medium k h winding_mass dt_h v rate dv_half dr_half min_amp power ratio geom finite v_finite rate_finite dv_uniform dr_uniform delta_v_step delta_rate_step delta_v_k1_k2 delta_ratio_k1_k2'.split())
        for (m,k,h,r,dt),(a,b) in sorted(ver.items()):
            rest,exactrest=ver[m,k,h,0,dt]
            u=ver[2,k,h,r,dt][0]
            e=ver[m,k,h,r,.5][0]
            a1,a2=[ver[m,j,h,r,dt][0] for j in [1,2]]
            f1,f2=[ver[m,j,h,0,dt][0] for j in [1,2]]
            out.writerow([m,k,h,r,dt,*a[:2],a[2]-a[3],a[4]-a[5],*a[7:9],a[1]/rest[1],np.sqrt(1-(a[0]/c)**2),b[1]/exactrest[1],*b[:2],*(a-u)[:2],*(a-e)[:2],a1[0]-a2[0],a1[1]/f1[1]-a2[1]/f2[1]])
    d=np.genfromtxt('pairs.csv',names=True,delimiter=',')
    for m in [0,1,2]:
        for h in [.016,.008,.004]:
            for dt in [.5,.25]:
                z=d[(d['medium']==m)&(d['h']==h)&(d['dt_h']==dt)]
                if not len(z):continue
                print(m,h,dt,'power',min(z['power']),'max |dv,dr| half and vs uniform and step control',*[round(max(abs(z[key])),8) for key in ['dv_half','dr_half','dv_uniform','dr_uniform','delta_v_step','delta_rate_step']],'max ratio error geom and finite',*[round(max(abs(z['ratio']-z[key])),8) for key in ['geom','finite']])
    for m in (0,2):
        z=d[(d['medium']==m)&(d['h']==.004)&(d['dt_h']==.25)]
        for row in z:
            print(m,*[round(row[key],8) for key in ['k','winding_mass','v','rate','ratio','geom','finite','v_finite','rate_finite','delta_v_k1_k2','delta_ratio_k1_k2']])
if __name__=='__main__':verify();run()
