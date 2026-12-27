from sh41 import *
def cuts42(n,w,z):
    C=[];S=lambda t,f:C.append((t,f))
    ec=lambda a,x,y,k,t,l=None,sp=ECAP,**kw:lm(a,x,y,k,sp,t,ICE,(.02,.05,.22),-1,.5,**{**dict(m=M(l) if l else 0,blink=False),**kw})
    def pl(a,x=560,y=1010,k=.5,g=.6,**kw):planes(a,x,y,k,TM['T'],g,**kw)
    S(0,lambda a,t,p,d:(cock(a,t,1.5+.2*p,540,930,alarm=1,m=M('n4'),br=.9,ang=.9,mc=-.7,pr=.8,gx=.4*math.sin(t*4)),wrap(a,t,vr=1050,sn=0)))
    S(w('n4',2)-.1,lambda a,t,p,d:fuel(a,t,2,0,1.05+.1*p))
    S(w('n4',5)-.1,lambda a,t,p,d:(cock(a,t,2.4+.2*p,540,850,alarm=1,m=M('n4',),br=1,ang=1,mc=-.8,pr=.7),wrap(a,t,vr=900,sn=0)))
    def s3(a,t,p,d):scene(a,t,1.02+.14*p,540,1020,.4,mid=lambda a:(pl(a,door=1.),people(a,t,1,up=1.)));a.pop();wrap(a,t,sn=90)
    S(w('l21',0)-.25,s3)
    def s4(a,t,p,d):scene(a,t,1.4+.2*p,540,1050,.55,mid=lambda a:(people(a,t,1,((1010,.30,9),(1130,.40,8)),up=1.),ec(a,540,1560,.62,t,sp=EDAD,mc=0)));a.pop();wrap(a,t,vr=950,va=.7,sn=90)
    S(w('l21',6)-.15,s4)
    def s5(a,t,p,d):scene(a,t,2.4+.2*p,540,860,.4,mid=lambda a:ec(a,540,1700,1.02,t,'z4',sp=EDAD,mc=.1,br=.4));a.pop();wrap(a,t,vr=900,sn=110,cold=.2)
    S(w('z4',0)-.25,s5)
    def reel(a,t,p,z_=1.):
        LG(a,0,0,0,1900,(.12,.13,.22),(.04,.05,.10));a.c.paint();cam(a,z_+.08*p,540,860);ink=(.03,.04,.09);P_(a,[(50,390),(1030,390),(1050,1300),(30,1300)],(.32,.30,.34),False,13,ink);LG(a,50,390,1030,1300,(.8,.85,1),(.02,.02,.06),.15,.45);a.c.rectangle(40,395,1000,900);a.c.fill()
        for i,X in enumerate((300,780)):
            O(a,X,690,206,ink);O(a,X,690,194,(.42,.22,.16));O(a,X,690,150-40*i,(.55,.30,.20));O(a,X,690,86,(.80,.82,.88))
            for j in range(3):q=t*2.4+j*2.094;O(a,X+math.cos(q)*48,690+math.sin(q)*48,19,ink)
            O(a,X,690,18,ink)
        a.ln([(300,884),(430,980),(650,980),(780,884)],7,(.42,.22,.16));RR(a,470,930,140,90,10,(.62,.66,.76));RR(a,250,1090,580,140,10,(.94,.89,.76));text(a,'БОРТ 211',540,1160,70,(.70,.14,.13),'PRubik',.5,False);text(a,'последняя запись',540,1212,44,(.25,.22,.3),'PHand',.5,False);a.pop()
    def s6(a,t,p,d):room(a,t,1.25+.05*p,520,980,f=2,dark=.15);kira(a,360,1680,.86,t,gx=.7,gy=.4,br=.4,ang=.5,mc=-.3,lc=WM,side=1,ra=((190,-560),(330,-500)));P_(a,[(620,1010),(1060,1010),(1080,1260),(600,1260)],(.32,.30,.34),False,9,(.03,.04,.09));[(O(a,X,1110,82,(.03,.04,.09)),O(a,X,1110,74,(.45,.24,.17)),O(a,X,1110,30,(.8,.82,.88))) for X in(730,940)];a.pop();wrap(a,t,sn=0)
    S(w('l22',0)-.3,s6)
    S(w('l22',4)-.2,lambda a,t,p,d:(reel(a,t,p,1.02),vig(a,850,1000,.6)))
    def s8(a,t,p,d):
        LG(a,0,0,0,1900,(.40,.27,.18),(.16,.10,.12));a.c.paint();light(a,540,500,1200,(1,.8,.5),.45);cam(a,1.05+.1*p,540,960);P_(a,[(-200,1500),(1300,1500),(1300,1560),(-200,1560)],(.45,.28,.18),False,9);lm(a,330,1660,.92,DAD,t,(1,.82,.5),m=M('z1'),side=1,gx=.6,gy=.4,mc=1,hr=.06,op=.9,ra=((190,-560),(250,-420)));lm(a,740,1660,.62,KIDK,t,(1,.82,.5),side=-1,gx=-.5,gy=-.4,mc=1,br=.5,ra=((160,-560),(40,-700)),la=((-170,-560),(-100,-430)));O(a,716,1226,24,(.2,.2,.28));L_(a,[(716,1240),(716,1330)],14,(.2,.2,.28));a.pop();warm(a,.2);vig(a,900,1050,.6);dust(a,t,70)
    S(w('z1',0)-.35,s8)
    def s9(a,t,p,d):q=ease((t-.9)/.4);room(a,t,2.1+.4*q,540,870-20*q,f=7);kira(a,540,1690,1.,t,'l23',gx=.5*(1-q),gy=-.3*(1-q),br=.4+.7*q,ang=.6,mc=-.2,pr=1-.25*q);a.pop();wrap(a,t,vr=950,sn=0)
    S(w('l23',0)-.25,s9)
    kt=w('l23',7)-.2
    def s10(a,t,p,d):
        T=T0();W1=('посадку','кто вы','разрешаю','борт','712','вышка')
        def md(a):
            tower(a,250,1330,.75)
            for i,s in enumerate(W1):
                u=clamp((t-.25-i*.42)/2.2)
                if u>0:text(a,s,330+560*u+40*math.sin(i),900-160*math.sin(u*3)-i%3*90,54+36*u,mix(WM,ICE,u),'PRubik',.5,False,0,OUT,math.sin(min(1,u*1.05)*3.14)*.95)
            planef(a,760,1130,.42,t,.8,lit_=.35,al=clamp((t-2.)/1.8)*.85+.001)
        scene(a,t,1.03+.1*p,540,980,.8,mid=md);a.pop();wrap(a,t)
    S(kt,s10)
    def s11(a,t,p,d):LG(a,0,0,0,1900,(.10,.14,.26),(.04,.05,.11));a.c.paint();cam(a,1.05+.12*p,540,900);headN(a,300,820,2.6,KIRA,.05,t,m=M('l24'),gx=.8,br=.7,ang=.8,turn=1.2);mic(a,850,1010,1.7,-.12);a.pop();vig(a,880,1000,.55)
    S(w('l24',0)-.2,s11)
    def s12(a,t,p,d):room(a,t,slam(t,2.6,3.1),540,830,f=9);kira(a,540,1690,1.,t,'l24',br=1.,ang=.6,mc=-.2,pr=.75);a.pop();wrap(a,t,vr=850,sn=0)
    S(w('l24',6)-.15,s12)
    def s13(a,t,p,d):q=ease((t-.3)/.6);room(a,t,2.0+.25*p,540,880,f=6);kira(a,540,1690,1.,t,'l25',br=-.2,ang=-.9*q,mc=.1+.2*q,gx=.1,op=.9);a.pop();wrap(a,t,vr=950,sn=0)
    S(w('l25',0)-.25,s13)
    def s14(a,t,p,d):
        room(a,t,1.75,560,920,f=5);kira(a,480,1690,1.,t,'l26',br=.3,ang=-1.1,mc=-.3,hr=.05,hx=14,ra=((190,-600),(240,-740)));mic(a,740,1010,.9,-.25);a.pop();m=M('l26')
        for i in range(4):u=(t*1.5+i/4)%1;c=a.c;c.new_path();c.arc(800,960,100+800*u,0,7);a.col(GR,.55*(1-u)*(.3+m));c.set_line_width(14);c.stroke()
        wrap(a,t,vr=1050,sn=0)
    S(w('l26',0)-.2,s14)
    def s15(a,t,p,d):q=ease((t-.2)/.5);scene(a,t,1.9+.15*p,540,900,.4+.3*p,mid=lambda a:ec(a,540,1700,1.02,t,'s3',mc=0,br=.2));a.pop();wrap(a,t,vr=950,sn=110,cold=.25)
    S(w('s3',0)-.3,s15)
    kf=z('s3')+.05
    def s16(a,t,p,d):
        u=ease(t/2.2);dx=1300*u*u;scene(a,t,1.05,540+100*u,980-60*u,.55,mid=lambda a:(planes(a,360+dx*.55,1040-520*max(0,u-.3)**1.4,.55,t,.6+.3*u,al=1-clamp((u-.55)/.4)+.001,r=-.20*max(0,u-.25)),people(a,t,1,al=1-clamp(t/1.1)+.001)))
        for i in range(26):
            r_=R(i);v=clamp((t-.1-r_.random()*.6)/1.1);light(a,r_.uniform(60,1020)+260*v,r_.uniform(820,1250)-180*v,60+190*v,(.82,.90,1),.40*math.sin(v*3.14))
        a.pop();wrap(a,t,sn=100)
    S(kf,s16)
    def s17(a,t,p,d):room(a,t,slam(t,2.0,2.35),540,870,f=6);kira(a,500,1690,1.,t,'l27',br=.8,ang=.1,mc=.1,ra=((190,-600),(220,-740)));mic(a,770,1060,.9,-.2);a.pop();wrap(a,t,vr=1000,sn=0)
    S(w('l27',0)-.25,s17)
    def s18(a,t,p,d):scene(a,t,1.0,540,960,.6,mid=lambda a:planef(a,540+14*math.sin(t*3),660+90*p,.16+.10*p,t,0,lit_=1.3));a.pop();wrap(a,t,sn=100)
    S(w('l27',2)-.1,s18)
    def s19(a,t,p,d):
        T_=1.7;u=clamp(t/T_);v=max(0,t-T_);k=.24+.42*u**1.6+.16*v;y=760+470*u**1.3+90*v;sh=14*math.exp(-v*4)*math.sin(t*60) if v>0 else 0
        scene(a,t,1.04,540,960+sh,.45,mid=lambda a:(shad(a,540,y+10,420*k*1.4,60*k,.5*u),planef(a,540,y,k,t,0,lit_=1.1-.72*u)))
        if v>0:
            for i in range(30):r_=R(i);q=(v*1.6+r_.random())%1;s=r_.choice((-1,1));light(a,540+s*(90+r_.uniform(0,480)*q),y-20-170*q*r_.random(),50+190*q,(.93,.96,1),.65*(1-q)*math.exp(-v*.6))
        a.pop();wrap(a,t,sn=110)
    S(w('n5',0)-.15,s19)
    def s20(a,t,p,d):scene(a,t,1.05+.14*p,540,1040,.3,mid=lambda a:(planes(a,560,1010,.5,t,0,door=1.),people(a,t,0,br=1)));a.pop();wrap(a,t);T0()<w('l28',2)+1. and text(a,'64',540,520,240,(1,1,1),'PRubik',.5,False,26,(.05,.08,.2),clamp(t/.2))
    S(w('l28',0)-.3,s20)
    def s21(a,t,p,d):scene(a,t,2.1+.15*p,560,880,.2,mid=lambda a:(lm(a,520,1700,1.02,Sp(CAP),t,WM,(.05,.06,.2),1,mc=.9,br=.4,gx=.2,wet=1)));breath(a,560,870,1.1,t,4);a.pop();wrap(a,t,vr=1000,sn=100)
    S(w('l28',4)-.15,s21)
    def s22(a,t,p,d):
        on=T0()>w('l29',5)-.1;room(a,t,1.12+.1*p,540,960,li=0,f=2,dark=.45);kira(a,420,1670,.84,t,gx=.6 if on else 0,gy=.3,op=.95 if on else .3,br=.7*on,mc=-.2,lc=(.6,.75,1));P_(a,[(660,1060),(1010,1060),(1020,1270),(650,1270)],(.19,.22,.33),False,9,(.03,.04,.09));RR(a,690,1090,290,90,10,(.02,.03,.06));on and wave(a,835,1135,260,50,t,.35,WM,6);O(a,960,1226,13,(1,.7,.3) if on else (.25,.1,.1));a.pop();on and a.glow(850,1160,420,WM,.6);wrap(a,t,vr=1100,va=.7,sn=0);text(a,'04:00',540,360,130,(1,.72,.4),'PMono',.5,False,20,(.04,.05,.13))
    S(w('l29',0)-.3,s22)
    S(w('z2',0)-.3,lambda a,t,p,d:(radiob(a,t,M('z2'),WM,1.05+.15*p),vig(a,800,950,.65)))
    def s24(a,t,p,d):room(a,t,2.4+.3*p,540,850,li=0,f=9,dark=.35);kira(a,540,1690,1.,t,'l30',br=.9,ang=1.2,mc=-.5,tear=.6+.4*p,lc=WM,side=1,gy=.2);a.pop();wrap(a,t,vr=900,sn=0);light(a,850,1500,700,WM,.25)
    S(w('l30',0)-.3,s24)
    S(z('l30')+.35,lambda a,t,p,d:(radiob(a,t,.03,WM,1.35+.15*p),vig(a,780,850,.75)))
    def s26(a,t,p,d):
        LG(a,0,0,0,1900,(.30,.20,.16),(.08,.06,.12));a.c.paint();light(a,540,700,1100,(1,.75,.42),.55);fog(a,t,300,.35,(1,.82,.6),30,1.4);cam(a,1.9+.15*p,540,850);lm(a,540,1690,1.,DAD,t,(1,.82,.5),(.1,.05,.15),1,.5,m=M('z3'),br=.7,ang=.6,mc=.8,wet=1,gx=.0,hr=.04);a.pop();fog(a,t*1.5,1000,.6,(1,.80,.55),40,1.2);wave(a,540,1650,800,120,t,M('z3'),WM,7);vig(a,850,950,.55);dust(a,t,80)
    S(w('z3',0)-.35,s26)
    def s27(a,t,p,d):room(a,t,2.9+.15*p,540,835,li=0,f=9,dark=.3);kira(a,540,1690,1.,t,br=1.1,ang=.8,mc=.1+.5*p,tear=1,lc=WM,side=1,pr=1.15,m=.10 if t<.6 else M('l31'));a.pop();wrap(a,t,vr=850,sn=0);light(a,850,1500,800,WM,.35)
    S(w('l31',0)-.3,s27)
    ks=w('l32',2)-.1
    def s28(a,t,p,d):
        q=ease((t-.35)/.22);LG(a,0,0,0,1900,(.13,.15,.25),(.04,.05,.10));a.c.paint();cam(a,1.05+.1*p,540,940);ink=(.03,.04,.09);P_(a,[(230,420),(850,420),(870,1290),(210,1290)],(.25,.28,.40),False,13,ink);RR(a,330,480,420,120,8,(.94,.89,.76));text(a,'ОГНИ ПОЛОСЫ',540,560,50,(.25,.2,.28),'PRubik',.5,False);RR(a,470,680,140,470,26,ink);Y=1060-300*q;L_(a,[(540,915),(540,Y)],46,(.70,.74,.84));RR(a,430,Y-52,220,104,30,(.86,.24,.17));L_(a,[(1250,1750),(960,1400),(720,Y+70)],170,INKB);L_(a,[(1250,1750),(960,1400),(720,Y+70)],154,KIRA.coat);P_(a,[(420,Y-20),(540,Y-70),(690,Y-40),(740,Y+70),(640,Y+100),(440,Y+70)],KIRA.skin,True,9);[TP(a,[(470+i*58,Y-44+i*4),(462+i*60,Y+60)],5,5,tone(KIRA.skin,.66)) for i in range(4)];O(a,790,470,20,(.3,1,.6) if q>.9 else (.9,.25,.2));a.pop();q>.9 and a.glow(790,440,300,GR,.9);vig(a,900,950,.6)
    S(w('l32',0)-.3,s28)
    kl=z('l32')+.05
    def s29(a,t,p,d):
        q=clamp(t/1.3);u=ease((t-1.5)/2.6);scene(a,t,1.06-.05*p,540,960,.7,li=max(.001,q),mid=lambda a:u>0 and planef(a,540,650+150*u,.13+.17*u,t,0,'211',lit_=1.5*u,al=clamp(u*2)+.001));a.pop();wrap(a,t,sn=90);u>.2 and light(a,540,640,900*u,WM,.35*u)
    S(kl,s29)
    S(kl+3.6,lambda a,t,p,d:title(a,t,'Конец','Вы бы включили?'))
    return C
def shakes42(w,z):return [(w('n5',0)-.15+1.7,22),(w('n4',2),10),(w('l26',2),12),(w('l24',6)-.1,10),(w('l32',0)+.25,12)]
def snd(b,d,w,z,D):
    td=w('n5',0)-.15+1.7;kl=z('l32')+.05;kf=z('s3')+.05
    c=[(0,'siren',.5,dict(d=b[3])),(0,'jet',.8,dict(d=b[3]+.3)),(0,'boom',1.3),(b[1],'tick',1.4,dict(d=d(1),p=.25)),(b[3],'wind',1.,dict(d=d(3)+d(4)+d(5))),(b[3],'boom',1.2),(b[5],'riser',.5,dict(d=d(5))),(b[6],'radio',.8),(b[7],'servo',.25,dict(d=d(7),a=90,b=110)),(b[8],'phrase',.9,dict(ns=(440,523.3,587.3,523.3))),(b[9]+.9,'hit',1.),(b[10],'whoosh',1.,dict(d=2.5,lo=120,hi=800)),(b[10]+2.,'boom',1.2),(b[11],'radio',1.2),(b[12],'thud',2.),(b[12],'boom',1.4),(b[13],'riser',.8,dict(d=d(13)+.2)),(b[14],'radio',1.6),(b[14],'hit',1.4),(b[15],'boom',1.2),(kf,'jet',1.3,dict(d=2.4,up=1)),(kf+.2,'whoosh',1.4,dict(d=1.6,lo=200,hi=2500)),(b[17],'radio',1.4),(b[18],'jet',1.,dict(d=td-b[18]+.6)),(b[18],'riser',1.,dict(d=td-b[18])),(td,'thud',3.4),(td,'crash',.9),(td,'boom',1.8),(td+.1,'jet',1.3,dict(d=1.9)),(b[20],'steps',1.3,dict(d=d(20),p=.3)),(b[22],'wind',.7,dict(d=d(22)+d(23))),(w('l29',5)-.1,'static',1.,dict(d=.4)),(w('l29',5)-.1,'radio',2.),(b[23],'radio',1.4),(b[25],'static',.4,dict(d=d(25))),(b[25],'heart',1.5,dict(d=d(25),bpm=60)),(w('l32',0)+.05,'servo',.5,dict(d=.25,a=80,b=130)),(w('l32',0)+.27,'thud',2.8),(w('l32',0)+.27,'clang',.6,dict(f=170))]+[(kl+i*.1,'ding',.35,dict(f=700+i*60,d=.6)) for i in range(13)]+[(kl+1.4,'jet',.8,dict(d=2.6)),(kl+3.6,'boom',1.4)]
    s=[(0,b[3],55,1.),(b[3],b[6],41.2,.5),(b[9]+.9,b[12],41.2,.45),(b[12],b[15],46.25,.85),(b[15],kf,38.9,.5),(kf,b[17],49,.9),(b[17],td,55,1.),(b[22],b[24],38.9,.25)];return c,s,((b[6],b[9],.7),(td+.6,b[22],1.2),(b[24],b[25],.5),(b[26],D-.3,1.35)),()
