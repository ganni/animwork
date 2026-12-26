# storyboard stills of the redrawn scenes: board/<scene><a-d>.jpg. python3 board.py [a1,a2,...]
import sys,os,importlib
from redo import *; import figs
for c in sorted(f[:-3] for f in os.listdir('.') if f.startswith('ch') and f.endswith('.py')): importlib.import_module(c)
from multiprocessing import Pool
figs.BLINK[0]=0
# times that differ from "62% into each shot"
TM=dict(g3=(1.6,4.7,7.6,11.),j2=(1.9,5.,7.0,9.8),d5=(1.4,4.9,7.9,10.9),e2=(1.9,4.9,7.2,8.7),g5=(2.,4.75,8.6,10.8),k4=(1.9,5.1,7.1,11.),o2=(2.,5.2,8.3,10.2),a5=(2.2,5.2,7.2,10.8),d2=(1.9,4.9,7.8,10.),f4=(1.3,3.4,7.6,10.8),z1=(2.,4.8,9.9,15.),b5=(2.,4.6,7.6,10.8),b2=(1.8,4.6,7.6,10.6))
def times(n):
    if n in TM: return TM[n]
    S=[k[0] for k in cine.CAM[n][::2]]+[film.D_[n].dur]
    while len(S)<5: i=max(range(len(S)-1),key=lambda i:S[i+1]-S[i]); S.insert(i+1,(S[i]+S[i+1])/2)
    return tuple(round(a+.62*(b-a),2) for a,b in zip(S,S[1:]))[:4]
def g(n):
    s=film.D_[n]()
    for i,t in enumerate(times(n)): cv2.imwrite(f'board/{n}{"abcd"[i]}.jpg',cv2.resize(s.frame(t),(960,540),interpolation=cv2.INTER_AREA)[:,:,::-1],[1,84])
    return n
A=dict(
o1='Night on the steppe, one fire far away. Close on the singer tuning his товшуур. The song rises as coloured threads, and Жангар rides out of them.',
o2='Title. The sun is sewn on and the name appears. Below it the heroes gallop past: Жангар with the flag, Хонгор, Савар, Минъяан, Санал.',
a1='A five-headed мангас rises behind the hill. It tears into the burning camp while people run and two men fight back. Close on the crying boy. Then only he and his horse are left.',
a2='The boy rides close to us, his cape flying. A black shape against the sun, he nears three fortresses and breaks through the gates. The horse rears among the ruins.',
a3='The boy leaps at a мангас, sword first. He stands laughing on a heap of beaten monsters. Then Шигшрэг reaches for him and lifts him up by a rope.',
a4='Close on Шигшрэг and his raised blade. The boy kneels below it. Little Хонгор jumps in between, arms wide, and keeps them there.',
a5='The boy rides in the middle of a stolen herd that fills the plain. Алтан Цээж draws his bow. We fly along with the arrow until it hits the boy’s back.',
a6='The horse brings the wounded boy to the ger. Хонгор runs to his mother and begs. She steps over the boy three times, and he wakes with a smile.',
a7='Алтан Цээж sees the future in the moon. He kneels before the boy. The khan’s hat comes down on Жангар’s head, and flowers fall.',
b1='A big spring meadow with horses, gers and swans. People dance in a ring. An old man jumps up young again. Close on three laughing faces.',
b2='Swans cross the sun above Бумба далай. The white mountain rises out of the water, and Жангар rides along its foot.',
b3='Builders swing hammers while others carry a beam. The palace grows floor by floor. As the last piece comes down, Алтан Цээж lifts his hand: not all the way to the sky.',
b4='Жангар walks past the khans’ daughters to Агай Шавдал. Close on the two, hand in hand. By her light a woman sews and a herder sees his horses at night.',
b5='The feast from above: seven circles of heroes, cups going up. Then close to the table, where they yawn, sulk and sleep: they are bored.',
c1='Close on Алтан Цээж, one finger raised. The wheel of time turns around him, forward and back. Stroking his beard, he sees in the moon what has been and what will come.',
c2='Close on Хонгор, a lion behind him. They run side by side. He steps in front of his friends and rides alone into a wall of spears.',
c3='Гүмбэ sits down laughing, and his neighbours fly off the bench. Close on his big face and his cup. Савар splits a boulder with one blow. Close on him, his huge axe on his shoulder.',
c4='Санал’s father reaches after him, but he rides away with the flag against the sun. Минъяан plays under the blossoms, and everyone listens.',
c5='Close on Аранзал at full gallop. He outruns the wind and an eagle. Then Жангар lays his hands on the horse’s head, and they stand quietly at sunset.',
d1='Жангар and Хонгор talk face to face. Жангар rides off to ask for the bride. Алтан Цээж calls a warning, and in the evening he watches alone.',
d2='Хонгор finds the bride drinking with another man. Close on his anger, his fist at his chest. They wrestle, holding each other fast, while sun and moon race by. Хонгор throws him down head first.',
d3='A tiny rider under a huge sun. Horse and man fall in the sand. Three swans land beside them, and in close-up one drops food into Хонгор’s hands.',
d4='Хонгор throws up his arms as he sinks. The great fish has him by the legs. Under water he catches the horse’s tail, and the horse pulls him out.',
d5='Хонгор turns into a ragged boy and walks up to the khan’s children. They play shagai on the carpet. He laughs over his heap of winnings, and they cannot believe it.',
d6='Гэрэнзэл sees the boy from her tower. Close: she speaks to him and he is caught out. The swan and the fish appear beside her. He takes his own shape, and they hold hands.',
d7='A horse race, then the three games side by side: riding, archery, wrestling. A dance around the fire. The ride home, with the white swan in front.',
e1='Зан тайж stabs a knife into the map beside Бумбын орон. Жангар turns to Санал. Савар and Хонгор bring him their weapons. Close on Санал, ready to go.',
e2='A girl offers Санал a cup. Behind her smile the sun shows another shadow. She is an iron-beaked шулмас, and she reaches for him with long claws. The horse rears, and he cuts her down.',
e3='Санал tears the flag off the wall and jumps out of the fortress, black against the sun. He drives 80,000 horses home with the flag in his hand.',
e4='Spears pierce the horse from both sides. It leaps, and spears and soldiers fly away. Алтан Цээж sees it from far off, and the friends charge in.',
f1='The envoy demands Агай Шавдал, Аранзал and Минъяан. Жангар covers his mouth with his hand. The heroes look down. Only Хонгор points him to the door.',
f2='Жангар stands up and shouts at his men. Close on Савар: a tear, then a clenched fist. He walks out through the door and rides away in the rain.',
f3='At night the horse knocks on the ger. It puts its head in and tells him: Жангар is in chains. Савар takes his axe.',
f4='Two riders charge and strike, then fight hand to hand, close up. Савар pours the water of life over the fallen heroes. He and Жангар embrace.',
g1='Close on Жангар, his hand on his heart, as two tears fall. Хонгор and Цээж are startled. We see what he fears: horses with wings coming over the palace.',
g2='Минъяан before a forest of steel spears: not even a needle fits through. He draws eight needles from the mute girl’s throat. She gives him the key, and the spears part.',
g3='He shouts, close up, and ten thousand horses bolt. Later he kneels tied up between two guards. Хонгор and Савар ride in, the guards fly, and he is free.',
g4='The camel breathes fire at the rearing horse. He jumps over it and strikes. In the rain he shoots at two giant wasps and brings them down.',
g5='The girl comes down on a thread as a spider and steals the charm from the sleeping khan’s chest. Then she turns into a yellow scarf, and Минъяан keeps it by his heart.',
h1='A giant’s boot comes down beside the running people. In the hall the heroes look away. Between their legs a three-year-old is playing shagai. He gets up: I will go.',
h2='Three boys ride out. Three small shapes under a red sun. They fall down from thirst, and the old horse speaks to them. They wake up laughing.',
h3='The boy turns into a snake and crawls between the guards’ boots. Two boys push the giant into a sack and tie it up. They carry him before Жангар.',
i1='Close on Жангар, silent. Хонгор reaches after him as he rides away. The others leave too, black against the evening sun. Хонгор stands alone beside the empty throne.',
i2='Хонгор stands before the palace with his spear. Close on his face. Шар Гүргүү points at him. One man against a whole army.',
i3='Хонгор shoots, then fights with his sword until soldiers fly. Full of arrows, he leans on his blade. Then he gets up, beats his chest and laughs.',
i4='Soldiers pull at his chains. He is lowered into the dark. The palace burns, and close to us the people are led away.',
i5='Far away: Жангар, his wife and a baby. He throws his son in the air. The boy brings a blue arrow, and Жангар reaches for it: it bears the seal of Бумбын орон.',
i6='Close on Жангар as he remembers palace, friends and wife. He rides home through high grass and ruins, kneels and weeps.',
i7='He climbs down a rope, and eyes shine in the dark. He fights the demons below. With a broken leg he sees a mouse heal itself with a leaf.',
i8='He lays the leaf on Хонгор’s bones. The two friends embrace. His son rides down Шар Гүргүү, and before the new palace everybody cheers.',
j1='Хонгор is dragged behind a black horse. Close on him, both hands on the rope. A shepherd boy sees it and runs to the palace.',
j2='The army passes in front of the sun. Close: all the heroes at full gallop. They crash into the enemy. The horses rear and Жангар and Хар Киннис cross swords, through sun, falling leaves and snow.',
j3='Spear against sword: the spear breaks. Close on Жангар’s angry face and the broken shaft. As a boy he comes to the smith, and the hammer falls until the spear is whole.',
j4='He asks the lion and the eagle. On the shore a giant pike opens its mouth and Хонгор flies out. The friends embrace.',
j5='Healing rain on the fallen heroes. Under the rainbow Савар helps Санал up. Жангар presses the seal on Хар Киннис’s cheek, and they drink together.',
k1='A family moves through the snow. Close on the mother and her child. Above them opens the dream of Бумбын орон. By the fire a singer tells of it.',
k2='Жангар kneels among six enemies. Close: alone. Then Хонгор gives him his hand, and all the friends stand beside him.',
k3='Two cups meet in close-up. Friends and enemies sit at one table. The seal lands on the khan’s cheek, and the two shake hands.',
k4='An empty throne and falling leaves. Someone walks out through the door. The palace falls to pieces. A girl sits by the lost hat, and a shadow with yellow eyes stands behind her.',
l1='A singer by the fire. On the map riders set out from the Altai. We see them close, with camels and children. A red thread is sewn to the Volga.',
l2='Close on Бергман’s hand, copying the vertical script. The pages fly over the roofs of Europe. In 1908 Ээлян Овлаа sings, and Номт Очиров writes by candlelight.',
l3='1943: a train in the snow, and faces behind the bars. 1957: a family walks home in spring. A boy plays the товшуур, and his grandfather listens.',
l4='Singers fill the map of Xinjiang. Three of them play, close up. A thread joins Kalmykia, Xinjiang and Mongolia. A child learns the song.',
z1='The fire goes out. Close on the singer as he sings the last line. The heroes ride once more through spring. Everyone stands together: the end.')
if __name__=='__main__':
    todo=sys.argv[1].split(',') if len(sys.argv)>1 else [n for n in film.NAMES if n[0]!='x']
    with Pool(4) as p:
        for n in p.imap_unordered(g,todo,chunksize=1): print(n,end=' ',flush=True)
