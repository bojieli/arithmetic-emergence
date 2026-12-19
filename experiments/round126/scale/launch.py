from run import *
s=json.loads((root/'results.json').read_text())
out=[]
for c in s['coeff']:
    if c['eps'] not in (1,.125):continue
    for R in (9.5,24):
        a=.1
        M=c['zeta']*(a/c['eps'])**2*pi**1.5*R**3
        N=M/(4*pi*c['amp']**2*c['R']**3)
        optimum=6*sqrt(pi/2)*c['R']/N
        ratio=R*2/optimum
        direct=c['alpha']**2*M*R*sqrt(2/pi)/(12*pi*c['D']*c['stiff'])
        assert abs(direct/ratio-1)<1e-12
        row=dict(harmonic=c['m'],eps=c['eps'],peak=a,width=R,M=M,N=N,optimal_R=optimum,ratio=ratio,
              width_for_balance=R/ratio**.25,micro_peak_for_balance=a/sqrt(ratio))
        out.append(row);print(row)
(root/'launch.json').write_text(json.dumps(out,indent=2)+'\n')
