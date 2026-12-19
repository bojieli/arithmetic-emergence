set -eu
mier-connect ssh cloudml3 -- 'cd /public-tools/r840 && for g in 0 2;do if [ "$g" = 0 ];then job=l200;else job=m200;fi; nohup sh -c "while ! grep -q DONE gpu$g.log;do sleep 10;done;sh worker.sh $g full $job .04" </dev/null >extra$g.log 2>&1 & echo "$g $! $job";done'
