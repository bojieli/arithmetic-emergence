from analyze import *
for h,dt in [(1.,.125),(2.,.125),(1.,.0625)]:
 try:Z=load(f'early_*_{h}_{dt}_900_10000_145')
 except FileNotFoundError:continue
 r=series(Z)
 print('h dt',h,dt)
 if h==1 and dt==.125:
  np.savetxt('early_trajectory.txt',np.column_stack([np.arange(901),r.T]),header='t W M P M-W P-W')
 for l in [420,540,600,720]:
  print(l,l+180,'W M P M-W P-W',np.round([slope(x[l:l+181],np.arange(181)) for x in r],6))
 print('age 420 540 600 720',r[3,[420,540,600,720]])
