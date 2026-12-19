from pathlib import Path
s=Path('test.py').read_text()
base=s[:s.index(' H,K,L=')]
body=s[s.index(' H,K,L='):s.index(' if check:')]
check=s[s.index(' if check:'):s.index(' errs=')]
base=base.replace(' def M(f):',''' q-=q.mean(2,keepdims=True)
 p-=p.mean(2,keepdims=True)
 mu=float(sys.argv[1])
 def mass(f):return mu**2*f.mean(2,keepdims=True)
 def M(f):''')
base=base.replace(',t*p)', '+t*mass(q),t*p)').replace(',t*dp)','+t*mass(dq),t*dp)')
body=body.replace('p*p+F','p*p+q*mass(q)+F')
check=check.replace('if check:', 'if it in (0,round(16/dt)):').replace("print('nested derivative rel error',abs(fd-bracket(g,K))/abs(kw))","print('# derivative',abs(fd-bracket(g,K))/K0)").replace('1e-7*abs(kw)','1e-6*K0')
loop="""
 dt=float(sys.argv[3])
 def force(q):return (1+q)*M(q+.5*q*q)+G(q)+mass(q)
 edge=((abs(x)>=.4*N*h)|(abs(w)>=.4*N*h))[:,:,0]
 def band(a):
    m=N//5
    freq=abs(fftfreq(m))
    z=fft(fft(a.reshape(m,5,m,5,5),axis=0),axis=2)
    return np.sum((abs(z)**2)*((freq[:,None]>.25)|(freq[None,:]>.25))[:,None,:,None,None])/m**2
 ticks={round(t/dt) for t in (0,2,4,8,16,32,64)}
 f=force(q)
 for it in range(max(ticks)+1):
    if it:
        p-=dt*.5*f
        q+=dt*p
        f=force(q)
        p-=dt*.5*f
    if it not in ticks:continue
"""
end="""
    power=q*q+p*p
    stats=[abs(bracket(g,K)+kw)/K0,abs(bracket(K,L)-j)/J0,abs(bracket(K,H)-px)/P0,abs(bracket(P,H))*R/E,E/E0-1,abs(q.mean(2)).max(),power[edge].sum()/power.sum(),(band(q)+band(p))/power.sum(),q.min(),E0]
    assert np.isfinite(stats).all()
    print(mu,seed,dt,it*dt,*stats,flush=True)
run(32,1,seed=int(sys.argv[2]))
"""
def indent(s):return ''.join('   '+line+'\n' for line in s.splitlines())
Path('simulate.py').write_text(base+loop+indent(body)+'    if not it:E0,K0,J0,P0=E,abs(kw),abs(j),abs(px)\n'+indent(check)+end)
