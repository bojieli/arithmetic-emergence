set -eu
mkdir -p data
ssh cloudml2 'cd /public-tools/r511; cat log' >run.log
python3 - <<'PY'
import subprocess,os
need=['s'+line.split()[-1] for line in open('run.log') if line.startswith('done ') and not os.path.exists('data/s'+line.split()[-1])]
if need:
    raw=subprocess.check_output(['ssh','cloudml2','cd /public-tools/r511; tar cf - '+' '.join(need)])
    subprocess.run(['tar','xf','-','-C','data'],input=raw,check=True)
PY
