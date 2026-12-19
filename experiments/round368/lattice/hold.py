from batch import *
# R,N,M,T,amplitude,dt,reuse larger run
pairs=[(16,270,420,330,1,.25,True),(16,300,420,356,1,.25,True),
(20,340,610,410,1,.25,True),(20,400,610,470,1,.25,True),
(28,390,610,480,1,.25,False),(40,460,730,548,1,.25,False),
(20,280,460,352,.6,.25,False),(20,280,460,352,1.2,.25,False),(20,280,460,352,1,.125,False)]
def key(R,N,a,h):return ('testR%dN%da%dh%d'%(R,N,round(10*a),round(1000*h)))
def jobs():
 for R,N,M,T,a,h,reuse in pairs:
  for n in ([N] if reuse else [N,M]):
   yield job(key(R,n,a,h),R,n,T,dt=h,bc=0,seed=0,amp=a,exe='channel')
if __name__=='__main__':run(list(jobs()))
