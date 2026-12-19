import random
rng=random.Random(3011)
def infer(rows):
 # Detector values only. Unknown gain and an arbitrary permutation fixing the launch center.
 m=1+max(j for i,j,y in rows)
 high=max(y for i,j,y in rows)
 near=[[] for k in range(m)]
 for i,j,y in rows:
  if y<.75*high:near[i].append(j);near[j].append(i)
 assert all(len(v)==2 for v in near)
 seen={0};todo=[0]
 while todo:
  for i in near[todo.pop()]:
   if i not in seen:seen.add(i);todo.append(i)
 return len(seen),min(near[0])
src=iter(open('scan.txt'))
for line in open('cases.txt'):
 m,q,L,alt=map(int,line.split()[:4])
 p=[0]+rng.sample(range(1,m),m-1)
 u=rng.random()+.1;rows=[]
 for i in range(m*(m-1)//2):
  a,b,y=next(src).split()
  rows.append((p[int(a)],p[int(b)],float(y)*u))
 d,j=infer(rows)
 print(m,q,L,alt,d,p.index(j))
assert next(src,None)==None
