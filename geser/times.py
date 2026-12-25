# writes the start, length and inner cut of every scene for the sound and the narration: python3 times.py
import json; from movie import *
json.dump([[n,START[n],DUR[n],cut(n)] for n in ORDER],open('snd/times.json','w')); json.dump({n:[DUR[n],cut(n)] for n in ORDER},open('nar/cuts.json','w')); print(len(ORDER),'scenes',TOTAL,'s')
