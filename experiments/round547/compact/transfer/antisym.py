from forecast import *
rms=lambda x:np.sqrt(np.mean(abs(x)**2))
for key in ('x','v'):
 def read(label):
    return np.array([np.load(f'data/b_260_{j}_{label}_2_0.05_1100.npz')[key] for j in J])
 # First-order residual is antisymmetric. General quadratic term scales as R²−L².
 first1=np.load('one.npz')[key];first2=np.load('unequal.npz')[key]
 p=read('one')-first1;q=read('unequal')-first2
 print(key,'second-order RMS one and unequal',rms(p),rms(q),'expected ratio −.75, measured',np.sum(q*p)/np.sum(p*p),'shift SD / RMS one',rms(p-p.mean(0))/rms(p))
 print('second-order unequal relative error',rms(q+.75*p)/rms(read('unequal')),'wrt deviation',rms(q+.75*p)/rms(q))
