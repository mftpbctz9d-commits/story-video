from ppl import *
R=random.Random;TM=dict(T=0.,mouth=lambda l:0.);_bg={}
def M(l):return TM['mouth'](l)
def surf(w,h):return cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h)
def bg(n):
    if n not in _bg:_bg[n]=globals()['bg_'+n]()
    return _bg[n]
def blit(a,s,x=0,y=0,k=1.,al=1.):c=a.c;c.save();c.translate(x,y);c.scale(k,k);c.set_source_surface(s,0,0);c.get_source().set_filter(cairo.FILTER_BILINEAR);c.paint_with_alpha(al);c.restore()
def cam(a,z=1.,x=540,y=960,r=0.):t=TM['T'];a.push(540+4*math.sin(t*1.1),960+4*math.sin(t*1.5+1),z,r+.002*math.sin(t*.8));a.c.translate(-x,-y)
def fill(a,c):a.col(c);a.c.paint()
def rect(a,x,y,w,h,col,ow=10,al=1.):a.sh([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],col,ow,False,a=al)
def grad(a,c0,c1,y0=0,y1=H):g=cairo.LinearGradient(0,y0,0,y1);g.add_color_stop_rgb(0,*c0);g.add_color_stop_rgb(1,*c1);a.c.set_source(g);a.c.paint()
def mul(a,col,al=1.):
    c=a.c;c.save();c.identity_matrix();c.set_operator(cairo.OPERATOR_MULTIPLY);c.set_source_rgba(*col,al);c.paint();c.restore()
def spot(a,x,y,r,al=.8,col=(.03,.02,.06)):
    c=a.c;g=cairo.RadialGradient(x,y,r*.35,x,y,r);g.add_color_stop_rgba(0,*col,0);g.add_color_stop_rgba(1,*col,al);c.set_source(g);c.paint()
OX,OY=160,140
def new(w=1080+2*OX,h=1920+2*OY):s=surf(w,h);a=A(s);a.amp=1.2;a.c.translate(OX,OY);return s,a
def B(a,n,al=1.):blit(a,bg(n),-OX,-OY,1,al)
def floor(a,y0,c1,c2,vx=540,n=11):
    rows=[y0+(H+OY-y0)*(i/8)**1.7 for i in range(9)];f=lambda x,y:vx+(x-vx)*(1+(y-y0)/420)
    for i in range(8):
        for j in range(-n,n):
            x0,x1=vx+j*105,vx+(j+1)*105;a.sh([(f(x0,rows[i]),rows[i]),(f(x1,rows[i]),rows[i]),(f(x1,rows[i+1]),rows[i+1]),(f(x0,rows[i+1]),rows[i+1])],c1 if (i+j)%2 else c2,5,False)
def specks(a,x0,y0,x1,y1,n,seed,col=(.3,.22,.15),al=.18):
    r=R(seed)
    for i in range(n):a.el(r.uniform(x0,x1),r.uniform(y0,y1),r.uniform(1.5,5),r.uniform(1.5,4),col,0,a=al)
def door(a,x,y,w,h,num=None,open_=False,warm=False,col=(.46,.25,.15)):
    rect(a,x-26,y-26,w+52,h+26,shd(col,.75),11)
    if open_:
        rect(a,x,y,w,h,(.98,.76,.40) if warm else (.06,.05,.09),8)
        if warm:rect(a,x+w*.12,y+h*.1,w*.3,h*.34,(.86,.56,.30),6);rect(a,x+w*.5,y+h*.55,w*.42,h*.45,(.66,.36,.24),6)
    else:
        rect(a,x,y,w,h,col,9)
        for q in(.08,.54):a.sh([(x+w*.14,y+h*q),(x+w*.86,y+h*q),(x+w*.86,y+h*(q+.36)),(x+w*.14,y+h*(q+.36))],shd(col,.86),7,False)
        a.el(x+w*.86,y+h*.5,13,13,(.86,.66,.26),6)
    if num:rect(a,x+w/2-46,y-20+h*.0+44 if not open_ else y-112,92,62,(.93,.88,.74),6);text(a,num,x+w/2,(y+70) if not open_ else y-66,46,(.55,.12,.12),'PRubik',.5,False)
def panel(a,x,y,wire=True):
    rect(a,x,y,216,320,(.50,.50,.52),11);rect(a,x+20,y+22,176,190,(.24,.22,.25),8)
    for i,(n,q) in enumerate((('0274','47'),('0381','48'))):rect(a,x+34+i*80,y+38,68,88,(.93,.88,.78),6);rect(a,x+40+i*80,y+48,56,22,(.12,.1,.12),0);text(a,n,x+68+i*80,y+66,19,(.95,.95,.9),'PMono',.5,False);text(a,q,x+68+i*80,y+112,30,(.55,.12,.12),'PRubik',.5,False);rect(a,x+46+i*80,y+142,20,40,(.10,.09,.11),4);rect(a,x+46+i*80,y+144,16,18,(.80,.16,.14),0)
    a.sh([(x+108,y+226),(x+64,y+300),(x+152,y+300)],(.90,.70,.18),8,False);a.sh([(x+114,y+242),(x+96,y+272),(x+108,y+272),(x+102,y+292),(x+122,y+264),(x+110,y+264)],OUT,0,False)
def window(a,x,y,w,h,snow=True):
    rect(a,x-36,y-36,w+72,h+72,(.55,.49,.42),10);rect(a,x,y,w,h,(.11,.13,.27),9);a.el(x+w*.68,y+h*.2,w*.09,w*.09,(.93,.90,.82),0);r=R(int(x));c=a.c;c.save();c.rectangle(x,y,w,h);c.clip()
    for i in range(6):
        bx=x+i*w*.19-8;hh=h*r.uniform(.22,.6);rect(a,bx,y+h-hh,w*.2,hh+6,(.07,.08,.17),0)
        for j in range(12):
            if r.random()<.4:rect(a,bx+8+(j%3)*w*.055,y+h-hh+14+(j//3)*30,9,12,(.98,.80,.40),0)
    a.sh([(x-10,y+h),(x-10,y+h-18),(x+w*.4,y+h-30),(x+w+10,y+h-14),(x+w+10,y+h)],(.80,.85,.95),0,True);c.restore()
    for q in(0,.5,1):rect(a,x+w*q-9,y-6,18,h+12,(.90,.86,.78),7)
    for q in(0,.42,1):rect(a,x-8,y+h*q-9,w+16,18,(.90,.86,.78),7)
    rect(a,x-44,y+h+14,w+88,34,(.88,.83,.74),9)
def bg_stair():
    s,a=new();grad(a,(.80,.72,.56),(.72,.62,.48),-100,900);specks(a,-150,-100,1240,860,240,3);rect(a,-200,860,1500,560,(.17,.40,.32),10);rect(a,-200,846,1500,22,(.44,.56,.44),6);specks(a,-150,890,1240,1360,160,5,(.05,.15,.12),.3)
    a.sh([(300,130),(420,120),(440,180),(400,250),(330,230),(290,190)],(.62,.34,.24),8,False)
    for i in range(4):a.ln([(300,150+i*28),(436,146+i*28)],5,(.40,.20,.15))
    for q in(210,250,340):a.ln([(q,-140),(q+4,300)],9,(.62,.20,.16) if q==250 else (.55,.50,.42))
    window(a,600,150,250,420);panel(a,190,440);rect(a,250,780,150,190,(.95,.90,.80),7);text(a,'СОБРАНИЕ',325,816,24,(.70,.14,.13),'PRubik',.5,False);[a.ln([(270,846+i*26),(380-(i%2)*30,846+i*26)],5,(.55,.52,.52)) for i in range(4)]
    door(a,-120,360,240,1040,None,True);door(a,930,360,240,1040,None,True)
    rect(a,-200,1392,1500,30,(.28,.16,.13),8);floor(a,1420,(.34,.17,.16),(.62,.50,.40))
    a.ln([(520,-140),(520,60)],7);a.sh([(486,60),(554,60),(566,130),(474,130)],(1,.94,.70),8,True);g=cairo.RadialGradient(520,120,20,520,120,900);g.add_color_stop_rgba(0,1,.9,.55,.38);g.add_color_stop_rgba(1,1,.9,.55,0);a.c.set_source(g);a.c.paint();return s
def bricks(a,x0,y0,x1,y1,col=(.55,.26,.19),seed=1):
    r=R(seed);rect(a,x0,y0,x1-x0,y1-y0,shd(col,.62),0);y=y0;j=0
    while y<y1:
        x=x0-(j%2)*66
        while x<x1:c=mix(col,(.35,.16,.15),r.random()*.45);a.c.rectangle(x+3,y+3,126,50);a.col(c);a.c.fill();x+=132
        y+=56;j+=1
def pipe(a,p,w=44,col=(.42,.52,.50)):limb(a,p,w,col,9,shd(col,.7),False)
def wheel(a,x,y,r=50,rot=0):
    a.el(x,y,r,r,None,26,OUT);a.el(x,y,r,r,None,12,(.76,.20,.15))
    for i in range(3):q=rot+i*math.pi/3;a.ln([(x-math.cos(q)*r,y-math.sin(q)*r),(x+math.cos(q)*r,y+math.sin(q)*r)],10,(.76,.20,.15))
    a.el(x,y,12,12,(.3,.2,.2),6)
def bg_boiler():
    s,a=new();bricks(a,-160,-140,1240,1420);a.sh([(420,180),(620,140),(760,200),(740,330),(560,360),(430,290)],(.62,.56,.44),8,True)
    pipe(a,[(250,-150),(250,520)],110,(.30,.27,.32));pipe(a,[(500,-150),(500,430),(500,1400)],54,(.62,.28,.18));pipe(a,[(700,1000),(700,320),(1300,320)],50);wheel(a,500,560,46)
    a.sh([(40,520),(90,460),(410,460),(460,520),(460,1370),(40,1370)],(.33,.27,.33),13,True,shade=[(shd((.33,.27,.33),.74),[(320,440),(340,1400),(480,1400),(480,440)],False)])
    for y in(600,1180):rect(a,30,y,440,40,(.27,.22,.27),9);[a.el(60+i*76,y+20,9,9,(.65,.62,.66),5) for i in range(6)]
    rect(a,120,880,260,220,(.22,.17,.2),10);[rect(a,142+i*46,900,28,180,(1,.62,.18),6) for i in range(5)]
    rect(a,20,1360,460,50,(.20,.17,.2),10)
    rect(a,760,430,300,150,(.93,.88,.76),10);text(a,'НЕ ОТКЛЮЧАТЬ!',910,490,31,(.72,.12,.12),'PRubik',.5,False);text(a,'На нём насос котла.',910,545,24,OUT,'PRubik',.5,False)
    a.ln([(910,1010),(912,1180),(840,1260)],22);a.sh([(640,1240),(700,1190),(840,1190),(890,1240),(890,1370),(640,1370)],(.24,.44,.38),12,True);rect(a,620,1360,300,46,(.2,.17,.2),9);text(a,'НАСОС',765,1395,30,(.7,.65,.62),'PRubik',.5,False);a.el(700,1280,52,52,(.18,.34,.30),9)
    rect(a,-200,1404,1500,20,(.2,.12,.13),8);floor(a,1424,(.24,.17,.22),(.29,.21,.25));return s
def fire(a,x,y,k,t,n=5,w=60):
    for i in range(n):
        h=90+50*math.sin(t*9+i*2.1);X=x+(i-(n-1)/2)*w*k
        for col,q in(((.98,.45,.12),1.),((1,.80,.30),.55)):a.sh([(X-34*k*q,y),(X-20*k*q,y-h*k*q*.6),(X+6*k*math.sin(t*11+i),y-h*k*q*1.3),(X+24*k*q,y-h*k*q*.5),(X+34*k*q,y)],col,0,True)
def swbox(a,x,y,k,handle=0,bug=0.,t=0):
    """рубильник: ручка отломана; bug = жучок"""
    a.push(x,y,k);rect(a,-150,-230,300,460,(.42,.42,.47),12);rect(a,-116,-196,232,392,(.90,.85,.78),8)
    for s in(-1,1):
        rect(a,s*56-24,-150,48,64,(.80,.52,.20),8);rect(a,s*56-24,70,48,80,(.80,.52,.20),8);a.el(s*56,112,17,17,(.62,.62,.68),7);limb(a,[(s*56,96),(s*56+s*6,20)],18,(.80,.46,.18),7)
        if bug>0:
            p=[(s*56,84),(s*56+s*40*(1-.2*math.sin(t*4)),-20),(s*56,-110)];q=clamp(bug*2-(s>0)*1)
            if q>0:e=(p[0][0]+(p[2][0]-p[0][0])*q,p[0][1]+(p[2][1]-p[0][1])*q);limb(a,[p[0],((p[0][0]+e[0])/2+s*44*q,(p[0][1]+e[1])/2),e],13,(1,.52,.12),6)
    a.pop()
def sparks(a,x,y,t,n=12,k=1.,seed=0):
    r=R(int(t*14)+seed)
    for i in range(n):
        q=r.uniform(0,6.28);d=r.uniform(30,190)*k;p=[(x,y)]
        for z in(.4,.7,1):p.append((x+math.cos(q)*d*z+r.uniform(-14,14)*k,y+math.sin(q)*d*z+r.uniform(-14,14)*k))
        a.ln(p,6*k,(1,.95,.65))
    a.glow(x,y,420*k,(1,.85,.45),.9)
def gauge(a,x,y,k,v,sh=0,t=0):
    a.push(x,y,k);a.el(0,0,330,330,(.86,.62,.18),16);a.el(0,0,290,290,(.95,.90,.80),10);c=a.c;A0,A1=math.pi*.75,math.pi*2.25;f=lambda q:A0+(A1-A0)*q/6
    for u,v_,col in((0,2.6,(.30,.60,.34)),(2.6,4.2,(.90,.70,.20)),(4.2,6,(.82,.18,.14))):c.new_path();c.arc(0,0,236,f(u),f(v_));c.set_line_width(38);c.set_source_rgb(*col);c.set_line_cap(0);c.stroke();c.set_line_cap(1)
    for i in range(7):
        q=f(i);a.ln([(math.cos(q)*212,math.sin(q)*212),(math.cos(q)*258,math.sin(q)*258)],10);text(a,str(i),math.cos(q)*168,math.sin(q)*168+20,56,OUT,'PRubik',.5,False)
    text(a,'КОТЁЛ',0,200,42,(.72,.13,.13),'PRubik',.5,False);q=f(v+sh*math.sin(t*41)*.12);a.sh([(math.cos(q+1.57)*17,math.sin(q+1.57)*17),(math.cos(q)*232,math.sin(q)*232),(math.cos(q-1.57)*17,math.sin(q-1.57)*17),(math.cos(q+3.14)*60,math.sin(q+3.14)*60)],(.75,.13,.12),8,False);a.el(0,0,34,34,(.3,.2,.22),10);a.ln([(-190,-170),(-110,-226)],16,(1,1,1),a=.6);a.pop()
def bg_plate():
    s,a=new();fill(a,(.36,.29,.35));rect(a,-160,330,1400,90,(.27,.21,.27),12);rect(a,-160,1480,1400,90,(.27,.21,.27),12)
    for i in range(9):a.el(-60+i*160,375,20,20,(.62,.58,.63),8);a.el(-60+i*160,1525,20,20,(.62,.58,.63),8)
    specks(a,-150,-100,1240,2000,200,6,(.1,.05,.1),.25);return s
def proto(a,x,y,k,r=0,addr='ул. Заводская, 12, весь дом',items=('Котёл. Без насоса.','Жильцы. Спали.'),when='14 декабря, 06:00',cause=('Рубильник отключён','в 00:03.'),s1=0.,s2=0.,small=True,hl=None,blank=False,kidsig=0.,fillp=1.,redw=True,hands=True,burn=0.):
    """бланк 1000x1500, центр 0,0"""
    blue=(.16,.24,.62);red=(.74,.13,.13);a.push(x,y,k,r);rect(a,-500,-770,1000,1560,(.52,.30,.17),13);rect(a,-450,-690,900,1440,(.96,.92,.83),9);specks(a,-440,-680,440,740,60,9,(.5,.4,.3),.14);a.sh([(-150,-830),(150,-830),(150,-690),(-150,-690)],(.66,.66,.68),11,False);a.el(0,-780,24,24,(.35,.33,.36),8)
    T_=lambda s,X,Y,sz,col=OUT,f='PMono':text(a,s,X,Y,sz,col,f,0,False)
    text(a,'ПРОТОКОЛ',0,-590,84,OUT,'PMono',.5,False);text(a,'осмотра места происшествия',0,-540,34,OUT,'PMono',.5,False)
    tot=0
    def hw(s,X,Y,sz,col):
        nonlocal tot
        n=len(s);q=int(clamp((fillp*90-tot)/n)*n+.5) if fillp<1 else n;tot+=n
        if q>0:text(a,s[:q],X,Y,sz,col,'PHand',0,False)
        return X+(a.c.text_extents(s[:q])[4] if False else 0)
    if hl:
        c=a.c;c.save();c.set_operator(cairo.OPERATOR_MULTIPLY);a.col((1,.80,.30),.95);c.rectangle(*hl);c.fill();c.restore()
    T_('Адрес:',-400,-460,40);T_('Обнаружено:',-400,-350,40);T_('Дата и время смерти:',-400,-90,40);T_('Причина:',-400,80,40);T_('Понятые:',-400,340,40)
    if not blank or fillp>0:
        hw(addr,-230,-460,50,blue)
        for i,q in enumerate(items):hw(f'{i+1}. '+q,-370,-270+i*76,58,blue)
        hw(when,-370,-10,66,red)
        for i,q in enumerate(cause):hw(q,-370,160+i*76,60,red)
    for i in(0,1):T_(f'{i+1}.',-390,420+i*100,44);a.ln([(-320,430+i*100),(330,430+i*100)],6)
    def sig(p,Y):
        pts=[(-280+i*13,Y-26+34*math.sin(i*1.1)*math.exp(-i*.035)+8*math.sin(i*.37)) for i in range(40)];m=max(2,int(len(pts)*p));a.ln(pts[:m],8,blue,True)
    if s1>0:sig(s1,418)
    if s2>0:sig(s2,518)
    if kidsig>0:lyosha(a,-200,528,.86,kidsig)
    if small:
        c=a.c
        for i,q in enumerate(('Настоящий протокол вступает в силу при наличии двух подписей понятых. Подпись лица, не достигшего','четырнадцати лет, недействительна. Протокол, подписанный таким лицом, утрачивает силу вместе')):text(a,q,-420,650+i*20,14.4,(.35,.32,.34),'PMono',0,False)
        text(a,'со всеми последствиями.',-420,690,14.4,(.35,.32,.34),'PMono',0,False)
    a.pop()
CRAY=(.84,.14,.12)
def lyosha(a,x,y,k,p=1.):
    """детская подпись мелком"""
    L=[[(0,0),(26,-70),(48,-96),(78,-4)],[(112,-88),(108,0),(158,-4)],[(110,-46),(148,-50)],[(112,-88),(156,-94)],[(120,-122),(122,-118)],[(146,-124),(148,-120)],[(192,-92),(190,-2),(280,-6),(278,-100)],[(236,-94),(236,-6)],[(388,0),(384,-104),(330,-92),(326,-52),(384,-46)],[(350,-46),(316,4)]]
    n=sum(len(q)-1 for q in L);m=p*n;a.push(x,y,k)
    for q in L:
        if m<=0:break
        u=min(m,len(q)-1);f=int(u);pts=q[:f+1]
        if u>f:pts=pts+[(q[f][0]+(q[f+1][0]-q[f][0])*(u-f),q[f][1]+(q[f+1][1]-q[f][1])*(u-f))]
        if len(pts)>1:a.ln(pts,17,CRAY);a.ln([(X+3,Y-3) for X,Y in pts],5,(.95,.42,.36))
        m-=len(q)-1
    a.pop()
def thumbs(a,k=1.,y=1330,skin=SK,sleeve=None):
    for s in(-1,1):
        a.push(540+s*560,y,k,s*-.5);a.sh([(s*-150,-52),(s*-60,-66),(s*160,-46),(s*220,120),(s*-20,90),(s*-140,40)],skin,12,True);a.sh([(s*-148,-34),(s*-96,-48),(s*-88,16),(s*-138,22)],(1,.86,.76),7,True);a.pop()
def bg_desk():
    s,a=new();grad(a,(.20,.17,.30),(.10,.08,.16));return s
def house(a,x,y,w,h,col,lit,seed,flip=1):
    rect(a,x,y-h,w,h,col,6);r=R(seed)
    for i in range(int(h//64)):
        for j in range(int(w//58)):
            q=r.random();a.c.rectangle(x+14+j*58,y-h+20+i*64,32,38);a.col((1,.80,.38) if q<lit else (.10,.11,.24));a.c.fill()
def bg_street():
    s,a=new();grad(a,(.09,.09,.24),(.26,.28,.52),-100,1200);a.el(560,240,86,86,(.88,.88,.94),0);[a.el(540+q[0],240+q[1],q[2],q[2],(.74,.75,.86),0) for q in((-10,-20,16),(40,20,22),(4,40,12))]
    a.sh([(-200,2100),(420,960),(660,960),(1300,2100)],(.60,.64,.86),8,False);a.sh([(260,2100),(506,960),(574,960),(820,2100)],(.27,.29,.47),6,False)
    for i in range(7):y0=990+i*i*22;a.sh([(540-3-i*1.4,y0),(540+3+i*1.4,y0),(540+5+i*2,y0+20+i*9),(540-5-i*2,y0+20+i*9)],(.80,.82,.95),0,False)
    for sd in(-1,1):
        for i in range(6):
            z0,z1=(1/(1+i*.62)),(1/(1+(i+1)*.62));X=lambda z:540+sd*(70+660*z);Y=lambda z:930+520*z;Tp=lambda z:930-1250*z
            col=mix((.20,.18,.33),(.28,.28,.46),i/6);a.sh([(X(z0),Y(z0)),(X(z0),Tp(z0)),(X(z1),Tp(z1)),(X(z1),Y(z1))],col,7,False);r=R(i*7+sd+3)
            for v in range(13):
                for u in range(4):
                    f0,f1=(u+.22)/4,(u+.72)/4;za,zb=z0+(z1-z0)*f0,z0+(z1-z0)*f1;h0,h1=(v+.25)/13.5,(v+.72)/13.5;P=lambda z,h:(X(z),Tp(z)+(Y(z)-Tp(z))*h)
                    a.path([P(za,h0),P(zb,h0),P(zb,h1),P(za,h1)],True,False,False);a.col((1,.80,.40) if r.random()<.34 else (.11,.12,.27));a.c.fill()
            za,zb=z0+(z1-z0)*.30,z0+(z1-z0)*.62;hd=230*za;a.sh([(X(za),Y(za)),(X(za),Y(za)-hd),(X(zb),Y(zb)-230*zb),(X(zb),Y(zb))],(.42,.24,.17),6,False)
    return s
def snow(a,t,n=60,al=.9,seed=0):
    r=R(seed)
    for i in range(n):
        x,y,s=r.uniform(0,1080),r.uniform(0,1920),r.uniform(2,7);a.c.new_sub_path();a.c.arc((x+math.sin(t*.8+i)*30+t*18*s)%1100-10,(y+t*(60+s*34))%1960-20,s,0,7);a.c.close_path()
    a.col((.95,.96,1),al);a.c.fill()
def bg_corr():
    s,a=new(2600,2200);grad(a,(.80,.72,.56),(.70,.60,.46),-100,900);specks(a,-150,-100,2400,840,320,8);rect(a,-200,840,2800,600,(.17,.40,.32),10);rect(a,-200,826,2800,22,(.44,.56,.44),6)
    for i,n in enumerate(('49','50','51','52')):door(a,30+i*580,420,270,990,n,True,True)
    for x in(420,1000,1580):a.sh([(x,60),(x+80,44),(x+100,120),(x+40,150)],(.62,.34,.24),7,False)
    rect(a,-200,1400,2800,30,(.28,.16,.13),8);floor(a,1428,(.34,.17,.16),(.62,.50,.40),1080,22);return s
def bg_wall():
    s,a=new();grad(a,(.76,.67,.52),(.66,.56,.43),-100,900);specks(a,-150,-100,1240,860,240,13);rect(a,-200,900,1500,1300,(.17,.40,.32),10);rect(a,-200,886,1500,22,(.44,.56,.44),6);specks(a,-150,930,1240,1960,200,5,(.05,.15,.12),.3);return s
def intercom(a,x,y,k,on=0.):
    a.push(x,y,k);rect(a,-150,-240,300,480,(.60,.60,.64),12);rect(a,-116,-206,232,150,(.20,.19,.23),8)
    for i in range(4):a.ln([(-86,-176+i*30),(86,-176+i*30)],9,(.45,.44,.5))
    for i in range(9):rect(a,-104+(i%3)*76,-26+(i//3)*76,56,56,(.86,.83,.78),7);text(a,str(i+1),-76+(i%3)*76,16+(i//3)*76,38,OUT,'PRubik',.5,False)
    a.el(120,-26,12,12,(.95,.25,.2) if on else (.3,.1,.1),5)
    if on:a.glow(120,-26,90,(1,.3,.2),.9)
    a.pop()
def waves(a,x,y,t,k=1.,col=(1,.92,.62),dirs=(-1,1)):
    for s in dirs:
        for i in range(3):
            q=(t*1.6+i/3)%1;r=(120+q*230)*k;c=a.c;c.new_path();c.arc(x,y,r,-.5,.5) if s>0 else c.arc(x,y,r,math.pi-.5,math.pi+.5);c.set_line_width(13*k);a.col(col,1-q);c.stroke()
def bg_steps():
    s,a=new();grad(a,(.78,.70,.55),(.60,.52,.42),-100,1000);specks(a,-150,-100,1240,1900,260,15);a.sh([(-200,1500),(1300,560),(1300,2200),(-200,2200)],(.20,.40,.34),10,False)
    for i in range(12):x,y=-160+i*124,1720-i*92;a.sh([(x,y),(x+126,y),(x+126,2200),(x,2200)],(.58,.52,.50) if i%2 else (.63,.57,.54),8,False);rect(a,x-10,y-16,140,26,(.74,.68,.62),7)
    a.ln([(-160,1330),(1300,250)],30);a.ln([(-160,1330),(1300,250)],16,(.52,.28,.17));[a.ln([(-100+i*250,1290-i*185),(-100+i*250,1650-i*185)],15,OUT) for i in range(6)];window(a,120,150,250,420);return s
def bg_hall():
    """прихожая 1998"""
    s,a=new();rect(a,-200,-200,1500,1620,(.78,.60,.38),0)
    for i in range(18):
        rect(a,-160+i*84,-200,40,1600,(.73,.54,.33),0)
        for j in range(12):a.el(-98+i*84,-90+j*126+(i%2)*60,10,15,(.60,.36,.24),0);a.ln([(-98+i*84,-74+j*126+(i%2)*60),(-98+i*84,-50+j*126+(i%2)*60)],5,(.42,.44,.24))
    door(a,330,290,420,1110,None,True);rect(a,40,440,190,250,(.95,.90,.80),9);rect(a,40,440,190,70,(.72,.16,.14),9);text(a,'ДЕКАБРЬ 1998',135,484,23,(1,.95,.88),'PRubik',.5,False);text(a,'14',135,630,110,OUT,'PRubik',.5,False)
    rect(a,850,470,230,30,(.45,.26,.16),8);[a.ln([(890+i*72,500),(890+i*72,540),(912+i*72,540)],10) for i in range(3)];a.sh([(880,540),(960,540),(990,980),(860,980)],(.30,.36,.30),10,True)
    rect(a,-200,1392,1500,34,(.46,.26,.16),9);rect(a,-200,1424,1500,900,(.56,.34,.20),0)
    for i in range(9):a.ln([(540+(i-4)*130,1424),(540+(i-4)*330,2060)],7,(.36,.20,.13))
    a.sh([(180,1560),(900,1560),(1050,1800),(30,1800)],(.62,.18,.18),10,False);a.sh([(230,1590),(850,1590),(970,1770),(110,1770)],(.76,.44,.24),7,False);return s
