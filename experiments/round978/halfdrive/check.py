from score import *
for k in [0,1]:
 a=ages('978/halfdrive',k)
 b=np.load('expected.npy')
 assert b.shape==a.shape==(2,3,2)
 r=lambda x:np.mean(x*x,axis=(0,1))**.5
 print('site',k,'observed',a,'residual',a-b,'zero RMS',r(a),'model RMS',r(a-b),'corrected pass',r(a-b)[1]<10)
