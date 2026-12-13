from PIL import Image
im=Image.open('poster.png').convert('RGB')
s=3024/1623
C={
'hero':(1140,372,1572,645),
'p_cstam':(52,985,538,1225),'p_ieeeday':(567,985,1053,1225),'p_opening':(1082,985,1568,1225),'p_xtreme':(52,1330,538,1540),
'b_coorg':(75,1662,550,1888),'b_avg':(572,1662,1045,1888),'b_partners':(1068,1662,1543,1888),
'l_cs':(508,575,632,645),'l_wie':(658,570,782,650),'l_cas':(808,575,932,650),'l_ras':(958,575,1082,645),
'l_ias':(508,775,632,830),'l_iespes':(660,770,932,840),'l_embs':(958,770,1082,835),'l_sb':(1150,720,1300,900),
'j_solarize':(48,2030,312,2140),'j_aero':(345,1995,600,2135),'j_enetc':(630,1980,915,2135),'j_besbes':(945,1970,1210,2125),
}
for k,(a,b,c,d) in C.items():
    im.crop((int(a*s),int(b*s),int(c*s),int(d*s))).save(f'img/{k}.png')
# contact sheet
ims=[Image.open(f'img/{k}.png') for k in C]
W=1400; x=y=0; rowh=0; sheet=Image.new('RGB',(W,1500),'white')
for k,i in zip(C,ims):
    i=i.copy(); i.thumbnail((330,200))
    if x+i.width>W: x=0;y+=rowh+10;rowh=0
    sheet.paste(i,(x,y)); x+=i.width+10; rowh=max(rowh,i.height)
sheet.crop((0,0,W,y+rowh)).save('sheet1.png')
