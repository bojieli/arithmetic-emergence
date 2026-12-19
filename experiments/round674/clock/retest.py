from flexible import *
def main():
    params=json.load(open(P/'sealed.json'))['cases']
    rates=list(csv.DictReader(open(P/'scores.csv')))[:5]
    m=Reference(True)
    tests=[]
    for seed in (674,1674):
        rng=np.random.default_rng(seed)
        for i,c in enumerate(params):
            t=rng.uniform(0,120);step=rng.uniform(.8,1.25);g=rng.uniform(.8,1.2)
            raw=np.load(P/f'data/spatial_case{i}.npz')['raw']
            idx=np.arange(289);q=idx-144
            r=np.random.default_rng(seed+i+3312)
            eta=r.normal(size=(289,3))
            split=r.uniform(-.001,.001,2)
            w=r.uniform(-.001,.001)
            for tag,drift,gl,gr,noise,extra in [('base',0,0,0,0,0),('small',1e-4,1e-4,-1e-4,0,0),('joint',w,*split,1e-6,0),('extra',w,*split,1e-6,.001)]:
                z=CubicSpline(np.arange(481),raw)(t+step*idx+drift*(q*q-144**2)/288+extra*np.sin(idx*2*np.pi/288))*g
                x=z[:,[0,2,3]]*[1+gl,1+gr,1]+noise*eta
                a,h,d,b,L,R,y,p,om,ratio,s1,s2=m.predict(x)
                v=[a-t,1e6*(h/step-1),b-g,d-c['distance'],max(abs(L-complex(*c['left'])),abs(R-complex(*c['right']))),y-float(rates[i]['trueY']),p-float(rates[i]['trueBias']),1e6*(om/fit(z[:,1])-1),ratio-drift,s1-gl,s2-gr]
                tests.append([seed,i,tag,*v])
    for seed in (674,1674):
        for tag in ('base','small','joint','extra'):
            e=abs(np.array([p[3:] for p in tests if p[0]==seed and p[2]==tag]))
            print(seed,tag,np.round(e.max(0),7),'passes',sum(np.all(e[:,:7]<[.05,100,.02,1,.02,.025,.025],axis=1)))
    with open('retest.csv','w') as f:
        out=csv.writer(f);out.writerow('seed case tag offset interval_ppm gain D amplitude timing correction withheld_ppm warp left right'.split());out.writerows(tests)
if __name__=='__main__':main()
