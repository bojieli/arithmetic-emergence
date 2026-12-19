from local import *
def pulse(y):
   # FFT-independent counting by local peak intervals
   i=np.nonzero((y[1:-1]>y[:-2])&(y[1:-1]>y[2:]))[0]+1
   delta=.5*(y[i-1]-y[i+1])/(y[i-1]-2*y[i]+y[i+1])
   q=i+delta
   return np.polyfit(np.arange(len(q)),q,1)[0]
def analytic(y):
   # Estimate carrier with a windowed sinusoid fit
   t=np.arange(len(y));w=np.hanning(len(y))
   def objective(q):
      return -abs(np.exp(1j*q*t)@(w*y))
   return minimize_scalar(objective,bounds=(.383,.402),method='bounded',options=dict(xatol=1e-11)).x
def estimate(y):
   k=analytic(y)
   scale=k/.394591845
   return 2*.9085925719296531/(1-scale)
if __name__=='__main__':
    p,x=known()
    for t in [0,60,120]:
        print(t)
        for i,case in enumerate(p):
            y=x[t:t+361,1,i]
            print(i,round(case['distance'],5),round(analytic(y),8),round(estimate(y)-case['distance'],5),round(pulse(y),5))
