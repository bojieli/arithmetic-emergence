import glob,numpy as np
for f in ('mixed','pure','weak'):
 w0=float(np.load('../../round494/moving/'+f+'.npz')['w']);we=float(np.load(f+'.npz')['w'])
 for name in sorted(glob.glob(f+'_native_*.npz')):
  d=np.load(name)
  for mode in ('native','orig','mapped','equil'):
   if not glob.glob(name.replace('native',mode)):continue
   y=np.load(name.replace('native',mode))
   for l,h in ([(200,950),(400,950)] if len(d['amp'])<2000 else [(1000,3000),(3000,6400)]):
    t=np.arange(l,h+1)
    slope=lambda x:abs(np.polyfit(t,x['phase'][t],1)[0])
    print(name.replace('native',mode),l,h,'shift %.6f bias %.6f logstd %.8g min %.7g'%(1e6*(slope(y)/slope(d)-1),1e6*(slope(y)/slope(d)*w0/we-1),np.std(np.log(y['amp'][t])),np.min(y['amp'][:h+1])/y['amp'][0]))
