import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
plt.rcParams.update({'font.size':12,'axes.spines.top':False,'axes.spines.right':False,'svg.fonttype':'none','font.family':'DejaVu Sans','text.color':'#14354a','axes.labelcolor':'#14354a'})
fig,(ax,bx)=plt.subplots(1,2,figsize=(11,4.7),gridspec_kw={'width_ratios':[1.4,1]})
fig.subplots_adjust(left=.08,bottom=.19,right=.97,wspace=.34,top=.78)
fig.text(.05,.91,'How far did each packet move toward its partner?',weight='bold',size=18)
fig.text(.05,.84,'Both start at rest with zero background field. The dashed curve includes the arriving wave.',size=12)
energy=np.loadtxt('energy.dat')[0,17]
for color,D in zip(['#08796e','#345892','#bb5c17'],[128,160,192]):
 b,a,c=[np.loadtxt(f'tmain_{D}_{s}.dat') for s in (0,1,-1)]
 t=b[:,0]
 x=(b[:,6]-b[:,14])/(b[:,5]+b[:,13])-.5*(a[:,6]/a[:,5]+c[:,6]/c[:,5])
 h=np.maximum(t-D,0)
 y=energy/(4*np.pi)*(h/D+.5*(h/D)**2)
 z=energy/(8*np.pi)*(h/D)**2
 m=h>=48
 acc=2*np.polyfit(h[m],x[m],2)[0]
 print(D,x[-1],y[-1],z[-1],np.sqrt(np.mean((x[m]-y[m])**2)),np.sqrt(np.mean((x[m]-z[m])**2)),acc*D**2)
 ax.plot(t,x,color=color,lw=3,label=f'{D} sites')
 ax.plot(t,y,color=color,lw=1.6,ls='--')
 bx.scatter(D,acc*1e4,color=color,s=65,zorder=4)
ds=np.linspace(118,201)
bx.plot(ds,energy/(4*np.pi*ds**2)*1e4,color='#345892',ls='--',label='Energy / (4πD²)')
ax.legend(frameon=False,loc='upper left');bx.legend(frameon=False)
ax.set(xlabel='Elapsed time',ylabel='Inward shift (sites)',xlim=(0,325))
bx.set(xlabel='Initial separation D (sites)',ylabel='Late acceleration (×10⁻⁴)',xticks=[128,160,192])
for a in [ax,bx]:a.grid(axis='y',alpha=.2)
fig.savefig('pair.svg')
