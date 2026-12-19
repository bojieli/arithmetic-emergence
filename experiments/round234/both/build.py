from pathlib import Path
for ident in ('rank','certificate'):
 s=Path('full_'+ident+'.py').read_text()
 s=s.replace('k=[0]*T','k=[0]*T;mag=[0]*T').replace('k[t]+=sg*q[0]','k[t]+=sg*q[0];mag[t]+=q[0]').replace('for x in k[3:]','for x in mag+k[3:]')
 Path('dual_'+ident+'.py').write_text(s)
s=Path('nonlinear.py').read_text().replace('y=[];p=[]','y=[];mag=[];p=[]').replace('  y.append','  mag.append(float(np.mean(u[:5,0,0]+u[5:,0,0])))\n  y.append').replace('np.array(y)','np.array(mag+y[3:])')
Path('dual_signal.py').write_text(s)
