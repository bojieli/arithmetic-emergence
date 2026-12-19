from pathlib import Path
import subprocess,base64,json
src=Path('analyze.py').read_text().split("if __name__==")[0]+"""
b=np.memmap('1.75_1_0.125_288_1_4201.raw',dtype='<f8',mode='r',shape=(9601,5,388))
a=b.copy()
a[:,3:,5:13]=0
a[:,3:,13:]=1
a[:,3,13:]+=b[:,3,13:]-b[:,1,13:]-b[:,2,13:]+b[:,0,13:]
a[0,3,13:]=1
print(json.dumps(evaluate(a,b)))
"""
cmd='cd /dev/shm/ae1607 && echo '+base64.b64encode(src.encode()).decode()+' | base64 -d | OPENBLAS_NUM_THREADS=1 python3'
x=json.loads(subprocess.check_output(['mier-connect','ssh','cloudml','--',cmd]))
assert x['movingMiss']<1e-5 and x['stationaryMiss']==x['sumMiss']
print(x)
