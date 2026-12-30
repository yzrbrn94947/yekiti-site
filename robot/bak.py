import sys,os,re,json,datetime as dt,email.utils
sys.path.insert(0,'robot'); import haber as h, xml.etree.ElementTree as ET
V=h.V; now=dt.datetime.now(dt.timezone.utc); out=[]
F={'Dari':V+'zqroorl-vomx-tpeitpoq','Korean':V+'zprooil-vomx-tpe_tpop','Mandarin':V+'ziroool-vomx-tpemtpoi','Pashto':V+'zorooql-vomx-tpeptpoo','Persian':V+'z_roo_l-vomx-tpevtpo_','Russian':V+'zmroopl-vomx-tpeytpom','Ukrainian':V+'zrrootl-vomx-tpeotpor','Immig':V+'zgvmqyl-vomx-tpe-qvqv','Africa':V+'z-botl-vomx-tpertmq','EastAsia':V+'zobo_l-vomx-tpepvmv','SouthAsia':V+'z_-mqyl-vomx-tpevyvqv','Ukraine':V+'zt_rqyl-vomx-tpekboq_','Americas':V+'zoripl-vomx-tpeptmm','Inside':V+'zkktq_l-vomx-tpejpgqv','Kurdi':V+'zbbqovl-vomx-tpeqtpot',
'ana':'https://www.voanews.com/api/','ana2':'https://www.voanews.com/api/epiqq','GV':'https://globalvoices.org/feed/','GVme':'https://globalvoices.org/-/world/middle-east-north-africa/feed/','GVtr':'https://globalvoices.org/-/world/western-europe/turkey/feed/','GVkurd':'https://globalvoices.org/-/topics/indigenous/feed/','GVturkce':'https://tr.globalvoices.org/feed/','GVku':'https://ku.globalvoices.org/feed/','kedit':'https://editorials.voa.gov/api/'}
for k,u in F.items():
    try:
        r=ET.fromstring(h.cek(u,1,25)); its=r.findall('.//item'); ds=[]
        for i in its:
            try: ds.append((email.utils.parsedate_to_datetime(i.findtext('pubDate')).astimezone(dt.timezone.utc),(i.findtext('title') or '')[:90]))
            except Exception: pass
        ds.sort(reverse=True); out.append([k,len(its),sum((now-d).days<14 for d,_ in ds),sum((now-d).days<30 for d,_ in ds)]+[str(d)[:10]+' '+t for d,t in ds[:4]])
    except Exception as e: out.append([k,repr(e)[:100]])
os.makedirs('bak',exist_ok=True)
json.dump(out,open('bak/akis.json','w'),ensure_ascii=False,indent=0)
for n,u in {'ana':'https://www.voanews.com/','en':'https://www.voanews.com/a/8230073.html','kmr':'https://www.dengeamerika.com/a/8241433.html','ckb':'https://www.dengiamerika.com/a/8241314.html'}.items():
    try: open('bak/%s.txt'%n,'wb').write(h.cek(u,2)[:600000])
    except Exception as e: open('bak/%s.txt'%n,'w').write(repr(e))
