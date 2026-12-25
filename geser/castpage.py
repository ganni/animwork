# character list: board/cast.jpg (28 tiles, 7 x 4), board/cast.js, and a poster with names
import cv2,json,numpy as np; from PIL import Image,ImageDraw,ImageFont
T='''cast_zhur|Жур|Гэсэр as a child|Round cheeks, big ears, snub nose, freckles, one eye squinted, runny nose. Wild forelock and two side tufts.
cast_geser|Гэсэр хаан|The hero, lord of the ten directions|Square jaw with a cleft chin, straight nose, slanted heavy brows, curled moustache. Helmet with the sun and moon, scale armour.
cast_geserhome|Гэсэр, малгайгүй|Гэсэр without his helmet|Men’s hair of the empire: shaved crown, a forelock, and braids looped behind the ears.
cast_tsas|Цас Чихэр|His loyal elder brother|Long narrow face, hawk nose, amber eyes, thin moustache, a scar. Blue steel and hawk wings, because his soul returns as a hawk.
cast_shuumar|Шуумар|Hero|Huge square head, brows grown together, bulb nose, small eyes, full black beard. Fur collar, green дээл.
cast_nanchun|Нанчүн|Hero, the young one|Heart-shaped young face, round eyes, freckles, a dimple, no beard. Plain steel helmet, violet and turquoise.
cast_butach|Бутач|Son of the fire god|Pointed chin, wide orange eyes, brows and beard like flames, fire ladle.
cast_tsoton|Цотон ноён|The uncle who betrays them|Thin sunken face, long hooked nose, slit eyes, a wart, long whiskers. Crooked violet hat with fox fur.
cast_senlong|Сэнлонг|Father on earth|Tired drooping eyes with bags, long nose, thick moustache, stubble. Plain brown дээл.
cast_mother|Амаржил|Mother, exiled and poor|Wide round face, wind-burnt cheeks, flat nose, smiling eyes with crow’s feet. Cloth headscarf, two plain braids.
cast_motherold|Амаржил, хожим|Mother, years later|The same face years later: hollow cheeks, wrinkles, sunken mouth, grey braids.
cast_rogmogirl|Рогмо гуа, охин|Before marriage, chapter III|Heart-shaped face, very large eyes, small full lips, beauty mark. Many thin braids and a small round cap.
cast_rogmo|Рогмо гуа, хатан|As Гэсэр’s queen|The same face, now in the tall боогтог of a married noblewoman, with pearls and feathers. A loose robe without a belt.
cast_arlan|Арлан гуа|Queen, sent away to the demon’s land|Long oval face, sleepy downturned eyes, high thin brows, long nose, wide mouth. Two thick braids, silver band, уужаа.
cast_aju|Ажу мэргэн|Archer, daughter of the water khan|Tanned, sharp cheekbones, slanted green eyes, thick straight brows, painted cheeks. High ponytail, fins and coral, armour.
cast_gune|Гүнэ гуа|Chinese princess|Soft round powdered face, rosy cheeks, tiny red lips, flower mark. Two hair loops, crossed collar, wide sleeves.
cast_sisters|Гурван эгч|His three heavenly sisters|Smooth oval face, lowered eyes with long lines, very thin brows. High double knot, long loose hair, floating scarf.
cast_khurmast|Хурмаст тэнгэр|Lord of the 33 gods|Broad golden face, long ears, lowered eyes, great black beard. Tall five-pointed crown.
a2a|Бурхан|The Buddha|Golden, right shoulder bare, on a lotus.
cast_gonma|Гонма хаан|The Chinese emperor|Heavy cheeks, double chin, sad eyes, long nose, drooping moustache, thin beard. Flat crown with beads.
cast_white|Цагаан гэрт хаан|First of the three Шарайгол khans|Pear-shaped head with heavy jowls, hooded eyes, curled white moustache. White robe and hat.
cast_cave|Бар цоохор дээлтэй хүн|The man in the cave|Bushy white brows, hawk nose, great white beard, tiger-striped robe.
cast_lovsgaa|Ловсгаа, лам дүрээр|Demon disguised as a lama|Smooth egg-shaped head with no brows, eyes and mouth always smiling, long ears.
i6a|Ловсгаа, жинхэнэ дүр|His real form|Green, horned, five skulls, flames for hair.
f7a|Арван хоёр толгойт мангас|The twelve-headed demon|Violet body, a different colour for each head.
d1b|Хар эрээн барс|The mountain-sized tiger|Black stripes, fire from one nostril and smoke from the other.
j3a|Эрлэг хаан|Lord of the dead|Dark blue, horned, red robe.
f8b|Билгийн хээр|Гэсэр’s magic horse|Bay with a black mane. He thinks, weeps and saves his master.'''
R=[l.split('|') for l in T.split('\n')]; assert len(R)==28
Z=np.zeros((4*432,7*768,3),np.uint8); P=Image.new('RGB',(7*480,4*340+20),'#0b0a10'); D=ImageDraw.Draw(P); F=ImageFont.truetype('Forum.ttf',34); F2=ImageFont.truetype('Forum.ttf',21)
for i,(f,n,w,d) in enumerate(R):
    im=cv2.imread(f'st/{f}.jpg')
    if not f.startswith('cast'): im=im[0:860,(1920-1529)//2+dict(f8b=60,d1b=195,a2a=0).get(f,0):][:,:1529]     # leaves the caption out
    r,c=divmod(i,7); Z[r*432:r*432+432,c*768:c*768+768]=cv2.resize(im,(768,432),interpolation=cv2.INTER_AREA)
    P.paste(Image.fromarray(cv2.resize(im,(472,266),interpolation=cv2.INTER_AREA)[...,::-1]),(c*480+4,r*340+10)); D.text((c*480+10,r*340+278),n,font=F,fill='#e9bf5e'); D.text((c*480+10,r*340+314),w,font=F2,fill='#d8d0dc')
cv2.imwrite('board/cast.jpg',Z,[1,86]); P.save('/tmp/poster.jpg',quality=90)
open('board/cast.js','w').write('const CAST='+json.dumps([dict(n=n,w=w,d=d) for _,n,w,d in R],ensure_ascii=False,indent=0)+';')
