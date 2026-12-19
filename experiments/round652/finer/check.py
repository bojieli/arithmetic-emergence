import numpy as np
for i in range(650,656):
 f=f'all_{i}.bin'
 read=lambda f:np.fromfile(f,offset=625*4+5*8).reshape(2,125,-1)
 assert np.array_equal(read(f)[:,:,::2],read('../../round647/forecast/'+f))
