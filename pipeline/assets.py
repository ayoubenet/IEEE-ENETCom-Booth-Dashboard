from PIL import Image
import base64,io,json,os
def enc(im,w,q=72,fmt='JPEG'):
    im=im.copy(); 
    if im.width>w: im=im.resize((w,int(im.height*w/im.width)),Image.LANCZOS)
    b=io.BytesIO()
    if fmt=='JPEG': im.convert('RGB').save(b,'JPEG',quality=q,optimize=False,progressive=True)
    else: im.save(b,'PNG')
    return f"data:image/{'jpeg' if fmt=='JPEG' else 'png'};base64,"+base64.b64encode(b.getvalue()).decode()
A={}
def raw(name,crop=None,w=1000):
    im=Image.open(f'raw_{name}.jpg')
    if crop: W,H=im.size; im=im.crop((int(crop[0]*W),int(crop[1]*H),int(crop[2]*W),int(crop[3]*H)))
    A['ph_'+name]=enc(im,w)
raw('cstam',(0,0.08,1,0.86)); raw('t4h',(0,0.1,1,0.8)); raw('whatsnext',(0,0,1,0.85)); raw('iasday',(0,0.2,1,0.82))
raw('robotcar',(0,0,1,0.55)); raw('aiboot',(0,0.15,1,0.92)); raw('anniv',(0,0.08,1,0.9)); raw('feee',(0,0.05,1,0.85))
for k in ['hero','p_cstam','p_ieeeday','p_opening','p_xtreme']:
    A[k]=enc(Image.open(f'img/{k}.png'),1000)
for k in ['l_cs','l_wie','l_cas','l_ras','l_ias','l_iespes','l_embs','l_sb','j_solarize','j_aero','j_enetc','j_besbes']:
    im=Image.open(f'img/{k}.png'); A[k]=enc(im,500,q=85)
json.dump(A,open('assets.json','w'))
print({k:len(v)//1024 for k,v in A.items()}, sum(len(v) for v in A.values())//1024,'KB')
