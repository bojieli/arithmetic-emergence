from rotor import *
from collections import defaultdict
def walk(t,g):
 x,y,z=g
 c=t[x+5*y]
 if c==0:return (x+1)%5,y,(z+y)%5
 if c==1:return (x-1)%5,y,(z-y)%5
 if c==2:return x,(y+1)%5,z
 return x,(y-1)%5,z
# Enumerate affine scalar sensor ax+by projected to an arbitrary one-of-four action table and all directions.
# Need complete orbit, hence visit all 25 base vertices before closure.
def find():
 V,left,I,mul=graph(4)
 for sensor in [[1,i] for i in range(5)]+[[0,1]]:
    a,b=sensor
    count=0
    for actions in product(range(4),repeat=5):
       seq=[actions[(a*x+b*y)%5] for y in range(5)for x in range(5)]
       p=(0,0,0);seen=set()
       while p not in seen:
           seen.add(p);p=walk(seq,p)
       count=max(count,len(seen))
    print('affine',a,b,'largest',count)
 for a,b in product(range(5),repeat=2):
    senses=np.array([(a*x+b*y+z)%5 for x,y,z in V])
    largest=0;best=None
    for actions in product(range(4),repeat=5):
       p=0;seen=set()
       while p not in seen:
           seen.add(p);p=left[p,actions[senses[p]]]
       if len(seen)>largest:largest=len(seen);best=actions
    print('central',a,b,'largest',largest,best)
 # A low-memory externally phased heading reads selected coordinates, no rotor
 word='XXXXYXXXXYXXXXYXXYxxxyxYY'
 table={};p=0
 for c in word:
    k=V[p][:2]
    assert k not in table
    table[k]='XxYy'.index(c)
    p=left[p,table[k]]
 p=0;seen=set()
 while p not in seen:
    seen.add(p);p=left[p,table[V[p][:2]]]
 print('site-table',len(seen),p)
if __name__=='__main__':find()
