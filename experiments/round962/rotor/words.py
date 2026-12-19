from probe import *
def cycle(r,bit):
    r=r.copy();p=0;j=0;path=[]
    while True:
        path.append(p)
        if p==0:
            s=bit^j;j+=1
        else:
            r[p]^=1;s=r[p]
        p=links[p,2*s]
        if p==0 and j==2:return r,np.array(path)
def pair(r):
    a,A=cycle(r,1)
    b,B=cycle(r,0)
    assert np.array_equal(a,r) and np.array_equal(b,r)
    return A,B
if __name__=='__main__':
    r=np.zeros(125,int);x=np.linspace(.0002,.12,100)
    for it in range(5):
        s,A=cycle(r,1);t,B=cycle(r,0)
        print(it,len(A),len(B),np.sum(s!=t),np.sum(s!=r))
        if np.array_equal(s,r):
            A,B=pair(r)
            print('starts',A[:10],B[:10],np.nonzero(A==0),np.nonzero(B==0))
            print('score',score(A,x),score(B,x),score(np.r_[A,B],x),score(np.r_[B,A],x))
            break
        assert np.array_equal(s,t)
        r=s
    with open(sys.argv[1] if len(sys.argv)>1 else 'words.txt','w') as f:
        for path in [np.r_[A,B],np.r_[B,A]]:
            for g in range(125):
                print(500,g,*np.rint(400*T[path,g]).astype(int),file=f)
