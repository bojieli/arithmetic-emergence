set -eu
for spec in cloudml:642 cloudml2:642 cloudml3:642 cloudml4:642 cloudml:644 cloudml3:644 cloudml4:644 cloudml3:632 cloudml4:632 cloudml3:633 cloudml4:636 cloudml5:636;do
 h=${spec%:*};r=${spec#*:};d=data/$r/$h;mkdir -p "$d"
 if [ "$r" -lt 640 ];then
 scp -O ../../round632/lines/analyse.py "$h:/public-tools/r$r/"
 mier-connect ssh "$h" -- "cd /public-tools/r$r && export PYTHONPATH=/public-tools/r488/py OPENBLAS_NUM_THREADS=1 && python3 analyse.py *_.*.bin && wc -c *_.*.bin" >"$d/analysis.log"
 scp -O "$h:/public-tools/r$r/*.dat" "$d/"
 else
 mier-connect ssh "$h" -- "cd /public-tools/r$r && wc -c *.raw" >"$d/analysis.log"
 fi
 scp -O "$h:/public-tools/r$r/*.txt" "$d/"
done
