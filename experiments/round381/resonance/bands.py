import numpy as np
J=np.array([1,4,6,9,11,14,16])
W=np.array([73920,13860,-9240,-2464,2016,264,-231])/78125
def calc(r,k):
    a=np.roll(np.eye(5),1,axis=1)
    mu,V=np.linalg.eigh((np.diag(4-2*np.cos(2*np.pi*r*np.arange(5)/5))-a-a.T)/8)
    mu+=(1-np.cos(k*J)@W)/4
    x=2-2*np.cos(5*k)
    return mu,x/25+x*x/300,V
def par(r,k=0,s=0):
    mi,g,u=calc(r,k); mo,h,v=calc(2*r,2*k)
    l=1+s
    overlap=(u[:,0]**2)@v
    c=.5*l*(2*mi[0]+mo)*overlap
    w=np.sqrt(l*l*mi[0]+g)
    z=np.sqrt(l*l*mo+h)
    return w,z,overlap,c
if __name__=='__main__':
 for r in [1,2]:
    for k in [0,.1,.15,.2,.25,.3]:
       w,z,m,c=par(r,k);print(r,k,w,z,z-2*w,abs(c))
