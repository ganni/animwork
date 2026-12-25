import sys; from film import *; from multiprocessing import Pool
# id, name, who, cast entry; one tile each: whole figure on the left, portrait on the right
def fig(**k): return k
CAST=[
('zhur','Жур',fig(hd=ZHUR(),c='#6a4a34',pat=None,sash=UMB,R=(52,-150),held=staff(-1.2,40)),.74,'#4a3a5a'),
('geser','Гэсэр хаан',fig(hd=GES(),c=CINN,arm_=True,cape=ORP,R=(56,-172),held=sword(-1.1,120)),1,'#1c2c5a'),
('geserhome','Гэсэр, гэртээ',fig(hd=GES(hat='kegul',op=.9,mood=.1),c=CINN,sash=ORP),1,'#5a2a1c'),
('tsas','Цас Чихэр',fig(hd=TSAS(),c=LAPIS,arm_=True,sash=CONCH,cape=AZUR,R=(56,-178),held=spear(-1.35,130,120,CONCH)),1.03,'#2a4a6a'),
('shuumar','Шуумар',fig(hd=SHUUM(),c=MALA,sash=ORP,R=(56,-150),held=spear(-1.25,120,110)),1,'#1a4030'),
('nanchun','Нанчүн',fig(hd=NANCH(),c=VIOL,arm_=True,sash=TURQ,R=(58,-170),held=bow(0,.9,arrow=False)),.95,'#3a2458'),
('butach','Бутач',fig(hd=BUTA(),c='#4a1a14',sash=ORP,R=(58,-160),held=ladle() if 'ladle' in globals() else None),1,'#5a1c10'),
('tsoton','Цотон ноён',fig(hd=TSOTON(),c=DVIO,pat='lat',sash=ORP,lean=.1,rh='fist'),.96,'#4a4020'),
('mother','Амаржил',fig(hd=MOM(),c=MALA,pat='dot',sash=UMB),.92,'#4a3428'),
('senlong','Сэнлонг',fig(hd=SENL(),c='#6a4a34',pat=None,sash=UMB),.97,'#3a4038'),
('motherold','Амаржил, хожим',fig(hd=MOMO(mood=.9),c='#4a5a4a',pat=None,sash=UMB,lean=.16,R=(52,-130),held=staff(-1.45,30)),.88,'#3a3a44'),
('rogmogirl','Рогмо гуа, охин',fig(hd=ROGMOG(),c=CINN,pat='flower',sash=TURQ),.94,'#24506a'),
('rogmo','Рогмо гуа, хатан',fig(hd=ROGMO(),c=CINN,pat='flower',sash=ORP),.94,'#1c3a5a'),
('arlan','Арлан гуа',fig(hd=ARLAN(),c=MALA,pat='flower',sash=CORAL,R=(40,-158),rh='open',held=bowl()),.95,'#5a3a30'),
('aju','Ажу мэргэн',fig(hd=AJU(),c=TURQ,pat='wave',sash=CORAL,R=(60,-170),held=bow(0,1.,.0,False)),.97,'#143a54'),
('gune','Гүнэ гуа',fig(hd=GUNE(),c=JADE,pat='flower',sash=CINN,shawl=PINK),.9,'#6a3040'),
('sisters','Гурван эгч',fig(hd=DAG(),c=AZUR,sash=CORAL,shawl=CORAL,R=(40,-190),rh='open'),.94,'#4a2a5a'),
('khurmast','Хурмаст тэнгэр',fig(hd=KHOR(),c=LAPIS,shawl=JADE,sash=CINN),1,'#6a4a1a'),
('gonma','Гонма хаан',fig(hd=GONMA(),c=ORP,sash=CINN),.97,'#5a1c1c'),
('white','Цагаан гэрт хаан',fig(hd=WHITE(),c=CONCH,sash=LAPIS),.98,'#38304a'),
('cave','Бар',fig(hd=CAVE(),c='#e0902a',pat='tiger',sash=CINN),1,'#3a2a5a'),
('lovsgaa','Ловсгаа, лам дүрээр',fig(hd=LAMA(),c=ORP,pat='lat',sash=CINN,R=(40,-150),rh='open',held=bowl()),1,'#1c3a34')]
def tile(a):
    id_,nm,kw,k,bg=a; W0=1.
    g=G(); g.f(rect(0,0,1920,1080),mix(bg,'#0a0610',.45)); g.halo(1240,560,760,bg,.9); g.halo(430,640,460,mix(bg,GOLD,.3),.5); g.lx,g.ly=1240,300
    big=dict(kw); hd={**kw['hd']}
    y=1080+{'rogmo':1250,'hawk':1100}.get(id_,1150); y+= 90 if id_=='rogmo' else 0
    for q in('held','cape'): big.pop(q,None)
    [big.pop(q,None) for q in('R','rh')]; big.update(lean=0.); s_=8.4 if id_!='rogmo' else 6.6; hy=590 if id_!='rogmo' else 730
    man(g,1230,hy+249*s_,s_,1,**big)
    man(g,390,1010,2.85*k,1,**kw)
    im=g.develop(); return id_,im
if __name__=='__main__':
    ids=sys.argv[1].split(',') if len(sys.argv)>1 else None; L=[c for c in CAST if not ids or c[0] in ids]
    os.makedirs('board/cast',exist_ok=True) if 'os' in globals() else None
    for i,c in enumerate(L): _,im=tile(c); cv2.imwrite(f'st/cast_{c[0]}.jpg',im[...,::-1],[1,92])
