exec(open('charged.py').read().split('for h in [')[0])
print(a,b)
for P in [.1,.4,1]:
 for h in 2.**-np.arange(2,10):
  def e(p):return np.sqrt(D(h*p)+a[0])
  def f(t):return e(P/2+t)+e(P/2-t)-np.sqrt(D(h*P)+b[4])
  t=brentq(f,0,.75)
  p=P/2+t;q=P/2-t
  gap=J(h*P)-J(h*p)-J(h*q)
  pred=-125/6*(P**5-p**5-q**5)*h**4
  print(P,h,p,q,gap,pred,gap/pred)
