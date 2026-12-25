# the character list as one picture
from film import *
import sys; from PIL import Image,ImageDraw,ImageFont
L=[('jangar','Жангар'),('khongor','Хонгор'),('tseej','Алтан Цээж'),('savar','Савар'),('sanal','Санал'),('gumbe','Гүмбэ'),('mingyan','Минъяан'),('shigshirge','Шигшрэг'),('shavdal','Агай Шавдал'),('gerenzel','Гэрэнзэл'),('mother','Хонгорын ээж'),('wife2','Шовшуурын ээж'),('folkw','Гэрлэсэн эмэгтэй'),('girl','Охин'),('singer','Жангарч'),('elder','Өвгөн'),('shar','Шар Гүргүү'),('kinnis','Хар Киннис'),('khurmen','Хүрмэн хаан'),('badmin','Бадмин Улаан'),('foe','Дайсны баатар'),('boyj','Бяцхан Жангар'),('boyk','Бяцхан Хонгор'),('boy2','Шовшуур')]
if __name__=='__main__':
    R=[]; F_=ImageFont.truetype("Forum.ttf",30)
    for r in range(3):
        f=Fr(PH); f.cam=(960,425,1.); f.b(bg('#c8b890','#e8d8b0'),0,0)
        for i,(n,_) in enumerate(L[r*8:r*8+8]): Man(n,'stand',1.35,front=(.25,.55),rear=(.25,.55)).draw(f,125+i*238,430,1.35,.5)
        im=Image.fromarray(f.im[:760]); d=ImageDraw.Draw(im)
        for i,(_,t) in enumerate(L[r*8:r*8+8]): d.text((125+i*238,715),t,font=F_,fill='#3a1a14',anchor='mm')
        R.append(np.array(im))
    Image.fromarray(np.vstack(R)).save(sys.argv[1] if len(sys.argv)>1 else 'characters.jpg',quality=88)
