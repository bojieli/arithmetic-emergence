import tempfile,subprocess,json
from pathlib import Path
with tempfile.TemporaryDirectory() as t:
 exe=t+'/direct'
 subprocess.run(['c++','-std=c++17','-ffp-contract=off','-O3','direct.cpp','-o',exe],check=True)
 result=subprocess.run([exe],capture_output=True,text=True)
 print(result.stdout)
 result.check_returncode()
rows=[dict(zip(['e','force','component','error','asymmetry','peak'],map(float,line.split()))) for line in result.stdout.splitlines()]
Path('direct.json').write_text(json.dumps(rows,indent=1)+'\n')
