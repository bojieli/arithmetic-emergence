from pair import *
dirs.update({1132:'speed'})
def extremes(a):
 best=(-1.,)
 for i in range(2000,6846):
  k=np.arange(i+1155,8001)
  v=(a[k]-a[i])/(k-i)*1e6/np.sqrt(.75)
  j=abs(v).argmax()
  best=max(best,(float(abs(v[j])),float(v[j]),i,int(k[j])))
 return best
t=np.arange(8001)
a=age(phase(1123,'rest',1),phase(1126,'axial5',1))
for n,i in [('scaled',1124),('wide',1128)]:
 b=age(phase(i,'rest',2),phase(1132,n,2))
 d=b-a
 print(n,extremes(d))
 for lo,hi in [(2000,8000),(3000,8000),(4000,8000),(5000,8000)]:
  for duration in [1155,2310,3465]:
   if hi-lo<duration:continue
   z=np.arange(lo,hi+1-duration)
   q=1e6*(d[z+duration]-d[z])/(duration*np.sqrt(.75))
   print(lo,duration,'min/max, fraction above 500',q.min(),q.max(),np.mean(abs(q)>500))
