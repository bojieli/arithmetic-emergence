from run import *
def stream(u,bits):
 scale=1<<(bits-8)
 for t in range(112):
  row=u[t*502:t*502+500]
  yield sum((round(x*scale)/scale)*w for x,w in zip(row,weights))
def study(d):
 results=[]
 with open(f'{d}-400.bin','rb') as f:
  for i in range(288):
   phase=i//36
   a,b=i//6%6-1,i%6-1
   u=samples(f.read(112*502*8))
   for bits in (34,36,40):
    t,c=decide(stream(u,bits))
    results.append(dict(bits=bits,phase=phase,a=a,b=b,active=min(a,b)>=0,code=c,lag=t-9-phase if t is not None else None))
 out={}
 for bits in (34,36,40):
  active=[r for r in results if r['bits']==bits and r['active']]
  correct=[r for r in active if r['code']==r['a']*r['b']%5]
  out[bits]=dict(hits=len(correct),by95=sum(r['lag']<=95 for r in correct),
    abstain=sum(r['code'] is None for r in active),
    alarms=sum(r['code'] is not None for r in results if r['bits']==bits and not r['active']),
    latest=max((r['lag'] for r in correct),default=None))
 print(d,out,flush=True)
 Path(f'{d}-precision.json').write_text(json.dumps(dict(summary=out,trials=results),indent=1))
if __name__=='__main__':
 for d in map(int,sys.argv[1:] or [10,20,40]):study(d)
