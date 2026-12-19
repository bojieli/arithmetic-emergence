set -eu
for host in cloudml cloudml2 cloudml3;do (
 case $host in
 cloudml) args="0 pure .005";family=pure;;
 cloudml2) args="2 mixed .005 6 mixed -.005";family=mixed;;
 cloudml3) args="6 pure -.005";family=pure;;
 esac
 mier-connect ssh $host -- 'mkdir -p /public-tools/r526'
 scp -O evolve.cu breath.py reduce.py launch.sh ../../round494/moving/$family.npz $host:/public-tools/r526/
 mier-connect ssh $host -- "cd /public-tools/r526; bash launch.sh $args"
) & done;wait
