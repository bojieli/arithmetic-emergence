"""Recompile the integer kernel in a temporary directory. Python 3.9+, C++17."""
from pathlib import Path
import json,math,subprocess,tempfile
if not __debug__:raise RuntimeError("enable assertions")
root=Path(__file__).resolve().parent
def N(x):return 1-.25/math.cosh(x/6)**2
goal=24+4*math.sqrt(3)*math.atan(math.tanh(2)/math.sqrt(3))
spec=[]
for m in (4,8,16,32,64,128):
    r=m.bit_length()-1
    spec.append(("refinement",m,6+3*r,3+2*r,1,1))
for name,b,p,k in (("fixed",9,17,1),("coarse_lapse",27,5,1),("flat",27,17,0),("squared",27,17,2)):
    for m in (16,32,64):
        spec.append((name,m,b,p,k,1))
spec.append(("frozen",64,5,17,1,1))
with tempfile.TemporaryDirectory() as tmp:
    exe=Path(tmp)/'pulse'
    subprocess.run(['c++','-O3','-std=c++17',str(root/'pulse.cpp'),'-o',str(exe)],check=True)
    raw=subprocess.check_output([str(exe)],input=''.join(' '.join(map(str,r[1:]))+'\n' for r in spec),text=True)
assert len(raw.splitlines())==len(spec)
data=dict(clock_prediction=goal,endpoint_rate=N(12),endpoint_proper_interval=N(12)*goal)
for line,(name,m,b,p,k,rev) in zip(raw.splitlines(),spec):
    w,peak,frozen,a,t,c,u=line.split()
    a,t,c,u=map(float,(a,t,c,u))
    delay=u-t if min(t,u)>=0 else None
    err=delay-goal if delay is not None else None
    sampled=sum(1/N((i+.5)/m) for i in range(-12*m,12*m))/m
    row=dict(m=m,b=b,p=p,law_exponent=k,steps=80*m,sites=112*m,forward_updates=2*112*80*m*m,
             state_bits=2*b*112*m,reversal_checked=bool(rev),wraps=int(w),peak=int(peak),
             returned_to_initial=bool(int(frozen)),detector_integrals=[a,c],centroids=[t if a else None,u if c else None],
             transit=delay,endpoint_interval=N(12)*delay if delay is not None else None,error=err,midpoint_clock_integral=sampled)
    data.setdefault(name,[]).append(row)
    print(name,m,b,p,delay,err,w,peak)
assert all(r["wraps"]==0 for r in data["refinement"])
assert data['frozen'][0]['returned_to_initial'] and data['frozen'][0]['transit'] is None
errs=[r["error"] for r in data["refinement"][1:]]
assert all(3.5 < x/y < 4.5 for x,y in zip(errs,errs[1:]))
assert abs(errs[-1])<.0004 and abs(data["fixed"][-1]["error"])>1
assert abs(data["flat"][-1]["transit"]-24)<.001
assert all(r["reversal_checked"] for r in data["refinement"])
(root/'results.json').write_text(json.dumps(data,indent=2)+'\n')
