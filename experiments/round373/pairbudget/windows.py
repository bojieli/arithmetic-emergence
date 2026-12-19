import numpy as np
for st,end in [(32,112),(48,128),(48,108),(68,128),(40,128)]:
 vals=[]
 for D in (128,160,192):
  b,a,c=[np.loadtxt(f'tmain_{D}_{s}.dat') for s in [0,1,-1]]
  t=b[:,0]-D;m=(t>=st)&(t<=end)
  x=(b[:,6]-b[:,14])/(b[:,5]+b[:,13])-.5*(a[:,6]/a[:,5]+c[:,6]/c[:,5])
  v=((b[:,20]-b[:,21])-.5*(a[:,20]+c[:,20]))/b[0,17]
  # right half for reflected control equals minus left half
  y=(2*b[:,19]-b[:,18]-.5*(a[:,19]+c[:,19]))/b[0,17]
  vals.append([2*np.polyfit(t[m],x[m],2)[0],np.polyfit(t[m],v[m],1)[0],np.polyfit(t[m],y[m],1)[0]])
 a=np.array(vals)
 print(st,end,'powers',-np.polyfit(np.log([128,160,192]),np.log(a),1)[0],'coefficients',a*np.array([128,160,192])[:,None]**2)
