from run import *
def dense(job):
 k,w,l,h,j=job;type,a=cases[l]
 name=filename(*job).replace('.dat','.dense')
 with open(name,'wb') as f:subprocess.run(['./dense',*map(str,(k,w,type,h,j,a,128,96))],stdout=f,check=True)
 print(name,flush=True)
