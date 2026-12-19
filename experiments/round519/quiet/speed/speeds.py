from run import *
gpu=int(sys.argv[1])
assert gpu in (2,3)
for v in [.032,.008]:
 for w in ([.394591845,.38798] if gpu==2 else [.407,.3894]):
    start=time.time()
    assert Path(f'rest_{w}_0_0_1_0.05_905_1350.npz').exists()
    run([0],525,w,180,v,1,.05,905,1350,style='speed')
    print(w,v,time.time()-start,flush=True)
