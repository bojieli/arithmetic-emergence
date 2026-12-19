from probe import *
def pop(i):return 1^(int(i).bit_count()%2)
def second(bit=1):
   p=0
   r=np.zeros(125,int)
   w=np.empty(250*101+300,int)
   for i in range(len(w)):
        w[i]=p
        s=pop(r[p])^bit
        r[p]+=1
        p=links[p,2*s]
   return w
