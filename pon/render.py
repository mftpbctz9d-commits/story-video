import sys,json,subprocess,os,cv2,numpy as np
import snd as audio,lines,sets
from sets import *
import lines2,sh3,sh4
MD={3:sh3,4:sh4}
try:
    import sh11;MD[11]=sh11
    import sh21;MD[21]=sh21
except ImportError:pass
import lines3,importlib
for _n in(5,6,7,8,31,32,41,42):
    if os.path.exists(f'sh{_n}.py'):MD[_n]=importlib.import_module(f'sh{_n}')
NEW=(5,6,7,8,31,32,41,42)
FPS=30;COL={'Л':(1,.80,.26),'У':(.64,.82,1),'Г':(1,.56,.50),'З':(.88,.74,1),'Р':(.72,.95,.66),'С':(1,.36,.32),'П':(1,.70,.42),'N':(1,.82,.25),'O':(.6,.9,1)}
SPK=dict(a='Л',b='У',c='Г',d='З',e='Р',f='С',g='П',h='У',i='Л',j='Г',x='N',y='O',q='Л',u='O',k='У',r='N',p='N',o='O',v='N',w='З',m='Р',t='П',l='N',n='O',s='С',z='П')
def setup(n):
    ls,V,D=audio.lines(n);w=lambda l,i:ls[l]['words'][i][1];z=lambda l:ls[l]['t1'];m_=MD[n];C=getattr(m_,f'cuts{n}')(n,w,z);env={}
    for (l,_),(t0,y) in zip(audio.EP[n],V):k=audio.SR//FPS;m=len(y)//k;e=np.sqrt((y[:m*k].reshape(m,k)**2).mean(1));env[l]=(t0,np.clip(e/(np.percentile(e,92)+1e-6),0,1))
    def mouth(l):t0,e=env[l];i=int((TM['T']-t0)*FPS);v=e[i] if 0<=i<len(e) else 0;return float(v if v>.16 else 0)*.8
    TM['mouth']=mouth;B_=[c[0] for c in C]+[D];assert all(b>a for a,b in zip(B_,B_[1:])),[(i,round(a,2),round(b,2)) for i,(a,b) in enumerate(zip(B_,B_[1:])) if b<=a]
    caps=[]
    for l,_ in audio.EP[n]:
        g=[]
        for x in ls[l]['words']:
            if g and (len(g)>=3 or sum(len(u[0])+1 for u in g)+len(x[0])>21 or g[-1][0][-1] in '.?!…' or (g[-1][0][-1]==',' and len(g)>1)):caps.append((g,l));g=[]
            g.append(x)
        caps.append((g,l))
    return C,B_,D,caps,w,z,getattr(m_,f'shakes{n}')(w,z)
r=np.random.RandomState(1);g=cv2.GaussianBlur(r.randn(H,W).astype(np.float32),(0,0),.8);g2=cv2.resize(r.randn(H//6,W//6).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);v=((xx-540)/760)**2+((yy-900)/1300)**2;GR=[]
for s in range(3):m=np.clip(248+np.roll(g,s*311,1)*6+np.roll(g2,s*97,0)*3-80*np.clip(v-.35,0,1.2)**1.2,0,255).astype(np.uint8);GR.append(cv2.merge([m,m,m]))
def caption(a,caps,T,n=3):
    if n==21:return capp(a,caps,T)
    bar=n==11
    for i,(g,l) in enumerate(caps):
        nx=caps[i+1][0][0][1] if i+1<len(caps) else 1e9;e=min(g[-1][2]+.45,nx-.02)
        if g[0][1]-.06<=T<e:
            c=a.c;c.select_font_face('PRubik',0,0);size=70;ws=[x[0] for x in g]
            f=lambda:sum(c.text_extents(x)[4] for x in ws)+size*.28*(len(ws)-1)
            c.set_font_size(size)
            while f()>940:size-=3;c.set_font_size(size)
            tw=f();x=-tw/2;k=.9+.1*back((T-g[0][1]+.06)/.14);a.push(540,1440,k)
            for q,s_ in enumerate(ws):
                wq=c.text_extents(s_)[4];c.move_to(x,0);c.text_path(s_);c.set_line_join(1);c.set_line_width(26);c.set_source_rgb(.07,.05,.13);c.stroke_preserve();c.set_source_rgb(*(COL[SPK['o' if n==11 and l[0]=='k' else l[0]]] if g[q][1]-.03<=T else (1,1,1)));c.fill();x+=wq+size*.28
            a.pop();return
def capp(a,caps,T):
    for i,(g,l) in enumerate(caps):
        nx=caps[i+1][0][0][1] if i+1<len(caps) else 1e9;e=min(g[-1][2]+.45,nx-.02)
        if g[0][1]-.06<=T<e:
            c=a.c;c.select_font_face('PHand',0,0);size=80;ws=[x[0] for x in g];f=lambda:sum(c.text_extents(x)[4] for x in ws)+size*.30*(len(ws)-1);c.set_font_size(size)
            while f()>860:size-=3;c.set_font_size(size)
            tw=f();x=-tw/2;rr=((i*37)%7-3)*.006;q=tw/2+46;a.push(540,1440,1,rr)
            for dx,dy,al in((10,14,.18),(7,9,.22)):a.path([(-q+dx,-78+dy),(q+dx,-84+dy),(q-8+dx,-20+dy),(q+6+dx,40+dy),(-q+8+dx,44+dy),(-q-6+dx,-10+dy)],True,False,False);a.col((0,0,0),al);c.fill()
            a.path([(-q,-78),(q,-84),(q-8,-20),(q+6,40),(-q+8,44),(-q-6,-10)],True,False,False);a.col((.96,.93,.86));c.fill()
            for k,s_ in enumerate(ws):
                wq=c.text_extents(s_)[4];act=g[k][1]-.03<=T<(g[k+1][1]-.03 if k+1<len(g) else 1e9);c.move_to(x,6);c.set_source_rgb(*((.90,.32,.08) if act else (.12,.15,.26)));c.show_text(s_);x+=wq+size*.30
            a.pop();return
class Rn:
    def __init__(s,n):
        s.n=n;s.C,s.B,s.D,s.caps,w,z,s.sh=setup(n);s.S=surf(W,H);s.L=surf(W//4,H//4);s.N=int(s.D*FPS);s.buf=np.frombuffer(s.S.get_data(),np.uint8).reshape(H,W,4);s.lb=np.frombuffer(s.L.get_data(),np.uint8).reshape(H//4,W//4,4)
    def frame(s,f):
        T=f/FPS;TM['T']=T;i=max(q for q in range(len(s.C)) if s.B[q]<=T+1e-6);t=T-s.B[i];d=s.B[i+1]-s.B[i];lc=cairo.Context(s.L);lc.set_source_rgb(0,0,0);lc.paint();lc.set_operator(cairo.OPERATOR_ADD)
        a=A(s.S,int(T*7),lc);a.amp=.9;a.col(OUT);a.c.paint();sx=sy=0
        for t0,am in s.sh:
            if t0<=T<t0+.7:e=am*math.exp(-(T-t0)*6);sx+=e*math.sin(T*97);sy+=e*math.cos(T*83)
        a.push(540+sx,960+sy,1.04 if (sx or sy) else 1);a.c.translate(-540,-960);s.C[i][1](a,t,t/d,d);a.pop();s.S.flush();s.L.flush();im=cv2.cvtColor(s.buf,cv2.COLOR_BGRA2RGB);l=cv2.cvtColor(s.lb,cv2.COLOR_BGRA2RGB)
        if l.any():im=cv2.add(im,cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(l,(0,0),3),(W,H),interpolation=cv2.INTER_LINEAR),alpha=.72))
        if s.n in NEW:
            q=cv2.resize(im,(W//6,H//6),interpolation=cv2.INTER_AREA);q=cv2.subtract(q,(172,172,172,0));q=cv2.GaussianBlur(q,(0,0),9);im=cv2.add(im,cv2.convertScaleAbs(cv2.resize(q,(W,H),interpolation=cv2.INTER_LINEAR),alpha=1.0))
        im=cv2.multiply(im,GR[(f//3)%3],scale=1/250.);s.buf[...]=cv2.cvtColor(im,cv2.COLOR_RGB2BGRA);s.S.mark_dirty();a=A(s.S,0);a.amp=0;caption(a,s.caps,T,s.n);s.S.flush();return cv2.cvtColor(s.buf,cv2.COLOR_BGRA2RGB)
if __name__=='__main__':
    n=int(sys.argv[1]);R_=Rn(n)
    if sys.argv[2]=='sheet':
        a_,b_=(int(sys.argv[3]),int(sys.argv[4]));th=[]
        for i in range(a_,min(b_,len(R_.C))):
            for u in (json.loads(sys.argv[5]) if len(sys.argv)>5 else [.6]):f=int((R_.B[i]+(R_.B[i+1]-R_.B[i])*u)*FPS);im=cv2.resize(R_.frame(f),(300,533),interpolation=cv2.INTER_AREA);cv2.putText(im,f'{i}',(8,30),0,.9,(255,255,0),2);th.append(im)
        while len(th)%7:th.append(np.zeros_like(th[0]))
        cv2.imwrite(f'sheet{n}_{a_}.jpg',cv2.cvtColor(np.vstack([np.hstack(th[q:q+7]) for q in range(0,len(th),7)]),cv2.COLOR_RGB2BGR))
    elif sys.argv[2]=='one':
        for q in sys.argv[3:]:cv2.imwrite(f'one{n}_{q}.jpg',cv2.cvtColor(R_.frame(int(float(q)*FPS)),cv2.COLOR_RGB2BGR))
    else:
        a_,b_=int(sys.argv[2]),min(int(sys.argv[3]),R_.N);out=f'scenes/e{n}_{a_:05d}.mp4';tmp=out[:-4]+'.tmp.mp4';p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -g 60 -threads 1 {tmp}'.split(),stdin=subprocess.PIPE)
        for f in range(a_,b_):p.stdin.write(R_.frame(f).tobytes())
        p.stdin.close();assert p.wait()==0;os.rename(tmp,out)
