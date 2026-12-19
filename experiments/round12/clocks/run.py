"""Two-way group clocks, exact harmonic propagation of finite-width packets."""
from pathlib import Path
import math,json,cmath
pi=math.pi
c=math.sqrt(2)
def disp(x,z):
    K=4*(math.sin(x/2)**2+math.sin(z/2)**2)
    omega=math.sqrt(K*(K+2))
    f=2*(K+1)/omega if K else 0
    return omega,f*math.sin(x),f*math.sin(z)
def tilt(k,u):
    lo=0.;hi=pi/2
    assert disp(0,k)[2]>u
    for _ in range(60):
        a=(lo+hi)/2
        if disp(k*math.cos(a),k*math.sin(a))[2]<u:lo=a
        else:hi=a
    x,z=k*math.cos(a),k*math.sin(a)
    assert abs(disp(x,z)[2]-u)<1e-12
    return x,z
def packet(x,z,sigma,t):
    # Periodic N by N neutral subspace. Evaluate the first circular moments
    # by spectral overlap on a truncated Gaussian (intensity sd sigma).
    N=8192; dk=2*pi/N
    def indices(k):
        return range(math.floor((k-7*sigma)/dk),math.ceil((k+7*sigma)/dk)+1)
    modes={}
    for i in indices(x):
        for j in indices(z):
            a,b=i*dk,j*dk
            if i==j==0:continue
            amp=math.exp(-((a-x)**2+(b-z)**2)/(4*sigma**2))
            modes[i,j]=amp*cmath.exp(-1j*t*disp(a,b)[0])
    norm=math.fsum(abs(v)**2 for v in modes.values())
    vals=[]
    for di,dj in [(1,0),(0,1)]:
        corr=sum(v*modes.get((i+di,j+dj),0j).conjugate() for (i,j),v in modes.items())/norm
        assert abs(corr)>.8
        vals.append(cmath.phase(corr)/dk)
    return vals
rows=[];checks=[]
L=1024
for beta in (0,.3,.6,.8):
    u=beta*c;sr=math.sqrt(1-beta**2)
    for wl in (128,64,32,16,8,4):
        k=2*pi/wl
        v=disp(0,k)[2]
        x,z=tilt(k,u)
        g=disp(x,z)[1]
        out=L/(v-u);back=L/(v+u)
        flat=2*L/v
        transverse=flat/(2*L/g)
        uncontracted=flat/(out+back)
        contracted=uncontracted/sr
        rows.append(dict(beta=beta,wavelength=wl,sr=sr,v=v,tilt_x=x,tilt_z=z,transverse_speed=g,
            parallel_fixed=uncontracted,parallel_contracted=contracted,transverse=transverse,
            contraction_to_equalize=uncontracted/transverse))
        if beta==.6 or beta==.8:print(beta,wl,sr,uncontracted,contracted,transverse,uncontracted/transverse)
        if beta==.6 and wl in (128,16,4):
            for sigma in (.006,.003,.0015):
                for label,a,b,t in [('long_out',0,k,out),('long_back',0,-k,back),('oblique_out',x,z,L/g),('oblique_back',-x,z,L/g)]:
                    _,vx,vz=disp(a,b)
                    target=[t*vx,t*vz]
                    measured=packet(a,b,sigma,t)
                    rel=math.dist(target,measured)/L
                    checks.append(dict(wavelength=wl,sigma=sigma,arm=label,time=t,target=target,centroid=measured,miss_over_L=rel))
for sigma in (.006,.003,.0015):
    print(sigma,max(r['miss_over_L'] for r in checks if r['sigma']==sigma))
assert max(abs(r['parallel_fixed']-1) for r in rows if r['beta']==0)<1e-12
assert max(abs(r['transverse']-1) for r in rows if r['beta']==0)<1e-12
assert len(rows)==24 and len(checks)==36
for sigma,limit in ((.006,.019),(.003,.0047),(.0015,.0012)):
    assert max(r['miss_over_L'] for r in checks if r['sigma']==sigma)<limit
Path(__file__).with_name('results.json').write_text(json.dumps(dict(L=L,rates=rows,packets=checks),indent=2)+'\n')
