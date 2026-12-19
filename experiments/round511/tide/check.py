from gal import *
for D,h,dt,M in [(220,2,.05,5),(220,1,.05,4),(220,2,.1,4),(260,2,.1,4),(260,2,.05,5)]:
    T=np.arange(1101)
    def slope(a):return np.polyfit(T[900:],a[900:],1)[0]
    ref=calc(D,h,dt,1)[1]
    rate=slope(np.unwrap(np.angle(ref)))
    z=calc(D,h,dt,M)[1]
    print('D h dt M ppm',D,h,dt,M,slope(np.angle(z/ref))/rate*1e6,flush=True)
