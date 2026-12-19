# generate job lists. usage: python3 jobs.py  -> jobs_g0.txt jobs_g1.txt
import math
E={'1.0':15.70234932,'1.2':18.07552950}
base='yosh=1 dt=0.1 rhomax=400 zlo=-400 zhi=400 T=400 tout=1'
def pk(b,v):return E[b]*v/math.sqrt(1-v*v)
jobs={'1.0':[],'1.2':[]}
for b in ['1.0','1.2']:
    J=jobs[b]
    # E0 reference: exact boosted solution, rest solution on the same grid
    for v in [0.3,0.5]:
        J.append(('boost_b%s_v%.1f_h0.5'%(b,v),'prof=prof%s.bin h=0.5 boost=%g %s'%(b,v,base)))
    J.append(('rest_b%s_h0.5'%b,'prof=prof%s.bin h=0.5 %s'%(b,base)))
    # E1 main: gauge-potential kick, speed scan
    for v in [0.1,0.2,0.3,0.4,0.5]:
        J.append(('phi_b%s_v%.1f_tau100_ell200_h0.5'%(b,v),'prof=prof%s.bin h=0.5 kick=phi pk=%.5f tau=100 ell=200 %s'%(b,pk(b,v),base)))
    # E2 adiabaticity / form factor
    for v in [0.3,0.5]:
        for tau in [50,200]:
            J.append(('phi_b%s_v%.1f_tau%d_ell200_h0.5'%(b,v,tau),'prof=prof%s.bin h=0.5 kick=phi pk=%.5f tau=%d ell=200 %s'%(b,pk(b,v),tau,base)))
        for ell in [100,400]:
            J.append(('phi_b%s_v%.1f_tau100_ell%d_h0.5'%(b,v,ell),'prof=prof%s.bin h=0.5 kick=phi pk=%.5f tau=100 ell=%d %s'%(b,pk(b,v),ell,base)))
    # E3 resolution
    for v in [0.3,0.5]:
        for h in [1,0.25]:
            J.append(('phi_b%s_v%.1f_tau100_ell200_h%g'%(b,v,h),'prof=prof%s.bin h=%g kick=phi pk=%.5f tau=100 ell=200 %s'%(b,h,pk(b,v),base)))
        J.append(('phi_b%s_v%.1f_tau100_ell200_h0.5_dt0.05'%(b,v),'prof=prof%s.bin h=0.5 kick=phi pk=%.5f tau=100 ell=200 %s dt=0.05'%(b,pk(b,v),base)))
for b in jobs:
    g=0 if b=='1.0' else 1
    open('jobs_b%s.txt'%b,'w').write('\n'.join(n+' '+a for n,a in jobs[b])+'\n')
    print(b,len(jobs[b]))
