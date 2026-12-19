from pathlib import Path
source=Path('../../round1003/screen/setup.py').read_text()
source=source.replace('np.load("chi.npy")','np.load("../../round1003/screen/chi.npy")')
source=source.replace('n=round(rad*d)','chi-=chi.mean(axis=1,keepdims=True)\nn=round(rad*d)')
exec(source)
