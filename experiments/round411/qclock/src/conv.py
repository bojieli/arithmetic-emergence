import numpy as np,sys
for a in sys.argv[1:]:
    d=np.load('sol%s.npz'%a); r=d['r'];Y=d['Y'];u=d['u']
    assert abs(r[1]-r[0]-0.05)<1e-12 and Y.shape[0]==5
    R=r[-1]; Q=4*np.pi*R*(1-Y[:,-1].mean())
    hdr=np.array([float(d['w']),float(d['E']),float(d['N']),Q,r[1]-r[0],len(r),0,0])
    with open('prof%s.bin'%a,'wb') as f:
        hdr.tofile(f);Y.astype(float).tofile(f);u.astype(float).tofile(f)
    print(a,'w=%.10f E=%.8f N=%.8f Q=%.8f np=%d umax=%.5f'%(hdr[0],hdr[1],hdr[2],Q,len(r),np.abs(u).max()), 'Y tail const',(1-Y[:,-1])*R*4*np.pi)
