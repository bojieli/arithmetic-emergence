import sys,numpy as np
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt
data=np.loadtxt(sys.stdin,skiprows=1)
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':12,'text.color':'#15364b','axes.labelcolor':'#15364b','xtick.color':'#15364b','ytick.color':'#15364b','svg.hashsalt':'order390'})
fig,ax=plt.subplots(figsize=(10.4,5.45))
fig.subplots_adjust(left=.1,right=.81,top=.76,bottom=.2)
fig.text(.045,.91,'How long can an observer read the initial frequency?',size=18,weight='bold')
fig.text(.045,.838,'Correct identifications out of 152 initial counter vibrations at each amplitude',size=13)
for y in [0,38,76,114,152]:ax.axhline(y,color='#dce6e7',lw=1)
for amp,color,marker in [(.2,'#006760','o'),(1.,'#bc521f','s')]:
 a=data[(data[:,0]==amp)&(data[:,1]<=32)]
 assert len(a)==5 and not a[:,5].any()
 ax.plot(np.log2(a[:,1]),a[:,3],marker=marker,color=color,linewidth=2.7,ms=8,markeredgecolor='white')
 for i,row in enumerate(a):
    if i==0 and amp==1:continue
    off=10 if (i in [0,1,3,4])==(amp==.2) else -20
    ax.annotate(str(int(row[3])),(np.log2(row[1]),row[3]),xytext=(0,off),textcoords='offset points',ha='center',weight='bold',color=color if i else '#15364b')
 ax.text(5.24,a[-1,3],f'A = {amp:.1f}',color=color,weight='bold',va='center')
ax.set_xticks([0,2,3,4,5],['1','4','8','16','32'])
ax.set_yticks([0,38,76,114,152])
ax.set_xlim(-.18,5.15);ax.set_ylim(0,175)
ax.set_xlabel('Elapsed time in model units (log scale)',labelpad=9)
ax.spines[:].set_visible(False);ax.tick_params(length=0,pad=7)
fig.text(.045,.032,'Detector uses the strongest nonconstant spatial frequency of the counter average. Complete periods observed.',size=10)
fig.savefig(sys.stdout.buffer,format='svg',metadata={'Date':None})
