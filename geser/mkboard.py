# builds the storyboard page: python3 board.py ; python3 cards.py ; python3 mkboard.py
import json,cv2; from words import S,CH
C='oabcdefghijkl'; out=[]; t=0
for i,(n,ti) in enumerate(CH):
    ch=dict(num=n,t=ti,s=t,shots=[])
    if i: t+=5; ch['card']=f'card{i}'
    for id,s in S.items():
        if ('l' if id=='z1' else id[0])!=C[i]: continue
        ch['shots'].append(dict(id=id,no=f"{i}.{len(ch['shots'])+1}",s=t,d=s['d'],cap=[c for c in(s['c1'],s['c2']) if c],act=s['act'])); t+=s['d']
    out.append(ch)
print(t,sum(len(c['shots']) for c in out)); open('board/board.js','w').write('const BOARD='+json.dumps(out,ensure_ascii=False,indent=0)+';')
R=lambda n,w,o=None,q=84:cv2.imwrite(f'board/{o or n}.jpg',cv2.resize(cv2.imread(f'st/{n}.jpg'),(w,w*9//16),interpolation=cv2.INTER_AREA),[1,q])
for id in S: R(id+'a',960); R(id+'b',960)
for i in range(1,13): R(f'card{i}',640)
# one sheet per chapter: row per scene (early | late), chapter leaf in the last row
import numpy as np,os,glob
for i,c in enumerate(out):
    rows=[np.hstack([cv2.resize(cv2.imread(f"st/{s['id']}{x}.jpg"),(960,540),interpolation=cv2.INTER_AREA) for x in 'ab']) for s in c['shots']]
    if i: k=cv2.resize(cv2.imread(f'st/card{i}.jpg'),(960,540),interpolation=cv2.INTER_AREA); rows.append(np.hstack([k,k]))
    cv2.imwrite(f'board/ch{i}.jpg',np.vstack(rows),[1,86])
for f in glob.glob('board/*.jpg'):
    n=os.path.basename(f)[:-4]
    if n not in('hero','cast') and not n.startswith('ch'): os.remove(f)
