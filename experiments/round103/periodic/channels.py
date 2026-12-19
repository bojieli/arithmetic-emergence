import json,math,statistics
from pathlib import Path
def analyze(path):
 x={};y={};S1=[];S2=[]
 for l in path.read_text().splitlines():
  a=l.split();t=int(a[1])
  if a[0]=='gradient':x[t]=math.atan2(float(a[3]),float(a[2]))
  elif a[0]=='bands':
   y[t]=(float(a[5]),math.atan2(float(a[8]),float(a[7])))
   if t>10848:S2.append(float(a[2]))
  elif a[0].isdigit():
   if t==0:M,J=float(a[16]),float(a[24])
   if t>10848:S1.append(float(a[26]))
 assert len(S1)==len(S2)==452
 s1,s2=math.fsum(S1)/J,math.fsum(S2)/J
 tr=[t for t in x if t>=10848 and y[t][0]>.01*M]
 out=dict(source1=s1,source2=s2,n=len(tr),candidates=[])
 if abs(s1)<.05:return out
 for p,q in [(2,-1),(1,2),(3,1),(1,-3)]:
  diff=abs(s2/s1-q/p)
  dq=statistics.median(abs(math.remainder(p*x[t]+q*y[t][1],math.tau)/q) for t in tr) if tr else None
  out['candidates'].append(dict(order=[p,q],error=diff,median_gradient_error=dq,compatible=diff<.05 and dq!=None and dq<.01))
 return out
if __name__=='__main__':
 z={p.name:analyze(p) for p in sorted(Path('.').glob('packet?.txt'))}
 Path('channels.json').write_text(json.dumps(z,indent=2)+'\n')
 print(z)
