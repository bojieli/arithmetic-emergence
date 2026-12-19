from reference import *
from scipy.interpolate import make_interp_spline
def main():
    rng=np.random.default_rng(674)
    params=json.load(open(P/'sealed.json'))['cases']
    rates=list(csv.DictReader(open(P/'scores.csv')))[:5]
    m=Reference(True)
    tests=[]
    for i,c in enumerate(params):
        t=rng.uniform(0,120);step=rng.uniform(.8,1.25);g=rng.uniform(.8,1.2)
        raw=np.load(P/f'data/spatial_case{i}.npz')['raw']
        idx=np.arange(289);q=idx-144
        eta=np.random.default_rng(674+i).normal(size=(289,3))
        for k,shift,split,noise in [(3,0,0,0),(5,0,0,0),(7,0,0,0),(1,0,0,0),(3,1e-4,0,0),(3,1e-3,0,0),(3,0,1e-4,0),(3,0,1e-3,0),(3,0,0,1e-7),(3,0,0,1e-6),(3,0,0,1e-5)]:
            z=make_interp_spline(np.arange(481),raw,k=k)(t+step*idx+shift*(q**2-144**2)/288)*g
            x=z[:,[0,2,3]]*[1-split,1+split,1]+noise*eta
            a,h,d,b,L,R,y,p,om,ratio=m.predict(x)
            v=[a-t,1e6*(h/step-1),b-g,d-c['distance'],max(abs(L-complex(*c['left'])),abs(R-complex(*c['right']))),y-float(rates[i]['trueY']),p-float(rates[i]['trueBias']),1e6*(om/fit(z[:,1])-1)]
            tests.append([i,k,shift,split,noise,*v])
    for r in tests[:11]:
        e=abs(np.array([p[5:] for p in tests if p[1:5]==r[1:5]]))
        print(r[1:5],np.round(e.max(0),7),'passes',sum(np.all(e[:,:7]<[.05,100,.02,1,.02,.025,.025],axis=1)))
    with open('stress.csv','w') as f:
        out=csv.writer(f);out.writerow('case degree warp gain_split noise offset interval_ppm gain D amplitude timing correction withheld_ppm'.split());out.writerows(tests)
if __name__=='__main__':main()
