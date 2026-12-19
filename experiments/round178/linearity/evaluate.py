from run import *
import cmath
D=math.tau/5
def decoded(x):
 I,V,A,B=[complex(*x[q:q+2])for q in (0,2,4,6)]
 E=x[8]
 def channel(z,ok):
  phase=2*cmath.phase(z*A*B.conjugate())/D
  lab=3*round(phase)%5 if min(abs(A),abs(B))>1e-6 and ok else 5
  return [lab,phase]
 return [channel(I,E>1e-6 and abs(I)>1.024e-9*E),channel(V,abs(V)>1e-12)]
def signals(name,group):
 if group=='truth'and not name.startswith('offset'):
  rows=load(name)[2]
 else:
  p=Path(group)/(Path(name).name+'.gz')
  if not p.exists():return {}
  rows=json.loads(gzip.decompress(p.read_bytes()))
 out={}
 for row in rows:
  t=round(row[0]*10)
  if t==294 or 374<=t<=386:
   assert len(row)==(27 if group=='truth'else 19)
   j=(9 if group=='truth'else 1)+9*(t>300)
   out[t]=row[j:j+9]
 assert len(out)==14
 return out
def rows(group):
 for name,j,sep,off in jobs:
  t0=signals(name,'truth');t1=signals(name,group)
  if not t0 or not t1:continue
  for t,x in t0.items():
   y=t1[t];f=decoded(x);r=decoded(y)
   target=j[0]*j[1+(t>300)]%5 if j[3]&(9 if t>300 else 3)==(9 if t>300 else 3)and j[4]else 5
   out=dict(name=name,t=t,target=target,raw=x,pred=y,truth=f,forecast=r)
   out['relative']=[];out['delta']=[];out['abs']=[];out['angle']=[]
   for i in range(4):
    u=complex(*x[2*i:2*i+2]);v=complex(*y[2*i:2*i+2]);out['abs'].append(abs(u));out['delta'].append(abs(u-v));out['relative'].append(abs(u-v)/max(abs(u),1e-40));out['angle'].append(cmath.phase(v*u.conjugate()))
   yield out
def summarize(group,complete):
 data=list(rows(group))
 if complete:assert len(data)==(448 if group=='pred'else 112)
 Path(group+'.json').write_text(json.dumps(data,indent=1)+'\n')
 for pref in ['full','challenge','ctl','offset']:
  allrows=[z for z in data if z['name'].startswith(pref)]
  if not allrows:continue
  for t in [294,374,384,385,386,'all']:
   sels=[z for z in allrows if t=='all'or z['t']==t]
   def stats(i):
    n=len(sels); den=sum(z['abs'][i]**2 for z in sels)
    rms=math.sqrt(sum(z['delta'][i]**2 for z in sels)/den)
    hit=sum(z['truth'][i][0]==z['forecast'][i][0]for z in sels)
    bad=sum(z['truth'][i][0]!=z['target']for z in sels)
    alert=sum(z['forecast'][i][0]!=z['target']for z in sels)
    tp=sum(z['forecast'][i][0]!=z['target']and z['truth'][i][0]!=z['target']for z in sels)
    return '%.4g %d/%d %d:%d:%d'%(rms,hit,n,bad,alert,tp)
   print(pref,t,stats(0),stats(1))
 print('nominal worst reference residuals',*[max(z['relative'][i]for z in data if z['name'].startswith('full')and z['t']in (294,384))for i in (2,3)])
 for z in data:
  if z['t']in [384,385] and not z['name'].startswith('ctl'):
   print(z['name'],z['t'],z['target'],[f[0]for f in z['truth']],[f[0]for f in z['forecast']],*[round(a,5)for a in z['relative']])
if __name__=='__main__':summarize(sys.argv[1],len(sys.argv)==2)
