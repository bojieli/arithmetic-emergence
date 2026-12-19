from launch import *
for f in ('prospective.sha256','amendment.sha256'):
 subprocess.run(['shasum','-a','256','-c',f],check=True)
design.update(json.loads(Path('corrected.json').read_text()))
for i in list(map(int,sys.argv[1:])) or range(len(design['cases'])):run(i)
