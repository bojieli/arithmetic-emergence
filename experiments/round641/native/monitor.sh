for i in {1..20}; do
 bash weakraw.sh && python weakcompare.py >weakcompare.txt
 python -c "from pathlib import Path;import numpy as np; assert sorted(len(np.load(f)['measure']) for f in Path('.').glob('weak*_summary.npz'))==[50,50,50]" 2>/dev/null && break
 sleep 70
done
