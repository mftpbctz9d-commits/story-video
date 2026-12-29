from sh6 import *
PALE=(.70,.74,.78);INKBL=(.16,.24,.62)
def deye(a,x,y,k,hx,hy,hr,t,ex,ey,red=1.,b=0,cy=-34,ck=.96):
    a.push(x+hx*k,y+(hy+b)*k,k,hr)
    for s in(-1,1):a.el(s*ex,ey,46,50,(.12,.04,.06),9,OUT,a=red);a.el(s*ex,ey,24,27,mix((.4,.1,.1),(1,.42,.30),red),0,a=red);a.el(s*ex,ey,11,12,(1,.85,.75),0,a=red)
    cap(a,0,cy,ck);a.pop()
def lyd(a,x,y,k,t,hr=0,lc=RED,red=1.,**kw):
    """подпись Лёхи"""
    b=math.sin(t*2.3)*5.6;shad(a,x,y+1200*k,260*k)
    def f():
        leha(a,x,y,k,t=t,hr=hr,**mcf(dict(dict(skin=PALE,card=COAT,tee=(.30,.32,.40),shirt='ПОДПИСЬ|№ 2'),**kw)));deye(a,x,y,k,0,0,hr,t,69,-28,red,b,-24,.98)
    lit(a,f,x,230*k,lc,side=1)
    for s in(-1,1):a.glow(x+s*68*k,y-28*k,110*k,(1,.30,.2),.6*red)
def ned(a,x,y,k,t,kind='zina',lc=RED,**kw):
    b=math.sin(t*1.9+x)*5.6;shad(a,x,y+1000*k,260*k)
    def f():neigh(a,x,y,k,t=t,kind=kind,pale=.85,**mcf(dict(kw)));deye(a,x,y,k,0,0,0,t,60,-16,1,b,-40,.9)
    lit(a,f,x,230*k,lc,side=1)
    for s in(-1,1):a.glow(x+s*60*k,y-16*k,100*k,(1,.30,.2),.55)
def nei(a,x,y,k,t,kind,**kw):shad(a,x,y+1000*k,260*k);lit(a,lambda:neigh(a,x,y,k,t=t,kind=kind,**mcf(dict(kw))),x,230*k,AMB,side=-1)
def paper(a,fn,y0,t,x0=-300,x1=1400,al=.86):
    """fn ниже y0 (и между x0,x1) превращается в бумагу"""
    c=a.c;c.push_group();fn();c.save();c.set_operator(cairo.OPERATOR_ATOP);n=26;P=[(x0+(x1-x0)*i/n,y0+(26 if i%2 else -10)+8*math.sin(t*5+i*1.7)) for i in range(n+1)]
    c.new_path();c.move_to(x0,2600)
    for q in P:c.line_to(*q)
    c.line_to(x1,2600);c.close_path();c.set_source_rgba(.94,.90,.80,al);c.fill_preserve();c.clip();r=R(12)
    for i in range(46):
        Y=y0+40+i*30;c.set_line_width(7);c.set_source_rgba(.40,.36,.40,.55);X=x0+20
        while X<x1:l=r.uniform(26,96);c.move_to(X,Y);c.line_to(min(x1,X+l),Y);c.stroke();X+=l+20
    c.restore();c.save();c.set_operator(cairo.OPERATOR_ATOP);c.new_path()
    for i,q in enumerate(P):(c.line_to if i else c.move_to)(*q)
    c.set_line_width(9);c.set_source_rgba(1,.98,.9,1);c.stroke();c.restore();c.pop_group_to_source();c.paint()
def scraps(a,t,n=16,x=540,y=1100,w=460,seed=3,up=260):
    r=R(seed)
    for i in range(n):
        u=(t*r.uniform(.25,.5)+r.random())%1;X=x+r.uniform(-w,w)+60*math.sin(t*2+i);Y=y+300-u*(up+500);a.push(X,Y,r.uniform(.35,.8),t*r.uniform(-3,3)+i);a.sh([(-34,-24),(30,-30),(36,22),(-28,28)],(.95,.91,.81),6,False,a=1);a.ln([(-18,-6),(18,-8)],5,(.5,.45,.5));a.ln([(-18,8),(10,7)],5,(.5,.45,.5));a.pop()
def obr(a,x,y,k,r=0,sx=1.,txt=1.,sg=1.):
    """оборот приказа"""
    a.push(x,y,k,r,kx=max(.02,abs(sx)));rect(a,-436,-600,900,1240,(.05,.03,.08),0,.35);rect(a,-450,-620,900,1240,(.88,.82,.70),11);specks(a,-440,-610,440,610,90,22,(.5,.4,.3),.16)
    text(a,'(оборот)',0,-490,46,(.45,.4,.42),'PMono',.5,False);L=('На','освободившиеся','места назначить','всех, кто','согласен.');tot=0
    for i,s in enumerate(L):
        n=int(clamp((txt*50-tot)/len(s))*len(s)+.5);tot+=len(s)
        if n:text(a,s[:n],-390,-350+i*132,100,(.74,.13,.13) if i==4 else (.20,.12,.18),'PHand',0,False)
    text(a,'Подпись:',-380,430,46,OUT,'PMono',0,False);a.ln([(-130,440),(380,440)],6)
    if sg>0:
        s='Алексей';text(a,s[:max(1,int(7*sg+.5))],-110,424,104,INKBL,'PHand',0,False)
    a.pop()
def cnt(a,t,p,n):
    fill(a,(.10,.05,.10));a.glow(540,860,900,(1,.15,.1),.35);r=R(4);k=int(n/14)
    for i in range(k+1):
        x,y,g=r.uniform(120,960),r.uniform(230,1260),r.uniform(-.25,.25);q=back((n/14-i)/1.2);a.push(x,y,.72*(1.5-.5*q),g);a.sh([(-220,-52),(220,-52),(220,52),(-220,52)],mix((.62,.10,.12),(.86,.16,.16),r.random()),10,False);text(a,'Согласен ✓',0,20,56,(1,1,1),'PRubik',.5,False);a.pop()
    a.push(540,900,1+.05*math.sin(t*30));rect(a,-250,-170,500,300,(.96,.92,.82),14);text(a,str(int(n)),0,72,240,(.76,.12,.12),'PRubik',.5,False);a.pop();vig(a,860,1100,.5)
def wdoor(a,num='48',warmth=False):B(a,'wall');door(a,560,300,480,1130,num,True,warmth)
def cuts7(n,w,z):
    C=[];S=lambda t,f:C.append((t,f))
    def s0(a,t,p,d):
        cam(a,1.12+.5*ease(p),660,900);wdoor(a);a.glow(800,800,700,(1,.15,.1),.5);genac(a,800,840,.62,t,m=spk('f71',1.2),mc=-1,br=-.8,ang=1.1,skin=PALE,la=((-330,430),(-120,480)),ra=((330,430),(120,480)));clipb(a,800,840+470*.62,.62);a.pop();night(a,.35);vig(a,850,1000,.65);dust(a,t);date(a,'15 декабря, 00:00',t,2.3)
    S(0,s0)
    def s1(a,t,p,d):
        cam(a,slam(t,2.1,2.6)+.1*p,340,900);wdoor(a);gen(a,340,960,.76,t,s=1,lc=RED,m=spk('c71',1.3),br=1.5,ang=-.7,pr=.65,gx=.8,sw=1,hr=.03*math.sin(t*30),la=((-330,430),(-260,130)),lh='open',ra=((330,430),(260,130)),rh='open');a.pop();night(a,.15);vig(a,900,950,.5);dust(a,t)
    S(w('c71',0)-.25,s1)
    def s2(a,t,p,d):
        cam(a,1.9+.1*p,480,900);Bb(a,'kitch',7);lyo(a,470,910,.70,t,gx=.5,br=.7,ang=-.3,mc=-.2,m=spk('a71'),ra=((330,400),(200,60)),rh='fist',hold=lambda a:phone(a,215,20,.17,lambda a:None,.25));a.pop();night(a,.3);vig(a,880,950,.55);dust(a,t)
    S(w('a71',0)-.2,s2)
    def s3(a,t,p,d):
        T=T0();q=T>w('c72',2)-.1;v=T>w('c72',5)-.05;cam(a,1.05+(.12 if q else 0)+(.14 if v else 0),540,980);wdoor(a);a.glow(800,800,600,(1,.15,.1),.4);genac(a,800,880,.60,t,mc=-1,br=-.8,ang=1,skin=PALE,hr=.08*math.sin(t*3));gen(a,300,960,.70,t,s=1,lc=RED,m=spk('c72',1.25),gx=(-.9 if q and not v else .9),gy=0 if not v else -.4,br=1.3,ang=-.8,pr=.7,sw=1,ra=((330,430),(480,330)) if not q else ((330,400),(330,120)),rh='point' if not q else 'open',la=((-330,430),(-200,560)) if not q else ((-330,400),(-330,120)),lh='open');a.pop();night(a,.25);vig(a,900,1100,.5);dust(a,t)
    S(w('c72',0)-.2,s3)
    def s4(a,t,p,d):
        cam(a,2.5+.35*p,800,860);wdoor(a);a.glow(800,800,600,(1,.15,.1),.45);genac(a,800,860,.66,t,m=spk('f72',1.1),mc=-1,br=-.8,ang=1.1,skin=PALE,hr=.05*math.sin(t*1.5));a.pop();night(a,.3);vig(a,900,900,.65)
    S(w('f72',0)-.25,s4)
    k4=w('f72',3)-.1
    S(k4,lambda a,t,p,d:(cam(a,1+.12*p,540,900),cnt(a,t,p,412*ease(min(1,t/(z('f72')-k4-.2)))),a.pop()))
    def s6(a,t,p,d):
        cam(a,2.4,330,890);wdoor(a);gen(a,330,960,.76,t,s=1,m=spk('c73',1.2),gx=.6,br=1.1,ang=-1.1,mc=-1,sw=1,hr=-.06,la=((-330,430),(-250,300)),lh='open',ra=((330,430),(250,300)),rh='open');a.pop();warm(a,.1);vig(a,900,950,.45);dust(a,t)
    S(w('c73',0)-.2,s6)
    def s7(a,t,p,d):
        q=eout(t/.3);st(a,1.6+.15*p,560,900,f=5);lyo(a,840,960,.62,t,gx=-.8,br=.6,mc=-.6);pap(a,420-160*(1-q),770,.66,t,gx=.6,br=.2,ang=.9,mc=-.6,m=spk('g71'),ra=((380,420),(540,320)),rh='open',hr=.03);fin(a,t,.32)
    S(w('g71',0)-.2,s7)
    def s8(a,t,p,d):
        st(a,2.6,480,890,f=8);lyo(a,480,926,.72,t,gx=-.6,br=.9,ang=-.4,mc=-.5,m=spk('a72'),pr=.8);fin(a,t,.28)
    S(w('a72',0)-.2,s8)
    def s9(a,t,p,d):
        cam(a,1.12,330+1050*ease(p),960);B(a,'corr')
        for i,kd in enumerate(('zina','guy','aunt','old')):a.glow(165+i*580,860,420,(1,.15,.1),.4);ned(a,165+i*580,930,.60,t+i,kd,mc=-.8,la=((-300,440),(-100,470)),ra=((300,440),(100,470)));clipb(a,165+i*580,930+460*.6,.58)
        a.pop();night(a,.45);vig(a,900,1100,.6);dust(a,t)
    S(w('g72',0)-.25,s9)
    kh=w('g73',5)-.15
    def s10(a,t,p,d):
        st(a,1.12+.08*p,540,1000,f=5);r=ease(p);genac(a,810,985,.66,t,red=1-.75*r,mc=-1+1.4*r,br=-.6*(1-r),ang=1-r,skin=mix(PALE,GSK,r),lc=mix(RED,AMB,r));paper(a,lambda:gena(a,280,985,.66,t=t,gx=.8,br=1,ang=-.6,mc=.8,pr=.75),1560-560*r,t);scraps(a,t,10,280,1100,240);fin(a,t,.3)
    S(w('g73',0)-.2,s10)
    def s11(a,t,p,d):
        st(a,1.9+.25*p,500,800,f=7);pap(a,500,770,.68,t,gx=.2,gy=.5*(p<.4),op=.75,br=.5,ang=-.6,mc=-.8,m=spk('g73'),lc=BLU);fin(a,t,.45)
    S(kh,s11)
    def s12(a,t,p,d):
        st(a,slam(t,1.8,2.15),520,920,f=6);lyo(a,500,930,.72,t,gx=-.4,br=1.2,ang=-.5,mc=-.8,m=spk('a73',1.25),pr=.8,sw=1,la=((-330,420),(-300,200)),lh='open',ra=((330,420),(300,200)),rh='open');fin(a,t,.28)
    S(w('a73',0)-.2,s12)
    def dz(a,t,q=1):
        ned(a,800,900,.62,t,'zina',mc=-1,br=-1,ang=1,la=((-300,440),(-260,470)),ra=((300,440),(200,560)))
    def s13(a,t,p,d):
        cam(a,1.25+.2*ease(p),560,930);wdoor(a,'50');a.glow(800,800,600,(1,.15,.1),.4);dz(a,t);nei(a,290,950,.66,t,'zina',gx=.9,br=.5,ang=-.4,mc=-.3,m=spk('d71',1.1),hr=.07,ra=((300,430),(200,300)),rh='open');a.pop();night(a,.25);vig(a,900,1100,.5);dust(a,t)
    S(w('d71',0)-.25,s13)
    def s14(a,t,p,d):
        st(a,1.7+.2*p,560,930,f=6);whip(a,t);lyo(a,480,935,.70,t,gx=.9,br=1.1,ang=.5,mc=-.8,m=spk('a74',1.35),ra=((340,380),(520,240)),rh='open',la=((-330,440),(-250,560)),sw=1,hr=.05);fin(a,t,.28)
    S(w('a74',0)-.2,s14)
    def s15(a,t,p,d):
        q=clamp((t-.35)/.75);cam(a,1.75+.15*p,320,940);wdoor(a,'50');paper(a,lambda:neigh(a,320,950,.72,t=t,kind='zina',gx=.3,gy=.6*(q<.4),br=1.2*q,mc=-.4*(1-q)+.7*q,m=.45*(q>.5),pr=1-.3*q,ra=((300,430),(120,480)),rh='pen',la=((-300,430),(-120,520)),hold=lambda a:clipb(a,0,560,.8)),1700-820*ease(q),t);q>0 and scraps(a,t,12,320,1000,260);a.pop();a.glow(320,900,700,(1,1,.9),.4*math.exp(-abs(t-.4)*7));night(a,.25);vig(a,920,950,.55)
    S(z('a74')+.18,s15)
    def s16(a,t,p,d):
        st(a,2.05+.2*p,560,900,f=7);sh=6*math.sin(t*38);paper(a,lambda:gena(a,480,960,.76,t=t,m=spk('c74',1.1),gx=.8,gy=.3,br=1.2,ang=-1,mc=1,pr=.7,hr=.08,ra=((330,400),(320+sh,130)),rh='open'),0,t,640,1000);scraps(a,t,8,730,900,120);fin(a,t,.2)
    S(w('c74',0)-.3,s16)
    def s17(a,t,p,d):
        st(a,1.75,540,900,f=5);q=ease((t-.5)/.6);a.glow(760,760,500,(1,.12,.08),.5*q)
        if q>0:lyd(a,790,860,.60,t,mc=-1,br=-.6) if q>.02 else None
        night(a,.75*(1-q)+.2);lyo(a,380,940,.72,t,gx=-.7,br=.7,ang=-.5,mc=-.5,m=spk('a75',.9),pr=.8);fin(a,t,.25)
    S(w('a75',0)-.2,s17)
    def s18(a,t,p,d):
        st(a,slam(t,1.9,2.5,.2)+.15*p,540,880,f=8);a.glow(540,800,800,(1,.12,.08),.35);lyd(a,540,926,.72,t,m=spk('f73',1.1),mc=-1,br=-.5,ang=.8,hr=.06*eout(t/.8));fin(a,t,.4)
    S(w('f73',0)-.15,s18)
    kp=w('f74',5)-.15
    def s19(a,t,p,d):
        st(a,1.6+.1*p,540,900,f=5);lyo(a,850,950,.62,t,gx=-.9,br=.8,mc=-.6,s=-1,lc=RED);T=T0();q=eout((T-kp)/.3);lyd(a,360,930,.70,t,m=spk('f74',1.1),mc=-1,ang=.8,br=-.5,ra=((330,430),(250,480-180*q)),rh='fist',hold=(lambda a:order(a,330,330-60*q,.30*max(.02,q),.08,thumb=0,tiny='кроме начальника',strike=1,sg=1,stampq=1)) if q>0 else None);fin(a,t,.35)
    S(w('f74',0)-.2,s19)
    def s20(a,t,p,d):
        st(a,2.5,480,890,f=8);lyo(a,480,926,.72,t,gx=.6,br=1.,ang=.2,mc=-.7,m=spk('a76',1.1),hr=-.05);fin(a,t,.28)
    S(w('a76',0)-.2,s20)
    def s21(a,t,p,d):
        st(a,1.9+.15*p,500,900,f=6);lyo(a,460,930,.72,t,gx=.8,br=.4,ang=1.1,mc=-.9,m=spk('a77',1.3),ra=((340,400),(430,240)),rh='point',sw=1);fin(a,t,.28)
    S(w('a77',0)-.2,s21)
    def s22(a,t,p,d):
        st(a,2.0+1.0*ease(p),540,900,f=8);a.glow(540,860,800,(1,.12,.08),.35);lyd(a,540,926,.72,t,m=spk('f75',1.1),mc=.5,br=-.3,ang=.8,hr=.10*ease(p));fin(a,t,.42)
    S(w('f75',0)-.2,s22)
    kf=z('f75')+.35
    def s23(a,t,p,d):
        T=T0();cam(a,1.02+.16*ease(p),540,940);B(a,'desk');q=ease((t-.45)/1.0);sx=math.cos(math.pi*q);y=940-90*math.sin(math.pi*q)
        if sx>0:order(a,540,y,.95,0,sx=sx,thumb=0,tiny='кроме начальника',strike=1,sg=1,stampq=1)
        else:obr(a,540,y,.95,0,sx,clamp((T-w('a78',0)+.25)/(z('a78')-w('a78',0))),0)
        a.pop();a.glow(540,900,900,(1,.12,.08),.3*q);vig(a,920,1150,.55);dust(a,t)
    S(kf,s23)
    def s24(a,t,p,d):
        st(a,1.7+.1*p,540,960,f=6);paper(a,lambda:gena(a,540,980,.74,t=t,m=spk('c75',1.),gx=-.5,gy=.2,br=1,ang=-1,mc=.9,pr=.75,ra=((330,430),(200,520)),la=((-330,430),(-200,520))),1230-60*p,t);scraps(a,t,10,540,1100,320);fin(a,t,.3)
    S(w('c75',0)-.2,s24)
    def s25(a,t,p,d):
        T=T0();q=clamp((T-w('a79',0)+.75)/.6);cam(a,1.75,540,1240);B(a,'desk');obr(a,540,940,.95,0,1,1,q);a.pop();a.glow(560,1000,600,(1,.12,.08),.25);vig(a,950,950,.6)
    S(z('c75')+.12,s25)
    def s26(a,t,p,d):
        st(a,2.7+.4*p,480,890,f=8);lyo(a,480,926,.72,t,gx=0,gy=.1,br=1.,ang=-1,mc=-1,m=spk('a79',.9),pr=.6,lc=RED,s=1);fin(a,t,.45)
    S(w('a79',0)-.15,s26)
    def s27(a,t,p,d):
        st(a,1.22+.12*ease(p),540,960,f=4);r=R(5)
        for i,(x,kd) in enumerate(((130,'guy'),(330,'aunt'),(750,'old'),(950,'zina'))):paper(a,lambda:neigh(a,x,850,.50,t=t+i,kind=kd,gx=(540-x)/420,gy=.2,br=-.7,ang=1.1,mc=.9),1080-40*(i%2),t+i)
        paper(a,lambda:gena(a,240,1010,.58,t=t,gx=.7,br=.8,ang=-1,mc=1),1210,t);lyo(a,560,1010,.62,t,gx=0,gy=-.2,br=1,ang=-1,mc=-1,pr=.65,sw=1,la=((-280,470),(-150,640)),ra=((280,470),(150,640)));scraps(a,t,16);fin(a,t,.42);a.glow(540,900,1000,(1,.12,.08),.15)
    S(z('a79')+.25,s27)
    S(z('a79')+1.75,lambda a,t,p,d:(fill(a,(.03,.025,.06)),a.glow(540,860,700,(1,.2,.1),.2),stamp(a,'НАЗНАЧЕН',540,860,1.,t-.08,sub='Дальше — финал. Читайте до конца.')))
    return C
def shakes7(w,z):return [(w('c71',0)-.1,18),(w('f72',3),14),(z('a74')+.5,18),(w('f73',0),22),(z('f75')+1.35,16),(z('a79')+1.85,22)]
def snd(b,d,w,z,D):
    k=w('f72',3)-.1;kf=z('f75')+.35
    c=[(0,'thud',2.6),(0,'boom',1.4),(0,'whoosh',.5,dict(d=1.8,lo=120,hi=700)),(b[1],'hit',1.1),(b[1],'whoosh',.8,dict(d=.35)),(b[2],'pop',.6),(b[3],'hit',.8),(w('c72',5)-.05,'boom',.8),(b[4],'boom',1.1),(z('f72')-.05,'boom',1.7),(z('f72')-.05,'thud',2.4),(b[6],'pop',.9),(b[7],'steps',1.1,dict(d=.6,p=.2)),(b[8],'pop',.5),(b[9],'boom',1.),(b[10],'heart',1.3,dict(d=d(10)+d(11),bpm=66)),(b[10],'burn',.35,dict(d=d(10))),(b[12],'hit',.9),(b[13],'phrase',.5,dict(ns=(293.7,349.2,277.2))),(b[14],'whoosh',1.2,dict(d=.35,lo=500,hi=4000)),(b[15],'scrib',2.0,dict(d=.4)),(b[15]+.4,'paper',1.8),(b[15]+.55,'paper',1.6),(b[15]+.4,'boom',1.4),(b[16]+.2,'paper',1.1),(w('c74',6),'paper',1.4),(b[17]+.4,'riser',1.,dict(d=d(17)-.4)),(b[18],'crash',.9),(b[18],'boom',1.7),(b[19],'heart',1.2,dict(d=d(19)+d(20),bpm=78)),(w('f74',5)-.1,'paper',1.4),(b[21],'hit',.9),(b[22],'phrase',.7,dict(ns=(293.7,277.2,261.6,220))),(kf-.3,'riser',.8,dict(d=.75)),(kf+.45,'paper',1.8),(kf+.8,'paper',1.4),(kf+1.05,'thud',2.4),(kf+1.05,'boom',1.6),(w('a78',0),'scrib',1.1,dict(d=z('a78')-w('a78',0))),(w('a78',6),'boom',1.4),(b[25],'scrib',2.,dict(d=.6)),(b[26],'boom',1.8),(b[26],'heart',1.4,dict(d=d(26)+d(27),bpm=58)),(b[28]-.6,'riser',.9,dict(d=.65)),(b[28]+.08,'thud',2.8),(b[28]+.08,'boom',1.7)]+[(k+i*.16,'pop',.8) for i in range(int((z('f72')-k)/.16))]+[(b[9]+i*.55,'thud',1.) for i in range(4)]
    s=[(0,b[4],46.25,.6),(b[4],b[6],41.2,.75),(b[7],b[12],38.9,.35),(b[14],b[16],49,.8),(b[17],b[21],36.7,.4),(b[21],b[22],41.2,.6),(b[22],b[24],34.6,.35),(b[24],b[28]-.05,41.2,.5)]
    return c,s,(),((b[12],b[14],.9,.22),)
