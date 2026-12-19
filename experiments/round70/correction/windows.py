from run import *
def rate_series(x,n):
 m=n//2
 return [sum((k-m)*v for k,v in enumerate(x[j:j+n]))/(.2*n*(n*n-1)/12) for j in range(len(x)-n+1)]
def scan(i,a,b):
 out={}
 for k,col,key in [(-1,4,'neutral')]+[(k,j,key) for k in [1,2,5,6] for j,key in [(4,'carrier'),(6,'tag')]]:
  u,v=[cumulative(signal(x[k][-601:],col)) for x in [a,b]]
  delta=[p-q for p,q in zip(u,v)]
  div=slope(u)+slope(v)
  for t in (10,20,30,40,50,60,80,100,120):
   d=rate_series(delta,5*t+1)
   bound=max(map(abs,d))/div
   row=out.setdefault(t,dict(neutral=0,carrier=0,tag=0))
   row[key]=max(row[key],bound)
 return out
def main():
 data=json.loads(Path('results.json').read_text())
 cases=rows(Path('cases.txt'))
 pairs=[]
 for p in data['pairs']:
  assert p['valid']
  i,j=p['first'],p['second']
  a,b=raw(cases[i])[0],raw(cases[j])[0]
  out=scan(i,a,b)
  for key in ('carrier','tag'):
   assert abs(out[20][key]-max(q[key]['local'] for q in p['records']))<1e-10
   assert abs(out[120][key]-max(q[key]['whole'] for q in p['records']))<1e-10
  print(i,[(w,round(100*q['carrier'],4),round(100*q['tag'],4)) for w,q in out.items()])
  pairs.append(dict(i=i,j=j,series=out))
 Path('windows.json').write_text(json.dumps(pairs,indent=2)+'\n')
if __name__=='__main__':main()
