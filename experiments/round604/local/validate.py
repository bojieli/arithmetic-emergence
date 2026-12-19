from dev import cases
from sparse import *
m=Model(tuple(int(d) for d in sys.argv[1:]) or (260,270,280,290))
s={}
for x,t,L,R,g in cases():
    for tag,(d,l,r,b,y,i,h,margin) in sparse(m,x):
        s.setdefault(tag,[]).append([abs(i-t-400),d-260,h/g-1,max(abs(l-L),abs(r-R)),margin])
for tag,a in s.items():
    e=abs(np.array(a))
    print(tag,'max t D g A',*e.max(axis=0)[:4],'margin min',min(e[:,4]),'hits',sum(np.all(e[:,:4]<[1,1,.01,.02],axis=1)))
