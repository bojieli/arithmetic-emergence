from source import *
print('omega h R N start Omega lambda gamma chi share0 rate0')
for p in sorted(Path('.').glob('third_*.npz')):
 _,w,h,R,N,t=p.stem.split('_')
 f=np.load(p);core=np.load(f'../../round666/window/core_{w}_{h}_{R}.npz')
 w=float(w);h=float(h);z=complex(f['z'])
 a=mix.unpack(core['A']);X=a[1][:,lookup]
 E,U=np.linalg.eigh(M(2));V=U[:,abs(E-b*b)<1e-7]
 W=np.linalg.eigh(M(1))[1][:,:5]
 xp=(f['x']@V.conj())@V.T;A=(X@W.conj())@W.T
 s=np.mean(xp*A.conj()**2,axis=1)
 chi=abs(s[0])/(np.mean(abs(xp[0])**2)**.5*np.mean(abs(A[0])**4)**.5)
 print(w,h,R,N,t,'%.9f %.6f %.6g %.6f %.6g %.6g'%(z.imag,(z.imag+b-2*w)/(m-w),z.real,chi,f['P'][int(N)]/f['P'].sum(),-f['F'][int(N)]/(2*f['S'].sum())))
