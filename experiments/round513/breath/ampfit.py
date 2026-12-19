from latefit import *
for f in sorted(glob.glob('amp/*_0.npz')):
    d=np.load(f)
    a,b=[np.load(f[:-5]+e+'.npz') for e in ['0.005','-0.005']]
    for lo,hi in [(200,2050),(400,2050),(100,6400)]:
        panel(f,d['a'],d['d'],lo,hi)
        panel(f+'pair',np.log(a['A']/b['A'])/.01,(a['F']-b['F'])/.01/d['F'],lo,hi)
