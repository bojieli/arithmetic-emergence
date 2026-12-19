from orient import *
import helpers
a,p=S['mixed']
sign=np.repeat((-1.)**np.arange(20),625)
rng=np.random.default_rng(54802)
helpers.S={'alternating':(1+(a-1)*sign,p*sign),'white':(1+.15*rng.normal(size=12500),.05*rng.normal(size=12500))}
with open('stress.csv','w') as f:
    w=csv.writer(f);w.writerow('kind gain span noise i missed actual baseline random gap minv'.split())
    for kind in ['alternating','white']:
        for gain in [1.,.64,.1]:
            seq=trajectory(kind,.00625,gain)
            for span,sig in [(.25,1e-5),(.05,1e-5),(.45,1e-5),(.25,1e-3)]:
                data=[]
                for i in range(40,52):
                    y,z,target=generate(seq,i,sig,span)
                    signs,gap,minimum=spectral(y)
                    oracle=spectral(y,gain)[0] if gain!=1 else signs
                    ctrl=baseline(y)
                    data.append([sum(signs!=z),sum(oracle!=z),sum(ctrl!=z),sum(z==-1)])
                    w.writerow([kind,gain,span,sig,i,*data[-1],gap,minimum])
                    if i<42 and gain==1 and span==.25 and sig==1e-5:
                        try:
                            o,est,rank,rms=estimate(y,signs)
                            print('recovery',kind,i,data[-1],np.percentile(abs(o-target),95,axis=1),est,rank,rms)
                        except ValueError:print('recovery fails overlap',kind,i)
                print(kind,gain,span,sig,'exact trials',np.sum(np.array(data)==0,axis=0),'errors',np.sum(data,axis=0),flush=True)
            del seq
