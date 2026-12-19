from launch import launch
import subprocess
controls=[(2,.5),(2,.25),(1,1)]
if __name__=='__main__':
    subprocess.run(['shasum','-a','256','-c','protocol.sha256'],check=True)
    launch('fields.cu',[('fields.bin','',12*256*61*6*8)])
    launch('small.cu',[(f'q{q}_{index}.bin',f'{q} {s} {B} {int(s==1)}',256*61*2*8*(4 if s==1 else 1)) for index,(s,B) in enumerate(controls) for q in (0,1,2)])
