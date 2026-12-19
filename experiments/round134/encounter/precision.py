import contrast as m
from run import *
s=m.modified().replace('int tick){','int tick,int bits){').replace('double x=u[w][i];neutral','double x=ldexp(nearbyint(ldexp(e*u[w][i],bits)),-bits)/e;neutral')
s=s[:s.index('  if(argc==12')]+'  if(n==32*d){for(int bits=16;bits<=52;bits+=4)read(n,bits);break;}\n'+s[s.index('  if(n==nt)break;'):]
jobs=[j for j in m.jobs() if j[:2]==(8,1) and j[4]==1 and j[-1]==0]
with tempfile.TemporaryDirectory()as t:
 m.exe=t+'/test'
 sp.run(['c++','-O3','-std=c++17','-I../../round131/travel','-x','c++','-','-o',m.exe],input=s,text=True,check=True)
 with ThreadPoolExecutor(4)as pool:res=list(pool.map(m.acquire,jobs))
 assert all(len(r)==10 for j,r in res)
Path('precision.json').write_text(json.dumps(res))
