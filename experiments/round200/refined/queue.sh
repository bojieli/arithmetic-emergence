set -eu
deadline=$(python3 -c 'import datetime;print(int(datetime.datetime(2026,12,14,3,24,tzinfo=datetime.timezone.utc).timestamp()))')
while ! test -s ../../round190/matched/matched.bin;do if [ $(date +%s) -ge "$deadline" ];then exit 1;fi;sleep 5;done
for key in coarse middle coarse104 middle104 fine104;do
 if test -s "$key.bin";then continue;fi
 LIMIT=$((deadline-$(date +%s)));if [ $LIMIT -lt 30 ];then exit 1;fi;export LIMIT;date -u;echo "$key";sh launch.sh "$key";python3 analyze.py "$key"
done
python3 analyze.py
