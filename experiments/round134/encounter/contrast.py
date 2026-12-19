from run import *
from array import array
def modified():
 s=Path('encounter.cpp').read_text().replace('double A=.25*','double A=atof(argv[10])*').replace(',D=.25*',',D=atof(argv[10])*').replace('delta*mod(z+w-B)','delta*(mod(z+w-B)+atoi(argv[11]))').replace('argc>10','argc>12').replace('argc==10','argc==12').replace('nt=atoi(argv[10])','nt=atoi(argv[12])')
 return s
def acquire(job):
 out=[]
 for line in sp.check_output([exe,*map(str,job)],text=True).splitlines():
  n,peak,x,y,z,w,m,pos=map(float,line.split())
  out.append([n,peak,x,y,z,w,m,pos])
 return job,out
def jobs():
 for a in range(-1,5):
  for b in range(-1,5):
   yield (8,1,a,b,1,1,.001,40,.15,1.5,0)
   if min(a,b)>=0:yield (8,1,a,b,1,1,.001,40,.15,-1.5,0)
 for b in range(5):
  for d,q,s,g,amp,shift in [(8,1,1,0,1.5,0),(8,-1,1,.001,1.5,0),(8,0,1,.001,1.5,0),(8,1,0,.001,1.5,0),(8,1,-1,.001,1.5,0),(8,1,1,.001,1.5,1),(4,1,1,.001,1.5,0),(4,1,1,0,.25,0),(16,1,1,.001,1.5,0)]:
   yield (d,q,2,b,s,1,g,40,.15,amp,shift)
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as t:
  exe=t+'/test'
  sp.run(['c++','-O3','-std=c++17','-I../../round131/travel','-x','c++','-','-o',exe],input=modified(),text=True,check=True)
  checks=[]
  for amp in [.25,1.5]:
   def slices(a,b,p):
    return array('d',sp.check_output([exe,*map(str,(8,1,a,b,1,1,.001,40,p,amp,0,1))]))
   A=[slices(a,-1,0)for a in range(5)]
   B=[slices(-1,b,0)for b in range(5)]
   C=slices(-1,-1,.15)
   assert len(C)==400000
   # Disjoint supports, so binary equality is expected up to floating point cancellation.
   for a in range(5):
    for b in range(5):
     total=slices(a,b,.15)
     diff=max(abs(x+y+z-r)for x,y,z,r in zip(A[a],B[b],C,total))
     checks.append(diff)
  print('maximum superposition error',max(checks),flush=True)
  with ThreadPoolExecutor(4)as pool:res=list(pool.map(acquire,jobs()))
 Path('contrast.json').write_text(json.dumps(dict(checks=checks,cases=res)))
