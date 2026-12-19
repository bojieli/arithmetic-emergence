from launch import *
for w,file in [(.38798,'s4f_0.38798_4.npz'),(.3894,'../r466/dipfine_0.3894_4.npz')]:
    init(np.load(file),.25,200,'export488.bin')
    Q,P=np.fromfile('export488.bin')[2:].reshape(2,-1,5,5)
    np.savez_compressed(f'native_{w}_4.npz',r=np.arange(len(Q))*.25,X=1+Q,P=P,w=w)
