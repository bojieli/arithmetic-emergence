from blocks import *
# Haar second moment and spectral trace for linear strobe
for L in (10,20,30):
 vals=[]
 for k in range(L//5):
  x=tau*k/L
  for j in range(L):
   y=tau*j/L
   labels=xy(1,corrected(x),corrected(y))[0]
   for m in range(L):
    w=tau*m/L
    vals.extend(core.shape(law(common((x,y,w))+core.K*(b+2-2*corrected(w).real)))[1] for b in labels)
 N=L**3
 start=[exp(-1j*z)for z in vals];U=[1.]*N
 A=[]
 for t in range(1,1281 if L<=20 else 161):
  U=[a*b for a,b in zip(U,start)]
  if t>=32:A.append(((N+abs(sum(U))**2)/(N*(N+1)),t))
  if t in (160,1280):print(L,t,*max(A))
