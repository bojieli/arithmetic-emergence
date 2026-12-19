from pathlib import Path
from array import array
import math,subprocess,tempfile,random,json
delta=math.tau/5
def check():
 count=0
 for q in [1,-1]:
  for d in [1,-4]:
   def perm(x,y,z):return ((x+d)%50,y,(z+q*d*y)%5)
   def move(x,y,z):return ((x+dx)%50,(y+dy)%40,(z+q*x*dy)%5)
   for x in range(50):
    for y in range(40):
     for z in range(5):
      for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)]:
       assert perm(*move(x,y,z))==move(*perm(x,y,z))
       count+=1
 return count
def compare():
 r=random.Random(106655)
 parameters=[];keys=[]
 for a in range(5):
  for b in range(1,5):
   s=next(t for t in range(1,6) if 2*t%5==b)
   d=(a+1)%5-a
   o=r.randrange(60)
   alpha=r.random()*math.tau
   phases=[r.random()*math.tau for x in range(50)]
   parameters.append([a,b,o,3,alpha,*phases,*phases])
   new=[phases[(x-d)%50] for x in range(50)]
   parameters.append([a+d,b,o,3,alpha,*[v-4*d*s*delta for v in new],*[v+4*d*s*delta for v in new]])
   keys.append((a,b,d))
 with tempfile.TemporaryDirectory() as tmp:
  exe=tmp+'/test'
  subprocess.run(['c++','-std=c++17','-O3','field.cpp','-o',exe],check=True)
  inp=''.join(' '.join(map(str,k))+'\n' for k in parameters)
  vals=array('d',subprocess.check_output([exe,'12','1','5'],input=inp.encode()))
 assert len(vals)==len(keys)*2*168
 out=[]
 for i,(a,b,d) in enumerate(keys):
  start=2*i*168
  error=max(abs(vals[j]-vals[j+168]) for j in range(start,start+168))
  assert error<1e-13 and (a*b)%5!=((a+d)*b)%5
  out.append(dict(a=a,b=b,d=d,error=error))
 return out
if __name__=='__main__':
 results=dict(permutations=check(),cases=compare())
 print(results['permutations'],max(x['error'] for x in results['cases']))
 Path('shear.json').write_text(json.dumps(results,indent=1))
