from archive import *
def coupled(m,x,M,t,D,g,j=0):
    z,B,_=m.context(x,M,t,j)
    def cost(p):
        d,h=p[:2]
        a,b=complex(*p[2:4]),complex(*p[4:])
        return ((m.weights(d)@B.reshape(len(B),-1)).reshape(len(z),-1)@features(a,b)*h-z)*1e6
    p=least_squares(cost,np.r_[D,g,np.zeros(4)],x_scale='jac').x
    d,h=p[:2]
    u,v=complex(*p[2:4]),complex(*p[4:])
    c=m.weights(d)@m.F
    y=c@even(u,v)[:5]
    return d,u-v,u+v,y-c[0],y,t+400,h
if __name__=='__main__':
    m=Model(tuple(int(d) for d in sys.argv[1:]) or (260,270,280,290))
    s={}
    for x,t,L,R,g,D in archive():
        for tag in ['three','axial','single','pair']:
            M=subsets[tag]
            for j in range(5):
                d,l,r,b,y,i,h=coupled(m,x,M,t,D+.01,g+.0001,j)
                s.setdefault((tag,j),[]).append([d-D,h/g-1,max(abs(l-L),abs(r-R))])
    for tag,a in s.items():
        e=abs(np.array(a))
        print(tag,'max D g A',*np.round(e.max(axis=0),5),'hits',sum(np.all(e<[1,.01,.02],axis=1)))
