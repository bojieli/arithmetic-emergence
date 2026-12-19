from latefit import *
for f in sorted(glob.glob('out/*_0.005.npz')):
    a,b=[np.load(f[:-9]+e+'.npz') for e in ['0.005','-0.005']]
    for lo,hi in [(200,2050),(100,6400),(1000,6000)]:
        panel(f,np.log(a['A']/b['A'])/.01,(a['F']-b['F'])/.01/np.mean(a['F']+b['F'])*2,lo,hi)
for f in sorted(glob.glob('out/*_0.npz')):
    a=np.load(f)
    for lo,hi in [(200,2050),(100,6400),(1000,6000)]:
        panel(f,a['a'],a['d'],lo,hi)
