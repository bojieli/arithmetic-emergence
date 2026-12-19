from run import *
import math,cmath,bisect,itertools,sys,gzip
p=Path('data.jsonl')
with (open(p) if p.is_file()else gzip.open('data.jsonl.gz','rt'))as f:raw=[json.loads(x)for x in f]
assert len(raw)==len(jobs)
trial=[r for key,r in raw]
refs={tuple(j):r for j,r in json.loads(Path('../../round139/transport/focus.json').read_text())}
delta=math.tau/5;eta=1+.04*(.2*math.log(84.79318771573914)-.8);c=(1+1/eta)/2*math.sqrt((1+eta*eta)*.5*(1+.20890894205034952))
def decode(v):
 a,b,m=v;target=m*a*b.conjugate()
 return 3*round(cmath.phase(target*target)/delta)%5 if min(abs(a),abs(b))>1e-6 and abs(m)>1e-12 else 5
def bins(r,place=0):
 t=r[10+18*place:28+18*place]
 return [[complex(*t[offset:offset+2])for offset in range(start,start+6,2)]for start in (0,6,12)]
def decision(r,place=0):return [decode(v)for v in bins(r,place)]
def first(rows,place=0,k=3):
 d=[decision(x,place)for x in rows]
 return next(([i/10,y[0]]for i,y in enumerate(d)if i>=k-1 and y[0]!=5 and all(v==[y[0]]*3 for v in d[i+1-k:i+1])),None)
def phase(r):
 return list(itertools.accumulate((-math.remainder(b[8]-a[8],math.tau)for a,b in zip(r,r[1:])),initial=0))
def timing(r,rest):
 ref=phase(rest);a=phase(r)
 def age(v):
  j=max(1,bisect.bisect_left(ref,v));assert j<len(ref) and v>=0
  return .1*(j-1+(v-ref[j-1])/(ref[j]-ref[j-1]))
 v=[(y[4]-x[4])/(.1*c)for x,y in zip(r,r[1:])]
 tau=list(itertools.accumulate((.1*math.sqrt(1-b*b)for b in v),initial=0))
 t=list(map(age,a))
 j=round(first(r)[0]*10) if first(r)else len(t)-1
 return dict(v_min=min(v),v_max=max(v),slope_min=min(b-a for a,b in zip(a,a[1:])),phase=a[j],proper=tau[j],inferred=t[j],err=max(abs(x-y)for x,y in zip(t[:j+1],tau[:j+1]))/tau[j],end_err=max(abs(x-y)for x,y in zip(t,tau))/tau[-1],enclosed=r[j][6:8],min_amp=min(y[9]for y in r)/r[0][9])
scores=[]
for i,(key,r)in enumerate(raw):
 a,b,v,g,ca,p,focus=key
 row=dict(job=key,first=first(r,k=1),triple=[first(r,j)for j in range(3)],end=decision(r[-1]),individual=[sum(z!=5 for y in r for z in decision(y,j))for j in range(3)])
 if ca:
  row.update(Q0=r[0][2],max_neg=max(y[3]for y in r),drift=max(abs(y[2]/r[0][2]-1)for y in r),**timing(r,trial[4 if focus else 9]))
 if ca and not p:
  prior=refs[8,1,a,b,v,1,g,120,ca,focus]
  row['compare']={str(j):max(abs(x[j]-y[j])if j!=8 else abs(math.remainder(x[j]-y[j],math.tau))for x,y in zip(r,prior))for j in range(2,10)}
  row['diff']=sum(m!=t for x,y in zip(r,prior)for place in range(3) for m,t in zip(decision(x,place),y[10+3*place:13+3*place]))
 print(i,row)
 scores.append(row)
def sample(frame,loc,rad):
 a=b=m=0j
 n=40*rad
 for j in range(-n,n):
  u=3*(j+loc+240)+64
  assert u>=64 and u+3<=len(frame)
  f=complex(*frame[u:u+2]);h=math.cos(math.pi*j/(2*n))**16
  rot=cmath.exp(-1j*delta*(j%5))
  a+=h*f;b+=h*rot*f;m+=h*rot*frame[u+2]
 return [.005*a/8,.005*b/8,.01*m/8]
def pherror(r,target=4):
 a,b,m=r
 return abs(math.remainder(cmath.phase((m*a*b.conjugate())**2)-2*target*delta,math.tau))
def absrow(z):return [abs(v)for v in z]
audit=[]
for t in range(270,296):
 loc=round(trial[0][t][4]*40)
 for ir,rad in enumerate([1,2,4]):
  active,A,B,clock,_,zero,noc,rotate=[sample(z[t],loc,rad)for z in trial[:8]]
  overlay=[a+b-c for a,b,c in zip(A,B,clock)]
  diff=[x-y for x,y in zip(active,overlay)]
  audit.append(dict(t=t,loc=loc,rad=rad,active=absrow(active),decision=decode(active),phase=pherror(active),omissionA=absrow(B),omissionB=absrow(A),clock=absrow(clock),zero=absrow(zero),overlay=absrow(overlay),false=decode(overlay),exclusion=absrow(diff),clock_free=absrow(noc),no_clock=decode(noc),clock_effect=abs(active[2]-noc[2]),rotation=decode(rotate),rotation_residual=abs(rotate[2]-active[2]*cmath.exp(1j*delta)),reconstruction=absrow([x-y for x,y in zip(active,bins(trial[0][t])[ir])])))
print('overlays',sum(x['false']!=5 for x in audit))
for x in audit:
 if x['t']==289:print(x)
Path('results.json').write_text(json.dumps(dict(scores=scores,audit=audit),indent=1))
import collections
for i,r in enumerate(trial):
 print('labels',i,sorted(collections.Counter(x for z in r for x in decision(z)).items()))
old=c
c*=math.sqrt(1-.96*.20890894205034952/64/(1+.20890894205034952))
print('finite c',old,c,timing(trial[0],trial[4]))
for r in [audit,[x for x in audit if 287<=x['t']<=289]]:
 print('windows',len(r))
 for k in ('overlay','clock_effect','rotation_residual'):
  print(k,max((x[k][2]if k=='overlay'else x[k])/x['active'][2] for x in r))
 print('V bounds',min(x['active'][2]for x in r),max(x['overlay'][2]for x in r))
 print('phase err',max(x['phase']for x in r))
