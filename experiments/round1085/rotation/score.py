"""R1085 rotation experiment, also reproduces archived R1021 and R1014 comparisons."""
import sys,io,contextlib
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
sys.path.insert(0,'../../round1000/time')
from evaluate import slope,center,mode,demod,c,run
laws=('rest','plus','minus')
radii=(28,36,42)
original={'A':'../../round1014/location','B':'../../round985/finewalk'}
limits=np.array([3.598,1.148])
def base(folder,law,h):
    return str(Path(folder)/f'{law}_p200_{h}_720_2')
def complete(folder,h):
    return all(Path(base(folder,law,h)+'.txt').exists() for law in laws)
def load(folder,h):
    rows=[]
    for law in laws:
        f=base(folder,law,h)
        d=np.loadtxt(f+'.txt').reshape(721,2,3,10)
        np.testing.assert_array_equal(d[:,0,:,2],np.tile(radii,(721,1)))
        np.testing.assert_array_equal(d[:,0,1,0],np.arange(721))
        assert np.isfinite(d).all()
        d=d[:,0]
        z=mode(np.load(f+'.npy')[:,1])
        overlap=np.r_[0,np.cumsum(np.angle((z[1:]*z[:-1].conj()).sum(1)))]
        assert abs(d[:,1,6]-overlap).max()<1.e-8
        proj=np.unwrap(np.angle(z@z[0].conj()))
        if Path(f+'.centers.npy').is_file():vol=np.load(f+'.centers.npy')
        else:
            v=np.load(f+'.vol.npy',mmap_mode='r')
            vol=np.array([center(v,R,2) for R in radii])
        assert vol.shape==(3,721) and np.isfinite(vol).all()
        rows.append((d,proj,vol))
    return rows
def read(rows,j,vol):
    def get(row):
        d,proj,xyz=row
        ph=d[:,j,6]
        x=xyz[j] if vol else d[:,j,3]
        return slope(demod(x/c,ph)[0]),[ph,proj]
    u,ref=get(rows[0])
    t=np.arange(721)
    def one(row):
        v,b=get(row)
        p=1e6*(np.sqrt((1-v*v)/(1-u*u))-1)
        r=np.array([1e6*slope(CubicSpline(a,t,extrapolate=False)(y)-t) for a,y in zip(ref,b)])
        return np.r_[v-u,p,r,r-p]
    plus,minus=map(one,rows[1:])
    odd=(plus-minus)/2
    even=(plus+minus)/2
    result=np.r_[u,odd[0],even[0],odd[4:],even[4:],odd[2:4],even[2:4]]
    assert np.isfinite(result).all()
    return result
def measure(folder,h,check=False):
    rows=load(folder,h)
    scores={}
    for j in (1,0,2):
        for vol in (False,True):
            x=read(rows,j,vol)
            key=('volume' if vol else 'axis')+str(radii[j])
            if check:
                with contextlib.redirect_stdout(io.StringIO()):
                    o,e=run(folder,h=h,j=j,vol=vol)
                np.testing.assert_allclose(x[1:],np.r_[o[0],e[0],o[4:],e[4:],o[2:4],e[2:4]],rtol=0,atol=1.e-9)
            scores[key]=x
    return scores
def printrow(tag,r):
    print(tag,*[f'{x:+.10f}' if i<3 else f'{x:+.6f}' for i,x in enumerate(r)])
def compare(a,b):
    for key in a:
        print(key)
        delta={}
        for site in a[key]:
            x=a[key][site]
            printrow(site+' base',x)
            if site not in b[key]:continue
            y=b[key][site]
            delta[site]=y-x
            printrow(site+' rotated',y)
            printrow(site+' change',y-x)
            print(site,'absolute rest change %',100*abs((y[0]-x[0])/x[0]))
            if site=='B':
                print('B rotation within limits',abs(delta[site][3:5])<limits,'primary' if key=='axis36' else 'sensitivity')
        for tag,dat in [('base site B-A',a[key]),('rotated site B-A',b[key]),('rotation transfer B-A',delta)]:
            if len(dat)<2:continue
            diff=dat['B']-dat['A']
            printrow(tag,diff)
            if dat is delta:print('transfer within 2 ppm',abs(diff[3:5])<2,'primary' if key=='axis36' else 'sensitivity')
def main(validate):
    print('columns rest drift, odd speed, even relative speed, LAB RESIDUAL ppm odd overlap/projection, even overlap/projection, RAW ppm odd overlap/projection, even overlap/projection')
    print('Projected phase always R36. Changes are rotated minus original. Predicted rate uses lab speed ratio including rest drift.')
    old={s:measure(p,'.02',validate) for s,p in original.items()}
    new={}
    if validate:
        coarse=measure('../../round990/offset','.04',True)
        rot=measure('../../round1021/phase','.04',True)
        for key in old['A']:
            printrow('R1021 coarse change '+key,rot[key]-coarse[key])
        np.testing.assert_allclose((rot['axis36']-coarse['axis36'])[3:5],[-7.19645737,-2.29615129],atol=1e-7)
        np.testing.assert_allclose((rot['volume36']-coarse['volume36'])[3:5],[-6.982,-2.082],atol=.00051)
        np.testing.assert_allclose((old['B']['axis36']-old['A']['axis36'])[3:5],[4.71172346,6.84302727],atol=1e-7)
        print('Archived R1000 cross-checks, R1021 and R1014 passed')
    else:
        for site in original:
            if complete(site,'.02'):new[site]=measure(site,'.02')
            else:print(site,'pending, no partial score')
    def index(data):
        return {k:{s:y[k] for s,y in data.items()} for k in old['A']}
    compare(index(old),index(new))
if __name__=='__main__':main('--validate' in sys.argv)
