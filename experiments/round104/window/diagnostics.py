from run import *
def diagnose(v,phase,a,b):
 t,c=decide(v)
 if c is None:
  if max(map(abs,v))<=1e-8:status='below'
  elif not any(abs(z.real)>1e-8 and abs(z.imag)<gate*abs(z.real) for p in v for z in (p*r for r in rot)):status='gate'
  else:status='no_repeat'
 elif a<0 or b<0:status='false'
 elif c==a*b%5:status='hit'
 else:status='wrong'
 return dict(lag=t-9-phase if t is not None else None,code=c,status=status)

def study(d):
 record=json.loads(Path(f'{d}-400.json').read_text())
 outputs=[];control_records=[]
 with open(f'{d}-400.bin','rb') as f:
  for r in record['trials']:
   phase,a,b=r['phase'],r['a'],r['b']
   s=samples(f.read(112*502*8))
   raw=[];rounded=[]
   for frame in range(112):
    v=s[frame*502:frame*502+500]
    raw.append(sum(x*w for x,w in zip(v,weights)))
    rounded.append(sum((round(x*16777216.)/16777216.)*w for x,w in zip(v,weights)))
   if a==-1 and b==-1:controls={}
   if not r['active']:
    controls[a,b]=raw
    control_records.append(dict(phase=phase,a=a,b=b,raw=diagnose(raw,phase,a,b),primary=diagnose(rounded,phase,a,b)))
    continue
   mixed=[(ab-ob)-(ao-oo) for ab,ob,ao,oo in zip(raw,controls[-1,b],controls[a,-1],controls[-1,-1])]
   item=dict(phase=phase,a=a,b=b)
   for method,sequence in [('primary',rounded),('raw',raw),('mixed',mixed)]:
    item[method]=diagnose(sequence,phase,a,b)
   assert item['primary']['code']==r['code'] and item['primary']['lag']==r['lag']
   outputs.append(item)
 from collections import Counter
 summary={}
 for method in ['primary','raw','mixed']:
  hits=[u for u in outputs if u[method]['status']=='hit']
  summary[method]=dict(false=sum(r[method]['status']=='false' for r in control_records) if method!='mixed' else None,counts=dict(Counter(u[method]['status'] for u in outputs)),
    hits_by_a=[sum(r['a']==i for r in hits) for i in range(5)],
    hits_by_b=[sum(r['b']==i for r in hits) for i in range(5)],
    causal_hits=sum(r[method]['lag']+2<44+d//5 for r in hits))
 print(d,summary,flush=True)
 Path(f'{d}-diagnostics.json').write_text(json.dumps(dict(summary=summary,active=outputs,controls=control_records),indent=1))
if __name__=='__main__':
 for d in map(int,sys.argv[1:] or [10,20,40]):study(d)
