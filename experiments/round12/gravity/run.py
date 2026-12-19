"""Axis Green function on the infinite cubic lattice. Python 3 stdlib."""
import math as m
from pathlib import Path
import json

def quadrature(n):
    """Legendre polynomial roots and weights mapped to [0, 1]."""
    samples=[]
    for i in range(n):
        z=m.cos(m.pi*(i+.75)/(n+.5))
        for _ in range(15):
            p,q=1.,0.
            for k in range(1,n+1):
                p,q=((2*k-1)*z*p-(k-1)*q)/k,p
            dp=n*(q-z*p)/(1-z*z)
            z-=p/dp
            if abs(p/dp)<1e-15: break
        assert abs(p/dp)<1e-15
        samples.append(((1+z)/2,1/((1-z*z)*dp*dp)))
    assert abs(sum(w for z,w in samples)-1)<1e-14
    return samples

def transverse(n):
    grid=quadrature(n)
    # Duffy map followed by u=t⁴ resolves the small-q region.
    return [(4*(m.sin(m.pi*t**4/2)**2+m.sin(m.pi*t**4*v/2)**2),4*t**7*wt*wv)
            for t,wt in grid for v,wv in grid]
def green(grid,g,r):
    def val(x,w):
        q=2*m.asinh(m.sqrt(2*g+x)*.5)
        return w*m.exp(-r*q)/m.sinh(q)
    return m.fsum(val(x,w) for x,w in grid)
def dispersion(g,k):
    K=4*m.sin(k/2)**2
    omega=m.sqrt(K*(K+2*g))
    D=omega/m.sqrt(2*g*K)
    R=K/(K+2*g)
    assert abs(R-1+1/D**2)<2e-15
    return dict(frequency=omega,static_fourier_ratio=R,lattice_phase_ratio=D,phase_ratio=omega/(m.sqrt(2*g)*k))
def scan(n):
    xy=transverse(n)
    results=[]
    for r in (4,8,16,32,64,128):
        k=1/r
        G0=green(xy,0,r)
        def R(g):return green(xy,g,r)/G0
        # Bracket the largest g preserving 90% of the static Green function.
        lo,hi=0,.1/r**2
        assert R(hi)<.9
        for _ in range(34):
            g=.5*(lo+hi)
            if R(g)>.9:lo=g
            else:hi=g
        K=4*m.sin(k/2)**2
        minimum_g_for_sound=K*K/(2*(1.1**2*k*k-K))
        assert hi<minimum_g_for_sound
        # After calibration at the first distance, ask if the next octave fits.
        def octave_static(g):
            return 2*green(xy,g,2*r)/green(xy,g,r)
        def octave_speed(g):
            return dispersion(g,k)['phase_ratio']/dispersion(g,k/2)['phase_ratio']
        a,b=0,.1/r**2
        assert octave_static(a)>.9 and octave_static(b)<.9
        for _ in range(34):
            mid=(a+b)/2
            if octave_static(mid)>.9:a=mid
            else:b=mid
        K2=4*m.sin(k/4)**2
        g_cut=(K*K-4*1.1**2*K2*K2)/(2*(4*1.1**2*K2-K))
        assert abs(octave_speed(g_cut)-1.1)<1e-12 and b<g_cut
        results.append(dict(r=r,octave_static_max=a,octave_sound_min=g_cut,octave_speed_at_static=octave_speed(a),octave_static_at_sound=octave_static(g_cut),scaled_G0=4*m.pi*r*G0,g_static_max=lo,
              phase_ratio_static=dispersion(lo,k)['phase_ratio'],
              g_sound_min=minimum_g_for_sound,static_ratio_sound=R(minimum_g_for_sound),
              samples=[dict(g=g,static_ratio=R(g),**dispersion(g,k)) for g in (1,.01,1e-4,1e-6,1e-8)]))
    return results
a=scan(80); b=scan(128)
delta=max(abs(x[key]/y[key]-1) for x,y in zip(a,b) for key in ('octave_static_max','octave_sound_min','octave_speed_at_static','octave_static_at_sound','g_static_max','g_sound_min','phase_ratio_static','static_ratio_sound'))
print(delta)
assert delta<1.e-11
assert all(row["octave_sound_min"]>100*row["octave_static_max"] for row in b)
for y in b:print({k:v for k,v in y.items() if k!='samples'})
print(b[3]['samples'])
out=dict(axis=b,threshold_relative_change=delta)
Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
