import numpy as np
periods=np.array([732,1778])
quiet=[0,366,889,1255]
def weight(times,p=periods):
 return np.abs(np.mean(np.exp(2j*np.pi*np.array(times)[:,None]/p),axis=0))
if __name__=='__main__':
 for length in [320,280,240,210,180]:
    x,y=np.triu_indices(1255-3*length+1);x+=length;y+=2*length
    zz=np.array([1+np.exp(2j*np.pi*1255/p)+np.exp(2j*np.pi*x/p)+np.exp(2j*np.pi*y/p) for p in periods])
    k=np.argmax(np.min(abs(zz),axis=0));print(length,x[k],y[k],abs(zz[:,k])*.25)
control=[0,615,935,1255]
periods4=np.array([732.,1778.,183.67,290.90])
if __name__=='__main__':
 for times in [quiet,control]:print(times,weight(times,periods4))
