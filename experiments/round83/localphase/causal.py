from launch import *
from masked import samples,measure
from run import classify

def evaluate(signal,ref,j,p,delay):
 streak=0
 previous=None
 first=None
 for idx in range(j+13*delay,len(signal),13):
  z,_=measure(signal[idx],ref[idx-13*delay])
  if abs(z)<=1e-5:
   streak=0
   continue
  pred=(round(cmath.phase(z)*5/(2*pi))*3)%5
  t=idx//13+1
  if first==None:first=(t,pred)
  angle=abs(cmath.phase(z*cmath.exp(-4j*pi*pred/5)))
  if angle>pi/10:streak=0
  elif previous==pred:streak+=1
  else:streak=1
  previous=pred
  if streak==8:return dict(j=j,p=p,delay=delay,immediate=first,confirmed=(t,pred))
 return dict(j=j,p=p,delay=delay,immediate=first,confirmed=None)

def case(exe,n,k,control=None):
 T=4*round(pi/theta(disp(2*pi/n)))
 rows=[]
 ref=list(samples(exe,n,k,0,T,count=13))
 for p in range(5):
  obs=list(samples(exe,n,k,p,T,count=13,**(control or {}))) if p or control else ref
  for j in range(13):
   for delay in [0,4]:
    rows.append(evaluate(obs,ref,j,p,delay))
 return dict(n=n,k=k,T=T,control=control or {},rows=rows)
def score(out):
 for delay in (0,4):
  for key in ('immediate','confirmed'):
   ok,fail,silent,late=0,0,0,0
   times=[]
   for r in out:
    for row in r['rows']:
     if row['delay']!=delay:continue
     if row[key]==None:silent+=1
     else:
      t,p=row[key]
      times.append(t)
      if row['p']==p:ok+=1
      else:fail+=1
      if t>=r['T']:late+=1
   print(key,delay,ok,fail,silent,late,min(times,default=None),max(times,default=None))
def main():
 out=[]
 with tempfile.TemporaryDirectory() as tmp:
  exe=tmp+'/causal'
  subprocess.run(['c++','-O3','-std=c++17','causal.cpp','-o',exe],check=True)
  for n,k in [(196,4),(334,8),(476,12),(584,15),(766,20),(910,24),(1054,28)]:
   out.append(case(exe,n,k))
   print(n,out[-1]['T'],flush=True)
   score([out[-1]])
  print('Combined')
  score(out)
  for c in [dict(first=0),dict(second=0)]:
   out.append(case(exe,584,15,c))
   print(c)
   score([out[-1]])
 Path('causal.json').write_text(json.dumps(out,indent=1,allow_nan=False)+'\n')
if __name__=='__main__':main()

