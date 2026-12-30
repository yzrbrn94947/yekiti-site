import sys,json,os
sys.path.insert(0,'robot'); import haber as h
os.makedirs('bak',exist_ok=True); out=[]
for d,n in (('en',40),('kmr',12),('ckb',8)):
    for x in h.akis_oku(d)[:n]:
        try: x.update(h.sayfa_oku(x)); out.append(x)
        except Exception as e: print(e)
json.dump(out,open('bak/metin.json','w'),ensure_ascii=False,indent=0)
