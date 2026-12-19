from radial import solve
def row(a,h,hi):
 x=solve(a,5,h,-12,hi)
 return a*a*x['E'],x['flux'],x['sink']
res=[]
for h,hi in [(.02,11),(.01,11),(.005,11),(.005,13)]:
 sample=[.0625,.125,.25,.5,.75,1]
 y=[row(a,h,hi)for a in sample]
 x1,y1,_=y[2];x2,y2,_=y[-1]
 k=(y2-y1)/(x2-x1); b=y1-k*x1
 print('h hi slope intercept',h,hi,k,b)
 errs=[]
 for a,(e,q,s) in zip(sample,y):
  print('A E/A Q/A loss loss/abs(E/A) predicted error',a,e,q,s,-s/e,b+k*e,q-(b+k*e))
  if a in [.5,.75]:errs.append(q-(b+k*e))
 res.append(errs)
print('maximum difference final two h',max(abs(a-b)for a,b in zip(res[1],res[2])))
print('maximum change extent',max(abs(a-b)for a,b in zip(res[2],res[3])))
