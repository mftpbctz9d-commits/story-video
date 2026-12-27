from sets import *
from sh3 import vig
NV=(.10,.14,.26);BL=(.22,.34,.52);IC=(.62,.76,.86);PW=(.95,.93,.87);OR=(.92,.40,.12);DK=(.07,.09,.17);SK2=(.93,.72,.56);WD=(.55,.36,.22);RD=(.72,.17,.16);GN=(.28,.44,.38);MU=(.86,.64,.24)
def tq():return int(TM['T']*12)/12     # 12 кадров в секунду, как бумажная анимация
def Pp(a,pts,col,sm=False,d=8,edge=True,al=1.):
    """вырезанный из бумаги слой с тенью"""
    c=a.c;ks=1/max(.3,a.k)
    for q,h in((1.5,.10),(1.,.16),(.55,.18)):c.save();c.translate(d*q*.7*ks,d*q*ks);a.path(pts,True,sm,False);a.col((.01,.02,.06),h*al);c.fill();c.restore()
    a.path(pts,True,sm,False);a.col(col,al);c.fill_preserve()
    if edge:c.save();c.clip_preserve();c.set_line_width(5*ks);a.col(mix(col,(1,1,1),.38),.75*al);c.translate(1.5*ks,1.5*ks);c.stroke();c.restore();c.new_path()
    else:c.new_path()
def Rc(x,y,w,h,j=0,seed=0):r=R(seed);q=lambda:r.uniform(-j,j);return [(x+q(),y+q()),(x+w*.5,y+q()),(x+w+q(),y+q()),(x+w+q(),y+h*.5),(x+w+q(),y+h+q()),(x+w*.5,y+h+q()),(x+q(),y+h+q()),(x+q(),y+h*.5)]
def Ci(x,y,rx,ry=None,n=16,j=0,seed=0):ry=ry or rx;r=R(seed);return [(x+math.cos(i*6.283/n)*(rx+r.uniform(-j,j)),y+math.sin(i*6.283/n)*(ry+r.uniform(-j,j))) for i in range(n)]
def pin(a,x,y,r=9):a.el(x,y,r,r,(.75,.62,.35),0);a.el(x-r*.3,y-r*.3,r*.35,r*.35,(1,.95,.8),0)
def seg(a,p,q,w,col,d=6):
    dx,dy=q[0]-p[0],q[1]-p[1];L=math.hypot(dx,dy) or 1;n=(-dy/L*w/2,dx/L*w/2);u=(dx/L*w*.42,dy/L*w*.42);Pp(a,[(p[0]+n[0],p[1]+n[1]),(p[0]-u[0],p[1]-u[1]),(p[0]-n[0],p[1]-n[1]),(q[0]-n[0],q[1]-n[1]),(q[0]+u[0],q[1]+u[1]),(q[0]+n[0],q[1]+n[1])],col,False,d)
ST={'anya':dict(c=OR,h=(.22,.12,.10),sk=SK2),'boris':dict(c=(.24,.30,.40),h=(.60,.60,.60),sk=(.88,.66,.52)),'doc':dict(c=(.80,.82,.80),h=(.38,.28,.20),sk=(.90,.72,.60)),'gosha':dict(c=MU,h=(.55,.25,.10),sk=(.95,.72,.58)),'raya':dict(c=GN,h=(.80,.62,.30),sk=(.95,.78,.66)),'six':dict(c=RD,h=DK,sk=(.10,.12,.2))}
def man(a,n,x,y,k,r=0,la=((-150,-470),(-170,-330)),ra=((150,-470),(170,-330)),legs=True,hx=0,hy=0,hr=0,gx=0.,gy=0.,op=1.,br=0.,m=0.,w=1.,outd=False,al=1.):
    """бумажная кукла, origin ступни, рост ~860"""
    s=ST[n];c=s['c'];sk=s['sk'];t=tq();a.push(x,y,k,r)
    if legs:
        for q in(-1,1):seg(a,(q*52*w,-330),(q*58*w,-60),84,mix(NV,(1,1,1),.08));Pp(a,[(q*30*w-20,-64),(q*30*w+70*max(0,q)+20,-64),(q*30*w+96*max(.1,q)+10,0),(q*30*w-40-(q<0)*40,0)],DK)
    seg(a,(-120*w,-620),la[0],72,mix(c,(0,0,0),.12));seg(a,la[0],la[1],64,mix(c,(0,0,0),.12));Pp(a,Ci(*la[1],38),sk if not outd else DK)
    Pp(a,[(-112*w,-690),(-150*w,-560),(-140*w,-290),(140*w,-290),(150*w,-560),(112*w,-690),(0,-715)],c)
    if n=='doc':Pp(a,[(-50,-690),(0,-560),(50,-690)],(.35,.55,.62),False,3)
    elif n=='boris':[Pp(a,Ci(0,-600+i*80,11),(.85,.70,.35),True,2,False) for i in range(4)]
    elif n=='gosha':Pp(a,[(-84,-640),(84,-640),(104,-300),(-104,-300)],PW,False,4);Pp(a,Rc(-50,-460,100,70),(.86,.84,.78),False,3)
    elif n=='anya' or n=='six':Pp(a,[(-14,-690),(14,-690),(12,-300),(-12,-300)],mix(c,(0,0,0),.25),False,3);Pp(a,Rc(-116*w,-520,232*w,26),(.95,.92,.75),False,2)
    else:[Pp(a,[(-130+i*52,-520),(-104+i*52,-560),(-78+i*52,-520),(-104+i*52,-480)],(.90,.86,.74),True,2,False) for i in range(6)]
    a.push(hx,-800+hy,1,hr+.012*math.sin(t*2+x))
    if n in('anya','six') and (outd or n=='six'):Pp(a,Ci(0,0,150,160,14,8,3),mix(c,(1,1,1),.05));Pp(a,Ci(0,6,120,130,18,10,5),(.93,.88,.78))
    if n=='anya':Pp(a,[(-128,-30),(-120,-130),(0,-168),(120,-130),(128,-30),(120,130),(70,150),(-70,150),(-120,130)],s['h'],True)
    if n=='raya':Pp(a,Ci(0,-20,136,140,14,6,2),s['h']);Pp(a,Ci(-120,110,40,60),s['h'],True);Pp(a,Ci(120,110,40,60),s['h'],True)
    Pp(a,[(-98,-90),(-106,10),(-80,92),(0,124),(80,92),(106,10),(98,-90),(0,-116)],sk,True)
    if n=='six':Pp(a,[(-98,-90),(-106,10),(-80,92),(0,124),(80,92),(106,10),(98,-90),(0,-116)],(.05,.07,.14),True,2,False)
    else:
        for q in(-1,1):
            X=q*40+gx*8
            if op>.15:Pp(a,Ci(X,-6,20,22*op),(1,.99,.95),True,2,False);a.el(X+gx*8,-4+gy*8,9,9*min(1,op*1.2),DK,0)
            else:a.ln([(X-18,0),(X+18,0)],7,DK)
            Pp(a,[(X-24,-42-br*14+q*br*-4),(X+24,-42-br*14+q*br*4),(X+22,-32-br*14+q*br*4),(X-22,-32-br*14-q*br*4)],mix(s['h'],DK,.4),False,2,False)
        Pp(a,[(gx*10-4,8),(gx*10+16,44),(gx*10-14,46)],mix(sk,(.6,.25,.2),.35),False,3,False)
        if m>.08:Pp(a,Ci(gx*8,72,22,5+m*18),(.35,.10,.12),True,1,False)
        else:a.ln([(-20+gx*8,74),(22+gx*8,74+br*-3)],7,(.45,.18,.18))
        if n=='anya':Pp(a,[(-112,-30),(-112,-110),(0,-150),(112,-110),(112,-30),(60,-84),(-20,-92),(-70,-60)],s['h'],True,5)
        if n=='boris':Pp(a,[(-92,40),(-60,58),(0,50),(60,58),(92,40),(70,130),(0,156),(-70,130)],s['h'],True,4);m<=.08 or Pp(a,Ci(0,82,20,5+m*16),(.35,.10,.12),True,1,False);Pp(a,[(-112,-70),(-100,-140),(0,-160),(100,-140),(112,-70)],(.20,.24,.34),False,6);Pp(a,Rc(-120,-86,240,34),(.30,.36,.48),False,4)
        if n=='doc':
            Pp(a,[(-106,-40),(-100,-124),(20,-144),(104,-110),(106,-30),(70,-90),(-60,-96)],s['h'],True,5)
            for q in(-1,1):a.el(q*40+gx*8,-6,32,32,None,7,DK)
            a.ln([(-10+gx*8,-6),(10+gx*8,-6)],6,DK)
        if n=='gosha':Pp(a,[(-104,-70),(-120,-170),(-50,-200),(40,-206),(120,-166),(104,-70)],PW,True,6);Pp(a,Rc(-106,-92,212,34),(.86,.84,.78),False,3);Pp(a,[(-60,50),(0,38),(60,50),(40,66),(-40,66)],s['h'],True,3)
        if n=='raya':Pp(a,[(-112,-20),(-104,-116),(0,-146),(104,-116),(112,-20),(50,-96),(-50,-96)],s['h'],True,5);Pp(a,Ci(-112,0,22,34),DK,True,4);Pp(a,Ci(112,0,22,34),DK,True,4);a.ln([(-112,-30),(-90,-140),(0,-172),(90,-140),(112,-30)],14,DK,True)
    a.pop();seg(a,(120*w,-620),ra[0],72,c);seg(a,ra[0],ra[1],64,c);Pp(a,Ci(*ra[1],38),sk if not outd else DK);pin(a,-120*w,-620);pin(a,120*w,-620);a.pop()
def wall(a,c0=(.30,.40,.52),c1=(.20,.28,.40),fl=1400):
    a.col(c0);a.c.paint()
    for i in range(8):Pp(a,Rc(-140+i*180,-140,172,fl+130,4,i),mix(c0,c1,(i%3)*.35),False,4)
    Pp(a,Rc(-200,fl,1500,800,6,3),mix(WD,DK,.35),False,14);[Pp(a,Rc(-200,fl+70+i*110,1500,10,3,i),mix(WD,DK,.55),False,2,False) for i in range(5)]
def flakes(a,t,n=60,al=1.,sp=1.):
    r=R(11)
    for i in range(n):
        x,y,s=r.uniform(-50,1130),r.uniform(0,1920),r.uniform(4,13);X=(x-t*sp*(120+s*60))%1220-70;Y=(y+t*(80+s*26))%1980-30;a.el(X+3,Y+5,s,s*.8,(.02,.04,.1),0,a=.25*al);a.el(X,Y,s,s*.8,(.96,.97,.98),0,a=al)
def lampl(a,x,y,r,al=.45):a.glow(x,y,r,(1,.74,.38),al)
def plate(a,x,y,k=1.,food=True):
    Pp(a,Ci(x,y,92*k,46*k),PW,True,7);Pp(a,Ci(x,y,62*k,30*k),(.84,.84,.80),True,2,False)
    if food:Pp(a,Ci(x,y-4,48*k,22*k,10,5,int(x)),(.72,.40,.20),True,4)
def boots(a,x,y,k,col=DK,wet=0,t=0):
    a.push(x,y,k)
    if wet:Pp(a,Ci(10,8,210+wet*60,40+wet*10,16,8,4),(.40,.62,.76),True,2,False,.75)
    for s in(-1,1):X=s*66;Pp(a,[(X-46,-230),(X+46,-230),(X+48,-90),(X+100,-60),(X+110,0),(X-50,0)],col,False,8);Pp(a,Rc(X-54,-250,108,38),mix(col,(1,1,1),.3),False,4);Pp(a,Rc(X-54,-6,170,20),mix(col,(0,0,0),.4),False,3)
    if wet:
        for i in range(4):u=(t*.9+i*.27)%1;a.el(-90+i*62,-200+u*200,8,13*(1-.3*u),(.72,.88,.96),0,a=.9*(1-u*.4))
    a.pop()
def cuts21(n,w,z):
    C=[];S=lambda t,f:C.append((t,f));T=lambda:TM['T']
    def cm(a,z_=1.,x=540,y=960,r=0.):a.push(540,960,z_,r);a.c.translate(-x,-y)
    def table(a,t,last=1.,steam=True):
        Pp(a,Ci(540,1330,560,190,22,5,1),mix(WD,(1,.8,.5),.12),True,18);Pp(a,Ci(540,1318,520,166,22,4,2),mix(WD,(1,.8,.5),.28),True,4,False)
        for i,(x,y) in enumerate(((160,1290),(330,1220),(540,1196),(750,1220),(920,1290))):plate(a,x,y,.9)
        if last>0:plate(a,540,1430-(1-last)*260,1.15);
        if steam and last>=1:
            for i in range(3):u=(t*.4+i/3)%1;Pp(a,Ci(510+i*34+14*math.sin(u*7+i),1390-u*190,14+u*20),(.9,.92,.95),True,2,False,.55*(1-u))
    def lamp(a):a.ln([(540,-100),(540,330)],8,DK);Pp(a,[(470,330),(610,330),(700,450),(380,450)],RD,False,10);lampl(a,540,520,900,.5)
    def s0(a,t,p,d):
        cm(a,1.03+.10*p,540,1000+60*p);wall(a);lamp(a);tt_=tq();q=eout((T()-w('p1',8))/.6)
        for i,(k_,x) in enumerate((('boris',130),('doc',335),('raya',745),('anya',950))):man(a,k_,x,1560-(i in(1,2))*70,.88,legs=False,gx=(.5,.3,-.3,-.5)[i],gy=.6,op=.8,la=((-150,-470),(-60,-390)),ra=((150,-470),(60,-390)))
        man(a,'gosha',540,1470,.86,legs=False,gy=.8,ra=((150,-500),(60,-330+0*q)),la=((-150,-500),(-60,-330)));table(a,tt_,q);a.pop();vig(a,1000,1150,.55)
    S(0,s0)
    def s1(a,t,p,d):
        cm(a,1.5+.35*p,540,1250);wall(a);lamp(a);Pp(a,Rc(400,820,280,420,4,8),mix(WD,DK,.2),False,12);[Pp(a,Rc(430+i*66,850,40,300),mix(WD,DK,.45),False,3) for i in range(4)];table(a,tq());a.pop();vig(a,1000,900,.7)
    S(w('p2',0)-.12,s1)
    PZ=['boris','doc','gosha','raya','anya']
    def s2(a,t,p,d):
        q=ease((T()-w('p3',4)-.3)/1.4);cm(a,1.02+.5*q,540+330*q,1060+60*q);wall(a,(.34,.36,.42),(.24,.26,.34),1300);Pp(a,Rc(-40,760,1180,40,3,2),WD,False,10)
        for i,k_ in enumerate(PZ):x=95+i*162;Pp(a,[(x-50,820),(x+50,820),(x+76,1080),(x-76,1080)],ST[k_]['c'],False,9);a.ln([(x,790),(x,826)],8,DK);boots(a,x,1420,.44,mix(ST[k_]['c'],DK,.6))
        a.ln([(940,790),(940,860)],8,DK);boots(a,925,1440,.66,RD) ;a.pop();vig(a,1100,1100,.6)
        if T()>w('p3',5)-.1:g=back((T()-w('p3',5)+.1)/.3);a.push(540,520,g,-.04);Pp(a,Rc(-210,-90,420,170,5,3),PW);text(a,'45',0,56,170,RD,'PHand',.5,False);a.pop()
    S(w('p3',0)-.12,s2)
    def s3(a,t,p,d):cm(a,1.2+.15*p,540,1150);wall(a,(.34,.36,.42),(.24,.26,.34),1100);boots(a,520,1370,1.7,RD,.3+.7*p,tq());a.pop();vig(a,1150,1000,.65)
    S(w('p4',0)-.12,s3)
    def s4(a,t,p,d):
        cm(a,1.05+.05*p,540,1000);wall(a);lampl(a,540,300,900,.35)
        for i,(k_,x) in enumerate((('doc',120),('gosha',330),('raya',760),('anya',960))):man(a,k_,x,1600,.84,gx=(.6,.5,-.5,-.6)[i],gy=.3,br=.5)
        man(a,'boris',545,1650,1.02,m=M('b1'),br=-.4,la=((-160,-470),(-60,-420)),ra=((160,-470),(60,-420)));boots(a,545,1250,.62,RD,0);a.pop();vig(a,1000,1200,.5)
    S(w('b1',0)-.15,s4)
    def s5(a,t,p,d):cm(a,1.0,540,960);wall(a,(.26,.32,.44));man(a,'boris',540,2250,2.1,m=M('b2'),br=-.7+.9*(T()>w('b2',2)-.2),gx=-.6 if T()>w('b2',2)-.2 else 0,legs=False);a.pop();vig(a,850,1050,.6)
    S(w('b2',0)-.12,s5)
    def s6(a,t,p,d):
        q=ease((T()-w('p5',7)+.2)/1.8);cm(a,1.0+1.1*q,540,960+60*q,-.02+.02*q);a.col((.16,.12,.12));a.c.paint();Pp(a,Rc(70,420,940,1080,6,2),PW,False,20);Pp(a,Rc(120,470,840,800,2,3),IC,False,3,False);c=a.c;c.save();c.rectangle(120,470,840,800);c.clip();Pp(a,[(100,1000),(300,840),(520,960),(760,800),(1000,980),(1000,1300),(100,1300)],(.86,.92,.95),False,5);Pp(a,Rc(330,640,420,240,3,5),RD,False,6);Pp(a,[(300,650),(540,560),(780,650)],DK,False,6)
        man(a,'boris',215,1330,.60,legs=False,ra=((130,-520),(230,-560)));man(a,'gosha',345,1360,.58,legs=False,ra=((150,-480),(260,-500)));man(a,'raya',745,1360,.58,legs=False,la=((-150,-480),(-260,-500)));man(a,'anya',875,1330,.58,legs=False,la=((-130,-520),(-240,-560)));[Pp(a,Ci(540+q*34,1246,20,34),(.62,.74,.84),True,3,False) for q in(-1,1)];man(a,'doc',265,1500,.50,legs=False,gy=-.3)
        c.restore();text(a,'Станция «Мирная-2». Мы.',540,1410,62,NV,'PHand',.5,False);a.pop()
        if q>.6:a.glow(540,900,330,(.7,.85,1),.28*q)
        vig(a,940,1000,.6)
    S(w('p5',0)-.12,s6)
    def s7(a,t,p,d):cm(a,1.0,540,960);wall(a,(.24,.34,.38),(.18,.26,.30));Pp(a,Rc(700,300,260,340,3,2),PW,False,8);Pp(a,Rc(816,380,28,180),RD,False,2,False);Pp(a,Rc(740,456,180,28),RD,False,2,False);man(a,'doc',500,2200,2.0,m=M('d1'),br=.3,gx=.2,op=.75,legs=False,hr=.04);a.pop();vig(a,850,1050,.6)
    S(w('d1',0)-.15,s7)
    def s8(a,t,p,d):
        a.col(NV);a.c.paint();flakes(a,tq(),24,.35,.3);pos=((280,560),(800,560),(280,1040),(800,1040),(540,800))
        for i,k_ in enumerate(PZ):
            u=T()-w('p6',2+i)+.06
            if u>0:
                q=back(u/.26);x,y=pos[i];a.push(x,y,(1.0 if i<4 else 1.12)*q,(-.05,.04,.03,-.04,.0)[i]);Pp(a,Rc(-205,-235,410,470,5,i),PW,False,12);c=a.c;c.save();c.rectangle(-180,-210,360,350);c.clip();Pp(a,Rc(-190,-220,380,370),mix(ST[k_]['c'],(1,1,1),.55),False,0,False);man(a,k_,0,760,.98,legs=False,gy=0);c.restore();text(a,('Борис','Доктор','Гоша','Рая','Я')[i],0,206,60,NV,'PHand',.5,False);a.push(168,-196);Pp(a,Ci(0,0,44),OR,True,6);text(a,str(i+1),0,20,58,PW,'PHand',.5,False);a.pop();a.pop()
        vig(a,850,1150,.4)
    S(w('p6',0)-.12,s8)
    KN=w('p7',4)
    def ext(a,t,z_=1.):
        a.col((.06,.09,.19));a.c.paint();Pp(a,[(-100,900),(150,780),(420,900),(700,760),(1200,900),(1200,2000),(-100,2000)],(.13,.19,.33),False,8);[Pp(a,[(200+i*30,0),(420+i*60,0),(300+i*140,700),(120+i*120,700)],(.20,.62,.55),True,0,False,.12) for i in range(4)]
        Pp(a,[(-100,1300),(1200,1260),(1200,2000),(-100,2000)],(.70,.80,.88),False,14);Pp(a,Rc(190,820,700,520,4,3),RD,False,16);[Pp(a,Rc(190,860+i*90,700,14,2,i),mix(RD,DK,.35),False,2,False) for i in range(5)];Pp(a,[(140,840),(230,700),(850,700),(940,840)],(.88,.93,.96),False,12);Pp(a,Rc(470,960,170,380,2,4),(.34,.38,.44),False,8);Pp(a,Ci(555,1050,38),(1,.80,.42),True,4);Pp(a,Rc(710,960,120,110,2,5),(1,.80,.42),False,5);Pp(a,Rc(250,960,120,110,2,6),(1,.80,.42),False,5);a.glow(770,1010,300,(1,.7,.3),.4);a.glow(310,1010,300,(1,.7,.3),.4);Pp(a,Rc(820,560,14,280),DK,False,4);Pp(a,Ci(827,560,20),RD,True,4);a.glow(827,560,150,(1,.2,.15),.6*(math.sin(t*4)>0))
    def s9(a,t,p,d):
        sh=0
        for i in range(3):u=T()-KN-.35-i*.42;sh+=(10*math.exp(-u*14)*math.sin(u*60) if u>0 else 0)
        cm(a,1.02+.5*ease(p),540+15*p+sh,960+110*p);ext(a,t);
        man(a,'six',556,1500,.40,legs=True,outd=True,la=((-150,-470),(-170,-330)),ra=((130,-740),(60,-860+20*math.sin(T()*16)))) if T()>w('p7',5)-.1 else None
        a.pop();flakes(a,tq(),90,1.,2.2);vig(a,1000,1150,.55)
        if T()>w('p7',7)-.05:g=back((T()-w('p7',7)+.05)/.3);a.push(540,430,g,.03);Pp(a,Rc(-240,-100,480,190,6,3),PW);text(a,'−50 °C',0,52,140,BL,'PHand',.5,False);a.pop()
    S(w('p7',0)-.15,s9)
    def door(a,k=1.,fr=0.,face=None):
        Pp(a,Rc(170,240,740,1400,3,2),(.36,.42,.50),False,18);Pp(a,Rc(220,290,640,1300,3,3),(.46,.53,.60),False,6);[Pp(a,Ci(250+(i%2)*580,340+(i//2)*300,16),(.72,.76,.80),True,4) for i in range(10)];Pp(a,Ci(540,700,216),(.30,.35,.43),True,10);c=a.c;c.save();c.new_path();c.arc(540,700,178,0,7);c.clip();Pp(a,Rc(300,480,500,500),(.05,.08,.18),False,0,False)
        if face:face(a)
        c.restore()
        if fr:
            for i in range(14):q=i*.4488;Pp(a,Ci(540+math.cos(q)*172,700+math.sin(q)*172,40+10*math.sin(i*3),None,7,10,i),(.88,.94,.97),False,3,False,.8*fr)
        Pp(a,Rc(700,1000,60,240),(.80,.62,.26),False,8);Pp(a,Ci(730,1240,46),(.80,.62,.26),True,8)
    def s10(a,t,p,d):
        cm(a,1.03+.06*p,540,1000);wall(a,(.26,.32,.44),(.18,.24,.36));lampl(a,540,200,800,.25)
        for i,(k_,x) in enumerate((('boris',130),('doc',330),('raya',750),('gosha',950))):man(a,k_,x,1560,.86,gx=0,gy=-.2,br=1,op=1)
        man(a,'anya',540,1660,.98,br=1.1,gy=-.1,la=((-150,-500),(-90,-600)));a.pop();vig(a,1000,1100,.6)
    S(w('p8',0)-.2,s10)
    def s11(a,t,p,d):cm(a,1.05+.12*p,540,900);wall(a,(.20,.26,.38),(.14,.20,.32));door(a,fr=1);a.pop();a.glow(540,700,300,(.5,.7,1),.25);vig(a,900,1050,.7)
    S(z('p8')+.25,s11)
    def s12(a,t,p,d):cm(a,1.0,540,960);wall(a,(.20,.26,.38),(.14,.20,.32));man(a,'anya',540,2350,2.25,m=M('p9'),br=1.2,gy=-.1,legs=False);a.pop();vig(a,850,1000,.7)
    S(w('p9',0)-.12,s12)
    def s13(a,t,p,d):
        cm(a,1.35+.35*p,540,760);wall(a,(.20,.26,.38),(.14,.20,.32));q=ease(t/.8);door(a,fr=.7,face=lambda a:(flakes(a,tq(),50,.8),man(a,'six',540,1480+260*(1-q),.95,legs=False,outd=True,m=0)));a.pop()
        # отпечаток ладони
        if T()>w('o2',2)-.1:
            g=clamp((T()-w('o2',2)+.1)/.15);a.push(690,760,1.05*g,.15);Pp(a,Ci(0,0,50,56),(.90,.95,.98),True,3,False,.85);[seg(a,(-36+i*24,-40),(-54+i*36,-130+abs(i-1.5)*14),22,(.90,.95,.98),2) for i in range(4)];seg(a,(40,0),(96,-34),22,(.90,.95,.98),2);a.pop()
        vig(a,820,950,.75);a.glow(540,800,420,(.4,.6,1),.22)
    S(w('o2',0)-.12,s13)
    def book(a,t,op=1.,l=0.):
        Pp(a,Rc(20,470,1040,900,4,2),(.45,.14,.12),False,22);Pp(a,Rc(50,500,480,840,3,3),PW,False,8);Pp(a,Rc(545,500,490,840,3,4),PW,False,8);[a.ln([(80,600+i*70),(500,600+i*70)],3,(.62,.72,.82)) for i in range(10)];[a.ln([(580,600+i*70),(1005,600+i*70)],3,(.62,.72,.82)) for i in range(10)]
        for i in range(7):a.ln([(90+j*13,585+i*70+8*math.sin(j*1.7+i)) for j in range(int(18+(i*7)%13))],4,(.30,.36,.55),True)
    def s14(a,t,p,d):
        cm(a,1.0+.1*p,540,940,-.03);a.col((.16,.12,.12));a.c.paint();[Pp(a,Rc(-200,-100+i*300,1500,290,4,i),mix(WD,DK,.45+.06*(i%2)),False,4) for i in range(8)];lampl(a,300,300,900,.5);book(a,t);q=1-ease(t/.7)
        if q>.02:Pp(a,[(540,480),(540+520*(2*(1-q)-1 if q<1 else -1)*1,480-60*math.sin(q*3.14)),(540+520*(2*(1-q)-1),1360-60*math.sin(q*3.14)),(540,1360)],(.88,.86,.80),False,14)
        text(a,'14 июня',600,570,54,NV,'PHand',0,False);a.pop();vig(a,940,1050,.6)
    S(w('p10',0)-.12,s14)
    def s15(a,t,p,d):
        cm(a,1.75+.15*p,780,900,-.03);a.col((.16,.12,.12));a.c.paint();lampl(a,300,300,900,.5);book(a,t);text(a,'14 июня',600,570,54,NV,'PHand',0,False)
        for i,(s_,y,sz,u0) in enumerate((('Нас девять.',760,76,w('p11',0)-.05),('Пересчитай.',920,76,w('p11',2)-.05))):
            n_=int(clamp((T()-u0)/.65)*len(s_)+.5)
            if n_:text(a,s_[:n_],585,y,sz,(.75,.10,.10),'PHand',0,False)
        if T()>z('p11')-.1:a.ln([(590,950),(590+400*ease((T()-z('p11')+.1)/.4),944)],10,(.75,.10,.10))
        a.pop();vig(a,900,1000,.65)
    S(w('p11',0)-.35,s15)
    E=z('p11')
    def s16(a,t,p,d):
        cm(a,1.5-.5*eout(t/1.5),540,900);wall(a,(.24,.30,.42),(.17,.22,.34),1420);lampl(a,540,250,1000,.35)
        for i in range(9):
            x=170+(i%3)*370;y=330+(i//3)*350;q=back((t-.12-i*.13)/.22)
            if t>.12+i*.13:
                nm=('Борис','Доктор','Гоша','Рая','Аня','','','','')[i];a.push(x,y,q,(-.05,.03,-.02,.04)[i%4]);Pp(a,Rc(-155,-60,310,110,4,i),PW if nm else (.55,.54,.52),False,9);Pp(a,Ci(0,-60,13),RD,True,5)
                if nm:text(a,nm,0,22,66,NV,'PHand',.5,False)
                else:a.ln([(-120,-6),(-40,10),(30,-14),(120,6)],16,DK,True);a.ln([(-110,14),(0,-12),(116,18)],12,DK,True)
                Pp(a,[(-34,64),(34,64),(20,100),(-20,100)],(.80,.62,.26),False,5);Pp(a,[(-46,104),(46,104),(66,236),(-66,236)],(ST[PZ[i]]['c'] if nm else (.13,.15,.24)),False,8);a.pop()
        a.pop();vig(a,900,1150,.55)
    S(E+.35,s16)
    def s17(a,t,p,d):
        a.col((.05,.07,.15));a.c.paint();flakes(a,tq(),40,.6,.6);q=back(t/.3);a.push(540,860,q,-.02);Pp(a,Rc(-450,-150,900,280,8,5),PW,False,16);text(a,'ПЕРЕСЧИТАЙ',0,38,148,NV,'PHand',.5,False);a.pop()
        if t>.5:text(a,'Серия 2: четверо, которых нет',540,1110,56,IC,'PHand',.5,False,alpha=clamp((t-.5)/.3))
    S(E+2.4,s17)
    return C
def shakes21(w,z):return [(z('p11')+.4,12),(z('p11')+2.45,14)]
