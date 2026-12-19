from pathlib import Path
import math,cmath,random,json,subprocess,tempfile,os
def weights(angles):
    # select phase dependence (1,1) and reject the eight other characters
    M=[[cmath.exp(1j*(a*x+b*y)) for x,y in angles]+[float(a==b==1)] for a in [-1,0,1] for b in [-1,0,1]]
    for i in range(9):
        k=max(range(i,9),key=lambda j:abs(M[j][i]))
        M[k],M[i]=M[i],M[k]
        M[i]=[v/M[i][i] for v in M[i]]
        for l in range(9):
            if i!=l:M[l]=[x-M[l][i]*y for x,y in zip(M[l],M[i])]
    return [r[-1] for r in M]
def run(jitter,rep):
    g=random.Random(22881+rep)
    err=[(g.gauss(0,jitter),g.gauss(0,jitter)) for i in range(36*9)]
    rows=subprocess.check_output([exe,'96','16','3','.1','.1','1'],input=''.join(f'{a} {b}\n' for a,b in err),text=True).splitlines()
    assert len(rows)==len(err)
    counts=[0]*4
    for p in range(36):
        phases=[];Y=[]
        for k in range(p*9,p*9+9):
            a,b,i,j,t,*v=map(float,rows[k].split())
            assert t==8
            phases.append((math.tau*i/3+err[k][0],math.tau*j/3+err[k][1]))
            Y.append([complex(x,y) for x,y in zip(v[::2],v[1::2])])
        for l,sd in enumerate([None,0,.001,.01]):
            w=ideal if sd==None else weights([(x+g.gauss(0,sd),y+g.gauss(0,sd)) for x,y in phases])
            S=[abs(sum(c*d for c,d in zip(col,w))) for col in zip(*Y)]
            counts[l]+=max(range(1,17),key=S.__getitem__)==a+b
    return counts
ideal=weights([(math.tau*i/3,math.tau*j/3) for i in range(3) for j in range(3)])
out=[]
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'field'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','field.cpp','-o',exe],check=True)
    for jitter in (0,.001,.005,.02,.1):
        byseed=[run(jitter,k) for k in range(12)]
        row=dict(jitter=jitter,total=432,hits=list(map(sum,zip(*byseed))),byseed=byseed)
        print(jitter,row['hits'],flush=True)
        out.append(row)
assert out[0]['hits'][:2]==[432,432]
Path('results.json').write_text(json.dumps(out,indent=2)+'\n')
