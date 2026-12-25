from film import *
from multiprocessing import Pool
def j(i):
    g=G(bg='#08070c'); card(g,i,2.); o=g.develop(); cv2.imwrite(f'st/card{i}.jpg',o[:,:,::-1],[1,90])
if __name__=='__main__':
    with Pool(4) as p:p.map(j,range(1,13))
    Z=np.vstack([np.hstack([cv2.resize(cv2.imread(f'st/card{i}.jpg'),(480,270)) for i in range(a,a+4)]) for a in(1,5,9)]); cv2.imwrite('/tmp/c.jpg',Z)
