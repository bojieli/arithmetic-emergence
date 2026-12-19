from model import *
import spectrum as spc
import json
from math import sin,sqrt,atan2,hypot,pi,acos
R00=float(R0)
def response(l,ch):
 if not l:return R00
 x,y=1+spc.eta-spc.tau*l,1+1/spc.eta-spc.tau*l
 g=spc.tau*(x*y*(float(ga)*y+float(gb)*x)-2*(x+y))
 angle=spc.temporal(l)[0]*.8
 return 2*l*g/(angle*sin(angle))*(1 if ch else (1-l/spc.C)**2)
dirs=[(1,0,0),(2,-3,6)]
def states(e,p,d):
 k=[e*.2*p*x/hypot(*d) for x in d]
 K,W=spc.weight(e)
 lead=W*sum(spc.sc(5*x) for x in k)
 return {n:(w,lead+K*l) for n,w,l,v in spc.spatial(k)}
def weak(j):
 e=2**-j
 bins={}; detuning=1
 for p in [0,.02,.35,1.1,2]:
  for d in (dirs if p else dirs[:1]):
   for n,(w,l) in states(e,p,d).items():
    if l:
     z=abs(2*math.cos(.8*spc.temporal(l)[0])+2*math.cos(.8*spc.temporal(spc.C-l)[0]))
     detuning=min(z,detuning)
    r=response(l,n[0])
    for name in ['all','charged' if n[0] else 'neutral']+(['rest'] if not p else []):
     group=bins.setdefault(name,dict(count=0,error=0.,low=100.,high=-100.))
     group['count']+=w
     group['low']=min(group['low'],r)
     group['high']=max(group['high'],r)
     if abs(r/R00-1)>group['error']:group.update(error=abs(r/R00-1),mode=n,p=p,axis=d)
 assert detuning>1e-10
 assert bins['all']['count']==5625
 l=float(k0*raw.ell)*e*e
 return dict(e=e,bins=bins,min_trace_offset=detuning,matched=1-(1-l/spc.C)**2)
def w(t):
 if t>D('1.4'):return omega(t)
 return D(str(acos(float(t)/2)/.8))
def finite(e,P,ch,l):
 m,d,t=transfer(l,e,P,ch,blocks=True)
 if d<0:return dict(stable=False,reason='complex')
 if abs(m)+d.sqrt()>=2:return dict(stable=False,reason='real')
 z=m+(d.sqrt() if t>=0 else -d.sqrt())
 ref=trace(l)
 W=w(z)
 return dict(stable=True,H=float(W/e),shift=float(W/w(ref)-1) if l else None,
             sign_change=(t*(ref+trace(C-l))<0))
labels={'smooth':(0,0,0,0),'charged1':(1,4,0),'charged2':(2,4,0),'matched':(0,0,0,1),'highest':(0,2,2,2)}
def test(j):
 e=D(2)**-j
 out=[]
 for p in [0,.02,.35,1.1,2]:
  for d in (dirs if p else dirs[:1]):
   states0=states(float(e),p,d)
   for name,n in labels.items():
    l=D(str(states0[n][1]))
    if not p and name in ['charged2','matched']:l=k0*raw.ell*e*e
    for P in map(D,['.001','.1','1','5']):
     a,b=[finite(e,x,n[0]!=0,l) for x in [P,-P]]
     row=dict(j=j,p=p,axis=d,mode=name,phi=float(P),l=float(l),plus=a,minus=b)
     if l and a['stable'] and b['stable']:
      row.update(odd=(b['shift']-a['shift'])/float(2*P*g0),even=.5*(a['shift']+b['shift']))
     out.append(row)
 return out
if __name__=='__main__':
 weak_records=[weak(j) for j in range(13)]
 print('weak all rest matched')
 for line in weak_records:print(line['e'],*[round(line['bins'][name]['error'],10) for name in ['all','rest']],line['matched'])
 print('min offset',min(r['min_trace_offset'] for r in weak_records))
 high=[dict(l=l,charged=response(l,1),neutral=response(l,0)) for l in [1.,spc.C/2,.9*spc.C,.999*spc.C,spc.C]]
 print(high)
 records=[r for j in range(13) for r in test(j)]
 for P in [.001,.1,1,5]:
  rows=[r[s] for r in records if r['phi']==P for s in ['plus','minus']]
  print('P',P,len(rows),sum(not x['stable'] for x in rows),sum(x.get('sign_change',False) for x in rows))
  print('fine, zero gap',[r['plus']['H'] for r in records if r['phi']==P and r['j']==12 and not r['p'] and r['mode']=='smooth'])
  print('fine, massless wave at .02',[(r.get('odd'),r.get('even')) for r in records if r['phi']==P and r['j']==12 and r['p']==.02 and r['mode']=='smooth'])
 print('unstable',[(r['j'],r['p'],r['mode'],r['phi'],s) for r in records for s in ['plus','minus'] if not r[s]['stable']][:15])
 Path('scan.json').write_text(json.dumps(dict(weak=weak_records,high=high,finite=records),separators=(',',':'))+'\n')
