from pathlib import Path
import subprocess,tempfile,os,json,math
root=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'clock'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',root/'clock.cpp','-o',exe],check=True)
    output=subprocess.check_output([exe],text=True).splitlines()
runs={}
for line in output:
    name,s,v,t,E,X,C,T=line.split()
    runs.setdefault((name,int(s),float(v)),[]).append(list(map(float,(t,E,X,C,T))))
def zeros(run,j):
    z=[]
    for a,b in zip(run,run[1:]):
        if a[j]>0>=b[j]:
            z.append(a[0]+(b[0]-a[0])*a[j]/(a[j]-b[j]))
    return z
def slope(a,b):
    n=len(a);u=sum(a)/n;v=sum(b)/n
    return sum((x-u)*(y-v) for x,y in zip(a,b))/sum((x-u)**2 for x in a)
rows=[]
for (name,s,v),mov in runs.items():
    if not v:continue
    rest=runs[name,s,0]
    speed=slope([a[0] for a in mov],[a[2] for a in mov])
    rec=dict(name=name,s=s,speed=speed,pred=math.sqrt(1-speed**2),drift=max(abs(a[1]/mov[0][1]-1) for a in mov))
    for col,key in [(3,'carrier'),(4,'tag')]:
        a=zeros(mov,col);b=zeros(rest,col)
        n=min(len(a),len(b))
        assert n>=4
        unmatched=slope(list(range(len(b))),b)/slope(list(range(len(a))),a)
        rec[key]=dict(unmatched=unmatched,ratio=slope(a[:n],b[:n]),matched=n,rest_rate=2*math.pi/slope(list(range(n)),b[:n]),whole_rest_rate=2*math.pi/slope(list(range(len(b))),b),moving_zeros=a,rest_zeros=b)
    print(name,s,speed,rec['pred'],rec['carrier']['ratio'],rec['tag']['ratio'],rec['carrier']['rest_rate'],rec['tag']['rest_rate'])
    rows.append(rec)
for s in (1,2,4,8,16):
    for v in (0.,.6):assert runs['complete',s,v]==runs['star',s,v]
def read(name,s):
    return next(x for x in rows if x['name']==name and x['s']==s)
ref=read('cycle',16)
alt=read('cycleFineInit',16)
print('fine init rate',max(abs(ref[k]['ratio']-alt[k]['ratio']) for k in ('carrier','tag')))
print('broken',max(abs(a[4]-b[4]) for a,b in zip(runs['brokenComplete',8,.6],runs['brokenStar',8,.6])))
print('worst',[(s,max(abs(r[key]['ratio']-r['pred']) for r in rows if r['s']==s and not r['name'].startswith('broken') for key in ('carrier','tag'))) for s in [1,2,4,8,16]])
print('diag',[(r['name'],r['tag']['unmatched'],r['drift'],r['tag']['matched']) for r in rows if r['s']==16])
assert max(abs(r[k]['ratio']-r['pred']) for r in rows if r['s']==16 for k in ('carrier','tag'))<.00025
Path(__file__).with_name('results.json').write_text(json.dumps(rows,indent=2)+'\n')
