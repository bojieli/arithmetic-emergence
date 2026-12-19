from rotor import *
import sys
sys.path.insert(0,'../../round718/mixing')
from cell import b,indices,cell,directional
V,left,I,mul=graph(4)
def evaluate(word,tag):
 p=indices([V[v] for v in word])
 vel=np.sqrt(1/(1/b[p]).mean(axis=0))
 c=cell(p)
 q=np.sqrt(directional(c,np.sqrt(.5),np.sqrt(.5)))
 print(tag,*metrics(word),'speed1D',vel.min(),vel.max(),'spread2D',np.ptp(c,axis=0),'diag',q.min(),q.max())
def gen(order):
 return run(left,np.tile(order,(125,1)),np.zeros(125,int))
for name,order in [('rotor4',[0,1,2,3]),('rotor2',[0,2]),('rotor5',[0,1,2,3,0])]:
 head,word=gen(order)
 print('head',len(head))
 evaluate(word,name)
 if name=='rotor4':
    print('finite prefix start, speeds min max, speed RMS wrt limit')
    for n in [125,250,500,1000,2000,4000,8000]:
        p=indices([V[v]for v in np.r_[head,np.tile(word,16)][:n]])
        vel=np.sqrt(1/(1/b[p]).mean(axis=0))
        print(n,vel.min(),vel.max(),np.sqrt(np.mean((vel-1/np.sqrt(np.mean(1/b)))**2)))
 # rotor on (x,y) only
 q=left[::5]//5
 a,w=run(q,np.tile(order,(25,1)),np.zeros(25,int))
 z=0;path=[]
 for j,cur in enumerate(w):
    path.append(cur*5+z)
    e=list(q[cur]).index(w[(j+1)%len(w)])
    z=left[path[-1],e]%5
 assert z==0
 evaluate(np.array(path),'center-blind'+name)
# imbalance: duplicate every exit from x=0? duplicating all edges there leaves same transition.
# alternative weights: duplicate +X when x=0, -X when x=1, both axes in reverse balance
# append self-avoiding state logic via paired duplication on the edge x0->x1, constant degree via duplicate Ys elsewhere
order=np.tile(np.arange(8)%4,(125,1))
# add a pair of extra X moves only at x=0,1. For other x duplicate Y and y. Degrees remain uniform. 
for j,v in enumerate(V):
 order[j,4:]=[0,0,2,3] if v[0]==0 else ([1,1,2,3] if v[0]==1 else [2,3,2,3])
head,w=run(left,order,np.zeros(125,int))
evaluate(w,'variable order symmetric')
# one-way counts as a check using exact stationary distribution, not very long recurrence
P=np.zeros((125,125))
for j,v in enumerate(V):
 P[j,left[j]]=np.array([2,1,1,1] if v[0]==0 else [1,2,1,1])/5
p=np.linalg.solve(np.eye(125)-P.T+1/125,np.ones(125)/125)
assert np.allclose(p@P,p)
speed=np.sqrt(1/(p@(1/b[indices(V)])))
print('asymmetric',p.min(),p.max(),'speed',speed.min(),speed.max())
# primitive directed x and y rotor on all 625
V6,left6,_,_=graph(6)
head,w=run(left6,np.tile([0,2,4],(625,1)),np.zeros(625,int))
print('directed625',len(head),metrics(w))
