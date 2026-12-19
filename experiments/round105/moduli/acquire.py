from settings import *
with tempfile.TemporaryDirectory() as temp:
 exe=temp+'/full'
 subprocess.run(['c++','-std=c++17','-O3','full.cpp','-o',exe],check=True)
 d=submit(exe,list(jobs()))
 if __import__('sys').byteorder!='little':d.byteswap()
 Path('profiles.bin').write_bytes(d.tobytes())
 print('Doubles:',len(d))
