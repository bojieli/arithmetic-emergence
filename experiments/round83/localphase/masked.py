from launch import *
from array import array
from collections import defaultdict
from run import classify,stats
def samples(exe,n,m1,p,T,tw=1,both=0,first=1,second=1,count=5):
 data=f'{n} {tw} {T//2} -1\n{m1} .01 1 {p} 0 {both} {first} {second}\n'+launch(2*pi/n,m1)
 raw=array('d',subprocess.check_output([exe],input=data.encode()))
 assert len(raw)==2*T*550*count
 for j in range(0,len(raw),550):
  sig=[m.fsum(raw[i:i+50])/50 for i in range(j,j+550,50)]
  yield tuple(m.fsum(a*b for a,b in zip(sig[s:s+9],(1,8,28,56,70,56,28,8,1)))/256 for s in range(3))
def measure(sample,ref=None,fixed=False):
 group=(sample,) if ref==None else (sample,ref)
 total=sum(b*b for a,b,c in group)
 cosine=sum(b*(a+c) for a,b,c in group)/(2*total) if total else 0.
 d=m.sqrt(max(0.,1-cosine*cosine))
 fallback=fixed or not .01<=d<=.3
 if fallback:d=.08
 z=[1e6*complex(b,(a-c)/(2*d)) for a,b,c in group]
 if ref==None:return -z[0],fallback
 return z[0]*z[1].conjugate()/abs(z[1]) if abs(z[1])>1e-5 else 0j,fallback
def case(exe,n,k,control=None):
 T=4*round(pi/theta(disp(2*pi/n)))
 acc=defaultdict(stats)
 seen=defaultdict(set)
 firsttime=defaultdict(list)
 base=[]
 for p in range(5):
  for index,obs in enumerate(samples(exe,n,k,p,T,**(control or {}))):
   j=index%5
   t=index//5+1
   if p==0:base.append(obs)
   for mode in ['paired','fixed']+(['known'] if j==0 else []):
    v,fallback=measure(obs,base[index] if mode!='known' else None,mode=='fixed')
    cls,err=classify(v,p)
    def add(name):
     metric=acc[name+'_'+mode]
     metric[cls]+=1
     if cls!=2:metric[3]=max(metric[3],err)
    add('all')
    if t==T:add('T')
    if (p,j) not in seen[mode] and cls!=2:
     seen[mode].add((p,j))
     firsttime[mode].append(t)
     add('first')
     if fallback:add('fallback')
 for mode,signals in seen.items():
  acc['first_'+mode][2]+=(5 if mode=='known' else 25)-len(signals)
 return dict(n=n,k=k,T=T,control=control or {},stats=dict(acc),firsttime={k:[min(v),max(v)] for k,v in firsttime.items() if v})
def main():
 out=[]
 with tempfile.TemporaryDirectory() as tmp:
  exe=tmp+'/masked'
  subprocess.run(['c++','-O3','-std=c++17','masked.cpp','-o',exe],check=True)
  for n,k in [(158,3),(262,6),(404,10),(548,14),(694,18),(802,21),(946,25)]:
   out.append(case(exe,n,k))
   print(n,out[-1]['T'],*[out[-1]['stats'][key] for key in ['T_paired','T_known','first_paired','first_known','first_fixed']],flush=True)
  for c in [dict(first=0),dict(second=0),dict(tw=0)]:
   out.append(case(exe,262,6,c))
   print(c,*[out[-1]['stats'][key] for key in ['T_paired','T_known','first_paired','first_known','first_fixed']],flush=True)
 Path('masked.json').write_text(json.dumps(out,indent=1,allow_nan=False)+'\n')
if __name__=='__main__':main()

