from pathlib import Path
import hashlib,subprocess,sys,os
D=Path(__file__).resolve().parent
os.chdir(D)
def hashes():return {str(x):hashlib.sha256(x.read_bytes()).hexdigest() for x in D.rglob('*.json')}
prev=hashes()
for script in ['quotient','fast','dimension','integral','blind','precision','boundary','probes','independent/closure','evidence']:
    subprocess.run([sys.executable,'-B',script+'.py'],check=True,stdout=subprocess.DEVNULL)
    print('PASS',script,flush=True)
now=hashes()
print('New or changed data:',[Path(x).name for x in now if now[x]!=prev.get(x)])
