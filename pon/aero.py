from fig import *
import sets
CO=(.55,.80,1);GR=(.35,1,.72);WM=(1,.76,.42);RDA=(1,.28,.20);ICE=(.80,.92,1)
KIRA=Sp(skin=(.95,.75,.65),hair=(.13,.13,.22),style='tail',iris=(.24,.48,.72),lip=(.78,.38,.40),fem=1,coat=(.80,.36,.20),front='knit',legs=(.13,.15,.24),wide=.86,len=-380,heads=1)
CAP=Sp(skin=(.86,.62,.48),hair=(.17,.12,.12),style='short',iris=(.34,.26,.20),jaw=1,hat='cap',coat=(.90,.93,.97),front='shirt',legs=(.10,.12,.22),len=-390,wide=1.02)
ECAP=Sp(CAP,cold=1,skin=(.70,.78,.86),hair=(.30,.36,.46),iris=(.86,.95,1),lip=(.45,.52,.62),coat=(.80,.88,.96))
DAD=Sp(skin=(.88,.66,.52),hair=(.36,.25,.20),style='short',iris=(.24,.48,.72),jaw=1,hat='cap',coat=(.24,.18,.17),front='coat',scarf=(.80,.74,.62),legs=(.10,.12,.22),len=-330,wide=1.05)
EDAD=Sp(DAD,cold=1,skin=(.70,.78,.86),iris=(.86,.95,1),lip=(.45,.52,.62),coat=(.26,.33,.44),scarf=(.60,.70,.80),hair=(.34,.40,.50))
KIDK=Sp(skin=(.97,.79,.68),hair=(.13,.13,.22),style='tail',iris=(.24,.48,.72),kid=1,fem=1,coat=(.90,.72,.28),front='knit',legs=(.70,.30,.34),len=-360,wide=1.)
def aur(a,t,al=.5,y=300):
    c=a.c;c.save();c.set_operator(cairo.OPERATOR_ADD)
    for j,(col,yy,am) in enumerate((((.10,.95,.60),y,1.),((.15,.55,.95),y+120,.6),((.75,.25,.85),y-120,.5))):
        for i in range(24):
            x=-160+i*62;q=math.sin(i*.42+t*.35+j*2)*90+math.sin(i*.9-t*.5+j)*40;h=360+150*math.sin(i*.7+t*.8+j);g=cairo.LinearGradient(0,yy+q-h,0,yy+q+60);k=al*am*(.35+.65*(.5+.5*math.sin(i*.55+t*.6+j*1.7)))*.30;g.add_color_stop_rgba(0,*col,0);g.add_color_stop_rgba(.8,*col,k);g.add_color_stop_rgba(1,*col,0);c.set_source(g);c.rectangle(x,yy+q-h,64,h+60);c.fill()
    c.restore()
HZ=820
def bg_sky():
    s,a=new();LG(a,0,-140,0,HZ+60,(.020,.030,.095),(.10,.17,.32));a.c.paint();r=R(3)
    for i in range(240):O(a,r.uniform(-160,1240),r.uniform(-140,HZ-60),r.uniform(1,3.4),(.85,.92,1),r.uniform(.2,.9))
    F(a,[(-200,HZ+20),(-60,HZ-90),(120,HZ-40),(300,HZ-150),(480,HZ-50),(700,HZ-120),(880,HZ-60),(1060,HZ-160),(1300,HZ-40),(1300,HZ+60),(-200,HZ+60)],(.07,.11,.22));F(a,[(-200,HZ+30),(100,HZ-20),(420,HZ+10),(760,HZ-30),(1300,HZ+10),(1300,HZ+80),(-200,HZ+80)],(.11,.17,.31))
    LG(a,0,HZ,0,2060,(.20,.30,.48),(.52,.64,.82));a.c.rectangle(-200,HZ+16,1500,1500);a.c.fill();F(a,[(500,HZ+16),(580,HZ+16),(1080,2100),(0,2100)],(.13,.16,.24));F(a,[(496,HZ+16),(500,HZ+16),(0,2100),(-40,2100)],(.75,.84,.95));F(a,[(580,HZ+16),(584,HZ+16),(1120,2100),(1080,2100)],(.75,.84,.95))
    for i in range(9):y0=HZ+30+i*i*17;y1=y0+12+i*7;f=lambda y:(y-HZ)/1280;F(a,[(540-4-f(y0)*22,y0),(540+4+f(y0)*22,y0),(540+4+f(y1)*22,y1),(540-4-f(y1)*22,y1)],(.85,.90,.96),False,.8)
    for i in range(60):y=HZ+40+r.uniform(0,1)**1.5*1200;x=r.choice((-1,1))*r.uniform(80+(y-HZ)*.45,900)+540;TP(a,[(x,y),(x+60,y-8),(x+140,y+2)],3,2,(.70,.80,.95))
    return s
def rl(i):z=1/(1+i*.34);y=HZ+16+1000*z*z*1.05;return y,(y-HZ-16)/1264
def lights(a,t,q=1.,col=WM,n=13,al=1.):
    """огни полосы: q доля включённых от ближних к дальним"""
    for i in range(n):
        if i/n<q:
            y,f=rl(i)
            for s in(-1,1):x=540+s*(44+f*560);r=3+15*f;O(a,x,y,r,mix(col,(1,1,1),.5),al);light(a,x,y,26+190*f,col,(.55+.2*f)*al);light(a,x,y+20*f,60+330*f,col,.22*al)
def light(a,x,y,rad,col,al=.5):
    c=a.c;c.save();c.set_operator(cairo.OPERATOR_SCREEN);g=cairo.RadialGradient(x,y,1,x,y,rad);g.add_color_stop_rgba(0,*col,al);g.add_color_stop_rgba(.45,*col,al*.35);g.add_color_stop_rgba(1,*col,0);c.set_source(g);c.arc(x,y,rad,0,7);c.fill();c.restore()
def planef(a,x,y,k,t=0,ghost=0.,num='712',lit_=1.,gear=1,al=1.):
    """самолёт спереди; x,y = колёса"""
    c=a.c
    if al<1:c.push_group()
    a.push(x,y,k);b=mix((.88,.92,.97),(.55,.68,.84),ghost);d=tone(b,.62);ink=(.07,.09,.17)
    P_(a,[(-24,-420),(24,-420),(16,-700),(-16,-700)],tone(b,.8),False,6,ink);P_(a,[(-150,-690),(150,-690),(150,-672),(-150,-672)],d,False,5,ink)
    for s in(-1,1):
        P_(a,[(s*110,-250),(s*740,-330),(s*752,-316),(s*120,-190)],d,False,7,ink);O(a,s*330,-205,82,ink);O(a,s*330,-205,74,tone(b,.85));O(a,s*330,-205,58,(.05,.06,.11));[TP(a,[(s*330,-205),(s*330+54*math.cos(t*18+j*1.05),-205+54*math.sin(t*18+j*1.05))],3,8,(.25,.29,.40)) for j in range(6)];O(a,s*330,-205,14,b);O(a,s*748,-324,9,(1,.2,.2) if s<0 else (.2,1,.4));a.glow(x+s*748*k,y-324*k,120*k,(1,.2,.2) if s<0 else (.2,1,.4),.6)
        if gear:L_(a,[(s*150,-190),(s*150,-40)],16,ink);[RR(a,s*150-34+j*38,-66,30,66,10,(.05,.05,.08)) for j in(0,1)]
    O(a,0,-290,188,ink);O(a,0,-290,180,b)
    c.save();c.new_path();c.arc(0,-290,180,0,7);c.clip();LG(a,-120,0,180,0,(.02,.04,.14),(.02,.04,.14),0,.55);c.paint();LG(a,0,-290,0,-110,(.02,.04,.14),(.02,.04,.14),0,.5);c.paint();c.restore()
    P_(a,[(-104,-372),(-54,-412),(54,-412),(104,-372),(86,-332),(-86,-332)],(.05,.08,.17) if not ghost else (.50,.75,.95),False,6,ink);[TP(a,[(q,-410),(q*1.3,-334)],6,6,ink) for q in(-34,0,34)];TP(a,[(-92,-372),(-52,-402)],3,6,(.6,.8,1))
    if gear:L_(a,[(0,-120),(0,-30)],16,ink);RR(a,-28,-56,24,56,8,(.05,.05,.08));RR(a,4,-56,24,56,8,(.05,.05,.08))
    text(a,num,0,-190,58,(.12,.18,.36),'PRubik',.5,False);a.pop()
    if al<1:c.pop_group_to_source();c.paint_with_alpha(al)
    if lit_:
        for s in(-1,1):a.glow(x+s*120*k,y-226*k,620*k*lit_,(1,.96,.85),.9*al);O(a,x+s*120*k,y-226*k,22*k,(1,1,.96),al)
        a.glow(x,y-90*k,360*k,(1,.96,.85),.6*al)
def planes(a,x,y,k,t=0,ghost=0.,num='712',door=0.,flip=1,al=1.,r=0,gear=1):
    """самолёт сбоку, нос вправо; x,y центр по колёсам"""
    c=a.c
    if al<1:c.push_group()
    a.push(x,y,k,r,flip);b=mix((.88,.92,.97),(.58,.71,.86),ghost);ink=(.07,.09,.17);d=tone(b,.62);tl=mix((.78,.24,.16),(.36,.50,.70),ghost)
    P_(a,[(-640,-330),(-800,-620),(-700,-620),(-500,-340)],tl,False,7,ink);BD=[(-720,-300),(-560,-350),(-200,-366),(380,-366),(560,-340),(660,-280),(690,-236),(640,-196),(500,-168),(-300,-164),(-540,-210)];P_(a,BD,b,True,8,ink)
    cl(a,BD,True,lambda:(LG(a,0,-300,0,-160,(.02,.04,.14),(.02,.04,.14),0,.55),c.paint(),RR(a,-800,-236,1700,16,0,tl)))
    for i in range(14):X=-430+i*62;RR(a,X,-312,30,42,12,(1,.86,.52) if not ghost else (.80,.95,1));
    P_(a,[(548,-326),(610,-300),(634,-268),(556,-272)],(.05,.08,.17) if not ghost else (.6,.8,.95),False,5,ink);P_(a,[(-160,-226),(120,-226),(-60,-96),(-260,-90)],d,False,7,ink);RR(a,-60,-168,190,70,34,ink);RR(a,-54,-162,178,58,28,tone(b,.85));O(a,122,-133,20,(.05,.06,.12),1,28)
    if gear:
        for q in(-90,470):L_(a,[(q,-168),(q,-40)],14,ink);O(a,q-18,-26,26,(.05,.05,.08));O(a,q+22,-26,26,(.05,.05,.08))
    a.push(-690,-520,1,0,flip);text(a,num,0,0,64,(1,1,1),'PRubik',.5,False);a.pop()
    if door:RR(a,400,-338,64*door,128,6,(1,.84,.5) if not ghost else (.03,.04,.10));P_(a,[(400,-206),(464,-206),(400,0),(330,0)],tone(b,.5),False,6,ink);[a.ln([(400-i*11,-180+i*30),(458-i*21,-180+i*30)],5,(.8,.86,.95)) for i in range(6)]
    a.pop()
    if al<1:c.pop_group_to_source();c.paint_with_alpha(al)
    a.glow(x+flip*122*k,y-133*k,60*k,ICE if ghost else WM,.3)
def tower(a,x,y,k,on=1.):
    a.push(x,y,k);ink=(.05,.07,.15);P_(a,[(-90,0),(-64,-560),(64,-560),(90,0)],(.30,.38,.54),False,8,ink);LG(a,0,0,90,0,(.02,.03,.1),(.02,.03,.1),.0,.6);a.c.rectangle(0,-560,80,560);a.c.fill();P_(a,[(-150,-560),(150,-560),(190,-720),(-190,-720)],mix((.1,.12,.2),(1,.80,.45),on),False,9,ink);[TP(a,[(q,-560),(q*1.25,-720)],9,9,ink) for q in(-100,-34,34,100)];P_(a,[(-206,-720),(206,-720),(170,-770),(-170,-770)],(.62,.72,.88),False,8,ink);L_(a,[(0,-770),(0,-930)],9,ink);O(a,0,-930,12,(1,.2,.2));a.pop();a.glow(x,y-930*k,150*k,(1,.2,.2),.8);a.glow(x,y-640*k,460*k,WM,.55*on)
def scene(a,t,z=1.,x=540,y=960,fg=.4,li=1.,au=.5,r=0,mid=None):
    cam(a,z,x,y,r);B(a,'sky');aur(a,t,au);li and lights(a,t,li)
    if mid:mid(a)
    if fg:fog(a,t,560,fg*.75,(.55,.68,.88),30,1.);fog(a,t*1.4+9,1050,fg,(.70,.80,.95),46,1.1)
def wrap(a,t,vy=880,vr=1150,va=.6,sn=50,cold=0):cold and mul(a,(.7,.82,1),cold);vig(a,vy,vr,va);sn and snow(a,t*1.5,sn,.75,3)
def bg_room():
    """вышка изнутри без окна: рамы и пульт"""
    s,a=new();ink=(.03,.04,.09);c=a.c
    P_(a,[(-200,-200),(1300,-200),(1300,150),(-200,190)],(.10,.12,.21),False,10,ink)
    for q in(-1,1):P_(a,[(540+q*250,150),(540+q*284,150),(540+q*340,1230),(540+q*296,1230)],(.13,.16,.27),False,8,ink)
    P_(a,[(-200,1220),(1300,1220),(1300,1280),(-200,1280)],(.24,.29,.44),False,9,ink);LG(a,0,1280,0,2060,(.13,.16,.27),(.05,.06,.12));c.rectangle(-200,1280,1500,900);c.fill()
    for i in range(3):P_(a,[(-120+i*440,1340),(260+i*440,1340),(280+i*440,1640),(-140+i*440,1640)],(.08,.10,.18),False,8,ink)
    r=R(5)
    for i in range(40):x,y=-100+(i%14)*88,1700+(i//14)*76;O(a,x,y,15,r.choice(((.9,.3,.2),(.3,.9,.6),(.95,.75,.3),(.25,.3,.42),(.25,.3,.42))));O(a,x-4,y-5,4,(1,1,1),.6)
    return s
for q in('sky','room'):setattr(sets,'bg_'+q,globals()['bg_'+q])
def radar(a,x,y,k,t,blip=.5,lab='712',col=GR):
    a.push(x,y,k);O(a,0,0,330,(.03,.05,.09));O(a,0,0,310,(.02,.12,.10));c=a.c
    for r_ in(100,200,300):c.new_path();c.arc(0,0,r_,0,7);a.col(col,.4);c.set_line_width(4);c.stroke()
    a.ln([(-300,0),(300,0)],3,col,a=.35);a.ln([(0,-300),(0,300)],3,col,a=.35);an=t*2.2
    for i in range(22):c.new_path();c.move_to(0,0);c.arc(0,0,304,an-.045*(i+1),an-.045*i+.004);c.close_path();a.col(col,.42*(1-i/22));c.fill()
    X,Y=230*blip,-190*blip;pul=.6+.4*math.sin(t*6);O(a,X,Y,17,(1,.95,.7),pul+.2);c.new_path();c.arc(X,Y,30+26*((t*1.2)%1),0,7);a.col((1,.9,.6),1-(t*1.2)%1);c.set_line_width(5);c.stroke();text(a,lab,X+34,Y-20,54,(1,.92,.65),'PRubik',0,False)
    P_(a,[(math.cos(i*.314)*334,math.sin(i*.314)*334) for i in range(20)],None or (0,0,0),True,0) if False else None;a.pop();a.glow(x,y,520*k,col,.28);a.glow(x+X*k,y+Y*k,140*k,WM,.6)
def wave(a,x,y,w_,h,t,m,col=CO,lw=9):
    P=[(x-w_/2+i*w_/60,y+math.sin(i*1.9+t*31)*math.sin(i*.7+t*13)*h*(.06+m)*math.sin(math.pi*i/60)) for i in range(61)];a.ln(P,lw,col);a.ln(P,lw*.35,(1,1,1));a.glow(x,y,w_*.5,col,.35+.5*m)
def radiob(a,t,m,col=CO,z=1.,on=1):
    """рация крупно"""
    ink=(.03,.04,.09);cam(a,z,540,900);LG(a,0,0,0,1900,(.10,.12,.22),(.04,.05,.10));a.c.paint();P_(a,[(60,430),(1020,430),(1050,1330),(30,1330)],(.19,.22,.33),False,13,ink);LG(a,60,430,1000,1330,(.5,.65,.9),(.02,.02,.06),.18,.45);a.c.rectangle(50,440,980,880);a.c.fill();RR(a,130,520,820,340,24,(.015,.03,.06))
    if on:wave(a,540,690,760,300,t,m,col)
    for i in range(8):
        for j in range(17):O(a,150+j*34,950+i*36,10,(.05,.06,.11))
    O(a,850,1050,96,ink);O(a,850,1050,86,(.36,.40,.54));TP(a,[(850,1050),(896,985)],10,14,(.95,.95,1));O(a,850,1230,20,(1,.3,.2) if on else (.25,.1,.1));on and a.glow(850,1230,160,(1,.3,.2),.8);a.pop();on and a.glow(540,690,700,col,.3)
def cock(a,t,z=1.,x=540,y=900,alarm=0.,front=None,**kw):
    """кабина: за стеклом туман, капитан"""
    cam(a,z,x,y+4*math.sin(t*17)*.5,.006*math.sin(t*2.3));LG(a,0,0,0,1200,(.05,.08,.18),(.30,.42,.62));a.c.paint();fog(a,t*8,-100,.5,(.7,.8,.95),60,1.3);front and front(a);ink=(.03,.04,.09)
    P_(a,[(-200,-200),(1300,-200),(1300,240),(900,170),(180,170),(-200,240)],(.12,.14,.24),False,10,ink);[P_(a,[(540+q*300,160),(540+q*336,160),(540+q*470,1240),(540+q*410,1240)],(.14,.17,.28),False,9,ink) for q in(-1,1)]
    r=R(8)
    for i in range(30):O(a,60+(i%10)*106,30+(i//10)*50,10,r.choice(((.9,.35,.2),(.3,.9,.6),(.95,.75,.3),(.3,.36,.5),(.3,.36,.5))),.4+.6*((t*2+i*.37)%1>.3))
    lm(a,540,1690,1.,Sp(CAP,heads=1),t,RDA if alarm and math.sin(t*9)>0 else CO,side=1 if alarm else -1,**kw)
    P_(a,[(-200,1370),(200,1290),(880,1290),(1300,1370),(1300,2200),(-200,2200)],(.10,.12,.20),False,11,ink)
    for i,X in enumerate((210,430,650,870)):O(a,X,1470,88,ink);O(a,X,1470,78,(.04,.06,.11));q=2.4+math.sin(t*(1+i*.3)+i)*.5+i*.4;TP(a,[(X,1470),(X+math.cos(q)*60,1470+math.sin(q)*60)],10,3,(1,.7,.3))
    a.pop();alarm and mul(a,(1,.72,.70),.35+.3*math.sin(t*9))
def fuel(a,t,mm,ss,z=1.):
    cam(a,z,540,900);LG(a,0,0,0,1900,(.08,.09,.17),(.03,.03,.07));a.c.paint();ink=(.02,.02,.05);O(a,540,820,390,ink);O(a,540,820,366,(.10,.12,.20));c=a.c
    for f0,f1,col in((.0,.22,(.9,.2,.15)),(.22,.5,(.95,.7,.2)),(.5,1,(.3,.8,.5))):c.new_path();c.arc(540,820,310,math.pi*(.8+1.4*f0),math.pi*(.8+1.4*f1));a.col(col);c.set_line_width(42);c.set_line_cap(0);c.stroke();c.set_line_cap(1)
    q=math.pi*(.8+1.4*clamp(mm/20.+.006*math.sin(t*20)));TP(a,[(540-math.cos(q)*50,820-math.sin(q)*50),(540,820),(540+math.cos(q)*285,820+math.sin(q)*285)],22,7,(1,.95,.9));O(a,540,820,30,(.8,.2,.15));text(a,'ТОПЛИВО',540,1000,58,(.8,.88,1),'PRubik',.5,False);s=max(0,mm*60+ss-t);text(a,f'{int(s//60)}:{int(s%60):02d}',540,1110,124,(1,.35,.22),'PMono',.5,False);a.pop();a.glow(540,1080,500,(1,.25,.15),.35+.25*math.sin(t*8));vig(a,880,1000,.55)
def people(a,t,sp,rows_=((1010,.30,9),(1130,.40,8),(1290,.55,6)),up=0.,al=1.,eyes=1.,seed=2,br=0):
    """толпа: силуэты в тумане; up поднимают головы, br пар изо рта"""
    r=R(seed)
    for row,(y,k,nn) in enumerate(rows_):
        for i in range(nn):
            x=540+(i-(nn-1)/2)*(1150/nn)+r.uniform(-22,22);h=r.uniform(.88,1.08)*k;c0=mix((.30,.40,.58),(.16,.22,.36),row/2) if sp else r.choice(((.52,.22,.20),(.20,.36,.44),(.55,.42,.20),(.24,.26,.46),(.35,.42,.30)));sk=(.66,.76,.88) if sp else (.92,.70,.58);dy=abs(math.sin(t*4+i*1.3))*8*(br>0)
            a.push(x,y-dy,h);F(a,[(-100,0),(-118,-380),(-96,-600),(-36,-650),(36,-650),(96,-600),(118,-380),(100,0)],c0,True,al);LG(a,0,0,110,0,(.02,.03,.12),(.02,.03,.12),0,.45*al);a.path([(-100,0),(-118,-380),(-96,-600),(-36,-650),(36,-650),(96,-600),(118,-380),(100,0)],True,True,False);a.c.fill();hy=-750+14*(1-up);O(a,0,hy,84,sk,al,96)
            ha=r.randrange(4);hc=mix(c0,(.05,.05,.1),.45);F(a,[(-88,hy-6),(-92,hy-70),(0,hy-116),(92,hy-70),(88,hy-6),(50,hy-44-26*up),(-50,hy-44-26*up)],hc if ha else mix(sk,(1,1,1),.2),True,al)
            if up>.05 or not sp:
                for s in(-1,1):O(a,s*32,hy+8-16*up,11 if sp else 8,(.95,1,1) if sp else (.10,.08,.12),al*(up if sp else 1))
            a.pop()
            if sp and up>.3 and eyes:a.glow(x,y-dy+(hy)*h,130*h,ICE,.55*up*al)
            if br:
                u=(t*.55+i*.37+row*.2)%1;O(a,x+30*h+50*u*h,y+(-700-70*u)*h,(30+80*u)*h,(.95,.98,1),.55*(1-u)**1.3)
def breath(a,x,y,k,t,n=3):
    for i in range(n):
        u=(t*.6+i/n)%1;c=a.c;X,Y,r_=x+(50+190*u)*k,y+(10-60*u)*k,(34+130*u)*k;g=cairo.RadialGradient(X,Y,1,X,Y,r_);g.add_color_stop_rgba(0,.96,.98,1,.62*(1-u));g.add_color_stop_rgba(1,.96,.98,1,0);c.set_source(g);c.arc(X,Y,r_,0,7);c.fill()
def room(a,t,z=1.,x=540,y=900,li=1.,mid=None,fg=.45,dark=0.,f=1):
    cam(a,z,x,y);a.push(0,0);B(a,'sky');aur(a,t,.45);lights(a,t,li);mid and mid(a);fog(a,t,560,fg,(.6,.72,.9),30);a.pop();dark and mul(a,(1-dark,1-dark,1-dark*.7));Bb(a,'room',f) if f>1 else B(a,'room')
def kira(a,x,y,k,t,l=None,lc=CO,side=-1,**kw):lm(a,x,y,k,KIRA,t,lc,side=side,**{**dict(m=M(l) if l else 0),**kw})
def mic(a,x,y,k,r=0):
    a.push(x,y,k,r);L_(a,[(0,60),(0,420)],26,(.05,.06,.11));P_(a,[(-74,-120),(74,-120),(90,0),(62,84),(-62,84),(-90,0)],(.26,.30,.42),True,8,(.03,.04,.09));[TP(a,[(-70,-92+i*30),(70,-92+i*30)],6,6,(.10,.12,.20)) for i in range(6)];O(a,0,108,15,(1,.25,.2));a.pop();a.glow(x,y+108*k,120*k,(1,.25,.2),.7)
def title(a,t,s,sub):
    B(a,'sky');aur(a,t,.6);lights(a,t,1.);fog(a,t,620,.5,(.6,.72,.9));night(a,.35);q=back(t/.3);a.push(540,560,max(.01,q));text(a,'ПОЛОСА ЗАНЯТА',0,0,104,(1,1,1),'PRubik',.5,False,20,(.04,.05,.13));text(a,s,0,110,64,(1,.80,.42),'PRubik',.5,False,16,(.04,.05,.13));sub and text(a,sub,0,196,50,(.85,.92,1),'PRubik',.5,False,14,(.04,.05,.13));a.pop();vig(a,800,1150,.5);snow(a,t,60,.8)
