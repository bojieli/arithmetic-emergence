from run import *
def calc(w,v,d,a):
 n=2 if d==2 else 1
 dt=.2
 wgt=[(1.,1.),(.2,.25)]
 b=a/(4*1.01)
 rho=math.exp(-b*(v*dt)**2)
 def omega(k):
  arg=math.cos(w*dt)-dt**2*n*sum(g*math.exp(-b*h*h)*(1-math.cos(h*k/math.sqrt(n))) for h,g in wgt)
  return math.acos(arg/rho)/dt
 def velocity(k):
  num=math.sqrt(n)*sum(g*h*math.exp(-b*h*h)*math.sin(h*k/math.sqrt(n)) for h,g in wgt)
  return dt*num/(rho*math.sin(omega(k)*dt))
 lo,hi=0.,1.
 assert velocity(lo)<v<velocity(hi)
 for _ in range(60):
  k=(lo+hi)/2
  if velocity(k)>v:hi=k
  else:lo=k
 return omega(k)-k*v
def test():
 verify('dispersion')
 baselines=json.loads(Path('results.json').read_text())['runs']
 out=[]
 for row in json.loads(Path('dense/results.json').read_text()):
  if row['rest_epoch']!=60:continue
  d=row['axis'];v=math.sqrt(1.01*(1-row['p']**2))
  s=baselines[d]['surrogates'][0]['sensitivity']
  for sign,z in enumerate(row['rates']):
   results=[]
   for j,name in enumerate(['carrier','tag']):
    w=z[name]['rest']
    r=z[name]['rate']
    preds=[w*row['p'],calc(w,v,d,0),calc(w,v,d,.1),calc(w*(1+s[j]),v,d,.1)]
    results.append([r/x-1 for x in preds])
   out.append(dict(axis=d,R=row['radius'],sign=sign,relative_errors=results,usable=z['carrier']['usable'] and z['tag']['usable']))
   if sign==0:print(d,row['radius'],[[round(x,7) for x in q] for q in results])
 Path('dispersion.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':test()
