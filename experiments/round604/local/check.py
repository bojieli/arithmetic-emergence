from dev import cases
from sparse import *
if __name__=='__main__':
    m=Model(tuple(int(d) for d in sys.argv[1:]) or (260,270,280,290))
    scores={}
    for x,t,L,R,g in cases():
        for tag,(d,l,r,b,y,start,h,margin) in sparse(m,x):
            scores.setdefault(tag,[]).append([abs(d-260),abs(start-t-400),abs(h/g-1),max(abs(l-L),abs(r-R)),margin])
    print('D,t,g,a, min margin')
    for tag,q in scores.items():
        print(tag,*np.max(q,axis=0)[:4],np.min(q,axis=0)[4])
