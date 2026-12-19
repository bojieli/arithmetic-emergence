import json,math,subprocess,tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
root=Path(__file__).resolve().parent
O=math.sqrt(1.2)
h=.6295882304218697
q=.8651534144943511
cases=[('matched',32,32,0,14,1),('pump',32,32,0,0,0),('blocked',32,32,1,14,0),('no_C',32,32,0,10,0),('half_step',32,64,0,14,0),('refined',64,32,0,14,0)]
def parse(line):
    x=dict(zip('case time omega g receiver J interaction field Q F'.split(),map(float,line.split())))
    x['E']=x['field']+x['receiver']+x['interaction']
    x['net_after_cut']=x['receiver']+x['interaction']
    x['net_excess']=x['net_after_cut']-O*x['J']
    return x
names=['tuned','plus1pct','plus5pct','wrong_mode','half_coupling','idle','disconnect','reverse']
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'storage'
    subprocess.run(['c++','-std=c++17','-O3','-ffast-math',str(root/'storage.cpp'),'-o',exe],check=True)
    def simulate(case):
        name,n,steps,block,mask,branch=case
        cfg=[n,steps,q,h,.03,block,1280,mask,branch]
        raw=iter(subprocess.check_output([exe],input=' '.join(map(str,cfg))+'\n',text=True).splitlines())
        initial=parse(next(raw))
        result=dict(config=cfg,initial=initial,trials={})
        for idx,key in enumerate(names if branch else names[:1]):
            data=[parse(next(raw)) for i in range(149)]
            x,y=data[0],data[-1]
            for i,z in enumerate(data):
                assert z['time']==i and idx==z['case']
                z['switch_work_so_far']=-data[74]['interaction'] if key=='disconnect' and i>74 else 0
                z['net_after_cut']-=z['switch_work_so_far']
                z['net_excess']-=z['switch_work_so_far']
                z['energy_error']=z['E']-x['E']-z['switch_work_so_far']
                sign=-1 if key=='reverse' and i>74 else 1
                z['charge_error']=z['Q']+z['J']-sign*x['Q']
            peak=max(data,key=lambda z:z['receiver'])
            err=max(abs(z['energy_error']) for z in data)
            qerr=max(abs(z['charge_error']) for z in data)
            assert err<1e-8 and qerr<1e-12
            result['trials'][key]=dict(trace=data[::37],peak=peak,max_E_error=err,max_Q_error=qerr)
            if idx==7:result['reversal_error']=float(next(raw))
            print(name,key,*['%.7g'%z for z in [data[74]['receiver'],data[74]['interaction'],data[74]['net_excess'],peak['time'],peak['receiver'],y['receiver'],err,qerr]],flush=True)
        assert next(raw,None) is None
        return name,result
    with ThreadPoolExecutor(max_workers=3) as pool:
        results=dict(pool.map(simulate,cases))
def cut(name):
    return results[name]['trials']['tuned']['trace'][2]['receiver']
assert cut('no_C')<1e-20 and cut('pump')<1e-20
assert cut('blocked')<.01*cut('matched')
assert abs(cut('refined')/cut('matched')-1)<1e-8
assert results['matched']['reversal_error']<1e-10
assert abs(results['matched']['trials']['disconnect']['trace'][-1]['receiver']/cut('matched')-1)<1e-6
(root/'results.json').write_text(json.dumps(results,indent=2,allow_nan=False)+'\n')
