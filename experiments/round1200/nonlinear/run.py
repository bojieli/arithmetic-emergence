from concurrent.futures import ThreadPoolExecutor
from itertools import product
import subprocess
jobs=list(product([1024,2048,4096,8192],[1],[.5,.8],[0,.001,.02,.1]))+list(product([4096],[2],[.5,.8],[.001,.1]))
def run(j):
 return subprocess.check_output(['./solve',*map(str,j)],text=True).strip()
with ThreadPoolExecutor(5) as pool:
 for s in pool.map(run,jobs):print(s,flush=True)
