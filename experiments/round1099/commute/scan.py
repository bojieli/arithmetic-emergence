def bit(n):return 1^(n.bit_count()&1)
def walk(f,n=100000):
 p=0;w=[];c=[0]*125;hist={};stats={};checks=[]
 for j in range(n):
  if p==0 and c[p]%4==0:
   m=c[p]//4
   t=tuple(a-4*m for a in c)
   checks.append((m,j,t))
   for k in (1,2,3,4,5,6,7,8,10,12):
    if m>=k:
     key=(k,tuple(map(bit,range(m-k,m))))
     if hist.setdefault(key,t)!=t:stats[k]=m
  w.append(p);b=bit(c[p]);c[p]+=1;p=f(p,b)
 return w,checks,stats
def direct(p,b):return (p+5)%125 if b==0 else p//5*5+(p+1)%5
def cyclic(i):return lambda p,b:(p+(i if b else 1))%125
if __name__=='__main__':
 for i in [0,124,2,3,4,5,6,7,8,11,12,17,21,24,25,26,31,32,41,61,62,63,64,101]:
  w,cc,stats=walk(cyclic(i) if i else direct)
  print(i,len(cc),max(-min(t) for m,j,t in cc),len(set(t for m,j,t in cc)),stats)
