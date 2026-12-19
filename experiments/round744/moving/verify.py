from init import *
nr,nz,idx,d,G=generate('uniform','rest',c,2*c,2)
A=np.empty((2,125,nr,nz))
for m in range(25):
    for i in range(0,nr,12):
        A[:,m*5:m*5+5,i:i+12,:]=next(G)
with open('../../round634/weak/weak_0.bin','rb') as f:
    ids=np.fromfile(f,'i',625).reshape(125,5)
    w=np.fromfile(f,'d',5)
    a=np.fromfile(f,'d').reshape(2,125,801)
assert (np.sort(ids)==np.sort(idx)).all()
r=np.arange(1,nz//2+1)
err=abs(A[:,:,0,nz//2+1:]*r-a[:,:,r]).max()
print('R634 radial vs cylinder rest error',err)
assert err<1e-12
for h in [.08,.04,.02,.01]:
    nr,nz,I,d,X=generate('tour','boost',h,2,10,False)
    _,_,_,_,Y=generate('tour','boost',h,2,10,True)
    B0=B1=E=0.
    for m in range(25):
        x=next(X)[0,:,0,:]
        y=next(Y)[0,:,0,:]
        ax=np.diff(x,axis=-1)/h
        ay=np.diff(y,axis=-1)/h
        coeff=d[np.arange(-(nz//2),nz//2)%len(d),5*m:5*m+5].T
        B0+=np.sum((ax*coeff-c*c*ax)**2)
        B1+=np.sum((ay*coeff-c*c*ax)**2)
        E+=np.sum((c*c*ax)**2)
        for j in range(12,nr,12):next(X);next(Y)
    print('initial axial flux RMS mismatch uncorrected corrected',h,np.sqrt(B0/E),np.sqrt(B1/E))
