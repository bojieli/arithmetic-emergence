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
for h in cloudml cloudml3 cloudml4 cloudml5;do
 (pull "$h" 669 round669/rotation;pull "$h" 678 round678/rotation;pull "$h" 681 round681/rotation)&
done
pull cloudml2 669 round669/rotation &
wait
for d in round669/rotation round678/rotation round681/rotation;do
 cd "$root/$d";wc -l *_.05.txt;../../round408/clocks/.venv/bin/python score.py >results.log;tail -3 results.log
done
