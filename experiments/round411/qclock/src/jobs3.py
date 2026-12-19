import math
from jobs2 import E,pk,phi,scal,boost,rest,base
# GPU0 chain: family scan (other clocks) ; GPU1 chain: speed scan + long-tau + dt
G0=[]
for b in ['0.7','0.8','0.9','1.1','1.3','1.4','1.5']:
    for v in [0.3,0.5]:
        G0.append(phi(b,v,300,400))
G0+= [boost(b,0.5) for b in ['0.7','1.5']]
G1=[]
for b in ['1.0','1.2']:
    for v in [0.05,0.15,0.25,0.35,0.45,0.6]:
        G1.append(phi(b,v,300,400))
    G1.append(phi(b,0.3,1000,400,T=3000))
    G1.append(phi(b,0.3,300,400,dt=0.025))
    G1.append(phi(b,0.3,300,400,h=0.5))
    G1.append(scal(b,0.15,600,200,T=2200))
# 3D checks (ax3): name args
D3=[('D3_b1.0_v0.3_z','prof=prof1.0.bin h=1 dt=0.05 L=300 T=300 tout=2 kick=phi pk=%.5f tau=100 ell=200 nx=0 ny=0 nz=1'%pk('1.0',0.3)),
    ('D3_b1.0_v0.3_diag','prof=prof1.0.bin h=1 dt=0.05 L=300 T=300 tout=2 kick=phi pk=%.5f tau=100 ell=200 nx=1 ny=1 nz=1'%pk('1.0',0.3)),
    ('D3_b1.2_v0.3_z','prof=prof1.2.bin h=1 dt=0.05 L=300 T=300 tout=2 kick=phi pk=%.5f tau=100 ell=200 nx=0 ny=0 nz=1'%pk('1.2',0.3)),
    ('D3_b1.0_v0.5_diag','prof=prof1.0.bin h=1 dt=0.05 L=300 T=300 tout=2 kick=phi pk=%.5f tau=100 ell=200 nx=1 ny=2 nz=2'%pk('1.0',0.5))]
# axisym twins of the 3D runs (same box not needed: causal for T<=300); same params
AX=[('A_b1.0_v0.3_tau100_h1_dt0.05','prof=prof1.0.bin h=1 dt=0.05 rhomax=400 zlo=-400 zhi=400 T=300 tout=2 yosh=1 kick=phi pk=%.5f tau=100 ell=200'%pk('1.0',0.3)),
    ('A_b1.2_v0.3_tau100_h1_dt0.05','prof=prof1.2.bin h=1 dt=0.05 rhomax=400 zlo=-400 zhi=400 T=300 tout=2 yosh=1 kick=phi pk=%.5f tau=100 ell=200'%pk('1.2',0.3)),
    ('A_b1.0_v0.5_tau100_h1_dt0.05','prof=prof1.0.bin h=1 dt=0.05 rhomax=400 zlo=-400 zhi=400 T=300 tout=2 yosh=1 kick=phi pk=%.5f tau=100 ell=200'%pk('1.0',0.5))]
open('jobs3_g0.txt','w').write('\n'.join(n+' '+a for n,a in AX+G0)+'\n')
open('jobs3_g1.txt','w').write('\n'.join(n+' '+a for n,a in G1)+'\n')
open('jobs3_d3.txt','w').write('\n'.join(n+' '+a for n,a in D3)+'\n')
print(len(G0)+len(AX),len(G1),len(D3))
