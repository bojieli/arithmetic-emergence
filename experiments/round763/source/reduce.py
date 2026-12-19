import sys,numpy as np
f=sys.stdin.buffer
count,T,w=np.frombuffer(f.read(12),dtype='i')
assert count==2 and T==int(sys.argv[2])
for i in range(T+1):
 a=np.frombuffer(f.read(count*125*w*8),float).reshape(2,125,w)
 assert np.isfinite(a).all()
 m=a.mean(1)
 print(i,*m[:,w//2],*a[:,:,w//2].std(1),np.max(abs(m[1])))
