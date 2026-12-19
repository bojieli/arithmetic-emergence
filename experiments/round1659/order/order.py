import numpy as np
def search(A,B,lag=2400):
 assert min(np.diff(A).min(),np.diff(B).min())>0
 l=np.searchsorted(B,A-1e-8,side='right')-1
 r=np.searchsorted(B,A+1e-8)
 k=np.arange(len(A))
 last=np.minimum(k-lag,np.searchsorted(l,r-lag,side='right')-1)
 ok=(r<len(B))&(last>=np.searchsorted(l,0))
 if len(B)<=lag:return None
 cost=1999*k-2001*l
 cost[l<0]=10**15
 w=1999*k-2001*r-np.minimum.accumulate(cost)[last.clip(0)]
 w[~ok]=-10**15
 first=np.maximum(np.searchsorted(l,0),np.searchsorted(l,r-lag,side='right'))
 short=1999*(k-first)-2001*lag
 short[(first>k-lag)|(r>=len(B))]=-10**15
 if max(w.max(),short.max())==-10**15:return None
 if short.max()>w.max():
  j=int(short.argmax());i=int(first[j])
  u=int(min(l[i],len(B)-1-lag));v=u+lag
  w[j]=short[j]
 else:
  j=int(w.argmax());i=int(cost[:last[j]+1].argmin())
  u=int(l[i]);v=int(r[j])
 a=j-i;b=v-u
 assert min(a,b)>=lag and w[j]==1999*a-2001*b
 assert B[u]<A[i]<A[j]<B[v]
 return dict(ticks=[i,j,u,v],phases=[A[i],A[j],B[u],B[v]],excess=int(w[j]),ppm=1e6*(a-b)/(a+b))
