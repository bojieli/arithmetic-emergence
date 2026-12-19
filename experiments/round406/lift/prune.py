exec(open('size.py').read().split('for n in [')[0])
for n in [5,7,9,11,13,15,17,19,21,23,25,27,29,31]:
 x=np.arange(n);r=n//2
 g=test(n,x[None,:])[0]
 k=np.arange(r,0,-1)[:,None]
 diag=np.array([(4-2*np.cos(2*np.pi*(x+k*i)/n)-8*((g-1e-7)*k/r)**2).ravel() for i in x])
 visits=0;least=1;count=0;final=[]
 def go(f,p):
  global visits,least,count
  visits+=1
  if visits>20000:raise OverflowError()
  if len(f)==n:
   count+=1
   if test(n,np.array([f]))[0]>g-1e-7:final.append(f)
   return
  q=diag-1/p
  for i in np.where(q.min(1)>-1e-10)[0]:
   if np.min(q[i])<1e-10:raise ArithmeticError()
   go(f+[int(i)],q[i])
 try:
  go([0],diag[0])
  print(n,g,visits,count,len(final),[f[1:] for f in final[:3]],flush=True)
 except OverflowError:print(n,'cutoff',count,len(final),final[:2],flush=True)
