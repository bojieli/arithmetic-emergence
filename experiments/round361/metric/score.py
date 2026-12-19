from metric import *
data=[]
for line in open('continuous.txt'):
 h=line.split();d=h[2]
 r,i,a,b,w,g,z,t1,t2,t3,en,res,ch=map(float,h[:2]+h[3:])
 if a==1 and b==0 and w==160 and g==5e-6:
  print('r i axis pred T80 T160 T320',int(r),int(i),d,*('%.8g'%v for v in [z,t1,t2,t3]))
 data.append([a,b,w,g,z,t3,abs(t3-z),en,res,ch])
print('max energy drift, background residual, order difference',*np.max(data,axis=0)[-3:])
for a,b in [(1,0),(0,1),(1,1),(1,-1)]:
 rows=[x for x in data if x[:4]==[a,b,160,5e-6]]
 print('max final residual by a,b',a,b,max(x[6] for x in rows))
print('phase on group path compared to massless-metric prediction')
for r,i in product([1,2],[0,1]):
 m=sqrt(band(r,i,0)[0])
 for d in ['W','X']:
  for p in (.02,.1):
   if d=='X':
    f,der=band(r,i,p)
   else:
    f=m*m+4*sin(.5*p)**2;der=2*sin(p)
   w=sqrt(f)
   vel=der/(2*w)
   clock=(w-p*vel)/m
   print('r i axis p speed phase metric ratioOfDeficits',r,i,d,p,vel,clock,sqrt(1-vel**2),(1-clock)/(1-sqrt(1-vel**2)))
