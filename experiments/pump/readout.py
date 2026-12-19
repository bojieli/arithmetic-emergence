import csv,io,itertools,json,math,subprocess,tempfile
from pathlib import Path
root=Path(__file__).resolve().parent
cases=[]
words=[''.join(s) for l in range(1,5) for s in itertools.product('pm',repeat=l)]
for m in (1,2,3,4):
    for w in words:cases.append((128,1600 if m==1 else 0,m,80 if m==1 else math.pi/2,w))
for m in (0,1):
    for w in ['p','m','pp','pm','ppp','ppm','pmp','mpp','pppp']:
        cases.append((1024 if m==0 else 256,1600,m,80,w))
for eps in [0,.01,.03,.05,.10]:
    for l in [1,2,4,8,16,32]:
        cases.append((256,0,2,math.pi/2*(1+eps),'p'*l))
for n in [8,16,32,64]:
    cases.append((n,0,2,math.pi/2,'p'*12))
with tempfile.TemporaryDirectory() as d:
    f=Path(d)/'mem'
    subprocess.run(['clang++','-std=c++17','-O3',str(root/'memory.cpp'),'-o',str(f)],check=True)
    s=subprocess.run([str(f)],input=''.join(' '.join(map(str,r))+'\n' for r in cases),text=True,check=True,capture_output=True)
rows=list(csv.DictReader(io.StringIO(s.stdout)))
assert len(rows)==len(cases)
for r in rows:
    w=r['word'];r['net']=w.count('p')-w.count('m')
    assert float(r['prob_error'])<1e-9
out={}
for i in range(4):
    g=rows[i*30:(i+1)*30]
    out[i+1]=dict(mean_correct=sum(abs(float(r['mean'])-r['net'])<.05 for r in g),peak_correct=sum(int(r['peak'])==r['net'] for r in g),
        max_error=max(abs(float(r['mean'])-r['net']) for r in g),peak_min=min(float(r['peak_prob']) for r in g))
assert out[2]['peak_min']>.999999999 and out[2]['peak_correct']==30
assert all(abs(float(r['mean'])+r['net'])<1e-9 for r in rows[60:90])
assert all(abs(float(r['mean']))<1e-9 for r in rows[90:120])
with (root/'memory.csv').open('w',newline='') as f:
    o=csv.DictWriter(f,fieldnames=list(rows[0]));o.writeheader();o.writerows(rows)
print(out)
(root/'readout.json').write_text(json.dumps(out,indent=2)+'\n')
