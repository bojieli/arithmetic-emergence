from timing import *
def audit(rows):
 rest=angle(next(r for j,r in rows if j[4]==0 and j[2:4]==[-1,-1]))
 assert all(x<y for x,y in zip(rest,rest[1:]))
 counts=collections.Counter()
 for j,r in rows:
  d,q,a,b,s,l,g,L,ca=j[:9];target=q*a*b%5 if min(a,b)>=0 and g else 5
  v,tau,t=clock(r,rest)
  n,y=first([detect(x,0)for x in r],3)
  if target==5:
   counts['silent'if all(detect(x,0)==5 for x in r)else 'false']+=1
   continue
  assert max(abs(x[2]/r[0][2]-1)for x in r)<1e-9
  counts['correct'if y==target else 'blank' if y==5 else 'wrong']+=1
  if n<0:continue
  z=angle(r)
  good=max(map(abs,v))<1 and all(x<y for x,y in zip(z,z[1:]))
  err=max(abs(x-y)for x,y in zip(t[:n+1],tau[:n+1]))/tau[n] if all(math.isfinite(x)for x in t[:n+1]+tau[:n+1]) else float('inf')
  good=good and err<.01 and min(r[n][6:8])>=.5 and y==target
  counts['joint']+=good
  print(a,b,s,'t',n/10,'X',round(r[n][4],3),'peak',r[n][5],'enclosure',*[round(x,4)for x in r[n][6:8]],'age',round(t[n],5),'expected',round(tau[n],5),'error',round(err,6),'pass',good)
 print(counts)
if __name__=='__main__':
 audit(json.load(open('wide.json')))
 for f in [1,0]:audit([(j,r)for j,r in json.load(open('focus.json'))if j[-1]==f])
