import subprocess,math,concurrent.futures
def task(x):
 n,k,h,t,d=x
 row=subprocess.check_output(['./strict',str(n),'0',str(k),str(d),str(t),str(h)],text=True).split()
 return float(row[-2])
jobs=[(n,k,h,t,d) for n,k in [(19,1),(17,7)] for h in [1,.5] for t in [.05,.025,.0125] for d in [512,1024]]
with concurrent.futures.ThreadPoolExecutor(3) as pool:
 v=dict(zip(jobs,pool.map(task,jobs)))
for (n,k,h,t,d),a in v.items():
 if d==1024:print(n,k,h,t,a,math.log2(v[n,k,h,t,512]/a),a/v[n,k,1,.05,d]-1)
