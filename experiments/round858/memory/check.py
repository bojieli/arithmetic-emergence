from analyze import *
ref=load('*_1.0_0.125_4320_10000_145')
forecast=load('*_1.0_0.125_1100_10000_145')
print('frozen compared with first 1081 samples of long trajectories')
print(np.max(np.abs(data(ref)[:,:1081]-data(forecast)[:,:1081]),axis=1))
def compare(a,b,label):
 print(label, 'W M P M-W P-W RMS')
 print(np.sqrt(np.mean((series(a)[:,540:]-series(b)[:,540:series(a).shape[1]])**2,axis=1)))
compare(ref,load('*_1.0_0.125_4320_540_145'),'gate540')
a=load('*_2.0_0.125_4320_10000_145')
f=load('fold_*_2.0_0.125_8640_10000_145')
compare(a,f,'domain and fold')
for s in ['fold_*_2.0_0.125_4320_10000_400','fold_*_2.0_0.0625_8640_10000_145','fold_*_2.0_0.125_8640_540_145']:
 if all(Path(s.replace('*',i)+'.npz').exists() for i in tags):compare(a if '4320' in s else f,load(s),s)
for tag,z in zip(tags,f):
 u=z['Y'].reshape(-1,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
 v=z['A'].reshape(-1,25,5)@np.exp(4j*np.pi*np.arange(5)/5)/5
 d=np.sum((v.conj()*u).real,1)/z['power']
 print(tag,'range of center k2 norm',z['power'].min(),z['power'].max(),'max impulse ratio',z['impact'].max())
 for width in (81,201,361):
  def smooth(x,der=0):return savgol_filter(x,width,3,deriv=der)[720:-180]
  y=smooth(z['R'],1)
  X=smooth(d)
  p=np.polyfit(X,y,1)
  print('width',width,'corr coeff intercept rms fraction',np.corrcoef(X,y)[0,1],*p,rms(y-np.polyval(p,X))/np.std(y))
