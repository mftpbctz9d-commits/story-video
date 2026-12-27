from sh3 import *
import cairocffi as cairo
def chief(a,x,y,k,**kw):
    d=dict(wide=1.32,big=1.18,mous=True,eyec=(1,.50,.38),glow=1.1);d.update(kw);officer(a,x,y,k,**d)
def papa_t(a,x,y,k,**kw):leha(a,x,y,k,jacket=False,glasses=False,legc=(.30,.36,.44),slip=((.40,.30,.24),(.40,.30,.24)),**kw)
def papa_c(a,x,y,k,t=0,la=UL0,ra=UR0,lh='fist',rh='fist',hx=0,hy=0,hr=0,grey=1,skin=SK,clip_=False,legs_=True,capon=False,**E):
    a.push(x,y,k);b=math.sin(t*1.6)*3;a.push(0,b);body_u(a,la,ra,lh,rh,clip_,skin=skin,legs_=legs_);a.pop();head_l(a,hx,hy+62+b,1.02,hr,skin=skin,glasses=False,grey=grey,**E)
    if capon:cap(a,hx,hy+70,1.0,hr)
    a.pop()
KP=dict(addr='кв. 47',items=('Алексей. Шесть лет.',),when='14 декабря 1998, 00:04',cause=('Расписался,','не читая.'))
def crayon(a,x,y,k,r=0,skin=SK,cuff=(.42,.58,.78)):
    a.push(x,y,k,r);a.sh([(-16,0),(16,0),(22,-60),(22,-230),(-22,-230),(-22,-60)],CRAY,9,False);a.sh([(-22,-90),(22,-90),(22,-200),(-22,-200)],(.95,.90,.82),7,False);limb(a,[(150,-60),(560,240)],120,cuff,11,shd(cuff,.8),False);a.sh([(-20,-190),(60,-220),(150,-150),(190,-30),(110,40),(30,-10),(-34,-90)],skin,12,True);[a.ln([(-8,-160+i*36),(48,-140+i*40)],8) for i in range(3)];a.pop()
def cream(a,al):
    if al>0:a.col((1,.95,.82),al);a.c.paint()
def cuts4(n,w,z):
    C=[];S=lambda t,f:C.append((t,f))
    def h(a,z_,x,y,r=0):cam(a,z_,x,y,r);B(a,'hall')
    def s0(a,t,p,d):
        h(a,1.02+.16*p,540,960);chief(a,540,650,.62,t=t,m=spk('f1'),hy=20*p);rim(a,lambda:kid(a,250,1180,.62,t=t,gx=.7,gy=-.6,br=.4,op=.8),(1,.8,.5));a.pop();night(a,.45);vig(a,800,1200,.6);date(a,'14 декабря 1998, 00:01',t,3.6)
    S(0,s0)
    def s1(a,t,p,d):
        h(a,1.9,540,1000);rim(a,lambda:kid(a,540,960,.8,t=t,gx=.2,gy=-.5,op=.62,br=.3,m=spk('e1'),ra=((190,330),(110,60)),rh='fist'),(1,.8,.5));a.pop();night(a,.35);vig(a,900,1000,.55)
    S(w('e1',0)-.1,s1)
    def s2(a,t,p,d):
        q=ease(t/.8);h(a,1.7+.1*p,540,760);chief(a,540,650,.66,t=t,m=spk('f2'),hy=26*q,cb=(60,520-20*q,.02),mc=-.5);a.pop();night(a,.5);vig(a,760,1000,.7)
    S(w('f2',0)-.15,s2)
    def s3(a,t,p,d):
        h(a,1.75,540,1050);rim(a,lambda:kid(a,540,960,.8,t=t,gx=0,gy=-.8+.9*(p<.35),br=.6,mc=.3,m=spk('e2'),la=((-190,330),(-110,400)),ra=((190,330),(110,400)),hold=lambda a:clipb(a,0,400,.85,0,False)),(1,.8,.5));a.pop();night(a,.35);vig(a,900,1000,.55)
    S(w('e2',0)-.12,s3)
    def s4(a,t,p,d):
        h(a,2.5+.5*p,540,680);chief(a,540,650,.66,t=t,m=spk('f3'),mc=-1.6);a.pop();night(a,.55);vig(a,850,900,.8)
    S(w('f3',0)-.12,s4)
    e0=w('e4',0)-.05;e1=z('e4')+.25
    def s5(a,t,p,d):
        q=clamp((T0()-e0)/(e1-e0));cam(a,1.75+.1*p,560,1400);B(a,'desk');proto(a,540,960,.95,kidsig=q,blank=True,fillp=0,s1=0);x=350+ 370*.82*q;crayon(a,x+20,1462-abs(math.sin(t*11))*70*(q<1),1.,.25);a.pop();warm(a,.3);vig(a,960,1100,.5)
    S(e0-.35,s5)
    def s6(a,t,p,d):
        cam(a,1.02+.08*p,540,960);B(a,'desk');proto(a,540,960,.95,kidsig=1,blank=True,fillp=clamp((t)/1.0),**KP);a.pop();night(a,.4);vig(a,960,1000,.6);a.glow(540,800,700,(.5,.6,1),.15)
    S(e1+.15,s6)
    def s7(a,t,p,d):
        q=eout(t/.35);h(a,1.2,520,960);chief(a,620,650,.62,t=t);rim(a,lambda:kid(a,520,1200,.6,t=t,gx=-.8,br=.6,m=0));rim(a,lambda:papa_t(a,-60+q*260,890,.68,t=t,gx=.8,br=.9,ang=.6,pr=.7,m=spk('g1'),ra=((330,380),(470,420)),rh='open',la=((-330,300),(-330,60)),lh='open',hr=.05),(1,.8,.5));a.pop();night(a,.4);vig(a,850,1200,.55)
    S(w('g1',0)-.25,s7)
    def s8(a,t,p,d):
        cam(a,1.5+.3*p,540,900+240*ease(p));B(a,'desk');proto(a,540,960,.95,.01,kidsig=1,**KP);thumbs(a);a.pop();night(a,.3);vig(a,960,1000,.6)
    S(z('g1')+.12,s8)
    def s9(a,t,p,d):
        h(a,2.0+.15*p,480,860);rim(a,lambda:papa_t(a,480,890,.72,t=t,gx=.7,gy=-.3,br=.3+.5*(p>.5),ang=.5,m=spk('g2')),(1,.8,.5));a.pop();night(a,.45);vig(a,850,1000,.65)
    S(w('g2',0)-.1,s9)
    def s10(a,t,p,d):
        c_=T0()>w('f4',3)-.1;q=back((T0()-w('f4',3)+.1)/.3) if c_ else 0;h(a,1.65,560,800);chief(a,540,650,.66,t=t,m=spk('f4'),clip_=False,mc=-.8,ra=((420,520),(250+60*q,560-60*q)),la=((-400,560),(-200,640)),rh='fist')
        if q>0:cap(a,540+240*q,1190-40*q,.62,.12)
        a.pop();night(a,.5);vig(a,820,1000,.7)
    S(w('f4',0)-.12,s10)
    def s11(a,t,p,d):
        h(a,1.9,500,900);rim(a,lambda:papa_t(a,480,890,.72,t=t,gx=.8,gy=0,br=-.3,ang=1,m=spk('g3'),ra=((330,430),(380,250)),rh='open'),(1,.8,.5));a.pop();night(a,.45);vig(a,850,1000,.65)
    S(w('g3',0)-.12,s11)
    def s12(a,t,p,d):
        q=clamp(t/.75);cam(a,1.7+.1*p,540,1300);B(a,'desk');proto(a,540,960,.95,s2=0,s1=q,kidsig=1,**KP);X=540+(-280+510*q)*.95;Y=960+(392+22*math.sin(t*26))*.95;a.push(X,Y,1.,0);limb(a,[(130,-190),(6,-8)],20,(.20,.30,.62),7,bend=False);arm(a,(760,240),(500,-20),(200,-110),110,TEE,SK,cuff=TEE,hand='fist',hk=1.4);a.pop();a.pop();warm(a,.2);vig(a,960,1100,.55)
    S(z('g3')+.08,s12)
    def s13(a,t,p,d):
        h(a,1.42+.14*p,500,1070);rim(a,lambda:papa_c(a,690,850,.62,t=t,hy=60,hx=-50,hr=-.10,gx=-.7,gy=.5,grey=0,br=.7,ang=-.3,mc=-.4,m=spk('g4'),tear=.4*p,la=((-330,640),(-420,620)),lh='open',ra=((400,520),(220,640)),op=.85),(1,.8,.5));rim(a,lambda:kid(a,310,1150,.62,t=t,big=True,gx=.7,gy=-.6,br=.5,mc=.3),(1,.8,.5));a.pop();warm(a,.25);vig(a,950,1000,.55)
    S(w('g4',0)-.3,s13)
    E3=z('e3')
    def s14(a,t,p,d):
        h(a,1.15+.1*p,540,1000);q=ease((t-.9)/1.1);off_=ease(t/1.0)
        rect(a,330,290,420,1110,(.06,.05,.09),8);officer(a,540,700+60*off_*-1,.52*(1-.18*off_),t=t,al=clamp(1.3-off_*.9),clip_=False);ww=420*q
        if ww>4:a.sh([(330,290),(330+ww,290+50*(1-q)),(330+ww,1400),(330,1400)],(.46,.25,.15),10,False)
        rim(a,lambda:kid(a,540,1190,.66,t=t,big=True,m=spk('e3'),br=.9,mc=1,pr=1.15,gy=-.1,tear=.6*clamp(t/1.5),ra=((230,300),(200,110)),rh='open'),(1,.8,.5));a.pop();night(a,.45);vig(a,1000,1000,.65)
    S(w('e3',0)-.15,s14)
    def s15(a,t,p,d):
        cam(a,3.0-1.3*ease(t/1.0),540,1130-190*ease(t/1.));B(a,'stair');rim(a,lambda:leha(a,540,926,.68,t=t,gy=.9*(1-ease((t-.6)/.4)),op=.8,mc=.8,la=((-300,470),(-120,450)),br=.4),(.6,.7,1));a.pop();night(a,.5);vig(a,850,1000,.6);cream(a,.8*(1-t/.35))
    S(E3+.55,s15)
    def s16(a,t,p,d):
        cam(a,1.35+.12*p,540,900);B(a,'stair');officer(a,740,722,.63,t=t);rim(a,lambda:leha(a,320,940,.66,t=t,gx=.8,gy=-.4,ang=.4,br=.2,m=spk('i1')),(.6,.7,1));a.pop();night(a,.5);vig(a,820,1050,.6)
    S(w('i1',0)-.1,s16)
    def s17(a,t,p,d):
        cam(a,2.6+.25*p,540,860);B(a,'stair');rim(a,lambda:leha(a,540,926,.68,t=t,gx=.3,gy=-.4,br=1,mc=.6,m=spk('i2',.7),tear=.25*p,pr=1.1),(.6,.7,1));a.pop();night(a,.5);vig(a,860,900,.7)
    S(w('i2',0)-.35,s17)
    def s18(a,t,p,d):
        cam(a,2.3+.2*p,560,650);B(a,'stair');q=ease(t/.8);officer(a,560,722,.66,t=t,m=spk('h2') if T0()<w('h2',2)-.1 else 0,op=1-.45*q,glow=1-.5*q,hy=16*q,hr=.04*q,mc=.8*q);a.pop();night(a,.55);vig(a,820,900,.7)
    S(z('i2')+.25,s18)
    def s19(a,t,p,d):
        q=ease((T0()-w('h2',4)+.1)/.6);cam(a,1.4,560,900);B(a,'stair');officer(a,700,722,.63,t=t,m=spk('h2'),op=.7,mc=.6,la=((-420,520),(-420-70*q,560-40*q)),clip_=False,ra=((400,520),(170,640)),rh='fist');rim(a,lambda:leha(a,240,940,.66,t=t,gx=.9,gy=.2*q,br=.7,mc=.6,ra=((320,470),(300+60*q,440)),rh='open' if q>.3 else 'fist'),(.6,.7,1));clipb(a,470-40*q,1030-20*q,.62,-.06);a.pop();night(a,.5);vig(a,850,1050,.6)
    S(w('h2',2)-.1,s19)
    def s20(a,t,p,d):
        cam(a,1.95+.2*p,520,880);B(a,'stair');rim(a,lambda:leha(a,520,926,.68,t=t,gx=.5,gy=-.35,br=.8,mc=.4,m=spk('i3'),tear=.5+.4*p,hr=.03),(.6,.7,1));a.pop();night(a,.42);vig(a,860,950,.6)
    S(w('i3',0)-.12,s20)
    def s21(a,t,p,d):
        cam(a,1.05+.07*p,540,960,.01*math.sin(t*30));B(a,'desk');proto(a,540,960,.95,-.01+.008*math.sin(t*37),s1=1,kidsig=1,items=('Жильцы.','Все.'),when='14 декабря, 01:00',cause=('Второй взрыв. Газ.',),hl=(-380,-70,470,80) if t>.5 else None);thumbs(a,skin=(.80,.79,.74));a.pop();mul(a,(1,.62,.55),.4+.2*math.sin(t*9));vig(a,960,1000,.65);date(a,'00:59',t+.2,9)
    S(w('h1',0)-.12,s21)
    def s22(a,t,p,d):
        off=t>.55;q=ease((t-.45)/.35);cam(a,1.85+.1*p,540,900);B(a,'stair');X=560-60*q
        def hold(a):
            if off:
                a.push(330,300-150*q,.95,.35)
                for s in(-1,1):a.el(s*62,0,50,58,(.80,.90,1),12,a=.45)
                a.ln([(-14,-6),(14,-6)],10);a.ln([(110,-16),(200,10)],9);a.pop()
        rim(a,lambda:leha(a,500,926,.68,t=t,glasses=not off,gx=.2+.5*off,gy=.4,ang=1,br=.2,m=spk('i4'),ra=((330,430),(250+30*q,260-60*q)),rh='fist',hold=hold,sw=1));a.pop();night(a,.3);vig(a,860,1000,.55)
    S(w('i4',0)-.12,s22)
    def lens(a,t,p,d):
        T=T0();fill(a,(.80,.76,.68));c=a.c;yy=620-240*ease((T-w('i5',0))/1.3)
        L=(('Подпись лица,',0),('не достигшего',1),('четырнадцати лет,',1),('недействительна.',2))
        def txt():
            hl=T>w('i5',2)-.05
            if hl:c.save();c.set_operator(cairo.OPERATOR_MULTIPLY);a.col((1,.78,.28));c.rectangle(90,yy+3*190-88,900*clamp((T-w('i5',2)+.05)/.35),124);c.fill();c.restore()
            for i,(q,_) in enumerate(L):text(a,q,540,yy+i*190,86,(.20,.17,.2) if not(hl and i==3) else (.70,.10,.10),'PMono',.5,False)
        text(a,'…при наличии двух подписей.',540,yy-250,44,(.4,.37,.38),'PMono',.5,False);txt()
        c.push_group();a.col((.05,.03,.08),.64);c.paint();c.set_operator(cairo.OPERATOR_CLEAR);gx=540+16*math.sin(t*2);gy=840+12*math.sin(t*1.6)
        for X in(gx+10,gx-1000):c.save();c.translate(X,gy);c.scale(478,430);c.new_sub_path();c.arc(0,0,1,0,7);c.restore();c.fill()
        c.pop_group_to_source();c.paint()
        for X in(gx+10,gx-1000):a.el(X,gy,478,430,None,42,OUT);a.ln([(X-330,gy-250),(X-200,gy-350)],26,(1,1,1),a=.55)
        a.ln([(gx+470,gy-60),(gx+700,gy-90)],40)
    S(w('i5',0)-.3,lens)
    def s24(a,t,p,d):
        q=math.sin(t*37)*3;cam(a,2.45+.25*p,560,670);B(a,'stair');officer(a,560+q,722,.66,t=t,m=spk('h3'),op=1,glow=.6+.5*math.sin(t*23),mc=.6,skin=mix((.80,.79,.74),SK,.35*p));a.pop();night(a,.5-.2*p);vig(a,820,900,.65)
    S(w('h3',0)-.15,s24)
    def s25(a,t,p,d):
        cam(a,1.7+.15*p,520,920);B(a,'stair');rim(a,lambda:leha(a,500,940,.68,t=t,glasses=False,gx=.4,gy=-.3,br=1,mc=-1,m=spk('i6',1.2),tear=1,ra=((340,330),(380,120)),rh='fist',la=((-330,330),(-360,120)),hold=lambda a:clipb(a,400,-40,1.0,.12)));a.pop();night(a,.25);vig(a,860,1050,.5)
    S(w('i6',0)-.1,s25)
    def s26(a,t,p,d):
        cam(a,1.05+.06*p,540,960);B(a,'desk');proto(a,540,960,.95,s1=1,kidsig=1,items=('Жильцы.','Все.'),when='14 декабря, 01:00',cause=('Второй взрыв. Газ.',));q=ease(t/1.35);R0=20+1250*q**1.4;c=a.c
        for col,e in(((.25,.12,.08),34),((1,.52,.12),16),((1,.88,.45),4)):
            a.path([(470+math.cos(j*.3307)*(R0+e)*(1+.13*math.sin(j*2.7)+.07*math.sin(j*5.3+t*3)),1420+math.sin(j*.3307)*(R0+e)*(1+.13*math.sin(j*2.7)+.07*math.sin(j*5.3+t*3))) for j in range(19)],True,True,False);a.col(col);c.fill()
        c.save();a.path([(470+math.cos(j*.3307)*R0*(1+.13*math.sin(j*2.7)+.07*math.sin(j*5.3+t*3)),1420+math.sin(j*.3307)*R0*(1+.13*math.sin(j*2.7)+.07*math.sin(j*5.3+t*3))) for j in range(19)],True,True,False);c.clip();B(a,'desk');c.restore()
        r=R(3)
        for j in range(46):
            u=(t*.8+r.random())%1;x=470+r.uniform(-1,1)*(R0+80);a.c.arc(x+30*math.sin(u*6+j),1420-u*900,r.uniform(3,9)*(1-u)+1,0,7);a.col((1,.65,.25),1-u);a.c.fill()
        a.pop();a.glow(470,1420,500+600*q,(1,.5,.15),.5*(1-q*.6));vig(a,960,1100,.45)
    S(z('i6')+.2,s26)
    def s27(a,t,p,d):
        f=clamp((t-.15)/.9);q=ease((t-.1)/.9);cam(a,1.9+.1*p,560,760);B(a,'stair')
        sk=mix((.80,.79,.74),SK,q);papa_c(a,560,722,.66,t=t,skin=sk,gx=-.3,gy=.1-.2*q,op=.55+.45*q,br=.6,mc=-.2,m=spk('g5'),tear=.5*clamp((t-1.5)/1.),la=((-400,560),(-200,660)),ra=((400,560),(200,660)))
        if f<1:cap(a,560+170*f,726-120*math.sin(f*2.4)+900*f*f,.66,2.6*f)
        a.pop();night(a,.45*(1-q));vig(a,840,1050,.55-.15*q);a.glow(560,800,800,(1,.85,.5),.22*q)
    S(w('g5',0)-.55,s27)
    def s28(a,t,p,d):
        cam(a,1.55+.12*p,540,900);B(a,'stair');rim(a,lambda:papa_c(a,610,730,.66,t=t,op=0 if t>.9 else .9,gx=-.7,gy=.7,br=.5,mc=-.9,m=spk('g6'),hx=-60,hy=50,hr=-.16,tear=.7,la=((-300,520),(-260,700)),ra=((400,560),(260,700))))
        rim(a,lambda:leha(a,420,985,.62,.05,t=t,glasses=True,op=0,mc=-.8,br=.6,tear=.8,hr=.16,hx=40,ra=((320,470),(420,440)),rh='open'))
        a.push(610,730,.66);arm(a,(-190,322),(-520,560),(-230,760),104,COAT,SK,hand='open',flip=-1);a.pop();a.pop();warm(a,.3);vig(a,860,1050,.45);a.glow(520,800,900,(1,.85,.5),.18)
    S(w('g6',0)-.35,s28)
    def s29(a,t,p,d):
        cam(a,1.1,540,980);B(a,'stair');rim(a,lambda:papa_c(a,480,735,.60,t=t,gx=.8,br=.5,mc=-.3));rim(a,lambda:leha(a,215,926,.60,t=t,gx=.8,br=.4,mc=-.6));q=eout(t/.4);rim(a,lambda:gena(a,1180-330*q,980,.66,t=t,soot=1,gx=-.8,br=.9,m=spk('j1'),ra=((330,420),(200,580)),la=((-320,440),(-330,300)),lh='point'));a.pop();vig(a,850,1200,.45)
    S(w('j1',0)-.25,s29)
    def line(a,t,cl=0.):
        for i in(7,6,5,4,3,2,1,0):
            u=(t*.42)%1;j=i+u;x=-60+j*165;y=1500-j*122;k=.40;b=abs(math.sin(t*8+i))*8;officer(a,x,y-1480*k-b+40,k,t=t+i,op=.8,mc=.5,glow=.5,clip_=True,ra=((400,520),(170,560)))
    def s30(a,t,p,d):
        cam(a,1.05+.06*p,540,960);B(a,'steps');line(a,t);a.pop();night(a,.6);vig(a,900,1200,.55)
    S(z('j1')+.3,s30)
    def s31(a,t,p,d):
        cam(a,2.0+.12*p,560,1010);B(a,'stair');rim(a,lambda:gena(a,560,1010,.70,t=t,soot=1,gx=.9,gy=.3,br=1.1,pr=.6,m=spk('j2',.8),sw=1,la=((-300,430),(-90,240)),lh='open'),(.6,.7,1));a.pop();night(a,.45);vig(a,900,1000,.6)
    S(w('j2',0)-.15,s31)
    def girl(a,x,y,k,t,q,m=0,**kw):officer(a,x,y,k,t=t,girl=True,wide=.88,m=m,op=.75,mc=.4,clip_=False,skin=(.86,.82,.78),la=((-380,520),(-150,600-60*q)),ra=((360,520),(150,600-60*q)),rh='fist',**kw);clipb(a,x+5*k,y+(560-60*q)*k,1.1*k,.03)
    def s32(a,t,p,d):
        q=ease(t/.7);cam(a,1.7+.12*p,540,860);B(a,'stair')
        for s in(-1,1):officer(a,540+s*330,700,.55,t=t+s,op=.7,glow=.5)
        rim(a,lambda:girl(a,540,800,.62,t,q,spk('k1')),(.6,.75,1));a.pop();night(a,.5);vig(a,850,1000,.6)
    S(w('k1',0)-.35,s32)
    def s33(a,t,p,d):
        cam(a,1.35-.33*ease(p),540,900);B(a,'stair');r=R(2);q=ease(t/.6)
        for row,(yy,k,nn) in enumerate(((560,.36,7),(660,.46,5),(800,.60,4))):
            for i in range(nn):
                x=540+(i-(nn-1)/2)*(1240/nn)+(row%2)*30
                officer(a,x,yy,k,t=t+i*.7+row,op=.8,glow=.6,mc=.5,clip_=False,la=((-380,520),(-150,560-100*q)),ra=((360,520),(150,560-100*q)),rh='fist');clipb(a,x,yy+(520-110*q)*k,1.1*k,r.uniform(-.08,.08))
        a.pop();night(a,.55);vig(a,850,1150,.55)
    S(z('k1')+.2,s33)
    def s34(a,t,p,d):
        cam(a,1.2+.35*p,540,820);B(a,'steps');q=clamp(t/.4);mul(a,(.16,.15,.30),.9)
        chief(a,540,620,.86,t=t,m=spk('f5'),glow=1.6,clip_=False,la=((-420,560),(-200,700)),ra=((420,560),(200,700)),rh='fist',skin=(.62,.60,.62));a.pop();mul(a,(.55,.45,.60),.6);vig(a,780,900,.85)
        if t<.12 or .22<t<.3:a.col((.02,.01,.04),.92);a.c.paint()
    S(w('f5',0)-.45,s34)
    S(z('f5')+.35,lambda a,t,p,d:(fill(a,(.03,.025,.06)),stamp(a,'НЕДЕЙСТВИТЕЛЬНО',540,860,.66,t-.08,sub='Серия 5: начальник')))
    return C
def shakes4(w,z):return [(w('g1',0)-.1,18),(w('h1',0),16),(w('i5',2),16),(w('f5',0)-.35,24),(w('f5',4),14),(z('f5')+.45,22)]
