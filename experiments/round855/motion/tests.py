from score import *
def synthetic(v,g,w,biasA,biasC):
    # Synthetic trajectories with quadratic phase and position and known
    # nuisance oscillation orthogonal to constant/linear terms by construction.
    r=np.sqrt(1-(v/U)**2)
    y=t-120
    x=v*y+g*(v*v-U*U)*(1+biasA)*y*y/2
    phi=w*r*y+g*w*v*r*(1+biasC)*y*y
    f=np.cos(2*w*r*y)
    x=x+.02*f+.0001*y*np.sin(2*w*r*y)
    phi+=.01*f   # an even nuisance keeps the linear frequency exact
    return x,phi,phi,phi,np.ones((218,3))
for lo in windows:
    for v in [.4,.4577]:
        for a,c in [(0.,0.),(-.056,.037),(.03,-.071)]:
            traces=[synthetic(0.,0.,.407,0.,0.)]+[synthetic(v,g,.407,a,c)for g in [0,.0003,-.0003]]
            q=metrics(*(regress(z,lo)for z in traces))
            assert abs(q['rateErr'])<1e-12 and abs(q['accErr']-a)<1e-11 and abs(q['phaseErr']-c)<1e-11
            assert q['passed']==int(a==0 and c==0)
print('Signed coefficient normalization, curvature factor of two, residual signs, harmonic nuisance and both windows passed.')
# Propagate real synthetic quadratures through detector in a well-conditioned case.
v=.4577;w=.407;r=np.sqrt(1-(v/U)**2)
for lo in windows:
    def wave(speed,g):
        rr=np.sqrt(1-(speed/U)**2)
        y=t-120
        x=speed*y+.5*g*(speed*speed-U**2)*y*y
        phi=w*rr*y+w*speed*rr*g*y*y
        sig=np.outer(np.cos(phi),V[:,0])+np.outer(np.sin(phi),V[:,1])
        return regress(series(x,sig),lo)
    q=metrics(wave(0,0),wave(v,0),wave(v,.0003),wave(v,-.0003))
    print('window',lo,'zero bias chirp errors Hilbert rate, acceleration, phase; causal phase',q['rateErr'],q['accErr'],q['phaseErr'],q['cCausalErr'])
    assert abs(q['accErr'])<1e-10 and abs(q['cCausalErr'])<.02
