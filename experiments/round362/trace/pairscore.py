import numpy as np
data=np.load('scan.npy')
rows=open('pairs.txt').readlines()
assert len(rows)==24
for line in sorted(rows):
 l,n,e,f,*q=line.split();q=np.array(q,float).reshape(2,5)
 ref=data[int(f[1:],5),0,2:4]
 s=max(abs(q[h,z]+q[h,(2-2*h-z)%5])/2 for h in range(2) for z in range(5))
 print(l,n,e,f,s,abs(q-ref).max())
 assert (s<3.75e-6)==(f=='01234')
