from run import *
jobs=[(tag,h,dt,50) for tag in ['A','B','sel','rnd'] for h,dt in [(1,.03125),(.5,.03125)] if h==1 or tag in 'AB']
with ThreadPoolExecutor(3) as p:
 for job,d in zip(jobs,p.map(calc,jobs)):
   np.savez_compressed('_'.join(map(str,job))+'.npz',d=d)
