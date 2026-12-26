# storyboard/moods.jpg: the same faces in six moods
from redo import *; from PIL import Image,ImageDraw,ImageFont
if __name__=='__main__':
    C=[('jangar','Жангар'),('khongor','Хонгор'),('gumbe','Гүмбэ'),('savar','Савар'),('shavdal','Агай Шавдал')]; M=[(0,'calm'),(5,'grave'),(1,'angry'),(-1,'sad'),(3,'afraid'),(2,'laughing')]; F_=ImageFont.truetype('Forum.ttf',34); R=[]
    for i,(n,t) in enumerate(C):
        a=Fig(n,2.15,1,'ride'); f=Fr(PH); f.cam=(960,425,1.); f.b(bg('#c8b890','#e8d8b0'),0,0)
        for j,(m,_) in enumerate(M): a.draw(f,370+j*280,650,None,1.,dict(F=('at',18,-60),R=(.2,.4)),mood=m,blink=False)
        im=Image.fromarray(f.im[95:560].copy()); d=ImageDraw.Draw(im); d.text((28,250),t,font=F_,fill='#3a1a14',anchor='lm'); R.append(np.array(im))
    h=Image.fromarray(R[0][:64].copy()); g=Fr(PH); g.cam=(960,425,1.); g.b(bg('#c8b890','#e8d8b0'),0,0); h=Image.fromarray(g.im[:60].copy()); d=ImageDraw.Draw(h); [d.text((370+j*280,34),t,font=F_,fill='#8a2a20',anchor='mm') for j,(_,t) in enumerate(M)]
    Image.fromarray(np.vstack([np.array(h)]+R)).save('storyboard/moods.jpg',quality=86)
