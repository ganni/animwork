# close-ups of every face, with names
import sys
from film import *; from poster import L; from PIL import Image,ImageDraw,ImageFont
if __name__=='__main__':
    R=[]; F_=ImageFont.truetype('Forum.ttf',32)
    for r in range(3):
        f=Fr(PH); f.cam=(960,425,1.); f.b(bg('#c8b890','#e8d8b0'),0,0)
        for i,(n,*_) in enumerate(L[r*8:r*8+8]):
            o=Man(n,'stand',2.3); f.b(o.o['head'],122+i*239,430,2.3)
        h=(625,720,560)[r]; im=Image.fromarray(f.im[20:20+h]); d=ImageDraw.Draw(im)
        for i,(_,t,*_x) in enumerate(L[r*8:r*8+8]): d.text((122+i*239,h-32),t,font=F_,fill='#3a1a14',anchor='mm')
        R.append(np.array(im))
    Image.fromarray(np.vstack(R)).save(sys.argv[1] if len(sys.argv)>1 else 'faces.jpg',quality=90)
