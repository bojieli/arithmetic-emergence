from image import *
subprocess.run(['shasum','-a','256','-c','protocol.sha256'],check=True)
batch({'low500_1':jobs(2)['p2lowW1']})
