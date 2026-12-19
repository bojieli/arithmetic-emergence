from run import *
def read(i):
 return [list(map(float,l.split())) for l in Path(f'packet{i}.txt').read_text().splitlines()]
def main():
 for filename in ['protocol.sha256','hold.sha256']:
  for line in Path(filename).read_text().splitlines():
   stamp,p=line.split();assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==stamp
 early_overlap=[]
 for i in [17,18]:
  a=read(i);b=read(i-6)
  early_overlap.append(dict(i=i,center=max(abs(x[3]-y[3]) for x,y in zip(a,b)),phase=max(abs(cmath.phase(complex(*x[4:6])/complex(*y[4:6]))) for x,y in zip(a,b))))
 mirror=max(abs(x[3]+y[3]) for x,y in zip(read(0),read(4)))
 print('larger box',early_overlap,'reflection',mirror)
 assert mirror<1e-5
 summaries=[]
 for name in ['results','extra','prospective']:summaries.extend(json.loads(Path(name+'.json').read_text()))
 max_error=0.
 for r in summaries:
  if r['i']==10:
   assert r['empty']<1.e-5
   continue
  a=read(r['i'])
  assert min(x[6] for x in a)>0
  t=[.2*x[1] for x in a]
  u=[cmath.phase(complex(x[4],-x[5])) for x in a]
  # Directly unwrap principal phases, then use pairwise differences for the slope.
  z=list(accumulate([remainder(y-x,tau) for x,y in zip(u,u[1:])],initial=u[0]))
  st=sum((t[j]-t[i])*(z[j]-z[i]) for i in range(len(z)) for j in range(i))
  sd=sum((t[j]-t[i])**2 for i in range(len(z)) for j in range(i))
  max_error=max(max_error,abs(st/sd-r['clock']['w']))
 assert max_error<1.e-10
 print('independent rate',max_error)
 Path('verification.json').write_text(json.dumps(dict(overlap=early_overlap,mirror=mirror,rate=max_error),indent=2)+'\n')
if __name__=='__main__':main()
