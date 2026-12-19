from pathlib import Path
import sys
sys.path.insert(0,'../../round594/static')
src=Path('../../round594/static/discrete.py').read_text().replace("replace(1)","replace(0)").replace("Path('resonance.py')","Path('../../round594/static/resonance.py')").replace("data=np.load('alt_mixed_1000_4.npz')","data=np.load(sorted(glob.glob('../../round494/moving/rawm0.394*.npz'))[pure])")
src=src.replace("dt,h=job","global pure\n pure,dt,h=job").replace(" print('result',dt"," print('result',pure,dt").replace("for side in [1,-1]:","for side in ([.78554] if pure else [.787585,.788656]):").replace("side*.00010+1j*.00905",".000005+1j*side").replace("z0*1.0001","z0+.000001")
src=src.replace("s=s.split(' z0=')[0]","s=s.split(' z0=')[0].replace('u[:,1:3]=-1.5*X[:,1:3]-r[:,None,None]*np.gradient(X[:,1:3],h,axis=0)','u[:,1:3]=X[:,1:3];u[:,2]*=-1')")
src=src.split('if __name__==')[0]
exec(src)
if __name__=='__main__':
 from concurrent.futures import ProcessPoolExecutor
 with ProcessPoolExecutor(2) as pool:list(pool.map(run,[(f,dt,1.) for dt in [.1,.05,.001] for f in [0,1]]))
