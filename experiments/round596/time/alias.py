from predict import *
def robust(c,x):
    scores=c.search(x)
    ordered=[]
    for i in np.argsort(scores)[:5]:
        D,g,err=c.affine(c.context(x,i,0,1))
        ordered.append((err,i,D,g))
    ordered.sort()
    e,i,D,g=ordered[0]
    return D,*fit(c,c.context(x,i,2),D,g,True),400+i,g,ordered[1][0]/e
if __name__=='__main__':
    c=Fit()
    x=np.load('../compact/blind.npz')['raw']
    for i in range(5):print('alias',i,*robust(c,x[...,i]))
