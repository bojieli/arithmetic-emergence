import subprocess as sp,tempfile,json,math
from pathlib import Path
s=Path('../../round121/slow/tile.cpp').read_text()
s=s[:s.index('   u[i]=p[i]')]+'''   double w=2*amp*(x==0?1.:x==1||x==4?.483224:.134810);
   u[i]=w*cos(tau*z/5);p[i]=w*cos(tau*z/5+phase);
'''+s[s.index('   edge[i]='):]
s=s[:s.index('   for(double t:u)')]+'''   peak=0;double av=0;for(double t:u){peak=max(peak,abs(t));av+=t/N;}
   if(n==128||peak>1)printf("%d %.17g %.17g\\n",n,av,peak);
   if(peak>1||n==a)break;
'''+s[s.index('   avg(u,mean);'):]
s=s.replace('n<=16*d','n<=a')
rows=json.loads(Path('results.json').read_text())
with tempfile.TemporaryDirectory() as d:
 Path(d+'/test.cpp').write_text(s)
 sp.run(['c++','-O3','-std=c++17',d+'/test.cpp','-o',d+'/test'],check=True)
 checks=[]
 for a,p,g,first,last,bound in rows:
  full=a==.08 and p>=0 and g==.001
  end=int(last[0] if full else first[0])
  lines=sp.check_output([d+'/test'],input=f'{end} 0 1 1 {g} {a} {p}\n',text=True).splitlines()
  n,m,v=map(float,lines[-1].split());ref=last if full else first
  assert n==end
  checks.append([end,abs(m-ref[-2]),abs(v-ref[-1])])
print(max(x[1]for x in checks),max(x[2]for x in checks))
assert max(max(x[1:]) for x in checks)<1e-8
Path('checks.json').write_text(json.dumps(checks))
w=[1,.483224,.134810,.134810,.483224]
print(min(.20890894205*(4-2*math.cos(2*math.pi*i/5)-(w[i-1]+w[(i+1)%5])/w[i])for i in range(5)))
