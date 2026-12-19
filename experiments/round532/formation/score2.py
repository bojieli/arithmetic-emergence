from pathlib import Path
from qscore import estimate
from fixed import adjust,new_constant
from score import *
s=Path('score.py').read_text()
s=s[s.index('def row('):s.index("if __name__")]
s=s.replace('    for model,w in zip(models,preds):','''    est=estimate(y,b)
    preds.extend([new_constant,est['force'],est['joint'],*(adjust(k,est[k]) for k in ('joint','central','inner','outer'))])
    for model,w in zip(models,preds):''')
models=models+['new_constant','force','joint','fit_joint','central','inner','outer']
exec(s)
evaluate(Path('test'),'scores2.csv')
