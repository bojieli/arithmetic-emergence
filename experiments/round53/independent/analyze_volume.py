from run import *
def evaluate():
 verify('volume');verify('initial_blind')
 beta={x['launch']:x['beta'] for x in json.loads(Path('initial_blind.json').read_text())}
 rows={}
 for line in Path('volume.txt').read_text().splitlines():
  v=list(map(float,line.split()))
  assert len(v)==11 and all(map(math.isfinite,v))
  a=rows.setdefault(tuple(v[:4]),[])
  assert abs(.4*len(a)-v[4])<1e-6
  a.append(v[5:])
 out=[]
 for (m,s,L,v),x in rows.items():
  pred=beta[v]*math.sqrt(1+.01/s**2)
  for t in [120,240]:
   n=round(t/.4)
   def net(k):return sum(math.remainder(z[k]-y[k],L) for y,z in zip(x[:n],x[1:n+1]))/t
   C=net(0);core=net(2);linear=(x[n][1]-x[0][1])/t if L==640 else None
   q=dict(m=m,s=s,L=L,v=v,t=t,pred=pred,circular=C,core=core,linear=linear,tail=x[n][3],edge=max(y[4] for y in x[:n+1]),drift=max(abs(y[5]/x[0][5]-1) for y in x[:n+1]))
   if linear is not None:q['tail_net_position']=x[n][2]+(x[n][1]-x[n][2])/x[n][3]
   if t==240:print(m,s,L,v,*[round(z,7) if z is not None else '-' for z in (pred,C,core,linear,q['tail'],q['edge'],q['drift'])])
   out.append(q)
 assert len(out)==34
 Path('volume_results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':evaluate()
