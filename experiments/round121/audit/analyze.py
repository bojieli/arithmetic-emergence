import cmath,math,json
from pathlib import Path
raw=json.loads(Path('cover.json').read_text())
orig=json.loads(Path('../slow/results.json').read_text())
delta=math.tau/5
def decode(z):
 return 3*round(cmath.phase(z*z)/delta)%5 if abs(z)>1e-12 else None
def first(z):return complex(*z[2:4])
r={tuple(key):{int(t):v for t,v in values.items()}for key,values in raw}
base={}
for d,rows in orig.items():
 for a,b,q,g,f in rows:
  for entry in f:base[a,b,q,int(d),g,entry[0]*int(d)]=complex(*entry[4:6])
summary={}
for d in [1,8,32,128]:
 rows=[];blank=[];shifts=[];diff=[];cover=[];localscore=[0]*25;peaks=[];t1errors=[]
 for (a,b,q,D,g,alpha,beta),vals in r.items():
  if D!=d or alpha or beta:continue
  for t,v in vals.items():
   key=a,b,q,d,g,t
   if key in base:diff.append(abs(first(v)-base[key]))
   cover.append(v[1]);peaks.append(v[0])
  active=min(a,b)>=0 and g
  if not active:
   blank.extend(abs(first(v))for v in vals.values());continue
  phase=cmath.exp(1j*delta*q*a*b)
  if d!=128:
   for t,v in vals.items():
    shifts.append(abs(first(v)-phase*first(r[0,b,q,d,g,0,0][t])))
  k=.20890894205034952/d**2;C=12*(1+.20890894205034952)
  pred=.04*g*k*.01/25*(1-k*4*math.sin(math.pi/5)**2/C)*phase*[2,-1,0,0,-1][b]
  t1errors.append(abs(first(vals[1])-pred))
  z=first(vals[4*d]);rows.append((abs(z),decode(z)==q*a*b%5))
  if q==1:
   local=vals[4*d][4:]
   for i in range(25):localscore[i]+=decode(complex(*local[2*i:2*i+2]))==a*b%5
 summary[d]=dict(n=len(rows),hits=sum(v for x,v in rows),peak=max(peaks),floor=min(x for x,v in rows),omitted=max(blank),max_cover=max(cover),archive_diff=max(diff),max_t1_err=max(t1errors),max_shear=max(shifts,default=None),local=localscore)
tests=[]
for (a,b,q,d,g,alpha,beta),vals in r.items():
 if not (alpha or beta)or min(a,b)<0:continue
 z=first(vals[4*d]);expected=first(r[a,b,q,d,g,0,0][4*d])*cmath.exp(1j*(beta-alpha))
 tests.append([alpha,beta,decode(z),q*a*b%5,abs(z-expected)])
angles={}
for alpha,beta,*_ in tests:
 key=f'{alpha},{beta}'
 rows=[t for t in tests if t[:2]==[alpha,beta]]
 angles[key]=dict(n=len(rows),correct=sum(t[2]==t[3]for t in rows),one_turn=sum(t[2]==(t[3]+1)%5 for t in rows),max_shift_error=max(t[4]for t in rows))
out=dict(stats=summary,angles=angles)
print(json.dumps(out,indent=1));Path('results.json').write_text(json.dumps(out,indent=1))
probes=[]
for d in (1,8,32,128):
 for q in (1,-1,0):
  launches=[]
  for (a,b,Q,D,g,alpha,beta),vals in r.items():
   if d!=D or q!=Q or alpha or beta:continue
   local=vals[4*d][4:]
   launches.append((a,b,g,[complex(*local[2*i:2*i+2])for i in range(25)]))
  for mask in range(1,32):
   m=[(a,b,g,sum(loc[5*i]for i in range(5)if mask>>i&1)/mask.bit_count())for a,b,g,loc in launches]
   act=[(a,b,z)for a,b,g,z in m if min(a,b)>=0 and g]
   off=[z for a,b,g,z in m if min(a,b)<0 or not g]
   probes.append(dict(d=d,q=q,mask=mask,n=len(act),ok=sum(decode(z)==q*a*b%5 for a,b,z in act),floor=min(abs(z)for a,b,z in act),blank=sum(decode(z)==None for z in off),omitted=len(off)))
Path('rows.json').write_text(json.dumps(probes,indent=1))
for x in probes:
 if x['mask']==31:print(x)
