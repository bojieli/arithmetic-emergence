import sys,math,json,bisect
r=[[] for _ in range(5)]
for row in sys.stdin:
 a,n,x,Q,J,p,z,c=map(float,row.split())
 r[int(a)].append((x,Q,J,p,z))
out=[]
for i,rows in enumerate(r):
 phi=[0]
 ages=[0]
 speed=[]
 for x,y in zip(rows,rows[1:]):
  phi.append(phi[-1]+math.remainder(x[3]-y[3],math.tau))
  speed.append(10*(y[0]-x[0])/c)
  ages.append(ages[-1]+.1*math.sqrt(1-speed[-1]**2))
 if not i:ref=phi
 assert min(y-x for x,y in zip(ref,ref[1:]))>0
 err=[]
 for z,t in zip(phi[:301],ages[:301]):
  m=max(1,bisect.bisect_left(ref,z))
  err.append((m-1+(z-ref[m-1])/(ref[m]-ref[m-1]))*.1-t)
 out.append(dict(k=.05*i,x0=rows[0][0],x30=rows[300][0],vmin=min(speed[:300]),vmax=max(speed[:300]),maximum_charge_drift=max(abs(z[1]/rows[0][1]-1) for z in rows),min_circular_moment=min(z[2] for z in rows),min_phase_step=min(y-x for x,y in zip(phi[:300],phi[1:])),age=ages[300],endpoint_error=err[-1],max_error=max(map(abs,err))/ages[300]))
print(json.dumps(out,indent=2))
