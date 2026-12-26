# builds the storyboard page in storyboard/: four stills of every scene, one picture sheet per chapter
import json,os,shutil,cv2,numpy as np
from board import A,film
from film import FILM
os.makedirs('storyboard',exist_ok=True); u=0; B=[dict(t='Оршил',num='',s=0,shots=[])]; k=0
for n,c in FILM:
    if n[0]=='x': B.append(dict(t=c.title,num=c.num,s=u,shots=[])); k=0
    elif n=='z1': B.append(dict(t='Төгсгөл',num='',s=u,shots=[])); k=0
    if n[0]!='x': k+=1; i=len(B)-1; B[-1]['shots'].append(dict(id=n,no=f'{i}.{k}',s=u,d=c.dur,cap=list(c.cap) if n!='o2' else ['Жангар','Ойрад Монголын баатарлаг тууль'],act=A[n]))
    u+=c.dur
def still(old,j,n,k):      # a fresh still from board/, or else the one already in the storyboard
    m=cv2.imread(f'board/{n}{"abcd"[k]}.jpg') if os.path.exists(f'board/{n}{"abcd"[k]}.jpg') else None
    if m is not None: return cv2.resize(m,(800,450),interpolation=cv2.INTER_AREA)
    assert old is not None and old.shape[0]>=(j+1)*450,f'no still of {n}: run python3 board.py {n}'
    return old[j*450:j*450+450,k*800:k*800+800]
for i,c in enumerate(B):
    p=f'storyboard/s{i}.jpg'; ids=[s['id'] for s in c['shots']]
    if os.path.exists(p) and not any(os.path.exists(f'board/{n}a.jpg') for n in ids): continue
    old=cv2.imread(p) if os.path.exists(p) else None
    cv2.imwrite(p,np.vstack([np.hstack([still(old,j,n,k) for k in range(4)]) for j,n in enumerate(ids)]),[1,82])
open('storyboard/board.js','w').write('const BOARD='+json.dumps(B,ensure_ascii=False,separators=(',',':'))+';\n'); print(u,sum(len(c['shots']) for c in B))
