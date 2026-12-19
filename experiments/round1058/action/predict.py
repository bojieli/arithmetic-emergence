from arithmetic import *
a=[]
for law in ['plus','minus']:
    x=savgol_filter(state(998,'m',law)[0],45,4)
    m=wave(1056,law)-wave(998,law)
    a.append(integ(interp(m[:,:11],x*c),initial=0)[880:].mean()*1e6)
print('M R1056−R998 predicted odd and even difference ignoring endpoint, μtime',pair(np.array(a)))
