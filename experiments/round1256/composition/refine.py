from pathlib import Path
src=Path('run.py').read_text()
src=src[:src.index('def jobs():')]+'''def jobs():
 for s in (1,-1,0):yield '12',.25,360 if s else 0,s,3072 if s else 3104
'''+src[src.index("if __name__"):].replace('ThreadPoolExecutor(4)','ThreadPoolExecutor(3)')
exec(src)
