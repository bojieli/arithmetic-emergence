s=open('widebm.py').read().replace('import subprocess','import subprocess,sys\na=float(sys.argv[1])')
s=s.replace('    raw=cmd','''    view=np.frombuffer(input,dtype=float,offset=17*9*2*8,count=2*812*25).copy().reshape(2,812,5,5)
    q=np.exp(2j*np.pi*np.arange(5)/5)
    view+=(a-1)*.4*((view@q)[...,None]*q.conj()).real*np.sin(.5*np.pi*np.clip((np.arange(812)*2-100)/60,0,1))[None,:,None,None]**2
    input=input[:17*9*2*8]+view.tobytes()+input[17*9*2*8+view.nbytes:]
    raw=cmd''').replace("'wideemit.npy'","f'emit_{a}.npy'")
open('emit.py','w').write(s)
s='import sys\na0=float(sys.argv[1])\n'+open('wideproject.py').read().replace("'wideemit.npy'","f'emit_{a0}.npy'").replace("'wide.npy'","f'wave_{a0}.npy'")
open('project.py','w').write(s)
s=open('wide.py').read().replace('from launch import *','from launch import *\na0=float(sys.argv[1])').replace("'wide.npy'","f'wave_{a0}.npy'").replace('for cut in [140,180]','for cut in ([102,140] if a0 else [140])').replace('wide_{cut}_','amp_{a0}_{cut}_')
s=s.replace("        scores=[]","        if cut==102:buf[:,60:]=0.0\n        scores=[]")
open('solve.py','w').write(s)
