from launch import *
receiver('a')
D=220;Q=charge('b')
t=np.arange(1101);r=np.arange(752)*2
wave=extended.force(r,D,Q,9)
extra=np.load('charged.npy')[:,:,:,:,:, [0,4,3,2,1]].copy()
extra[:,:,:,0]-=wave[:,:60,:,None,None]
extra[:,:,0,0]+=Q/D
extra[:,0,0,0]+=wave[:,0,0,None,None]-wave[:,1,0,None,None]
extra[:,0,:,0]-=extra[:,0,:,0].mean(axis=(2,3),keepdims=True)
extra[:,:60]*=np.exp(-np.maximum(0,r[:60]-108)**2/36)[None,:,None,None,None,None]
g=r*(1-Q/D)
U=single.X(g.clip(max=single.X.x[-1]))*(1-Q/D)
V=single.P(g.clip(max=single.X.x[-1]))*(1-Q/D)**2
m=g>single.X.x[-1]
U[m]=-single.B/r[m,None,None];V[m]=0
x,wg=np.polynomial.legendre.leggauss(17)
ell=np.arange(9)
mat=eval_legendre(ell[None,:],x[:,None])
mat2=mat*wg[:,None]*(2*ell[None,:]+1)/2
init=mat.tobytes()+mat2.tobytes()+(np.array([U,V])*r[None,:,None,None]).tobytes()+ell.astype('i').tobytes()
def sim(*args):
    E=np.roll(extra,j,axis=5)
    raw=bytearray(init)
    raw.extend(E[0].tobytes())
    raw.extend(E[0].tobytes())
    raw.extend(E[1].tobytes())
    for n in range(1101):
        if n+2<=1100:raw.extend(E[n+2].tobytes())
        if n==0:raw.extend(wave[0].tobytes())
        if n+1<=1100:raw.extend(wave[n+1].tobytes())
    y=np.frombuffer(subprocess.check_output(['./ab','2','.05',str(1-Q/D),'9'],input=bytes(raw))).reshape(1101,-1,9,11)[:,:81].copy()
    W=E[:,:,:,0]@np.exp(4j*np.pi*np.arange(5)/5)
    y[:,:60,:,:5]+=W.real;y[:,:60,:,5:10]+=W.imag;y[:,:60,:,10]+=E[:,:,:,0].mean((3,4))
    return y
extended.sim=sim
base=np.load('a_b_220_9_2_0.05.npz')['net']
fine=np.load('a_b_220_9_0.5_0.05.npz')['net']
for j in range(5):
    extended.run(D,'b',9,2,.05,prefix=f'full{j}')
    new=np.load(f'full{j}_b_220_9_2_0.05.npz')['net']
    print('j',j,'shift',new-base,'adjusted',fine+new-base,flush=True)
