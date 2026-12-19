import numpy as np
z=np.loadtxt('../../round845/speed/latest.log',dtype=str,max_rows=4)
print('k measured vg_predicted vg_sector measured−pred measured−sector dispersion_fraction_of_gap, linear_om_phase_error_over_160')
for line in open('massive.txt'):
 p=line.split()
 if p[0]!='tour': continue
 k=float(p[1]);x=float(z[np.isclose(z[:,3].astype(float),k),4][0]);q=p.index('errors')
 vg=float(p[p.index('min')+4]);vg0=vg-float(p[q+2])
 print(k,x,vg0,vg,x-vg0,x-vg,(vg-vg0)/(x-vg0),160*float(p[q+1]))
