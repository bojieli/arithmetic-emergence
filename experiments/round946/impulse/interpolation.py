from score import *
for tag in ['weak','mixed','pure']:
 for folder in ['high','interp']:
  q=list(rows(Path(folder)/f'{tag}_0.25_0.04_720.npz'))[8]
  print(tag,folder,*np.round([q[k] for k in ['v','high_rate','high_err']],8))
