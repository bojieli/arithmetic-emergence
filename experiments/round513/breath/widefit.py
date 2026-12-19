from latefit import *
for f in sorted(glob.glob('amp/*_1_0.05_*_0.005.npz')):
    a,b=[np.load(f[:-9]+e+'.npz') for e in ['0.005','-0.005']]
    for lo in [200,400]:
        panel(f,np.log(a['A']/b['A'])/.01,(a['F']-b['F'])/.01/np.mean(a['F']+b['F'])*2,lo,2050)
