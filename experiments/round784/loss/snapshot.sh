set -eu
mier-connect ssh cloudml4 -- 'cd /public-tools/r784 && python3 -c '\''import glob,tarfile,io,sys
with tarfile.open(fileobj=sys.stdout.buffer,mode="w|") as t:
 for p in glob.glob("zero_*.txt"):
  b=open(p,"rb").read()
  b=b[:b.rfind(b"\n")+1]
  if not b:continue
  i=tarfile.TarInfo(p);i.size=len(b);t.addfile(i,io.BytesIO(b))'\''' |tar xf -
