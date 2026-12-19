from symbol import *
import subprocess,tempfile,sys
def speed(n):return sqrt((1+K-.96*K/n**2)*E2/Z)
def setup(n,beta,group='primary',source=.03,probe=.01,reverse=False,swapped=False,comove=False,span=160,offset=36):
    return dict(n=n,beta=beta,v=beta*speed(n),M=span*n*5,W=span*n*5,T=64,amp=probe,source=source,width=10.,sx=5.5,bx=-offset if reverse else offset,group=group,swapped=swapped,comove=comove)
def designs():
    a=[setup(n,b) for n in [2,4,8] for b in [0,.5,.68,.8]]
    a+=[setup(4,.68,group='mirror',reverse=True),setup(4,.68,group='half_source',source=.015),setup(4,.68,group='half_probe',probe=.005),setup(4,.68,group='swapped',swapped=True),setup(4,.68,group='comoving',comove=True),setup(4,-.68,group='reverse'),setup(4,.68,group='larger',span=200),setup(4,.68,group='blank',source=0.)]
    a+=[setup(16,b,group="fine") for b in (0,.68,.8)]
    return a
class calibrator:
    def __init__(self,td):
        fpath=td+'/speed'
        subprocess.run(['c++','-std=c++17','-O3','calibrate.cpp','-o',fpath],check=True)
        self.p=subprocess.Popen([fpath],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
        print(K,*f,file=self.p.stdin,flush=True)
        self.cache={}
    def calibrate(self,c,r):
        n,v=c['n'],c['v'];profile5=profile(5,r,n)[0]
        key=n,v,c['M'],c['width'],r
        if key in self.cache:return self.cache[key]
        def get(p,R=32):
            t=wave(5,r,n,p)
            print(n,r,c['M'],c['W'],c['T'],R,c['sx'],c['width'],t['k'],t['velocity'],*t['prev'],*profile5,file=self.p.stdin,flush=True)
            return float(self.p.stdout.readline())
        l=0.;h=.45*n
        for _ in range(50):
            m=(l+h)*.5
            if wave(5,r,n,m)['velocity']<abs(v):l=m
            else:h=m
        p=(1 if v>=0 else -1)*(l+h)*.5 if v else 0.
        history=[]
        for z in range(6):
            actual=get(p);history.append([p,actual])
            if abs(actual-v)<1e-8:break
            slope=(wave(5,r,n,p+1e-5)['velocity']-wave(5,r,n,p-1e-5)['velocity'])*5e4
            if z>0:slope=(actual-history[-2][1])/(p-history[-2][0])
            p+=(v-actual)/slope
        assert abs(actual-v)<1e-6,(n,v,r,history)
        t=wave(5,r,n,p)
        t.update(cell=profile5,history=history,speed32=actual,speed44=get(p,44))
        self.cache[key]=t
        return t
def create(td):
    C=calibrator(td);out=[]
    for i,c in enumerate(designs()):
        j=1 if c['swapped'] else 0
        a=[C.calibrate(c if l==j or c['comove'] else dict(c,v=0.),l+1) for l in [0,1]]
        c.update(probe=j,bw=0 if c['comove'] else c['v']*.4*c['T'])
        assert abs(c['bx'])>6*c['sx']
        print(i,c['n'],c['beta'],*[round(z['q'],6) for z in a],*[f"{z['speed44']-z['speed32']:.1e}" for z in a],flush=True)
        out.append(dict(c,index=i,modes=a))
    C.p.stdin.close();assert C.p.wait()==0
    return out
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as td:cases=create(td)
    if '--verify' in sys.argv:
        saved=json.loads(Path('schedule.json').read_text())
        assert len(saved)==len(cases)
        for a,b in zip(cases,saved):
            for x,y in zip(a['modes'],b['modes']):
                for k in ('q','omega','ratio','full','speed44'):assert abs(x[k]-y[k])<1e-7
    else:Path('schedule.json').write_text(json.dumps(cases,allow_nan=False,indent=2)+'\n')
