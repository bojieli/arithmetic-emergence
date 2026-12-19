import math
E={'1.0':15.70234932,'1.2':18.07552950}
BOX='rhomax=800 zlo=-800 zhi=800'
def B(b,v,h,dt,box=BOX,tag=''):
    n='B_b%s_v%.1f_h%g_dt%g%s'%(b,v,h,dt,tag)
    a='prof=prof%s.bin boost=%g h=%g yosh=1 dt=%g %s T=400 tout=2'%(b,v,h,dt,box)
    return n,a
now={'1.0':[], '1.2':[]}
tail={'1.0':[], '1.2':[]}
for b in ['1.0','1.2']:
    for h in [1,0.5,0.25]:
        for v in [0.3,0.5]:
            now[b].append(B(b,v,h,0.05))
    for v in [0.3,0.5]:
        tail[b].append(B(b,v,0.125,0.03125))
    for v in [0.3,0.5]:
        tail[b].append(B(b,v,0.125,0.05))
# box-contamination control: repeat the pilot boost box at h=0.5 in the small box
now['1.0'].append(B('1.0',0.3,0.5,0.05,box='rhomax=400 zlo=-400 zhi=400',tag='_box400'))
now['1.2'].append(B('1.2',0.3,0.5,0.05,box='rhomax=400 zlo=-400 zhi=400',tag='_box400'))
# recover the speed points lost to the duplicate-name bug in jobs3_g1.txt
def pk(b,v):return E[b]*v/math.sqrt(1-v*v)
lost=[]
for b in ['1.0','1.2']:
    for v in [0.15]:
        lost.append(('P_phi_b%s_v%.2f_tau300_ell400_h1_dt0.05'%(b,v),
          'prof=prof%s.bin kick=phi pk=%.5f tau=300 ell=400 h=1 yosh=1 dt=0.05 rhomax=1700 zlo=-1700 zhi=1700 T=1600 tout=2'%(b,pk(b,v))))
for b,g in (('1.0','0'),('1.2','1')):
    open('jobs4_now%s.txt'%g,'w').write('\n'.join(n+' '+a for n,a in now[b])+'\n')
    open('jobs4_tail%s.txt'%g,'w').write('\n'.join(n+' '+a for n,a in tail[b]+[l for l in lost if '_b'+b in l[0]])+'\n')
    print('now%s'%g,len(now[b]),'tail%s'%g,len(tail[b])+1)
