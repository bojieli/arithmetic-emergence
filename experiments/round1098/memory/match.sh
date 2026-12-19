set -eu
COPYFILE_DISABLE=1 tar cf - 1098?.bin pair1 pair-1 pair.sh | mier-connect ssh cloudml -- 'cd /dev/shm/arithmetic-r1098 && tar xkf - && while read i name pid;do seed=$((10981+i/2)); bit=$((1-i%2*2)); nohup sh pair.sh "$i" "$name" "$seed" "$bit" </dev/null >"$name.match" 2>&1 & echo "$i $name $seed $bit $!" >>pairs; done <pids;cat pairs'
