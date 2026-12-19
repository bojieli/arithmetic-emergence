import numpy as np,sys
def symbol(k):
 v=4*np.sin(2.5*k)**2
 return sum(a*(1-np.cos(j*k)) for a,j in zip([73920,13860,-9240,-2464,2016,264,-231],[1,4,6,9,11,14,16]))/312500+v/25+v*v/300
def evaluate(n,J):
 k=2*np.pi*np.arange(n)/n
 l=symbol(k)
 # Each transverse (x,y) momentum has the same shear vertices for every internal longitudinal momentum.
 # Perform the circular convolution by FFT, batching strips to keep memory bounded.
 vals=np.zeros((len(J),6))
 for i in range(0,n,8):
    den=l[i:i+8,None,None]+l[None,:,None]+l[None,None,:]
    if i==0:den[0,0,0]=np.inf
    a=np.fft.rfft(1/den,axis=2)
    b=np.fft.irfft(a*a,n=n,axis=2)[:,:,J]
    vertices=[np.ones_like(b[:,:,0])]
    for d in [1,5]:
        x=np.sin(k[i:i+8,None]*d)/d;y=np.sin(k[None,:]*d)/d
        vertices.extend([(x*x-y*y)**2,(2*x*y)**2])
    vertices.append((np.sin(k[i:i+8,None])**2-np.sin(k[None,:])**2))
    vals+=2*np.stack([np.sum(b*z[:,:,None],axis=(0,1)) for z in vertices],axis=1)/n**3
 assert abs(vals[:,-1]).max()<1e-11
 return np.c_[k[J],1/l[J],vals[:,:5]]
if __name__=='__main__':
 n=int(sys.argv[1])
 for j,z in zip([2,4,8,16,32,64],evaluate(n,[2,4,8,16,32,64])):
    print(n,j,*z,flush=True)
