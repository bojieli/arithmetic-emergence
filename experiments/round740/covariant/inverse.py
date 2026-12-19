from score import *
for k in (1,2):
    for tag in (str(k),'r.08_'+str(k),'r.04_'+str(k)):
        rs,_=read(tag+'_rest')
        def ph(u):
            a=np.unwrap(np.angle(project(u)))
            assert np.all(np.diff(a)>0)
            return a
        inv=CubicSpline(ph(rs[:,1:4]),rs[:,0])
        for kind in (['boost','naive','noscalar'] if tag==str(k) else ['boost']):
            d,_=read(tag+'_'+kind)
            tr=inv(ph(d[:,4:7]))
            rates=[(tr[j*32]-tr[i*32])/((j-i)*1.024) for i,j in [(0,80),(16,64),(16,40),(40,64)]]
            ref=CubicSpline(rs[:,0],rs[:,1:4])(tr)
            print(tag,kind,'max clock error',max(abs(tr-rho*d[:,0])),'inverse rates',*map(float,rates),'max amplitude and scalar mismatches at phase-matched age',max(abs(abs(project(ref))-abs(project(d[:,4:7])))),max(abs(ref[:,2]-d[:,6])))
