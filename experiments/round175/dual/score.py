from run import *
import cmath
D=math.tau/5
def read(r,slot,ch):
 j=9+slot*9
 I,V,A,B=[complex(*r[t:t+2])for t in range(j,j+8,2)]
 z=V if ch else I
 phase=2*cmath.phase(z*A*B.conjugate())/D
 amp=abs(V)if ch else abs(I)/r[j+8]
 good=amp>(1e-12 if ch else 1.024e-9)and min(abs(A),abs(B))>1e-6 and(ch or r[j+8]>1e-6)
 return [int(3*round(phase)%5)if good else 5,amp,abs(A),abs(B),phase]
def expected(job):
 a,b,v,m,g=job[:5]
 return [a*b%5 if m&3==3 and g else 5,a*v%5 if m&9==9 and g else 5]
def data(name):
 job,s,r=json.loads(gzip.decompress(Path(name+'.gz').read_bytes()))
 return job,s,{round(y[0]*10):y for y in r}
if __name__=='__main__':
 for name in sorted(Path('.').glob('train*.gz')):
  j,s,r=data(name.stem);w=expected(j)
  print(name,w,'enclosed',[round(min(r[t][5:7]),5)for t in (294,374,384,385,386)])
  for c in [0,1]:
   print('channel',c,*[read(r[t],int(t>300),c)[:2]for t in [294,374,384,385,386]])
  print('joint',[(t,round(min(r[t][5:7]),3)) for t in range(370,391)if all(read(r[t],1,c)[0]==w[1]for c in (0,1))])
