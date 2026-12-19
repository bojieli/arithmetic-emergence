cd ~/arithmetic-emergence/round408/clocks; rm -rf new; mkdir -p new/c2 new/cl
ssh cloudml2 'cd /tmp/c408 && tar cf - n*_T*.json n*_T*.dat cell_* verify_*.txt driver.log 2>/dev/null' | tar xf - -C new/c2
ssh cloudml 'cd /public-tools/c408 && tar cf - n*_T*.json n*_T*.dat cell_* driver?.log 2>/dev/null' | tar xf - -C new/cl
.venv/bin/python score408.py new_scores.csv new/c2 new/cl >/dev/null
cat legacy_scores.csv > all_scores.csv; tail -n +2 new_scores.csv >> all_scores.csv
ls new/c2 new/cl | grep done | sed 's/cell_//;s/_T420.done//'
