import numpy as np
out=np.zeros((9,2,125),int)
for line in open('../../round819/relax/paths.txt').readlines()[1:]:
 f=line.split()
 if f[0]=='125' and int(f[1])<9 and f[2:5]==['6','0','1'] and f[5] in ['0','100']:
  out[int(f[1]),int(f[5])//100]=np.frombuffer(bytes.fromhex(f[-1]),'u1')
assert np.array_equal(out[:3],np.load('../../round821/relaxed/paths.npz')['paths'])
np.savez('paths.npz',paths=out)
