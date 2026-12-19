set -eu
COPYFILE_DISABLE=1 tar cf - queued.sh planextra | mier-connect ssh cloudml -- 'cd /dev/shm/arithmetic-r1098 && tar xkf - && while read i name pid;do nohup sh queued.sh "$i" "$name" "$pid" </dev/null >"$name.queue" 2>&1 & echo "$i $name $!" >>extra; done <pids;cat extra'
