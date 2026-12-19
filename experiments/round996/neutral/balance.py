from analyze import *
def check(r):
    tag,d,o={969:("walk",25,32500),990:("offset",25,65000),985:("finewalk",50,65000),998:("arithreturn",25,65000)}[r]
    q=np.load(f'../../round{r}/{tag}/walk.npz')
    M=(4*np.eye(125)-sum(np.eye(125)[a] for a in q['ids'][:,1:].T))/8
    km,kp=q['T'][q['v'][o-1:o+1]]
    T=960 if r==998 else 720
    if not all(Path(str(r)+sign+'.dat').exists() and Path(str(r)+sign+'.dat').stat().st_size==13*125*8*(T+1) for sign in ['plus','minus']):return
    def read(sign):
        x=np.fromfile(str(r)+sign+'.dat').reshape(-1,13,125)
        m=x[:,5]
        f=((1+m)*(((2+m)*m)@M)).mean(1)*.5
        g=(kp*(x[:,-1]-m)+km*(x[:,-2]-m)).mean(1)*d*d
        return m.mean(1),g,f
    plus,minus=[np.array(read(a)) for a in ['plus','minus']]
    for k,i in [('even',1),('odd',-1)]:
        m,g,f=(plus+i*minus)/2
        print(r,k,'avg source/flux, RMS source and mean acceleration x 1e12',*np.round(np.array([f.mean(),g.mean(),np.mean(f*f)**.5,np.mean((g-f)**2)**.5])*1e12,3))
        a=np.arange(T+1)
        for t0,t1 in [(0,T),(200,415),(480,680)]:
            w=np.clip((a-t0)/(t1-t0),0,1)
            w=(w*(1-w))**3
            w/=w.sum()
            print('weak 1e12',t0,t1,*np.round(np.array([w[1:-1]@np.diff(m,n=2),w@g,w@f,w@(g-f),w@(g-f)-w[1:-1]@np.diff(m,n=2)])*1e12,3))
if __name__=='__main__':
    for r in [969,990,985,998]:check(r)
