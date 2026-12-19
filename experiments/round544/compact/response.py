from empirical import *
import csv,numpy as np
def block(path,key,col):
 return np.array([float(r[col]) for r in csv.DictReader(open(path/'timing.csv')) if r['name']==key]).reshape(5,3)
def all_amplitudes(col):
 return np.array([block(path,key,col) for path,key in [(Path('.'),'minus'),(root,'cut'),(Path('.'),'half'),(root,'mirror')]])
if __name__=='__main__':
 for col in ('calibrated','measured','incoming'):
    ym,y0,yh,yp=all_amplitudes(col)
    slope=.5*(yp-ym);quad=.5*(yp+ym)-y0
    err=yh-(y0+.5*slope+.25*quad)
    print(col,'R80/88/96')
    for name,x in [('constant',y0),('linear',slope),('quadratic',quad),('error .5',err)]:
        print(name,'mean',x.mean(0),'sd',x.std(0),'j88',x[:,1])
        print('DFT',np.fft.fft(x[:,1])/5)
