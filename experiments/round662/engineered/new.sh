set -eu
root=$(cd ../..;pwd)
pull () {
 host=$1;r=$2;dir=$3
 cd "$root/$dir"
 mier-connect ssh "$host" -- "cd /public-tools/r$r && python3 -c 'import glob,tarfile,io,sys
with tarfile.open(fileobj=sys.stdout.buffer,mode=\"w|\") as t:
 for p in glob.glob(\"*_.0*.txt\"):
  b=open(p,\"rb\").read()
  b=b[:b.rfind(b\"\\n\")+1]
  if not b:continue
  i=tarfile.TarInfo(p);i.size=len(b);t.addfile(i,io.BytesIO(b))'" |tar xf -
}
for h in cloudml cloudml2 cloudml3 cloudml4 cloudml5;do pull "$h" 706 round706/refine &done
for h in cloudml2 cloudml3 cloudml5;do pull "$h" 704 round704/full &done
wait
wc -l "$root"/round70{4/full,6/refine}/*.txt
