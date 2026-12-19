from pathlib import Path
exec(Path('score.py').read_text().split('summary={}')[0])
F={m:key for key,(b,m,stride,drift,g)in J.items()if b==2 and not drift and g==.032}
for i in [1,2,4,8]:
 k='single'+str(i)
 F[i]=k
 args,R[k]=json.loads(gzip.decompress(Path(k+'.gz').read_bytes()))
 assert args[15]==i
assert set(F)==set(range(16))
groups={'baseline':[0],'singles':[1,2,4,8],'same_side':[5,10],'first':[3],'second':[12],'cross':[6,9],'higher':[7,11,13,14,15]}
def parts(t,ch,site=0):
 y=[sample(F[k],t,site)[ch]for k in range(16)]
 z=y.copy()
 for bit in [1,2,4,8]:
  for k in range(16):
   if k&bit:z[k]-=z[k^bit]
 assert abs(sum(z)-y[15])<max(abs(x)for x in y)*1e-10
 return z
for ch in [0,1]:
 print('channel',ch)
 for t in [294,313,334,353,374]:
  v=parts(t,ch)
  vals={k:sum(v[l]for l in ls)for k,ls in groups.items()}
  print('magnitudes',t,[(k,'%.6g'%abs(z))for k,z in vals.items()])
  if t==374:
   print('relative to direct slot 1',[(k,'%.6g'%abs(z/vals['second']),'%.6g'%angle(z/vals['second']))for k,z in vals.items()])
   print('higher total magnitude relative',sum(abs(v[l]/v[12])for l in groups['higher']))
   print('direct isolated differences',4*round(2*(angle(parts(294,ch)[3])-angle(v[12])))%5)
  print('cross amplitudes',t,*['%.4g'%abs(parts(t,ch,s)[k])for k in [6,9]for s in [-1,0,1]])
for ch in [0,1]:
 cases=[]
 for t1 in range(274,311):
  for t2 in range(354,391):
   active=[answers([sample('train'+str(k),t)for t in [t1,t2]],ch)['label']for k in range(5)]
   controls=[answers([sample(k,t)for t in [t1,t2]],ch)['label']for k in ['first'+str(i)for i in range(5)]+['omitA','omitB']]
   cases.append((sum(v==2*b%5 for b,v in enumerate(active)),sum(v!=5 for v in controls),t1,t2))
 print('all times retrospective',ch,'count',len(cases),'max correct',max(c[0]for c in cases),'full pass',sum(n==5 and not f for n,f,a,b in cases),'max if no false',max((n for n,f,a,b in cases if not f),default=None))
 ok=[]
 for t in range(354,391):
  lo=min(measure(sample('train'+str(b),t),ch)['amp']for b in range(5))
  hi=max(measure(sample('first'+str(b),t),ch)['amp']for b in range(5))
  ok.append((lo/hi,t))
 print('minimum active divided by largest first-only',ch,'best',max(ok),'at fixed',ok[20])
