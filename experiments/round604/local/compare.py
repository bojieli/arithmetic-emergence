from nuisance import *
from dev import cases
if __name__=='__main__':
    m=Model(tuple(int(d) for d in sys.argv[1:]) or (260,270,280,290))
    for tag,M in subsets.items():
        if tag=='center':continue
        s={}
        T=[]
        for x,t,L,R,g in cases():
            i,d,h,margin=profile(m,x,M)
            T.append([abs(i-t),d-260,h/g-1,margin])
            for j in [0,1,2,3,4]:
                for order in range(-1,4):
                    if order==-1:l,r,*_=m.inputs(m.context(x,M,i,j),d,h,1)
                    else:l,r,*_=adaptive(m,x,M,i,d,h,order,j)
                    s.setdefault((order,j),[]).append(max(abs(l-L),abs(r-R)))
        print(tag,'t,d,g,margin',np.min(T,0),np.max(T,0))
        for k in sorted(s,key=lambda v:max(s[v]))[:5]:
            print(tag,k,'mean/max',np.mean(s[k]),max(s[k]))
