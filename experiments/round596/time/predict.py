from compare import *
def predictions(c,x):
    scores=c.search(x); order=np.argsort(scores)
    i=order[0];ratio=scores[order[1]]/scores[i]
    for k,r in [('primary',1),('both',slice(None)),('inner',0)]:
        D,g,_=c.affine(c.context(x,i,0,r))
        yield k,(D,*fit(c,c.context(x,i,2),D,g,True),400+i,g,ratio)
        if k=='primary':
            for tag,j,rad,band,proj in [('second40',2,1,None,False),('hann40',1,1,(.68,.92),True),('unprojected',2,slice(None),None,False),('first',1,slice(None),None,True)]:
                yield tag,(D,*fit(c,c.context(x,i,j,rad,band),D,g,proj),400+i,g,ratio)
if __name__=='__main__':
    c=Fit()
    x=np.load('../compact/blind.npz')['raw']
    assert x.shape==(361,2,2,5)
    for i in range(5):
        for k,p in predictions(c,x[...,i]):print(k,i,*p)
