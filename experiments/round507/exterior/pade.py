from predict import *
def estimate(r,z,mode):
    x=(r/80.)**2
    if mode=='poly':return np.linalg.lstsq(np.vander(x,5,True),z,rcond=None)[0][0]
    if mode=='lin':return np.linalg.lstsq(np.stack([1/x**.5,np.ones_like(x),x,x*x,x**3],axis=1),z,rcond=None)[0][1]
    X=[np.ones_like(x),x,x*z]
    if mode in ['mono','mono2']:X+=[1/np.sqrt(x),np.sqrt(x)]
    if mode in ['pade2','mono2']:X+=[x*x]
    return np.linalg.lstsq(np.array(X).T,z,rcond=None)[0][0]
modes=['poly','pade','pade2','lin','mono','mono2']
if __name__=='__main__':
 for tags,side in [('aa',0),('ab',0),('ab',1)]:
    key=tags+'_220_0_pair_2_0.1_1100'
    me,inv,variants=samples(key,side)
    print(tags,side,modes)
    for mode,W in variants.items():
        z=wt@(inv*W)
        for lo,hi in [(36,92),(44,78),(56,90)]:
            g=(r>=lo)&(r<=hi)
            print(mode,lo,hi,' '.join('%.2f'%(1e6*(me-wt@(inv-1).ravel()-estimate(r[g],z[g],method))) for method in modes))
