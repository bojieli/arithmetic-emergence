from run import *
def dense(job):
 k,w,l,h,j=job;type,a=cases[l]
 name=filename(*job).replace('.dat','.dense')
 with open(name,'wb') as f:subprocess.run(['./dense',*map(str,(k,w,type,h,j,a,128,96))],stdout=f,check=True)
 print(name,flush=True)
with ThreadPoolExecutor(2) as pool:
 list(pool.map(dense,[p for p in jobs if p[1]==12 and p[2] in ('rest','full','square') and p[3]==.125]))
 list(pool.map(run,[p for p in jobs if p[3]==.0625]))
