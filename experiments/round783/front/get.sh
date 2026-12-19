set -eu
fetch(){
 host=$1;r=$2
 mkdir -p "$r"
 (cd "$r"; mier-connect ssh "$host" -- "cd /public-tools/r$r && python3 -c 'import glob,tarfile,io,sys
with tarfile.open(fileobj=sys.stdout.buffer,mode=\"w|\") as t:
 for p in glob.glob(\"*_760_2.*\"):
  b=open(p,\"rb\").read()
  b=b[:b.rfind(b\"\\n\")+1]
  if not b:continue
  i=tarfile.TarInfo(p.split(\"_760_\")[0]+\".txt\");i.size=len(b);t.addfile(i,io.BytesIO(b))'" |tar xf -)
}
fetch cloudml2 771 &
fetch cloudml3 770 &
fetch cloudml5 770 &
fetch cloudml4 775 &
wait
