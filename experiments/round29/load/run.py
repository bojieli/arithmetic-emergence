import json,math,subprocess,tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
root=Path(__file__).resolve().parent
O=math.sqrt(1.2)
h=.6295882304218697
q=.8651534144943511
cases=[('matched',32,32,0,14,1),('pump',32,32,0,0,0),('blocked',32,32,1,14,0),('no_C',32,32,0,10,0),('half_step',32,64,0,14,0),('refined',64,32,0,14,0)]
def parse(line):
    x=dict(zip('t load gamma work charge_removed target_work E Q pump intermediate target amplitude edge'.split(),map(float,line.split())))
    if x['load']==2:x['target_work']=None
    x['K']=x['E']-O*x['Q']-.1
    x['K_removed']=x['work']-O*x['charge_removed']
    return x
results={}
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'load'
    subprocess.run(['c++','-std=c++17','-O3','-ffast-math',str(root/'load.cpp'),'-o',exe],check=True)
    def simulate(case):
        name,n,steps,block,mask,branch=case
        cfg=[n,steps,q,h,.03,block,1280,mask,branch]
        raw=[parse(line) for line in subprocess.check_output([exe],input=' '.join(map(str,cfg))+'\n',text=True).splitlines()]
        initial=raw.pop(0)
        result=dict(config=cfg,initial=initial,trials={})
        assert len(raw)%5==0
        for j in range(0,len(raw),5):
            data=raw[j:j+5];x,y=data[0],data[-1]
            key=['off','target','patch','gradient'][int(x['load'])]+f"_{int(x['t'])}_{x['gamma']}"
            err=max(abs(z['E']+z['work']-x['E']) for z in data)
            qerr=max(abs(z['Q']+z['charge_removed']-x['Q']) for z in data)
            result['trials'][key]=dict(trace=data,max_balance_error=err,max_charge_error=qerr)
            assert err<5e-8 and qerr<1e-12
            print(name,key,*['%.6g'%z for z in [y['work'],y['target_work'] or 0,y['K_removed'],y['target'],y['intermediate'],err,qerr,y['edge']]],flush=True)
        return name,result
    with ThreadPoolExecutor(max_workers=3) as pool:
        results=dict(pool.map(simulate,cases))
def endpoint(name,key='target_1280_0.05'):
    return results[name]['trials'][key]['trace'][-1]
assert endpoint('blocked')['work']<.01*endpoint('matched')['work']
assert endpoint('pump')['work']<1e-20 and endpoint('no_C')['work']<1e-20
assert abs(endpoint('refined')['work']/endpoint('matched')['work']-1)<1e-6
(root/'results.json').write_text(json.dumps(results,indent=2,allow_nan=False)+'\n')
