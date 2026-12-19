from compare import *
for f in ['mixed','pure']:
 for t in (200,400):
  for track in ('peak','centroid'):
   def slope(kind):
    def residual(e):
     files=[]
     for m in ['rest','kick']:
      folder='../../round536/size' if kind=='width' else '../../round518/breath/'+('r526' if m=='kick' else 'r518_4')
      files.append(dict(np.load(glob.glob(f'{folder}/{f}_{m}_{e}_2100_1.5_0.05_70*.npz')[0])))
     return np.log(measure(files,t,track)[1])
    return (residual(.005)-residual(-.005))/.01
   a,b=slope('width'),slope('amp')
   print(f,t,track,'width %.7f amp %.7f charged-only ppm %.4f'%(a,b,-.02*1e6*(a+1.5*b)))
