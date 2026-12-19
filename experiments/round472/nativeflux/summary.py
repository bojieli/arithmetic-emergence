import glob,numpy as np
pred={.394591845:5.918915645661717e-09,.4089:3.1649825075174265e-07,.412:1.4947771291482655e-09}
print("file E0 I0 Ppred Pmeas P40 P80 -E500 -E250 work -I IF dItotal ratioE ratioI coremin")
for f in sorted(glob.glob('[rt]0*.txt')):
 a=np.loadtxt(f,skiprows=1)
 if len(a)<100001:continue
 w=float(f[1:].split('_')[0]);P=pred[w]
 x=a[:-1].reshape(10,10000,10).mean(1)
 d=(x[9]-x[1])/80000
 print(f,*['%.7g'%v for v in [a[0,4],a[0,8],P,d[6],(x[9,6]-x[4,6])/50000,(x[8,6]-x[1,6])/70000,-d[3],-d[2],d[7],-d[8],d[9],d[8]+d[9],d[6]/P,w*d[9]/P,a[:,2].min()/a[0,4]]])
 print("  successive P/Ppred",np.round(np.diff(x[:,6])/10000/P,4))
 print("  I cross-window residual",np.diff(x[:,8]+x[:,9])/10000)
