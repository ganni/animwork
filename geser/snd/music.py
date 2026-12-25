# The music: one cue per scene. python3 music.py -> music.npy
from base import *
# ================= music
# opening
pads([(0,8),(6,8)],.75,D,['i','i'],.26); add(khoomii(38,(6,8,9,8,10,9,8,6),1.35),.6,.40,0,.6); add(horn(38,4.2),.8,.36,0,.5); strum([(3,4),(6,4),(9,4)],.75,D,['i','i','VII'],.42,1); bell(.4,74,.4)
sc('o2',D,'m','i VII VI i',.95,GT,o=-12,mv=.85,st=2,dr=3,puls=1,two=('strings',12,.45)); tune('choir',S['o2'],BEAT['o2'],NB('o2'),D,'m',GT,.30); add(horn(38,3.5),S['o2']+.3,.6,0,.5)
# I
card('x1',D)
sc('a1',D,'M','I IV I V',.50,HV,'flute',12,.36,pad='choir',ar='glass'); sc('a2',D,'M','I vi IV I',.42,HV,'khuur',-12,.55,pad='choir'); [bell(S['a2']+x,m,.38) for x,m in((.6,74),(4.2,69),(8.4,74))]
sc('a3',D,'M','I IV I IV',.30,HV,'flute',0,.34,ar='glass',pat=Q); sc('a4',D,'m','i bII VI v',.62,DM,'low',-24,.7,dr=7,pad='choir'); sc('a5',D,'m','i VI iv v',.36,MR,'khuur',-12,.62); sc('a6',D,'m','i III VII i',.70,GT,'khuur',-12,.72,st=1,dr=2,ar='pluck',two=('strings',12,.3))
# II
card('x2',G+12,'M')
sc('b1',G,'d','i bII i bII',.62,DM,'low',-12,.75,dr=7,pad='choir'); sc('b2',G,'m','i VI iv v',.36,MR,'khuur',0,.62); sc('b3',G,'d','i i bII i',.32,DM,'flute',24,.26,pad='choir',ar='glass',pat=Q); sc('b4',G+12,'M','I vi IV V',.38,HV,'flute',12,.32,ar='pluck',pad='choir')
sc('b5',G+12,'M','I I IV V',.52,JR,'khuur',0,.45,st=1,dr=5); sc('b6',G,'m','i i VI V',.60,JR,'low',0,.6,st=3,dr=2,two=('flute',24,.24)); sc('b7',G,'d','i bII i i',.56,DM,'low',-12,.7,dr=6,pad='choir'); sc('b8',G+12,'M','I IV V I',.58,JR,'flute',12,.36,st=2,dr=5)
sc('b9',G,'m','i VII VI VII',.62,JR,'khuur',0,.52,st=3,dr=3); sc('b10',G+12,'M','vi IV I V',.36,GT,'khuur',-12,.66,ar='glass',pat=Q)
# III
card('x3',A)
sc('c1',A,'m','i VI III VII',.44,RG,'khuur',0,.62,ar='pluck'); sc('c2',A,'m','i VII VI VII',.74,JR,'khuur',0,.55,st=2,dr=3,two=('strings',12,.35)); sc('c3',A,'m','i iv VI VII',.66,GT,'flute',12,.30,ar='glass',dr=2,pad='choir'); sc('c4',A,'m','VI III iv i',.32,RG,'khuur',0,.66,ar='felt',pat=Q)
sc('c5',A,'m','i VII III VII',.90,RD,'khuur',0,.68,st=2,dr=3,puls=1,two=('strings',12,.38)); sc('c6',A,'m','i VI III VII',.56,RG,'flute',12,.34,st=1,dr=2,ar='pluck'); sc('c7',A,'m','iv v VI VII',.92,GT,'khuur',0,.8,dr=4,puls=1,two=('strings',12,.5)); tune('choir',S['c7'],BEAT['c7'],NB('c7'),A,'m',GT,.34)
# IV
card('x4',E,'d',1)
sc('d1',E,'d','i bII i bII',.62,DM,'low',-24,.85,dr=7,pad='choir'); sc('d2',E,'d','i bII VII i',.84,RD,'low',-12,.6,st=3,dr=4,puls=1); sc('d3',E,'m','i VII VI i',.92,GA,'khuur',-12,.78,st=2,dr=3,puls=1,two=('strings',12,.45))
# V
card('x5',C,'M')
sc('e1',C,'m','i VI iv i',.34,MR,'khuur',0,.62,ar='pluck',pat=Q,pad='choir'); sc('e2',C,'M','I vi IV V',.44,CN,'pluck',0,.6,dr=6,st=0); sc('e3',C,'d','i i bII i',.36,CN,'flute',12,.28,dr=6,ar='felt',pat=Q); sc('e4',C,'m','i VII VI VII',.78,GT,'khuur',-12,.75,st=2,dr=3,puls=1,two=('strings',12,.4)); sc('e5',C,'M','I IV vi V',.56,CN,'flute',12,.36,ar='pluck',dr=5,two=('khuur',0,.4))
# VI
card('x6',D,'d',1)
sc('f1',D,'m','i VI iv v',.32,AR,'khuur',0,.62,ar='glass',pat=Q); sc('f2',D,'d','i i bII i',.48,JR,'low',-12,.6,dr=6); sc('f3',D,'m','i VII VI i',.80,GT,'khuur',-12,.75,st=2,dr=3,puls=1); sc('f4',D,'d','i bII i VII',.78,RD,'low',-12,.6,st=3,dr=4,puls=1)
sc('f5',D,'d','i bII i bII',.40,DM,'low',-24,.75,pad='choir'); sc('f6',D,'d','i VI bII i',.34,AR,'flute',12,.30,pad='choir',ar='glass',pat=Q); sc('f7',D,'m','i VII bII i',.98,GA,'khuur',-12,.8,st=3,dr=4,puls=1,two=('strings',12,.5)); tune('choir',S['f7'],BEAT['f7'],NB('f7'),D,'m',GA,.36); sc('f8',D,'m','i VI iv i',.28,AR,'khuur',0,.55,ar='glass',pat=Q)
# VII
card('x7',E,'d',1)
sc('g1',E,'m','i i VI v',.40,DM,'flute',12,.28,ar='pluck',pat=Q,dr=6); sc('g2',E,'d','i bII i VII',.86,DM,'low',-24,.85,dr=4,puls=1,pad='choir'); sc('g3',E,'m','i VII VI VII',.94,RD,'khuur',-12,.75,st=2,dr=3,puls=1,two=('strings',12,.45)); sc('g4',E,'d','i bII iv i',.60,MR,'khuur',-12,.7,dr=7,st=0)
sc('g5',E,'m','i VII VI i',.72,RD,'strings',12,.42,st=3,dr=4,puls=1); sc('g6',E,'m','VI III iv i',.30,MR,'khuur',-12,.85,pad='choir'); sc('g7',E,'m','i VI III iv',.44,RG,'khuur',-12,.75,ar='felt',pat=Q)
# VIII
card('x8',A)
sc('h1',A,'m','VI III iv v',.38,MR,'flute',12,.32,ar='glass',pat=Q,two=('khuur',0,.5)); sc('h2',A,'m','i VI III iv',.32,MR,'khuur',0,.75); sc('h3',A,'m','i i VI V',.54,JR,'low',-12,.65,st=3,dr=5); sc('h4',A,'m','VI III iv i',.28,HV,'khuur',0,.62,pad='choir')
sc('h5',A,'m','i III VII i',.44,JR,'flute',12,.32,st=1,dr=6); sc('h6',A,'m','i VII III VII',.76,JR,'khuur',0,.6,st=2,dr=3,puls=1); sc('h7',A,'d','i i bII i',.50,DM,'low',-24,.8,dr=1,pad='choir'); sc('h8',A,'m','i VII VI iv',.56,GT,'khuur',0,.66,dr=2); sc('h9',A,'M','IV V vi I',.56,HV,'flute',12,.34,pad='choir',ar='glass')
# IX
card('x9',G,'d',1)
sc('i1',G,'M','I IV I IV',.44,HV,'flute',12,.32,pad='choir',ar='glass'); sc('i2',G,'d','i i bII bII',.52,DM,'low',-12,.8,dr=1,pad='choir'); sc('i3',G,'m','VI iv i v',.34,MR,'khuur',0,.7,dr=6); sc('i4',G,'m','i VII III VII',.72,RG,'khuur',0,.62,st=2,dr=3,ar='pluck'); sc('i5',G+12,'M','IV V vi I',.62,GT,'flute',12,.34,ar='glass',pad='choir',st=1,two=('strings',12,.4)); sc('i6',G,'m','i VII bII i',.86,GA,'khuur',0,.7,dr=4,st=3,puls=1,two=('strings',12,.42))
# X
card('x10',D,'d',1)
sc('j1',D,'m','VI III iv i',.26,MR,'khuur',-12,.85); sc('j2',D,'d','i bII i VII',.78,DM,'low',-24,.85,dr=4,puls=1,pad='choir'); sc('j3',D,'d','i i bII i',.60,RD,'low',-12,.6,dr=7,st=3); sc('j4',D,'M','vi IV I V',.52,HV,'khuur',-12,.66,ar='glass',pad='choir',two=('flute',12,.26)); sc('j5',D,'M','I V IV I',.92,GT,'khuur',-12,.78,st=2,dr=3,puls=1,two=('strings',12,.48)); tune('choir',S['j5'],BEAT['j5'],NB('j5'),D,'M',GT,.36)
# XI
card('x11',A)
sc('k1',A,'m','i VI III VII',.32,JR,'flute',12,.24,ar='felt',pat=Q,two=('khuur',0,GT,.5)); sc('k2',A,'m','i VI iv v',.36,HV,'khuur',0,.6,pad='choir'); sc('k3',A,'M','I IV vi V',.46,GT,'khuur',0,.6,ar='glass',two=('flute',12,.22))
# XII
card('x12',D)
sc('l1',D,'m','i III VII i',.50,GT,'khuur',-12,.68,st=1,dr=2); sc('l2',D,'m','i VI iv VII',.34,AR,'flute',12,.30,ar='pluck',pat=Q); sc('l3',D,'m','i i VI VII',.32,GA,'khuur',-12,.72,st=1); sc('l4',D,'m','i VII VI i',.54,GA,'khuur',-12,.85,st=1,two=('choir',0,.30))
t=S['z1']; b,BT=GRID['z1'],BEAT['z1']; pads(b,BT,D,['VI','iv','v','I'],.34,'choir'); bass(b,BT,D,['VI','iv','v','I'],.26); tune('khuur',t,BT,8,D-12,'m',HV,.72); add(khoomii(38,(6,8,9,10),1.4),t+7.,.34,0,.6); bell(t+.6,74,.4); bell(t+10.4,74,.5); [note('strings',t+10.4,m,3.2,.34,0,.7) for m in(38,50,57,62,66,69)]; [add(tov(m,k%3),t+10.4+k*.2,.55,-.2+.1*k,.6) for k,m in enumerate((50,57,62,66,74))]
finish('music')
