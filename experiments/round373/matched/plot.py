import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
plt.rcParams.update({'font.size':12,'axes.spines.top':False,'axes.spines.right':False,'svg.fonttype':'none','font.family':'DejaVu Sans','text.color':'#14354a','axes.labelcolor':'#14354a'})
fig,axs=plt.subplots(1,2,figsize=(10.4,5.1),sharey=True)
fig.subplots_adjust(left=.12,right=.96,wspace=.16,top=.73,bottom=.25)
fig.text(.04,.91,'Changing the launch amplitude changes the clock rate',size=17,weight='bold')
fig.text(.04,.83,'Difference from the relativistic rate, in percentage points of the resting rate',size=12)
for ax,u in zip(axs,[22,31]):
 ax.axhline(0,color='#444444',lw=1)
 ax.set(title='Measured speed ≈ '+str(u/100),xticks=[.8,1.,1.2],xticklabels=['80%','100%','120%'],xlim=(.69,1.31),ylim=(-.1,.405))
 ax.grid(axis='y',alpha=.25)
 for line in open('scores.txt'):
  row=line.split()
  if not line.startswith('t'):continue
  r,a,h,k,j=row[0].split('_')
  if int(k)!=u or h!='250':continue
  color,shape,dx=('#08796e','o',-.021) if r=='t1' else ('#b65319','s',.021)
  v=float(row[1]);dy=100*(float(row[2])-np.sqrt(1-v*v))
  ax.scatter(int(a)/10+dx,dy,marker=shape,s=105,edgecolor=color,lw=2,facecolor=color if row[-1]=='True' else 'white',zorder=5)
fig.text(.11,.12,'●  First vibration',color='#08796e',weight='bold')
fig.text(.40,.12,'■  Second vibration',color='#b65319',weight='bold')
fig.text(.11,.043,'Open symbols mark packets that spread too far or retained too little signal.')
fig.savefig('clocks.svg')
