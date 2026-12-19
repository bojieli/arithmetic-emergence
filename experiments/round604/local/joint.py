from archive import *
def joint(m,x):
    t,D,g,ratio=profile(m,x,subsets['axial'])
    for j in range(1,6):
        yield f'joint{j}',(D,*m.inputs(m.context(x,P[:2],t,j),D,g,1),400+t,g,ratio)
if __name__=='__main__':
    m=Model(tuple(int(d) for d in sys.argv[1:]) or (260,270,280,290))
    s={}
    for x,t,L,R,g,D in archive():
        for tag,(d,l,r,b,y,i,h,ratio) in joint(m,x):
            s.setdefault(tag,[]).append([d-D,h/g-1,max(abs(l-L),abs(r-R))])
    for tag,a in s.items():
        e=abs(np.array(a))
        print(tag,'max D g A',*np.round(e.max(axis=0),5),'hits',sum(np.all(e<[1,.01,.02],axis=1)))
