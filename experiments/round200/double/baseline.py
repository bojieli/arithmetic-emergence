import shutil,tempfile,subprocess,sys
with tempfile.TemporaryDirectory()as d:
 for f in ['inputs.gz','fit.py','predict.cpp','tile.inc','baseline/blind.py','baseline/decode.cpp']:shutil.copy(f,d)
 subprocess.run([sys.executable,'blind.py'],cwd=d,check=True)
 shutil.copy(d+'/predictions.json','baseline.json')
