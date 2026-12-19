from pathlib import Path
import tempfile,subprocess
def run(*cmd):subprocess.run(cmd,check=True)
run('shasum','-a','256','-c','protocol.sha256')
with tempfile.TemporaryDirectory()as d:
 for name in ('launch','verify'):run('sh',name+'.sh',d)
run('shasum','-a','256','-c','replay.sha256')
