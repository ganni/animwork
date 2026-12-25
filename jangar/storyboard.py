# builds the storyboard page in storyboard/: stills of every scene, packed into one picture per chapter
import subprocess,sys,json,os,shutil,cv2,numpy as np
if __name__=='__main__':
    for d in('board','storyboard'): os.makedirs(d,exist_ok=True)
    subprocess.run([sys.executable,'board.py'],check=True); B=json.load(open('board/board.json'))
    for i,c in enumerate(B): cv2.imwrite(f'storyboard/s{i}.jpg',np.vstack([np.hstack([cv2.imread(f"board/{s['id']}{k}.jpg") for k in 'ab']) for s in c['shots']]),[1,82])
    shutil.copy('board/o2b.jpg','storyboard/top.jpg'); subprocess.run([sys.executable,'faces.py','storyboard/faces.jpg'],check=True); subprocess.run([sys.executable,'poster.py','storyboard/people.jpg'],check=True)
    open('storyboard/board.js','w').write('const BOARD='+json.dumps(B,ensure_ascii=False)+';\n')
