from formula import pred
d={}
for line in open('data.txt'):
 m,q,r,g,n,t,y=map(float,line.split())
 d[int(m),int(q),int(r),g,int(n),int(t)]=y
assert len(d)==12720
for n in (-512,256,1024):
 for t in (1,2,4,8):
  for corr in (False,True):
   err=[];fail=[];three=[]
   for (m,q,r,g,s,i),y in d.items():
    if m>11 or s!=n or i!=t or g!=.032:continue
    k=q*r%m;k=min(k,m-k)
    if k==0:assert y==0;continue
    obs=y-d[m,1,1,g,n,t]
    ph=lambda j:pred(m,j,g,t,corr)
    if k>1:(three if (k*3)%m==0 else err).append(obs/ph(k)-1)
    j=min(range(1,m//2+1),key=lambda x:abs(obs-ph(x)))
    if j!=k:fail.append((m,k,j))
   print(n,t,corr,len(fail),set(fail),'%.6g %.6g %.6g'%(min(err),max(err),max(three)))
for g in [.032,.25,.5]:
 for t in (1,2):
  print(g,t,(d[5,1,2,g,-512,t]-d[5,1,1,g,-512,t])/pred(5,2,g,t)-1)
for m in [5,7,9,11,15,21,27]:
 for corr in (False,True):
  errs=[];fails=[];ys=[]
  for (M,q,r,g,n,t),y in d.items():
   if m!=M or g!=.032 or n!=-512 or t!=2:continue
   k=q*r%m;k=min(k,m-k)
   if not k:continue
   obs=y-d[m,1,1,g,n,t]
   ph=lambda j:pred(m,j,g,t,corr)
   if k>1:errs.append(abs(obs/ph(k)-1))
   ys.append(obs)
   j=min(range(1,m//2+1),key=lambda x:abs(obs-ph(x)))
   if j!=k:fails.append((k,j))
  print(m,corr,'N',len(ys),'err',max(errs),'misses',len(fails),set(fails),'span',max(ys))
for g in (.25,.5):
 for k in (2,5):
  def ratio(t):return (d[15,1,k,g,-512,t]-d[15,1,1,g,-512,t])/pred(15,k,g,t,True)
  print('extrapolated',g,k,(4*ratio(1)-ratio(2))/3)
print('full',max(abs(float(s.split()[-2])-d[int(s.split()[0]),1,int(s.split()[1]),.032,1,8]) for s in open('ref.txt')))
assert max(abs(float(s.split()[-2])-d[int(s.split()[0]),1,int(s.split()[1]),.032,1,8]) for s in open('ref.txt'))<1e-14
assert len(open('ref.txt').readlines())==26
for (m,q,r,g,n,t),y in d.items():
 assert abs(y-d[m,q,m-r,g,n,t])<1e-14
 if g==0 or q*r%m==0:assert y==0
 if t!=2 or n!=-512 or g!=.032 or not q*r%m:continue
 k=min(q*r%m,m-q*r%m)
 obs=y-d[m,1,1,g,n,t]
 f=lambda j:pred(m,j,g,t,True)
 if k>1:assert abs(obs/f(k)-1)<.01
 assert min(range(1,m//2+1),key=lambda j:abs(obs-f(j)))==k
