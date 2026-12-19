import random,json,subprocess,sys,math
from pathlib import Path
rng=random.Random(1300874)
moves=json.load(open('moves.json'))
z=moves[-1];n=len(z)
inputs=[]
for j in range(8):
 u=[rng.uniform(-.1,.1) for _ in z]
 inputs.append(' '.join(str(v-u[k])for v,k in zip(u,z)))
s=subprocess.check_output(sys.argv[1:],input='\n'.join(inputs)+'\n',text=True)
data=[list(map(float,l.split()))for l in s.splitlines()]
assert len(data)==16 and max(abs(u)for x in data[::2]for u in x)==0
cols=list(zip(*data[1::2]))
idx=sorted(range(n),key=lambda i:cols[i][0])
eps=1e-12
parts=[];pred=[None]*n
for i in idx:
 for a in reversed(parts):
  if cols[i][0]-cols[a][0]>eps:break
  if math.dist(cols[i],cols[a])<=eps or max(abs(x-y)for x,y in zip(cols[i],cols[a]))<=eps:
   pred[i]=a;break
 else:pass
 if pred[i] is None:pred[i]=i;parts.append(i)
Path('classes.json').write_text(json.dumps(pred))
rows=sorted(list(map(int,l.split())) for l in open('key.txt'))
assert all(pred[i]==pred[r[-1]]for i,r in enumerate(rows))
assert len(parts)*int(Path.cwd().name.split("-")[0])==n
width=max(max(abs(x-y)for x,y in zip(cols[i],cols[a]))for i,a in enumerate(pred))
print('states,classes,size,width',n,len(parts),n//len(parts),width)
def gap(k):
 best=math.inf
 for j,a in enumerate(parts):
  t=j+1
  while t<len(parts):
   b=parts[t]
   if cols[b][0]-cols[a][0]>=best:break
   best=min(best,max(abs(cols[b][m]-cols[a][m]) for m in range(k)))
   t+=1
 return best
print('separations',*(gap(k)for k in (1,2,4,8)))
