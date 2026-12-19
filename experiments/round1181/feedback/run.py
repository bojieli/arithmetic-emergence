import subprocess,itertools,concurrent.futures
jobs=list(itertools.product([.01,.02,.1,.2],[8,16,32,64,128],[0,1181,1182],[1]))
jobs+=list(itertools.product([.02,.2],[128],[0,1181,1182],[2]))
def run(x):return subprocess.check_output(['./fast',*map(str,x)],text=True).strip()
with concurrent.futures.ThreadPoolExecutor(5) as p:
 for x in p.map(run,jobs):print(x,flush=True)
