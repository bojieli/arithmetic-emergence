# Plain Taylor coefficients in a finite field, dense spatial roll, no binomial recurrence.
import numpy as np, itertools
for p in [1009,1013]:
 inv=lambda a:pow(a,-1,p)
 def test(f,N=260):
  def M(a):
   m=8*a
   for k in [1,-1,3,-3]:m-=np.roll(a,k,axis=0)
   for i,z in enumerate(f):
    s=a[i::5]
    for sign in (1,-1):m[i::5]-=2*np.roll(s,(sign,sign*z),axis=(1,2))
   return (m*inv(16))%p
  def L(a):
   def D(j):return 2*a-np.roll(a,j,axis=0)-np.roll(a,-j,axis=0)
   return (M(a)+(16*D(5)-D(10))*inv(300))%p
  a=np.zeros((N,5,5),dtype=np.int64);a[0,0,0]=1
  u=[a];v=[a*0]
  for j in range(1,13):
   h=inv((2*j)*(2*j-1))
   f2=sum(u[i]*u[j-i-1] for i in range(j))%p
   g=sum(u[i]*M(u[j-i-1]) for i in range(j))%p
   u.append((-h*L(u[-1]))%p)
   v.append((-h*(L(v[-1])+g+inv(2)*M(f2)))%p)
  return np.array([r[0,0,0] for r in v])
 import math
 b=test(range(5));count=0
 for row in open('derivatives.txt'):
  n,f,a,j,c=row.split()
  if n!='160':continue
  diff=(test(list(map(int,f)))-b)%p
  assert not np.any(diff[:12])
  expected=(int(c)*inv(2*1200**12*math.factorial(24)))%p
  assert diff[12]==expected and (bool(expected)==(a=='0'))
  count+=1
 print('prime',p,'verified',count)
