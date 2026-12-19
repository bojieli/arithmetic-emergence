from pathlib import Path
import subprocess,tempfile,gzip,json
root=Path(__file__).resolve().parent
jobs={}
for arm in range(1,6):
    jobs['default'+str(arm)]=[arm,100,8,.25,.125,900,1000]
    jobs['coarse'+str(arm)]=[arm,100,8,.5,.25,900,1000]
for arm in [2,4]:
    jobs['single'+str(arm)]=[arm,100,1,.25,.125,900,1000]
    jobs['fast'+str(arm)]=[arm,80,8,.25,.125,900,1000]
    jobs['dt'+str(arm)]=[arm,100,8,.25,.0625,900,1000]
    jobs['box'+str(arm)]=[arm,100,8,.25,.125,1500,1000]
for arm in [2,3,4]:
    jobs['strong'+str(arm)]=[arm,100,4,.25,.125,900,1000,'strong']
    jobs['rough'+str(arm)]=[arm,100,4,.5,.25,900,1000,'strong']
jobs['half4']=[4,100,4,.25,.0625,900,1000,'strong']
jobs['wide4']=[4,100,4,.25,.125,1500,1000,'strong']
with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'wave'
    subprocess.run(['c++','-std=c++17','-O3','solver.cpp','-o',exe],cwd=root,check=True)
    for key,args in jobs.items():
        data=subprocess.check_output([exe,*map(str,args)],cwd=root)
        (root/(key+'.gz')).write_bytes(gzip.compress(json.dumps(args).encode()+b'\n'+data,mtime=0))
        print(key,flush=True)
