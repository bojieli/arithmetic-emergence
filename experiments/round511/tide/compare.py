import numpy as np
def norm(x):return np.sqrt(np.mean(abs(x)**2))
for D in [220,260]:
    obs=np.load(f'../../round512/mirror/data/w_{D}_0_reverse_2_0.05_1100.npz')
    t=slice(400,None)
    for M in [2,3,4]:
        pred=np.load(f'gal_1.45259_{D}_2_0.05_{M}_False.npz')['z'][:,1:].reshape(1101,3,M)
        for m in range(1,M):
            y=(obs[f'l{2*m}_64']/obs['l0_64'])[t]
            p=(pred[:,:,m]/pred[:,:,0])[t]
            q=np.load(f'pred_ret_{D}_2_0.05_{2*m}.npz')['ratio'][t]
            print('D M ell RMSobs relerr_lin relerr_gal cos_gal',D,M,2*m,norm(y),norm(y-q)/norm(y),norm(y-p)/norm(y),(np.vdot(y,p)/np.linalg.norm(y)/np.linalg.norm(p)).real)
