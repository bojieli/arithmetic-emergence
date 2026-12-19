import json,sys
from pathlib import Path
from array import array
from math import sqrt,pi,isfinite
from statistics import fmean

def rms(e):
    return sqrt(fmean(v*v for v in e))

def stats(rows, target):
    bias=list(map(fmean,zip(*rows)))
    var=fmean((v-b)**2 for row in rows for v,b in zip(row,bias))
    delta=[v-t for v,t in zip(bias,target)]
    errs=list(map(rms,rows))
    assert abs(rms(errs)**2-rms(bias)**2-var)<1e-8
    return dict(worst=max(errs),maximum=max(abs(v) for row in rows for v in row),
            mean_error=rms(bias),temporal=sqrt(var),static_expected=rms(target),
            static_miss=rms(delta),static_max=max(map(abs,delta)))

def run(N,base=Path("."),reference=False):
    B=122*3;T=1024
    inputs=[(1,1224),(1,32),(1,2448)]
    size=round(.4*N/.19671567867310397/8)*8
    if size!=1224:inputs.append((1,size))
    inputs.append((0,1224))
    if not reference: inputs=[(1,2448),(1,1224),(2,2448)]
    means={}
    for line in (base/f'{N}.log').read_text().splitlines():
        if line.startswith('run '):
            _,n,b,r=line.split()
            key=int(b),int(r)
            if key in means:
                assert N==600 and key==(0,1224)
                duplicate=means[key]
            assert int(n)==N
            means[key]={}
        if line.startswith('mean '):
            _,b,r,n,y=line.split()
            assert key==(int(b),int(r))
            means[key][int(n)-int(r)]=float(y)
    if reference and N==600:assert duplicate==means[0,1224]
    assert list(means)==inputs
    d=array('d')
    with open(base/f'{N}.bin','rb') as f:
        d.fromfile(f,B*T*len(inputs))
        if reference and N==600:
            replay=array('d');replay.fromfile(f,B*T)
            assert replay==d[-B*T:]
        assert not f.read()
    if sys.byteorder!='little':d.byteswap()
    static=[0.]*B
    for line in (base/f'{N}.static').read_text().splitlines():
        j,p,y=line.split()
        static[(int(j)-1)*122+int(p)]=float(y)
    for idx,(b,r) in enumerate(inputs):
        if reference and (b!=1 or r not in (1224,2448)):continue
        mean=means[b,r]
        assert max(mean)==(8192+r)//32*32-r and len(mean)==(8192+r)//32
        for low in [8,16]:
            samples=[]
            for j in [1,2,3]:
                h=.2*sqrt(j)
                for i in range(1,121):
                    x=h*i
                    if low-1e-9<=x<=1.5*low+1e-9:
                        samples.append(((j-1)*122+i,4*pi*1.01*x*x/(2*h)))
            def evaluate(vec,off):
                return [(vec[off+i-1]-vec[off+i+1])*factor-1 for i,factor in samples]
            target=evaluate(static,0)
            blocks=[]
            for start in range(0,T,256):
                rows=[evaluate(d,B*(idx*T+t)) for t in range(start,start+256)]
                assert all(isfinite(v) for row in rows for v in row)
                blocks.append(stats(rows,target))
            last=blocks[-1]
            print(N,b,r,low,*['%.6g'%last[key] for key in ('worst','temporal','mean_error','static_expected','static_miss')],'%.5g'%mean[max(mean)])
            yield dict(profile=list(map(fmean,zip(*rows))),N=N,shape=0 if reference else b,r=r,low=low,n=len(samples),mean_time=max(mean),mean_last=mean[max(mean)],mean_peak=max(map(abs,mean.values())),blocks=blocks)
if __name__=='__main__':
    sizes=list(map(int,sys.argv[1:])) or [400,500,600,800,1000]
    results=[x for n in sizes for x in run(n)]
    if len(sys.argv)==1:
        ref=Path('../../round80/ramp')
        if (ref/'1000.bin').exists():
            uniform=[x for n in sizes for x in run(n,ref,True)]
            Path('uniform.json').write_text(json.dumps(uniform,indent=1)+chr(10))
        else:
            uniform=json.loads(Path('uniform.json').read_text())
        results.extend(uniform)
        for x in results:
            y,=[v for v in results if v['N']==1000 and all(x[k]==v[k] for k in ('shape','r','low'))]
            x['shift']=rms(a-b for a,b in zip(x['profile'],y['profile']))
            if x['shape']==2:
                for z in x['blocks']:
                    for k in ('static_expected','static_miss','static_max'):z.pop(k)
        Path('results.json').write_text(json.dumps(results,indent=1)+chr(10))
