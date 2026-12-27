import cairocffi as cairo, math, random, numpy as np
from functools import lru_cache
W,H=1080,1920
INK=(.065,.06,.075);PAPER=(.93,.885,.80);SKIN=(.945,.86,.755);G1=(.60,.575,.54);G2=(.36,.345,.345);G3=(.205,.198,.21)
RUST=(.90,.355,.10);RUSTD=(.56,.20,.07);WHITE=(1,.985,.94);NIGHT=(.12,.115,.14)
_n=np.random.RandomState(7).uniform(-1,1,8192).tolist()
def mix(a,b,t):return tuple(x+(y-x)*t for x,y in zip(a,b))
def clamp(x,a=0.,b=1.):return max(a,min(b,x))
def ease(x):x=clamp(x);return x*x*(3-2*x)
def eout(x):x=clamp(x);return 1-(1-x)**3
def back(x):x=clamp(x);return 1+2.7*(x-1)**3+1.7*(x-1)**2
class A:
    """ink artist: cairo context + boil + light layer"""
    def __init__(s,surf,boil=0,light=None):
        s.c=cairo.Context(surf);s.k=1.;s.boil=boil;s.i=0;s.amp=2.0;s.c.set_line_join(cairo.LINE_JOIN_ROUND);s.c.set_line_cap(cairo.LINE_CAP_ROUND)
        s.l=light;s.st=[]
        if light is not None:light.set_line_cap(cairo.LINE_CAP_ROUND)
    def push(s,x=0,y=0,k=1.,r=0.,kx=1.,ky=1.):
        k=max(k,1e-3) if not isinstance(k,complex) else 1e-3;s.c.save();s.c.translate(x,y);s.c.rotate(r);s.c.scale(k*kx,k*ky);s.st.append(s.k);s.k*=k
    def pop(s):s.c.restore();s.k=s.st.pop()
    def j(s,p):
        s.i+=1;q=(s.i*37+s.boil*911)%8190;a=s.amp/s.k*min(1,s.k*1.6);return p[0]+_n[q]*a,p[1]+_n[q+1]*a
    def path(s,pts,closed=True,smooth=False,jit=True):
        c=s.c;p=[s.j(q) for q in pts] if jit else pts;c.new_path();n=len(p)
        if not smooth:
            c.move_to(*p[0])
            for q in p[1:]:c.line_to(*q)
            if closed:c.close_path()
        else:
            c.move_to(*p[0]);g=(lambda i:p[i%n]) if closed else (lambda i:p[max(0,min(n-1,i))])
            for i in range(n if closed else n-1):
                a,b,d,e=g(i-1),g(i),g(i+1),g(i+2)
                c.curve_to(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,d[0],d[1])
            if closed:c.close_path()
    def lw(s,w):s.c.set_line_width(w*max(.28,min(1.25,s.k**.55))/s.k)
    def col(s,f,a=1.):s.c.set_source_rgba(f[0],f[1],f[2],a)
    def sh(s,pts,fill=None,w=7,smooth=False,closed=True,stroke=INK,shade=None,a=1.):
        """fill+ink outline; shade=(color,[pts],smooth) clipped shadow(s)"""
        s.path(pts,closed,smooth);c=s.c
        if fill is not None:s.col(fill,a);c.fill_preserve()
        if shade:
            keep=c.copy_path();c.save();c.clip()
            for f,sp,sm in shade:
                s.path(sp,True,sm);s.col(f);c.fill()
            c.restore();c.new_path();c.append_path(keep)
        if w:s.lw(w);s.col(stroke);c.stroke()
        else:c.new_path()
    def ln(s,pts,w=6,col=INK,smooth=False,a=1.):s.path(pts,False,smooth);s.lw(w);s.col(col,a);s.c.stroke()
    def el(s,x,y,rx,ry=None,fill=None,w=6,stroke=INK,rot=0,a=1.):
        ry=rx if ry is None else ry;n=10;ca,sa=math.cos(rot),math.sin(rot)
        pts=[(x+math.cos(t)*rx*ca-math.sin(t)*ry*sa,y+math.cos(t)*rx*sa+math.sin(t)*ry*ca) for t in [i*2*math.pi/n for i in range(n)]]
        s.sh(pts,fill,w,True,True,stroke,a=a)
    def taper(s,p0,p1,w,col=INK,bend=0):
        dx,dy=p1[0]-p0[0],p1[1]-p0[1];L=math.hypot(dx,dy) or 1;nx,ny=-dy/L,dx/L;mx,my=(p0[0]+p1[0])/2+nx*bend,(p0[1]+p1[1])/2+ny*bend
        s.path([p0,(mx+nx*w/2,my+ny*w/2),p1,(mx-nx*w/2,my-ny*w/2)],True,True);s.col(col);s.c.fill()
    def hatch(s,x,y,w,h,n=8,ang=.6,lw=3,col=INK,a=1.):
        for i in range(n):
            t=(i+.5)/n;xx=x+w*t;hh=h*(.6+.4*abs(_n[(i*13+int(x))%8000]));s.ln([(xx,y),(xx-hh*ang,y+hh)],lw,col,a=a)
    def dev(s,x,y):return s.c.user_to_device(x,y)
    # light layer (quarter res)
    def glow(s,x,y,r,col=RUST,a=.9):
        if s.l is None:return
        X,Y=s.dev(x,y);R=r*s.k*s.cam;l=s.l;g=cairo.RadialGradient(X/4,Y/4,0,X/4,Y/4,max(1,R/4));g.add_color_stop_rgba(0,*col,a);g.add_color_stop_rgba(.35,*col,a*.42);g.add_color_stop_rgba(1,*col,0);l.set_source(g);l.arc(X/4,Y/4,max(1,R/4),0,7);l.fill()
    def beam(s,x,y,ang,length,spread,col=WHITE,a=.5):
        if s.l is None:return
        pts=[(x,y),(x+math.cos(ang-spread)*length,y+math.sin(ang-spread)*length),(x+math.cos(ang+spread)*length,y+math.sin(ang+spread)*length)]
        d=[s.dev(*p) for p in pts];l=s.l;e=s.dev(x+math.cos(ang)*length,y+math.sin(ang)*length)
        g=cairo.LinearGradient(d[0][0]/4,d[0][1]/4,e[0]/4,e[1]/4);g.add_color_stop_rgba(0,*col,a);g.add_color_stop_rgba(1,*col,0);l.set_source(g)
        l.move_to(d[0][0]/4,d[0][1]/4);l.line_to(d[1][0]/4,d[1][1]/4);l.line_to(d[2][0]/4,d[2][1]/4);l.close_path();l.fill()
    cam=1.
# ------------------------------------------------ people
EYEC=[WHITE,(.86,.95,1)]
def eye(a,x,y,w,h,op,gx,gy,iris=INK,lash=9,flip=1,tear=0):
    if op<.12:
        a.ln([(x-w,y),(x,y+h*.42),(x+w,y-2)],lash,smooth=True);a.taper((x+flip*w*.8,y),(x+flip*w*1.25,y-8),7);return
    hh=h*op;pts=[(x-w,y+4),(x-w*.45,y-hh*.85),(x+w*.35,y-hh),(x+w,y-2),(x+w*.45,y+hh*.72),(x-w*.4,y+hh*.75)]
    a.path(pts,True,True);c=a.c;a.col(WHITE);c.fill_preserve();c.save();c.clip()
    r=h*.74;ix,iy=x+gx*w*.42,y+gy*h*.4
    a.col(iris);c.arc(ix,iy,r,0,7);c.fill();a.col(INK);c.arc(ix,iy,r*.55,0,7);c.fill()
    a.col(WHITE);c.arc(ix-r*.34,iy-r*.36,r*.27,0,7);c.fill();c.arc(ix+r*.4,iy+r*.35,r*.12,0,7);c.fill()
    a.col(INK,.30);c.rectangle(x-w*1.2,y-hh*1.1,w*2.4,hh*.5);c.fill();c.restore()
    a.ln(pts[:4],lash,smooth=True);a.ln([pts[4],pts[5]],lash*.35,smooth=True)
    a.taper((x+flip*w*.75,y-hh*.55),(x+flip*w*1.35,y-hh*.75),9)
    if tear:a.sh([(x-6,y+hh*.8),(x+6,y+hh*.8),(x+11,y+hh*.8+tear*74),(x-2,y+hh*.8+tear*82)],WHITE,3,True)
def mouth(a,x,y,w,op,curve=0,teeth=True,col=(.28,.08,.07)):
    if op<.08:a.ln([(x-w,y+curve*.3),(x-w*.2,y-curve*.35),(x+w,y+curve)],8,smooth=True);a.ln([(x-w*.35,y+22),(x+w*.35,y+22)],4);return
    h=op*w*1.05;pts=[(x-w,y),(x-w*.5,y-h*.34),(x+w*.5,y-h*.34),(x+w,y),(x+w*.55,y+h*.72),(x-w*.55,y+h*.72)]
    a.path(pts,True,True);c=a.c;a.col(col);c.fill_preserve();c.save();c.clip()
    if teeth:a.col(WHITE);c.rectangle(x-w,y-h*.5,w*2,h*.34);c.fill()
    a.col((.72,.27,.20));c.arc(x,y+h*.85,w*.6,0,7);c.fill();c.restore()
    a.path(pts,True,True);a.lw(8);a.col(INK);c.stroke()
def e(**k):
    d=dict(op=1.,gx=0.,gy=0.,brow=0.,bang=0.,m=0.,mc=0.,turn=.25,tear=0,sweat=0);d.update(k);return d
FACE=[(0,196),(-72,168),(-128,92),(-150,-10),(-138,-120),(0,-190),(138,-120),(150,-10),(128,92),(72,168)]
def brow(a,x,y,w,d,ang,th=17,col=INK):
    a.sh([(x-w,y+ang*d),(x-w*.2,y-14+ang*d*.1),(x+w,y-6-ang*d),(x+w*.9,y+4-ang*d),(x-w*.1,y+th*.35+ang*d*.1),(x-w,y+th*.7+ang*d)],col,1,True)
def maya(a,x,y,k,r=0,sc=RUST,hood=True,hair=INK,skin=SKIN,**E):
    E=e(**E);t=E['turn']*46;a.push(x,y,k,r)
    if hood:
        a.sh([(-215,120),(-250,-60),(-190,-250),(-20,-322),(170,-270),(250,-90),(225,110),(150,240),(-150,240)],RUST,10,True,shade=[(RUSTD,[(-260,-330),(-120,-300),(-185,-60),(-150,250),(-270,250)],True)])
        a.sh([(-172,130),(-196,-50),(-150,-190),(0,-250),(150,-195),(196,-50),(172,130),(90,215),(-90,215)],(.13,.07,.06),6,True)
        a.ln([(205,-190),(228,-70),(212,60)],5,RUSTD,True);a.ln([(-120,-268),(0,-296),(90,-282)],5,(1,.62,.36),True)
    if hair==INK:a.sh([(-150,-20),(-165,60),(-140,140),(-90,170),(-80,0)],hair,4,True);a.sh([(150,-20),(165,60),(145,150),(100,170),(80,0)],hair,4,True)
    a.sh(FACE,skin,8,True,shade=[(mix(skin,(.48,.30,.28),.55),[(-170,-190),(-78+t*.9,-150),(-104+t*.8,0),(-70+t*.6,90),(-20,205),(-170,205)],True),(mix(skin,(.48,.30,.28),.55),[(-150,-190),(150,-190),(150,-78),(60,-52),(-20,-66),(-150,-40)],True)])
    a.c.save();a.path(FACE,True,True);a.c.clip();a.col((.93,.50,.36),.34)
    for s in(-1,1):a.c.arc(t+s*82,58,34,0,7);a.c.fill()
    a.c.restore()
    for s in(-1,1):
        eye(a,t+s*68,4,47,41,E['op'],E['gx'],E['gy'],(.42,.22,.12),10,s,E['tear'] if s>0 else E['tear']*.6)
        brow(a,t+s*70,-66-E['brow']*22,44,E['bang']*20*s,1,17)
    a.ln([(t*1.35+4,42),(t*1.5+16,74),(t*1.3+2,82)],6,smooth=True)
    mouth(a,t*1.15,126,34+E['m']*10,E['m'],E['mc'])
    for q in((-92,40),(-76,52),(-104,56),(70,46),(92,40),(84,56)):a.el(t*.8+q[0],q[1],2.6,fill=(.55,.28,.18),w=0)
    if hood:a.sh([(t+88,84),(t+126,70),(t+132,88),(t+95,103)],PAPER,4);a.ln([(t+106,80),(t+112,95)],3)
    for b in([(-150,-60),(-172,-150),(-90,-215),(10,-212),(-30,-130),(-62,-66),(-78,-120),(-112,-40)],[(-40,-205),(70,-222),(150,-160),(158,-40),(128,-92),(104,-40),(72,-110),(30,-58),(8,-120),(-20,-76)]):a.sh(b,hair,4)
    a.ln([(-110,-170),(-70,-192)],6,G2);a.ln([(62,-190),(112,-158)],6,G2)
    if E['sweat']:a.sh([(t-120,-20),(t-112,4),(t-120,14),(t-128,4)],WHITE,3,True)
    if hood:
        a.sh([(-150,190),(-60,222),(70,220),(160,185),(200,262),(90,300),(-90,302),(-205,265)],RUST,9,True,shade=[(RUSTD,[(-210,250),(0,275),(210,248),(210,320),(-210,320)],True)])
    a.pop()
def bust(a,x,y,k,col,sh,r=0,w=330,strap=None):
    a.push(x,y,k,r);a.sh([(-w*.32,-20),(-w*.75,50),(-w*1.05,170),(-w*1.2,1500),(w*1.2,1500),(w*1.05,170),(w*.75,50),(w*.32,-20)],col,10,True,shade=[(sh,[(-w*1.4,0),(-w*.5,20),(-w*.62,300),(-w*.5,1550),(-w*1.4,1550)],True)])
    a.ln([(8,60),(0,320),(6,1400)],7);a.hatch(-w*.9,330,w*.5,130,7,.5,4)
    if strap:
        for s in(-1,1):a.sh([(s*w*.5,30),(s*w*.72,60),(s*w*.66,620),(s*w*.42,620)],strap,7)
    a.pop()
def maya_b(a,x,y,k,r=0,**E):bust(a,x,y+240*k,k,G2,INK,0,265,G3);maya(a,x,y,k,r,**E)
def timur(a,x,y,k,r=0,pale=0,**E):
    E=e(**E);t=E['turn']*46;sk=mix((.86,.70,.57),(.92,.88,.84),pale);sd=mix(sk,(.33,.20,.20),.6);a.push(x,y,k,r)
    a.sh([(-190,20),(-205,-40),(-180,-70),(-160,30)],sk,7,True);a.sh([(190,20),(205,-40),(180,-70),(160,30)],sd,7,True)
    F=[(0,225),(-105,200),(-165,110),(-178,-40),(-150,-170),(0,-210),(150,-170),(178,-40),(165,110),(105,200)]
    a.sh(F,sk,9,True,shade=[(sd,[(-190,-210),(-100+t*.8,-150),(-122+t*.8,0),(-80,230),(-190,230)],True),(sd,[(-180,-210),(180,-210),(180,-92),(30,-70),(-180,-80)],True)])
    for s in(-1,1):
        a.ln([(t+s*42,58),(t+s*76,68),(t+s*112,50)],5,smooth=True);a.ln([(t+s*124,-6),(t+s*146,-18)],5);a.ln([(t+s*124,6),(t+s*144,8)],4)
        eye(a,t+s*72,18,42,29,E['op'],E['gx'],E['gy'],G2,11,s,0);brow(a,t+s*74,-34-E['brow']*24,56,E['bang']*20*s,1,34)
    a.ln([(t+92,-70),(t+70,-4)],6,(.62,.25,.18));a.ln([(t+92,-70),(t+70,-4)],2,PAPER)
    a.sh([(t*1.3-12,-10),(t*1.6+22,72),(t*1.6+30,96),(t*1.2-24,98),(t*1.2-32,80)],None,7,True,False)
    a.sh([(-176,20),(-150,80),(-92,96),(-50,112),(t,100),(50,112),(92,96),(150,80),(176,20),(186,120),(150,230),(100,262),(70,300),(30,276),(0,318),(-36,280),(-72,300),(-104,258),(-152,228),(-186,118)],INK,5)
    mouth(a,t*1.1,150,40+E['m']*8,max(E['m'],.0),E['mc'],col=(.33,.09,.08))
    if E['m']<.08:a.ln([(t-42,150),(t+42,150)],8,(.55,.33,.27),True)
    for i in range(9):a.ln([(-130+i*32,205+18*_n[i]),(-136+i*31,250+14*_n[i+20])],4,G2)
    a.sh([(-190,-60),(-196,-160),(-120,-272),(0,-300),(120,-272),(196,-160),(190,-60),(0,-92)],G2,9,True,shade=[(INK,[(-210,-40),(-210,-300),(-90,-290),(-140,-160),(-130,-60)],True)])
    a.sh([(-202,-46),(-206,-120),(0,-156),(206,-120),(202,-46),(0,-80)],G1,9,True)
    for i in range(11):a.ln([(-170+i*34,-60-22*math.cos((i-5)/3.4)),(-172+i*34,-112-24*math.cos((i-5)/3.4))],5)
    a.pop()
def timur_b(a,x,y,k,r=0,**E):
    bust(a,x,y+250*k,k,(.44,.38,.31),INK,0,370)
    a.sh([(x-190*k,y+300*k),(x-60*k,y+350*k),(x,y+460*k),(x+60*k,y+350*k),(x+190*k,y+300*k),(x+150*k,y+230*k),(x-150*k,y+230*k)],PAPER,8,True);timur(a,x,y,k,r,**E)
def olga(a,x,y,k,r=0,**E):
    E=e(**E);t=E['turn']*42;sk=(.93,.82,.72);sd=mix(sk,(.40,.30,.32),.55);hr=(.74,.73,.71);a.push(x,y,k,r)
    a.el(-30,-262,82,66,hr,8);a.ln([(-80,-280),(-30,-300),(20,-280)],5,smooth=True)
    a.sh([(-170,60),(-188,-80),(-130,-215),(0,-250),(130,-215),(188,-80),(170,60)],hr,9,True)
    F=[(0,215),(-62,190),(-116,110),(-146,0),(-138,-120),(0,-185),(138,-120),(146,0),(116,110),(62,190)]
    a.sh(F,sk,8,True,shade=[(sd,[(-170,-190),(-86+t*.8,-150),(-104+t*.7,20),(-50+t*.5,120),(-20,220),(-170,220)],True)])
    for s in(-1,1):
        eye(a,t+s*66,8,41,29,E['op'],E['gx'],E['gy'],G2,9,s);brow(a,t+s*68,-46-E['brow']*18,45,E['bang']*16*s,1,11,G2)
        a.ln([(t+s*34,42),(t+s*66,52),(t+s*98,38)],4,smooth=True);a.ln([(t+s*40,92),(t+s*58,120),(t+s*56,146)],5,smooth=True);a.ln([(t+s*112,2),(t+s*132,-8)],4);a.ln([(t+s*112,12),(t+s*130,14)],3)
    a.ln([(t*1.3+2,20),(t*1.6+18,72),(t*1.3-4,82)],6,smooth=True);mouth(a,t*1.1,136,36,E['m'],E['mc'])
    a.ln([(t-60,-108),(t+50,-112)],4);a.ln([(t-44,-128),(t+36,-130)],3)
    a.sh([(-150,-70),(-160,-150),(-60,-230),(30,-222),(-20,-160),(-110,-130)],hr,6,True);a.sh([(150,-70),(162,-150),(90,-222),(20,-226),(60,-160),(120,-130)],hr,6,True)
    for q in range(5):a.ln([(-120+q*56,-150-18*math.sin(q)),(-70+q*42,-222)],4,G2)
    a.ln([(-180,-140),(0,-186),(180,-140)],16,G3,True)
    for s in(-1,1):a.el(s*62+t*.5,-176,50,46,G3,8);a.el(s*62+t*.5,-176,32,29,(.80,.84,.82),5);a.ln([(s*62+t*.5-16,-188),(s*62+t*.5+4,-196)],6,WHITE)
    a.pop()
def olga_b(a,x,y,k,r=0,**E):bust(a,x,y+250*k,k,(.80,.77,.71),G1,0,290);a.sh([(x-110*k,y+215*k),(x,y+420*k),(x+110*k,y+215*k),(x+60*k,y+180*k),(x-60*k,y+180*k)],(.88,.76,.67),8);olga(a,x,y,k,r,**E)
def vera(a,x,y,k,r=0,**E):
    E=e(**E);t=E['turn']*44;sk=(.94,.85,.75);sd=mix(sk,(.42,.30,.32),.55);a.push(x,y,k,r)
    bust(a,0,240,1,(.86,.83,.77),G1,0,280);a.sh([(-60,150),(-70,260),(0,330),(70,260),(60,150)],sd,7,True)
    a.sh([(-168,200),(-196,40),(-190,-120),(-120,-235),(10,-262),(140,-225),(196,-110),(196,50),(172,205),(110,190),(-110,190)],INK,8,True)
    a.sh(FACE,sk,8,True,shade=[(sd,[(-170,-190),(-80+t*.9,-150),(-104+t*.8,0),(-60+t*.6,90),(-20,205),(-170,205)],True)])
    for s in(-1,1):eye(a,t+s*66,6,45,36,E['op'],E['gx'],E['gy'],(.42,.22,.12),10,s,E['tear'] if s>0 else 0);brow(a,t+s*68,-58-E['brow']*20,43,E['bang']*20*s,1,12)
    a.ln([(t*1.35+4,40),(t*1.5+16,74),(t*1.3+2,82)],6,smooth=True);mouth(a,t*1.15,128,34,E['m'],E['mc'])
    a.sh([(-160,60),(-176,-100),(-90,-225),(40,-215),(-40,-150),(-110,-70),(-126,30)],INK,4,True);a.sh([(160,60),(178,-90),(110,-215),(20,-225),(90,-130),(132,-40)],INK,4,True)
    a.ln([(-120,-170),(-70,-205)],6,G2);a.ln([(100,-180),(140,-120)],6,G2)
    a.pop()
def leg(a,h,kn,f,w,col):
    a.sh([(h[0]-w,h[1]),(h[0]+w,h[1]),(kn[0]+w*.8,kn[1]),(f[0]+w*.7,f[1]),(f[0]-w*.7,f[1]),(kn[0]-w*.8,kn[1])],col,7);a.sh([(f[0]-w*.9,f[1]-20),(f[0]+w*.8,f[1]-20),(f[0]+w*1.9,f[1]+28),(f[0]-w,f[1]+30)],INK,5)
def maya_f(a,x,y,k,run=None,flip=1,back=False,arms=0.,**E):
    """full body, feet at y, height ~800"""
    a.push(x,y,k,0,flip,1)
    if run is None:l=[((-42,-330),(-46,-170),(-50,0)),((42,-330),(48,-170),(52,0))];lean=0;by=0
    else:
        l=[];lean=.20;by=-26*abs(math.sin(run))
        for ph in(0,math.pi):
            s,c=math.sin(run+ph),math.cos(run+ph);kn=(s*105+18,-190-max(0,c)*55);l.append(((0,-330),kn,(kn[0]+s*70-80-max(0,c)*70,-24-max(0,c)*125)))
    a.push(0,by,1,lean)
    for q in l:leg(a,*q,31,G3)
    if not back:a.sh([(-130,-600),(-190,-560),(-185,-380),(-110,-360)],G3,7,True)
    a.sh([(-105,-615),(-150,-440),(-140,-275),(140,-275),(150,-440),(105,-615)],G2,8,True,shade=[(INK,[(-180,-640),(-60,-620),(-80,-420),(-60,-260),(-180,-260)],True)])
    if back:a.sh([(-95,-590),(-115,-420),(-90,-340),(90,-340),(115,-420),(95,-590)],G3,8,True);a.sh([(-70,-450),(70,-450),(70,-365),(-70,-365)],G2,6)
    sw=math.sin(run)*1.0 if run is not None else 0
    for s in(-1,1):
        an=s*sw+arms*s*-1.45;sx,sy=s*105,-585;ex,ey=sx+math.sin(-an)*130+s*10*(1-arms),sy+math.cos(an)*130;hx,hy=ex+math.sin(-an+(.9 if run is not None else 0))*120,ey+math.cos(an-(.9 if run is not None else 0))*120
        a.ln([(sx,sy),(ex,ey),(hx,hy)],0.1,INK);a.c.save()
        a.path([(sx,sy),(ex,ey),(hx,hy)],False,False);a.c.set_line_width(74);a.col(INK);a.c.stroke_preserve();a.c.set_line_width(56);a.col(G2 if s>0 else G3);a.c.stroke();a.c.restore();a.el(hx,hy,25,fill=SKIN,w=5)
    if back:a.sh([(-120,-600),(-135,-740),(-60,-850),(30,-860),(120,-790),(138,-660),(110,-590)],RUST,9,True,shade=[(RUSTD,[(-150,-880),(-20,-870),(-60,-700),(-70,-580),(-150,-580)],True)])
    else:maya(a,0,-685,.43,**E)
    a.pop();a.pop()
def woman_sil(a,x,y,k,col=INK):
    a.push(x,y,k);a.sh([(-70,-560),(-120,-330),(-105,-170),(105,-170),(118,-330),(70,-560)],col,4,True);a.sh([(-60,-180),(-15,-180),(-22,0),(-56,0)],col,4);a.sh([(15,-180),(60,-180),(56,0),(22,0)],col,4);a.el(0,-630,58,68,col,4);a.sh([(-62,-560),(-74,-650),(0,-715),(74,-650),(62,-560)],col,4,True);a.sh([(100,-330),(170,-330),(175,-200),(98,-200)],col,4);a.pop()
def timur_f(a,x,y,k,aim=0.,flip=1,**E):
    a.push(x,y,k,0,flip,1);leg(a,(-55,-400),(-70,-200),(-80,0),44,G3);leg(a,(55,-400),(72,-200),(84,0),44,G3)
    a.sh([(-160,-760),(-205,-560),(-180,-350),(180,-350),(205,-560),(160,-760)],(.44,.38,.31),9,True,shade=[(INK,[(-230,-780),(-90,-760),(-120,-560),(-90,-330),(-230,-330)],True)])
    for i in range(3):a.ln([(-150,-650+i*90),(160,-650+i*90)],6)
    timur(a,0,-880,.55,**E)
    a.push(120,-700,1,-aim*1.15+1.0);shotgun(a,0,0,1);a.pop();a.pop()
def shotgun(a,x,y,k):
    a.push(x,y,k);a.sh([(-150,-6),(-60,-22),(-20,-16),(-20,24),(-70,30),(-150,58)],(.45,.24,.13),7);a.sh([(-20,-20),(330,-20),(330,-2),(-20,0)],G2,6);a.sh([(-20,0),(320,-2),(320,14),(-20,18)],G3,6);a.sh([(90,8),(210,8),(210,32),(90,32)],(.45,.24,.13),6)
    a.c.set_line_width(58);a.path([(-90,120),(-30,30)],False);a.col(INK);a.c.stroke();a.el(-28,24,30,fill=(.86,.70,.57),w=6);a.el(150,30,30,fill=(.86,.70,.57),w=6);a.pop()
# ------------------------------------------------ robot
ST=(.50,.49,.475);STL=(.72,.70,.66);STD=(.25,.245,.255)
def rust(a,x,y,r,seed,n=9):
    pts=[(x+math.cos(i*6.283/n)*r*(.75+.45*_n[seed+i]),y+math.sin(i*6.283/n)*r*(.6+.4*_n[seed+i+40])) for i in range(n)]
    a.sh(pts,RUST,0,True);a.sh([(x+(p[0]-x)*.55+r*.1,y+(p[1]-y)*.55+r*.12) for p in pts],RUSTD,0,True)
    for i in range(5):a.el(x+_n[seed+i*3+90]*r*1.5,y+_n[seed+i*3+91]*r*1.25,r*.07+2,fill=RUST if i%2 else RUSTD,w=0)
def rivet(a,x,y,r=9):a.el(x,y,r,fill=STL,w=4)
def rhead(a,x,y,k,r=0,eyeo=1.,look=0.,lid=0.,back_=False,open_=0,jaw=0,clean=False):
    a.push(x,y,k,r)
    a.sh([(-74,90),(74,90),(92,200),(-92,200)],STD,8);[a.ln([(-80,112+i*24),(80,112+i*24)],6) for i in range(4)]
    a.ln([(-104,-96),(-128,-196),(-116,-262)],9);a.el(-116,-268,10,fill=RUST,w=4);a.ln([(-84,-110),(-94,-168)],7)
    B=[(-138,112),(-160,20),(-150,-62),(-98,-128),(0,-146),(98,-128),(152,-62),(160,20),(138,112)]
    a.sh(B,ST,11,False,shade=[(STD,[(-170,-150),(-92,-150),(-116,-40),(-100,120),(-170,120)],False),(STL,[(30,-150),(110,-126),(146,-64),(118,-70),(80,-112),(20,-128)],False)])
    if not clean:rust(a,96,-92,40,100);rust(a,-118,72,30,300)
    for s in(-1,1):a.sh([(s*156,-48),(s*196,-34),(s*196,44),(s*158,54)],STD,8);a.ln([(s*176,-28),(s*176,38)],5)
    if back_:
        a.sh([(-84,-84),(84,-84),(92,64),(-92,64)],STL if open_<.5 else (.09,.07,.08),9)
        if open_>=.5:
            for i in range(6):a.ln([(-70+i*28,-70),(-60+i*24,-10+_n[i]*20),(-66+i*28,56)],7,[RUST,STL,G1,RUSTD,STL,RUST][i],True)
            a.sh([(-26,-30),(26,-30),(26,18),(-26,18)],STD,6)
        else:
            [rivet(a,s*68,q) for s in(-1,1) for q in(-66,46)]
        a.ln([(-60,-14),(-20,-18),(20,-12),(62,-16)],8,RUST);[a.ln([(-50+i*24,-30),(-46+i*24,2)],5) for i in range(5)]
        a.pop();return
    a.sh([(-140,-38),(140,-38),(146,42),(-146,42)],(.05,.045,.055),9)
    a.el(-72,2,24,24,G3,6);a.ln([(-86,-12),(-60,18)],4,G1);a.ln([(-60,-10),(-84,14)],4,G1)
    ex=50+look*26;R=34
    a.el(ex,2,R+9,R+9,STD,7)
    if eyeo>.03:
        a.el(ex,2,R,R,mix((.2,.07,.04),RUST,eyeo),5);a.el(ex,2,R*.62,R*.62,mix(RUST,(1,.80,.42),eyeo),0);a.el(ex-9,-7,R*.22,fill=WHITE,w=0)
        a.glow(ex,2,330*eyeo,(1,.42,.10),.75*eyeo)
    if lid>0:a.sh([(-140,-40),(140,-40),(140,-40+82*lid),(-140,-40+82*lid)],STD,6)
    a.sh([(-112,56+jaw),(112,56+jaw),(94,122+jaw),(-94,122+jaw)],STL if clean else ST,9,shade=[(STD,[(-120,50),(-60,50),(-50,150),(-120,150)],False)])
    for i in range(6):a.ln([(-62+i*26,72+jaw),(-58+i*24,108+jaw)],7)
    for s in(-1,1):rivet(a,s*124,-64,8);rivet(a,s*122,84,8)
    a.ln([(-40,-140),(-22,-96),(-36,-60)],5);a.pop()
def limb(a,p,q,w,col=ST,pist=True):
    dx,dy=q[0]-p[0],q[1]-p[1];L=math.hypot(dx,dy) or 1;nx,ny=-dy/L*w,dx/L*w
    if pist:a.ln([(p[0]+nx*1.25,p[1]+ny*1.25),(q[0]+nx*1.1,q[1]+ny*1.1)],16);a.ln([(p[0]+nx*1.25,p[1]+ny*1.25),(q[0]+nx*1.1,q[1]+ny*1.1)],7,STL)
    a.sh([(p[0]+nx,p[1]+ny),(q[0]+nx*.8,q[1]+ny*.8),(q[0]-nx*.8,q[1]-ny*.8),(p[0]-nx,p[1]-ny)],col,9,shade=[(STD,[(p[0]+nx*1.2,p[1]+ny*1.2),(q[0]+nx*1.2,q[1]+ny*1.2),(q[0]+nx*.1,q[1]+ny*.1),(p[0]+nx*.1,p[1]+ny*.1)],False)])
def claw(a,x,y,ang,op=.5,k=1.):
    a.push(x,y,k,ang);a.sh([(-52,-10),(52,-10),(60,62),(-60,62)],STD,9)
    for i,s in enumerate((-1,0,1)):
        o=s*(26+op*34);a.sh([(s*42-17,56),(s*42+17,56),(o+22,128),(o*1.05+12,188),(o*1.05-14,186),(o-18,126)],ST,8);a.ln([(s*42-16,96),(s*42+18,98)],5)
    a.pop()
def robot(a,x,y,k,r=0,crouch=0.,la=(.12,.1),ra=(.12,.1),back_=False,num=0.,step=0.,lift=0.,clean=False,op=.5,hx=0,hy=0,hr=0,**hd):
    """feet at y; ~1500 tall. arm=(shoulder angle outward, elbow)"""
    a.push(x,y,k,r);D=crouch*330;hip=-560+D
    for s,l in((-1,0),(1,lift)):
        fx=s*(150+crouch*120)+(step if s>0 else 0);fy=-l;kn=(s*(165+crouch*190)+(step*.6 if s>0 else 0),(hip+fy)/2-20-crouch*60)
        limb(a,(s*120,hip),kn,56);limb(a,kn,(fx,fy-60),62,ST);a.el(kn[0],kn[1],56,fill=STL,w=9);a.el(kn[0],kn[1],22,fill=STD,w=6)
        a.sh([(fx-105,fy),(fx-80,fy-88),(fx+80,fy-88),(fx+118,fy)],ST,10,shade=[(STD,[(fx-120,fy-100),(fx-20,fy-100),(fx-30,fy+10),(fx-120,fy+10)],False)])
        if not clean:rust(a,fx+30,fy-34,26,500+s*50)
    a.push(0,D,1)
    a.sh([(-170,-640),(170,-640),(140,-520),(-140,-520)],STD,9);[a.ln([(-120+i*48,-632),(-108+i*44,-530)],6) for i in range(6)]
    arms=[]
    for s,pq in((-1,la),(1,ra)):
        if pq is None:continue
        p,q=pq
        S=(s*352,-1080);E_=(S[0]+s*math.sin(p)*265,S[1]+math.cos(p)*265);h=(E_[0]+s*math.sin(p+q)*250,E_[1]+math.cos(p+q)*250);arms.append((s,S,E_,h,p+q))
    def arm(z):
        s,S,E_,h,an=z;limb(a,S,E_,52 if s>0 else 74);limb(a,E_,h,60 if s>0 else 84);a.el(*E_,50,fill=STL,w=9);claw(a,h[0],h[1],-s*an,op,1.05 if s>0 else 1.3)
    T=[(-330,-1190),(-372,-1040),(-300,-820),(-196,-630),(196,-630),(300,-820),(372,-1040),(330,-1190),(160,-1240),(-160,-1240)]
    if back_:[arm(z) for z in arms]
    a.sh(T,ST,12,False,shade=[(STD,[(-400,-1250),(-170,-1250),(-210,-1000),(-110,-620),(-400,-620)],False),(STL,[(180,-1236),(330,-1186),(362,-1050),(318,-1090),(290,-1150),(170,-1200)],False)])
    if back_:
        for i in range(6):a.sh([(-46,-1180+i*88),(46,-1180+i*88),(38,-1110+i*88),(-38,-1110+i*88)],STL if i%2 else ST,8)
        for s in(-1,1):a.sh([(s*110,-1160),(s*250,-1130),(s*220,-900),(s*110,-880)],STD,9);[a.ln([(s*126,-1120+q*46),(s*226,-1100+q*44)],7,ST) for q in range(5)]
        rust(a,170,-780,58,700);rust(a,-250,-1010,46,760)
    else:
        a.sh([(-190,-1130),(190,-1130),(168,-850),(-168,-850)],STL if clean else ST,10,shade=[(STD,[(-200,-1140),(-120,-1140),(-100,-840),(-200,-840)],False)])
        if num>0 or clean:plate(a,0,-990,.62,num)
        if not clean:
            if num<1:rust(a,30,-1000,96*(1-num),820);rust(a,-60,-950,66*(1-num),880)
            rust(a,250,-1130,50,700);rust(a,-170,-740,44,760)
        [rivet(a,s*168,q,11) for s in(-1,1) for q in(-1104,-880)]
        a.sh([(-110,-800),(110,-800),(90,-680),(-90,-680)],STD,8);[a.ln([(-80,-780+i*24),(80,-780+i*24)],6,ST) for i in range(4)]
    rhead(a,hx,-1330+hy,1.0,hr,back_=back_,clean=clean,**hd)
    if not back_:[arm(z) for z in arms]
    if la is None:
        for i in range(5):a.ln([(-352,-1090),(-400-i*8,-1010+i*8),(-372-i*22,-930+i*14)],9,[RUST,STL,INK,RUSTD,G1][i],True)
    for s in(-1,1):
        w=1.25 if s<0 else 1.
        a.sh([(s*250,-1240),(s*(400*w),-1210),(s*(470*w),-1060),(s*(430*w),-960),(s*290,-1010)],ST,11,False,shade=[(STD,[(s*250,-1060),(s*480*w,-1060),(s*470*w,-930),(s*250,-930)],False)]);rivet(a,s*330,-1170,12);rivet(a,s*400*w*.98,-1090,12)
        if not clean:rust(a,s*390*w*.95,-1130,42,600+s*30)
    a.pop();a.pop()
FN='Fira Sans Black'
def text(a,s,x,y,size,col=INK,font=None,al=.5,bold=True,stroke=0,sc=INK,alpha=1.,track=0):
    c=a.c;c.save();c.select_font_face(font or FN,0,1 if bold else 0);c.set_font_size(size);xb,yb,w,h,xa,ya=c.text_extents(s);c.move_to(x-xa*al,y)
    if stroke:c.text_path(s);c.set_line_width(stroke);c.set_source_rgba(*sc,alpha);c.stroke_preserve();c.set_source_rgba(*col,alpha);c.fill()
    else:c.set_source_rgba(*col,alpha);c.show_text(s)
    c.restore();return xa
def plate(a,x,y,k,wipe=1.):
    a.push(x,y,k);a.sh([(-240,-125),(240,-125),(240,125),(-240,125)],PAPER,9);text(a,'001',0,72,205,INK);[rivet(a,s*212,q*98,9) for s in(-1,1) for q in(-1,1)];a.pop()
def drone(a,x,y,k,r=0,gun=0.,t=0.,eyeo=1.,look=0,box=False,face=True):
    """gun 0 = down/lowered, 1 = aimed at viewer/forward"""
    a.push(x,y,k,r)
    for s in(-1,1):
        a.sh([(s*110,-40),(s*330,-120),(s*336,-88),(s*120,12)],G3,8);a.sh([(s*300,-150),(s*362,-150),(s*354,-60),(s*308,-60)],G2,8)
        a.el(s*331,-160,190,13+5*math.sin(t*60+s),fill=(.75,.73,.7),w=3,a=.30);a.taper((s*331-180*math.cos(t*47),-160),(s*331+180*math.cos(t*47),-160),12,G3)
    a.sh([(-150,-20),(-108,-100),(108,-100),(150,-20),(116,92),(-116,92)],G2,11,shade=[(INK,[(-160,-110),(-70,-110),(-90,100),(-160,100)],False),(G1,[(20,-104),(110,-104),(144,-26),(100,-50),(60,-80)],False)])
    a.ln([(-86,-84),(86,-84)],6);a.sh([(-60,-126),(60,-126),(80,-100),(-80,-100)],G3,7)
    a.el(0,-4,66,64,(.05,.045,.055),10);a.el(look*14,-4,40,40,mix(G3,EYEC[0],eyeo),6);a.el(look*18,-4,17,17,INK,0)
    if eyeo>0:a.glow(0,-4,300*eyeo,EYEC[1],.62*eyeo)
    if box:a.sh([(-95,100),(95,100),(95,240),(-95,240)],(.72,.55,.38),9);a.ln([(0,100),(0,240)],8,PAPER);a.ln([(-60,92),(-60,110)],8)
    else:
        a.push(0,96,1,(1-gun)*.0)
        L=150*(1-gun)+34;a.sh([(-44,-8),(44,-8),(36,42),(-36,42)],G3,8)
        a.sh([(-24,34),(24,34),(20+gun*12,34+L),(-20-gun*12,34+L)],G2,8);a.el(0,34+L,22+gun*20,8+gun*34,INK,8)
        if gun>.6:a.el(0,34+L,13,12,(.0,.0,.0),4,G1)
        a.pop()
    a.pop()
def walker(a,x,y,k,kind=0,eyeo=1.,bow=0.,col=G3,flip=1,t=0):
    """enemy machines, feet at y, ~900 tall; bow tilts body"""
    a.push(x,y,k,0,flip,1);hl=mix(col,STL,.35)
    if kind==0:
        for s in(-1,1):a.sh([(s*60,-460),(s*110,-450),(s*190,-240),(s*120,0),(s*60,0),(s*120,-240)],col,9)
        a.push(0,-480,1,bow*.55);a.sh([(-190,40),(-215,-150),(-110,-290),(120,-290),(215,-150),(190,40)],col,11,shade=[(hl,[(40,-300),(130,-292),(222,-150),(180,-150),(100,-250)],False)])
        a.sh([(-215,-110),(-300,-90),(-305,80),(-245,90)],col,9);a.sh([(215,-110),(300,-90),(305,80),(245,90)],col,9);a.sh([(-296,60),(-256,60),(-256,190),(-296,190)],INK,7);a.sh([(296,60),(256,60),(256,190),(296,190)],INK,7)
        a.sh([(-140,-150),(140,-150),(120,-70),(-120,-70)],INK,7);ey=[(-64,-110),(64,-110)]
    elif kind==1:
        for s in(-1,1):
            for q in(0,1):a.sh([(s*60,-330),(s*(230+q*70),-430+q*40),(s*(270+q*100),0),(s*(240+q*100),0),(s*(200+q*60),-370+q*40),(s*60,-270)],col,8)
        a.push(0,-330,1,bow*.35);a.sh([(-170,40),(-190,-80),(0,-170),(190,-80),(170,40),(0,90)],col,11,True,shade=[(hl,[(20,-180),(190,-90),(170,-50),(60,-110)],False)]);a.sh([(-20,-300),(20,-300),(30,-150),(-30,-150)],col,8);ey=[(0,-30)]
    else:
        a.sh([(-120,-90),(120,-90),(170,0),(-170,0)],INK,8);a.sh([(-60,-560),(60,-560),(80,-80),(-80,-80)],col,9)
        a.push(0,-560,1,bow*.8);a.sh([(-90,30),(-110,-120),(-40,-230),(60,-230),(110,-110),(90,30)],col,11,shade=[(hl,[(10,-236),(70,-230),(116,-110),(80,-120)],False)]);a.ln([(-100,-40),(-240,60),(-250,260)],34,INK);a.ln([(-100,-40),(-240,60),(-250,260)],20,col);a.ln([(100,-40),(240,60),(250,260)],34,INK);a.ln([(100,-40),(240,60),(250,260)],20,col);ey=[(0,-110)]
    for p in ey:
        r=26 if kind==0 else 40;a.el(p[0],p[1],r,fill=mix(INK,EYEC[0],eyeo),w=6)
        if eyeo>.05:a.glow(p[0],p[1],190,EYEC[1],.55*eyeo)
    a.pop();a.pop()
def truck(a,x,y,k,t=0,bounce=0,rider=True,lights=1,maya_=True):
    """side view facing right; wheels at y"""
    a.push(x,y,k);b=-bounce
    CAB=(.62,.30,.16)
    a.sh([(-720,-250+b),(170,-250+b),(170,-150+b),(-720,-150+b)],INK,8)
    if rider:
        a.push(-300,-40+b,1);robot(a,0,-120,.60,crouch=1.,la=(.35,-.7),ra=(.35,-.7),eyeo=1);a.pop()
        if maya_:a.push(-590,-240+b,1);maya_f(a,0,170,.62,turn=.3);a.pop()
    a.sh([(-740,-430+b),(120,-430+b),(120,-230+b),(-740,-230+b)],(.46,.42,.37),11,shade=[(G3,[(-750,-300+b),(130,-300+b),(130,-220+b),(-750,-220+b)],False)])
    for i in range(6):a.ln([(-650+i*140,-430+b),(-650+i*140,-232+b)],8)
    a.sh([(150,-230+b),(150,-640+b),(200,-690+b),(430,-690+b),(520,-450+b),(760,-420+b),(790,-230+b)],CAB,12,shade=[(mix(CAB,INK,.6),[(140,-330+b),(800,-330+b),(800,-220+b),(140,-220+b)],False)])
    a.sh([(210,-640+b),(410,-640+b),(480,-460+b),(210,-460+b)],(.10,.10,.13),9);a.ln([(250,-490+b),(330,-620+b)],7,G1);a.sh([(720,-470+b),(745,-470+b),(745,-700+b),(720,-700+b)] if 0 else [(118,-440+b),(145,-440+b),(145,-800+b),(118,-800+b)],G2,8)
    a.ln([(200,-440+b),(200,-250+b)],7);a.ln([(440,-420+b),(440,-250+b)],7);a.ln([(400,-370+b),(424,-370+b)],10)
    rust(a,600,-350+b,44,600);rust(a,280,-300+b,36,640);a.sh([(770,-300+b),(850,-300+b),(850,-215+b),(770,-215+b)],G1,9)
    a.el(772,-350+b,34,40,WHITE,9)
    if lights:a.glow(780,-350+b,330,(1,.86,.6),.8);a.beam(785,-350+b,.06,1500,.16,(1,.86,.6),.55)
    for wx in(-560,-300,560):
        a.el(wx,-110,128,fill=INK,w=9);a.el(wx,-110,66,fill=G1,w=8)
        for i in range(4):q=t*9+i*1.571;a.ln([(wx,-110),(wx+math.cos(q)*58,-110+math.sin(q)*58)],10)
    a.pop()
