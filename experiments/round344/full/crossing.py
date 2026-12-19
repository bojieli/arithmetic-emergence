from speed import *
def test(n,r,u):
 t=[x for x in speed(n,(u,)*3)if x[0]==r]
 a=t[0][2];b=t[-1][2]
 return sum(c*sum(a**m*b**(j-m)for m in range(j+1))for j,c in enumerate(coefs)),a,b,*[ratio(z)*sum(d)/sqrt(3)for _,_,z,d in (t[0],t[-1])]
print('n r phase Ylo Yhi common_lambda absolute_difference speed_lo speed_hi')
for n,r in product([1,4,16,64],(1,2)):
 lo=0.;hi=pi/5
 assert test(n,r,lo)[0]>0>test(n,r,hi)[0]
 for i in range(52):
  mid=(lo+hi)/2
  if test(n,r,mid)[0]>0:lo=mid
  else:hi=mid
 _,a,b,v,w=test(n,r,mid)
 print(n,r,*['%.12g'%x for x in [mid,a,b,law(a),abs(law(a)-law(b)),v,w]])
 assert abs(law(a)-law(b))<1e-12 and v*w<0
