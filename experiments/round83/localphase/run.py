from launch import *
from array import array
from collections import defaultdict
from statistics import mean

def observe(exe,n,m1,p,T,tw=1,both=0,first=1,second=1):
 q=2*pi/n
 data=f'{n} {tw} {T//2} -1\n{m1} .01 1 {p} 0 {both} {first} {second}\n'+launch(q,m1)
 raw=array('d',subprocess.check_output([exe],input=data.encode()))
 count=5+int(n%5==0)
 assert len(raw)==2*T*count*200
 # Return actual double-precision fields at the local detector locations.
 return raw
def detect(u,q,Q):
 a,b,c,d=u
 h=2*m.cos(Q)
 g=2*m.cos(q)-h
 l=(a-h*b+c)/g
 r=(b-h*c+d)/g
 def z(x,y):
  return 1e6*complex(x,(m.cos(q)*x-y)/m.sin(q))
 return z(l,r),z(b,c)
def readings(raw,pos,q,Q,digits=0):
 def total(j):
  if not digits:return m.fsum(raw[j:j+10])*.1
  # Integer quantization steps 10^-digits, rounding ties to even.
  scale=10**digits
  count=0
  for u in raw[j:j+10]:
   a,b=u.as_integer_ratio()
   div,rem=divmod(a*scale,b)
   count+=div+int(2*rem>b or (2*rem==b and div%2))
  return count/(10*scale)
 cols=[[total(pos+50*i+10*x) for x in range(5)] for i in range(4)]
 sig=[detect([row[x] for row in cols],q,Q) for x in range(3)]
 return sig+[detect([m.fsum(row)/5 for row in cols],q,Q)]
def classify(zz,p):
 err=abs(cmath.phase(zz*cmath.exp(-4j*pi*p/5)))
 if abs(zz)<=1e-5:return 2,err
 pred=round(cmath.phase(zz)*5/(2*pi))*3%5
 return int(pred!=p),err
def stats():return [0,0,0,0.]
def case(exe,n,k,control=None):
 q=2*pi/n
 Q=q*(5*k-2)
 T=4*round(pi/theta(disp(q)))
 cols=5+int(n%5==0)
 acc=defaultdict(stats)
 stamp=defaultdict(set)
 firsttime=defaultdict(list)
 base={}
 shifted=[]
 for p in range(5):
  raw=observe(exe,n,k,p,T,**(control or {}))
  for t in range(1,2*T+1):
   if cols==6:
    j=((t-1)*cols+5)*200
    edge=[m.fsum(raw[i:i+10]) for i in range(j,j+200,10)]
    if p==0:shifted.append(edge)
    else:assert edge==shifted[t-1]
   for j in range(5):
    pos=((t-1)*cols+j)*200
    rot=cmath.exp(-1j*q*(n*j//5))
    def add(label,z,y):
     metric=acc[label]
     i,err=classify(z,p)
     metric[i]+=1
     if i!=2:metric[3]=max(metric[3],err)
    for dd in ([0,14,13,12,11,10] if t==T and not control else [0]):
     for x,(v,un) in enumerate(readings(raw,pos,q,Q,dd)):
      key=(t,j,x,dd)
      if p==0:base[key]=v
      ref=base[key]
      relative=(v*ref.conjugate()/abs(ref)) if abs(ref)>1e-5 else 0j
      if dd:
       add(f'digits{dd}_{x}',-v*rot,x)
       continue
      for method,z in [('informed',-v*rot),('blind',-v),('relative',relative),('plain',-un*rot)]:
       tag=method+str(x)
       if t==T:add('T_'+tag,z,x)
       add('all_'+tag,z,x)
       if (p,j) not in stamp[tag] and abs(z)>1e-5:
        stamp[tag].add((p,j))
        firsttime[tag].append(t)
        add('first_'+tag,z,x)
 for tag,signals in stamp.items():
  acc['first_'+tag][2]+=25-len(signals)
 return dict(n=n,k=k,T=T,control=control or {},alias_ticks=2*T if cols==6 else 0,
      stats=dict(acc),firsttime={k:[min(v),max(v)] for k,v in firsttime.items() if v})
def main():
 out=[]
 with tempfile.TemporaryDirectory() as tmp:
  exe=tmp+'/local'
  subprocess.run(['c++','-O3','-std=c++17','local.cpp','-o',exe],check=True)
  for n,k in [(228,5),(838,22),(194,4),(298,7),(370,9),(512,13),(620,16),(730,19)]:
   out.append(case(exe,n,k))
   print(n,out[-1]['T'],*[out[-1]['stats']['T_'+x] for x in ['informed0','informed1','informed2','relative0','blind0','plain0','informed3']],flush=True)
  for c in [dict(first=0),dict(second=0),dict(tw=0),dict(both=1)]:
   out.append(case(exe,228,5,c))
   print(c,*[out[-1]['stats']['T_'+x] for x in ['informed0','informed1','informed2','relative0','blind0','plain0','informed3']],flush=True)
 Path('results.json').write_text(json.dumps(out,indent=1,allow_nan=False)+'\n')
if __name__=='__main__':main()

