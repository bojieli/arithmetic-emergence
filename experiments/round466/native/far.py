from launch import *
raw=Path('direct.cpp').read_text().replace('int cut=lround(200/h)','int cut=lround(500/h)')
Path('far.cpp').write_text(raw)
subprocess.run('g++ -O3 -march=native -ffast-math far.cpp -o far',shell=True,check=True)
def run(job):
    w,x=job
    dt=.025 if x=='half' else .05
    name='d_fine_'+str(w)+'_4_1_0.05_200_15000'
    y=np.loadtxt(subprocess.check_output(['./far' if x=='far' else './direct','1',str(dt),'0',name+'.bin','800' if x=='far' else '400','15000']).splitlines(),skiprows=1)
    np.savez_compressed(f'{x}_{w}.npz',y=y)
    print(w,x,np.ptp(y[:,-1]),y[-1,6],flush=True)
with ThreadPoolExecutor(5) as p:list(p.map(run,[(w,x) for x in ['far','half'] for w in [.407,.414,.394591845,.4089,.412]]))
