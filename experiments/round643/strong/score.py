import glob,numpy as np
for f in sorted(glob.glob('*_.0*.txt')):
 if len(open(f).readlines())<41:continue
 a=np.loadtxt(f);t,x,e=a[:,0],a[:,1],a[:,6]
 base=np.median(e[(t>=5000)&(t<=20000)])
 print(f,t[-1],e[-1]/base,x[0],x.max(),next(iter(t[x>max(1e-7,100*x[0])]),None),next(iter(t[e<.9*base]),None))
 if f=='mixed_0_.05.txt':
  ref=np.loadtxt('../../round629/boundary/mixed_1e-05_.05.txt')
  print('early E100 max difference',abs(e[:201]-ref[:len(e[:201]),6]).max())
