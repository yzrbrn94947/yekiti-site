import sys,json,os,io,re,time,urllib.parse
sys.path.insert(0,'robot'); import haber as h
from PIL import Image,ImageDraw
h.UA='YekitiHaber/1.0 (https://yzrbrn94947.github.io/yekiti-site/; yekitidestek@gmail.com)'
Q={'mardin':'Mardin old city view','diyarbakir':'Diyarbakır city walls Sur','van':'Van city lake Turkey','erbil':'Erbil citadel city','suleymaniye':'Sulaymaniyah city view','duhok':'Duhok city Kurdistan','kerkuk':'Kirkuk city citadel','koya':'Koya Koy Sanjaq Kurdistan','lales':'Lalish temple Yazidi','kamisli':'Qamishli city street','kobani':'Kobani city','afrin':'Afrin Syria town','haseke':'Al-Hasakah city','halep':'Aleppo citadel city','sam':'Damascus city view','suriye':'Syria street market 2025','bagdat':'Baghdad city Tigris','musul':'Mosul old city Tigris','basra':'Basra Shatt al-Arab port','tahran':'Tehran city skyline','evin':'Evin prison','iran':'Iran street winter Tehran','kabil':'Kabul city view','afgan':'Afghanistan village','afganpazar':'Kabul market bazaar','ankara':'Grand National Assembly of Turkey building','istanbul':'Istanbul Bosphorus skyline','kiev':'Kyiv city view','moskova':'Moscow Kremlin river','washington':'White House Washington north','kongre':'United States Capitol building','newyork':'New York skyline Manhattan','bm':'United Nations headquarters New York flags','gazze':'Gaza city rubble 2024','pekin':'Beijing Tiananmen','hongkong':'Hong Kong skyline harbour','kore':'Pyongyang city','seul':'Seoul city skyline','londra':'Palace of Westminster','bruksel':'European Commission Berlaymont flags','kuba':'Havana Malecon city',
'pazar':'bazaar vegetables stall Kurdistan','para':'Syrian pound banknotes','petrol':'oil field pump jack Iraq','elektrik':'power lines pylons evening','hastane':'hospital corridor','okul':'empty classroom desks','cip':'silicon wafer semiconductor','bilgisayar':'computer keyboard code screen dark','muzik':'tanbur saz instrument','spor':'football stadium pitch empty','kar':'snow covered mountain road village Turkey','kuraklik':'cracked dry earth drought','sel':'flood street water','mahkeme':'courtroom gavel justice scales statue','hapis':'prison fence barbed wire','tir':'trucks border crossing queue','kamp':'refugee camp tents Iraq','kilise':'church Iraq Kurdistan','cami':'mosque Erbil','gazete':'newspapers stack press','tarla':'wheat field Mesopotamia harvest','gemi':'oil tanker ship sea','ucak':'airport runway airplane sunset'}
os.makedirs('bak',exist_ok=True); M={}
IYI=re.compile(r'^(cc0|public domain|pd|cc by( |-sa )[\d.]+|cc by-sa|cc by [\d.]+)',re.I)
for k,q in Q.items():
    try:
        u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode({'action':'query','format':'json','generator':'search','gsrsearch':q+' filetype:bitmap','gsrnamespace':6,'gsrlimit':40,'prop':'imageinfo','iiprop':'url|extmetadata|size|mime','iiurlwidth':330})
        h.urllib.request  # ayni modul
        r=h.urllib.request.Request(u,headers={'User-Agent':h.UA}); j=json.load(h.urllib.request.urlopen(r,timeout=40))
        L=[]
        for p in sorted(j.get('query',{}).get('pages',{}).values(),key=lambda p:p['index']):
            i=p['imageinfo'][0]; e=i.get('extmetadata',{}); g=lambda a:h.temiz(str(e.get(a,{}).get('value','')))
            if i['mime']!='image/jpeg' or i['width']<1200 or not 1.25<=i['width']/i['height']<=2.1 or not IYI.match(g('LicenseShortName')): continue
            L.append({'t':p['title'],'lis':g('LicenseShortName'),'lu':g('LicenseUrl'),'yazar':g('Artist')[:90],'tarih':g('DateTimeOriginal')[:20],'sayfa':i['descriptionurl'],'kucuk':i['thumburl'],'w':i['width'],'h':i['height']})
            if len(L)==8: break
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
