set -eu
missing=$(mier-connect ssh cloudml 'cd /public-tools/r519; ls *_1_0.*_*.npz|grep -v "^p_\|^g_"'|while read f;do if ! [ -s "$f" ];then echo "$f"; fi;done|tr '\n' ' ')
mier-connect ssh cloudml "cd /public-tools/r519;tar -cf - *.log $missing"|tar -xf -
