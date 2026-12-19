from launch import launch
import subprocess
amp=[(1,1),(-1,1),(2,1),(1,-1),(1,2),(1,.5)]
def jobs():
    return [(f'p{q}_{i}.bin',f'{q} {A} {B} {int(i==0)}',(16 if i==0 else 9)*256*61*2*8) for i,(A,B) in enumerate(amp) for q in ((1,4,2,0) if i==0 else (1,2,0))]
if __name__=='__main__':
    subprocess.run(['shasum','-a','256','-c','secondary.sha256'],check=True)
    launch('paired.cu',jobs())
