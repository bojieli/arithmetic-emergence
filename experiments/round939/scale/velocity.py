from validate import *
for q,tag in tags.items():
 ref='806/finest' if q=='l' else '813/transfer/'+tag
 a=np.loadtxt(f'../../round{ref}/balanced_0_.02_0_240.txt')[:,2:127]
 folder='844/speed' if q=='l' else '845/speed/'+tag
 for m in ['.10','.25','.40','.48']+(['.57','.64'] if q=='l' else []):
  if m in ('.57','.64'):folder='879/boost'
  b=np.loadtxt(f'../../round{folder}/balanced_{m}_.02_0_240.txt')
  v=CubicSpline(phase(a),np.arange(len(a)),extrapolate=False)(phase(b[:,2:127]))
  x=features(b[:,2:127])-CubicSpline(np.arange(len(a)),features(a))(v)
  A,y=design2(v[40:201],x[40:201],161,sel)
  speed=np.polyfit(np.arange(40,201),b[40:201,1],1)[0]
  target=np.sqrt(1-(speed/.713625356)**2)
  print(q,m,'target raw corrected and residual ppm',np.round([target,y[0],y[0]*(1-A[0]@coeff(q)),(y[0]-target)*1e6,(y[0]*(1-A[0]@coeff(q))-target)*1e6],6))
