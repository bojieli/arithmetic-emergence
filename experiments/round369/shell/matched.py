from panel import run
from score import get
import numpy as np
for i,f in [(25,87.82856),(100,89.04166)]:
 n='equal%d'%i
 run(n,3*f/87.74678,N=290)
 y,a,b,*_=get(n)
 print('matched',n,a[0,11],b['ene1'][a[:,0]>=600].mean(),flush=True)
