from sh7 import *
OLDR=(.36,.40,.46);OLDS=(.88,.68,.56)
def notice(a,x,y,k,r=0,year=1986,sg=0):
    a.push(x,y,k,r);rect(a,-416,-560,860,1160,(.05,.03,.08),0,.35);rect(a,-430,-580,860,1160,(.93,.88,.77),11);specks(a,-420,-570,420,570,70,int(year),(.5,.4,.3),.16)
    text(a,'ИЗВЕЩЕНИЕ',0,-430,104,OUT,'PMono',.5,False);text(a,str(int(year))+' год',0,-340,60,(.45,.4,.42),'PMono',.5,False);a.ln([(-350,-290),(350,-290)],7)
    for i,s in enumerate(('Признать дочь','погибшей.')):text(a,s,-350,-140+i*130,108,(.74,.13,.13),'PHand',0,False)
    text(a,'Подпись:',-350,330,50,OUT,'PMono',0,False);a.ln([(-80,340),(350,340)],7);a.pop()
def mom(a,x,y,k,t,ph=0,**kw):
    kw.setdefault('mc',.3)
    if ph:kw.setdefault('hold',lambda a:phone(a,0,400,.30,lambda a:scr(a,400*t),.0))
    nei(a,x,y,k,t,'old',**kw)
def scr(a,yy,big=0,ne=0.,st_=0.):
    r=R(5);text(a,'Условия использования',0,-470,40,(.1,.1,.15),'PRubik',.5,False);c=a.c;c.save();c.rectangle(-268,-440,536,780);c.clip()
    if big:
        text(a,'п. 40.13',0,-360,46,(.4,.4,.45),'PMono',.5,False)
        for i,s in enumerate(('Пользователь','является','понятым.')):text(a,s,0,-250+i*90,62,(.12,.1,.14),'PRubik',.5,False)
        text(a,'стр. 40 из 40',0,90,40,(.4,.4,.45),'PMono',.5,False)
    else:
        for i in range(120):Y=-400+i*34-yy%2600;(-460<Y<380) and a.ln([(-230,Y),(230-r.uniform(0,150),Y)],9,(.62,.62,.68))
    c.restore();a.sh([(-244,300),(244,300),(244,470),(-244,470)],(.88,.16,.16),0,False);text(a,'Согласен',76 if big else 0,404,54 if big else 60,(1,1,1),'PRubik',.5,False)
def pg(a,n,t):
    a.c.save();a.c.identity_matrix();a.push(540,250,1);rect(a,-250,-62,500,116,(.95,.91,.81),10);text(a,f'стр. {int(n)} из 40',0,22,60,(.55,.12,.12),'PMono',.5,False);a.pop();a.c.restore()
def crowd(a,t,lv,look=1,mom_=0,nz_=0):
    for i,(x,kd) in enumerate(((120,'guy'),(330,'aunt'),(960,'zina'))[:2 if nz_ else 3]):paper(a,lambda:neigh(a,x,850,.50,t=t+i,kind=kd,gx=(600-x)/420*look,gy=.2,br=-.4+.8*(1-lv),ang=.9*lv,mc=.9*lv-.5*(1-lv)),1760-720*lv-30*(i%2),t+i)
def slip(a,x,y,k,r,sx,back_=0,q=1):
    a.push(x,y,k,r,kx=max(.02,abs(sx)));rect(a,-416,-440,860,920,(.05,.03,.08),0,.35);rect(a,-430,-460,860,920,(.96,.93,.85) if not back_ else (.93,.89,.79),11)
    if not back_:
        text(a,'НАКЛАДНАЯ',0,-310,96,OUT,'PMono',.5,False);a.ln([(-350,-260),(350,-260)],7);text(a,'Получил. Согласен.',0,-60,78,(.74,.13,.13),'PHand',.5,False);text(a,'Подпись:',-350,250,50,OUT,'PMono',0,False);a.ln([(-80,260),(350,260)],7)
    else:
        text(a,'(оборот)',0,-340,46,(.45,.4,.42),'PMono',.5,False)
        for i,s in enumerate(('Спасибо,','что дочитали.')):
            n=int(clamp((q*21-i*8)/len(s))*len(s)+.5);n and text(a,s[:n],-350,-120+i*150,106,(.16,.24,.62),'PHand',0,False)
    a.pop()
def kef(a,x,y,k,r=0):
    a.push(x,y,k,r);a.sh([(-70,-190),(-40,-250),(40,-250),(70,-190),(80,230),(-80,230)],(.95,.96,.98),11,False);a.sh([(-44,-250),(-44,-300),(44,-300),(44,-250)],(.20,.50,.36),9,False);a.sh([(-76,-90),(76,-90),(78,90),(-78,90)],(.20,.50,.36),8,False);text(a,'КЕФИР',0,22,46,(1,1,1),'PRubik',.5,False)
    for i in range(5):a.ln([(-54,120+i*18),(54-(i%3)*18,120+i*18)],5,(.5,.5,.56))
    a.pop()
def cour(a,x,y,k,t,**kw):
    shad(a,x,y+1200*k,260*k);lit(a,lambda:leha(a,x,y,k,t=t,**mcf(dict(dict(card=(.92,.40,.14),tee=(.25,.26,.34),shirt='ДОСТАВКА',hair=(.86,.68,.34),glasses=False,stub=False),**kw))),x,230*k,AMB,side=-1)
def reds(a,t,T,yel=0.,only=None):
    """город: красные окна, yel 0..1 желтеют"""
    B(a,'street');r=R(9)
    for sd in(-1,1):
        for i in range(6):
            z0,z1=(1/(1+i*.62)),(1/(1+(i+1)*.62));X=lambda z:540+sd*(70+660*z);Y=lambda z:930+520*z;Tp=lambda z:930-1250*z
            for v in range(13):
                for u in range(4):
                    o=r.random();f0,f1=(u+.22)/4,(u+.72)/4;za,zb=z0+(z1-z0)*f0,z0+(z1-z0)*f1;h0,h1=(v+.25)/13.5,(v+.72)/13.5;P_=lambda z,h:(X(z),Tp(z)+(Y(z)-Tp(z))*h);a.path([P_(za,h0),P_(zb,h0),P_(zb,h1),P_(za,h1)],True,False,False)
                    me=only and (sd,i,v,u)==only;a.col((1,.84,.42) if me or yel*1.25>o+.04*i else (1,.16,.12));a.c.fill()
                    if me:p=P_((za+zb)/2,(h0+h1)/2);a.glow(p[0],p[1],260,(1,.85,.45),.9+.1*math.sin(t*3))
def cuts8(n,w,z):
    C=[];S=lambda t,f:C.append((t,f))
    def s0(a,t,p,d):
        st(a,1.22+.1*p,560,960,f=4);crowd(a,t,1,nz_=1);nei(a,800,930,.62,t,'zina',gx=-.8,br=-.7,ang=1.2,mc=-1,m=spk('d81',1.35),ra=((300,430),(330,240)),rh='fist',la=((-330,400),(-480,300)),lh='point');lyo(a,330,985,.64,t,gx=.8,br=1,ang=-1,mc=-1,pr=.7,sw=1);scraps(a,t,16);fin(a,t,.38);a.c.save();a.c.identity_matrix();date(a,'15 декабря, 05:10',t,2.3);a.c.restore()
    S(0,s0)
    def s1(a,t,p,d):
        st(a,2.3+.2*p,490,890,f=8);lyo(a,490,926,.72,t,gx=.1,gy=.6*(t<.9),op=.75 if t<.9 else 1,br=.6,ang=-1,mc=-.9,m=spk('a81'),lc=BLU);fin(a,t,.42)
    S(w('a81',0)-.15,s1)
    def s2(a,t,p,d):
        q=slam(t,1.35,1.5);st(a,q+.1*p,540,1040,f=5);paper(a,lambda:gena(a,540,980,.76,t=t,m=spk('c81',1.35),gx=-.3,br=1.4,ang=-.8,mc=1,pr=.65,sw=1,ra=((330,360),(420,120)),rh='open',la=((-330,360),(-420,120)),lh='open'),1330-50*p,t);scraps(a,t,18,540,1150,420);fin(a,t,.25)
    S(w('c81',0)-.2,s2)
    k3=w('g81',5)-.15
    def s3(a,t,p,d):
        st(a,1.7+.12*p,540,840,f=6);pap(a,540,770,.66,t,gx=-.3,br=.2,ang=.5,mc=-.5,m=spk('g81'));fin(a,t,.36)
    S(w('g81',0)-.2,s3)
    def s3b(a,t,p,d):
        st(a,1.3+.1*p,540,980,f=5);crowd(a,t,1,look=0);T=T0();paper(a,lambda:gena(a,720,990,.62,t=t,gx=.8*math.sin(t*2.5),br=.6,ang=-1,mc=1),1290,t);lyo(a,420,985,.62,t,gx=-.7*math.sin(t*2.2),br=.7,mc=-.6);scraps(a,t,12);fin(a,t,.4)
    S(k3,s3b)
    def s4(a,t,p,d):
        st(a,2.2+.1*p,480,890,f=8);lyo(a,480,926,.72,t,gx=.6-1.2*ease(p),br=.7,ang=-.6,mc=-.6,m=spk('a82'));fin(a,t,.28)
    S(w('a82',0)-.2,s4)
    def s5(a,t,p,d):
        st(a,1.85+.1*p,540,960,f=7);paper(a,lambda:gena(a,540,975,.76,t=t,m=spk('c82'),gx=.7 if t>1.3 else -.2,gy=.3,br=.7,ang=-.9,mc=1,hr=.05*math.sin(t*2)),1190,t);scraps(a,t,10,540,1100,320);fin(a,t,.26)
    S(w('c82',0)-.2,s5)
    def s6(a,t,p,d):
        st(a,2.0+.2*p,540,850,f=7);hero_girl(a,540,800,.66,t,m=spk('k81'),gx=.5,tear=0);warm(a,.25);a.glow(540,850,800,(1,.8,.45),.15);vig(a,860,950,.45);dust(a,t)
    S(w('k81',0)-.35,s6)
    def s7(a,t,p,d):
        cam(a,1.15+.95*ease(p),540+350*ease(p),900-160*ease(p));reds(a,t,0,only=(1,1,6,1));a.pop();snow(a,t,50,.8);mul(a,(1,.6,.62),.25);vig(a,860,1050,.5)
    S(z('k81')+.02,s7)
    def door61(a,z_,x,y):cam(a,z_,x,y);B(a,'wall');door(a,300,300,480,1130,'61',True,True);shaft(a,540,380,240,560,1300,(1,.86,.5),.4)
    def s8(a,t,p,d):
        door61(a,1.35+.2*p,540,900);mom(a,540,800,.62,t,m=spk('d82'),br=.4,gx=-.2,la=((-300,440),(-120,460)),ra=((300,440),(120,460)));a.pop();a.glow(540,800,900,(1,.8,.45),.35);vig(a,880,1000,.5);dust(a,t)
    S(w('d82',0)-.3,s8)
    kn=w('d83',4)-.15;kl=w('d84',0)-.12
    def s9(a,t,p,d):
        door61(a,2.1+.15*p,540,830);mom(a,540,800,.64,t,m=spk('d83'),br=.1,gy=.5,op=.72,mc=-.3);a.pop();night(a,.12);vig(a,850,900,.5);dust(a,t)
    S(w('d83',0)-.2,s9)
    def s10(a,t,p,d):
        cam(a,1.0+.12*p,540,960);B(a,'desk');q=eout(t/.35);notice(a,540,900+700*(1-q),.98,-.02,1986);a.pop();a.glow(540,900,900,(1,.8,.5),.1);vig(a,920,1100,.55);dust(a,t)
    S(kn,s10)
    k11=w('d84',4)-.15
    def s11(a,t,p,d):
        cam(a,1.0,540,960);B(a,'desk');r=R(6);N=ease(min(1,t/(d-.3)))*40;n=int(N)
        for i in range(max(0,n-7),n+1):
            u=eout((N-i)*1.4) if i==n else 1;notice(a,540+r.uniform(-1,1)*0+((i*53)%90-45),900+((i*37)%70-35)-900*(1-u),.86,((i*29)%17-8)*.012,1986+i)
        a.pop();warm(a,.15);vig(a,920,1100,.55);dust(a,t)
    S(kl,s11)
    def s12(a,t,p,d):
        door61(a,1.7+.25*p,540,840);hero_girl(a,700,850,.60,t,gx=-.7,tear=.5);mom(a,400,850,.62,t,m=spk('d84',.95),br=.1,gx=.1,op=.9,mc=-.1);a.pop();a.glow(540,800,900,(1,.8,.45),.28);vig(a,860,950,.45);dust(a,t)
    S(k11,s12)
    def s13(a,t,p,d):
        q=eout(t/.5);st(a,1.55+.1*p,540,940,f=6);mom(a,790,960,.62,t,gx=-.7,br=.5,mc=.2);lyo(a,330,935,.70,t,gx=.8,br=.1,ang=.5,mc=.2,m=spk('a83'),ra=((330,430),(300+130*q,330)),rh='fist',hold=lambda a:phone(a,330+140*q,240,.20,lambda a:scr(a,0),.12));fin(a,t,.2)
    S(w('a83',0)-.25,s13)
    def s14(a,t,p,d):
        st(a,2.0+.3*p,540,900,f=8);a.glow(540,860,800,(1,.12,.08),.3);lyd(a,540,926,.72,t,m=spk('f81',1.1),mc=.6,br=-.2,ang=.8);fin(a,t,.42)
    S(w('f81',0)-.2,s14)
    def s15(a,t,p,d):
        st(a,1.9+.3*ease(p),540,900,f=7);mom(a,540,930,.74,t,ph=1,m=spk('d85'),gx=0,gy=-.1 if t<3.2 else .6,br=.0,ang=.5,mc=.5,la=((-300,440),(-110,470)),ra=((300,440),(110,470)));warm(a,.25);a.glow(540,900,900,(1,.8,.45),.22);vig(a,900,950,.45);dust(a,t)
    S(w('d85',0)-.2,s15)
    k16=z('d85')+.35
    def s16(a,t,p,d):
        cam(a,1.05,540,960);Bb(a,'stair',9);phone(a,540,860,.92,lambda a:scr(a,2600*ease(p)*1.4),.02);limb(a,[(700,1900),(800,1500),(790,1330)],120,OLDR,11);a.sh([(700,1240),(790,1200),(850,1300),(830,1400),(720,1390)],OLDS,11,True);a.pop();pg(a,1+11*ease(p),t);night(a,.2);vig(a,900,1100,.5)
    S(k16,s16)
    def s17(a,t,p,d):
        st(a,1.45+.12*p,560,950,f=6);mom(a,520,900,.66,t,ph=1,m=spk('d86',.9),gy=.8,op=.8,br=.1,mc=0,la=((-300,440),(-110,470)),ra=((300,440),(110,470)));paper(a,lambda:gena(a,870,1010,.60,t=t,gx=-.8,br=.2,mc=.2),1200,t);pg(a,12,t);fin(a,t,.2)
    S(w('d86',0)-.2,s17)
    def s18(a,t,p,d):
        q=ease(t/1.6);st(a,slam(t,1.4,1.65),540,1010,f=6);paper(a,lambda:gena(a,540,980,.76,t=t,m=max(spk('c83',1.4),0),br=-.6,ang=1.3,mc=1,gx=0,pr=.8,sw=1,ra=((330,360),(400,120)),rh='fist',la=((-330,360),(-400,120)),lh='fist',hr=.03*math.sin(t*30)*(t<1.6)),1200+620*q,t);scraps(a,t*1.5,26,540,1200,460);pg(a,12,t);fin(a,t,.12);a.glow(540,900,900,(1,.8,.5),.15)
    S(w('c83',0)-.2,s18)
    km=z('c83')+.3
    def s19(a,t,p,d):
        q=ease(p);st(a,1.12+.1*p,540,970,f=5);crowd(a,t,1-q,mom_=1);paper(a,lambda:gena(a,790,1000,.60,t=t,gx=-.7,gy=.2,br=.4,mc=-.3),1330+500*q,t);mom(a,540,960,.66,t,ph=1,m=.35+.35*math.sin(t*17),gy=.8,op=.8,mc=0,la=((-300,440),(-110,470)),ra=((300,440),(110,470)));lyo(a,250,1000,.60,t,gx=.8,br=.4,mc=.7);scraps(a,t,18);fin(a,t,.3*(1-q));warm(a,.3*q);pg(a,13+27*ease(p*1.05),t)
    S(km,s19)
    kb=w('d87',3)-.15
    def s20(a,t,p,d):
        st(a,1.9+.1*p,540,900,f=7);mom(a,540,930,.74,t,ph=1,m=spk('d87'),gy=.6 if t<1.2 else .1,op=.85,br=.3,mc=.3,la=((-300,440),(-110,470)),ra=((300,440),(110,470)));warm(a,.15);vig(a,900,950,.45);pg(a,40,t);dust(a,t)
    S(w('d87',0)-.2,s20)
    def s21(a,t,p,d):
        q=ease((t-.5)/1.2);cam(a,1.0+.7*q,540,960+260*q);Bb(a,'stair',9);phone(a,540,860,1.05,lambda a:scr(a,0,1),0);a.pop();night(a,.25);a.glow(540,1330,460,(1,.2,.15),.25+.12*math.sin(t*8));vig(a,900,1050,.5)
    S(kb,s21)
    k21=w('d87',7)-.15
    def s21b(a,t,p,d):
        st(a,2.1,540,870,f=7);mom(a,540,930,.74,t,m=spk('d87'),gx=-.4,br=.9,ang=-.5,mc=-.5);warm(a,.1);vig(a,880,900,.5);dust(a,t)
    S(k21,s21b)
    def s22(a,t,p,d):
        st(a,2.5+.2*p,540,890,f=8);a.glow(540,860,800,(1,.12,.08),.35);lyd(a,540,926,.72,t,m=spk('f82',1.1),mc=.9,br=-.3,ang=.8,hr=-.05);fin(a,t,.42)
    S(w('f82',0)-.2,s22)
    def s23(a,t,p,d):
        q=eout(t/.45);st(a,1.9+.15*p,500,900,f=7);lyo(a,460,930,.72,t,gx=.3,br=.1,ang=.4,mc=1,m=spk('a84'),ra=((330,430),(270,460-330*q)),rh='fist',hold=lambda a:(a.push(275,430-330*q,.62,.15),a.sh([(-20,0),(20,0),(26,-50),(26,-250),(-26,-250),(-26,-50)],CRAY,11,False),a.sh([(-26,-80),(26,-80),(26,-170),(-26,-170)],(.95,.90,.82),7,False),a.pop()));fin(a,t,.12);a.glow(540,900,800,(1,.8,.5),.14)
    S(w('a84',0)-.25,s23)
    kw_=z('a84')+.25
    NE=[[(0,0),(6,-96)],[(4,-48),(62,-50)],[(64,2),(66,-98)],[(156,-96),(104,-94),(104,-2),(160,-4)],[(106,-50),(148,-50)]]
    def ne(a,x,y,k,m):
        a.push(x,y,k);m*=7;tip=(0,0)
        for q in NE:
            if m<=0:break
            u=min(m,len(q)-1);f=int(u);pts=q[:f+1]
            if u>f:pts=pts+[(q[f][0]+(q[f+1][0]-q[f][0])*(u-f),q[f][1]+(q[f+1][1]-q[f][1])*(u-f))]
            if len(pts)>1:a.ln(pts,30,(.30,.03,.04));a.ln(pts,17,(1,.97,.92))
            tip=pts[-1];m-=len(q)-1
        a.pop();return x+tip[0]*k,y+tip[1]*k
    def s24(a,t,p,d):
        cam(a,1.5+.1*p,540,1200);Bb(a,'stair',9);phone(a,540,860,1.05,lambda a:scr(a,0,1,1),0);X,Y=ne(a,296,1292,.94,clamp((t-.35)/1.35));crayon(a,X,Y+0,.62,.25,OLDS,OLDR);a.pop();warm(a,.2);a.glow(540,1300,700,(1,.8,.5),.2);vig(a,960,1050,.5)
    S(kw_,s24)
    def s25(a,t,p,d):
        T=T0();h=w('a85',0);cam(a,1.25,540,1140);Bb(a,'stair',9);phone(a,540,860,1.05,lambda a:scr(a,0,1,1),0);ne(a,296,1292,.94,1);q=clamp((T-h)/.16)
        if q>0:g=1.15*(2.2-1.2*min(1,back(q)));a.push(540,1010,g*.9,-.07);bl=(.13,.25,.66);a.sh([(-390,-84),(390,-84),(390,90),(-390,90)],(.95,.95,.98),0,False);a.sh([(-390,-84),(390,-84),(390,90),(-390,90)],None,13,False,stroke=bl);text(a,'ИСПРАВЛЕННОМУ',0,-6,74,bl,'PRubik',.5,False);text(a,'ВЕРИТЬ',0,68,70,bl,'PRubik',.5,False);a.pop()
        a.pop();a.glow(540,1080,1000,(1,.95,.8),.75*math.exp(-max(0,T-h-.1)*3)*(q>0));warm(a,.1);vig(a,960,1100,.45)
    S(w('a85',0)-.3,s25)
    kd=z('a85')+.12
    def s26(a,t,p,d):
        cam(a,1.12,430+620*ease(p),960);B(a,'corr')
        for i,kd_ in enumerate(('zina','guy','aunt','old')):
            u=clamp((t-.12-i*.16)/.55);x=165+i*580;c=a.c
            if u<1:c.push_group();ned(a,x,930-120*u,.60,t+i,kd_,mc=-.8);c.pop_group_to_source();c.paint_with_alpha(1-u)
            if u>0:
                r=R(i+30)
                for j in range(34):
                    v=(t-.12-i*.16);an=r.uniform(0,6.28);s=r.uniform(120,620);X=x+math.cos(an)*s*v;Y=1100+r.uniform(-300,300)+math.sin(an)*s*v-160*v+330*v*v;a.push(X,Y,r.uniform(.6,1.4),v*r.uniform(-6,6));a.sh([(-40,-52),(40,-52),(40,52),(-40,52)],(.96,.93,.84),7,False);[a.ln([(-24,-28+q*18),(24,-28+q*18)],5,(.5,.45,.5)) for q in range(4)];a.pop()
        a.pop();warm(a,.2);a.glow(540,900,1100,(1,.85,.5),.3*ease(p));vig(a,900,1150,.4)
    S(kd,s26)
    def s27(a,t,p,d):
        cam(a,1.2-.12*p,540,960);reds(a,t,0,yel=ease(p*1.05));a.pop();snow(a,t,40,.8);r=R(8)
        for i in range(26):x,y=r.uniform(0,1080),r.uniform(-200,1700);a.push(x+50*math.sin(t*1.5+i),y+t*150,r.uniform(.4,.9),t*r.uniform(-2,2)+i);a.sh([(-40,-52),(40,-52),(40,52),(-40,52)],(.96,.93,.84),7,False);[a.ln([(-24,-28+q*18),(24,-28+q*18)],5,(.5,.45,.5)) for q in range(4)];a.pop()
        a.glow(540,860,1100,(1,.8,.45),.35*ease(p));vig(a,900,1150,.4)
    S(kd+1.35,s27)
    def s28(a,t,p,d):
        st(a,1.75+.12*p,540,920,f=7);lyd(a,540,930,.72,t,red=.75-.35*p,m=spk('f83',1.),mc=-.8,br=.6,ang=-.6,gx=0);scraps(a,t,14,540,1100,380);fin(a,t,.3)
    S(w('f83',0)-.25,s28)
    def s29(a,t,p,d):
        st(a,2.2+.12*p,490,890,f=8);lyo(a,490,926,.72,t,gx=.4,br=.2,ang=-.2,mc=1,m=spk('a86'));warm(a,.2);vig(a,880,950,.4);dust(a,t)
    S(w('a86',0)-.2,s29)
    ks=z('f84')
    def s30(a,t,p,d):
        T=T0();u=clamp((T-ks-.15)/1.2);v=eout(t/.6);st(a,1.75+.1*p,540,920,f=7);c=a.c;c.push_group();y=930-60*u
        leha(a,540,y,.72,t=t,**mcf(dict(skin=mix(PALE,SK,v),card=COAT,tee=(.30,.32,.40),shirt='ПОДПИСЬ|№ 2',mc=1,m=spk('f84'),br=.6,ang=-.6,op=.85,tear=.5*v,ra=((330,430),(230,560-0*v)),rh='fist')));cap(a,540+70*v,y-20+470*v,.70,.35*v);c.pop_group_to_source();c.paint_with_alpha(1-u)
        r=R(41)
        for j in range(60):
            q=clamp((T-ks-.1-r.uniform(0,.5))/1.3);an,s,X0,Y0=r.uniform(0,6.28),r.uniform(80,420),r.uniform(360,720),r.uniform(700,1500)
            if q>0:a.push(X0+math.cos(an)*s*q,Y0-900*q*q-60*q,r.uniform(.5,1.1)*(1-.4*q),q*r.uniform(-5,5));a.sh([(-40,-52),(40,-52),(40,52),(-40,52)],(.96,.93,.84),7,False,a=1);[a.ln([(-24,-28+g*18),(24,-28+g*18)],5,(.5,.45,.5)) for g in range(4)];a.pop()
        warm(a,.25);a.glow(540,900,900,(1,.85,.5),.2+.4*u);vig(a,900,1050,.4);dust(a,t)
    S(w('f84',0)-.25,s30)
    def s31(a,t,p,d):
        cam(a,1.15-.07*p,540,960);B(a,'dawn');a.pop();snow(a,t,40,.8);a.glow(540,860,1000,(1,.75,.4),.55);vig(a,900,1200,.2);date(a,'31 декабря',t,1.7)
    S(ks+1.65,s31)
    def s32(a,t,p,d):
        q=eout(t/.35);cam(a,1.4+.06*p,540,980);B(a,'kitch');gen(a,900-340*q,960,.78,t,gx=.4,br=1.3,ang=-.5,m=spk('c84',1.25),mc=.6,pr=.75,ra=((330,430),(300,230)),rh='fist',la=((-330,440),(-230,560)),hold=lambda a:kef(a,330,150,.75,.1));a.pop();warm(a,.2);vig(a,900,1100,.45);dust(a,t)
    S(w('c84',0)-.3,s32)
    def box(a):rect(a,-190,430,380,270,(.76,.56,.34),12);rect(a,-30,430,60,270,(.90,.80,.60),6);a.ln([(-190,520),(190,520)],6,(.55,.38,.22))
    def s33(a,t,p,d):
        cam(a,1.35+.1*p,560,920);wdoor(a,'47');cour(a,800,880,.62,t,gx=-.7,br=.6,mc=1,m=spk('b81',1.2),la=((-300,470),(-170,600)),ra=((300,470),(170,600)),hold=box);lyo(a,290,950,.68,t,gx=.8,br=.5,mc=.4);a.pop();warm(a,.2);vig(a,900,1050,.45);dust(a,t)
    S(w('b81',0)-.25,s33)
    def s34(a,t,p,d):
        cam(a,2.0+.1*p,330,900);wdoor(a,'47');lyo(a,330,940,.72,t,gx=.2,gy=.7,op=.8,br=.2,ang=.3,mc=.7,m=spk('a87'),ra=((330,430),(130,330)),la=((-330,430),(-130,330)),hold=lambda a:slip(a,0,370,.36,.03,1));a.pop();warm(a,.15);vig(a,900,950,.45);dust(a,t)
    S(w('a87',0)-.2,s34)
    def s35(a,t,p,d):
        cam(a,2.0+.1*p,800,880);wdoor(a,'47');cour(a,800,900,.66,t,gx=-.7,br=.9,ang=-.8,mc=-.6,m=spk('b82',1.2),sw=1,la=((-330,430),(-260,220)),lh='open',ra=((330,430),(260,220)),rh='open');a.pop();warm(a,.15);vig(a,900,950,.45);dust(a,t)
    S(w('b82',0)-.2,s35)
    def s36(a,t,p,d):
        cam(a,2.5+.15*p,340,890);wdoor(a,'47');lyo(a,340,930,.72,t,gx=.3,br=.5 if t<.4 else .1,ang=.7,mc=1,m=spk('a88'),op=.85,hr=.05);a.pop();warm(a,.2);vig(a,880,900,.45);dust(a,t)
    S(w('a88',0)-.2,s36)
    kz=z('a88')+.35
    def s37(a,t,p,d):
        cam(a,1.02+.05*p,540,960);B(a,'desk');q=ease((t-.35)/.8);sx=math.cos(math.pi*q);y=760-80*math.sin(math.pi*q);slip(a,540,y,.98,-.015,sx,sx<0,clamp((t-1.2)/1.0));stamp(a,'КОНЕЦ',540,1300,1.15,t-2.7,(.30,.72,.40),sub='«Понятой». 8 серий');a.pop();warm(a,.2);a.glow(540,800,900,(1,.85,.55),.16);vig(a,950,1200,.45);dust(a,t)
    S(kz,s37)
    return C
def shakes8(w,z):return [(w('d81',0),16),(w('c81',0)-.1,18),(w('c83',0)-.1,22),(w('a85',0)+.14,28),(z('a85')+.3,14),(z('a88')+3.1,18)]
def snd(b,d,w,z,D):
    h=w('a85',0);kd=z('a85')+.12;ks=z('f84');kz=z('a88')+.35;kl=w('d84',0)-.12;L=w('d84',4)-.15-kl;wr=z('a84')+.25;km=z('c83')+.3;kp=z('d85')+.35
    c=[(0,'thud',2.4),(0,'boom',1.4),(b[2],'hit',1.),(b[2],'paper',1.4),(b[3],'heart',1.1,dict(d=d(3)+d(4),bpm=62)),(b[6],'paper',.9),(z('k81'),'whoosh',.9,dict(d=.9,lo=200,hi=1600)),(b[8]+.05,'ding',.6,dict(f=784)),(w('d83',4)-.1,'paper',1.7),(w('d83',4)+.1,'thud',1.2),(w('d83',6),'boom',1.)]
    c+=[(kl+.12+i*L/15,'paper',.9) for i in range(14)]+[(b[13],'paper',.8),(b[14],'boom',1.3),(kp,'paper',1.),(kp+.4,'paper',1.),(kp+.8,'paper',1.),(b[18] if 0 else w('c83',0)-.15,'hit',1.2),(w('c83',0)-.1,'boom',1.)]+[(km+i*.3,'paper',.9) for i in range(int((w('d87',0)-km)/.3))]+[(km+i*.5,'tick',.7,dict(d=.45)) for i in range(int((w('d87',0)-km)/.5))]
    c+=[(w('d87',3)-.1,'buzz',.5,dict(d=.5)),(w('d87',3),'boom',1.2),(w('f82',0)-.2,'phrase',.6,dict(ns=(293.7,277.2,261.6))),(w('a84',0)-.1,'pop',.8),(wr+.3,'scrib',2.6,dict(d=1.45)),(h-.9,'riser',.9,dict(d=.9)),(h,'thud',3.4),(h,'boom',2.),(h+.05,'clang',.5,dict(f=160)),(kd+1.3,'whoosh',1.2,dict(d=1.2,lo=300,hi=3500))]
    for i in range(4):c+=[(kd+.12+i*.16,'crash',.35),(kd+.12+i*.16,'paper',1.7)]
    c+=[(ks+.1,'whoosh',1.1,dict(d=1.3,lo=300,hi=3000)),(ks+.2,'paper',1.4),(ks+.5,'paper',1.2),(ks+.8,'paper',1.),(w('b81',0)-.55,'dingdong',.8),(w('a87',0)-.1,'paper',.9),(kz+.4,'paper',1.6),(kz+.7,'paper',1.2),(kz+1.2,'scrib',1.6,dict(d=1.)),(kz+2.72,'thud',3.),(kz+2.72,'boom',1.3)]
    s=[(0,w('g81',0)-.2,41.2,.6),(w('g81',0)-.2,w('k81',0)-.3,38.9,.35),(w('f81',0)-.2,w('d85',0)-.3,36.7,.4),(w('d87',3)-.1,w('a84',0)-.3,38.9,.5),(wr,h,49,.8)]
    return c,s,((w('k81',0)-.3,w('a83',0)-.3,.55),(w('d85',0)-.2,w('d86',0),.8),(km,w('d87',3)-.2,.9),(h+.3,w('c84',0)-.3,1.3),(kz+.3,D-.3,1.2)),((w('c82',0)-.2,w('k81',0)-.4,.7,.24),(w('c84',0)-.25,kz,.9,.21))
