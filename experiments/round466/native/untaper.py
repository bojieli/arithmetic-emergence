from launch import *
for w in [.407,.4089,.414]:
    init(np.load(f'fine_{w}_4.npz'),1,410,'late.bin')
    y=np.loadtxt(subprocess.check_output(['./far','1','.05','0','late.bin','800','15000']).splitlines(),skiprows=1)
    np.savez_compressed(f'late_{w}.npz',y=y)
    print(w,np.ptp(y[:,-1]),y[-1,6],flush=True)
