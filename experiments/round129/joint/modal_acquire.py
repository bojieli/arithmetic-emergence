from acquire import *
def jobs():
 return [row for group,rows in groups() if group[1]>=50 for row in rows]
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as t:
  exe=t+'/m'
  subprocess.run(['c++','-O3','-std=c++17','modal.cpp','-o',exe],check=True)
  inputs=''.join(' '.join(map(str,j))+'\n' for j in jobs())
  v=array('d',subprocess.check_output([exe],input=inputs.encode()))
  assert len(v)==len(jobs())*75
  if sys.byteorder!='little':v.byteswap()
  Path('modal.bin').write_bytes(v.tobytes())
