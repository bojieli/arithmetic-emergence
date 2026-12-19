from pathlib import Path
import tempfile,json,math,subprocess
root=Path(__file__).resolve().parent
base=root.parents[1]
g=json.load((base/'round69/extension/results.json').open())['g']
spec=json.load((base/'round70/normal/results.json').open())['eigenvalues']
def norm(x):return math.sqrt(sum(a*a for a in x))
def act(m,x):return [sum(a*b for a,b in zip(row,x)) for row in m]
def dominant(cols):
    # Lower bound from a trial vector, upper from Frobenius norm of the matrix.
    mat=list(zip(*cols))
    v=[float(j==max(range(len(cols)),key=lambda i:norm(cols[i]))) for j in range(len(cols))]
    for _ in range(15):
        v=act(cols,act(mat,v));z=norm(v)
        v=[a/z for a in v]
    return dict(lower=norm(act(mat,v)),upper=norm([norm(c) for c in cols]),input=v)
def read(v,k,F,flag,eps=0,z=[]):
    data=' '.join(str(a) for a in spec+z)
    txt=subprocess.check_output([exe,*map(str,[v,0,'1e-100',F,300,flag,k,eps])],text=True,input=data)
    for l in txt.splitlines():
        if not l.startswith('C'):yield list(map(float,l.split()[1:]))
with tempfile.TemporaryDirectory() as path:
    exe=Path(path)/'test'
    subprocess.run(['c++','-std=c++17','-O3',root/'study.cpp','-o',exe],check=True)
    diag=Path(path)/'diag'
    subprocess.run(['c++','-std=c++17','-O3',base/'round70/normal/diagonal.cpp','-o',diag],check=True)
    vec=sorted([list(map(float,l.split())) for l in subprocess.check_output([diag],text=True,input='150 '+' '.join(map(str,g))).splitlines()])[60]
    assert abs(vec[0]-spec[60])<1e-12
    out=[]
    for v,k,F in [(.25,60,1),(.25,1,1),(.25,0,1),(0,69,1),(.35,3,1),(.45,1,1),(.25,60,2),(.25,69,2)]:
        cols=[[] for _ in range(4)]
        for s,j,*c in read(v,k,F,3):cols[int(s)].append(c)
        modes=[dominant(c) for c in cols]
        ans=dict(v=v,k=k,F=F,gains=modes)
        mat=list(zip(*cols[-1]))
        n=len(cols[-1])//2
        smooth=[]
        for f in (0,1,2):
            for trig in ([math.cos,math.sin] if f else [math.cos]):
                for channel in (0,1):
                    row=[(trig(math.tau*f*(j//2)/n) if j%2==channel else 0.) for j in range(2*n)]
                    smooth.append(act(mat,[a/norm(row) for a in row]))
        ans['smooth']=dominant(smooth)
        z=modes[-1]['input']
        ans['roughness']=[sum((a-b)**2 for a,b in zip(z[i:],z[:-i])) for i in (2,10)]
        print('smooth',ans['smooth']['lower'],ans['smooth']['upper'],flush=True)
        print(v,k,F,[(m['lower'],m['upper']) for m in modes],flush=True)
        if not out:
            trial=modes[-1]['input']
            expected=[act(list(zip(*c)),trial) for c in cols]
            checks=[]
            for eps in [1e-7,1e-9]:
                measured=[row[1:] for row in read(v,k,F,4,eps,g+vec[1:]+trial)]
                rec=dict(eps=eps,norms=list(map(norm,measured)),relative_error=[norm([a-b for a,b in zip(p,q)])/norm(q) for p,q in zip(measured,expected)])
                print(rec,flush=True)
                checks.append(rec)
            ans.update(expected=list(map(norm,expected)),full=checks)
        out.append(ans)
        (root/'audit.json').write_text(json.dumps(out,indent=1)+'\n')
