# the character list as one picture: python3 poster.py out.jpg
import sys
from redo import *; import figs
from ch01 import play
from PIL import Image,ImageDraw,ImageFont
figs.BLINK[0]=0
S='stand'; W_='stride'
L=[('jangar','Жангар',dict(hold=SPEAR),dict(F=('at',46,-84),R=(.9,-.5)),0.),('khongor','Хонгор',dict(hold=SWORD),dict(F=(1.35,1.75),R=(1.0,-.52)),.5),('tseej','Алтан Цээж',{},dict(F=('at',22,-34),R=('at',20,-74),over=1),None),('savar','Савар',dict(hold=AXE),dict(F=('at',38,-70),R=(.12,.3)),.12),('sanal','Санал',dict(hold=SPEAR),dict(F=('at',46,-84),R=(.12,.3)),0.),('gumbe','Гүмбэ',dict(rhold=CUP,mood=2),dict(F=(-1.0,.62),R=(.45,2.75)),None),
('mingyan','Минъяан',{},'play',None),('shigshirge','Шигшрэг',{},'cross',None),('shavdal','Агай Шавдал',{},'clasp',None),('gerenzel','Гэрэнзэл',{},dict(F=('at',24,-34),R=(.75,1.7)),None),('mother','Хонгорын ээж',{},'pray',None),('wife2','Шовшуурын ээж',{},'clasp',None),
('folkw','Гэрлэсэн эмэгтэй',dict(mood=2),'hips',None),('girl','Охин',dict(rhold=CUP),dict(F=(.35,1.1),R=(.65,1.5)),None),('singer','Жангарч',{},'play',None),('elder','Өвгөн',{},'back',None),('kinnis','Хар Киннис',dict(hold=SWORD),dict(F=(1.35,1.75),R=(.12,.3)),.5),('shar','Шар Гүргүү',{},dict(F=(1.2,1.75),R=(1.0,-.52)),None),
('khurmen','Хүрмэн хаан',dict(mood=2),'hips',None),('badmin','Бадмин Улаан',{},dict(F=(-1.0,.62),R=(1.0,2.2)),None),('foe','Дайсны баатар',dict(hold=SPEAR),dict(F=('at',46,-84),R=(.12,.3)),0.),('boyj','Бяцхан Жангар',{},'raiseF',None),('boyk','Бяцхан Хонгор',{},dict(F=(-1.0,-1.9),R=(1.0,1.9)),None),('boy2','Шовшуур',{},'hips',None)]
def row(r):
    f=Fr(PH); f.cam=(960,425,1.); f.b(bg('#c8b890','#e8d8b0'),0,0)
    for i,(n,_,a,p,it) in enumerate(L[r*6:r*6+6]):
        x=165+i*318
        if p=='play': play(f,Fig(n,1.4,1,'sit',4,**a),x-6,620,.4)
        else: Fig(n,1.4,1,S,**a).at(f,x-(20 if a.get('hold') else 0),712,None,.5,p,it=it,rit=0. if a.get('rhold') else None)
    im=Image.fromarray(f.im[:800]); d=ImageDraw.Draw(im); F_=ImageFont.truetype('Forum.ttf',36)
    for i,q in enumerate(L[r*6:r*6+6]): d.text((165+i*318,762),q[1],font=F_,fill='#3a1a14',anchor='mm')
    return np.array(im)
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(4) as p: Image.fromarray(np.vstack(p.map(row,range(4)))).save(sys.argv[1],quality=86)
