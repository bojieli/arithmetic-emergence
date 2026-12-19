from scatter import *
if __name__=='__main__':
 for ix,(i,j,ds) in enumerate(samples()):
  ref,t=Study(0,'project').run(i,j,ds)
  for n in (4,8,16,32):
   for mode in ('project','filtered','unfiltered','omit','bare'):
    stats,v=Study(n,mode).run(i,j,ds)
    print(ix,*i,*j,n,mode,*stats,length(plus(v,t,-1))/length(t),ref[3],length(t),flush=True)
