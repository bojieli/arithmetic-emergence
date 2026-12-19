set -eu
get(){
 mier-connect ssh "$1" -- "cd /public-tools/r748$2 && for f in *_240.txt;do if test -f \"\$f\";then echo \"\$f\";echo \"\${f%.txt}.log\";fi;done|tar cf - -T -" |tar xf - -C "$2"
}
get cloudml mixed &
get cloudml2 pure &
get cloudml3 rotor &
get cloudml4 rcompact &
wait
