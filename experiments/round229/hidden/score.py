import math
K=.20890894205034952;k=K/64;J=1+K-k;C=12*(1+K)
r=1+.04*(.2*math.log(84.79318771573914)-.8)
u=.02*J/r;v=.02*k/r
target=(.04*J)**2/r
coeff=.04*r*.032*k/10*(2*J/C*(6*u*u-.4*u*v)+2*k/C*.2*(u*u-u*v))
print('odd source linear response, even detector leading response',target,coeff)
dif=[];null=[];reps=[]
for l in open('raw.txt'):
 t,*data=l.split()
 if t=='walks':
  i,a,b=map(int,data)
  dif.append(a-b)
 elif t=='same':
  i,d,response=map(float,data)
  assert d==0 and response>0
  print('coincident',i,d,response)
 else:
  g,h,n,odd,even=map(float,data)
  if not g:null.append(abs(even)*h*h)
  if n==2:
   assert abs(odd/target-1)<2e-7
   if g:
    print('amplitude',h,'relative deviation in quadratic coefficient',even/coeff-1)
    reps.append(abs(even/coeff-1))
assert dif==[0,2]
assert max(null)<1e-14 and len(reps)==6 and max(reps)<.0005
print('maximum uncoupled difference',max(null))
