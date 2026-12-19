"""Energy identification from graph trajectories. Python standard library plus C++17."""
from pathlib import Path
import subprocess,json,tempfile,math
root=Path(__file__).resolve().parent
names=['uniform','modulated','rough','linear','near_zero']
records={'support':{},'known_graph_fit':{},'held_out':{},'snapshots':{}}
with tempfile.TemporaryDirectory() as td:
    exe=Path(td)/'energy'
    subprocess.run(['c++','-std=c++17','-O3',str(root/'energy.cpp'),'-o',exe],check=True)
    for line in subprocess.check_output([exe],text=True).splitlines():
        tag,*args=line.split()
        if tag=='count':
            records['support'][args[0]]=int(args[1])
        elif tag=='fit':
            assert int(args[0])==0
            records['learned']=list(map(float,args[1:]))
        elif tag in ('single','singular'):
            records['known_graph_fit'][names[int(args[0])]]=list(map(float,args[1:])) or None
        else:
            m,j,*vals=args
            label=names[int(m)]+'_'+str(1/int(j))
            if tag=='trial':
                row=dict(zip('initial_E initial_shadow initial_link max_drift_E max_drift_shadow max_drift_link defect_error relative_force_error'.split(),map(float,vals)))
                assert row['defect_error']<1e-11 and row['relative_force_error']<1e-11
                if m=='3':assert row['max_drift_link']<1e-12
                records['held_out'][label]=row
            elif tag=='snap':
                records['snapshots'].setdefault(label,[]).append(list(map(float,vals)))
            else:raise ValueError(tag)
assert records['known_graph_fit']['uniform'] is None
assert max(abs(x-y) for x,y in zip(records['known_graph_fit']['rough'],[1,7,.1]))<1e-10
def U(x):return 0 if not x else .05*x*x*(1-math.log(x*x))
def link(x,y):return .5*((y-x)/.2)**2+.5*(x*y+U(x)+U(y))
records['counterexample']={'previous':0,'now':1,'next':1.96,'before':link(0,1),'after':link(1,1.96),'difference':.5*U(1.96)}
assert abs(link(1,1.96)-link(0,1)-.5*U(1.96))<1e-13
records['scale_demo']=[dict(inertia=m,E=m*records['held_out']['rough_0.2']['initial_E']) for m in (1,7)]
print(records['known_graph_fit'],records['counterexample'])
(root/'results.json').write_text(json.dumps(records,indent=2,allow_nan=False)+'\n')
