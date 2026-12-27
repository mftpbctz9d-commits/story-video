from sh5 import *
def bg_kitch():
    s,a=new();grad(a,(.62,.52,.38),(.52,.42,.32),-100,1300)
    for i in range(9):
        for j in range(9):rect(a,-160+i*156,760+j*92,150,86,mix((.50,.66,.62),(.40,.56,.54),((i*7+j*3)%5)/5),4)
    window(a,560,240,330,470);a.sh([(500,190),(640,190),(600,520),(520,790)],(.80,.36,.28),9,True);a.sh([(960,190),(840,190),(860,520),(950,790)],(.80,.36,.28),9,True);a.ln([(470,190),(990,190)],16,(.45,.28,.17))
    rect(a,60,240,330,360,(.72,.50,.30),11);rect(a,80,262,136,316,(.80,.58,.36),8);rect(a,234,262,136,316,(.80,.58,.36),8);a.el(204,430,9,9,(.95,.8,.4),4);a.el(246,430,9,9,(.95,.8,.4),4)
    rect(a,-200,1420,1500,40,(.62,.40,.24),10);rect(a,-200,1460,1500,700,(.46,.29,.18),0);return s
def bg_dawn():
    s,a=new();grad(a,(.30,.32,.62),(1,.72,.46),-100,1000);blit(a,bg('street'),-OX,-OY);a.c.set_operator(cairo.OPERATOR_SCREEN);g=cairo.RadialGradient(540,900,20,540,900,1200);g.add_color_stop_rgba(0,1,.72,.38,.95);g.add_color_stop_rgba(.5,.95,.5,.35,.5);g.add_color_stop_rgba(1,.4,.25,.35,.18);a.c.set_source(g);a.c.paint();a.c.set_operator(cairo.OPERATOR_OVER);return s
import sets;sets.bg_kitch=bg_kitch;sets.bg_dawn=bg_dawn
def mug(a,x,y,k):a.push(x,y,k);a.sh([(-60,-70),(60,-70),(52,70),(-52,70)],(.95,.93,.88),10,False);a.el(0,-70,60,16,(.55,.28,.14),8);a.ln([(60,-34),(78,-30)],15,(.95,.93,.88));a.ln([(56,34),(74,30)],15,(.95,.93,.88));a.pop()
def phone(a,x,y,k,fn,r=0):
    a.push(x,y,k,r);c=a.c;a.sh([(-300,-560),(-270,-600),(270,-600),(300,-560),(300,560),(270,600),(-270,600),(-300,560)],(.08,.08,.11),12,False);c.save();c.rectangle(-268,-540,536,1080);c.clip();a.col((.95,.95,.97));c.paint();fn(a);c.restore();a.el(0,-568,9,9,(.3,.3,.35),0);a.pop()
def badge(a,x,y,k,t):
    q=back(t/.2);a.push(x,y,k*(2-q),-.08);rect(a,-170,-62,340,124,(.96,.92,.82),10);a.sh([(-156,-48),(156,-48),(156,48),(-156,48)],None,5,False,stroke=(.76,.16,.16));text(a,'ВРИО',0,34,100,(.76,.16,.16),'PRubik',.5,False);a.pop()
def cuts6(n,w,z):
    C=[];S=lambda t,f:C.append((t,f))
    def s0(a,t,p,d):
        st(a,1.25+.35*ease(p),540,980-40*p,f=4);rows(a,t,1);genac(a,540,985,.72,t,m=spk('f61',1.2),mc=-1,br=-1,ang=1.2,soot=1,la=((-360,420),(-150,440)),ra=((360,420),(150,440)));night(a,.45);mul(a,(1,.72,.72),.4);vig(a,900,1000,.7);dust(a,t,col=(1,.5,.4));date(a,'14 декабря, 01:04',t,2.6)
    S(0,s0)
    def s1(a,t,p,d):
        sh=10*math.sin(t*16);st(a,1.7,560,960,f=5);genac(a,770+sh,985,.70,t,mc=-.6,br=-.6,ang=.8,soot=1,gy=0);lyo(a,330,935,.66,t,gx=.9,br=.7,mc=-.8,m=spk('a61'),ra=((330,400),(500+sh,300)),la=((-280,440),(300,560)),sw=1,hr=.05);fin(a,t,.35)
    S(w('a61',0)-.2,s1)
    def s2(a,t,p,d):
        st(a,2.6+.35*p,540,980,f=8);genac(a,540,985,.74,t,m=spk('f62',1.1),mc=-1,br=-1,ang=1,soot=1,hr=.06*math.sin(t*1.2));night(a,.45);mul(a,(1,.65,.65),.45);vig(a,960,850,.75)
    S(w('f62',0)-.25,s2)
    k3=w('h61',5)-.3
    def s3(a,t,p,d):
        st(a,1.75+.15*p,560,840,f=5);lit(a,lambda:oldc(a,590,680,.68,t,m=spk('h61'),mc=-.6,gx=-.5,br=.4,la=((-400,560),(-180,520)),ra=((400,560),(180,520))),590,220,AMB,side=-1);lyo(a,190,960,.62,t,gx=.8,br=.6,mc=-.6);fin(a,t,.35)
    S(w('h61',0)-.25,s3)
    def s4(a,t,p,d):
        st(a,2.7+.25*p,540,770,f=8);lit(a,lambda:oldc(a,540,680,.70,t,m=spk('h61'),mc=-1,gx=.2,gy=.6,op=.6,br=.6,tear=.35*p,hr=.05),540,200,BLU,side=1);fin(a,t,.5,790,850,.7)
    S(k3,s4)
    def s5(a,t,p,d):
        st(a,slam(t,2.0,2.45)+.1*p,500,900,f=7);lyo(a,490,926,.70,t,gx=.3,gy=-.6 if t<1.1 else 0,br=1.1,mc=.3,m=spk('a62',1.1),ra=((330,430),(330,200)),rh='point',hr=.04);fin(a,t,.25)
    S(w('a62',0)-.15,s5)
    def s6(a,t,p,d):
        fill(a,(.92,.88,.78));cam(a,1.05+.05*p,540,900);q=clamp((t-.15)/.4)
        c=a.c;c.save();c.set_operator(cairo.OPERATOR_MULTIPLY);a.col((1,.78,.28));c.rectangle(60,800,960*q,150);c.fill();c.restore()
        for i,(s,hl) in enumerate((('вступает в силу',0),('при наличии',0),('ДВУХ ПОДПИСЕЙ',1),('понятых',0))):text(a,s,540,580+i*160,84 if not hl else 104,(.25,.21,.25) if not hl else (.72,.1,.1),'PMono',.5,False)
        a.pop();vig(a,900,900,.65);dust(a,t,col=(.4,.3,.2),al=.3)
    S(w('a62',4)-.12,s6)
    kv=w('h62',5)-.1
    def s7(a,t,p,d):
        st(a,2.0+.1*p,540,820,f=6);lit(a,lambda:oldc(a,540,680,.70,t,m=spk('h62'),mc=.6,op=.8,br=.7,ra=((390,470),(330,260)),rh='point'),540,210,AMB,side=-1);fin(a,t,.28)
    S(w('h62',0)-.2,s7)
    def s8(a,t,p,d):
        st(a,1.9+.1*p,540,1000,f=6);genac(a,540,985,.76,t,mc=-1,br=-1,ang=1,soot=1);night(a,.4);mul(a,(1,.7,.7),.35);badge(a,540,1330,1.15,t-.1);vig(a,980,900,.65);dust(a,t)
    S(kv,s8)
    def s9(a,t,p,d):
        st(a,2.7,500,880,f=8);lyo(a,500,926,.72,t,gx=.6,br=1.2,ang=-.5,mc=-.6,m=spk('a63',1.2),pr=.8,hr=-.06);fin(a,t,.25)
    S(w('a63',0)-.15,s9)
    def s10(a,t,p,d):
        st(a,1.35+.12*p,560,1020,f=4);lit(a,lambda:oldc(a,240,700,.62,t,m=spk('h63'),mc=.2,gx=.7,op=.75,br=.5),240,190,AMB,side=-1);h=math.sin(t*14);genac(a,760,985,.70,t,mc=-1,br=-1,ang=.8,soot=1,gy=.4,ra=((340,430),(140+50*h,520)),rh='pen',la=((-330,440),(-180,560)),badge=0) if False else genac(a,760,985,.70,t,mc=-1,br=-1,ang=.8,soot=1,ra=((340,430),(140+50*h,520)),rh='pen',la=((-330,440),(-180,560)))
        r=R(7)
        for i in range(9):
            u=(t*1.1+i/9)%1;x=760+(r.uniform(-1,1)*700)*u;y=1330-900*u+1100*u*u;a.push(x,y,.5,u*7*r.uniform(-1,1));rect(a,-110,-150,220,300,(.95,.91,.82),12);[a.ln([(-74,-90+j*44),(74,-90+j*44)],7,(.55,.5,.52)) for j in range(4)];a.pop()
        fin(a,t,.35)
    S(w('h63',0)-.2,s10)
    def s11(a,t,p,d):
        st(a,1.85+.15*p,450,920,f=5);lyo(a,430,935,.70,t,gx=.9,br=.5,ang=.8,mc=-.4,m=spk('a64',1.25),ra=((340,400),(420,220)),rh='point',la=((-330,440),(-250,560)),sw=1);fin(a,t,.28)
    S(w('a64',0)-.2,s11)
    def s12(a,t,p,d):
        q=eout(t/.2);st(a,1.8,540,1000,f=7);genac(a,540,985,.80,t,m=spk('f63',1.2),mc=-1,br=-1.2,ang=1.4,soot=1,ra=((300,430),(130,380-60*q)),rh='fist');night(a,.4);mul(a,(1,.6,.6),.5);vig(a,960,850,.75)
        a.push(790,1240,1.7*q,.1);a.sh([(-70,110),(-86,0),(-80,-60),(80,-60),(86,20),(60,110)],GSK,12,True);[limb(a,[(-60+i*40,-50),(-66+i*44,-170+abs(i-1.4)*18)],32,GSK,10,bend=False) for i in range(4)];limb(a,[(-76,30),(-140,-40)],32,GSK,10,bend=False);a.sh([(-84,100),(70,100),(110,420),(-120,420)],ROBE,12,False);a.pop();dust(a,t)
    S(w('f63',0)-.25,s12)
    k6=w('a65',3)-.12
    def s13(a,t,p,d):
        st(a,2.35+.15*p,480,880,f=7);lyo(a,470,926,.70,t,gx=.75,gy=-.1,op=.72,br=.4,ang=-.4,mc=.9,m=spk('a65'),hr=-.05);fin(a,t,.25)
    S(w('a65',0)-.25,s13)
    def s14(a,t,p,d):
        cam(a,1.1+.2*ease(p),540,900);B(a,'wall');intercom(a,540,820,1.7,1);q=back((t-.05)/.2);a.push(700,1160,q,-.12);a.sh([(-230,-90),(200,-90),(260,0),(200,90),(-230,90)],(1,.80,.18),13,False);a.el(206,0,16,16,(.3,.2,.1),6);text(a,'600 руб.',-20,28,82,(.72,.1,.1),'PRubik',.5,False);a.pop();a.pop();warm(a,.25);vig(a,900,1000,.55)
    S(k6,s14)
    kt=z('a65')+.12
    def s15(a,t,p,d):
        fl=1 if int(t*13)%3 else .35;st(a,3.3+.3*p,540,975,f=9);genac(a,540,985,.76,t,red=fl,mc=-1,br=-1+1.2*(t>.4),ang=1,soot=1,hr=.03*math.sin(t*40));night(a,.4);mul(a,(1,.7,.7),.35);vig(a,960,800,.75)
    S(kt,s15)
    def s16(a,t,p,d):
        q=eout(t/.25);st(a,1.75,540,1010,.012*math.sin(t*45)*(1-p),f=4);genac(a,540,985,.82,t,red=0,m=max(spk('c61',1.35),.55 if t<1 else 0),br=1.5,ang=.8,pr=.75,soot=1,lc=AMB,la=((-360,360),(-430,120)),ra=((360,360),(430,120)),lh='open',rh='open',cy=-150*math.sin(min(1,t/.7)*3.14),cr=.25*math.sin(t*9)*max(0,1-t));warm(a,.15);vig(a,950,1000,.5)
        for i in range(16):
            an=i*.3927+.2;r0=560+60*math.sin(i*5+t*20);a.ln([(540+math.cos(an)*r0,900+math.sin(an)*r0*1.35),(540+math.cos(an)*1300,900+math.sin(an)*1750)],16,(1,.86,.5),a=.75*(1-p*.6))
    S(w('c61',0)-.18,s16)
    def s17(a,t,p,d):
        rd=.75 if (T0()*2.3)%1<.16 else 0;h=math.sin(t*22);st(a,1.65+.1*p,560,1020,f=5);lyo(a,230,950,.62,t,gx=.8,br=.4,mc=-.2);genac(a,700,985,.76,t,red=rd,m=spk('c62',1.15),mc=-.8,br=.9,gx=-.5,gy=.2,soot=1,lc=AMB if not rd else RED,ra=((330,430),(90+40*h,500)),rh='pen',la=((-330,430),(-260,560)),hold=lambda a:order(a,-60,560,.34,-.08,thumb=0,txt=clamp(p*1.3)),sw=1);fin(a,t,.25)
    S(w('c62',0)-.2,s17)
    def s18(a,t,p,d):
        cam(a,1.5+.3*p,620,1180);B(a,'desk');order(a,540,960,.98,0,thumb=0,sg=.12*clamp((t-.7)/.4));q=ease(t/.8);X,Y=460+120*(1-q),1240-60*(1-q)
        a.push(X,Y,1);limb(a,[(150,-210),(6,-8)],22,(.20,.30,.62),8,bend=False);arm(a,(820,260),(560,-20),(220,-120),110,ROBE,GSK,hand='fist',hk=1.4);a.pop();a.pop();warm(a,.2);vig(a,960,1000,.6);dust(a,t)
    S(w('c63',0)-.25,s18)
    def s19(a,t,p,d):
        cam(a,slam(t,1.3,1.6),600,1150);B(a,'desk');order(a,540,960,.98,0,thumb=0,sg=.10);a.push(560,1190,1);limb(a,[(150,-210),(6,-8)],22,(.20,.30,.62),8,bend=False);arm(a,(820,260),(560,-20),(220,-120),110,ROBE,GSK,hand='fist',hk=1.4);q=eout(t/.16);arm(a,(-900,-260),(-560,-300),(80-300*(1-q),-150),104,MUST,SK,hand='fist',hk=1.5);a.pop();a.pop();warm(a,.2);vig(a,960,1000,.6)
    S(w('a66',0)-.12,s19)
    def s20(a,t,p,d):
        st(a,1.75+.1*p,520,930,f=5);pap(a,800,790,.62,t,gx=-.7,br=.3,mc=.7);lyo(a,430,935,.70,t,gx=.6,gy=.1,ang=.4,mc=.1,m=spk('a66'),ra=((330,440),(260,300)),rh='point');fin(a,t,.2)
    S(w('a66',1)-.1,s20)
    km=w('c64',2)-.2
    def s21(a,t,p,d):
        st(a,2.0+.15*p,540,1010,f=6);genac(a,540,985,.76,t,red=0,m=spk('c64'),gy=.7,gx=.5*math.sin(t*2.2),op=.62,br=-.3,ang=.4,mc=-.3,soot=1,lc=AMB,hy=20,hold=lambda a:order(a,0,640,.42,.02,thumb=0,tiny='кроме начальника',sg=.10));fin(a,t,.2)
    S(w('c64',0)-.2,s21)
    def s22(a,t,p,d):
        q=ease(t/1.1);T=T0();cam(a,1.35+.95*q,540-160*q,960-60*q);B(a,'desk');order(a,540,960,.98,0,thumb=0,tiny='кроме начальника',sg=.10)
        u=ease((T-w('c64',4)+.1)/(z('c64')-w('c64',4)));c=a.c;c.save();c.set_operator(cairo.OPERATOR_MULTIPLY);a.col((1,.72,.25));c.rectangle(162,862,400*u,54);c.fill();c.restore();a.pop();warm(a,.15);vig(a,900,900,.7);dust(a,t)
    S(km,s22)
    def s23(a,t,p,d):
        st(a,2.5+.4*p,540,975,f=8);genac(a,540,985,.76,t,red=0,m=spk('c65',.9),gy=.1,br=1.1,mc=-1,pr=.7,soot=1,lc=BLU,hr=.03,tear=0);fin(a,t,.45,960,850,.75)
    S(w('c65',0)-.25,s23)
    def s24(a,t,p,d):
        st(a,1.8+.12*p,520,890,f=6);pap(a,790,770,.64,t,gx=-.6,br=.4,mc=1);lyo(a,410,935,.70,t,gx=.7,br=.3,mc=.9,m=spk('a67',.9),hr=.03);fin(a,t,.12);a.glow(540,900,800,(1,.8,.5),.14)
    S(w('a67',0)-.2,s24)
    ks=w('c66',2)-.1
    def s25(a,t,p,d):
        T=T0();q=clamp((T-ks)/.55);cam(a,1.9,440,900);B(a,'desk');order(a,540,960,.98,0,thumb=0,tiny='кроме начальника',strike=q,sg=.10);X=168+410*q
        a.push(X,890,1);limb(a,[(120,-190),(4,-6)],18,(.20,.30,.62),7,bend=False);arm(a,(760,360),(520,80),(180,-90),96,ROBE,GSK,hand='fist',hk=1.3);a.pop();a.pop();warm(a,.2);vig(a,900,950,.6)
    S(w('c66',0)-.2,s25)
    def s26(a,t,p,d):
        h=w('h64',0);T=T0();q=clamp((T-h+.02)/.18);cam(a,1.05+.05*p,540,980);B(a,'desk');order(a,540,960,.95,.0,thumb=0,tiny='кроме начальника',strike=1,sg=clamp(t/.2),stampq=q)
        if q<=.6 or t<.0:a.push(590,1060-500*(1-clamp(t/.25)),1);a.sh([(-240,-60),(240,-60),(240,20),(-240,20)],(.35,.2,.14),13,False);a.sh([(-60,-60),(-44,-260),(-90,-360),(90,-360),(44,-260),(60,-60)],(.62,.34,.18),13,True);a.pop()
        a.pop();a.glow(590,1060,800,(.6,.8,1),.4*(1-clamp((T-h-.1)/.6))*(q>.5));warm(a,.1);vig(a,980,1100,.5);dust(a,t)
    S(w('h64',0)-.35,s26)
    def s27(a,t,p,d):
        q=ease(t/1.3);cam(a,1.08-.05*p,540,960);B(a,'street');B(a,'dawn',q)
        for i in range(5,-1,-1):
            for sd in(-1,1):
                zz=1/(1+i*.62);x=540+sd*(60+330*zz);y=930+470*zz;k=.40*zz;u=clamp((t-.25-i*.06)/1.1);officer(a,x,y-1530*k,k,t=t+i,op=.8*(1-q)+.1,glow=.5*(1-q),clip_=False,hat=False,skin=mix((.80,.79,.74),SK,q),la=((-380,420-200*u),(-330,560-560*u)),ra=((360,420-200*u),(330,560-560*u)),rh='open',lh='open');cap(a,x+sd*120*u*zz,y-1530*k-(1500*u-900*u*u)*zz,k,u*6*sd)
        a.pop();a.glow(540,860,1000,(1,.75,.4),.6*q);snow(a,t,40,.7);vig(a,900,1200,.35*(1-q)+.1)
    S(z('h64')+.25,s27)
    def s28(a,t,p,d):
        st(a,2.1+.2*p,540,850,f=7);q=ease(t/.4);girlk(a,540,800,.64,t,m=spk('k61'),capon=False,hr=-.05,glow=0,mc=.3) if False else hero_girl(a,540,800,.66,t,m=spk('k61'),gx=.7*q);warm(a,.25);vig(a,860,950,.45);dust(a,t)
    S(w('k61',0)-.3,s28)
    def s29(a,t,p,d):
        cam(a,1.35+.12*p,540,900);B(a,'wall');door(a,300,300,480,1130,'61',True,True);shaft(a,540,380,240,560,1300,(1,.86,.5),.4);lit(a,lambda:neigh(a,540,780,.62,kind='old',t=t,m=spk('d61'),mc=.6 if spk('d61')<.1 else 0,br=.5,gx=-.4,op=.8,la=((-300,440),(-120,420)),ra=((300,440),(120,420))),540,200,AMB,side=1);a.pop();a.glow(540,800,900,(1,.8,.45),.4);vig(a,880,1000,.5);dust(a,t)
    S(w('d61',0)-.3,s29)
    def s30(a,t,p,d):
        cam(a,1.15+.1*p,540,960);B(a,'wall');door(a,300,300,480,1130,'61',True,True);dk=(.20,.10,.13)
        q=ease(t/.8);c=a.c;c.save();x0=540-130*(1-q)
        a.sh([(560,1430),(548,1000),(566,880),(640,850),(700,900),(706,1100),(730,1430)],dk,0,True);a.el(628,800,58,64,dk,0);a.el(640,736,38,28,dk,0)
        a.sh([(x0-150,1430),(x0-90,1060),(x0-80,900),(x0-20,860),(x0+50,900),(x0+60,1100),(x0+60,1430)],dk,0,True);a.el(x0+14,806,56,62,dk,0);a.ln([(x0-46,810),(x0-72,960)],22,dk);limb(a,[(x0+10,920),(620,980),(690,960)],44,dk,0,bend=False);limb(a,[(620,920),(540,960),(x0-50,950)],42,dk,0,bend=False);c.restore();shaft(a,540,380,240,700,1500,(1,.86,.5),.35);a.pop();a.glow(540,800,1100,(1,.8,.45),.55);vig(a,900,1050,.45);dust(a,t,70)
    S(w('d61',5)-.3,s30)
    def s31(a,t,p,d):
        cam(a,1.15+.1*p,560,1000);B(a,'kitch');lyo(a,300,900,.66,t,gx=.8,br=.3,mc=1,tear=.0,lc=AMB);pap(a,770,760,.64,t,gx=-.5,gy=.5*(p<.4),br=.4,mc=1,m=spk('g61'),tear=.4*p,ra=((330,440),(150,420)),s=1);rect(a,-200,1430,1500,46,(.70,.45,.27),11);rect(a,-200,1476,1500,700,(.52,.33,.20),0);mug(a,690,1372,.95);mug(a,380,1372,.8);r=R(3);[a.ln([(690+j*22-22+10*math.sin(t*3+j+i*.8),1290-i*18-0) for i in range(6)],7,(1,1,1),True,.0) for j in range(3)];a.pop();warm(a,.2);a.glow(540,700,900,(1,.8,.5),.2);vig(a,900,1150,.45);dust(a,t);date(a,'14 декабря, вечер',t,2.6)
    S(w('g61',0)-1.0,s31)
    def s32(a,t,p,d):
        q=eout(t/.35);cam(a,1.35,560,1000);B(a,'kitch');gen(a,1200-560*q,960,.78,t,gx=-.4,br=1.1,m=spk('c67',1.1),mc=1,soot=0,ra=((330,430),(330,230)),rh='open',la=((-330,440),(-230,560)),hold=lambda a:phone(a,360,120,.28,lambda a:None,.1));a.pop();warm(a,.2);vig(a,900,1100,.45);dust(a,t)
    S(w('c67',0)-.3,s32)
    def scr(a,yy):
        r=R(5);text(a,'Условия использования',0,-470+yy*0,40,(.1,.1,.15),'PRubik',.5,False);c=a.c;c.save();c.rectangle(-268,-440,536,780);c.clip()
        for i in range(70):Y=-400+i*34-yy;(-460<Y<380) and a.ln([(-230,Y),(230-r.uniform(0,150),Y)],9,(.62,.62,.68))
        c.restore();a.sh([(-220,380),(220,380),(220,480),(-220,480)],(.88,.16,.16),0,False);text(a,'Согласен',0,448,54,(1,1,1),'PRubik',.5,False)
    def s33(a,t,p,d):
        cam(a,1.,540,960);Bb(a,'kitch',9);phone(a,540,800,1.0,lambda a:scr(a,1500*ease(p)),-.03);a.pop();night(a,.25);vig(a,900,1100,.5)
    S(w('c67',5)-.1,s33)
    def s34(a,t,p,d):
        cam(a,2.2+.1*p,330,860);Bb(a,'kitch',7);lyo(a,330,900,.72,t,gx=.6,br=.6,ang=.5,mc=-.2,m=spk('a68'),lc=AMB);a.pop();night(a,.15);vig(a,880,950,.5);dust(a,t)
    S(w('a68',0)-.2,s34)
    def s35(a,t,p,d):
        T=T0();cam(a,1.05+.35*ease(p),540,960);Bb(a,'kitch',9)
        def f(a):
            a.col((.97,.95,.92));a.c.paint();text(a,'п. 40.13',0,-400,46,(.4,.4,.45),'PMono',.5,False)
            for i,s in enumerate(('Пользователь','является','понятым.')):text(a,s,0,-280+i*90,62,(.12,.1,.14),'PRubik',.5,False)
            text(a,'Дата и время:',0,90,44,(.4,.4,.45),'PMono',.5,False);text(a,'15 декабря',0,190,84,(.82,.1,.1),'PRubik',.5,False);text(a,'00:00',0,300,110,(.82,.1,.1),'PRubik',.5,False)
            q=.5+.5*math.sin(t*8);a.sh([(-220,380),(220,380),(220,480),(-220,480)],mix((.7,.1,.1),(1,.25,.2),q),0,False);text(a,'Согласен ✓',0,448,54,(1,1,1),'PRubik',.5,False)
        phone(a,540,800,1.0,f,.02);a.pop();night(a,.35);vig(a,900,1050,.6);a.glow(540,1230,500,(1,.2,.15),.3+.2*math.sin(t*8))
    S(w('c68',0)-.2,s35)
    def s36(a,t,p,d):
        cam(a,2.3+.2*p,420,880);Bb(a,'kitch',8);lyo(a,400,900,.72,t,gx=.9,gy=-.3,br=.9,mc=-1,m=spk('a69'),pr=.75,lc=RED,s=1);a.pop();night(a,.4);vig(a,880,900,.65);dust(a,t)
    S(w('a69',0)-.25,s36)
    def s37(a,t,p,d):
        T=T0()-w('c69',0);cam(a,1.18-.14*ease(p),540,960);B(a,'street');r=R(9)
        for sd in(-1,1):
            for i in range(6):
                z0,z1=(1/(1+i*.62)),(1/(1+(i+1)*.62));X=lambda z:540+sd*(70+660*z);Y=lambda z:930+520*z;Tp=lambda z:930-1250*z
                for v in range(13):
                    for u in range(4):
                        o=r.random()
                        if T+.35>o*2.0+i*.12:
                            f0,f1=(u+.22)/4,(u+.72)/4;za,zb=z0+(z1-z0)*f0,z0+(z1-z0)*f1;h0,h1=(v+.25)/13.5,(v+.72)/13.5;P_=lambda z,h:(X(z),Tp(z)+(Y(z)-Tp(z))*h);a.path([P_(za,h0),P_(zb,h0),P_(zb,h1),P_(za,h1)],True,False,False);a.col((1,.16,.12));a.c.fill()
        a.pop();q=clamp((T+.3)/2.2);a.glow(150,800,900,(1,.12,.08),.45*q);a.glow(930,800,900,(1,.12,.08),.45*q);snow(a,t,60,.8);mul(a,(1,.55,.6),.4*q);vig(a,900,1150,.55)
    S(w('c69',0)-.55,s37)
    S(z('c69')+1.9,lambda a,t,p,d:(fill(a,(.03,.025,.06)),a.glow(540,860,700,(1,.2,.1),.2),stamp(a,'СОГЛАСЕН',540,860,1.,t-.08,sub='А вы дочитали?')))
    return C
def hero_girl(a,x,y,k,t,m=0,gx=0.,tear=.6):
    def f():
        a.push(x,y,k);b=math.sin(t*1.6)*3;body_u(a,((-380,520),(-150,420)),((360,520),(150,420)),'fist','fist',False,skin=(.95,.74,.58),wide=.88);hr=(.42,.26,.16);sk=(.95,.74,.58)
        for q in(-1,1):
            for j in range(4):a.el(q*160,90+j*62,34-j*3,38,hr,9)
            a.el(q*160,332,16,14,(.76,.17,.17),7)
        a.sh([(-172,60),(-190,-120),(-120,-250),(0,-280),(120,-250),(190,-120),(172,60)],hr,11,True);F=[(-140,-120),(-148,40),(-110,150),(-46,206),(46,206),(110,150),(148,40),(140,-120),(0,-180)];a.sh(F,sk,11,True,shade=[(shd(sk,.82),[(70,-190),(96,30),(50,210),(170,210),(170,-190)],False)])
        for s in(-1,1):
            eye(a,s*62,0,48,58,1,gx,-.05,(.35,.45,.55),sk,pr=1.1);[a.ln([(s*(96+j*7),-34+j*14),(s*(118+j*7),-50+j*17)],7) for j in range(3)];a.ln([(s*28,-96),(s*62,-108),(s*98,-92)],11,shd(hr,.7),True);a.c.save();a.path(F,True,True,False);a.c.clip();a.col((.90,.36,.34),.3);a.c.arc(s*98,76,34,0,7);a.c.fill();a.c.restore();a.sh([(s*66-9,56),(s*66+9,56),(s*68+13,56+tear*100),(s*68-9,56+tear*100)],(.75,.88,.95),5,True)
        a.ln([(4,10),(-16,58),(10,62)],8);mouth(a,0,132,42,m,-.6);a.sh([(-150,-70),(-120,-180),(0,-206),(120,-180),(150,-70),(80,-130),(10,-118),(-70,-136)],hr,9,True);a.pop()
    lit(a,f,x,220*k,AMB,side=1)
def shakes6(w,z):return [(w('c61',0)-.1,26),(w('f63',0)-.05,14),(w('h64',0)+.02,24),(w('h62',5)+.05,12),(z('c69')+2.0,20),(w('a66',0)-.08,10)]
