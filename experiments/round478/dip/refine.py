from launch import *
def run(job):
    w,h,dt,code=job
    name=f'b{w}_{h}_{dt}_{code.split("/")[-1]}'
    init(np.load(f'{code}_{w}_4.npz'),h,200,name+'.bin')
    with open(name+'.txt','w') as f:subprocess.run(['./probe',str(h),str(dt),'0',name+'.bin','400','12000'],stdout=f,check=True)
    print(name,flush=True)
jobs=[(.3894,.5,.025,'../r466/dipfine'),(.3894,1,.0125,'../r466/dipfine')]
jobs+=[(.38798,.5,.0125,'s4f'),(.38794,.5,.0125,'s4f'),(.38802,.5,.0125,'s4f')]
with ThreadPoolExecutor(5) as p:list(p.map(run,jobs))
