from concurrent.futures import ThreadPoolExecutor
import subprocess,io,numpy as np
def run(args):
 a=np.genfromtxt(io.BytesIO(subprocess.check_output(['./radial',*map(str,args)])),delimiter=',',names=True)
 f=a['inner']/a['non'][0];g=a['inner']/a['non']
 out=[f.min(),g.min(),f[-1],a['core'][-1]/a['total'][0],np.max(abs(a['total']/a['total'][0]-1))]
 for mode in 'ab':
  v=a[mode+'r']-1j*a[mode+'i']
  w=-2*np.diff(np.unwrap(np.angle(v)))
  out.extend([min(abs(v/v[0])),w.min(),w.max(),w.mean(),w.std()])
 return ','.join(map(str,[*args,*out]))
header='h,div,T,W,A,mean,full,minlaunch,mincurrent,last,totalend,drift,amp0,lo0,hi0,w0,sd0,amp1,lo1,hi1,w1,sd1'
if __name__=='__main__':
 cases=[(1,4,768,w,a,b,1) for w in [12,16] for a in [.02,.04,.06,.08,.10,.12] for b in [0,1]]+[(1,4,768,w,.04,0,0) for w in [12,16]]
 print(header,flush=True)
 with ThreadPoolExecutor(5) as pool:
  for row in pool.map(run,cases):print(row,flush=True)
