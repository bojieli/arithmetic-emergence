import json,math,subprocess,tempfile
from pathlib import Path
root=Path(__file__).resolve().parent
O=math.sqrt(1.2)
h=.6295882304218697
q=.8651534144943511
cases=[('full',32,32,0,14,1.),('blocked',32,32,1,14,1.),('detuned',32,32,0,14,1.01),
       ('without_A',32,32,0,12,1.),('without_B',32,32,0,6,1.),('without_C',32,32,0,10,1.),
       ('half_step',32,64,0,14,1.),('refined',64,32,0,14,1.)]
def summarize(line):
    t,ampI,ampF,E,Q,edge,*data=map(float,line.split())
    channels={name:dict(zip(['norm','lab','Q','rot','hess'],data[5*i:5*i+5])) for i,name in enumerate(('pump','A','B','C','I','F','other'))}
    K=E-O*Q-.1
    V=E-sum(x['lab'] for x in channels.values())
    assert abs(sum(x['rot'] for x in channels.values())+V-.1-K)<1e-12
    return dict(t=t,I=ampI,F=ampF,E=E,Q=Q,edge=edge,K=K,V=V,residual=K-sum(x['hess'] for x in channels.values()),channels=channels)
results={}
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'budget'
    subprocess.run(['c++','-std=c++17','-O3','-ffast-math',str(root/'budget.cpp'),'-o',exe],check=True)
    for name,n,steps,block,mask,detuning in cases:
        cfg=[n,steps,q*detuning,h,.03,block,1280,mask]
        trace=[summarize(line) for line in subprocess.check_output([exe],input=' '.join(map(str,cfg))+'\n',text=True).splitlines()]
        start,end=trace[0],trace[-1]
        x=end['channels']['F']
        results[name]=dict(cfg=cfg,drift={k:max(abs(y[k]/start[k]-1) for y in trace) for k in ('E','Q','K')},
            initial=start,mid=trace[32],final=end,
            max_abs_residual_share=max(abs(y['residual']/start['K']) for y in trace),
            F_hess_share=x['hess']/start['K'],F_rot_share=x['rot']/start['K'],
            F_lab_share=x['lab']/start['E'],
            F_lab_input_shares=[(x['lab']+c*x['norm'])/sum(start['channels'][j]['lab']+c*start['channels'][j]['norm'] for j in 'ABC') for c in (-.6,0,.6)])
        def nu(r,j):
            D=(r*h)**2+(j*q*detuning)**2
            return math.sqrt(D+2.3-math.sqrt(5.29+4.8*D))
        def actions(row):
            return {k:(row['channels'][k]['hess']-start['channels'][k]['hess'])/nu(*coords) for k,coords in zip('ABCIF',[(1,1),(3,-1),(2,3),(4,0),(6,3)])}
        def residual(row):
            a,b,c,i,f=actions(row).values()
            return max(abs(a+i+f),abs(b+i+f),abs(c+f))
        results[name]['action_changes']=actions(end)
        results[name]['max_action_mismatch']=max(map(residual,trace))
        assert len(trace)==65 and results[name]['drift']['K']<2e-6
        print(name,end['F'],results[name]['F_hess_share'],results[name]['drift'],flush=True)
assert abs(results['full']['F_hess_share']-results['refined']['F_hess_share'])<1e-8
assert results['blocked']['F_hess_share']<.01*results['full']['F_hess_share']
for k in 'ABC':
    assert results['without_'+k]['F_hess_share']<1e-20
(root/'results.json').write_text(json.dumps(results,indent=2,allow_nan=False)+'\n')
