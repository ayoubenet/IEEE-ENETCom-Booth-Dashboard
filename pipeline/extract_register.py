"""Lit le registre SB_Activities_2026.xlsx (sb.xlsx) et produit events.json (événements uniques par lien vTools)."""
import openpyxl,json,re
wb=openpyxl.load_workbook('sb.xlsx',data_only=True)
ev={}
for u in ['CASS','EMBS','IAS','IES-PES','CS','RAS','WIE']:
    for r in list(wb[u].iter_rows(values_only=True))[1:]:
        if not r or not r[0]: continue
        name,cat,desc,link=[(str(x).strip() if x else '') for x in r[:4]]
        social=str(r[4]).strip() if len(r)>4 and r[4] else ''
        m=re.search(r'/m/(\d+)',link); key=m.group(1) if m else name.lower()
        e=ev.setdefault(key,dict(name=name,cat=cat,desc=desc,link=link,social=social,units=[]))
        e['units'].append(u)
        if len(desc)>len(e['desc']): e['desc']=desc
        if not e['cat'] and cat: e['cat']=cat
json.dump(ev,open('events.json','w'),ensure_ascii=False,indent=1)
print(len(ev),'événements uniques')
