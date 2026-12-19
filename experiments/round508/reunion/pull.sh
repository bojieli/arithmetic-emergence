set -e
mier-connect ssh cloudml 'cd /public-tools/r508; tar -cf - *.npz r*.log'|tar -xf -
