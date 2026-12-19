from pathlib import Path
import subprocess,tempfile,json
with tempfile.TemporaryDirectory() as t:
 exe=t+'/balance'
 subprocess.run(['c++','-O3','-std=c++17','-ffp-contract=off','balance.cpp','-o',exe],check=True)
 out=subprocess.check_output([exe],text=True)
names='time ux uy uw x5 y5 w5 vx vy vw rx ry z'.split()
tests=[]
for line in out.splitlines():
 m,q,k,r,f,t,*z=map(float,line.split())
 m,q,r,f,t=map(int,[m,q,r,f,t])
 row=dict(m=m,q=q,K=k,r=r,forced=f,operation=names[t+1])
 row.update(zip('error naive commutator work torque drift energy_difference flux_error'.split(),z))
 expect=t in (0,1,6,7) and q*r%m or t in (3,4) and q*r*5%m
 assert (row['commutator']>1e-9)==bool(expect)
 if t<0 and not f:assert row['energy_difference']<1e-10 and row['flux_error']<1e-10
 tests.append(row)
for op in names:
 cases=[r for r in tests if r['operation']==op]
 print(op,*[max(abs(r[k]) for r in cases) for k in ('error','naive','commutator','torque','flux_error')])
Path('balance.json').write_text(json.dumps(tests,indent=1)+'\n')
