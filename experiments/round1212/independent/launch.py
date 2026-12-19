import subprocess,concurrent.futures,tempfile
from pathlib import Path
config=[(.25,8,1,1),(.25,16,1,1),(.25,8,1,-1),(.25,8,.25,1),(.25,8,.0625,1),(.125,4,1,1)]
def key(k):return '_'.join(map(str,k))+'.dat'
if __name__=='__main__':
    Path('run').mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir='.') as tmp:
        exe=str(Path(tmp)/'rk')
        subprocess.run(['c++','-O3','-march=native','-std=c++17','ode.cpp','-o',exe],check=True)
        def launch(a):
            h,d,amp,sign,kind=a
            out=subprocess.run([exe,*map(str,(h,d,kind,amp,sign))],check=True,capture_output=True)
            assert len(out.stdout.splitlines())==865
            Path('run',key(a)).write_bytes(out.stdout)
            print(key(a),out.stderr.decode().strip(),flush=True)
        with concurrent.futures.ThreadPoolExecutor(3) as pool:
            list(pool.map(launch,[q+(i,) for q in config for i in range(3)]))
