set -eu
deadline=$(python3 -c 'import datetime;print(int(datetime.datetime(2026,12,14,3,24,tzinfo=datetime.timezone.utc).timestamp()))')
while ! test -s ../../round184/dipole/large.bin;do if [ $(date +%s) -ge "$deadline" ];then exit 1;fi;sleep 5;done
LIMIT=$((deadline-$(date +%s)));if [ $LIMIT -lt 30 ];then exit 1;fi;export LIMIT;date -u
sh launch.sh matched
python3 score.py
python3 evaluate.py
sh verify.sh
