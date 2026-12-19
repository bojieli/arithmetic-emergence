import numpy as np,sys
v=1/np.sqrt(5);g=np.sqrt(1.25);h=2/3
Z=np.arange(-128,129);tag=sys.argv[1];k=int(sys.argv[2])
x=np.memmap(tag+'.bin',dtype=float,mode='r')[-8001*721*10:].reshape(-1,721,10)
def weights(f,width):
 x=range(1-width,width+1)
 return np.stack([np.prod([(f-j)/(i-j) for j in x if i!=j],axis=0) for i in x],axis=-1)
def slice_at(age,P):
 t=g*(age+v*Z);z=g*(Z+v*age)
 i=np.floor(t).astype(int)[:,None]+np.arange(1-P,P+1)
 a=360+z[:,None]/h-np.floor(v*i/h+.5)
 j=np.floor(a).astype(int)[:,:,None]+np.arange(1-P,P+1)
 assert min(i.ravel())>=0 and j.min()>=0 and j.max()<721
 y=x[i[:,:,None],j,5*k-5]+1j*x[i[:,:,None],j,5*k-4]
 return np.einsum('ijk,ijk,ij->i',y,weights(a%1,P),weights(t%1,P))
np.savez_compressed(sys.stdout.buffer,**{'q'+str(P):np.stack([slice_at(A,P) for A in [200,320,480]]) for P in [4,6]})
