from forecast import prediction,slopes,np,CubicSpline
from pathlib import Path
def age(j,q,i):
 key='mw' if q=='m' else 'ww'
 p=Path(str(j) if j else '../../round791/uniform/uniform')
 a=np.loadtxt(str(p)+f'_{key}200_.04_720_2.txt').reshape(721,2,3,10)[:,0,i]
 b=np.loadtxt(f'../../round860/memory/isolated_{q}200_.04_1080_2.txt').reshape(1081,2,3,10)[:,0,i]
 assert abs(a[0,3:7]-b[0,3:7]).max()<1e-10
 y=CubicSpline(b[:,6],np.arange(1081),extrapolate=False)(a[:,6])
 assert np.isfinite(y).all()
 return y
def main():
 Y=prediction()
 f=np.array([slopes(y) for y in Y[:,1]])
 for i in [1,0,2]:
  x=np.array([slopes((age(j,'m',i)-age(j,'l',i))*1e6) for j in range(5)])
  a=(x[1:]-x[0])[:,:3].ravel()
  b=(f[1:]-f[0])[:,:3].ravel()
  rms=np.mean((a-b)**2)**.5
  c=np.corrcoef(a,b)[0,1]
  print('R',[28,36,42][i],x,'RMS correlation pass',rms,c,rms<1 and c>.8,'phase mean minus scalar',x.mean(0)-slopes(Y[0,0]))
if __name__=='__main__':main()
