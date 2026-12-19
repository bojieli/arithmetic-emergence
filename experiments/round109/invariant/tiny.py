from wide import trial,ProcessPoolExecutor,json,Path
if __name__=='__main__':
 jobs=[(a,b,1,e,'.001',100)for b in [2,1]for e in ['0.01','0.02','0.04','0.1','0.2','1','2','4','10','-10']for a in [0,1,2]]
 jobs +=[(a,b,1,e,'.001',100) for a,b in [(-1,2),(0,-1)] for e in ['0.01','0.02','0.04','0.1','0.2']]
 with ProcessPoolExecutor(4) as pool:Path('tiny.json').write_text(json.dumps(list(pool.map(trial,jobs)),indent=1))
