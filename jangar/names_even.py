# The Mongolian names in Jangar's English voice, by the rules that the user approved for Geser on 26 December 2026 (../geser/names/names.py does the work,
# names.json here has the names; the rules by letter: the artifact "Mongolian sound study").
#   python names_even.py cachedir      every <key>.json and <key>.raw.f32 there become <key>.names.f32     (ch5_voice.mjs calls it)
import json,os,sys
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,f'{HERE}/../geser/names')
import names as N
N.NAMES=json.load(open(f'{HERE}/names.json',encoding='utf-8')); N.SHARP=[n['say'] for n in N.NAMES if n.get('ts')]
N.LONG=150                              # ms: Цээж has its long vowel in the first syllable, where it is really long (in Geser all of them come later, and are short)
folder=sys.argv[1]; keys=[f[:-5] for f in sorted(os.listdir(folder)) if f.endswith('.json') and not f.startswith('ts-')]
print(sum(N.line((folder,k)) for k in keys),'names in',len(keys),'lines')
