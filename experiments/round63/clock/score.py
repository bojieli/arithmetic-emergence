from forecast import *
import statistics
names=['projected','kinematic','prior','static','pilot']
def raw(p):
 s,d,age=p['s'],p['d'],p['age']
 records={}
 for line in Path(f'late{s}_{d}_{age}.txt').read_text().splitlines():
  vals=list(map(float,line.split()))
  assert len(vals)==14 and all(map(math.isfinite,vals))
  R,k,axis,v,j,t=vals[:6]
  assert axis==d and s/100==v and (j<2 and k==-1 or j>=2 and int(k)//4==int(j)-2)
  data=records.setdefault((int(R),int(k) if j>=2 else -int(j)-1),[])
  assert abs(t-.2*(len(data)-(age if j<2 else 0)))<1e-6
  data.append(vals[6:])
 assert len(records)==12 and all(len(x)==(601+age if k<0 else 601) for (R,k),x in records.items())
 ctr=records[8,-1]
 early=[list(map(float,line.split())) for line in Path(f'early{s}_{d}.txt').read_text().splitlines()]
 assert [z[1:] for z in early[:age+1]]==[z[:2] for z in ctr[:age+1]]
 assert max(map(abs,signal(ctr,6)))<1e-12
 return ctr,records[8,-2],{k:v for k,v in records.items() if k[1]>=0}
def decode(z,ref):
 # No truth label enters the receiver.
 out=[]
 for u,r in zip(z,ref):
  angle=cmath.phase(u*r.conjugate())
  ok=abs(u)>=.0002 and abs(r)>=.0004
  out.append((ok,angle,round(4*angle/math.pi)%8 if ok else -1,u.real*(r.real/abs(r))+u.imag*(r.imag/abs(r))))
 return out
def phases(z,ref,k):
 a=decode(z,ref);theta=k*math.pi/4.
 def interval(from_):
  vals=a[from_:]
  err=[math.remainder(s-theta,math.tau) for _,s,_,_ in vals]
  rms=math.sqrt(statistics.fmean(x*x for x in err))
  mx=max(map(abs,err))
  valid=sum(q[0] for q in vals)
  correct=sum(q[2]==k for q in vals)
  binary=sum(q[0] and q[3]*math.cos(theta)>0 for q in vals) if k in [0,4] else None
  return dict(valid=valid,correct=correct,all8=correct==len(vals),rms=rms,max_abs=mx,fine=valid==len(vals) and rms<.1 and mx<.2,
             sign=binary,sign_pass=binary==len(vals) if binary is not None else None,margin=min(q[3]*math.cos(theta) for q in vals) if k in [0,4] else None)
 sparse=[a[j] for j in (480,540,600)]
 return dict(full=interval(0),late=interval(480),sparse=all(q[2]==k for q in sparse),sparse_sign=all(q[0] and q[3]*math.cos(theta)>0 for q in sparse) if k in [0,4] else None)
def score(p):
 x,pilot,records=raw(p)
 refs={name:[complex(*r) for r in values] for name,values in p['curves'].items()}
 refs['pilot']=signal(pilot[-601:],6)
 out=[]
 expected_turns=phase(list(map(cmath.phase,refs['projected'])))[-1]/math.tau
 for (R,k),y in sorted(records.items()):
  z=signal(y,6)
  spectral=[stats(y,j) for j in (4,6)]
  pred=p['rates'][str(R)]
  usable=all(q['max_step']<.9*math.pi and q['min_amp']>=threshold for q,threshold in zip(spectral,(.2,.0002)))
  turns=spectral[1]['turns']-expected_turns
  slopes={}
  for name in ['projected','kinematic']:
   err=[o['rate']/q-1 for o,q in zip(spectral,pred[name])]
   ok=max(map(abs,err))<.001 and all(abs(o['rate']-q)<abs(o['rate']-r) for o,q,r in zip(spectral,pred[name],pred['rest']))
   slopes[name]=dict(errors=err,slopes_pass=ok,passes=ok and usable and abs(turns)<.25)
  a={name:phases(z,r,k) for name,r in refs.items()}
  out.append(dict(R=R,k=k,clocks=spectral,usable=usable,turns=turns,slopes=slopes,metrics=a))
 return dict(s=p['s'],d=p['d'],age=p['age'],v=p['v'],late_speed=velocity(x[-601:]),blank=max(map(abs,signal(x[-601:],6))),records=out)
