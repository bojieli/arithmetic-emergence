from runner import *
s=np.load('alt.npz')
case=s['scenarios'][24:25]
a=execute('./pilot',s['media'][0,7:8],case)[0,0]
r=np.load('alt/0_main.npy')[7,24]
print('ID55 CPU versus GPU',abs(a-r).max())
assert abs(a-r).max()<1e-8
