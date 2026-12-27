from fx import *
RED=(1,.30,.22);AMB=(1,.80,.50);BLU=(.55,.66,1)
def mcf(k):
    if 'mc' in k:k['mc']=-k['mc']
    return k
def st(a,z=1.,x=540,y=900,r=0,f=0):cam(a,z,x,y,r);(Bb(a,'stair',f) if f else B(a,'stair'))
def fin(a,t,n=.45,vy=850,vr=1050,va=.6,d=.45):night(a,n);vig(a,vy,vr,va);dust(a,t,al=d)
def ch(a,x,y,k,t,red=1.,**kw):
    d=dict(glow=1.1*red,clip_=False);d.update(kw);e=(1,.50-.1*red,.38);e=mix((.52,.60,.66),e,red)
    shad(a,x,y+1530*k,330*k,al=.6);lit(a,lambda:chief(a,x,y,k,t=t,eyec=e,**mcf(dict(d))),x,300*k,RED if red>.4 else BLU,al=.5,side=1)
def lyo(a,x,y,k,t,s=-1,lc=AMB,**kw):shad(a,x,y+1200*k,260*k);lit(a,lambda:leha(a,x,y,k,t=t,**mcf(dict(kw))),x,230*k,lc,side=s)
def gen(a,x,y,k,t,s=1,lc=AMB,**kw):shad(a,x,y+1000*k,260*k);lit(a,lambda:gena(a,x,y,k,t=t,**mcf(dict(kw))),x,240*k,lc,side=s)
def pap(a,x,y,k,t,s=-1,lc=AMB,**kw):shad(a,x,y+1530*k,280*k);lit(a,lambda:papa_c(a,x,y,k,t=t,**mcf(dict(kw))),x,260*k,lc,side=s)
def genac(a,x,y,k,t,red=1.,hx=0,hy=0,hr=0,cy=0,cx=0,cr=0,cp=1,lc=RED,**kw):
    b=math.sin(t*2.1)*4;shad(a,x,y+1000*k,260*k)
    def f():
        gena(a,x,y,k,t=t,hx=hx,hy=hy,hr=hr,**mcf(dict(kw)));a.push(x+hx*k,y+(hy+b*1.4)*k,k,hr)
        if red>.05:
            for s in(-1,1):a.el(s*58,-14,46,50,(.12,.04,.06),9,OUT,a=red);a.el(s*58,-14,24,27,mix((.4,.1,.1),(1,.42,.30),red),0,a=red);a.el(s*58,-14,11,12,(1,.85,.75),0,a=red)
        if cp:cap(a,cx,-34+cy,.96,cr)
        a.pop()
    lit(a,f,x,240*k,lc,side=1)
    if red>.05:
        for s in(-1,1):a.glow(x+(hx+s*58)*k,y+(hy-14)*k,105*k,(1,.30,.2),.6*red)
def girlk(a,x,y,k,t,q=1,m=0,capon=True,**kw):
    d=dict(op=.8,skin=(.88,.82,.76) if capon else (.95,.76,.62),eyec=(.86,.92,1) if capon else (.35,.45,.55));d.update(kw)
    shad(a,x,y+1530*k,260*k);lit(a,lambda:officer(a,x,y,k,t=t,girl=True,wide=.88,m=m,mc=.3,clip_=False,hat=capon,la=((-380,520),(-150,600-60*q)),ra=((360,520),(150,600-60*q)),rh='fist',**d),x,230*k,BLU if capon else AMB,side=-1)
def order(a,x,y,k,r=0,back_=False,sx=1.,copy=0,sg=0.,thumb=1,strike=0.,hl=0,txt=1.,tiny=None,stampq=0):
    """приказ начальника, 900x1240; back_ = оборот"""
    a.push(x,y,k,r,kx=max(.02,abs(sx)))
    if copy:a.push(copy*300,-copy*70,1,.09*copy);rect(a,-450,-620,900,1240,(.90,.85,.72),11);text(a,'ПРИКАЗ',0,-470,104,shd(OUT,1),'PMono',.5,False);text(a,'Экземпляр № 2',0,-390,46,(.45,.4,.42),'PMono',.5,False);a.pop()
    rect(a,-436,-600,900,1240,(.05,.03,.08),0,.35);rect(a,-450,-620,900,1240,(.95,.90,.79) if not back_ else (.88,.82,.70),11);specks(a,-440,-610,440,610,90,21,(.5,.4,.3),.16)
    for i in range(4):a.ln([(-450+i*7,-300+i*260),(450,-290+i*262)],3,(.84,.78,.66))
    if not back_:
        text(a,'ПРИКАЗ',0,-470,110,OUT,'PMono',.5,False);text(a,'по службе, бессрочно',0,-400,44,(.4,.36,.38),'PMono',.5,False);a.ln([(-360,-350),(360,-350)],7)
        s='Всех отпустить.';n=int(len(s)*clamp(txt)+.5)
        if hl:c=a.c;c.save();c.set_operator(cairo.OPERATOR_MULTIPLY);a.col((1,.80,.30),.95);c.rectangle(-400,-240,800*hl,130);c.fill();c.restore()
        text(a,s[:n],-380 if tiny is None else -380,-140,108,(.74,.13,.13),'PHand',0,False)
        text(a,'Подпись:',-380,300,46,OUT,'PMono',0,False);a.ln([(-130,310),(380,310)],6)
        if tiny:
            text(a,tiny,-380,-60,40,(.25,.22,.26),'PMono',0,False)
            if strike>0:a.ln([(-392,-72),(-392+(len(tiny)*24+24)*strike,-76+6*math.sin(strike*9))],13,(.16,.24,.62))
        if sg>0:
            pts=[(-110+i*11,290+40*math.sin(i*1.05)*math.exp(-i*.03)+8*math.sin(i*.4)) for i in range(40)];a.ln(pts[:max(2,int(40*sg))],10,(.16,.24,.62),True)
        if stampq>0:
            q=back(stampq);a.push(50,95,1.02*(2.2-1.2*min(1,q)) if stampq<1 else 1.02,-.07);b_=(.13,.25,.66);a.sh([(-390,-74),(390,-74),(390,80),(-390,80)],None,12,False,stroke=b_);text(a,'ИСПРАВЛЕННОМУ',0,-6,72,b_,'PRubik',.5,False);text(a,'ВЕРИТЬ',0,62,66,b_,'PRubik',.5,False);a.pop()
    else:
        text(a,'(оборот)',0,-490,46,(.45,.4,.42),'PMono',.5,False)
        L=('Должность','начальника','переходит к','подписавшему.','Навсегда.');tot=0
        for i,s in enumerate(L):
            n=int(clamp((txt*52-tot)/len(s))*len(s)+.5);tot+=len(s)
            if n:text(a,s[:n],-370,-330+i*150,108 if i<4 else 130,(.74,.13,.13) if i==4 else (.20,.12,.18),'PHand',0,False)
    if thumb:
        g=(.62,.60,.62);a.push(400,560,1,-.5);limb(a,[(70,60),(420,420)],150,COAT,12,shd(COAT,.7),False);a.sh([(-150,-52),(-60,-70),(120,-46),(180,90),(-10,86),(-140,40)],g,12,True);a.sh([(-146,-34),(-92,-50),(-84,18),(-136,22)],shd(g,1.25),7,True);a.pop()
    a.pop()
def rows(a,t,q=1.,off=0.,ys=((560,.36,7),(660,.46,5))):
    r=R(2)
    for row,(yy,k,nn) in enumerate(ys):
        for i in range(nn):
            x=540+(i-(nn-1)/2)*(1240/nn)+(row%2)*30;officer(a,x,yy,k,t=t+i*.7+row,op=.8*(1-off)+.12,glow=.6*(1-off),mc=.5,clip_=False,la=((-380,520),(-150,600-140*q)),ra=((360,520),(150,600-140*q)),rh='fist');clipb(a,x,yy+(560-140*q)*k,1.05*k,r.uniform(-.08,.08))
def whip(a,t,d=.22):
    if t<d:
        for i in range(26):y=(i*137)%1920;a.ln([(-50,y),(1130,y+20)],14,(.9,.85,.8),a=.28*(1-t/d))
def cuts5(n,w,z):
    C=[];S=lambda t,f:C.append((t,f))
    def s0(a,t,p,d):
        st(a,1.75+.55*ease(p),540,760-60*p,f=5);ch(a,540,650,.70,t,m=spk('f51'),mc=.4);fin(a,t,.5,760,900,.75);a.glow(540,900,800,(1,.2,.12),.16+.05*math.sin(t*5));date(a,'14 декабря, 01:00',t,2.8)
    S(0,s0)
    def s1(a,t,p,d):
        st(a,2.35+.2*p,520,880,f=6);pap(a,850,770,.62,t,gx=-.4,br=.6,mc=-.4);lyo(a,480,926,.68,t,gx=.6,gy=-.5,br=.9,mc=-.7,sw=1,lc=RED,s=1);fin(a,t,.4)
    S(w('f51',5)+.35,s1)
    def s2(a,t,p,d):
        q=eout(t/.4);st(a,1.65+.1*p,560,860,f=5);lyo(a,820,950,.64,t,gx=-.8,br=.5,mc=-.5);pap(a,440-60*(1-q),760,.66,t,gx=.8,br=.2,ang=.9,mc=-.6,m=spk('g51'),ra=((380,420),(560,330)),rh='open',hr=.04);fin(a,t,.35)
    S(w('g51',0)-.2,s2)
    k3=w('f52',4)-.15
    def s3(a,t,p,d):
        q=ease((T0()-k3)/.5);st(a,1.02+.10*p,540,900);rows(a,t,q);ch(a,540,640,.66,t,m=spk('f52'),mc=.6,la=((-430,460),(-620,300)),ra=((430,460),(620,300)),lh='open',rh='open');night(a,.5);fog(a,t,1250,.35,(.6,.5,.7));vig(a,820,1100,.65);dust(a,t)
    S(w('f52',0)-.2,s3)
    def s4(a,t,p,d):
        st(a,2.25+.25*p,540,840,f=6);girlk(a,540,800,.64,t,m=spk('k51'),hr=.05*p,hy=8*p);fin(a,t,.42);a.glow(540,840,500,(.6,.75,1),.12)
    S(w('k51',0)-.2,s4)
    def s5(a,t,p,d):
        grad(a,(.05,.05,.14),(.13,.13,.28));cam(a,1.05+.25*p,540,900);house(a,-160,2100,1400,2200,(.13,.13,.24),.0,4)
        rect(a,330,560,420,560,(.98,.76,.40),18);g=cairo.RadialGradient(540,840,30,540,840,420);g.add_color_stop_rgba(0,1,.95,.75,.8);g.add_color_stop_rgba(1,1,.8,.4,0);a.c.set_source(g);a.c.paint()
        a.sh([(470,1115),(476,960),(500,910),(580,910),(604,960),(612,1115)],(.36,.20,.20),0,True);a.el(540,868,52,58,(.36,.20,.20),0);a.el(540,812,32,24,(.36,.20,.20),0);a.ln([(604,1010),(652,960),(646+14*math.sin(t*5),880)],20,(.36,.20,.20));[rect(a,q,560,16,560,(.78,.62,.44),7) for q in(532,)];rect(a,330,730,420,16,(.78,.62,.44),7)
        a.sh([(330,560),(430,560),(400,800),(330,1000)],(.86,.42,.34),8,True);a.sh([(750,560),(650,560),(680,800),(750,1000)],(.86,.42,.34),8,True);a.pop();snow(a,t,70,.85);a.glow(540,840,800,(1,.75,.35),.5);vig(a,860,900,.7);text(a,'1986',540,420,120,(1,.92,.75),'PRubik',.5,False,alpha=clamp(t/.4))
    S(w('k51',3)-.1,s5)
    def s6(a,t,p,d):
        st(a,2.0+.12*p,500,880,f=5);lyo(a,480,926,.68,t,gx=.7,gy=-.35,br=-.5,ang=1.1,op=.72,mc=-.5,m=spk('a51'),hr=-.05,s=1);fin(a,t,.38)
    S(w('a51',0)-.2,s6)
    def s7(a,t,p,d):
        q=eout(t/.45);st(a,1.25,540,900,f=9);ch(a,540,560,.60,t,m=spk('f53'),op=.8);night(a,.5);a.pop();cam(a,1.,540,960);order(a,540+30*(1-q),1240+500*(1-q),.72*q+.1,.05-.1*q);a.pop();vig(a,1000,1100,.5);dust(a,t)
    S(w('f53',0)-.3,s7)
    def s8(a,t,p,d):
        cam(a,1.12+.1*p,540,900);B(a,'desk');order(a,540,960,.95,-.015,hl=ease((t-.15)/.6));a.pop();warm(a,.2);vig(a,900,1100,.55);dust(a,t)
    S(w('a52',0)-.35,s8)
    def s9(a,t,p,d):
        q=ease(t/1.7);fill(a,(.90,.85,.74));cam(a,1.9,540,1200-0*q);order(a,540,880-90*q,1.,0,thumb=0);a.pop();c=a.c;c.push_group();a.col((.05,.03,.08),.62);c.paint();c.set_operator(cairo.OPERATOR_CLEAR);gx=540+150*math.sin(t*1.9);gy=880
        c.save();c.translate(gx,gy);c.scale(400,370);c.new_sub_path();c.arc(0,0,1,0,7);c.restore();c.fill();c.pop_group_to_source();c.paint();a.el(gx,gy,400,370,None,40,OUT);a.ln([(gx-280,gy-210),(gx-170,gy-300)],24,(1,1,1),a=.55);a.ln([(gx+400,gy-20),(gx+800,gy+60)],44)
    S(w('a52',4)-.1,s9)
    def s10(a,t,p,d):
        st(a,2.6+.15*p,540,740,f=6);ch(a,540,650,.70,t,m=spk('f54'),mc=1.1,hr=.05);fin(a,t,.5,760,850,.75)
    S(w('f54',0)-.25,s10)
    def s11(a,t,p,d):
        q=back(t/.3);st(a,1.5,560,960,f=4);lyo(a,250,940,.62,t,gx=.8,br=-.2,ang=.6,mc=-.5,s=1);gen(a,1100-370*q,985,.70,t,gx=-.7,br=.9,m=spk('c51'),mc=1,la=((-340,420),(-500,300)),lh='open',ra=((330,420),(250,250)),rh='open',s=1,soot=1);fin(a,t,.25)
    S(w('c51',0)-.2,s11)
    def s12(a,t,p,d):
        st(a,2.7+.5*p,520,890,f=8);lyo(a,520,926,.70,t,gx=.25,gy=.2,br=-.6,ang=1.2,op=.62,mc=-.4,m=spk('a53'),s=1);fin(a,t,.42,880,850,.7)
    S(w('a53',0)-.15,s12)
    def s13(a,t,p,d):
        st(a,2.1+.15*p,480,820,f=6);pap(a,470,760,.70,t,gx=.75,gy=.3,br=.1,ang=.7,op=.85,mc=-.4,m=spk('g52'));fin(a,t,.35)
    S(w('g52',0)-.2,s13)
    def s14(a,t,p,d):
        cam(a,2.0+1.1*ease(p),880,1450);B(a,'desk');order(a,540,960,.95,0);a.pop();night(a,.3);vig(a,960,800,.75);a.glow(620,1000,500,(1,.25,.15),.2+.15*math.sin(t*9))
    S(w('g52',4)-.05,s14)
    def s15(a,t,p,d):
        st(a,slam(t,1.9,2.3)+.1*p,480,900,f=6);lyo(a,460,926,.68,t,gx=.7,gy=-.3,ang=1.2,br=.1,mc=-.3,m=spk('a54',1.2),ra=((330,420),(560,330)),rh='point',s=1);fin(a,t,.3)
    S(w('a54',0)-.12,s15)
    def s16(a,t,p,d):
        q=ease(t/.9);st(a,2.9+.2*p,540,700,f=8);ch(a,540,650,.70,t,red=1-.55*q,op=1-.35*q,mc=-1,hy=14*q);fin(a,t,.55,760,800,.8)
    S(z('a54')+.15,s16)
    fl=w('a55',0)-.75
    def s17(a,t,p,d):
        T=T0();q=clamp((T-fl)/.55);sx=math.cos(math.pi*q);tx=clamp((T-w('a55',0)+.1)/(w('a55',5)-w('a55',0)+.1));cam(a,1.02+.14*p,540,960,.0);B(a,'desk');order(a,540,960,.98,.02*math.sin(t*2),back_=sx<0,sx=sx,thumb=0,txt=tx if sx<0 else 1);a.pop();mul(a,(1,.72,.62),.35*tx);vig(a,960,1100,.6);dust(a,t)
    S(fl,s17)
    def s18(a,t,p,d):
        q=ease(t/1.6);st(a,2.3+.2*p,540,760,f=7);ch(a,540,650,.70,t,red=.45*(1-q),op=.62,mc=-1.1,m=spk('f55'),hy=22,hr=.07);fin(a,t,.6,780,880,.75);a.glow(540,900,600,(.5,.6,1),.12)
    S(w('f55',0)-.25,s18)
    def s19(a,t,p,d):
        st(a,1.9+.1*p,500,900,f=5);pap(a,800,770,.62,t,gx=-.6,br=.3,mc=.2);lyo(a,440,926,.68,t,gx=.6,gy=-.3,ang=.9,mc=-.2,m=spk('a56'),ra=((320,440),(120,500)),la=((-320,440),(-110,520)),s=1);fin(a,t,.3)
    S(w('a56',0)-.2,s19)
    kb=w('f56',2)-.15
    def s20(a,t,p,d):
        st(a,1.95+.1*p,540,800,f=6);ch(a,540,650,.70,t,m=spk('f56'),mc=.2,red=.4+.6*p);fin(a,t,.5,780,900,.72)
    S(w('f56',0)-.2,s20)
    def s21(a,t,p,d):
        q=ease((T0()-w('f56',4)+.1)/.9);cam(a,.86,600,930);B(a,'desk');order(a,540-90*q,960,.92,-.03*q,copy=q);a.pop();night(a,.25);vig(a,960,1100,.6);dust(a,t)
    S(kb+.55,s21)
    def s22(a,t,p,d):
        st(a,slam(t,1.7,2.4,.2),500+20*math.sin(t*3),890,f=7);lyo(a,500,926,.70,t,gx=-.9,br=1,pr=.75,mc=-.8,m=spk('a57',1.3),sw=1,hr=-.08,s=1);fin(a,t,.3);whip(a,t)
    S(w('a57',0)-.2,s22)
    def s23(a,t,p,d):
        st(a,1.45+.35*ease(p),540,1020,f=5);gen(a,540,985,.76,t,gx=.1+.5*math.sin(t*3),gy=.2,br=1.1,m=spk('c52'),mc=-1,sw=1,soot=1,pr=.8,ra=((330,440),(330,230)),rh='pen',la=((-330,440),(-250,560)),hold=lambda a:order(a,-330,470,.34,-.12,sg=1,thumb=0));fin(a,t,.3,1000,1050,.6)
    S(w('c52',0)-.25,s23)
    def s24(a,t,p,d):
        q=ease((t-.3)/1.0);u=clamp((T0()-z('f57')+.05)/.5);st(a,2.1-.35*u,540,780-140*u,f=6)
        sk=mix((.62,.60,.62),(.90,.72,.60),q);shad(a,540,1660,240);lit(a,lambda:oldc(a,540,650,.70,t,sk,m=spk('f57'),op=.35+.4*q,mc=.6),540,200,mix(RED,AMB,q),side=1)
        cap(a,540+60*u,690-620*u*u,.80,-.9*u);fin(a,t,.45*(1-q)+.15,800,950,.65);a.glow(540,900,700,(1,.8,.5),.25*q)
    S(w('f57',0)-.35,s24)
    def s25(a,t,p,d):
        q=clamp(t/.55);st(a,1.6,540,880,f=6);gen(a,540,985,.76,t,gx=0,gy=-1,br=1.2,mc=-1,sw=1,soot=1,pr=.7);yy=-60+1020*q**2;cap(a,540,yy,.73,(1-q)*3.)
        fin(a,t,.35)
        if q>=1 and t<.72:a.col((1,.25,.15),.5*(1-(t-.55)/.17));a.c.paint()
    kc=w('f58',0)-1.05;S(max(z('f57')+.5,kc),s25)
    def s26(a,t,p,d):
        T=T0();i=(T>w('f58',1)-.08)+(T>w('f58',2)-.08);Z=(1.7,2.2,2.95)[i];st(a,Z+.05*p,540,960+(0,20,50)[i]*0,f=(4,6,9)[i]);genac(a,540,985,.76,t,red=clamp(t/.25),m=spk('f58',1.2),mc=-1,gy=0,br=-1,ang=1.2,hy=-6,soot=1);night(a,.55);mul(a,(1,.6,.6),.45);vig(a,960,850,.8);a.glow(540,960,900,(1,.15,.1),.3);dust(a,t,col=(1,.4,.3))
    S(w('f58',0)-.3,s26)
    S(z('f58')+.35,lambda a,t,p,d:(fill(a,(.03,.025,.06)),a.glow(540,860,700,(1,.2,.1),.25),stamp(a,'ПОДПИСАНО',540,860,.95,t-.08,sub='Серия 6: врио')))
    return C
def shakes5(w,z):return [(w('f58',0)-1.05+.55,26),(w('f58',0),14),(w('f58',1),16),(w('f58',2),22),(z('f58')+.45,22),(w('a57',0)-.1,12)]
def oldc(a,x,y,k,t,sk=(.90,.72,.60),m=0,op=.75,mc=.3,hy=0,hr=0,hx=0,la=((-400,560),(-200,660)),ra=((400,560),(200,660)),lh='fist',rh='fist',gx=0,gy=0,br=.2,tear=0,legs_=True,cc=(.30,.31,.38)):
    a.push(x,y,k);b=math.sin(t*1.6)*3;a.push(0,b);body_u(a,la,ra,lh,rh,False,skin=sk,coat=cc,legs_=legs_);a.pop();gr=(.86,.85,.84);head_l(a,hx,hy+62+b,1.02,hr,skin=sk,hair=gr,glasses=False,stub=False,m=0,mc=mc,op=op,gx=gx,gy=gy,br=br,tear=tear)
    a.push(hx,hy+62+b,1.02,hr)
    for s in(-1,1):a.ln([(s*30,-78),(s*70,-86),(s*104,-70)],20,shd(gr,.85),True);a.ln([(s*108,-8),(s*128,6)],5,shd(sk,.6));a.ln([(s*104,8),(s*122,26)],5,shd(sk,.6))
    mouth(a,0,126,50,m,-mc);a.sh([(0,58),(-60,54),(-130,100),(-160,170),(-80,128),(0,104),(80,128),(160,170),(130,100),(60,54)],gr,10,True);a.pop();a.pop()
