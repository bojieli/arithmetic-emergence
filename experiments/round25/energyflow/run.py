import json,subprocess,tempfile
from pathlib import Path
root=Path(__file__).resolve().parent
cases=[(n,r,s,d,.1,.1,1,0) for n,d in [(96,8),(192,8),(192,16),(384,8)] for r,s in [(1,2),(1,4),(2,3),(3,5)]]
cases+=[(192,1,4,8,e,.1,1,0) for e in [.025,.05,.2]]
cases+=[(192,1,4,8,.1,a,z,c) for a,z,c in [(.1,1,1),(0,1,0),(.1,0,0),(.1,1,2),(.1,1,3)]]
with tempfile.TemporaryDirectory() as t:
    exe=t+'/flow'
    subprocess.run(['c++','-O3','-std=c++17',str(root/'flow.cpp'),'-o',exe],check=True)
    lines=iter(subprocess.check_output([exe],input=''.join(' '.join(map(str,row))+'\n' for row in cases),text=True).splitlines())
results=[]
for case in cases:
    samples=[]
    for i in range(97):
        t,H,V,Q,M,W,*m=map(float,next(lines).split())
        assert t==i/4
        if not i:
            E0=H+V
            Q0=Q
            T0=m[6]
            H0=H
            V0=V
            I0=m[2]+m[4]
        def split(c):
            energies=[x+c*y/2 for x,y in zip(m[::2],m[1::2])]
            new=H+c*M/2-sum(energies[:3])
            return energies[3]/new if new>1e-13 else None
        new=H-sum(m[:6:2])
        other=new-m[6]-m[8]-m[10]-m[12]
        samples.append(dict(time=t,total=H+V,pump=m[0],inputs=m[2]+m[4],interaction=V,delta_interaction=V-V0,target=m[6],work=W,mirrored_inputs=m[8]+m[10],mirrored_target=m[12],other=other,
                            target_over_total=m[6]/E0,target_over_input=m[6]/I0,target_over_new=split(0),target_over_new_c1=split(1),target_over_new_cminus1=split(-1),
                            charge=Q,relative_drift=abs((H+V)/E0-1),charge_drift=abs(Q-Q0),work_error=abs(W-(m[6]-T0))))
    result=dict(zip('n r s d eps alpha pump launch_code'.split(),case))
    result.update({k:max(row[k] for row in samples) for k in ('relative_drift','charge_drift','work_error')})
    result.update(initial=samples[0],quarter=samples[1],one=samples[4],peak=max(samples,key=lambda row:row['target']),final=samples[-1],min_work_step=min(b['work']-a['work'] for a,b in zip(samples,samples[1:])))
    results.append(result)
    peak=result['peak']
    print(case,*['%.5g'%(x or 0) for x in (peak['time'],peak['target'],peak['target_over_total'],peak['target_over_new'],result['quarter']['target'],result['work_error'],result['relative_drift'],result['min_work_step'])])
assert next(lines,None) is None
for x in results[12:16]:
    assert x['relative_drift']<1e-11 and x['charge_drift']<1e-12 and x['work_error']<1e-12
    assert x['min_work_step']<0 and x['peak']['target_over_new']<.05
for x in results[20:22]:
    assert x['peak']['target']<1e-25
(root/'results.json').write_text(json.dumps(results,indent=2,allow_nan=False)+'\n')
