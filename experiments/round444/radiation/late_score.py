import glob,numpy as np
for f in sorted(glob.glob('late_*.txt')):
 a=np.loadtxt(f,skiprows=1);e=a[0,4]
 print(f,'t',a[-1,0],'flux%',' '.join('%.3f'%x for x in 100*np.diff(a[::10000,6])/e),'E25 means',' '.join('%.3f'%a[j:j+10000,1].mean() for j in range(0,len(a)-10000,10000)), 'balance %.2g'%((a[-1,3]+a[-1,6]-a[0,3])/e))
