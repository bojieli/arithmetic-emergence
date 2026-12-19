import numpy as np,sys
x=np.frombuffer(sys.stdin.buffer.read(),'d').reshape(961,13,125)
np.save('m'+sys.argv[1]+'.npy',x.mean(2))
