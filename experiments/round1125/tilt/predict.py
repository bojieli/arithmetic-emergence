import numpy as np
m=np.sqrt((1-np.cos(2*np.pi/5))/4)
for v,c in [(.2,5.4916504841351355),(.3,13.1595817527419)]:
    g=1/np.sqrt(1-v*v);k=g*v*m
    def pred(h):
        def omega(a):return 2/h*np.arcsin(h/2*np.sqrt(m*m+4*np.sin(a/2)**2*(1+np.sin(a/2)**2/3)))
        return 1e6*(g*(omega(k)-v*k)/omega(0)-1)
    print(v,pred(.1),pred(.05),pred(.05)+(c-pred(.1))/4)
