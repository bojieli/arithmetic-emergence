from pathlib import Path
import shutil,os,sys,hashlib,subprocess
wd=Path(__file__).resolve().parent;home=wd.parent.parent
dirs={203:'limit',207:'dilation',212:'bridge',220:'timecheck',237:'moving',260:'metric',290:'dilation',294:'moving16',300:'counter'}
deps={212:(203,'continuum'),220:(203,'reference'),260:(237,'moving'),290:(207,'previous'),294:(237,'previous')}
def where(k):return home/f'round{k}'/dirs[k]
def generate(n):
 root=where(n);src='amended_analyze.py' if n==207 else 'analyze.py'
 a=(root/src).read_text()
 if 'from reduce import *' in a:a=a.replace('from reduce import *',(root/'reduce.py').read_text())
 if n in (203,207,220,237,290,294,300):
  stride=4 if n in (203,207,220,290) else 2
  key=f'math.fsum(t[k] for t in z[j::{stride}])'
  assert a.count(key)==1
  a=a.replace(key,f"""math.fsum(t[k]*(p['W'] if k>=6 and jj<len(z)//{stride}-1 else 1.) for jj,t in enumerate(z[j::{stride}]))""")
 if n in deps:
  dep,key=deps[n]
  assert key+'.json' in a or f"read('{key}')" in a
  a=a.replace(key+'.json','corrected_input.json').replace(f"read('{key}')","read('corrected_input')")
 assert "'results.json'" in a
 a=a.replace("'results.json'","'corrected_results.json'")
 (root/'corrected_analysis.py').write_text(a)
 shutil.copyfile(wd/'verify_corrected.py',root/'verify_corrected.py')
 shutil.copyfile(wd/'protocol.md',root/'correction.md')
 if (root/'report.md').exists() and not (root/'precorrection.md').exists():shutil.copyfile(root/'report.md',root/'precorrection.md')
def finish(n):
 root=where(n);assert (root/'verification.txt').is_file(),root
 names=['correction.md','corrected_analysis.py','verify_corrected.py','corrected_results.json']
 if n in deps:
  dep,key=deps[n];shutil.copyfile(where(dep)/'corrected_results.json',root/'corrected_input.json');names.append('corrected_input.json')
 with (root/'corrected_log.txt').open('w') as f:subprocess.run([sys.executable,'-B','corrected_analysis.py'],cwd=root,stdout=f,check=True)
 (root/'correction.sha256').write_text(''.join(hashlib.sha256((root/f).read_bytes()).hexdigest()+'  '+f+'\n' for f in names))
 s=(root/'replay.sh').read_text()
 if 'verify_corrected' not in s:(root/'replay.sh').write_text(s.rstrip()+'\npython3 -B verify_corrected.py\n')
 with (root/'corrected_verification.txt').open('w') as f:subprocess.run(['sh','replay.sh'],cwd=root,stdout=f,check=True)
 print('Verified',n)
if __name__=='__main__':
 if len(sys.argv)==1:
  for n in dirs:generate(n)
 else:
  for x in sys.argv[1:]:finish(int(x))
