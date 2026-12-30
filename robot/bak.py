import sys,json,os,io,re,time,urllib.parse
sys.path.insert(0,'robot'); import haber as h
from PIL import Image,ImageDraw
h.UA='YekitiHaber/1.0 (https://yzrbrn94947.github.io/yekiti-site/; yekitidestek@gmail.com)'
Q={'mardin':'Mardin city|Mardin','diyarbakir':'Diyarbakır walls|Diyarbakır city','van':'Van city Turkey|Lake Van','suleymaniye':'Sulaymaniyah|Slemani city','duhok':'Duhok|Dohuk city','kerkuk':'Kirkuk citadel|Kirkuk','lales':'Lalish','kamisli':'Qamishli|Al-Qamishli','kobani':'Kobani|Kobanî','afrin':'Afrin Syria|Afrin','haseke':'Al-Hasakah|Hasakah','halep':'Aleppo citadel|Aleppo street|Aleppo','sam':'Damascus panorama|Damascus','suriye':'Syria market|Souq Syria','bagdat':'Baghdad Tigris|Baghdad city','tahran':'Tehran skyline|Tehran city','evin':'Evin Tehran|Evin','iran':'Tehran street|Tehran bazaar','kabil':'Kabul city|Kabul','afgan':'Afghanistan village|Bamyan','afganpazar':'Kabul bazaar|Kabul market','istanbul':'Istanbul Bosphorus|Istanbul skyline','kiev':'Kyiv Maidan|Kyiv panorama','washington':'White House Washington|White House','kongre':'United States Capitol','newyork':'Manhattan skyline|New York skyline','gazze':'Gaza Strip|Gaza city','hongkong':'Hong Kong skyline|Victoria Harbour','kore':'Pyongyang','londra':'Palace of Westminster','bruksel':'Berlaymont','kuba':'Havana Malecón|Havana',
'pazar':'vegetable market Erbil|Erbil bazaar|bazaar Kurdistan','para':'Iraqi dinar|banknotes','petrol':'pumpjack|oil field','elektrik':'electricity pylons|power lines sunset','hastane':'hospital corridor|hospital ward','bilgisayar':'computer keyboard|computer code screen','muzik':'saz instrument|baglama','spor':'football stadium grass|football pitch','kar':'snow village Turkey|snow mountain Turkey|snow road mountain','sel':'flooded street','mahkeme':'gavel|courtroom','hapis':'barbed wire fence|prison','tir':'trucks border|lorry queue','kamp':'refugee camp Iraq|refugee camp tents','kilise':'church Iraq|Ankawa','gazete':'newspapers','tarla':'wheat field','gemi':'oil tanker','ucak':'airplane landing sunset|airport'}
HATA=[]; os.makedirs('bak',exist_ok=True); M=json.load(open('bak/meta.json')); M={k:v for k,v in M.items() if isinstance(v,list) and v}
IYI=re.compile(r'^(cc0|public domain|pd|cc by( |-sa )[\d.]+|cc by-sa|cc by [\d.]+)',re.I)
BAS=time.time()
for k,q in Q.items():
    if k in M or time.time()-BAS>660: continue
    time.sleep(8)
    try:
      L=[]
      for sq in q.split('|'):
        if len(L)>=8: break
        u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode({'action':'query','format':'json','generator':'search','gsrsearch':'filetype:bitmap '+sq,'gsrnamespace':6,'gsrlimit':50,'prop':'imageinfo','iiprop':'url|extmetadata|size|mime','iiurlwidth':330})
        h.urllib.request  # ayni modul
        r=h.urllib.request.Request(u,headers={'User-Agent':h.UA}); j={}
        for de in range(2):
            try: j=json.load(h.urllib.request.urlopen(r,timeout=40))
            except Exception as e: j={'error':repr(e)[:100]}
            if 'query' in j: break
            HATA.append([k,sq,str(j)[:200]]); time.sleep(20)
        time.sleep(1)
        for p in sorted(j.get('query',{}).get('pages',{}).values(),key=lambda p:p['index']):
            i=p['imageinfo'][0]; e=i.get('extmetadata',{}); g=lambda a:h.temiz(str(e.get(a,{}).get('value','')))
            if i['mime']!='image/jpeg' or i['width']<1200 or not 1.25<=i['width']/i['height']<=2.1 or not IYI.match(g('LicenseShortName')): continue
            if any(x['t']==p['title'] for x in L): continue
            L.append({'t':p['title'],'lis':g('LicenseShortName'),'lu':g('LicenseUrl'),'yazar':g('Artist')[:90],'tarih':g('DateTimeOriginal')[:20],'sayfa':i['descriptionurl'],'kucuk':i['thumburl'],'w':i['width'],'h':i['height']})
            if len(L)==8: break
      if 1:
        S=Image.new('RGB',(4*330,2*230),(30,30,30)); d=ImageDraw.Draw(S)
        for n,x in enumerate(L):
            try:
                b=h.urllib.request.urlopen(h.urllib.request.Request(x['kucuk'],headers={'User-Agent':h.UA}),timeout=30).read()
                im=Image.open(io.BytesIO(b)).convert('RGB'); im.thumbnail((326,226)); S.paste(im,((n%4)*330+2,(n//4)*230+2))
            except Exception as e: x['hata']=repr(e)[:80]
            d.rectangle([(n%4)*330,(n//4)*230,(n%4)*330+26,(n//4)*230+20],fill=(200,0,0)); d.text(((n%4)*330+8,(n//4)*230+4),str(n),fill=(255,255,255)); time.sleep(.3)
        S.save('bak/%s.jpg'%k,quality=72); M[k]=L
    except Exception as e: M[k]=repr(e)[:150]
json.dump(M,open('bak/meta.json','w'),ensure_ascii=False,indent=0)
json.dump(HATA,open('bak/hata.json','w'),ensure_ascii=False,indent=0)
