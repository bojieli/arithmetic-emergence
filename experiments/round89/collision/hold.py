from secondary import *
def classify(y):
 amps=[0]+[2*sum(a*b for a,b in zip(v(k),y))/360 for k in range(1,61)]
 valid=[]
 for k in range(1,31):
  z,t=amps[k],amps[2*k]
  if min(abs(z),abs(t))>1e-11 and .8<=abs(z)/abs(t)<=1.25:
   valid.append((min(abs(z),abs(t)),k,3*round(5*cmath.phase(z*z*t.conjugate())/tau)%5))
 return max(valid)[1:] if valid else None
def trial(key):
 L,delay=key;ix=0;N=5*L
 f=array('d',subprocess.check_output([exe[delay],str(L),'1']))
 scores={}
 mx=0.
 for a in range(-1,5):
  for b in range(-1,5):
   s=next((i for i in range(1,6) if 2*i%5==b),8) if a>=0 else 8
   truth=None if s>5 else (s+1,360//L,a*b%5)
   traces=[]
   for t in range(7+delay):
    y=f[ix:ix+N];ix+=N
    traces.append(y)
    if not delay and t==s+1:mx=max(mx,max(abs(next(coeff(y,L,k))/p-1) for k,p in enumerate(predicted(L,s,a,1),1)))
   for shift in [0,7,43,137,301]:
    for digits in ([-1] if delay else [-1,12,11,10]):
     counts=scores.setdefault(digits,[0]*6)
     seen=None
     for t,y in enumerate(traces):
      window=[y[(shift+j)%N] for j in range(360)]
      pair=classify(window if digits<0 else [round(z,digits) for z in window])
      if pair:
       seen=(t,*pair);break
     if truth==None:counts[0 if seen==None else 1]+=1
     elif seen==None:counts[2]+=1
     elif seen==truth:counts[3]+=1
     elif seen[1:]==truth[1:]:counts[4]+=1
     else:counts[5]+=1
 assert ix==len(f)
 print(key,mx,scores,flush=True)
 return dict(L=L,delay=delay,maxerr=mx,counts=scores)
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as tmp:
  exe={}
  for delay in [0,2]:
   src=Path('meet.cpp').read_text()
   if delay:
    src=src.replace('if(b>=0){','for(int t=0;t<=8;t++){ if(t==2 && b>=0){').replace('for(int t=0;t<=6;t++){','').replace('if(t==6)','if(t==8)').replace('u[id(x,sep,z,w)]=','u[id(x,sep,z,w)]+=')
   e=tmp+'/t'+str(delay);exe[delay]=e;Path(e+'.cpp').write_text(src)
   subprocess.run(['c++','-O3','-std=c++17',e+'.cpp','-o',e],check=True)
  with ThreadPoolExecutor(4) as pool:out=list(pool.map(trial,[(l,d) for d in [0,2] for l in (72,120,180,360)]))
 Path('hold.json').write_text(json.dumps(out,indent=1))
