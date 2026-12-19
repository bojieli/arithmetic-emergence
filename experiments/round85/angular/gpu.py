from launch import launch
import subprocess
if __name__=='__main__':
    subprocess.run(['shasum','-a','256','-c','protocol.sha256'],check=True)
    launch('full.cu',[('joint.bin','',27*37*61*4*8)])
    launch('finite.cu',[(f'q{q}.bin',f'{q} 1 1 1',16*37*61*8) for q in (0,1,2)])
