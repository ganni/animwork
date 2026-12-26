# The Mongolian names in the English voice, as the user approved them by ear on 26 December 2026 (names.json has each name's settings).
# The voice says a line with the names in Mongolian sounds; this evens every name out: no syllable stands out, long vowels are long, the r gets one light tap.
#   python names.py cachedir        mends every line there: <key>.json (its sounds and their lengths) and <key>.raw.f32 become <key>.names.f32 (24 kHz, mono)
# script_reading.mjs calls it. Three helpers are spoken there too: <key> begins with "ts-" (a name after a pause, for its sharp ts) or "link-" (Manshuud run on, for the opening of its d).
# Rules, sources and samples: the artifact "Mongolian sound study". Needs numpy and scipy.
import json, os, re, sys, numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.signal import butter, find_peaks, firwin2, fftconvolve, sosfiltfilt, welch
R = 24000
def f0(x,lo=60,hi=260):
    x=x-x.mean()
    if np.abs(x).max()<.01: return None
    n=len(x); F=np.fft.rfft(x*np.hanning(n),4*n); r=np.fft.irfft(np.abs(F)**2)[:n]; w=np.fft.irfft(np.abs(np.fft.rfft(np.hanning(n),4*n))**2)[:n]; r=r/r[0]/(w/w[0]+1e-3)
    a,b=int(R/hi),min(int(R/lo),n*2//3); k=a+int(np.argmax(r[a:b])); return (R/k,r[k])
def track(x,a,b,near=None):
    """[(sample, Hz)] every 5 ms between a and b, without jumps of an octave."""
    c=[]
    for m in range(int(a),int(b),120):
        q=f0(x[max(0,m-420):m+420],70,260)
        if q and q[1]>.55: c.append((m,q[0]))
    if len(c)<3: return c
    mid=near or np.median([f for _,f in c]); o=[]
    for m,f in c:
        f=min((f,f*2,f/2),key=lambda v:abs(np.log(v/mid))); o.append((m,f)); mid=.7*mid+.3*f
    return o
def marks(x,a,b,tr):
    hz=lambda t:np.interp(t,[m for m,_ in tr],[f for _,f in tr]); c=(a+b)//2; T=int(R/hz(c)); s=c-T//2+int(np.argmax(np.abs(x[c-T//2:c+T//2]))); out=[s]
    for d in(1,-1):
        p=s
        while True:
            T=R/hz(p); w=int(T*.5); best=None
            for q in range(int(p+d*T*.88) if d>0 else int(p-T*1.12),(int(p+T*1.12) if d>0 else int(p-T*.88))+1):
                if q-w<0 or q+w>=len(x): continue
                u,v=x[p-w:p+w],x[q-w:q+w]; k=u@v/np.sqrt((u@u)*(v@v)+1e-9)
                if best is None or k>best[0]: best=(k,q)
            if best is None or not a-60<best[1]<b+60: break
            p=best[1]; out.append(p)
    return sorted(out)
def bend(x,a,b,want,near=None):
    """The pitch between a and b becomes want(0..1) in Hz. The sound keeps its length."""
    a,b=int(a),int(b); tr=track(x,a,b,near); m=np.array(marks(x,a,b,tr)); per=np.diff(m); per=np.append(per,per[-1]); y=np.zeros(len(x)); n=np.zeros(len(x)); t=float(m[0])
    while t<=m[-1]:
        i=int(np.argmin(np.abs(m-t))); P=int(per[i]); T=R/want((t-a)/(b-a)); w=int(min(P,T*1.0)); w=P; h=np.hanning(2*w+1); c=int(round(t)); lo,hi=m[i]-w,m[i]+w+1
        if lo>=0 and hi<=len(x) and c-w>=0 and c+w+1<=len(x): y[c-w:c+w+1]+=x[lo:hi]*h; n[c-w:c+w+1]+=h
        t+=T
    z=x.copy(); e=np.zeros(len(x)); e[m[0]:m[-1]+1]=1; k=np.hanning(97); e=np.clip(np.convolve(e,k/k.sum(),'same'),0,1); g=np.where(n>.35,y/np.maximum(n,.35),x); e=e*np.clip((n-.35)/.3,0,1); return z*(1-e)+g*e          # (back to the voice's own sound gradually: a sudden change clicks)
RATE = 24000
SHORT, ALONE = 85, 110          # ms: a short vowel in the first syllable; the only vowel of a name before a pause (shorter, and Жур turns into "George")
LATER = {(0, 0): 60, (1, 0): 72}   # ms: a short vowel in a later syllable, by (before a pause, always 0)
LESS = 0                      # dB: so much quieter are the later short vowels, but not one that ends the name: it is a full vowel, as long as the first (Рогмо)
LAST_R = 120                    # ms: an r before a pause; in Жур the voice itself lets it fade for 200
LONG = 90                      # ms: a long vowel ("long" in names.json says which vowel of the name)
START, INSIDE, SHUT = 1, 1, .6  # taps of the r at the start of a name and elsewhere; how far the mouth closes in a tap, 0 to 1
VOWELS = set('aeiouɑɐɒæɔəɛɜɪʊʌɤɯøœɨʉɵ')
BAND, LOW = butter(4, [1000, 4500], 'band', fs=RATE, output='sos'), butter(2, 800, 'low', fs=RATE, output='sos')
ms = lambda t: int(t * RATE / 1000)

def spans(e):
    """[(sound, from, to)] in samples. The voice rounds every length to steps of 25 ms and starts three steps before its own clock."""
    d = np.maximum(1, np.round(np.array(e['dur'], float))); t = np.maximum(0, np.concatenate([[0], np.cumsum(d)]) - 3) * e['samples'] / d.sum()
    off = int(len(d) == len(e['ph']) + 2); return [(c, t[i + off], t[i + off + 1]) for i, c in enumerate(e['ph'])]
def join(y, z, w):
    f = np.linspace(0, 1, 2 * w); return np.concatenate([y[:-2 * w], y[-2 * w:] * (1 - f) + z[:2 * w] * f, z[2 * w:]])
def dips(x, a, b, deep=6):
    """The taps between a and b: (where, how many dB below the sound within 30 ms on both sides)."""
    w = np.hanning(ms(12)); E = 10 * np.log10(np.convolve(sosfiltfilt(BAND, x) ** 2, w / w.sum(), 'same') + 1e-9)
    p, q = find_peaks(-E, prominence=deep, wlen=ms(60)); return [(int(m), round(float(d))) for m, d in zip(p, q['prominences']) if a <= m <= b]
def cycle(x, m, lo, hi):
    """Around m the length between lo and hi ms at which the sound repeats itself best (whole beats of the pitch): nothing clicks when it is cut there."""
    w = ms(4); best = None
    for L in range(ms(lo), ms(hi), 4):
        p = int(m - L // 2)
        if p < w or p + L + w > len(x): continue
        u, v = x[p - w:p + w], x[p + L - w:p + L + w]; q = u @ v / np.sqrt((u @ u) * (v @ v) + 1e-9)
        if best is None or q > best[0]: best = (q, L, p)
    return best
def heard(x, a, b, deep=26):
    """Where the sound between a and b can no longer be heard: `deep` dB under its loudest 10 ms. (Before a pause the voice counts the silence as part of the last sound.)"""
    w = ms(10); e = [10 * np.log10(np.mean(x[t:t + w] ** 2) + 1e-12) for t in range(int(a), max(int(a) + 1, int(b) - w), ms(5))]
    k = [i for i, v in enumerate(e) if v > max(e) - deep]; return min(int(b), int(a) + (k[-1] + 1) * ms(5) + ms(5))
def even(x, one, two):
    """By how many dB (0 to 4) the vowel `two` must grow to come within 2 dB of the vowel `one`."""
    e = [10 * np.log10(np.mean(x[a:b] ** 2) + 1e-12) for a, b in (one, two)]; return float(np.clip(e[0] - 2 - e[1], 0, 4))
def length(x, a, b, want):
    """Makes the sound between a and b `want` ms long. Back come the new sound and by how many samples it is shorter."""
    over = (b - a) / 24 - want; w = ms(4)
    if abs(over) < 8: return x, 0
    if over > 0:
        b = min(b, a + ms(400)); q, L, p = cycle(x, a + .55 * (b - a), max(7, over - 6), over + 6); return join(x[:p + w], x[p + L - w:], w), L
    most = (b - a) / 24 * .8                                                                # (it can grow by no more than this at once; for more, by half of itself first)
    if ms(-over - 6) >= ms(most): x, one = length(x, a, b, 1.5 * (b - a) / 24); x, two = length(x, a, b - one, want); return x, one + two
    q, L, p = cycle(x, a + .5 * (b - a), -over - 6, min(-over + 6, most)); return join(x[:p + L + w], x[p - w:], w), -L
def tap(x, a, b, first, n):
    """n taps on the r between a and b, each made of 34 to 44 ms of the voice's own r, closed once in the middle."""
    own = [] if first else dips(x, a - ms(20), b + ms(5)); m = b - ms(12) if first else max(own, key=lambda g: g[1])[0] if own else a + min(ms(20), (b - a) // 2)
    q, L, p = cycle(x, m, 34, 44); w = ms(4); o = p - L if own and p - L > w else p        # its own tap closes too hard: the piece just before it is taken instead
    one = x[o - w:o + L + w].copy(); low = sosfiltfilt(LOW, x)[o - w:o + L + w]
    shut = np.exp(-((np.arange(len(one)) - len(one) / 2) / ms(8)) ** 4); one = low * (1 - .4 * SHUT * shut) + (one - low) * (1 - SHUT * shut); y = x[:p + w]
    for _ in range(n): y = join(y, one, w)
    return join(y, x[p + L - w:], w)
def first(e, x, names):
    """One line. Back come the new sound and [(name's first sound, last sound + 1, [(sound, from, to)])] with the new times in samples."""
    ph, sp = e['ph'], spans(e); jobs = []; soft = set(); taken = [False] * len(ph); found = []; long = {n['say']: n['long'] - 1 for n in names if 'long' in n}
    for name in sorted({n['say'] for n in names}, key=lambda s: (-len(s), s)):
        for m in re.finditer(r'(?<![^\s])' + re.escape(name) + r'(?=[^\w]|$|z|s|ɪz)', ph):
            k, z = m.start(), m.end()
            if any(taken[k:z]): continue
            taken[k:z] = [True] * (z - k); found.append((k, z)); pause = z < len(ph) and ph[z] in '.,;:!?'; i = k; nth = 0; last = max(j for j in range(k, z) if ph[j] in VOWELS)
            while i < z:
                if ph[i] in VOWELS:
                    j = i
                    while j + 1 < z and (ph[j + 1] in VOWELS or ph[j + 1] == 'ː'): j += 1
                    end = pause and j >= last; at = (int(sp[i][1]), int(sp[j][2])); one = at if nth == 0 else one
                    if long.get(name) == nth: jobs.append((*at, 'vowel', LONG, 0))
                    elif ph[i:j + 1] not in ('ɔɪ', 'aɪ'):                                      # (diphthongs stay as they are; a short vowel is never stretched)
                        full = nth and j == z - 1                                                   # (a later vowel that ends the name)
                        if j == z - 1 and pause: at = (at[0], heard(x, *at))
                        if full and pause: soft.add((at[0], 'soft'))
                        want = (ALONE if end else SHORT) if nth == 0 else SHORT + 20 * pause if full else LATER[int(end), 0]
                        jobs.append((*at, 'vowel', want if full else min(want, (at[1] - at[0]) / 24), LESS if nth and not full else -even(x, one, at) if full else 0))
                    nth += 1; i = j
                elif ph[i] == 'r':
                    first = i == k or ph[i - 1] == ' '; jobs.append((int(sp[i][1]), int(sp[i][2]), 'r', first, START if first else INSIDE))
                    if pause and i == z - 1: jobs.append((int(sp[i][1]) + 1, int(sp[i][2]), 'fade', LAST_R, 0))
                i += 1
    cuts = []
    for a, b, kind, v, less in sorted(jobs, key=lambda t: t[0], reverse=True):                 # (from the last to the first, so that the times before stay right)
        if kind == 'fade':                                                                          # (done before the tap, which stands in front of it)
            g = np.interp(np.arange(a, b), [a, a + ms(v - 45), a + ms(v + 10)], [0, 0, -45]); x = x.copy(); x[a:b] *= 10 ** (g / 20); x[a + ms(v + 10):b] = 0; continue
        if kind == 'r': before = len(x); x = tap(x, a, b, v, less); cuts.append((b, before - len(x))); continue
        if (a, 'soft') in soft and b - a >= ms(v): x = x.copy(); x[a + ms(v):b + ms(80)] = 0; b = a + ms(v); cut = 0        # (its full part stays, the quiet tail goes)
        else: x, cut = length(x, a, b, v)
        cuts.append((b, cut))
        if (a, 'soft') in soft: c = b - cut; x = x.copy(); x[c - ms(40):c] *= .5 + .5 * np.cos(np.linspace(0, np.pi, ms(40))); x[c:c + ms(60)] = 0      # (a sudden end sounds like a t)
        if less: c = min(len(x), b - cut); g = np.interp(np.arange(a, c), [a, a + ms(12), c - ms(12), c], [0, 1, 1, 0]); x = x.copy(); x[a:c] *= 10 ** (-less * g / 20)
    now = lambda t: t - sum(c for b, c in cuts if b <= t + 1)
    return x, [(k, z, [(c, now(a), now(b)) for c, a, b in sp[k:z]]) for k, z in sorted(found)]
STOP=set('sʃxtʧzʤ ')                       # sounds without a steady voice: the pitch is bent between them
lev=lambda x,a,b:10*np.log10(np.mean(x[int(a):int(b)]**2)+1e-12)
def gain(x,a,b,db):
    a,b=int(a),int(b); w=min(ms(12),(b-a)//3); g=np.interp(np.arange(a,b),[a,a+w,b-w,b],[0,1,1,0]); x=x.copy(); x[a:b]*=10**(db*g/20); return x
def groups(s):
    g=[]
    for c,a,b in s:
        if c in 'ːˈ' and g and (c=='ː'): g[-1]=(g[-1][0]+c,g[-1][1],b)
        elif c=='ˈ': continue
        elif c in 'ɪ' and g and g[-1][0] in('ɔ',): g[-1]=(g[-1][0]+c,g[-1][1],b)
        else: g.append((c,a,b))
    return g
def hz(x,a,b): v=[f for _,f in track(x,int(a),int(b))]; return float(np.median(v)) if v else 0
def ends(y,s,pause,after,ng=100):
    """Before a pause: a last n, m or l lasts 125 ms, ng `ng` ms ("ng_end" in names.json), ой 210 ms; the у of Жур at most JUR."""
    def cut(i,j,want):
        nonlocal y
        a,b=s[i][1],s[j][2]
        if (b-a)/24-want<8: return
        y,c=length(y,a,b,want); b-=c
        for q in s[i:j]: q[2]=min(q[2],b)
        s[j][2]-=c
        for q in s[j+1:]+after: q[1]-=c; q[2]-=c
    if not pause: return y
    if s[-1][0] in 'nŋml':
        a,b=int(s[-1][1]),int(s[-1][2]); u,v=(ng-55,ng) if s[-1][0]=='ŋ' else (75,135); g=np.interp(np.arange(a,b),[a,a+ms(u),a+ms(v)],[0,0,-45]); y=y.copy(); y[a:b]*=10**(g/20); y[a+ms(v):b]=0
        if b<a+ms(v+40): y[b:b+ms(80)]*=np.interp(np.arange(ms(80)),[0,ms(25)],[10**(g[-1]/20),0])         # (a short label: the tail goes on fading in the pause)
    elif s[-1][0]=='ɪ' and s[-2][0]=='ɔ': s[-1][2]=heard(y,s[-1][1],s[-1][2],26); cut(len(s)-2,len(s)-1,210)
    elif len([q for q in s if q[0] in VOWELS])==1 and s[-1][0]=='r': i=next(i for i,q in enumerate(s) if q[0]=='ˈ'); cut(i,len(s)-2,JUR)
    return y
JUR=230          # (not shortened: a recogniser then hears "Joe")
def beats(y,a,b,less):
    """Takes about `less` ms out of the sound between a and b: single beats of the voice, spread evenly, so that neither pitch nor colour jumps."""
    a,b=int(a),int(b); f=hz(y,a,b) or 120; T0=1000/f; n=int(round(less/T0)); gone=0; w=ms(3)
    for i in range(n,0,-1):                              # (from the last to the first)
        m=a+(b-a)*i/(n+1); q,L,p=cycle(y,m,T0*.85,T0*1.15); y=join(y[:p+w],y[p+L-w:],w); gone+=L
    return y,gone
def shorter(y,s,want,after):
    """"shorter" in names.json: [ms less in the first vowel (with its stress mark), ms less in the r after its tap]."""
    i=next(i for i,q in enumerate(s) if q[0]=='ˈ' or q[0] in VOWELS); j=next(j for j in range(i,len(s)) if s[j][0] in VOWELS)
    while j+1<len(s) and (s[j+1][0] in VOWELS or s[j+1][0]=='ː'): j+=1
    if want[1] and s[j+1][0]=='r':
        a,b=int(s[j+1][1]),int(s[j+1][2]); y,c=beats(y,a+.3*(b-a),b,want[1]); s[j+1][2]-=c
        for q in s[j+2:]+after: q[1]-=c; q[2]-=c
    y,c=beats(y,s[i][1],s[j][2],want[0])
    for q in s[i:j+1]: q[2]=min(q[2],s[j][2]-c) if q is not s[j] else q[2]
    s[j][2]-=c; s[j][1]=min(s[j][1],s[j][2])
    for q in s[j+1:]+after: q[1]-=c; q[2]-=c
    return y
def first_as(y,s,want,after):
    """"first" in names.json: the first vowel, with its stress mark, lasts this many ms: [before a pause, elsewhere]."""
    i=next(i for i,q in enumerate(s) if q[0]=='ˈ' or q[0] in VOWELS); j=next(j for j in range(i,len(s)) if s[j][0] in VOWELS)
    while j+1<len(s) and (s[j+1][0] in VOWELS or s[j+1][0]=='ː'): j+=1
    a,b=s[i][1],s[j][2]; d=(b-a)/24-want
    if d<-6: y,g=more(y,a+ms(10),b-ms(8),-d); g=-g
    elif d>6: y,g=beats(y,a,b,d)
    else: return y
    for q in s[i:j+1]: q[2]=min(q[2],b-g) if q is not s[j] else q[2]
    s[j][2]-=g; s[j][1]=min(s[j][1],s[j][2])
    for q in s[j+1:]+after: q[1]-=g; q[2]-=g
    return y
FLOOR=24
def cut(y,s,jobs,after):
    """"cut" in names.json: [[sound, which one of them, ms less], ...]."""
    for c,n,less in jobs:
        i=[i for i,q in enumerate(s) if q[0]==c][n]; j=i
        while j+1<len(s) and s[j+1][0]=='ː': j+=1
        if less<0:                                                 # (a minus makes it longer)
            y,g=more(y,s[i][1]+ms(10),s[j][2]-ms(5),-less); s[j][2]+=g
            for q in s[j+1:]+after: q[1]+=g; q[2]+=g
            continue
        less=min(less,(s[j][2]-s[i][1])/24-FLOOR)                    # (never under FLOOR ms)
        if less<4: continue
        y,g=beats(y,s[i][1],s[j][2],less)
        for q in s[i:j+1]: q[2]=min(q[2],s[j][2]-g) if q is not s[j] else q[2]
        s[j][2]-=g; s[j][1]=min(s[j][1],s[j][2])
        for q in s[j+1:]+after: q[1]-=g; q[2]-=g
    return y
def nasal(y,s,gap,after,own=0,least=0):
    """A last ng inside a sentence sounds for about 80 ms (gap: the space after it, where the voice lets it ring on). In names.json, the two together in ms: "ng" at most, "ng_min" at least."""
    a,b=s[-1][1],s[-1][2]; less=(b-a+gap)/24-(own or 80)
    if least and (b-a+gap)/24<least-8:
        less=(b-a+gap)/24-least
        y,g=more(y,a+.2*(b-a),b,-less); s[-1][2]+=g
        for q in after: q[1]+=g; q[2]+=g
        return y
    if less<10: return y
    y,g=beats(y,a+.2*(b-a),b,min(less,(.8 if own else .4)*(b-a)/24)); s[-1][2]-=g
    for q in after: q[1]-=g; q[2]-=g
    return y
def deeper(y,s,db):
    """"tap" in names.json: the mouth closes this many dB further in the r."""
    a,b=next((int(q[1]),int(q[2])) for q in s if q[0]=='r'); d=dips(y,a,b,2); m=max(d,key=lambda q:q[1])[0] if d else (a+b)//2
    t=np.arange(len(y)); return y*10**(-db*np.exp(-((t-m)/ms(11))**4)/20)
def more(y,a,b,plus):
    """The opposite of beats: single beats of the voice said twice, spread evenly between a and b."""
    a,b=int(a),int(b); T0=1000/(hz(y,a,b) or 120); n=int(round(plus/T0)); got=0; w=ms(3)
    for i in range(n,0,-1):
        m=a+(b-a)*i/(n+1); q,L,p=cycle(y,m,T0*.85,T0*1.15); y=join(y[:p+L+w],y[p-w:],w); got+=L
    return y,got
def soft_r(y,s,less):
    """"soft_r" in names.json: the last р is this many ms shorter and ends without its sharp hiss, which makes "George" of a short Жур."""
    a=int(s[-1][1]); b=a+ms(55); y,c=beats(y,a,b,less); b-=c; s[-1][2]-=c; z=sosfiltfilt(butter(3,3000,'low',fs=R,output='sos'),y); w=np.clip((np.arange(len(y))-(b-ms(10)))/ms(20),0,1)*(np.arange(len(y))<s[-1][2]+ms(30)); return y*(1-w)+z*w
def loud(y,a,b,deep=9):
    """The part of a vowel that is really heard between a and b: within `deep` dB of its loudest 10 ms, between 250 and 3000 Hz."""
    z=sosfiltfilt(butter(2,[250,3000],'band',fs=R,output='sos'),y[max(0,int(a)-2400):int(b)+2400]); o=int(a)-max(0,int(a)-2400); n=int((b-a)/48); e=np.array([lev(z,o+i*48,o+i*48+240) for i in range(n)]); m=np.sort(e)[-max(3,n//6)]; k=np.where(e>m-deep)[0]
    c=int(np.argmax(e)); i=j=c
    while i-1 in k: i-=1
    while j+1 in k: j+=1
    return int(a)+i*48,int(a)+j*48+240,float(10*np.log10(np.mean(10**(e[i:j+1]/10))))
def same(y,s,want,after,pause):
    """"same" in names.json: the first two vowels are heard for this many ms, equally loud, at one pitch."""
    v=[i for i,q in enumerate(s) if q[0] in VOWELS]; i,j=v[0],v[1]
    def part(k): return loud(y,s[k][1]-ms(42 if k==i else 22),s[k][2]+(ms(6) if k==j else 0))
    for k in(j,i):
        for _ in range(3):
            a,b,_l=part(k); d=want-(b-a)/24
            if abs(d)<5: break
            y,g=more(y,a+ms(12),b-ms(8),d) if d>0 else beats(y,a+ms(12),b-ms(8),-d); g=g if d>0 else -g; s[k][2]+=g
            for q in s[k+1:]+after: q[1]+=g; q[2]+=g
    A,B=part(i),part(j); mid=(A[2]+B[2])/2; y=gain(y,A[0]-ms(14),max(A[1],s[i][2])+ms(4),mid-A[2]); y=gain(y,B[0]-ms(10),B[1]+ms(12),mid-B[2])
    A,B=part(i),part(j); top=lev(y,A[0]+ms(16),A[1]); on=lev(y,A[0]-ms(6),A[0]+ms(10))
    if on>top: y=gain(y,A[0]-ms(8),A[0]+ms(14),top-on)                     # (the Г doesn't strike harder than the vowel)
    h1,h2=hz(y,A[0],A[1]),hz(y,B[0],B[1]); h=(h1+h2)/2 if pause else max(h1,h2)*.98
    for a,b in((B[0],B[1]),(A[0],A[1])):
        try: y=bend(y,a+ms(3),b,lambda t:h*(.95+.05*min(1,t*4)) if a==A[0] else h)
        except Exception as x_: print('not bent',x_)
    return y
def stick(y,z,w=ms(4),look=ms(9)):
    """Joins z to y where the two waves fit best (z may lose up to 9 ms at its start)."""
    e=y[-2*w:]; k=max(range(0,look,2),key=lambda k:(e@z[k:k+2*w])/np.sqrt((e@e)*(z[k:k+2*w]@z[k:k+2*w])+1e-9)); return join(y,z[k:],w)
def colour(y,a,b,c,d):
    """Gives the vowel between a and b the colour of the one between c and d: the difference of their spectra as a soft filter, at most 12 dB."""
    a,b,c,d=map(int,(a,b,c,d)); F=np.array([0,200,375,525,700,900,1150,1650,2400,3200,4300,6000,12000]); E_=[(100,300),(300,450),(450,600),(600,800),(800,1000),(1000,1300),(1300,2000),(2000,2800),(2800,3600),(3600,5000),(5000,7000)]
    def sp(p,q): f,S=welch(y[p:q],R,nperseg=1024); return np.array([10*np.log10(S[(f>=u)&(f<v)].sum()+1e-15) for u,v in E_])
    g=sp(c,d)-sp(a,min(b,a+ms(90))); g=np.clip(g-g[0],-6,12); g=np.concatenate([[0],g,[g[-1]]]); H=firwin2(401,F/12000,10**(g/20)); lo=max(0,a-ms(200)); hi=min(len(y),b+ms(200)); z=y.copy(); z[lo:hi]=fftconvolve(y[lo:hi],H,'same')
    w=np.interp(np.arange(len(y)),[a-ms(10),a+ms(10),b-1,b+ms(10)],[0,1,1,0]); return y*(1-w)+z*w
def twin(y,s,raw,a0,pause,after,nxt=None):
    """"twin" in names.json: the vowel that ends the name is as long, as loud and of the same colour as the first one. Before a pause it gets the voice's own slow end back (raw sound, a0: where this vowel starts there; nxt: where the vowel ends and where the next word starts there, if there is one)."""
    v=[i for i,q in enumerate(s) if q[0] in VOWELS]; i,j=v[0],v[-1]; c,d=int(s[i][1])+ms(6),int(s[i][2])-ms(6); long=(s[i][2]-s[i][1])/24; a=int(s[j][1])
    if pause:
        old=int(s[j][2]); z=raw[int(a0):min(int(a0)+ms(420),int(nxt[1])-ms(4) if nxt else len(raw))].copy(); z,g=beats(z,ms(20),min(ms(170),len(z)-ms(20)),max(0,min(175,(len(z)-ms(20))/24)-long-25)); front=stick(y[:a+ms(12)],z[ms(8):]); b=a+ms(long+25)
        if nxt:                                                    # (more words follow: they stay as they are)
            go=old+int(nxt[1]-nxt[0])-ms(4); k=ms(6); front[-k:]*=np.linspace(1,0,k); rest=y[go:].copy(); rest[:ms(3)]*=np.linspace(0,1,ms(3)); y=np.concatenate([front,rest]); g=len(front)-go; stop=len(front)
            for q in after: q[1]+=g; q[2]+=g
        else: y=np.concatenate([front,np.zeros(ms(60))]); stop=len(y)+ms(60)
        b=min(b,stop-ms(12)); s[j][2]=b; end=min(a+ms(330),stop-ms(12)); h=hz(y,a-ms(60),a-ms(5)) or 120
        try: y=bend(y,a+ms(3),min(a+ms(190),stop-ms(20)),lambda t:h*(1-.09*t))            # (level with the rest of the name, only a little down)
        except Exception as x_: print('not bent',x_)
    else:
        b=int(s[j][2]); d_=long-(b-a)/24
        if abs(d_)>5:
            y,g=more(y,a+ms(10),b-ms(5),d_) if d_>0 else beats(y,a+ms(10),b-ms(5),-d_); g=g if d_>0 else -g; b+=g; s[j][2]=b
            for q in after: q[1]+=g; q[2]+=g
        end=b
    y=colour(y,a,end,c,d); g=lev(y,c,d)-lev(y,a+ms(6),a+ms(long)); w=np.interp(np.arange(len(y)),[a-ms(8),a+ms(8),end,end+ms(12)],[0,1,1,0 if not pause or nxt else 1]); return y*10**(np.clip(g,-4,8)*w/20)
def body(y,a,b,deep=9):
    """The body of an о between a and b: where 350 to 900 Hz are within `deep` dB of their loudest (a breath after т and a following ng are not)."""
    z=sosfiltfilt(butter(2,[350,900],'band',fs=R,output='sos'),y[max(0,int(a)-2400):int(b)+2400]); o=min(int(a),2400); e=np.array([lev(z,o+i*48,o+i*48+240) for i in range(int((b-a)/48))]); c=int(np.argmax(e)); i=j=c
    while i>0 and e[i-1]>e[c]-deep: i-=1
    while j+1<len(e) and e[j+1]>e[c]-deep: j+=1
    return int(a)+i*48,int(a)+j*48+240
def match(y,s,after):
    """"match" in names.json: the second vowel, before a last ng, gets the length, loudness, colour and pitch of the first (the ng starts 18 ms before the voice's own clock)."""
    v=[i for i,q in enumerate(s) if q[0] in VOWELS]; i,j=v[0],v[1]; a,b,_=loud(y,s[i][1]-ms(15),s[i][2]+ms(5)); c,_,_=loud(y,s[j][1]-ms(45),s[j][2]+ms(5)); d=int(s[j][2])-ms(18); g=(b-a)-(d-c)
    if abs(g)>120:
        y,q=(more if g>0 else beats)(y,c+ms(12),d-ms(8),abs(g)/24); g=q if g>0 else -q; d+=g; s[j][2]+=g
        for q in s[j+1:]+after: q[1]+=g; q[2]+=g
    y=colour(y,c,d,a,b); y=gain(y,c-ms(6),d+ms(6),float(np.clip(lev(y,a,b)-lev(y,c,d),-6,8))); h1,h2=hz(y,a,b),hz(y,c,d); h=h1*(.97 if h1/1.5<h2<h1*1.5 else .95)
    y=bend(y,c+ms(3),d,lambda t:h)
    for _ in range(2):                                             # (the two measured once more; most of all before a pause the second stays too short)
        p=body(y,s[i][1]-ms(15),s[i][2]+ms(10)); q=body(y,s[j][1]-ms(45),s[j][2]+ms(10)); g=((p[1]-p[0])-(q[1]-q[0]))/24
        if abs(g)<18: break
        y,k=(more if g>0 else beats)(y,q[0]+ms(8),q[1]-ms(6),abs(g)); k=k if g>0 else -k; s[j][2]+=k
        for t in s[j+1:]+after: t[1]+=k; t[2]+=k
    return y
def clean_ts(e,x,name,d,xd,at=None):
    """The ts of a name inside a sentence, taken from the same name after a pause (line d, sound xd): there it has its short silence and a sharp start. The length stays."""
    k=e['ph'].index(name) if at is None else at; kd=d['ph'].index(name); sp,sd=spans(e),spans(d); a,b=int(sp[k][1]),int(sp[k+1][2]); bd=int(sd[kd+1][2]); n=b-a; w=ms(4)
    v=lambda y,t:np.sqrt(np.mean(y[t+ms(10):t+ms(60)]**2)); z=xd[bd-n-w:bd+w]*v(x,b)/v(xd,bd); f=np.linspace(0,1,2*w); y=x.copy()
    h=10*np.log10(np.convolve(z**2,np.ones(72)/72,'same')+1e-12); on=int(np.argmax(h>h.max()-14)); g=ms(20)          # the hiss is 20 ms shorter, the silence before it longer
    z=np.concatenate([z[:w],np.zeros(g),z[w:on+ms(25)-w],z[on+ms(25)-w:on+ms(25)+w]*(1-f)+z[on+ms(25)+g-w:on+ms(25)+g+w]*f,z[on+ms(25)+g+w:]])
    z=np.concatenate([z[:len(z)-(len(z)-(n+2*w))],z[n+2*w:]])[:n+2*w] if len(z)!=n+2*w else z
    y[a+w:b-w]=z[2*w:-2*w]; y[a-w:a+w]=x[a-w:a+w]*(1-f)+z[:2*w]*f; y[b-w:b+w]=z[-2*w:]*(1-f)+x[b-w:b+w]*f; return y
def mend(e,x,names):
    y,found=first(e,x,names); ph=e['ph']
    found=[(k,z,[list(q) for q in q_]) for k,z,q_ in found]
    own={n['say']:n['shorter'] for n in names if 'shorter' in n}
    for n,(k,z,s) in enumerate(found):
        rest=[q for _,_,p in found[n+1:] for q in p]; w=ph[k:z]; me=next((q for q in names if q['say']==w),{})
        if w in own: y=shorter(y,s,own[w],rest)
        if 'first' in me: y=first_as(y,s,me['first'][0 if z>=len(ph) or ph[z] in '.,;:!?' else 1],rest)
        if 'cut' in me: y=cut(y,s,me['cut'],rest)
        if 'tap' in me: y=deeper(y,s,me['tap'])
        if s[-1][0]=='ŋ' and z<len(ph) and ph[z]==' ': sp=spans(e)[z]; y=nasal(y,s,sp[2]-sp[1],rest,me.get('ng',0),me.get('ng_min',0))
    for n,(k,z,s) in enumerate(found): y=ends(y,s,z<len(ph) and ph[z] in '.,;:!?',[q for _,_,p in found[n+1:] for q in p],next((q.get('ng_end',100) for q in names if q['say']==ph[k:z]),100))
    for k,z,s in found:
        g=groups(s); v=[q for q in g if q[0][0] in VOWELS]; pause=z<len(ph) and ph[z] in '.,;:!?'; w=''.join(c for c,_,_ in s)
        end=heard(y,g[-1][1],g[-1][2],24) if pause else int(g[-1][2]); last=v[-1]; b1=min(last[2],end) if g[-1]==last else last[2]
        # loudness: no later vowel quieter than the first, the first not above them
        if len(v)>1:
            one=lev(y,*v[0][1:]); two=lev(y,last[1],b1); d=one-two
            if d>0: y=gain(y,*v[0][1:],-min(3,d*.6)); y=gain(y,last[1],b1,min(3,d*.4))
        # pitch: level in the name, a little down before a pause, a little up inside the sentence
        p=[hz(y,q[1],min(q[2],b1) if q==last else q[2]) for q in v]; p=[q for q in p if q]; fall=12*np.log2(p[0]/p[-1]) if len(p)>1 else 0
        inside=not pause and z<len(ph) and ph[z+1:z+2] in 'hsʃftkp'; steep=not pause and not (inside and fall>1) and fall>2.2; tr=track(y,int(v[0][1]),int(v[0][2])); own=12*np.log2(tr[0][1]/tr[-1][1]) if len(tr)>3 else 0
        if len(v)>1 and ((pause and (fall>2 or own>2)) or (inside and fall>1) or steep):          # (one syllable has nothing to be even with)
            if pause: p0=float(np.clip(.86*p[0],112,150)); p1=p0*.86
            elif steep: p1=p[-1]*1.05; p0=p1*1.08                      # (the next word goes on lower: the name still falls, but only a little)
            else: m=float(np.mean(p)); p0,p1=m*.97,m*1.03
            t0,t1=v[0][1],end; run=[]
            for q in g:
                if q[0][0] in STOP: run.append(None)
                elif run and run[-1]: run[-1]=(run[-1][0],q[2]); 
                else: run.append((q[1],q[2]))
            for r in[q for q in run if q]:
                a,b=int(r[0]),int(min(r[1],end)); fin=g[-1][0]=='r' and b>g[-1][1]
                if fin: b=int(g[-1][1])+ms(15)
                if b-a<ms(45): continue
                try: y=bend(y,a+ms(4),b,lambda t:p0+(p1-p0)*min(1,max(0,((a+t*(b-a))-t0)/(t1-t0))))
                except Exception as x_: print('not bent',w,x_)
    for n,(k,z,s) in enumerate(found):
        me=next((q for q in names if q['say']==ph[k:z]),{}); rest=[q for _,_,p in found[n+1:] for q in p]; pause=z<len(ph) and ph[z] in '.,;:!?'
        if 'soft_r' in me and pause: y=soft_r(y,s,me['soft_r'])
        if 'twin' in me: sp=spans(e); last=[q for q in sp[k:z] if q[0] in VOWELS][-1]; go=next((q for q in sp[z:] if q[0] not in ' .,;:!?'),None); y=twin(y,s,x,last[1],pause,rest,(last[2],go[1]) if go else None)
        if 'match' in me: y=match(y,s,rest)
        if 'same' in me: y=same(y,s,me['same'],rest,pause)
    return y,found
def open_d(z,fz,l,fl):
    """Маншууд Эмэгеев: a last д that opens. From the line that runs on (l) comes the sound up to 20 ms after the opening, then 35 ms of silence, then Эмэгеев (z)."""
    d=lambda F:int(next(p for p in next(q for q in F if q[2][0][0]=='m')[2] if p[0]=='d')[1]); a,b=d(fl),d(fz); h=10*np.log10(np.convolve(sosfiltfilt(butter(2,3000,'high',fs=R,output='sos'),l)**2,np.ones(72)/72,'same')[a+ms(30):a+ms(120)]+1e-12); o=a+ms(30)+int(np.argmax(h>-55))
    w=np.convolve(z**2,np.ones(240)/240,'same'); g=b+ms(60)+int(np.argmin(w[b+ms(60):b+ms(170)])); head=l[:o+ms(20)].copy(); head[-ms(12):]*=.5+.5*np.cos(np.linspace(0,np.pi,ms(12))); return np.concatenate([head,np.zeros(ms(35)),z[g:]*np.minimum(1,np.arange(len(z)-g)/120)])
def line(job):
    """One file of the cache: the ts, the names, the д."""
    folder,key=job; get=lambda k:(json.load(open(f'{folder}/{k}.json')),np.fromfile(f'{folder}/{k}.raw.f32',np.float32).astype(float)); e,x=get(key)
    for name in SHARP:
        for m in re.finditer(r'(?<=\w )'+name,e['ph']): x=clean_ts(e,x,name,*get('ts-'+name),at=m.start())
    y,found=mend(e,x,NAMES)
    if 'link' in e: q,l=get(e['link']); l,fl=mend(q,l,NAMES+[dict(n,say=n['say']+n['link']) for n in NAMES if 'link' in n]); y=open_d(y,found,l,fl)
    y.astype(np.float32).tofile(f'{folder}/{key}.names.f32'); return len(found)
HERE=os.path.dirname(os.path.abspath(__file__)); NAMES=json.load(open(f'{HERE}/names.json')); SHARP=[n['say'] for n in NAMES if n.get('ts')]
if __name__=='__main__':
    folder=sys.argv[1]; keys=[f[:-5] for f in sorted(os.listdir(folder)) if f.endswith('.json') and not f.startswith(('ts-','link-'))]
    with ProcessPoolExecutor(6) as p: n=list(p.map(line,[(folder,k) for k in keys],chunksize=8))
    print(f'{sum(n)} names in {len(keys)} lines')
