# writes docs/script.md: every scene with its time, Mongolian captions, English narration and what moves
import os; from words import S,CH; from narr import T
from movie import ORDER,START
N={l.split('|')[0]:' '.join(x.strip() for x in l.split('|')[1:] if x.strip()).replace('{','').replace('}','') for l in T.strip().split('\n')}
f=lambda s:f'{int(s)//60}:{int(s)%60:02d}'
C='oabcdefghijkl'; out=['# Гэсэр: script','','Every scene of the film: start time, Mongolian text on screen, English narration, picture.','']
for i,(num,title) in enumerate(CH):
    x=f'x{i}'; out+=[f'## {num+". " if num else ""}{title}','']
    if x in ORDER: out+=[f'{f(START[x])} Narration: {N[x]}','']
    k=0
    for id,s in S.items():
        if ('l' if id=='z1' else id[0])!=C[i]: continue
        k+=1; out+=[f'### {i}.{k} ({id}), {f(START[id])}','']
        out+=['- Text: '+' / '.join(c.replace('\n',' ') for c in(s['c1'],s['c2']) if c)] if s['c1'] or s['c2'] else []
        out+=[f'- Narration: {N[id]}'] if N.get(id) else []
        out+=[f"- Picture: {s['act']}",'']
os.makedirs('docs',exist_ok=True); open('docs/script.md','w').write('\n'.join(out)); print(sum(l.startswith('### ') for l in out),'scenes')
