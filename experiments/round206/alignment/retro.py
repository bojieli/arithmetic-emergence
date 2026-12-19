from estimate import *
from array import array
def run(key):
 p=Path('../../round184/dipole')/(key+'.bin')
 v=array('d');v.frombytes(p.read_bytes())
 if sys.byteorder!='little':v.byteswap()
 def get(m):
  off=((3 if key=='main' else 0)+m)*301*12
  return {b:v[off+j:off+301*12:12] for j,b in enumerate((4,8,12,16,20,24,-4,-8,-12,-16,-20,-24))}
 out=compare(get(0),get(2),get(1),40,False)
 print(key,out['estimate'],[(b,v['relative'],v['suppression']) for b,v in out['readout'].items()])
 return out
if __name__=='__main__':
 Path('retrospective.json').write_text(json.dumps({k:run(k) for k in ('main','tiny','small','cell','wide')},indent=1))
