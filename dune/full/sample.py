import sys,cv2,numpy as np; W=480; rows=[]
for n in sys.argv[2:]:
    c=cv2.VideoCapture(f'seg/{n}.mp4'); N=int(c.get(7)); fr=[]
    for k in (.03,.3,.52,.62,.97): c.set(1,int(k*N)); o,x=c.read(); fr.append(cv2.resize(x,(W,270),interpolation=3))
    r=np.hstack(fr); cv2.putText(r,n,(8,24),0,.7,(255,255,255),2); rows.append(r)
cv2.imwrite(sys.argv[1],np.vstack(rows),[1,86])
