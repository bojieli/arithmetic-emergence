from pathlib import Path
import random,json
def cases():
 r=random.Random(106031)
 out=[]
 for d in [2,3,4]:
  for i in range(5):
   w=[1.]*d if i==0 else [r.uniform(.8,1.4) for j in range(d)]
   z=[3*x/sum(w) for x in w]
   out.append(dict(dim=d,w=z,name=f'p{d}{i}',compact=False))
 for d in [3,4]:out.append(dict(dim=d,w=[3/d]*d,name='c'+str(d),compact=True))
 for d in [2,3,4]:out.append(dict(dim=d,w=[1.]+[2/(d-1)]*(d-1),name='t'+str(d),compact=False))
 return out
if __name__=='__main__':
 Path('graphs.txt').write_text(''.join(' '.join(map(str,[x['name'],x['dim'],int(x['compact']),*x['w']]))+'\n' for x in cases()))
