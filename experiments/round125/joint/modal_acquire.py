from acquire import *
def keep():
 for q,jobs in groups():yield q,[j for j in jobs if j[6]]
if __name__=='__main__':
 raw=array('d')
 with tempfile.TemporaryDirectory() as t:
  exe=t+'/test'
  subprocess.run(['c++','-std=c++17','-O3','modal.cpp','-o',exe],check=True)
  for q,jobs in keep():
   inputs=f'{q} {len(jobs)}\n'+''.join(' '.join(map(str,j[1:]))+'\n' for j in jobs)
   data=array('d',subprocess.check_output([exe],input=inputs.encode()))
   assert len(data)==len(jobs)*6*15*2
   raw.extend(data)
   print(q,len(jobs),len(raw),flush=True)
 if sys.byteorder!='little':raw.byteswap()
 Path('modal.bin').write_bytes(raw.tobytes())
