from sets import *
def vig(a,y=700,r=1150,al=.62):spot(a,540,y,r,al)
def night(a,al=.55):mul(a,(.50,.55,.95),al)
def warm(a,al=.35):mul(a,(1,.78,.52),al)
def T0():return TM['T']
def fy(k,h):return 1640-h*k
def run_arms(t,s=1,w=11):
    q=math.sin(t*w);return ((-300+40*q,420-60*q),(-170+90*q,520-210*q)),((300+40*q,420+60*q),(170+90*q,520+210*q))
def stamp(a,s,x,y,k,t,col=(.80,.16,.18),sub=None):
    q=back(t/.22) if t>0 else 0
    if t<=0:return
    a.push(x,y,k*(2.2-1.2*min(1,q)) if t<.22 else k,-.05);a.c.select_font_face('PRubik',0,0);a.c.set_font_size(118);w=a.c.text_extents(s)[4]/2+50
    rect(a,-w,-104,2*w,190,None,0);a.sh([(-w,-104),(w,-104),(w,86),(-w,86)],None,12,False,stroke=col);a.sh([(-w+18,-86),(w-18,-86),(w-18,68),(-w+18,68)],None,5,False,stroke=col);text(a,s,0,34,118,col,'PRubik',.5,False);a.pop()
    if sub and t>.7:text(a,sub,x,y+190,46,(.95,.93,.9),'PHand',.5,False,alpha=clamp((t-.7)/.3))
def date(a,s,t,d=2.6):
    al=clamp(t/.2)*clamp((d-t)/.3)
    if al>0:text(a,s,540,250,46,(1,.97,.9),'PRubik',.5,False,18,(.07,.05,.13),al)
def bell(a,x,y,k,press=0,num='12'):
    a.push(x,y,k);rect(a,-110,-170,220,340,(.86,.80,.70),13);text(a,num,0,-88,64,(.55,.12,.12),'PRubik',.5,False);a.el(0,50,66,66,(.62,.55,.48),11);a.el(0,50+press*6,48-press*4,48-press*4,(.88,.24,.18),9);a.pop()
def ufinger(a,x,y,k,r=0,skin=(.80,.79,.74)):
    a.push(x,y,k,r);limb(a,[(0,60),(40,420),(120,1100)],150,COAT,12);stroke(a,[(18,250),(34,350)],188,OUT,0);stroke(a,[(20,264),(32,336)],164,shd(COAT,.8),0);a.sh([(-74,90),(-60,240),(90,240),(92,110),(60,60),(-50,60)],skin,12,True);limb(a,[(-14,96),(-14,-96)],46,skin,10,bend=False);a.sh([(-28,-104),(0,-104),(-2,-66),(-26,-66)],shd(skin,1.1),6,True);[a.ln([(10+i*28,70),(12+i*28,130)],8) for i in range(3)];a.pop()
def spk(l,g=1.):return M(l)*g
def cuts3(n,w,z):
    C=[];S=lambda t,f:C.append((t,f))
    def s0(a,t,p,d):
        cam(a,1.12+.10*p,540,900);B(a,'plate');gauge(a,540,900,1.32,4.75+.5*p,1,t);a.pop();mul(a,(1,.62,.45),.35+.2*math.sin(t*12));vig(a,900);a.glow(540,900,700,(1,.25,.12),.25+.15*math.sin(t*12));date(a,'14 декабря, 00:05',t,3)
    S(0,s0)
    def s1(a,t,p,d):
        q=eout(t/.45);cam(a,1.12,520,1010);B(a,'boiler');swbox(a,910,800,.9);gauge(a,150,720,.3,5.1,1,t);fire(a,250,1075,1,t)
        rim(a,lambda:leha(a,330,926,.6,t=t,gx=.8,br=.5,sw=1,m=.0,hr=.04),(1,.7,.4));la,ra=run_arms(t,w=16)
        rim(a,lambda:gena(a,1180-q*420,980+abs(math.sin(t*9))*-14*(1-q),.66,t=t,la=((-330,330),(-240,150)),ra=((330,330),(240,160)),lh='open',rh='open',gx=-.7,br=1,m=spk('c1'),sw=1,pr=.8),(1,.7,.4));a.pop();warm(a);vig(a);date(a,'14 декабря, 00:05',9)
    S(w('c1',0)+.15,s1)
    def s2(a,t,p,d):
        cam(a,1.55+.08*p,560,720);B(a,'boiler');swbox(a,910,800,.9);rim(a,lambda:officer(a,560,740,.66,t=t,m=spk('b1')),(1,.65,.4));a.pop();night(a,.5);vig(a,760);a.glow(560,1500,900,(1,.4,.15),.18)
    S(w('b1',0)-.1,s2)
    def s3(a,t,p,d):
        cam(a,1.75+.05*p,480,900);B(a,'boiler');fire(a,250,1075,1,t);rim(a,lambda:leha(a,480,920,.66,t=t,gx=.6,gy=-.4,ang=1,br=-.2,m=spk('a1'),sw=1,ra=((330,430),(330,230)),rh='open'),(1,.7,.4));a.pop();warm(a);vig(a,900)
    S(w('a1',0)-.08,s3)
    def s4(a,t,p,d):
        cam(a,1.5+.35*ease(p),540,1240);B(a,'wall');proto(a,540,960,.95,-.02,s1=1);thumbs(a,skin=(.80,.79,.74));a.pop();night(a,.35);vig(a,960,1000)
    S(w('b2',0)-.1,s4)
    def s5(a,t,p,d):
        cam(a,1.3+.04*p,560,960);B(a,'boiler');swbox(a,910,800,.9);sh=clamp((T0()-w('c2',1))/.25)
        rim(a,lambda:leha(a,300,926,.62,t=t,gx=.8,ang=1.2,br=-.5,m=spk('a3'),la=((-300,440),(-160,560)),ra=((330,420),(470,330)),rh='open',hr=.05),(1,.7,.4))
        rim(a,lambda:gena(a,790,980-18*sh,.68,t=t,la=((-330,400-60*sh),(-400,560-270*sh)),ra=((330,400-60*sh),(400,560-270*sh)),lh='open',rh='open',gx=-.6,br=1*sh,m=spk('c2'),sw=1,hr=-.05*sh),(1,.7,.4));a.pop();warm(a);vig(a)
    S(w('a3',0)-.08,s5)
    def s6(a,t,p,d):
        cam(a,2.0+2.3*ease(t/1.6),540-60*ease(t/1.6),1320+290*ease(t/1.6));B(a,'wall');proto(a,540,960,.95,-.02,s1=1);a.pop();night(a,.25);vig(a,960,1000)
    S(w('a2',0)-.1,s6)
    def s7(a,t,p,d):
        cam(a,2.15+.12*p,560,640);B(a,'boiler');rim(a,lambda:officer(a,560,740,.66,t=t,m=spk('b3'),mc=-.5*ease(p*2)),(1,.65,.4));a.pop();night(a,.55);vig(a,800,900);a.glow(560,1700,900,(1,.4,.15),.15)
    S(w('b3',0)-.1,s7)
    def s8(a,t,p,d):
        cam(a,1.06+.12*p,540,1000);B(a,'street');up=ease((T0()-w('b4',2))/.5)
        for i in(4,3,2,1,0):
            z_=1/(1+i*.62);z1=1/(1+(i+1)*.62);u=z_+(z1-z_)*.75;k=.40*u*1.15
            for s in(-1,1):X=540+s*(70+660*u)-s*95*u;Y=930+520*u;officer(a,X,Y-1480*k+20*u,k,t=t+i,clip_=False,la=((-380,520),(-150,700)) if s>0 else ((-400,460-160*up),(-430,760-620*up)),ra=((400,460-160*up),(430,760-620*up)) if s>0 else ((380,520),(150,700)),lh='fist' if s>0 else 'point',rh='point' if s>0 else 'fist',glow=.6)
        a.pop();snow(a,t);vig(a,900,1200,.5)
    S(w('b4',0)-.15,s8)
    T8=z('b4')+.05
    for i,(num,cx) in enumerate((('49',.0),('12',.5),('36',1.))):
        def s9(a,t,p,d,num=num,cx=cx,i=i):
            pr=clamp((t-.12)/.08);cam(a,1.25+.1*p,540,960,(-.06,.05,-.03)[i]);B(a,'wall');bell(a,540,800,2.4,pr,num);ufinger(a,560-(1-eout(t/.14))*-60,1090+(1-eout(t/.14))*330,1.35);a.pop();night(a,.4);vig(a,860,1000)
            if pr>.5:waves(a,540,920,t,1.4)
        S(T8+i*.5,s9)
    def s10(a,t,p,d):
        cam(a,1.35,560,960);B(a,'boiler');swbox(a,910,800,.9);gauge(a,150,720,.3,5.5,1,t);pt=clamp((T0()-w('a4',1))/.15)
        rim(a,lambda:gena(a,800,985,.66,t=t,gx=-.5,br=.8,pr=.8,la=((-300,430),(-150,560)),hr=.03),(1,.7,.4));rim(a,lambda:leha(a,360,926,.62,t=t,gx=.9,ang=1.1,m=spk('a4'),sw=1,ra=((330,330),(520,300-40*pt)),rh='point' if pt else 'open',hx=20*pt,hr=.06*pt),(1,.7,.4));a.pop();warm(a,.4);vig(a);a.glow(150,800,500,(1,.2,.1),.22+.2*math.sin(t*14))
    S(w('a4',0)-.1,s10)
    def s11(a,t,p,d):
        cam(a,1.75+.1*p,560,1000);B(a,'boiler');q=math.sin(t*10)*14
        def hold(a):limb(a,[(-60+q,430),(-110,300),(20,250),(120,310),(60-q,430)],15,(1,.52,.12),7,bend=False)
        rim(a,lambda:gena(a,560,985,.70,t=t,la=((-330,470),(-100+q,440)),ra=((330,470),(100-q,440)),hold=hold,ang=-.6,br=.7,m=spk('c3'),mc=-1.4,gx=.1,gy=.1),(1,.7,.4));a.pop();warm(a,.35);vig(a,900)
    S(w('c3',0)-.08,s11)
    def s12(a,t,p,d):
        q=clamp(t/.8);sp=t>.42;cam(a,1.25+.08*p,540,900);B(a,'boiler');swbox(a,540,860,1.9,bug=q,t=t);
        if t<.95:e=math.sin(t*20)*10;arm(a,(1080,1700),(1010,1250),(690+e,760+(1-q)*200),150,ROBE,GSK,hand='fist',flip=-1,hk=1.5)
        a.pop();warm(a,.3);vig(a,860,1050)
        if sp and t<1.05:sparks(a,650-(t>.8)*210,690,t,14,1.2)
    S(z('c3')+.05,s12)
    def s13(a,t,p,d):
        cam(a,1.15,540,960);B(a,'plate');v=5.5-3.6*ease((t-.2)/1.5);gauge(a,540,700,1.05,v,.6*(1-p),t);rim(a,lambda:gena(a,540,1430-40*abs(math.sin(t*8)),.78,t=t,la=((-350,200),(-330,-80)),ra=((350,200),(330,-80)),lh='open',rh='open',m=spk('c4'),br=1,op=.0 if (t%1.4)>1.2 else 1),(1,.8,.5));a.pop();warm(a,.25);vig(a,900)
    S(w('c4',0)-.1,s13)
    def s14(a,t,p,d):
        cam(a,1.1,540,960,-.02);a.push(-t*300,t*222);
        for q in range(3):blit(a,bg('steps'),-OX+q*1240,-OY-q*920+0,1)
        a.pop();la,ra=run_arms(t,w=15);u=math.sin(t*15)
        rim(a,lambda:leha(a,500,820-abs(u)*22,.62,.10,la=la,ra=ra,t=t,gx=.9,sw=1,m=.45,br=.4,feet=((-150+150*u,1120-90*max(0,u)),(150-150*u,1120-90*max(0,-u))),knee=70));a.pop();vig(a)
    S(z('c4')+.1,s14)
    def corr(a,x,z_,t,who,al=1.,off=None,dy=0):
        cam(a,z_,x,1000);blit(a,bg('corr'),-OX,-OY)
        for i,(kd,kw) in enumerate(who):neigh(a,165+i*580,1035,.58,kind=kd,t=t,**kw)
        for i in range(4):
            if al>0:o=off(i) if off else {};officer(a,430+i*580,735,.61,t=t+i,al=al,gx=0,**o) if False else officer(a,430+i*580,735,.61,t=t+i,al=al,**{q:v for q,v in o.items() if q!='gx'})
    PN=dict(ra=((300,420),(260,350)),rh='pen')
    def s15(a,t,p,d):
        corr(a,300+1450*ease(t/ max(d,.1)),1.12,t,(('zina',dict(gx=.6,op=.8)),('guy',dict(gx=.6,op=.5)),('aunt',dict(gx=.6,op=.7)),('old',dict(gx=.6,op=.6))),off=lambda i:dict(m=spk('b5')));a.pop();vig(a,900,1200,.5)
    S(w('b5',0)-.15,s15)
    def s16(a,t,p,d):
        cam(a,1.75,330,1010);blit(a,bg('corr'),-OX,-OY);officer(a,560,735,.61,t=t);rim(a,lambda:neigh(a,230,1035,.62,kind='zina',t=t,gx=.5,op=.75,m=spk('d1'),mc=-.8,ra=((320,400),(270+20*math.sin(t*5),260)),rh='pen'));a.pop();vig(a,900,1100,.5)
    S(w('d1',0)-.1,s16)
    def s17(a,t,p,d):
        q=eout(t/.35);cam(a,1.35,560,960);B(a,'stair');rim(a,lambda:leha(a,120+q*420,926,.68,t=t,la=((-330,300),(-420,60)),ra=((330,300),(420,60)),lh='open',rh='open',m=spk('a5'),br=.9,sw=1,pr=.8,hr=.04*math.sin(t*14)));a.pop();vig(a,850,1100,.5)
    S(w('a5',0)-.3,s17)
    def s18(a,t,p,d):
        cam(a,2.1+.1*p,250,960);blit(a,bg('corr'),-OX,-OY);officer(a,560,735,.61,t=t);rim(a,lambda:neigh(a,230,1035,.62,kind='zina',t=t,gx=.9,ang=1.4,br=-.6,m=spk('d2'),mc=1,hr=.05*math.sin(t*9),ra=((320,400),(270,260)),rh='pen'));a.pop();vig(a,900,1000,.5)
    S(w('d2',0)-.08,s18)
    def s19(a,t,p,d):
        cam(a,2.3+.25*p,560,1330);B(a,'wall');proto(a,540,960,.95,s1=1,addr='ул. Заводская, 12, весь дом');q=ease(p);a.push(560-60*q,1448-70*(1-q)-14,1.,0);limb(a,[(150,-210),(6,-10)],20,(.20,.30,.62),7,bend=False);arm(a,(640,60),(420,-160),(190,-140),120,(.48,.36,.60),(.92,.74,.62),hand='fist',flip=1,hk=1.4);a.pop();a.pop();vig(a,960,1000,.6)
    S(z('d2')+.12,s19)
    def s20(a,t,p,d):
        cam(a,2.0+.3*ease(p),540,860);B(a,'stair');q=clamp((t-.25)/.15);rim(a,lambda:leha(a,540,926,.68,t=t,gx=.9*(1 if t<.3 else -.9),gy=.1,br=.2+.7*q,ang=.4,mc=.5-1.6*q,sw=1));a.pop();vig(a,850,1000,.55)
    S(z('d2')+1.0,s20)
    def s21(a,t,p,d):
        ln=T0()>w('a6',2)-.05;cam(a,1.25+.15*p,600,900);B(a,'wall');intercom(a,860,800,1.35,1);rim(a,lambda:leha(a,370,950,.86,t=t,gx=.8,ang=.8,m=spk('a6',1.15),hr=.05+.02*math.sin(t*12),hx=30,ra=((330,420),(420,150)),rh='point',sw=1));waves(a,640,900,t,.6,dirs=(1,));a.pop();vig(a,850,1100,.5)
    S(w('a6',0)-.12,s21)
    def s22(a,t,p,d):
        corr(a,350+1300*p,1.2,t,tuple((k_,dict(gx=.1,gy=-.9,br=.5,op=1,ra=((300,420),(260,350)),rh='pen')) for k_ in('zina','guy','aunt','old')));
        for i in range(4):intercom(a,-60+i*580+400,300,.34,1);waves(a,340+i*580,300,t,.5)
        a.pop();vig(a,900,1200,.5)
    S(w('a6',5)-.05,s22)
    def s23(a,t,p,d):
        q=back(t/.2);cam(a,2.2+.35*q,240,950);blit(a,bg('corr'),-OX,-OY);rim(a,lambda:neigh(a,230,1035,.62,kind='zina',t=t,br=1.2,pr=.6,m=spk('d3',1.3),hr=.03*math.sin(t*30)));a.pop();vig(a,900,1000,.5)
    S(w('d3',0)-.06,s23)
    def readers(q,pale=0,**k):return tuple((k_,dict(gx=0,gy=.9,op=.75,la=((-280,440),(-150,420)),ra=((280,440),(150,420)),hold=lambda a:clipb(a,0,430,.95,0),hr=.0,pale=pale,**k)) for k_ in('zina','guy','aunt','old'))
    def s24(a,t,p,d):
        q=clamp((t-.1)/.18);cam(a,1.6,380,1000);blit(a,bg('corr'),-OX,-OY);officer(a,520+30*q,735,.61,.02*q,t=t,clip_=q<.5,la=((-380,500),(-330-60*q,430)),lh='open',mc=.4,op=1)
        rim(a,lambda:neigh(a,215,1035,.62,kind='zina',t=t,gx=.4,gy=.6*q,ang=1,m=spk('d4'),ra=((300,430),(170 if q>.5 else 330,420)),la=((-280,440),(-150,420)),hold=(lambda a:clipb(a,0,440,1.,.03)) if q>.5 else None));a.pop();vig(a,900,1100,.5)
    S(w('d4',0)-.06,s24)
    def s25(a,t,p,d):corr(a,300+1500*ease(p),1.18,t,readers(0),off=lambda i:dict(clip_=False));a.pop();vig(a,900,1200,.55)
    S(z('d4')+.08,s25)
    def s26(a,t,p,d):
        q=clamp(t/.6);cam(a,2.0+.3*p,230,980);blit(a,bg('corr'),-OX,-OY);rim(a,lambda:neigh(a,230,1035,.62,kind='zina',t=t,gy=.3-.3*clamp((T0()-w('d5',2)+.2)/.2),br=1,pr=.55,m=spk('d5',.8),pale=q,la=((-280,440),(-150,470)),ra=((280,440),(150,470)),hold=lambda a:(clipb(a,0,480,1.05,0,False),text(a,'кв. 49',0,430,54,(.16,.24,.62),'PHand',.5,False),text(a,'06:00',0,520,66,(.74,.13,.13),'PHand',.5,False))));a.pop();mul(a,(.62,.68,.95),.5*q);vig(a,900,900,.7)
    S(w('d5',0)-.3,s26)
    def s27(a,t,p,d):
        q=clamp((t-.75)/1.1);corr(a,850,.92,t,tuple((k_,dict(gx=.6,ang=1,br=-.4,la=((-300,400),(-120,470)),ra=((300,400),(120,470)))) for k_ in('zina','guy','aunt','old')),al=max(0,1-q),off=lambda i:dict(m=spk('b6'),hr=.12*ease(t*2),hy=30*ease(t*2),clip_=False))
        r=R(5)
        for i in range(4):
            for j in range(16):
                u=(q*1.6-r.random()*.5);x=430+i*580+r.uniform(-140,140);y=r.uniform(600,1400)
                if 0<u<1:a.el(x+40*math.sin(u*5+j),y-u*420,13*(1-u)+2,9*(1-u)+2,(.35,.38,.52),0,a=.8*(1-u))
        a.pop();vig(a,900,1200,.5)
    S(w('b6',0)-.1,s27)
    def s28(a,t,p,d):
        cam(a,1.12+.03*p,560,1000);B(a,'stair');rim(a,lambda:leha(a,330,926,.62,t=t,op=0 if t<1.0 else .7,mc=-1.3,br=.3,gx=.4,la=((-290,470),(-120,560)),ra=((290,470),(120,560))));q=eout(t/.4);rim(a,lambda:gena(a,1150-370*q,975-30*abs(math.sin(t*7)),.68,t=t,soot=1,la=((-350,220),(-330,-60)),ra=((350,220),(330,-60)),lh='open',rh='open',m=spk('c5'),mc=-1.4,gx=-.4,br=.8));a.pop();vig(a,850,1200,.45)
    S(w('c5',0)-.2,s28)
    def s29(a,t,p,d):
        off=(t<.12 or .2<t<.3);cam(a,1.35+.12*p,560,840);B(a,'stair')
        if t>.3:officer(a,560,722,.66,t=t,m=spk('b7'))
        rim(a,lambda:leha(a,180,1010,.62,t=t,gx=.9,gy=-.5,br=.8,pr=.7));rim(a,lambda:gena(a,940,1060,.66,t=t,soot=1,gx=-.9,gy=-.4,br=.8,pr=.7,m=.2));a.pop();night(a,.75);vig(a,760,900,.75)
        if off:a.col((.02,.01,.04),.9);a.c.paint()
    S(z('c5')+.55,s29)
    def s30(a,t,p,d):
        cam(a,2.0+.15*p,540,880);B(a,'stair');rim(a,lambda:leha(a,540,926,.68,t=t,br=.8,pr=.7,gy=-.3,m=spk('a7',1.2),sw=1),(.6,.7,1));a.pop();night(a,.6);vig(a,850,900,.7)
    S(w('a7',0)-.06,s30)
    def bdoor(a,t,p,dark=.7):
        cam(a,1.2+.35*p,540,960);B(a,'wall');door(a,330,330,420,1170,'47',False);a.sh([(330,330),(470,360),(470,1500),(330,1500)],(1,.80,.42),8,False);a.sh([(470,360),(750,330),(750,1500),(470,1500)],(.46,.25,.15),9,False);rect(a,480,214,120,76,(.93,.88,.74),8);text(a,'47',540,272,58,(.55,.12,.12),'PRubik',.5,False);a.pop();night(a,dark);vig(a,900,1000,.7);a.glow(430,900,620,(1,.75,.35),.45+.08*math.sin(t*9))
    S(w('b8',0)-.1,lambda a,t,p,d:bdoor(a,t,p))
    def s32(a,t,p,d):
        cam(a,1.85+.1*p,520,900);B(a,'stair');rim(a,lambda:leha(a,520,926,.68,t=t,gx=-.6,br=.6,pr=.7,m=spk('a8'),la=((-330,400),(-190,300)),lh='open',sw=1),(.6,.7,1));a.pop();night(a,.6);vig(a,850,950,.65)
    S(w('a8',0)-.08,s32)
    def s33(a,t,p,d):
        q=ease((t-.1)/1.3);cam(a,1.15+1.25*q,540,960+360*q);B(a,'wall');proto(a,540,960,.95,.015,s1=1,kidsig=1);thumbs(a,skin=(.80,.79,.74));a.pop();night(a,.35);vig(a,960,1000,.7)
    S(w('b9',0)-.35,s33)
    def s34(a,t,p,d):
        q=ease(p);cam(a,2.0+.6*q,540,860);B(a,'stair');rim(a,lambda:leha(a,540,926,.68,t=t,br=1,pr=.55,m=spk('a9',.7),mc=.9),(.6,.7,1));a.pop();night(a,.7);vig(a,850,820,.85)
    S(w('a9',0)-.35,s34)
    def s35(a,t,p,d):
        cam(a,2.1+.15*p,560,660);B(a,'stair');rim(a,lambda:officer(a,560,722,.66,t=t,m=spk('b10')),(.6,.7,1));a.pop();night(a,.7);vig(a,800,900,.75)
    S(w('b10',0)-.12,s35)
    E_=z('b11')
    def s36(a,t,p,d):
        q=clamp((t-.5)/(d-.6));cam(a,1.12+.18*p,540,900+60*p);B(a,'desk');proto(a,540,960,.95,-.01,s1=1,kidsig=1,blank=True,fillp=q if q>0 else .001,items=('Жильцы.','Все.'),when='14 декабря, 01:00',cause=('Ещё пишется…',));a.pop();vig(a,960,1000,.6);a.glow(540,700,700,(.5,.6,1),.12)
    S(w('b11',0)-.12,s36)
    S(E_+.75,lambda a,t,p,d:(fill(a,(.03,.025,.06)),stamp(a,'ПОДПИСЬ ЕСТЬ',540,860,.95,t-.08,sub='До 01:00 осталось 29 минут')))
    return C
def shakes3(w,z):return [(w('c1',0)+.1,14),(z('c3')+.5,20),(w('d3',0),16),(w('a7',0),12),(z('b11')+.85,22)]
