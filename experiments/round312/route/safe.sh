set -eu
deadline=$(python3 -c 'import datetime;print(int(datetime.datetime(2026,12,14,5,24,tzinfo=datetime.timezone.utc).timestamp()))')
while ! test -s ../../round254/frequency/fine.bin;do if [ $(date +%s) -ge "$deadline" ];then exit 1;fi;sleep 10;done
for f in protocol code;do shasum -a 256 -c "$f.sha256";done
for key in d2 wide d3;do
 python3 detached.py R312 "$key"
 python3 score.py "$key"
done
