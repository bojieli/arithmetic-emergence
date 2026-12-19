from weak import *
load=lambda sign: np.load('br0.5_240.0_4_'+str(float(sign))+'_0.1.npz')
p,n=load(1),load(-1)
I=(5*((-x)%5)+(-y)%5).ravel()
print('inversion difference',abs(p['A'][:,:,I]-n['A']).max(), 'delta omega',abs(p['w']-n['w']))
