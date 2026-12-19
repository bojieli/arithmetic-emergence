import numpy as np
def band(x):
 w=np.hanning(len(x))[:,None]
 return np.fft.rfft(x*w,axis=0)/len(x)
def fields(records):
 z,p,n,o,i,m=records
 A=(p-n)/2;B=i-(p+n)/2
 return z,A,B,o,o-2*m
def calc(X):
 q=np.load('../../round563/compact/cal.npz')['raw']
 return fields(list(np.moveaxis(q,-1,0)))
if __name__=='__main__':
 z,A,B,U,V=calc(None)
 for name,Q,l in [('d',U,0),('di',V,0),('s',A,1),('si',B,1)]:
    a=np.abs(band(Q[:,:,l]))**2;b=np.abs(band(z[:,:,l]))**2
    f=2*np.pi*np.fft.rfftfreq(len(Q))
    idx=np.argsort(a.sum(1))[::-1][:12]
    print(name,'freq, amplitude, baseline')
    print(np.column_stack([f[idx],np.sqrt(a[idx].sum(1)),np.sqrt(b[idx].sum(1))]))
