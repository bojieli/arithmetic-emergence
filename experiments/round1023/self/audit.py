import model as m,numpy as np
# Third order is the only term omitted from the cubic graph source on the fixed linear corrector.
src=open('model.py').read().split('if __name__')[0]
src=src.replace('def kernel(', 'def checkkernel(').replace('G=np.gradient','if rotate:F=np.roll(F.reshape(len(rr),25,5),1,axis=2).reshape(len(rr),125)\n        G=np.gradient')
src=src.replace('one=G*','if cubic:\n            P3=np.hstack([.25*G**3]+[-.0625*G*G[:,p]**2 for p in ids.T])\n            out3+=P3/13\n        one=G*').replace('out=0;base=0','out=0;base=0;out3=0')
src=src.replace('return rr,P,K','if cubic:\n        p3=inv(out3.reshape(len(rr),5,125)/w[:,None,None]**3)*(-.5/c**2/125)\n        return rr,p3,K\n    return rr,P,K')
src=src.replace('def evaluate(', 'def check(').replace('p[:,0]*=z[:,None];p[:,1:]*=z[:,None,None]**2','if cubic:p*=z[:,None,None]**3\n    else:p[:,0]*=z[:,None];p[:,1:]*=z[:,None,None]**2')
src=src.replace('one=ip(D,p[:,0])','if cubic:\n                b.append(np.array([ip(D**3,p[:,0])+sum(ip(D*D[:,q]**2,p[:,k+1]) for k,q in enumerate(ids.T))])*h)\n                continue\n            one=ip(D,p[:,0])')
exec(src)
for rotate,cubic in [(True,False),(False,True)]:
    args=checkkernel('pure')
    for n in [969,990]:
        print('rotate',rotate,'cubic',cubic,n,check(n,args))
