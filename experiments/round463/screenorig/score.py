from statistics import mean
def load(f):
 d=[list(map(float,l.split())) for l in open(f).readlines()[1:]]
 assert all(len(r)==10 and r[0]==2*i for i,r in enumerate(d))
 return d
for m in ['mass','cw']:
 print(m)
 for tag in ['25rev','25','dt','fine','625rev','625','half','far','big','full','free','farfine']:
  a=load(m+tag+'.txt')
  assert a[-1][0]==(4000 if tag in ['far','big','farfine'] else 200 if tag in ['625','625rev','half'] else 1200)
  print(tag,'t',a[-1][0],'E0 %.6f Q0 %.6f balance %.3g'%(a[0][4],a[0][6],max(abs(r[4]+r[5]-a[0][4])/a[0][4] for r in a)))
  for lo,hi in [(0,100),(100,200),(200,400),(400,800),(800,1200),(1200,2000),(2000,3000),(3000,4000)]:
   if hi>a[-1][0]:continue
   z=[r for r in a if lo<r[0]<=hi]
   print(hi,*[round(mean(r[k] for r in z)/a[0][4],5) for k in [1,2,3,5]],'Q',round(mean(r[6] for r in z),3),'dy,dw peak',*[float('%.4g'%max(r[k] for r in z)) for k in [7,8]])
