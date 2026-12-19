import json,cmath,math,decimal,itertools
from pathlib import Path
from decimal import Decimal as D
decimal.getcontext().prec=140
def read(file):return json.loads(Path(file+'.json').read_text())
def avg(x):return math.fsum(x)/len(x)
def spread(x):return max(x)-min(x)
def fold(x):return min(x%5,-x%5)
labels=list(itertools.product(range(5),repeat=2))
allsets={(l,q,e,g):{(int(a),int(b),int(t)):v for a,b,t,*v in rows}for (l,q,n,e,g),rows in read('records')}
result={'audit':[],'histories':[]}
for (l,q,e,g),m in allsets.items():
 n=max(t for a,b,t in m)
 def cross(a,b,t,k):return m[a,b,t][k]-m[a,-1,t][k]-m[-1,b,t][k]+m[-1,-1,t][k]
 if e==10:
  z={(a,b):complex(*v[3:]) for (a,b,t),v in m.items()if t==1}
  active=[abs(z[i])for i in labels]
  off=[abs(v)for i,v in z.items()if min(i)<0]
  hit=sum(abs(z[a,b])>1e-10 and round(cmath.phase(z[a,b])*5/math.tau)%5==q*a*b%5 for a,b in labels)
  result['audit'].append(dict(l=l,q=q,correct=hit,blank=sum(v<1e-10 for v in off),floor=min(active),leak=max(off),H=m[0,0,0][2],dH=spread([m[a,b,0][2]for a,b in labels]),J1=m[0,0,1][0],initial_max_relative=max(abs(cross(a,b,t,0)/m[a,b,t][0])for a,b in labels for t in [0,1]),J2_cross=[cross(0,b,2,0)for b in [0,1,2]],U2_cross=[cross(0,b,2,1)for b in [0,1,2]]))
 if n<48:continue
 for k in (0,1):
  groups={}
  for a,b in labels:groups.setdefault((fold(b),fold(q*a*b)),[]).append((a,b))
  sym=[];sep=[];instant=[];det=[];reverse=[]
  for t in range(n+1):
   def vals(gid):return [m[a,b,t][k]for a,b in groups[gid]]
   sym.append(max(spread(vals(h))for h in groups))
   if q and (0,0,t) in allsets.get((l,-q,e,g),{}):reverse.append(max(abs(m[a,b,t][k]-allsets[l,-q,e,g][a,b,t][k])for a,b in labels))
   elif (l,q,-e,-g)in allsets:reverse.append(max(abs(m[a,b,t][k]+allsets[l,q,-e,-g][a,b,t][k])for a,b in labels))
   if not q:continue
   det.append({group:avg(vals(group))for group in groups})
   pairs=[(i,j)for i,j in itertools.combinations(groups,2)if i[1]!=j[1]]
   def gap(d,i,j):return abs(d[i]-d[j])
   instant.append(min(gap(det[-1],i,j)for i,j in pairs))
   sep.append(min(max(gap(d,i,j)for d in det)for i,j in pairs))
  def first(v):return {str(tol):next((i for i,x in enumerate(v)if x>2*(tol+max(sym[:i+1]))),None)for tol in [1e-12,1e-9,1e-6,.001]}
  result['histories'].append(dict(l=l,q=q,e=e,g=g,obs='JU'[k],min_prefix=sep,min_single=instant,first_prefix=first(sep),first_single=first(instant),symmetry_error=sym,reversal_error=reverse))
wide={tuple(case['case']):[[D(v[0])*D('.00004'),D(v[1])]for v in case['records']]for case in read('wide')+read('tiny')}
def get(a,b,e,t=2,k=0,p=100,g='.001'):return wide[a,b,1,e,g,p][t][k]
result['decimal']=[]
for k in [0,1]:
 for b in [0,1,2]:
  for e in (['10'] if b==0 else ['0.01','0.02','0.04','0.1','0.2','1','2','4','10','-10']):
   base=get(0,b,e,k=k)
   line=dict(obs='JU'[k],b=b,e=e,base=float(base),a1_a0=float(get(1,b,e,k=k)-base),a2_a0=float(get(2,b,e,k=k)-base))
   if b==2 and e!='-10':line['cross']=float(base-get(0,-1,e,k=k)-get(-1,2,e,k=k))
   result['decimal'].append(line)
result['decimal_precision_max']=max(abs(float(get(a,2,'10',t,k)-get(a,2,'10',t,k,130)))for t in range(3)for a in range(3)for k in range(2))
result['double_precision_max']=max(abs(float(get(a,2,'10',t,k))-allsets[12,1,10,.001][a,2,t][k])for t in range(3)for a in range(3)for k in range(2))
Path('results.json').write_text(json.dumps(result,indent=1)+'\n')
for r in result['histories']:print(*list(r.values())[:5],r['first_prefix'],max(r['min_prefix'],default=0),max(r['symmetry_error']),max(r['reversal_error'],default=0))
print(result['audit'][0]); print(result['decimal_precision_max'],result['double_precision_max'])
for r in result['decimal']:
 if r['b']==2 and r['e']in ('0.01','0.02','10'):print(r)
# Independent input reflection and twist reversal. Templates use one launch per orbit.
result['transfer']=[]
for k in range(2):
 def field(q,a,b,t):return allsets[12,q,10,.001][a,b,t][k]
 reps={(fold(b),fold(a*b)):(a,b)for a,b in reversed(labels)}
 for t in [2,6,8,10,37,48]:
  for start in [t,0]:
   hits=0;dif=[];err=[]
   for a,b in labels:
    dist={group:max(abs(field(-1,a,b,j)-field(1,i,l,j))for j in range(start,t+1))for group,(i,l) in reps.items()}
    truth=fold(-a*b)
    own=min(d for (r,s),d in dist.items()if s==truth)
    other=min(d for (r,s),d in dist.items()if s!=truth)
    hits+=own<other
    dif.append(other-own);err.append(own)
   result['transfer'].append(dict(obs='JU'[k],start=start,t=t,hits=hits,min_margin=min(dif),max_error=max(err)))
Path('results.json').write_text(json.dumps(result,indent=1)+'\n')
