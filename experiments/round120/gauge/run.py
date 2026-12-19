from pathlib import Path
import tempfile,subprocess,math,cmath,json,sys
from array import array
s=Path('original.cpp').read_text()
s=s.replace('int gap,full;', 'int gap,full,xx;').replace('X(2*P),Y(P==5?100:gap==10?40:20)','X(xx),Y(50)')
s=s.replace('idx(x+d,y,z,n)','idx(x+d,y,z-q*((x+d)-mod(x+d,X))*(y-8),n)')
s=s.replace('if(x%P==a)','if(x%5==a)').replace('(full?0.:1./P)','0.').replace('b*z*N','b*mod(z+full*10*x,P)*N')
s=s.replace('int main(){','int main(int argc,char **argv){xx=atoi(argv[1]);').replace('E=eps;','E=1;')
s=s.replace('for(double &x:profile)x*=10./P;', 'for(double &x:profile)x*=100./(X*P);')
s=s.replace('    if(P==5||unfiltered)', '    if(true)')
def links():
 for x in range(50):
  for y in range(50):
   h=lambda x,y:x*(y-8-(y-8)%5)
   for d in (5,-5):
    assert (h((x+d)%50,y)-h(x,y))%25==0 and (h(x,(y+d)%50)-h(x,y)-d*x)%25==0
   for d in (-5,-1,1,5):
    assert ((x-x%10)*(y-8)+(x%10+d-(x+d)%10)*(y-8)-(((x+d)%50)-(x+d)%10)*(y-8))%25==0
    assert ((x-x%10)*(y-8)+x%10*d-x*d-(x-x%10)*((y+d)%50-8)+2*(x-x%10)*d)%25==0
def batch(n,config):
 raw=[]
 for q in [0,1]:
  tasks=[t for t in config if t[0]==q]
  raw.append(f'25 40 {q} 10 {len(tasks)}\n')
  for q,c,a,b,e,T in tasks:raw.append(f'{a} {b} .1 {T} {e} {c} .001\n')
 r=array('d',subprocess.check_output([exe,str(n)],input=''.join(raw).encode()))
 out={};k=0
 for t in sorted(config,key=lambda v:v[0]):
  T=t[-1];frames=[list(r[k:k+40])];k+=40;peak=0
  for j in range(T):
   frames.append(list(r[k:k+40]));peak=max(peak,r[k+40]);k+=41
  assert peak<1
  out[t]=frames
 assert k==len(r)
 return out
def decode(frames):
 for i,row in enumerate(frames):
  x,y=[sum(v*cmath.exp(-1j*math.tau*k*j/40) for j,v in enumerate(row))/20 for k in [1,9]]
  if min(abs(x),abs(y))>1e-10:
   return [i,round(2*(9*cmath.phase(x)-cmath.phase(y))*5/math.tau)*3%5]
 return [None,None]
def dist(x,y):return max(abs(a-b) for f,g in zip(x,y) for a,b in zip(f,g))
pairs=[(1,0),(0,1),(0,0),(1,-1)]
links()
with tempfile.TemporaryDirectory() as tmp:
 exe=tmp+'/s'
 Path(exe+'.cpp').write_text(s)
 subprocess.run(['c++','-std=c++17','-O3',exe+'.cpp','-o',exe],check=True)
 runs={}
 for e in [0,.125,.5,.0625,.03125]:
  ab=[(a,b) for a in range(-1,5) for b in range(-1,5) if e!=.5 or min(a,b)>=0] if e in [0,.125,.5] else [(1,2),(4,3)]
  configs=[(q,c,a,b,e,8 if (a,b) in [(1,2),(4,3)] else 2) for a,b in ab for q,c in pairs]
  u=batch(10,configs)
  v=batch(50,[z for z in configs if z[2:4]==(4,3)]) if e in [0,.125] else {}
  totals=[0]*4;false=0;diff=[0.,0.];later=[]
  for a,b in ab:
   profiles=[u[q,c,a,b,e,8 if (a,b) in [(1,2),(4,3)] else 2]for q,c in pairs]
   for j,row in enumerate(profiles):
    t,p=decode(row[:3])
    if min(a,b)>=0:totals[j]+=p==(a*b%5 if j<2 else 0)
    else:false+=p!=None
   for j in range(2):
    x,y=profiles[2*j:2*j+2]
    diff[j]=max(diff[j],dist(x[:3],y[:3]))
    if len(x)>3:later.append(dist(x,y))
  row=dict(e=e,totals=totals,false=false,early=diff,later=later,full=max((dist(v[t],u[t]) for t in v),default=None))
  print(row,flush=True);runs[str(e)]=row
 Path('results.json').write_text(json.dumps(runs,indent=2))
