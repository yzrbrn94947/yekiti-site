import sys,json,os,io,re,time,glob
sys.path.insert(0,'robot'); import haber as h
from PIL import Image
U='YekitiHaber/1.0 (https://yzrbrn94947.github.io/yekiti-site/; yekitidestek@gmail.com)'
def al(u,n=4):
    for i in range(n):
        try: return h.urllib.request.urlopen(h.urllib.request.Request(u,headers={'User-Agent':U}),timeout=60).read()
        except Exception as e: s=e; time.sleep(6+8*i)
    raise s
def yaz(b,yol,en=800):
    im=Image.open(io.BytesIO(b)).convert('RGB'); im.thumbnail((en,1200),Image.LANCZOS); im.save(yol,quality=78,optimize=True,progressive=True)
S=json.load(open('bak/secilen.json')); O={}; os.makedirs('haber/foto',exist_ok=True); H=[]
for k,L in S.items():
    O[k]=[]
    for n,x in enumerate(L,1):
        f='foto/%s-%d.jpg'%(k,n)
        try:
            if not os.path.exists('haber/'+f): yaz(al(x['kucuk'].replace('/330px-','/960px-')),'haber/'+f); time.sleep(1.5)
            y=re.sub(r'\s+',' ',x['yazar']).strip(); y={'washington':'Matt H. Wade'}.get(k,y) 
            y=re.sub(r' \( ?talk ?\)| at Dutch Wikipedia|^Photograph by | \( ?www.*|^Flickr - | https?:.*| This is a retouched.*| in contract with.*| from (Los Angeles|Paris|Slovenia).*|[\u200e\u200f\u202a-\u202e]','',y).strip()
            O[k].append({'f':f,'a':y+' / Wikimedia, '+x['lis'].replace('Public domain','kamu malı'),'s':x['sayfa'],'t':x['t'][5:]})
        except Exception as e: H.append([k,n,repr(e)[:120]])
json.dump(O,open('haber/foto.json','w'),ensure_ascii=False,indent=0)
try: yaz(al('https://gdb.voanews.com/882a7fad-fde3-473e-d2dd-08df5c41a0c8_w1200_h630.jpg'),'bak/voa1.jpg')
except Exception as e: H.append(repr(e))
json.dump(H,open('bak/hata.json','w'))
