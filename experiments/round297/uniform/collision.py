from formula import pred,K,B,L,U
d={}
for line in open('m12.txt'):
 m,q,r,g,n,t,y=map(float,line.split())
 d[int(r),g,int(n),int(t)]=y
for g in (.032,.25,.5):
 def ratio(t):
  return (d[4,g,-512,t]-d[3,g,-512,t])/(pred(12,4,g,t,True)-pred(12,3,g,t,True))
 a,b,c,w=map(ratio,[1,2,4,8])
 print(g,a,b,c,w,(4*a-b)/3,(64*a-20*b+c)/45)
 assert abs((64*a-20*b+c)/45-1)<.015
 if g==.032:
  for t in [1,2,4,8]:
   y=d[4,g,-512,t]-d[3,g,-512,t]
   early=pred(12,4,g,t,True)-pred(12,3,g,t,True)
   late=g*U*B**2*L**3*K**4*(t/10)**8/630
   print('eighth',t,y,early,late,(y-early)/late)
for line in open('real12.txt'):
 x=line.split()
 assert abs(float(x[-2])-d[int(x[1]),.032,1,8])<1e-14
