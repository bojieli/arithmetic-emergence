from score import *
import random
def read(key):
 v=array('d');v.frombytes(Path(key+'.bin').read_bytes())
 if sys.byteorder!='little':v.byteswap()
 return v
def classify(v,r):
 z=[]
 for x in v:
  t=sorted(x);g=[b-a for a,b in zip(t,t[1:])];i=g.index(max(g))
  if i not in (1,2) or not max(g)>0:return False
  if i==1:t=[-s for s in t[::-1]]
  z.append((t[1]-t[0])/((t[4]-t[0])*r*r))
 return min(z)>.115
def run():
 random.seed(353)
 v=read('raw');q=read('literal')
 assert len(q)==3*625*4*20
 D={};err=0.
 def check(name,x,tag):
  z=D.setdefault(name,[0,0,0]);z[0]+=1
  yes=affine(tag);hit=classify(x,r)
  z[1]+=int(yes and not hit);z[2]+=int(hit and not yes)
 for j,d in enumerate([1,2,4,8,16,32]):
  r=.04*K0/d**2
  for i,tag in enumerate(tags):
   for b in [0,1]:
    for m in range(8):
     p=((b*6+j)*625*8+i*8+m)*20+10
     x=[list(v[p+h:p+h+5]) for h in (0,5)]
     check(f'{64>>b}/{d}/{m}',x,tag)
   if d not in [1,8,32]:continue
   for m in range(4):
    p=(([1,8,32].index(d)*625+i)*4+m)*20+10
    x=[list(q[p+h:p+h+5]) for h in (0,5)]
    check('literal/'+str(m),x,tag)
    if m<2:
     idx=((j*625+i)*8+6+m)*20+10
     err=max(err,max(abs(u-w) for u,w in zip(v[idx:idx+10],q[p:p+10])))
    for h in range(2):
     gain=random.choice([-1,1])*random.uniform(.2,2.)
     bias=random.uniform(-1,1)*r**4*10
     x[h]=[gain*(u+random.uniform(-.025,.025)*r**4)+bias for u in x[h]]
     random.shuffle(x[h])
    check('perturbed/'+str(m),x,tag)
 print('max stencil difference',err)
 for name,z in D.items():
  if z[1] or z[2] or name.startswith(('literal','perturbed')):print(name,z)
 assert all(z[1]+z[2]==0 for name,z in D.items() if not name.startswith('32/'))
 Path('singlecheck.json').write_text(json.dumps(dict(error=err,counts=D),indent=1))
if __name__=='__main__':run()
