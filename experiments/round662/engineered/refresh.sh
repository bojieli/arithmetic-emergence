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
for h in cloudml4 cloudml5;do pull "$h" 672 round672/late &done
for h in cloudml2 cloudml5;do pull "$h" 657 round657/leak &done
for h in cloudml2 cloudml3 cloudml4;do pull "$h" 662 round662/engineered &done
pull cloudml 661 round661/gaussian &
for h in cloudml3 cloudml4;do pull "$h" 664 round664/refine &done
wait
for d in round657/leak round661/gaussian round662/engineered round664/refine round672/late;do
 cd "$root/$d";../../round408/clocks/.venv/bin/python score.py >results.log;cat results.log
done
