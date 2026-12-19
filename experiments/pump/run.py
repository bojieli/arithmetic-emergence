from pathlib import Path
import subprocess, tempfile, csv, math, random, io, collections, json
root=Path(__file__).resolve().parent
cases=[]
I=(1,0,0,1)
def put(label,m=I,o=0,w=0,t=160,n=128,l=None,init=0):
    cases.append((label,(*m,o,w,t,n,l or max(400,int(t*20)),init)))
for m in [I,(1,0,0,-1),(2,0,0,3),(2,1,1,2),(1,2,2,1),(1,1,1,1),(0,1,1,0),(1,1,-1,1),(1,2,-1,3)]:
    put('reference',m)
rng=random.Random(55259)
ms=rng.sample([(a,b,c,d) for a in range(-3,4) for b in range(-3,4) for c in range(-3,4) for d in range(-3,4)
               if b*c!=0 and a*d!=0 and a*d!=b*c],64)
for m in ms:
    put('mixed',m,w=.33)
    put('fast',m,w=.33,t=4)
for m in [I,(2,1,1,2),(1,2,2,1)]:
    for k in range(3):put('occupancy',m,init=k)
for t in [1,2,4,8,16,32,64,128,256,512]:
    put('time',t=t)
for o in [0,.5,.8,.95,.99,1.01,1.05,1.2,1.5]:
    put('gap',o=o,n=256)
for m in [I,(2,1,1,2),ms[0],ms[2]]:
    for n,l in [(64,1600),(128,3200),(256,6400)]:
        put('refinement',m,w=.33,n=n,l=l)
for shear in [0,1,2,4,8,16,32]:
    put('shear',(1,shear,0,1))
for n in [8,16,32,64,128,256]:
    put('alias',(8,0,0,1),n=n)
with tempfile.TemporaryDirectory() as tmp:
    exe=Path(tmp)/'pump'
    subprocess.run(['clang++','-std=c++17','-O3',str(root/'pump.cpp'),'-o',str(exe)],check=True)
    r=subprocess.run([str(exe)],input=''.join(' '.join(map(str,p))+'\n' for lab,p in cases),text=True,capture_output=True,check=True)
rows=list(csv.DictReader(io.StringIO(r.stdout)));assert len(rows)==len(cases)
groups=collections.defaultdict(list)
for row,(label,params) in zip(rows,cases):
    a,b,c,d=params[:4];target=a*d-b*c if params[4]<1 else 0
    q=float(row['Q'])
    row.update(group=label,det=a*d-b*c,expected_lower=target,error_lower=q-target)
    groups[label].append(row)
with (root/'pump.csv').open('w',newline='') as f:
    out=csv.DictWriter(f,fieldnames=list(rows[0]));out.writeheader();out.writerows(rows)
s={'rows':len(rows),'max_norm_error':max(float(x['norm_error']) for x in rows)}
for label in ['mixed','fast']:
    g=groups[label]
    s[label]={}
    for name,F in [('det',lambda a,b,c,d:a*d-b*c),('diag',lambda a,b,c,d:a*d),
                   ('permanent',lambda a,b,c,d:a*d+b*c),('trace',lambda a,b,c,d:a+d),
                   ('unsigned',lambda a,b,c,d:abs(a*d-b*c))]:
        err=[abs(float(x['Q'])-F(*(int(x[j]) for j in 'abcd'))) for x in g]
        s[label][name]=dict(within_half=sum(e<.5 for e in err),within_tenth=sum(e<.1 for e in err),mae=sum(err)/len(err),worst=max(err))
s['C96_misses']=[i for i,x in enumerate(rows) if abs(float(x['C96'])-x['expected_lower'])>.1]
s['C48_misses']=[i for i,x in enumerate(rows) if abs(float(x['C48'])-x['expected_lower'])>.1]
assert s['max_norm_error']<1e-9
assert all(abs(x['error_lower'])<.5 for x in groups['reference'])
for lo,up,mix in zip(*[iter(groups['occupancy'])]*3):
    assert abs(float(lo['Q'])+float(up['Q']))<1e-9 and float(mix['Q'])==0
(root/'summary.json').write_text(json.dumps(s,indent=2)+'\n')
print(s)
