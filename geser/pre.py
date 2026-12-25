import sys,cv2; from movie import *
ns=sys.argv[1].split(','); R=[]
for n in ns:
    s=Scene(n); d=DUR[n]; c=cut(n); r=[]
    for t in(c*.35,c*.93,c+(d-c)*.35,c+(d-c)*.92): f=cv2.resize(s.frame(t),(640,360),interpolation=cv2.INTER_AREA); r.append(f)
    cv2.putText(r[0],n,(8,26),0,.8,(255,255,255),2); R.append(np.hstack(r))
cv2.imwrite(sys.argv[2],np.vstack(R)[:,:,::-1],[1,86])
