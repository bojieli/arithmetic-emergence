from pathlib import Path
import sys
sys.path.insert(0,'../../round950/age')
import ages
from integrate import *
T=np.arange(1081)
E=.0031655
tag={'l':'weak','m':'mixed','p':'pure'}
mesh='0.5_0.04_4'
def state(q,m):
    return np.load(f'fields_{tag[q]}_{m}.npz')
@lru_cache(None)
def unit(m):
    return coord(state('l',m)['a'])
def stats(z):
    out=[]
    for i,j in [(740,900),(900,1072)]:
        x=T[i:j+1];y=z[i:j+1];out.append(np.r_[y.mean(0),np.polyfit(x,y,1)[0]])
    return np.array(out)
def predict(q,m=mesh,d=.0001):
    z=state(q,m)
    a,p,y=z['a'],z['p'],z['y']
    cal={q:(phase(a,'project'),np.column_stack([unit(m),V.features(a)[:,1:]]))}
    def read(x):return np.column_stack([V.phase(x),emit(x,q,cal,coeff)])
    f=read(a)
    # Use calibrated inverse splines over phase rather than subtracting near-equal large ages.
    def delta(x):return read(x)-f
    dp,dm=delta(a+d*p),delta(a-d*p)
    dy=(delta(a+1e-7*y)-delta(a-1e-7*y))/(2e-7)
    s=np.array([CubicSpline(u,T)(u,1)for u in f.T]).T
    ss=np.array([CubicSpline(u,T)(u,2)for u in f.T]).T
    first=(dp-dm)/(2*d)
    gain=dy*s*E**2*1e6
    quadratic=((dp+dm)/(2*d*d)*s+.5*ss*first**2)*E**2*1e6
    return first*s*E*1e6,gain+quadratic,gain,quadratic
def actual(q):
    rows=[]
    for law in ['pair','inverse']:
        f=ages.path('938/triple/'+law,q,1080,0)
        a=np.load(f)
        z=np.loadtxt(f.with_suffix('.txt')).reshape(1081,2,3,10)
        assert abs(z[:,0,:,3]).max()<1e-5
        print('max site diff',q,law,np.max(abs(a[:,1]-a[:,0])))
        r=CubicSpline(V.phase(iso(q,0)),T)(V.phase(a[:,0]))
        rows.append(np.column_stack([(r-T)*1e6,ages.read_age(a[:,0],q,0)]))
    x,y=rows
    return (x-y)/2,(x+y)/2
def main(mode,qs):
    summary=[]
    for q in qs:
        print('species',q,'rows windows, columns age mean, slope ppm, each overlap raw corrected')
        model=predict(q)
        for k,v in zip(['odd','even','field','readout'],model):print(k,stats(v).round(5))
        alt=predict(q,d=.00005)
        print('step halving even difference',stats(model[1]-alt[1]).round(6))
        if mode=='grid':
            for i in range(1,5):print(i,stats(predict(q,f'1.0_0.0625_{i}')[1]).round(5))
        if mode=='measure':
            obs=actual(q)
            summary.append([stats(obs[1]),stats(obs[1]-model[1])])
            for label,x,y in zip(['odd','even'],obs,model):
                print('observed',label,stats(x).round(5))
                print('obs-model',label,stats(x-y).round(5))
                for l,r in [(155,707),(740,1072)]:
                    print('RMS',label,l,'observed / error',np.mean(np.stack([x,y-x])[:,l:r+1]**2,axis=1)**.5)
    if summary:
        print('RMS across species and windows obs vs zero then obs-model',np.mean(np.square(summary),axis=(0,2))**.5)
if __name__=='__main__':main(*sys.argv[1:])
