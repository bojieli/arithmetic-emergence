from predict import *
omega=float(Path('pole.txt').read_text().split()[-1])
for w in [1440,2880,5760,11520,23040,46080,92160]:
    t,b=pulse(w)
    print(w,abs(np.sum(b*np.exp(1j*omega*t)))/b.sum(),np.sqrt(np.mean(np.gradient(b)[380:w+381]**2))*1668*1e6)
