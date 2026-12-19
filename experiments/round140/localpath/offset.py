import json,tempfile,subprocess
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
exec(Path('assess.py').read_text().split('data=json')[0])
s=Path('wave.cpp').read_text().replace('double xpos=-30','double xpos=atof(getenv("OFFSET"))-30')
s=s.replace('double Q=0,M=0,neg=0,W=0;int imax=0;', 'int mark=L/2+lround(xpos/dt);')
s=s.replace('for(int j=0;j<L;j++){','for(int j=mark-reach;j<=mark+reach;j++){')
s=s[:s.index('   if(norm(R[j])')]+s[s.index('  }\n  double center='):]
s=s[:s.index('double enclosed=')]+'''
  cout<<setprecision(17)<<tick*dt<<" "<<0<<" "<<0<<" "<<0<<" "<<xpos<<" "<<0<<" "<<0<<" "<<0<<" "<<arg(v)<<" "<<abs(v);
  for(int r:{1,2,4})cout<<" "<<obs(loc,r);
  cout<<endl;
'''+s[s.index(' };\n for(int n=0;n<=nt;'):]
import os
base=json.load(open('results.json'))
def trial(arg):
    i,k=arg
    j,r=base[i]
    raw=subprocess.check_output([exe,*map(str,j)],text=True,env={**os.environ,'OFFSET':str(k)})
    z=[list(map(float,x.split()))for x in raw.splitlines()]
    assert len(z)==len(r)
    if not k:assert all(a[4]==b[4] and a[8:13]==b[8:13] for a,b in zip(z,r))
    return z
with tempfile.TemporaryDirectory() as tmp:
    exe=Path(tmp)/'local'
    subprocess.run(['c++','-O3','-std=c++17','-I.','-x','c++','-','-o',exe],input=s,text=True,check=True)
    with ThreadPoolExecutor(3) as pool:
        out=[]
        for k,r,h in zip((0,-1,-.5,.5,1),*[pool.map(trial,[(i,k) for k in (0,-1,-.5,.5,1)])for i in (0,1)]):
            n,b=first([detect(t,0) for t in h],3)
            vals=[]
            for cal in [base[0][1],r]:
                v,q,t=clock(h,angle(cal))
                vals.append(max(abs(y-x)for x,y in zip(q[:n+1],t[:n+1]))/q[n] if n>0 else None)
            out.append(dict(offset=k,t=n*.1,label=b,errors=vals,x=h[n][4],speed=[min(v),max(v)]))
            print(out[-1],flush=True)
json.dump(out,open('offset.json','w'),indent=1)
