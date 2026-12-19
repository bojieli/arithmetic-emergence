from math import comb,pi,sqrt
from cmath import exp,phase
from pathlib import Path
import json
def filter_weights(k,method):
 j=range(-4,5)
 if not method:return [exp(-2j*pi*k*x/5)/5 if abs(x)<=2 else 0 for x in j]
 w=[comb(8,x+4)/256 for x in j]
 f=[exp(-2j*pi*k*x/5) for x in j]
 for basis in [[1]*9,list(j),[x*x-2 for x in j]]:
  scale=sum(a*b*c for a,b,c in zip(f,w,basis))/sum(b*c*c for b,c in zip(w,basis))
  f=[a-scale*c for a,c in zip(f,basis)]
 return [a*b for a,b in zip(f,w)]
import sys,hashlib,statistics
def load(path):
 d={}
 for line in Path(path).read_text().splitlines():
  v=line.split();key=tuple(map(int,v[:5]));p=list(map(float,v[5:]))
  assert key not in d and len(p)%9==0 and len(p)>=9*49
  d[key]=p
 assert len(d)==990
 return d
def check():
 a=load('0.txt');b=load('../../round63/finite/samples.txt')
 assert a.keys()==b.keys() and all(len(a[k])==len(b[k]) for k in a)
 err=max(abs(x-y) for k in a for x,y in zip(a[k],b[k]))
 print('R63 max',err)
 assert err<1e-7
 return err
if __name__=='__main__':
 overlap=check()
 if '--check' in sys.argv:sys.exit()
def response(w,v):
 z=sum(sum(x*y for x,y in zip(w,v[i:i+9]))**2 for i in range(0,len(v),9))
 return 3*round(phase(z)*5/(2*pi))%5 if abs(z)>1e-24 else None,sqrt(abs(z))
def analyze(rule):
 d=load(f'{rule}.txt');out=[];rows=[]
 for blank in (0,1):
  for k in (1,2):
   for filt in (0,1):
    w=filter_weights(k,filt)
    leakage=statistics.median(response(w,x)[1] for key,x in d.items() if key[0]==blank and key[1]==-1)
    for subtract in (False,True):
     z=[]
     for (bl,a,b,f,t),p in d.items():
      if bl!=blank or f!=k:continue
      ref=d[blank,-1,b,0,t]
      assert len(p)==len(ref)
      v=[x-y for x,y in zip(p,ref)] if subtract else p
      r,mag=response(w,v)
      z.append(dict(a=a,b=b,t=t//5,product=a*b%5,pred=r,correct=r==a*b%5,magnitude=mag))
     assert len(z)==225 and sum(x['product']!=0 for x in z)==144
     non=sum(x['correct'] for x in z if x['product']);correct=sum(x['correct'] for x in z)
     q=dict(rule=rule,blank=blank,k=k,method='filter' if filt else 'direct',subtraction=subtract,correct=correct,nonzero=non,zero=correct-non,
      invalid=sum(x['pred']==None for x in z),B_only=leakage,median=statistics.median(x['magnitude'] for x in z),
      all_times=sum(all(x['correct'] for x in z if x['a']==a and x['b']==b) for a in range(5) for b in range(5)),
      nz_all_times=sum(all(x['correct'] for x in z if x['a']==a and x['b']==b) for a in range(1,5) for b in range(1,5)),
      by_time=[sum(x['correct'] for x in z if x['t']==t) for t in range(36,61,3)])
     print(rule,blank,k,filt,int(subtract),correct,non,q['all_times'],q['invalid'],round(leakage,5),round(q['median'],5))
     out.append(q);rows.append({**q,'records':z})
 return out,rows
if __name__=='__main__':
 results=[];summary=[]
 for i in range(4):
  if not Path(f'{i}.txt').exists():continue
  q,z=analyze(i);results+=z;summary+=q
 if len(summary)==64:
  lines=['# Spatial readout results','','B only is the median square-root magnitude of the doubled phase signal for a single source. Each score uses all nine observations on the moving window. Zero and nonzero refer to the correct target. The last count requires all nine times for a given input pair.','','| Write | Field | k | Readout | B subtracted | All /225 | Nonzero /144 | Zero /81 | Invalid | Always /25 | B only | Median |','|---|---|---:|---|---|---:|---:|---:|---:|---:|---:|---:|']
  for x in summary:
   vals=[['R63','matched','both cut','B short'][x['rule']],'blank' if x['blank'] else 'carrier',x['k'],x['method'],'yes' if x['subtraction'] else 'no',
    *[x[k] for k in ('correct','nonzero','zero','invalid','all_times')],f"{x['B_only']:.5g}",f"{x['median']:.5g}"]
   lines.append('| '+' | '.join(map(str,vals))+' |')
  Path('counts.md').write_text('\n'.join(lines)+'\n')
  Path('results.json').write_text(json.dumps(dict(overlap=overlap,sha256={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in Path('.').glob('?.txt')},panels=results),indent=1,allow_nan=False)+'\n')
