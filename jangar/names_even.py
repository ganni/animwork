# The Mongolian names in Jangar's English voice, by the rules that the user approved for Geser on 26 December 2026 (../geser/names/names.py does the work,
# names.json here has the names; the rules by letter: the artifact "Mongolian sound study").
#   python names_even.py cachedir      every <key>.json and <key>.raw.f32 there become <key>.names.f32     (ch5_voice.mjs calls it)
import json,os,sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,f'{HERE}/../geser/names')
import names as N
N.NAMES=json.load(open(f'{HERE}/names.json',encoding='utf-8')); N.SHARP=[n['say'] for n in N.NAMES if n.get('ts')]
N.LONG=250                              # ms: the ээ of Цээж, chosen by the user by ear from 150, 200, 250 and 300 (26 December 2026); in Geser the long vowels come later in the name, and are 90
grow=N.length
def length(x,a,b,want):                 # in steps: a vowel can grow by about half of itself at a time, and inside a sentence the voice says ээ very short
    n=len(x)
    while want>1.6*(b-a)/24: x,cut=grow(x,a,b,1.5*(b-a)/24); b-=cut
    x,_=grow(x,a,b,want); return x,n-len(x)
N.length=length
folder=sys.argv[1]; keys=[f[:-5] for f in sorted(os.listdir(folder)) if f.endswith('.json') and not f.startswith('ts-')]
print(sum(N.line((folder,k)) for k in keys),'names in',len(keys),'lines')
