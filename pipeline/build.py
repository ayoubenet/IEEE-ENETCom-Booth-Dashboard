"""Assemble la page finale : injecte data.json et assets.json dans template.html -> ../index.html"""
import json,os
t=open('template.html',encoding='utf-8').read()
d=json.dumps(json.load(open('data.json',encoding='utf-8')),ensure_ascii=False).replace('</','<\\/')
a=json.dumps(json.load(open('assets.json')))
open('../index.html','w',encoding='utf-8').write(t.replace('/*DATA*/null',d).replace('/*ASSETS*/null',a))
print('index.html :',os.path.getsize('../index.html')//1024,'Ko')
