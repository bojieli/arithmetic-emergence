import tempfile,subprocess
from pathlib import Path
import hashlib,sys
with tempfile.TemporaryDirectory()as d:
 for name,files in [('audit',['output.bin','forecast.bin']),('sparse',['sparse.bin'])]:
  if '--sparse' in sys.argv and name=='audit':continue
  exe=d+'/'+name
  subprocess.run(['c++','-std=c++17','-O3',name+'.cpp','-o',exe],check=True)
  subprocess.run([exe],check=True)
  path='commit.sha256'if name=='audit'else 'sparsecommit.sha256'
  Path(path).write_text(''.join(hashlib.sha256(Path(f).read_bytes()).hexdigest()+'  '+f+'\n'for f in files))
