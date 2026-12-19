import numpy as np
def wave(t):
    x=np.clip((t-200)/1400,0,1)
    u=np.sin(np.pi*x)
    a=2*np.pi*(3*x+12*x*x)
    return np.stack([u**6*np.sin(a),(6*np.pi*u**5*np.cos(np.pi*x)*np.sin(a)+u**6*2*np.pi*(3+24*x)*np.cos(a))/1400])
scale=abs(wave(np.arange(2185*16)/16)[1]).max()
def drive(t):
    v=wave(t)/scale
    v[:,(t>=1600)|(t<=200)]=0
    return v
