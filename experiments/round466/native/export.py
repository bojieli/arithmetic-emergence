from launch import *
for w in [.394591845,.407,.4089,.412,.414]:
    for N in [1,4]:
        x=np.load(f'fine_{w}_{N}.npz')
        init(x,.25,200,'export.bin')
        Q,P=np.fromfile('export.bin')[2:].reshape(2,-1,5,5)
        np.savez_compressed(f'native_{w}_{N}.npz',r=np.arange(len(Q))*.25,X=1+Q,P=P,w=w)
