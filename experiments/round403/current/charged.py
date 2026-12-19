exec(open("scan.py").read().split('for h in')[0])
u=np.roll(np.eye(5),1,1)
def sector(r):return np.linalg.eigh((np.diag(4-2*np.cos(2*np.pi*r*np.arange(5)/5))-u-u.T)/8)
a,A=sector(1);b,B=sector(2)
for h in [1,.5,.25,.125,.0625,.03125]:
 for l in range(5):
  def R(x):return D(2*x)+b[l]-4*(D(x)+a[0])
  for x in roots()[:1]:
   print(*['%.10g'%v for v in (h,l,x,x/h,np.sqrt(D(x)+a[0]),(2*(M(x)+a[0])+M(2*x)+b[l])*(A[:,0]**2@B[:,l])*np.sqrt(5),J(2*x)-2*J(x),R(x))])
