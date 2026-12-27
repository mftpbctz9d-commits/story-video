import numpy as np,json,re,sys
from scipy.io import wavfile
from scipy import signal as S
SR=48000;rs=np.random.RandomState(3);C={}
def load(f):
    r,x=wavfile.read(f'au/{f}.wav');x=x.astype(np.float32)/32768;return S.resample_poly(x,2,1).astype(np.float32)
def clip(f):
    if f not in C:C[f]=load(f)
    return C[f]
P={};EP={}
def add(f,txt):
    """id: слово a b|слово b|...  (начало можно опускать = конец прошлого)"""
    for ln in txt.strip().split('\n'):
        i,q=ln.strip().split(': ',1);W=[];e=0
        for z in q.split('|'):
            u=z.split();n=[]
            while u and re.fullmatch(r'[\d.]+',u[-1]):n.insert(0,float(u.pop()))
            a,b=(n if len(n)==2 else (e,n[0]));W.append((' '.join(u),a,b));e=b
        P[i]=(f,W)
def ep(n,s):EP[n]=[(q.split(':')[0],float(q.split(':')[1])) for q in s.split()]
def bp(x,a,b,o=2):return S.sosfilt(S.butter(o,[a,b],'band',fs=SR,output='sos'),x)
def lp(x,a,o=2):return S.sosfilt(S.butter(o,a,'low',fs=SR,output='sos'),x)
def hp(x,a,o=2):return S.sosfilt(S.butter(o,a,'high',fs=SR,output='sos'),x)
def verb(x,t=.5,mix=.15,b=3500):
    n=int(t*SR);ir=lp(rs.randn(n)*np.exp(-np.arange(n)/n*6),b);ir/=np.sqrt((ir**2).sum());y=np.zeros(len(x)+n,np.float32);y[:len(x)]=x;return y+S.fftconvolve(np.pad(x,(0,n)),ir)[:len(y)]*mix
def pitch(x,f):
    # slow down by f then WSOLA-lite back
    n=int(len(x)/f);y=np.interp(np.arange(n)*f,np.arange(len(x)),x)
    w=2400;h=w//2;win=np.hanning(w);out=np.zeros(len(x)+2*w);r=1/f;p=0
    for o in range(0,len(x)-w,h):
        c=int(o*r)
        if o:
            best,bs=0,-1e9;ref=y[min(p+h,len(y)-w):][:h]
            for q in range(-500,501,20):
                z=y[max(0,c+q):][:h]
                if len(z)<h or len(ref)<h:continue
                v=float(np.dot(z,ref))
                if v>bs:bs,best=v,q
            c=max(0,c+best)
        z=y[c:c+w];out[o:o+len(z)]+=z*win[:len(z)];p=c
    return out[:len(x)]
def norm(x,l=.115):
    a=np.abs(x);m=x[a>a.max()*.08];return x*l/np.sqrt((m**2).mean())
def comp(x):return np.tanh(x*1.9)/1.75
def voice(i):
    f,ws=P[i];x=clip(f);a0,b0=ws[0][1],ws[-1][2]
    lo=max(0,a0-.10);hi=min(len(x)/SR,b0+.22)
    seg=x[int(lo*SR):int(hi*SR)].copy();e=np.sqrt(S.lfilter(np.ones(480)/480,1,seg**2)+1e-12)
    # trim to the quietest point at each edge
    k=int(.16*SR);h=int(np.argmin(e[:k])) if a0>.15 else 0;t=len(seg)-int(np.argmin(e[::-1][:int(.24*SR)]));seg=seg[h:t];lo+=h/SR
    n=240;seg[:n]*=np.linspace(0,1,n);seg[-n*2:]*=np.linspace(1,0,n*2)
    w=[(q,max(0,s-lo),min(len(seg)/SR,e_-lo)) for q,s,e_ in ws];c=f[0]
    j=len(w)-1
    while j>0:
        g0,g1=w[j-1][2],w[j][1];ex=g1-g0-.30
        if ex>.10:
            u0,u1=int((g0+.17)*SR),int((g0+.17+ex)*SR);q=480;m=seg[u0-q:u0]*np.linspace(1,0,q)+seg[u1-q:u1]*np.linspace(0,1,q);seg=np.concatenate([seg[:u0-q],m,seg[u1:]]);w=w[:j]+[(a_,b_-ex,c_-ex) for a_,b_,c_ in w[j:]]
        j-=1
    y=norm(hp(seg,70))
    if f in('S7',):y=pitch(y,.97);y=verb(norm(lp(y,2400),.12),1.2,.28,2400)
    elif f=='To':y=lp(norm(y,.12),1500);y=verb(norm(y,.14),.7,.22,1500)
    elif f=='Tk':y=verb(norm(lp(y,2600),.13),.4,.16,2200)
    elif f[0] in 'US':y=pitch(y,.94);y=verb(norm(y+.3*lp(y,200),.125),.9,.17,2800)
    elif f[0]=='R':y=verb(norm(pitch(y,1.09),.12),.4,.09)
    elif c=='r':
        y=pitch(y,.86);tt=np.arange(len(y))/SR;y=y*.78+.30*y*np.sin(2*np.pi*52*tt);d=int(.0071*SR);z=y.copy();z[d:]+=.42*y[:-d];d=int(.0113*SR);z[d:]+=.28*y[:-d];y=norm(np.tanh(z*2.2)/2,.13);y=verb(y,.7,.20,2600)
    elif c=='d':
        tt=np.arange(len(y))/SR;y=bp(y*(.45+.55*np.sign(np.sin(2*np.pi*92*tt))),320,4200);y=np.round(norm(y)*26)/26;y=verb(norm(y,.12),.5,.25)
    elif c=='v':y=bp(y,380,3300);y=np.tanh(norm(y)*2.6)/2.2+bp(rs.randn(len(y)),900,5000)*.012;y=verb(norm(y,.12),.25,.08)
    elif c in 'nVQ':y=verb(norm(y+.35*lp(y,190),.125),.25,.035)
    else:y=verb(norm(y,.12),.45,.09)
    return comp(y),len(seg)/SR,w
# ---- sfx
def tt(d):return np.arange(int(d*SR))/SR
def nz(d):return rs.randn(int(d*SR))
def boom(d=2.2,f=44):t=tt(d);return np.sin(2*np.pi*(f*t+38*(1-np.exp(-t*9))/9*2))*np.exp(-t*2.6)*.8+lp(nz(d),420)*np.exp(-t*7)*1.6
def hit(d=1.2):t=tt(d);return np.sin(2*np.pi*(58*t+10*(1-np.exp(-t*22))))*np.exp(-t*5)*.7+hp(nz(d),1800)*np.exp(-t*60)*.25
def clang(d=1.6,f=210):
    t=tt(d);return sum(np.sin(2*np.pi*f*r*t+r)*np.exp(-t*(3+r*1.2))*a for r,a in((1,.5),(1.83,.4),(2.71,.35),(3.9,.25),(5.3,.18),(7.1,.1)))*.5+hp(nz(d),2500)*np.exp(-t*50)*.4
def servo(d=.6,a=140,b=330):t=tt(d);f=a+(b-a)*t/d;p=2*np.pi*np.cumsum(f)/SR;return (S.sawtooth(p)*.3+S.square(p*2.01)*.12)*np.sin(np.pi*t/d)**.5*lp(np.ones(len(t)),3000)*.5
def dronehum(d,a=1.):t=tt(d);v=1+.03*np.sin(2*np.pi*3.1*t);p=2*np.pi*np.cumsum(118*v)/SR;x=S.sawtooth(p)*.25+S.sawtooth(p*1.013)*.25+S.sawtooth(p*2.02)*.12;return bp(x,90,1500)*np.minimum(1,np.minimum(t/.25,(d-t)/.3))*a
def beep(f=1500,d=.07):t=tt(d);return np.sin(2*np.pi*f*t)*np.minimum(1,(d-t)/.02)*.3
def lock():return np.concatenate([np.concatenate([beep(1300+i*70),np.zeros(int(g*SR))]) for i,g in enumerate((.18,.14,.10,.07,.05,.03))]+[beep(1900,.3)])
def whoosh(d=.6,lo=300,hi=3000):t=tt(d);e=np.sin(np.pi*t/d)**2;return bp(nz(d),lo,hi)*e*.8
def riser(d=2.):t=tt(d);p=2*np.pi*np.cumsum(60+240*(t/d)**2)/SR;return (S.sawtooth(p)*.16+S.sawtooth(p*1.007)*.16+hp(nz(d),1500)*.12)*(t/d)**2.2
def engine(d,f=38):t=tt(d);v=f*(1+.05*np.sin(2*np.pi*.7*t));p=2*np.pi*np.cumsum(v)/SR;x=S.sawtooth(p)*.4+S.square(p*.5)*.25+lp(nz(d),200)*1.1;return lp(x,480)*np.minimum(1,np.minimum(t/.3,(d-t)/.35))*.7
def crash(d=2.):t=tt(d);x=lp(nz(d),2600)*np.exp(-t*3.2)*1.1;x[:len(t)]+=boom(d)*.9;
def crash(d=2.2):
    t=tt(d);x=lp(nz(d),2600)*np.exp(-t*3.2)*1.2+boom(d)*.9
    for i in range(14):
        o=int(rs.uniform(.05,1.5)*SR);c=bp(nz(.09),500,4000)*np.exp(-tt(.09)*40)*.7*np.exp(-o/SR);x[o:o+len(c)]+=c[:len(x)-o]
    return x
def siren(d):t=tt(d);p=2*np.pi*np.cumsum(520+170*np.sin(2*np.pi*.42*t))/SR;return bp(S.square(p)*.3,400,2400)*np.minimum(1,np.minimum(t/.3,(d-t)/.5))*.5
def static(d):t=tt(d);x=hp(nz(d),900)*.16;x*=(rs.rand(int(d*24)+1)>.25).repeat(2000)[:len(t)]*.7+.3;return x*np.minimum(1,(d-t)/.1)
def heart(d,bpm=72):
    x=np.zeros(int(d*SR));q=lp(hit(.35),160)*1.3
    for k in np.arange(0,d-.6,60/bpm):
        for o,g in((0,1),(.2,.6)):i=int((k+o)*SR);z=x[i:i+len(q)];z+=q[:len(z)]*g
    return x
def tick(d,p=.5):
    x=np.zeros(int(d*SR));q=bp(nz(.03),1800,6000)*np.exp(-tt(.03)*160)*1.
    for k in np.arange(0,d-.05,p):i=int(k*SR);x[i:i+len(q)]+=q
    return x
def step():return lp(boom(.7,50),900)*.7+clang(.7,130)*.35
def bell(f,d=3.):t=tt(d);return sum(np.sin(2*np.pi*f*r*t)*np.exp(-t*q)*a for r,a,q in((1,.5,1.3),(2,.22,2.2),(3.01,.1,3.5)))*np.minimum(1,t/.008)
FX=dict(beep=beep,boom=boom,hit=hit,clang=clang,servo=servo,hum=dronehum,lock=lock,whoosh=whoosh,riser=riser,engine=engine,crash=crash,siren=siren,static=static,heart=heart,tick=tick,step=step,bell=bell)
def music(D,secs):
    """secs: list of (t0,t1,root,intensity)"""
    n=int(D*SR);L_=np.zeros(n);R_=np.zeros(n);t=np.arange(n)/SR
    for a,b,f,k in secs:
        i,j=int(a*SR),min(n,int((b+.6)*SR));q=t[i:j]-a;d=(j-i)/SR;e=np.minimum(1,np.minimum(q/.8,(d-q)/.6)).clip(0)
        pad=lambda s:sum(S.sawtooth(2*np.pi*f*r*(1+s*.0016*(z+1))*q+z)*g for z,(r,g) in enumerate(((1,.5),(1.5,.22),(2,.3),(2.378,.17),(3,.10))))
        sw=.6+.4*np.sin(2*np.pi*.11*q)
        L_[i:j]+=lp(pad(1),260+520*k)*e*sw*.16;R_[i:j]+=lp(pad(-1),260+520*k)*e*sw*.16
        if k>.45:
            bt=60/96/ (2 if k>.7 else 1);pl=lp(S.square(2*np.pi*f*q)*.6+S.sawtooth(2*np.pi*f*2*q)*.4,300+900*k)*np.exp(-((q%bt)/bt)*5)*e*.16*k;L_[i:j]+=pl;R_[i:j]+=pl
            z=lp(hit(.5),220)
            for m in np.arange(a,b-.3,60/96):
                o=int(m*SR);s=L_[o:o+len(z)];s+=z[:len(s)]*.35*k;s=R_[o:o+len(z)];s+=z[:len(s)]*.35*k
    return L_,R_
def theme(D,secs):
    # secs: (t0,t1,gain) soft major arpeggio + pad
    n=int(D*SR);o=np.zeros((2,n));ch=[(130.8,164.8,196.0,293.7),(110,164.8,220,261.6),(87.3,130.8,174.6,220),(98,146.8,196,246.9)]
    for a,b,g in secs:
        k=0;t=a
        while t<b-.2:
            c=ch[(k//8)%4];f=c[[0,2,1,3,2,1,3,2][k%8]]*2;y=bell(f,2.2)*.34*g;i=int(t*SR);y=y[:n-i];p=.25*(-1)**k;o[0,i:i+len(y)]+=y*(1-p);o[1,i:i+len(y)]+=y*(1+p)
            if k%8==0:
                q=tt(4.4);e=np.minimum(1,np.minimum(q/1.,(4.4-q)/1.2)).clip(0);y=lp(sum(S.sawtooth(2*np.pi*x*q*(1+.001*j)) for j,x in enumerate(c)),900)*e*.075*g;y=y[:n-i];o[:,i:i+len(y)]+=y
            k+=1;t+=.47
    return o
def lines(n):
    t=.12;o={};V=[]
    for i,g in EP[n]:
        y,d,w=voice(i);o[i]=dict(t0=t,t1=t+d,words=[(q,t+s,t+e_) for q,s,e_ in w]);V.append((t,y));t+=d+g
    return o,V,t
def build(n,cues,secs,D,V,warm=(),waltz=()):
    N=int(D*SR)+SR;v=np.zeros(N);fx=np.zeros((2,N))
    for t,y in V:i=int(t*SR);v[i:i+len(y)]+=y[:N-i]
    for c in cues:
        t,nm,g=c[:3];kw=c[3] if len(c)>3 else {};pan=kw.pop('pan',0) if kw else 0;y=FX[nm](**kw)*g;i=int(max(0,t)*SR);y=y[:N-i];fx[0,i:i+len(y)]+=y*(1-max(0,pan));fx[1,i:i+len(y)]+=y*(1+min(0,pan))
    ml,mr=music(D,secs);m=np.zeros((2,N));m[0,:len(ml)]=ml;m[1,:len(mr)]=mr
    if waltz:q_=hall(D,waltz);m[:,:q_.shape[1]]+=q_
    if warm:q_=theme(D,warm);m[:,:q_.shape[1]]+=q_
    bed=hp(m*1.15+fx*.46,42)
    act=np.zeros(N)
    for t,y in V:act[int(max(0,t-.06)*SR):int(t*SR)+len(y)]=1
    sm=lambda q,f:S.filtfilt(*S.butter(1,f,fs=SR),q)
    be=np.sqrt(sm((bed**2).mean(0),6).clip(1e-9));ve=np.zeros(N)
    for t,y in V:i=int(max(0,t-.06)*SR);j=min(N,int(t*SR)+len(y));ve[i:j]=np.sqrt((y**2).mean())
    g=np.where(act>0,np.minimum(1,ve*.27/be),1.);g=sm(g,9).clip(0,1)
    x=np.stack([v,v])+bed*g
    x=x[:,:int(D*SR)];x[:,-int(.05*SR):]*=np.linspace(1,0,int(.05*SR));x=np.tanh(x*1.5)/1.2
    wavfile.write(f'out/mix{n}.wav',SR,(x.T/np.abs(x).max()*.93*32767).astype(np.int16))
# ---------- extra foley
def ding(f=980,d=1.6):t=tt(d);return (np.sin(2*np.pi*f*t)*.5+np.sin(2*np.pi*f*2.76*t)*.2+np.sin(2*np.pi*f*5.4*t)*.08)*np.exp(-t*4)*np.minimum(1,t/.002)
def dingdong():x=np.zeros(int(2.4*SR));a=ding(880);b=ding(698);x[:len(a)]+=a;o=int(.42*SR);x[o:o+len(b)]+=b;return x*.8
def buzz(d=.6):t=tt(d);return np.sign(np.sin(2*np.pi*50*t))*.12*(rs.rand(int(d*40)+1)>.35).repeat(1200)[:len(t)]+hp(nz(d),2500)*.25*(rs.rand(int(d*40)+1)>.6).repeat(1200)[:len(t)]
def zap():t=tt(.35);return hp(nz(.35),1500)*np.exp(-t*12)*.9+np.sign(np.sin(2*np.pi*100*t))*.2*np.exp(-t*9)
def pump(d):t=tt(d);x=lp(S.sawtooth(2*np.pi*31*t),240)*.8+lp(nz(d),500)*.4;return x*(.75+.25*np.sin(2*np.pi*3.1*t))*np.minimum(1,np.minimum(t/.4,(d-t)/.4))
def paper(d=.35):t=tt(d);return bp(nz(d),1800,9000)*(np.sin(np.pi*t/d)**2)*(.5+.5*np.sign(np.sin(2*np.pi*23*t)))*.55
def scrib(d):t=tt(d);return bp(nz(d),2500,7500)*(.35+.65*np.abs(np.sin(2*np.pi*3.7*t)))*.22*np.minimum(1,np.minimum(t/.05,(d-t)/.05))
def steps(d,p=.3,g=1.):
    x=np.zeros(int(d*SR));q=lp(nz(.09),900)*np.exp(-tt(.09)*45)*1.3+bp(nz(.09),1500,4000)*np.exp(-tt(.09)*90)*.3
    for i,k in enumerate(np.arange(.02,d-.12,p)):o=int(k*SR);x[o:o+len(q)]+=q*g*(1 if i%2 else .8)
    return x
def thud():t=tt(.5);return np.sin(2*np.pi*(62*t))*np.exp(-t*11)*.9+lp(nz(.5),700)*np.exp(-t*22)*1.1
def pop_():t=tt(.12);return np.sin(2*np.pi*(420+900*t/.12)*t)*np.exp(-t*30)*.5
def scr():t=tt(1.);p=2*np.pi*np.cumsum(220+900*t**2)/SR;return (S.sawtooth(p)*.12+S.sawtooth(p*1.06)*.12+S.sawtooth(p*1.41)*.1)*np.minimum(1,t/.02)*np.exp(-t*2.2)
def burn(d=1.2):t=tt(d);return (bp(nz(d),700,6000)*(rs.rand(int(d*90)+1)**4).repeat(534)[:len(t)]*1.6+lp(nz(d),500)*.4)*np.sin(np.pi*t/d)
def rattle(d):t=tt(d);return bp(nz(d),500,3500)*(np.sin(2*np.pi*17*t)>.3)*.35+lp(nz(d),120)*1.6
FX.update(dingdong=dingdong,ding=ding,buzz=buzz,zap=zap,pump=pump,paper=paper,scrib=scrib,steps=steps,thud=thud,pop=pop_,scr=scr,burn=burn,rattle=rattle)
def _w(n,kw):return kw
def hall(D,secs):
    """тихий тревожный вальс: пиццикато + челеста; secs (t0,t1,gain,mode)"""
    n=int(D*SR);o=np.zeros((2,n));A=[(220,261.6,329.6),(174.6,220,261.6),(146.8,174.6,220),(164.8,207.7,246.9)]
    pl=lambda f,d=.5:(np.sin(2*np.pi*f*tt(d))+.4*np.sin(4*np.pi*f*tt(d))+.18*np.sin(6*np.pi*f*tt(d)))*np.exp(-tt(d)*9)*np.minimum(1,tt(d)/.003)
    for a,b,g,bt in secs:
        k=0;t=a
        while t<b-.1:
            c=A[(k//6)%4];q=k%3;ys=[(pl(c[0]/2,.7)*.5,0)] if q==0 else [(pl(c[1])*.2,-.3),(pl(c[2])*.2,.3)]
            if k%6 in(2,3,5):ys.append((bell(c[(k//2)%3]*4,1.1)*.13,.4))
            i=int(t*SR)
            for y,p in ys:y=y[:n-i]*g;o[0,i:i+len(y)]+=y*(1-max(0,p));o[1,i:i+len(y)]+=y*(1+min(0,p))
            k+=1;t+=bt
    return o
