exec(open('run.py').read().split('for n,step')[0])
for seed in [0,37,71,-37]:
 r=word(262144,seed)
 for n in [1500,6000,24000,96000,262144]:
  counts=np.bincount(r[:n],minlength=125)
  speed=np.sqrt(n/(counts@(1/T)))
  print(n,seed,'range of counts, coefficient speed limits, ppm range',np.ptp(counts),speed.min(),speed.max(),1e6*np.ptp(speed)/c)
