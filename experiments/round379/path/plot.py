import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np,sys
from scipy.interpolate import CubicSpline
from scipy.signal import savgol_filter
from pathlib import Path
d=Path(sys.argv[1])
q=np.loadtxt(d/'t2_12_250_31_3.triple')
r=np.loadtxt(d/'t2_12_250_0_0.triple')
t=q[:,0];x=q[:,60]/q[:,31];y=q[:,63]/q[:,11]
def phase(a,i):return -np.unwrap(np.angle(a[:,i]+1j*a[:,i+1]))
def res(w,i):
    v=np.diff(savgol_filter(w,31,2))
    tau=np.r_[0,np.cumsum(np.sqrt(1-v**2))]
    f=lambda a:np.polyfit(t[210:],a[210:],1)[0]
    ref=phase(r,i)
    return 100*(f(phase(q,i))-f(CubicSpline(t,ref)(tau)))/f(ref)
z=[res(x,69),res(y,69),res(y,86)]
navy='#16364b';teal='#00796e';brick='#b24426'
plt.rcParams.update({'font.size':13,'text.color':navy,'axes.labelcolor':navy,'xtick.color':navy,'ytick.color':navy,'axes.edgecolor':'#bbd3d4','axes.spines.right':False,'axes.spines.top':False})
fig,(a,b)=plt.subplots(1,2,figsize=(11,5.3),gridspec_kw={'width_ratios':[1,1.16]})
fig.subplots_adjust(top=.73,bottom=.24,left=.075,right=.96,wspace=.32)
fig.text(.045,.9,'Read the clock where its motion is measured',weight='bold',size=21)
fig.text(.045,.823,'Second clock  •  120% launch amplitude  •  Measured oscillation speed 0.31',size=14)
a.plot(t,x-y,color=teal,lw=2.7)
a.axvspan(210,420,color=teal,alpha=.07)
a.text(315,6.5,'Rate fit',color=teal,ha='center',size=12)
a.set(ylim=(-.4,7.3),xlim=(0,420),xticks=[0,105,210,315,420],xlabel='Simulation time')
a.set_title('Separation in grid sites',loc='left',weight='bold',size=14)
b.set_title('Rate difference in percentage points',loc='left',weight='bold',size=14)
b.vlines([0]*3,[-.17,.83,1.83],[.17,1.17,2.17],lw=1,color=navy)
for j,(value,label) in enumerate(zip(z,['Both on oscillation path','Change prediction only','Both on energy path'])):
    b.barh(2-j,value,height=.28,color=brick if j==1 else teal)
    b.text(-.36,2-j+.25,label,ha='left',size=12)
    b.text(value+np.sign(value)*.018,2-j,'%+.3f'%value,va='center',ha='left' if value>0 else 'right',size=12)
b.set(xlim=(-.43,.65),ylim=(-.35,2.68),yticks=[],xticks=[-.2,0,.2,.4,.6])
b.spines['left'].set_visible(False)
fig.text(.045,.049,'The middle calculation compares a phase measured on one path with elapsed time along another.',size=12)
fig.savefig('paths.svg')
fig.savefig('paths.png',dpi=90)
