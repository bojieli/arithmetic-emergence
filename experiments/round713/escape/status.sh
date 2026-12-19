set -eu
for h in cloudml cloudml4;do
 echo "$h"
 mier-connect ssh "$h" -- 'cd /public-tools/r713 && while read g pid tag;do echo "$tag"; cat "$tag.log"; tail -1 "$tag.txt"; ps -p "$pid" -o pid=,etime=,args= || true; done <pids'
done
