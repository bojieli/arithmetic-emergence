import numpy as np,glob
for f in glob.glob('mixed*.txt'):
 _,eps,h,dt=f[:-4].split('_')
 folder='round630/native' if h=='.5' else 'round626/noise' if eps=='0' else 'round623/native'
 target='../../'+folder+'/mixed_'+eps+'_'+dt+'.txt'
 a=np.loadtxt(f)
 try:b=np.loadtxt(target)
 except FileNotFoundError:
  print(f,len(a),'no corresponding reference');continue
 print(f,len(a),np.max(abs(a-b[:len(a)])))
 assert np.array_equal(a,b[:len(a)])
