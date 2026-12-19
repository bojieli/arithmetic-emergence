from finite import *
D=np.rint(4*np.eye(N)-8*M).astype(int)
a=Vblocks[2]@Vblocks[2].T
b=Vblocks[6]@Vblocks[6].T
A=np.rint(500*(a+b)).astype(int)
B=np.rint(500*(a-b)/np.sqrt(5)).astype(int)
assert np.array_equal(A,A.T) and np.array_equal(B,B.T)
assert np.array_equal(A@A+5*B@B,1000*A)
assert np.array_equal(A@B+B@A,1000*B)
assert np.array_equal(2*D@A,3*A+5*B)
assert np.array_equal(2*D@B,A+3*B)
assert np.trace(A)==14000 and np.trace(B)==0
assert abs((A+np.sqrt(5)*B)/1000-a).max()<1e-10
assert abs((A-np.sqrt(5)*B)/1000-b).max()<1e-10
# scaled Gram of two compressions. Exact integer definiteness by Bareiss
def positive(Q):
    old=1
    Q=Q.astype(object)
    for i in range(len(Q)):
        d=Q[i,i]
        assert d>0
        tail=Q[i+1:,i+1:]
        y=d*tail-Q[i+1:,i,None]*Q[i,None,i+1:]
        assert (y%old==0).all()
        tail[:]=y//old
        old=d
    return len(str(d))
G=A*A+5*B*B
print('verified projectors rank 14, min eig of joint Gram',np.linalg.eigvalsh(G)[0]/500000)
print('positive pivots of joint Gram−.00216 I',N,positive(G-1080*np.eye(N,dtype=int)),'digits in scaled determinant')
print('numeric dimension of W-null space',N-np.linalg.matrix_rank(a*a,tol=1e-10))
# Find rational blind directions of the first block if present
print('numeric simultaneous kernel',N-np.linalg.matrix_rank(np.vstack([G,A*B]),tol=1e-8))
# Arbitrary homogeneous positive stiffnesses allowed as control
c0=np.eye(N)[:,0]
P=np.eye(N)-np.linalg.pinv(a*a,rcond=1e-9)@(a*a)
d=P@c0
d=.4*d/abs(d).max()
assert abs(d.mean())<1e-12
print('example label stiffness range',min(1+d),max(1+d))
for i,v in enumerate(Vblocks):
    print(i,'rank',v.shape[1],'speed extrema',np.sqrt(np.linalg.eigvalsh(v.T@((1+d[:,None])*v)))[[0,-1]])
# finite h, same spatial layering for every label
for p in [np.ones(N),1+d]:
    l=np.array([.45,.65,.9,1.1,1.45])[:,None]**2
    z=l*p
    for h in [.02,.25]:
        f=[]
        for v in Vblocks:
            m=v[:,0]@M@v[:,0]
            k=operator(z,h,m,v)
            assert np.max(np.abs(k-v.T@((p/(1/l).mean())[:,None]*v)))<1e-9
            f.extend(np.sqrt(np.linalg.eigvalsh(k)))
        print('common corrector h',h,'max relative difference',max(abs(np.array(f)/f[0]-1)))
