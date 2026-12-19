import math,random
random.seed(1760)
B=.95/4
for arm in range(5):
 for j in range(125):
  def bond(i):
   q=[0,i%5,(i+j%5)%5,(i+j//5%5)%5,j%5][arm]
   return B/(1+.1*(q-2)) if arm else B
  if arm<4:assert abs(5/sum(1/bond(i) for i in range(5))-B)<1e-14
  x=[0]+[random.uniform(-1,1) for _ in range(12)]
  def E():
   return sum(.5*bond(i)*(x[i+1]*i-x[i]*(i+1))**2/(i*(i+1)) for i in range(1,12))
  for i in range(1,12):
   u=x[i]
   acc=bond(i-1)*(x[i-1]-u+u/i)+bond(i)*(x[i+1]-u-u/i)
   x[i]=u-1e-5;a=E()
   x[i]=u+1e-5;b=E()
   x[i]=u
   assert abs((a-b)/2e-5-acc)<1e-8
print('6875 radial force checks passed')
