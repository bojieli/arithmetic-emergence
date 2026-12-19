from acquisition import *
import hashlib
library=[w for w in range(30,71,2) if w not in [34,42,54,66]]
def config(lengths):
 m=json.load(open('modes.json'))
 return str(len(m))+'\n'+''.join(' '.join(map(str,x))+'\n'for x in m)+str(len(lengths))+'\n'+' '.join(map(str,lengths))+'\n'
def build(t):
 exe=t+'/detect'
 subprocess.run(['c++','-O3','-I.','-std=c++17','-x','c++','-','-o',exe],input=kernel()+'\n#include "detector.inc"\n',text=True,check=True)
 return exe
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as t:
  exe=build(t)
  v=json.load(open('traces.json'))
  args=config(library)+''.join(' '.join(map(str,y))+'\n'for y in v)
  out=subprocess.check_output([exe],input=args,text=True)
 Path('blind.txt').write_text(out)
 Path('commit.sha256').write_text(hashlib.sha256(out.encode()).hexdigest()+'  blind.txt\n')
