import numpy as np,phase,variant,sys
n=int(sys.argv[1]);m=sys.argv[2]
variant.extra=[]
fn=phase.scan if m=='base' else variant.scan
den=np.load(f'../../round1001/gauge/{n}_pure_2.npz')['x'][0,:4].sum()
a=np.array([fn(n,'pure',[-.08,.08],theta=2*np.pi*k/17,dr=1) for k in range(17)])
np.save(f'fine_{m}_{n}.npy',a)
z=(a[:,1]-a[:,0])/.16*(-580*phase.c/den)
print(n,m,z.sum(-1)[0],(z.sum(-1)-2*z[:,:,0]).mean(0))
