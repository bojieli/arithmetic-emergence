set -eu
for tag in pure mixed;do
 h=cloudml4; if [ "$tag" = mixed ];then h=cloudml3;fi
 mkdir -p "$tag"
 mier-connect ssh "$h" -- 'cd /public-tools/r845 && find . -name "*240.txt" -o -name "*240.log"|tar cf - -T -'|tar xf - -C "$tag"
done
