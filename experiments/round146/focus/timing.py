import math,bisect,sys,json
sets={}
for row in sys.stdin:
 a,k,t,r,z,h=map(float,row.split())
 sets.setdefault((a,k),[]).append((t,r,z,h))
data=[]
for a in sorted({a for a,k in sets}):
 record={'alpha':a}
 phase=[]
 for k in (0,float(sys.argv[1]) if len(sys.argv)>1 else .1):
  s=sets[a,k]
  p=[0]
  for x,y in zip(s,s[1:]):p.append(p[-1]+math.remainder(x[2]-y[2],math.tau))
  record[str(k)]={'phase_30':p[300],'min_step':min(y-x for x,y in zip(p[:300],p[1:])), 'min_over_max':min(y[1] for y in s[:301])/max(y[1] for y in s[:301])}
  phase.append(p)
 ref,run=phase
 if all(y>x for x,y in zip(ref,ref[1:])) and all(0<=v<=ref[-1] for v in run[:301]):
  error=[]
  for i,z in enumerate(run[:301]):
   j=max(1,bisect.bisect_left(ref,z))
   age=.1*(j-1+(z-ref[j-1])/(ref[j]-ref[j-1]))
   error.append(age-.1*i*s[0][3])
  record['endpoint_error']=error[-1]
  record['max_rel_error']=max(map(abs,error))/(30*s[0][3])
 data.append(record)
print(json.dumps(data,indent=2))
