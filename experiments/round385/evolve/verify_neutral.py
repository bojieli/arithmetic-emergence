import numpy as np,glob
names=sorted(glob.glob('corrected*.out')+glob.glob('neutral_??0_*.out'))
assert len(names)==10
for name in names:
 a=np.loadtxt(name)
 assert a.shape==(7,17) and np.isfinite(a).all() and abs(a[:,9]).max()<.0002 and a[:,11].max()<1e-10
 if name.startswith('corrected') and name.endswith('1.out'):assert a[:,14].max()<1e-12
 print(name,'peak defects',a[:,5:8].max(0),'mean peak',a[:,14].max(),'min q',a[:,15].min(),'max tail',a[:,12].max())
