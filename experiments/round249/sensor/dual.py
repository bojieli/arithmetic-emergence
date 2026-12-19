from blind import *
import subprocess,tempfile
def candidates(data):
 y=data[:12]
 z=[(p-q)/2 for p,q in zip(y[::2],y[1::2])]
 E=[(p+q)/2 for p,q in zip(y[::2],y[1::2])]
 K,slope=odd_fit(H,z);geo=geometry(K)
 out=[]
 for m in range(1,13):
  res,m,t,a,b=search(geo,m,True,H,E)
  gamma=a+b;lam=b/gamma if gamma else 0
  eta=-slope*4096*m**5/(D*t**4*geo[2])
  out.append([(m,K,gamma,lam,eta,t),res])
 return out,max(map(abs,E))
def solve2(rows):
 with tempfile.TemporaryDirectory()as t:
  exe=t+'/two'
  subprocess.run(['c++','-std=c++17','-O3','both.cpp','-o',exe],check=True)
  args=''.join(' '.join(map(str,v))+'\n'for v in rows)
  out=subprocess.check_output([exe],input=args,text=True).splitlines()
  assert len(out)==2*len(rows)
  return [list(map(float,r.split()))for r in out]
if __name__=='__main__':
 signals=json.load(open('extra.json'))+json.load(open('fresh.json'))
 rng=random.Random(2494177)
 tasks=[]
 for i,row in enumerate(signals):
  if i==72:rng=random.Random(776688)
  err=[rng.gauss(0,1)for j in row]
  for sd in [0,1e-13,1e-11]:
   obs=[x+sd*y for x,y in zip(row,err)]
   cand,z=candidates(obs)
   tasks.append((i,sd,obs,cand,z))
 values=iter(solve2([p for i,sd,obs,cand,z in tasks for p,r in cand]))
 out=[]
 for i,sd,obs,cand,z in tasks:
  alts=[(res,hypot(res,min(dist(next(values),obs[12:])for _ in range(2))),p)for p,res in cand]
  for idx in [0,1]:
   tmp=sorted(alts,key=lambda x:x[idx]);v=tmp[0]
   gap=tmp[1][idx]-v[idx];cost=v[idx]
   m,K,g,lam,eta,t=v[2]
   ok=(z>=1e-12 and .001<=g<=.1 and cost<=[1e-11,1e-9][idx]and gap>[1e-12,1e-10][idx])
   u,w=exact(K,m,g,lam,eta,t,[test])[0]
   out.append([i,sd,idx,v[2],ok,cost,gap,[w+u,w-u]])
 f=Path('dual.json');f.write_text(json.dumps(out,separators=(',',':')))
 Path('dualcommit.sha256').write_text(hashlib.sha256(f.read_bytes()).hexdigest()+'  dual.json\n')
