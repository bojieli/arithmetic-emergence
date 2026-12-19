from dispersion import *
def estimate(w,v,d):
 n=2 if d==2 else 1
 dt=.2;b=.1/(4*1.01);G=1/(1-v*v/1.01)
 time=math.exp(-b*G*(v*dt)**2)
 hops=[(h,g,math.exp(-b*h*h),math.exp(-b*h*h*(1+(G-1)/n))) for h,g in [(1,1),(.2,.25)]]
 def omega(k):
  a=math.cos(w*dt)-dt**2*n*sum(g*(f-u*math.cos(h*k/math.sqrt(n))) for h,g,f,u in hops)
  return math.acos(a/time)/dt
 def velocity(k):
  num=math.sqrt(n)*sum(g*h*u*math.sin(h*k/math.sqrt(n)) for h,g,f,u in hops)
  return dt*num/(time*math.sin(omega(k)*dt))
 lo,hi=0.,1.
 assert velocity(lo)<v<velocity(hi)
 for _ in range(60):
  k=(lo+hi)/2
  if velocity(k)>v:hi=k
  else:lo=k
 return omega(k)-k*v
if __name__=='__main__':
 baselines=json.loads(Path('results.json').read_text())['runs']
 out=[]
 for row in json.loads(Path('dense/results.json').read_text()):
  if row['rest_epoch']!=60:continue
  d=row['axis'];v=math.sqrt(1.01*(1-row['p']**2))
  s=baselines[d]['surrogates'][0]['sensitivity']
  for sign,z in enumerate(row['rates']):
   results=[]
   for j,name in enumerate(['carrier','tag']):
    w=z[name]['rest'];r=z[name]['rate']
    results.append([r/estimate(w*(1+q),v,d)-1 for q in [0,s[j]]])
   out.append(dict(axis=d,R=row['radius'],sign=sign,relative_errors=results,usable=z['carrier']['usable'] and z['tag']['usable']))
   if sign==0:print(d,row['radius'],[[round(x,7) for x in q] for q in results])
 Path('contraction.json').write_text(json.dumps(out,indent=2)+'\n')
