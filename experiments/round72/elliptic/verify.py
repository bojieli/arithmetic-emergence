from run import *
def R(x,y,r):return (-y)%200,x%200,(r-x*y)%5
def X(x,y,r):return (x+1)%200,y,r
def Y(x,y,r):return x,(y+1)%200,(r+x)%5
def Xi(x,y,r):return (x-1)%200,y,r
def algebra():
 for x in range(200):
  for y in range(200):
   for r in range(5):
    u=x,y,r
    assert R(*X(*u))==Y(*R(*u))
    assert R(*Y(*u))==Xi(*R(*u))
    assert R(*R(*R(*R(*u))))==u
 print('rotation identities checked at 200000 transverse states')
def ols(z):
 n=len(z)
 return sum((i-(n-1)/2)*x for i,x in enumerate(z))/(.2*n*(n*n-1)/12)
def check():
 for h in ['protocol','analysis','freeze']:verify(h)
 cases=rows(Path('cases.txt'))
 results=json.loads(Path('results.json').read_text())
 assert len(results['runs'])==8 and len(results['pairs'])==8
 widths=0;disagreement=0;count=0
 for p in results['runs']:
  i=p['i'];a,m=raw(cases[i])
  assert m['same']
  widths=max(widths,max(abs(math.sqrt(-.05/(1.01*math.log(r)))-t) for r,t in zip(m['ratios'],cases[i][1:3])))
  for q in p['records']:
   k=q['k']
   for key,j in zip(['spatial','circular'],[i,i-i%4]):
    x=signal(a[k],6);y=signal(rows(Path('spatial%d.txt'%j))[-601:],5)
    dots=[[ (u*(v*cmath.exp(1j*b*math.pi/4)).conjugate()).real for b in range(8)] for u,v in zip(x,y)]
    correct=sum(d.index(max(d))==k and min(abs(u),abs(v))>=.0002 for u,v,d in zip(x,y,dots))
    assert q[key]['full']['errors']==601-correct
    count+=1
 for q in results['pairs']:
  assert q['matched']
  a,b=[raw(cases[i])[0] for i in [q['first'],q['second']]]
  for r in q['records']:
   for c,t in [(4,'carrier'),(6,'tag')]:
    u,v=[signal(x[r['k']],c) for x in (a,b)]
    w=[x*y.conjugate() for x,y in zip(u,v)]
    delta=list(accumulate((cmath.phase(y*x.conjugate()) for x,y in zip(w,w[1:])),initial=0.))
    m=r[t]
    bound=max(abs(ols(delta[i:i+101])) for i in range(501))/(m['fullA']+m['fullB'])
    disagreement=max(disagreement,abs(bound-m['local']))
 assert disagreement<1e-9 and widths<1e-12
 print('independent classifications',count,'max relative slope bound disagreement',disagreement,'width reconstruction',widths)
if __name__=='__main__':algebra();check()
