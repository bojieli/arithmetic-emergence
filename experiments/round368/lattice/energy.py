from batch import *
def panel():
 jobs=[]
 for R,grids in [(16,[200,230,320,500]),(20,[240,280,380,560]),(24,[300]),(28,[320,370,490,650]),(32,[400]),(36,[440]),(40,[420,520,600,700]),(48,[540,650]),(56,[600,720]),(64,[680,720])]:
  for N in grids:
   assert N/2-16>4.5*R
   jobs.append(job('seedE%dN%d'%(R,N),R,N,0,exe='canon64'))
  jobs.append(job('noneE%dN%d'%(R,grids[0]),R,grids[0],0,seed=0,exe='canon64'))
 return jobs
if __name__=='__main__':run(panel())
