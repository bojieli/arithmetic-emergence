from run import *
def independent(z):
 return list(accumulate([cmath.phase(b*a.conjugate()) for a,b in zip(z,z[1:])],initial=0.))
def regression(v):
 t=(len(v)-1)/2
 return sum(a*(i-t) for i,a in enumerate(v))/(.2*sum((i-t)**2 for i in range(len(v))))
def check():
 for h in ['protocol','analysis','freeze']:verify(h)
 cases=rows(Path('cases.txt'))
 results=json.loads(Path('results.json').read_text())
 assert len(results['runs'])==10 and len(results['pairs'])==2
 z=readreduced()
 seen=0;maxdiff=0.
 for p in results['runs']:
  i=p['i'];data,m=raw(cases[i])
  assert p['measurements']==m and m['same']
  a=rows(Path(f'spatial{i}.txt'))[-601:]
  models=[signal(a,5),signal(z[i,0],3),signal(z[i,1],3)]
  for r in p['records']:
   k=r['k'];obs=signal(data[k],6)
   for name,y in zip(keys,models):
    dots=[[ (b*(a*cmath.exp(1j*j*math.pi/4)).conjugate()).real for j in range(8)] for a,b in zip(y,obs)]
    correct=sum(q.index(max(q))==k and min(abs(a),abs(b))>=.0002 for q,a,b in zip(dots,y,obs))
    assert 601-correct==r[name]['full']['errors']
    seen+=1
 for p in results['pairs']:
  i,j=p['first'],p['second']
  assert p['valid'] and z[i,1]==z[j,1]
  a,_=raw(cases[i]);b,_=raw(cases[j])
  for k,c,record in [(-1,4,p['neutral'])]+[(r['k'],c,r[key]) for r in p['records'] for key,c in [('tag',6),('carrier',4)]]:
   u,v=[independent(signal(x[k][-601:],c)) for x in (a,b)]
   d=[x-y for x,y in zip(u,v)]
   local=max(abs(regression(d[l:l+101])) for l in range(501))/(regression(u)+regression(v))
   maxdiff=max(maxdiff,abs(record['local']-local))
 assert maxdiff<1.e-10
 print(seen,'independent trace classifications and pair slope max disagreement',maxdiff)
if __name__=='__main__':check()
