import json,re,datetime
ev=json.load(open('events.json')); vt=json.load(open('vtools.json'))
catmap={'Technical':'Technical','NonTechnical':'Non-technical','Pre U-Stem':'Pre-U STEM','Professional':'Professional','Humanitarian':'Humanitarian'}
unitmap={'CASS':'CAS','EMBS':'EMBS','IAS':'IAS','IES-PES':'IES-PES','CS':'CS','RAS':'RAS','WIE':'WIE'}
drop={"monthly officers meeting","ieee enet'com sb booth at integration day","steps 3.0"}
# participants from SAC report (IEEE + non-IEEE)
part={'580333':42,'582507':42,'582096':40,'583163':42,'584993':91,'584306':58,'584225':46,
'555511':None,'563997':196,'572225':581,'558824':54,'553347':51,'553359':38,'554352':38,
'577718':35,'583301':42,'597777':100,'567603':38,'567183':35,'582251':18,'582288':18,'583627':23,'583639':17,
'584413':121,'593796':110}
def clean(s):
    s=re.sub(r'\s+',' ',s or '').strip()
    return s
out=[]
for k,e in ev.items():
    if k in drop: continue
    cat=e['cat'] or ('Technical' if k=='601439' else '')
    if cat=='Administrative' or not cat: continue
    v=vt.get(k,{})
    d=v.get('date','')
    iso=datetime.datetime.strptime(d,'%d %b %Y').date().isoformat() if d else ''
    loc=v.get('loc','')
    name=clean(e['name']).rstrip('.')
    name=re.sub(r'(?i)^ramadhan','Ramadhan',name)
    if name.isupper(): name=name.title()
    out.append(dict(id=k if k.isdigit() else re.sub(r'\W+','-',k)[:30],name=name,cat=catmap[cat],
        units=[unitmap[u] for u in e['units']],desc=clean(e['desc']),date=iso,loc=loc,
        online=(loc=='Online'),link=e['link'].strip() if e['link'].startswith('http') else '',
        people=part.get(k)))
# SB-level events documented in the award application but not in unit tabs
out.append(dict(id='574024',name="Summer Camp 1.0: Building Future IEEE Leaders",cat='Professional',units=['SB'],
  desc="Two days of professional development, event-planning challenges, pitching and team-building for 50 future officers, organized with IEEE SpaX and the Tunisian Scouts, Chihia Group.",
  date='2026-08-21',loc='Bekalta Camping Center, Mahdia',online=False,link='https://events.vtools.ieee.org/m/574024',people=50))
for e in out:
    if len(e['units'])>=5 or "ENET'Com SB" in e['name'] or 'SB ' in e['name']:
        if 'SB' not in e['units']: e['units'].insert(0,'SB')
out.sort(key=lambda e:(e['date'] or '9999',e['name']))
json.dump(out,open('ev_clean.json','w'),ensure_ascii=False,indent=0)
import collections
print(len(out),collections.Counter(e['cat'] for e in out))
print('online',sum(e['online'] for e in out),'dated',sum(bool(e['date']) for e in out))
print([ (e['name'],e['units']) for e in out if not e['date']])
c=collections.Counter(u for e in out for u in e['units']); print(c)
