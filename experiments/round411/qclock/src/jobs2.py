# production job lists (h=1, long relaxation)
import math,sys
E={'1.0':15.70234932,'1.2':18.07552950,'0.7':11.43098259,'0.8':12.92512741,'0.9':14.35438994,'1.1':16.94932563,'1.3':19.07017110,'1.4':19.94707403,'1.5':20.75692707}
def pk(b,v):return E[b]*v/math.sqrt(1-v*v)
dom='rhomax=1700 zlo=-1700 zhi=1700'
def base(T=1600,dt=0.05,h=1):return 'h=%g yosh=1 dt=%g %s T=%g tout=2'%(h,dt,dom,T)
def phi(b,v,tau,ell,dt=0.05,T=1600,h=1,tag=''):
    return ('P_phi_b%s_v%.1f_tau%d_ell%d_h%g_dt%g%s'%(b,v,tau,ell,h,dt,tag),'prof=prof%s.bin kick=phi pk=%.5f tau=%d ell=%d %s'%(b,pk(b,v),tau,ell,base(T,dt,h)))
def scal(b,v,tau,ell,dt=0.05,T=1600):
    return ('P_scal_b%s_v%.1f_tau%d_ell%d_dt%g'%(b,v,tau,ell,dt),'prof=prof%s.bin kick=scal pk=%.5f tau=%d ell=%d %s'%(b,pk(b,v),tau,ell,base(T,dt)))
def boost(b,v,dt=0.05,T=1000):
    return ('P_boost_b%s_v%.1f_dt%g'%(b,v,dt),'prof=prof%s.bin boost=%g %s'%(b,v,base(T,dt)))
def rest(b,dt=0.05,T=1600):
    return ('P_rest_b%s_dt%g'%(b,dt),'prof=prof%s.bin %s'%(b,base(T,dt)))
L={}
for b in ['1.0','1.2']:
    J=[rest(b),boost(b,0.3),boost(b,0.5)]
    for v in [0.3,0.5]:J.append(phi(b,v,300,400))
    J+= [phi(b,v,300,400) for v in [0.1,0.2,0.4]]
    J+= [phi(b,v,100,200) for v in [0.3,0.5]]
    J+= [phi(b,0.3,100,200,dt=0.025),phi(b,0.5,300,400,dt=0.025)]
    J+= [scal(b,0.1,300,200),scal(b,0.2,300,200)]
    J+= [phi(b,0.3,600,400,T=2200),phi(b,0.5,600,400,T=2200)]
    L[b]=J
for b,J in L.items():
    open('jobs2_b%s.txt'%b,'w').write('\n'.join(n+' '+a for n,a in J)+'\n');print(b,len(J))
