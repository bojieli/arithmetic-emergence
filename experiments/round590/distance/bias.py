from ranging import *
bias=np.loadtxt('sensitivity.txt')
d1,d2=[np.median(bias[bias[:,0]==D,1]) for D in (260,290)]
def debias(d):
    return 260+(d-260-d1)*30/(30+d2-d1)
def correct(c,x,d):
    z=c.Q.T@(1e6*np.diff(x,axis=0).ravel())
    A=c.mat(d)
    q=least_squares(lambda p:A@c.feat(p)-z,np.zeros(4)).x
    u,v=complex(*q[:2]),complex(*q[2:])
    coef=c.weights(d)@c.rate
    y=coef@c.feat(q)[:5]
    return d,u-v,u+v,y-coef[0],y
if __name__=='__main__':
    x=np.load('../../round579/compact/blind.npz')['raw']
    c=Range()
    anchors=folders.copy();anchors[270]='.'
    w=Range(anchors)
    for i in range(5):
        t=x[...,i]
        d=c.fit(t)[0]
        print(i,'debias',*correct(c,t,debias(d)))
        print(i,'four',*w.fit(t)[:5])
