from route import path,find,edges
from pathlib import Path
import importlib.util,json
spec=importlib.util.spec_from_file_location('receiver','../../round100/receiver/run.py')
receiver=importlib.util.module_from_spec(spec)
spec.loader.exec_module(receiver)
def schedule():
 xy=list(range(-4,5,2))
 loops=find()
 seen=set()
 def send(p,q):
  x,y,z,w=p;a,b,c,d=q
  dx,dy,dw=a-x,b-y,d-w
  assert sum(int(t!=0) for t in (dx,dy,dw))==1 and abs(dx+dy+dw) in (1,5)
  assert c==(z+x*dy)%5
  assert (p,q) not in seen
  seen.add((p,q))
 rows={};delays={}
 for j in xy:
  y=5*j
  layer={-4:1,-2:-1,0:1,2:5,4:1}[j]
  flows={}
  for x in xy:
   incoming=[0]
   for z,route in loops.items():
    sites=path(x,y,z,route)
    assert sites[-1]==(x,y,0,0) and len(sites)-1<=6
    for p,q in edges(sites):send(p,q)
    incoming.append(z)
   assert sorted(incoming)==list(range(5))
   send((x,y,0,0),(x,y,0,layer))
   flows[x]=([[50*(j+5)+5*(x+5)+z for z in incoming]],7)
  for direction in (-1,1):
   for i in range(4,0,-1):
    x=i*direction;r=x-direction
    send((x,y,0,layer),(r,y,0,layer))
    group,t=flows.pop(x)
    group0,t0=flows.get(r,([],0))
    flows[r]=(group0+group,max(t0,t+1))
  assert list(flows)==[0]
  rows[j],t=flows[0]
  p=(0,y,0,layer)
  while p[1]:
   if abs(j)==4 and abs(p[1])==5:
    q=(0,p[1],0,0)
    send(p,q);t+=1;p=q
   q=(0,p[1]-(5 if j>0 else -5),0,p[3])
   send(p,q);t+=1;p=q
  if p[3]:
   q=(0,0,0,0)
   send(p,q);t+=1;p=q
  assert p==(0,0,0,0)
  delays[j]=t
 latency=max(delays.values())
 assert latency<=16 and len({k for v in rows.values() for group in v for k in group})==125
 return (rows,[t+latency for t in range(1,82)],len(seen)*81),delays
if __name__=='__main__':
 s,D=schedule()
 ref={(r['n'],r['a'],r['b'],r['start'],r['method']):r for r in json.loads(Path('../../round99/unlabeled/results.json').read_text())}
 out=[receiver.study(n,True,ref,s) for n in (400,500,600)]
 Path('results.json').write_text(json.dumps(dict(row_delay=D,records=out),indent=1))
