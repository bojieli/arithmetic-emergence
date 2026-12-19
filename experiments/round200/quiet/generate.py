from pathlib import Path
import random,math,itertools,tempfile,subprocess,json,gzip
def jobs():
 rng=random.Random(200961801)
 u=[]
 for m in (15,14,13,11,7,0):
  for a,b,c,d in itertools.product(range(5),repeat=4):
   if m and any(x and not m&(1<<j)for j,x in enumerate((a,b,c,d))):continue
   if not m and (b or d):continue
   x,y,z=[rng.uniform(-math.pi,math.pi)for j in range(3)]
   u.append([rng.randrange(5),[2,1,a,b,c,d,m or 15,36,128,.032 if m else 0,x,y,z,z+.181,.1,rng.uniform(-.14,.14),*[rng.uniform(.75,1.25)for _ in range(4)]]])
 rng.shuffle(u)
 return u
with tempfile.TemporaryDirectory()as t,gzip.GzipFile('fresh.gz','wb',mtime=0)as f,gzip.GzipFile('freshkey.gz','wb',mtime=0)as key:
 exe=t+'/model'
 subprocess.run(['c++','-O3','-std=c++17','apart.cpp','-o',exe],check=True)
 v=jobs();assert len(v)==1150
 for i in range(0,len(v),10):
  x=v[i:i+10];args=''.join(' '.join(map(str,j))+'\n'for _,j in x)
  r=subprocess.check_output([exe],input=args,text=True).splitlines()
  for (start,j),raw in zip(x,r,strict=True):
   vals=list(map(float,raw.split()));assert len(vals)==326
   f.write((json.dumps(vals[5*start:5*start+305])+'\n').encode())
   key.write((json.dumps([start,j,vals[-1]])+'\n').encode())
  if i%50==0:print(i+10,flush=True)
