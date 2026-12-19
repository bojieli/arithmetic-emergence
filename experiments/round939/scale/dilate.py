from validate import *
for q in tags:
 iso='863/third' if q=='p' else '860/memory'
 a=np.load(f'../../round{iso}/isolated_{q}200_.04_1080_2.npy')[:,0]
 x=features(a)
 for eps in [-.0031655,.0031655]:
  dx=features((1+a)*(1+eps)-1)-x
  print(q,eps,'spurious correction ppm',np.mean(dx[540:900,sel]@coeff(q))*1e6)
