import json,re
d=json.load(open('data.json'))
fix={'540747':'IEEE EMBS x RAS School Outreach','555526':'Online Session: Growth Mindset','545259':'Ramadhan Session: AI in Healthcare',
'543908':'Ramadhan Session: From Sensors to Decisions, AI & Robotics in Industrial Automation','584224':'TSYP 14: RAS Challenge Infosession',
'580313':'AI Bootcamp: 1st Session','581542':'AI Bootcamp: 2nd Session','582358':'AI Bootcamp: 3rd Session','582998':'AI Bootcamp: The Competition'}
for e in d['events']:
    if e['id'] in fix: e['name']=fix[e['id']]
    e['name']=re.sub(r'(\S):(\S)',r'\1: \2',e['name'])
for u in d['units']:
    if u['id']=='iespes': u['members']='19 · 36'; u['mlab']='IES · PES members'
json.dump(d,open('data.json','w'),ensure_ascii=False)
print([e['name'] for e in d['events'] if e['id'] in ('553347','555525')])
