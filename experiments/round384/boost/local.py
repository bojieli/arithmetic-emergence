from pathlib import Path
src=Path('test.py').read_text().split("if __name__")[0]
src=src.replace('check=False','check=False,loop=True').replace('np.roll(t,i,2)+np.roll(t,-i,2)','np.roll(t,i if loop else 0,2)+np.roll(t,-i if loop else 0,2)')
src=src[:src.index(' if check:')]+'''
 def bracketgrad(t,a,s,b):return tuple(x-y for x,y in zip(hess(t,b),hess(s,a)))
 def err(x,y):
    def norm(z):return np.sqrt(dot(z,z))
    return np.array([norm(x[i]-y[i])/norm(y[i]) for i in (0,1)])
 def nestedgrad(eps):
    def jgrad(delta):
        nonlocal q,p
        oldq,oldp=q,p
        q,p=q+delta*K[1],p-delta*K[0]
        val=bracketgrad(x,grad(x,q,p),w,grad(w,q,p))
        q,p=oldq,oldp
        return val
    hi,lo=jgrad(eps),jgrad(-eps);u=hess(x,g)
    assert hi[0].shape==q.shape and lo[0].shape==q.shape
    return tuple((hi[i]-lo[i])/(2*eps)-u[i] for i in (0,1))
 nested=nestedgrad(1e-6)
 if check:
    print('step check',err(nestedgrad(2e-6),nested))
 e1=err(bracketgrad(x,K,1,H),P);e2=err(g,J);e3=err(nested,(-L[0],-L[1]))
 print('ctrl loop R h',int(ctrl),int(loop),R,h,'q,p',e1,e2,e3,flush=True)
'''
exec(src)
for ctrl,loop in [(False,True),(True,True),(False,False)]:
 for R,h in [(8,1),(16,1),(32,1),(8,.25)]:
    run(R,h,ctrl=ctrl,loop=loop,check=R==8 and h==1)
