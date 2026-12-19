set -eu
deadline=$(python3 -c 'import datetime;print(int(datetime.datetime(2026,12,14,3,24,tzinfo=datetime.timezone.utc).timestamp()))')
while ! test -s ../../round180/dressed/local.bin;do if [ $(date +%s) -ge "$deadline" ];then exit 1;fi;sleep 5;done
for key in main large small reverse half;do
 if test -s "$key.bin";then continue;fi
 LIMIT=$((deadline-$(date +%s)));if [ $LIMIT -lt 30 ];then exit 1;fi;export LIMIT;date -u;echo "$key";sh launch.sh "$key"
done
python3 analyze.py
