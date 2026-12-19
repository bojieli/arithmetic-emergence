from loss import *
files=[np.load('basis_mixed_1_0.05_'+m+'.npz') for m in probes[1:]]
b=np.stack([f['coeff'] for f in files]);g=np.array([f['z'].real for f in files]);P=np.array([f['power'].sum() for f in files])
def predictions(seeds,amplitudes):
 x=np.stack([np.random.default_rng(int(j)).normal(size=250) for j in seeds])
 c=b[:,0]+np.asarray(amplitudes)[:,None]*(x@b[:,1:].T)
 a=abs(c)**2*P/(2*g*18.038)
 lo=np.zeros(len(x));hi=5e6+lo
 for _ in range(50):
  t=(lo+hi)/2
  loss=a*np.expm1(2*g*t[:,None])
  lo,hi=np.where(loss.sum(1)<.01,t,lo),np.where(loss.sum(1)<.01,hi,t)
 return np.c_[seeds,amplitudes,t,loss/.01]
def output(rows):
 for seed,amp,t,*fractions in rows:print(int(seed),amp,round(t),*np.round(fractions,5))
if __name__=='__main__':
 baseline=predictions(np.arange(646,650),[1e-5]*4)
 assert np.array_equal(np.round(baseline[:,2]),[1019930,994526,996993,932400])
 output(predictions(np.arange(650,656),[1e-6]*2+[3e-6]*2+[3e-5]*2))
 a=predictions(np.arange(656,10656),[1e-5]*10000)
 a=a[np.argsort(a[:,2])]
 np.savetxt('scan.txt',a,fmt='%.8g')
 print('fastest')
 output(a[:5]);print('slowest');output(a[-5:])
