from acquire import *
def extra():
 yield (60,1),[('array' if g else 'array-off',a,b,0,g,.05,32,.002,0) for a in range(-1,5) for b in range(-1,5) for g in ([.001,0] if min(a,b)>=0 else [.001])]
if __name__=='__main__':
 with tempfile.TemporaryDirectory() as t:
  exe=t+'/test'
  Path(t+'/main.cpp').write_text(source())
  subprocess.run(['c++','-std=c++17','-O3',t+'/main.cpp','-o',exe],check=True)
  for group,jobs in extra():
   inputs=' '.join(map(str,(*group,len(jobs))))+'\n'+''.join(' '.join(map(str,j[1:]))+'\n' for j in jobs)
   v=array('d',subprocess.check_output([exe],input=inputs.encode()))
   assert len(v)==len(jobs)*24*group[0]
   if sys.byteorder!='little':v.byteswap()
   Path('extra.bin').write_bytes(v.tobytes())
