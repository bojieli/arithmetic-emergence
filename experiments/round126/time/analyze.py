from evolve import *
source=json.loads(Path('trajectory.json').read_text())
r={(v['d'],v['law'],v['A'],v['delta'],v['charged'],v['beta']):v for v in source}
out=[]
noise=[1e-9,1e-12,1e-15]
for key,v in r.items():
 d,law,A,delta,charged,b=key
 if b or charged or delta!=1e-5:continue
 n=r[d,law,A,delta,0,1];q=r[d,law,A,delta,1,1]
 x=ref(d,v['m'],0,1)[1]
 for pair,y in [('sextic',v),('total',q)]:
  z=ref(d,v['m'],y['charged'],y['beta'])[1]
  gap=max(abs(a-b)*delta/d for a,b in zip(x,z))
  actual=max(abs(a-b)for a,b in zip(n['trace'],y['trace']))
  model=max(n['mismatch'],y['mismatch'])+2e-17
  out.append(dict(d=d,law=law,A=A,pair=pair,expected_gap=gap,actual=actual,allowance=model,measured_shift=n['omega']-y['omega'],pred_shift=n['expected']-y['expected'],clear=[gap>2*(s+model)for s in noise]))
for amp in [1e-4,1e-5]:
 a=[x for x in source if x['delta']==amp]
 print('probe',amp,len(a),max(x['error']for x in a),max(x['mismatch']for x in a),max(x['peak']for x in a))
for law in ['normalized','root','fixed']:
 for A in [.01,.03,.1]:
  sample=[x for x in out if x['law']==law and x['A']==A and x['pair']=='sextic']
  if sample:
   print(law,A,[max([v['d']for v in sample if v['clear'][k]],default=0)for k in range(3)])
   if A==.01:
    for x in sample:print(x['d'],'%.7g %.7g %.5g %.5g'%(x['expected_gap'],x['actual'],x['measured_shift'],x['pred_shift']))
Path('detection.json').write_text(json.dumps(out,indent=1))
