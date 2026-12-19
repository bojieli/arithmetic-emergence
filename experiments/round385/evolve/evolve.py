from pathlib import Path
import sys
src=Path('test.py').read_text()
body=src[src.index(' H,K,L='):src.index(' if check:')]
exec(src[:src.index(' H,K,L=')]+'''
 dt=float(sys.argv[3])
 ticks={round(t/dt) for t in [0,2,4,8,16,R,2*R]}
 edge=(abs(x)>=.4*N*h)|(abs(w)>=.4*N*h)
 def force(q):return (1+q)*act(q+.5*q*q)+(0 if ctrl else G(q))
 f=force(q)
 for it in range(max(ticks)+1):
    if it:
        p-=dt*.5*f
        q+=dt*p
        f=force(q)
        p-=dt*.5*f
    if it not in ticks:continue
'''+''.join('   '+line+'\n' for line in body.splitlines())+'''
    if not it:E0,K0,J0,P0=E,abs(kw),abs(j),abs(px)
    power=q*q+p*p
    stats=[abs(bracket(g,K)+kw)/K0,abs(bracket(K,L)-j)/J0,abs(bracket(K,H)-px)/P0,abs(bracket(P,H))*R/E, E/E0-1,np.max(abs(q)),power[edge[:,:,0]].sum()/power.sum()]
    assert np.isfinite(stats).all()
    print(R,int(ctrl),dt,box,it*dt,*('% .8g'%a for a in stats),flush=True)
''')
run(int(sys.argv[1]),1,bool(int(sys.argv[2])),int(sys.argv[4]))
