from launch import *
def run(w):
    name=f'v{w}_1_0.025'
    init(np.load(f's4f_{w}_4.npz'),1,200,name+'.bin')
    with open(name+'.txt','w') as f:subprocess.run(['./probe','1','.025','0',name+'.bin','400','12000'],stdout=f,check=True)
    print(name,flush=True)
with ThreadPoolExecutor(4) as p:list(p.map(run,[round(.38782+i*.00004,6) for i in range(9)]))
