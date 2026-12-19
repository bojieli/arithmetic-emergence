import numpy as np,sys
m,k,job,h=sys.argv[1:]
n=round(320/float(h))
f=sys.stdout.buffer
f.write(open(f'{m}_{k}.bin','rb').read())
for a in np.fromfile(k+'_'+job+'.bin').reshape(2,4000,5,5,5):
 assert not np.diff(a,axis=2).any()
 b=np.fft.rfft(a[:,:,0,:],axis=0)
 b[-1]*=.5
 y=np.fft.irfft(b,n=n,axis=0)*(n/4000)
 assert abs(y[::n//4000]-a[:,:,0,:]).max()<1e-13
 f.write(np.repeat(y[:,:,None,:],5,axis=2).tobytes())
