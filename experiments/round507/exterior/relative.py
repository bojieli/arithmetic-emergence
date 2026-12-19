from pade import *
print('h dt kind pair/side method n-translation runs mean residual, SDs clock, ext+kin, residual, ext-only in ppm')
for key in sorted(DATA.files):
    if '_220_0_' not in key:continue
    p,D,j,kind,h,dt,T=key.split('_')
    for side in [0,1]:
        keys=[key.replace('_220_0_',f'_220_{j}_') for j in range(-2,3)]
        if any(k not in DATA or not (P/'compact'/(k+'_'+str(side)+'.npz')).exists() for k in keys):continue
        A=[samples(k,side) for k in keys]
        for method in ['poly','pade','lin']:
            for mode in ['ev','raw']:
                def one(me,inv,V):
                    g=(r>=56)&(r<=90)
                    s=estimate(r[g],(wt@(inv*V[mode]))[g],method)
                    k=wt@(inv-1).ravel()
                    return [me,s+k,me-s-k,s]
                R=np.array([one(*a) for a in A])*1.e6
                print(h,dt,kind,p+str(side),method,mode,'%7.1f'%R[:,2].mean(),*['%.3f'%v for v in R.std(0)])
