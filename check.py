import json, urllib.request, datetime
d=json.load(open('market.json'))
for i in d['items']:
    try:
        req=urllib.request.Request(i['url'],headers={'User-Agent':'Mozilla/5.0'})
        with urllib.request.urlopen(req,timeout=20) as r:
            i['status']='ok' if r.status<400 else 'bad'
    except Exception:
        i['status']='bad'
d['updated']=datetime.date.today().isoformat()
json.dump(d,open('market.json','w'),ensure_ascii=False,indent=1)
print(d['updated'],[(i['name'],i['status']) for i in d['items']])
