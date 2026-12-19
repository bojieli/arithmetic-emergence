from scipy.integrate import quad
import numpy as np
def period(s,h,E,w,J):
    Om=np.sqrt(E)
    g=abs(s)*np.sqrt(h*2*np.pi/(5*Om))/J
    delta=abs(2*w-Om)
    roots=np.sort(np.roots([16*g*g,-(16*g*g*J+delta**2),4*g*g*J*J]))
    k0,k1=roots
    t=quad(lambda a: 1/(g*np.sqrt(k1-k0*np.sin(a)**2)),0,np.pi/2)[0]
    print('w %.8f J %.5f delta %.6f g %.7g T %.4f dQ %.5f'%(w,J,delta,g,t,2.5*k0))
exec(open('freeze.py').read().split('        print(profile')[0] + """        period(s[0],h,e[0],d['w'], d['w']*4*pi*h*np.sum(u*u*r[:,None]**2)/5)""")
