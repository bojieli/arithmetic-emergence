from settings import *
with tempfile.TemporaryDirectory() as temp:
 exe=temp+'/contact'
 subprocess.run(['c++','-std=c++17','-O3','contact.cpp','-o',exe],check=True)
 d=submit(exe,list(contact_jobs()))
 if __import__('sys').byteorder!='little':d.byteswap()
 Path('contact.bin').write_bytes(d.tobytes())
 print('Doubles:',len(d))
