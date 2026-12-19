import subprocess,sys,tempfile,math,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'selfgravity'))
from run import solve
cases=[]
inputs=[]
for h,R in [(.04,14),(.02,14),(.01,14),(.02,18)]:
    for k in [.025,.1]:
        n=round(R/h)
        dat=solve(R,n,k,True)
        for q in [1.,1.05,.95]:
            steps=round(10/h*4)
            cases.append(dict(h=h,R=R,k=k,scale=q,omega=dat['omega']))
            inputs.append(f"{n} {k} {h} {steps} {dat['omega']} {q}")
            inputs.extend(' '.join(map(str,row)) for row in zip(*(dat[c] for c in ['b','a','g','f'])))
with tempfile.TemporaryDirectory() as d:
    exe=d+'/check'
    subprocess.run(['c++','-O3','-std=c++17','test.cpp','-o',exe],check=True)
    t=subprocess.check_output([exe],input='\n'.join(inputs)+'\n',text=True).splitlines()
assert len(t)==len(cases)*101
for j,c in enumerate(cases):
    r=[list(map(float,line.split())) for line in t[j*101:(j+1)*101]]
    E=lambda a:a[1]+a[2]
    c.update(E0=E(r[0]),Q0=r[0][3],drift=max(abs(E(a)-E(r[0])) for a in r),Qerr=max(abs(a[3]-r[0][3]) for a in r),
        dEm=r[-1][1]-r[0][1],dEs=r[-1][2]-r[0][2],dFar=r[-1][6]-r[0][6],
        lapse_span=max(a[4] for a in r)-min(a[4] for a in r),field_error=max(abs(a[5]-1) for a in r),final_phase=r[-1][7],
        samples=r[::10])
    print(c['h'],c['R'],c['k'],c['scale'],*(round(c[i],9) for i in ['drift','Qerr','dEm','dEs','dFar','lapse_span','field_error','final_phase']))
Path('results.json').write_text(json.dumps(cases,indent=2)+'\n')
assert len(cases)==24 and all(c['Qerr']<1e-10 for c in cases)
assert max(c['drift'] for c in cases if c['h']==.01)<1.4e-5
assert max(c['field_error'] for c in cases if c['h']==.01 and c['scale']==1)<4e-6
