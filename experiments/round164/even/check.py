import sys,hashlib
from pathlib import Path
for line in Path(sys.argv[1]).read_text().splitlines():
 h,n=line.split()
 if h!=hashlib.sha256(Path(n).read_bytes()).hexdigest():raise ValueError('checksum mismatch '+n)
print('verified',sys.argv[1])
