from pathlib import Path
import subprocess as sp,sys,os
studies='281/topology 281/ambiguity 281/adiabat 281/exchange 283/backreaction 283/constraint 285/source 285/two 286/history'.split()
root=Path(__file__).resolve().parents[1]
def verify(study):
 folder=root/('round'+study)
 cmd=['sh','replay.sh']
 if study=='281/adiabat' and '--full' not in sys.argv:cmd.append('scores')
 sp.run(cmd,cwd=folder,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',VECLIB_MAXIMUM_THREADS='1',OPENBLAS_NUM_THREADS='1'),stdout=sp.DEVNULL,check=True)
 print(study,'verified',flush=True)
if __name__=='__main__':
 for study in studies:verify(study)
