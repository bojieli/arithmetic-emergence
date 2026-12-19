from pathlib import Path
import hashlib,base64,subprocess,concurrent.futures
old=Path('original/analyze.py').read_bytes()
new=Path('analyze.py').read_bytes()
def sha(x):return hashlib.sha256(x).hexdigest()
assert old.replace(b'f,g=fft(1),fft(3)',b'f,perp_fft=fft(1),fft(3)').replace(b'ratio=abs(g[k]/f[k])',b'ratio=float(abs(perp_fft[k]/f[k]))')==new
for src,dst in [('freeze.sha256','freeze.sha256'),('original/freeze.sha256','remote.sha256')]:
 p=Path(src)
 Path(dst).write_text(p.read_text().replace(sha(old),sha(new)))
def update(h):
 cmd=f"""set -e;cd /dev/shm/ae1429
 if test "$(sha256sum analyze.py | cut -d' ' -f1)" = "{sha(old)}";then
 sha256sum -c freeze.sha256 --quiet
 cp -n analyze.py analyze.original.py
 cp -n freeze.sha256 freeze.original.sha256
 echo {base64.b64encode(new).decode()} | base64 -d >analyze.next
 echo '{sha(new)}  analyze.next'|sha256sum -c -
 mv analyze.next analyze.py
 sed -i 's/{sha(old)}/{sha(new)}/' freeze.sha256
 fi
 echo '{sha(Path("remote.sha256").read_bytes())}  freeze.sha256'|sha256sum -c -
 sha256sum -c freeze.sha256 --quiet
 ls *.raw 2>/dev/null || true"""
 print(h,subprocess.check_output(['mier-connect','ssh',h,'--',cmd],timeout=60).decode())
with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(update,['cloudml','cloudml2','cloudml4','cloudml5']))
