from launch import *
receiver('b')
import subprocess
cmd=subprocess.check_output
def wrap(argv,input):
    raw=cmd(['./emit']+argv[1:],input=input)
    y=np.frombuffer(raw,dtype='f').reshape(1101,141,9,5,5)
    np.save('emit.npy',y)
    return np.array([],dtype=float).tobytes()
subprocess.check_output=wrap
extended.sim(220,charge('a'),9,2,.05)
