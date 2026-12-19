import sys,random,math,cmath,subprocess,tempfile,json
from pathlib import Path
from array import array
src=Path('../../round101/phase')
sys.path.insert(0,str(src))
from run import read
D=math.tau/5
def reduce(n,a,s,c):
 A,B,U,V,o,_=c
 # Terms proportional to cos(P)+cos(Q) vanish under the counter average
 def f(x):return x*math.log(abs(x)) if x else 0.
 def sample(w):
  t=w*D/n
  return .008*.25*.04**s/5*sum(f(math.cos(m*t+D*(z-x*s)+p)+math.cos(3*t+2*D*(z+x*s)+B)) for m,x,p in [(4,a,A),(34,20,U),(-26,35,V)] for z in range(5))
 return read([sample(w) for w in range(o,o+n)])
def decode(d):
 r=d[3][:3]
 return d[0] if min(r)>.5*max(r) else None
def wrap(x):return abs(math.remainder(x,math.tau))
out={}
with tempfile.TemporaryDirectory() as tmp:
 exe=tmp+'/meet'
 subprocess.run(['c++','-O3','-std=c++17',str(src/'meet.cpp'),'-o',exe],check=True)
 for h in [35,-15]:
  for k in [-12,-8,-6,-3,-2,0,2,3,6,8,12]:
   g=k/1000
   rng=random.Random(104774)
   errors=[];wrong=blank=0;checks=[]
   for n in [36,84,144,300]:
    rows=[]
    for a in range(-1,5):
     for b in range(-1,5):
      p=rng.random()*math.tau
      rows.append([p+a*g,rng.random()*math.tau,p+20*g,p+h*g,rng.randrange(5*n),1])
    full=n==84 and k==8
    if full:
     data=array('d',subprocess.check_output([exe,str(n),'1'],input=(''.join(' '.join(map(str,c))+'\n' for c in rows)).encode()))
    for i,c in enumerate(rows):
     a,b=divmod(i,6);a-=1;b-=1
     if min(a,b)<0:continue
     s=(3*b)%5 or 5
     d=reduce(n,a,s,c)
     errors.append(wrap(d[1]-a*b*D-2*g*(2*a-20-h)))
     blank+=decode(d)==None
     wrong+=decode(d)!=None and decode(d)!=a*b%5
     if full:
      j=(7*i+s+1)*n
      v=read(data[j:j+n])
      assert decode(v)==decode(d)
      checks.append(wrap(v[1]-d[1]))
   out[str((h,k))]=[100-wrong-blank,wrong,blank,max(errors),max(checks,default=None)]
   print(h,k,out[str((h,k))])
Path('results.json').write_text(json.dumps(out,indent=2))
