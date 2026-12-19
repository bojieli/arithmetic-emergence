from finite import *
# E_t lower bound by eliminating common fields, histogram preserved.
C=np.mean((T[idx]-T)**2,axis=2).min()
print('step squared min',C)
print('dimension h upper_H K_upper alpha_min worst_speed_gap_min')
for h in [.01,.02,.04]:
    t=h*h
    for d in [1,2,3]:
        L=4*d*T.max()+t*mass.max()
        E=mass[1]*C/L**2
        K=T.mean()-C/L
        a=t*E/K
        print(d,h,L,K,a,1-np.sqrt(1-2*mass.max()*a))
