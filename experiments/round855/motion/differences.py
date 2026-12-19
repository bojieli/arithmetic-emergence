"""Post-specification check on path-dependent phase changes."""
from score import *
def project(y):
    return y.reshape(-1,25,5)@(np.exp(4j*np.pi*np.arange(5)/5)/5)
def gradient(bank,z,eps=.05):
    q=project(vol.sample(bank,z))
    dq=(project(vol.sample(bank,z+eps))-project(vol.sample(bank,z-eps)))/(2*eps)
    return np.sum((q.conj()*dq).imag,axis=1)/np.sum(abs(q)**2,axis=1)
def on_path(m,g):
    base=current(m,g)
    a=np.loadtxt(str(base)+'.txt')
    bank=open_bank(str(base)+'.npy')
    orig=series(a[:,1],vol.sample(bank,a[:,1]))
    x,w=np.polynomial.legendre.leggauss(5)
    delta={}
    for tag,col in vol.columns.items():
        if tag=='axis':continue
        tr=a[:,col]
        dz=tr-a[:,1]
        p=series(tr,vol.sample(bank,tr))
        spatial=sum(weight*gradient(bank,a[:,1]+.5*(1+s)*dz)for s,weight in zip(x,w))*.5*dz
        for lo in windows:
            diff=np.column_stack([dz,p[1]-orig[1],p[2]-orig[2],p[3]-orig[3],spatial])
            sl=slice(lo,241-lo)
            tt=t[sl]-120
            B=np.column_stack([np.ones_like(tt),tt,tt*tt])
            # Use same linear measurement on each term. No frequency-dependent nuisance.
            delta[tag,lo]=np.linalg.lstsq(B,diff[sl],rcond=None)[0][2]
    return delta
def diagnostic(m):
    plus,minus=(on_path(m,g)for g in sgn)
    for (tag,lo),z in plus.items():
        d=(z-minus[tag,lo])/.0006
        ax=regress(axis(m,'0'),lo)
        v=ax['v']
        w=regress(axis('0','0'),lo)['w']
        ratio=np.sqrt(1-(v/U)**2)
        den=w*v*ratio
        yield dict(k=m,tr=tag,lo=lo,relAccel=2*d[0]/(v*v-U*U),tangent=d[0]/(v*v-U*U),
            relH=d[1]/den,relC=d[2]/den,relQ=d[3]/den,relSpatial=d[4]/den)
if __name__=='__main__':
    rows=[]
    for m in tags:
        if all(Path(str(current(m,g))+s).is_file()for g in sgn for s in ['.txt','.npy']):
            rows.extend(diagnostic(m))
    vol.write('differences.csv',rows)
    for r in rows:
        if r['tr'].startswith('K'):print(*list(r.values())[:3],*(round(v,6)for v in list(r.values())[3:]))
