from ranging import *
c=Range()
x=np.load('../../round579/compact/blind.npz')['raw']
for i in range(5):
    for mode in ['primary','quadratic','linear']:
        print(i,mode,*c.fit(x[...,i],mode))
