set -eu
deadline=$(python3 -c 'import datetime;print(int(datetime.datetime(2026,12,13,23,44,tzinfo=datetime.timezone.utc).timestamp()))')
while ! test -s ../motion/finehalf.bin;do if [ $(date +%s) -ge "$deadline" ];then exit 1;fi;sleep 5;done
for key in original spectral;do 
 if test -s "$key.bin";then continue;fi
 LIMIT=$((deadline-$(date +%s)));if [ $LIMIT -lt 30 ];then exit 1;fi;export LIMIT;date -u;echo "$key";sh launch.sh "$key"
done
python3 score.py
