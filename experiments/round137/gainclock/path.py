import sys,bisect,math
sys.path.insert(0,'../../round134/clock')
from run import *
def measure(job):
 d,R,S,g,B,a,p=[job[t]for t in ['d','R','shape','gamma','box','amp','p']]
 def fetch(k):
  lines=subprocess.check_output([exe,*map(str,[d,B,R,S,a,g,*k])],text=True)
  data=[list(map(float,r.split()))for r in lines.splitlines()]
  return [data[::2],data[1::2]]
 rest=fetch([0,0]);move=fetch(p)
 xs=[t[-1]for t in move[0]]
 assert len(xs)==241 and xs==[t[-1]for t in move[1]]
 v=[(y-x)/(.2*c(d))for x,y in zip(xs,xs[1:])]
 tau=[0]
 for b in v:tau.append(tau[-1]+.2*math.sqrt(1-b*b))
 out=[]
 for i in range(2):
  r,h=[phase([t[-3]for t in z[i]])for z in [rest,move]]
  assert all(y>x for x,y in zip(r,r[1:])) and min(h)>=0 and max(h)<r[-1]
  def age(q):
   j=max(1,bisect.bisect_left(r,q))
   return .2*(j-1+(q-r[j-1])/(r[j]-r[j-1]))
  def err(vals):return max(abs(x-y)for x,y in zip(vals,tau))/tau[-1]
  out.append([err([q*48/r[-1]for q in h]),err(list(map(age,h))),age(h[-1]),r,h])
 return [d,g,a,min(v),max(v),tau[-1],out,tau]
with tempfile.TemporaryDirectory()as tmp:
 exe=Path(tmp)/'wave'
 subprocess.run(['c++','-std=c++17','-O3',root/'wave.cpp','-o',exe],check=True)
 with ThreadPoolExecutor(3) as pool:res=list(pool.map(measure,json.loads(Path('results.json').read_text())))
for r in res:print(r[:6],*[x[:3]for x in r[6]])
Path('path.json').write_text(json.dumps(res))
