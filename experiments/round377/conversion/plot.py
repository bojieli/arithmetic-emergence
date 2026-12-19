import numpy as np
import matplotlib.pyplot as plt
plt.rcParams.update({'font.size':12,'axes.spines.top':False,'axes.spines.right':False,'svg.fonttype':'none','font.family':'DejaVu Sans','text.color':'#14354a','axes.labelcolor':'#14354a'})
fig,axs=plt.subplots(1,2,figsize=(10.4,5.1),sharey=True)
fig.subplots_adjust(left=.105,right=.965,wspace=.13,top=.74,bottom=.23)
fig.text(.05,.91,'Same frequencies, different wave conversion',size=19,weight='bold')
fig.text(.05,.83,'Changing the second incoming wave selects which rule excites the target.',size=13)
for l,ax in enumerate(axs,1):
 for f,c,style in [('01324','#08796e','-'),('01243','#b65319','--'),('01234','#345892',':')]:
  t,q,_,_=np.load(f'{f}_{l}_165_4_0.0005_0.05.npy').T
  ax.plot(t.real,abs(q),color=c,ls=style,lw=2.8)
 ax.set_title(f'Second wave advances {l}/5 cycle per row',size=12)
 ax.set(xlim=(0,160),ylim=(-.06,1.9),xlabel='Time',xticks=[0,40,80,120,160])
 ax.grid(axis='y',alpha=.2)
axs[0].set_ylabel('Target amplitude / input amplitude²')
fig.text(.06,.085,'North increments',weight='bold')
for i,(s,c) in enumerate([('0 1 3 2 4   solid','#08796e'),('0 1 2 4 3   dashed','#b65319'),('0 1 2 3 4   dotted','#345892')]):
 fig.text(.29+.236*i,.085,s,color=c,weight='bold')
fig.savefig('conversion.svg')
