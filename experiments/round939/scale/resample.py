from validate import *
for q in tags:
 iso='863/third' if q=='p' else '860/memory'
 a=np.load(f'../../round{iso}/isolated_{q}200_.04_1080_2.npy')[:,0]
 t=np.arange(len(a))
 for alpha in [.9968345,1.0031655]:
  for label,method in [('cubic',CubicSpline(t,a,axis=0)),('septic',__import__('scipy').interpolate.make_interp_spline(t,a,k=7,axis=0))]:
   idx=np.arange(1001)
   z=alpha*(1+method(idx*alpha))-1
   v=CubicSpline(phase(a),t,extrapolate=False)(phase(z))
   x=features(z)-CubicSpline(t,features(a))(v)
   A,b=design2(v[540:901]-idx[540:901],x[540:901],361,sel)
   print(q,alpha,label,'raw ppm, corrected ppm, target',1e6*b[0],1e6*(b[0]-A[0]@coeff(q)),1e6*(alpha-1))
