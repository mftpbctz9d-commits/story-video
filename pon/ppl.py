from art import *
import art,random
OUT=(.10,.065,.085);art.INK=OUT
def shd(c,k=.72):return (c[0]*k,c[1]*k*.96,c[2]*k*1.04)
def stroke(a,pts,w,col,cap=1,bend=False):
    c=a.c;c.save();c.new_path();c.set_line_join(1);c.set_line_cap(cap);c.move_to(*pts[0])
    if bend and len(pts)==3:
        S,E,H=pts;t=.42;p=(S[0]+(E[0]-S[0])*(1-t),S[1]+(E[1]-S[1])*(1-t));q=(E[0]+(H[0]-E[0])*t,E[1]+(H[1]-E[1])*t);c.line_to(*p);c.curve_to(E[0],E[1],E[0],E[1],*q);c.line_to(*H)
    else:
        for p in pts[1:]:c.line_to(*p)
    c.set_line_width(w);c.set_source_rgb(*col);c.stroke();c.restore()
def limb(a,pts,w,col,ow=11,sh=None,bend=True):
    stroke(a,pts,w+ow*2,OUT,1,bend);stroke(a,pts,w,col,1,bend)
    if sh:c=a.c;c.save();q=[(x+w*.27,y+w*.16) for x,y in pts];stroke(a,q,w*.36,sh,1,bend);c.restore()
def eye(a,x,y,rx,ry,op=1.,gx=0.,gy=0.,iris=(.28,.36,.25),skin=(.93,.70,.52),white=(.97,.95,.90),gl=9,pr=1.):
    c=a.c;a.el(x,y,rx,ry,white,0);c.save();a.path([(x+math.cos(t)*rx,y+math.sin(t)*ry) for t in [i*math.pi/6 for i in range(12)]],True,True,False);c.clip()
    r=rx*.44*pr;ix,iy=x+gx*rx*.5,y+gy*ry*.48;a.col(iris);c.arc(ix,iy,r,0,7);c.fill();a.col(OUT);c.arc(ix,iy,r*.62,0,7);c.fill();a.col((1,1,1));c.arc(ix-r*.3,iy-r*.35,r*.24,0,7);c.fill()
    if op<1:
        yy=y-ry+2*ry*(1-op);a.col(skin);c.rectangle(x-rx*1.2,y-ry*1.2,rx*2.4,yy-y+ry*1.2);c.fill();a.ln([(x-rx*1.1,yy),(x+rx*1.1,yy)],8,OUT)
    c.restore();a.el(x,y,rx,ry,None,gl,OUT)
def mouth(a,x,y,w,op=0.,curve=0.,teeth=True,th=9):
    if op<.08:
        a.ln([(x-w,y+curve*12),(x-w*.4,y-curve*8),(x+w*.4,y-curve*8),(x+w,y+curve*12)],th,OUT,True);a.ln([(x-w-5,y+curve*12-9),(x-w+4,y+curve*12+9)],th*.7);a.ln([(x+w+5,y+curve*12-9),(x+w-4,y+curve*12+9)],th*.7);return
    h=w*(.35+1.1*op);W_=w*(1.05-.25*op);pts=[(x-W_,y-h*.25+curve*8),(x-W_*.4,y-h*.42),(x+W_*.4,y-h*.42),(x+W_,y-h*.25+curve*8),(x+W_*.62,y+h*.5),(x,y+h*.66),(x-W_*.62,y+h*.5)]
    a.path(pts,True,True);c=a.c;a.col((.30,.06,.09));c.fill_preserve();c.save();c.clip()
    if teeth:a.col((.96,.94,.88));c.rectangle(x-w*1.2,y-h*.6,w*2.4,h*.36);c.fill()
    a.col((.80,.30,.30));c.arc(x,y+h*.72,w*.55,0,7);c.fill();c.restore();a.path(pts,True,True);a.lw(th);a.col(OUT);c.stroke()
def sweat(a,x,y,s=1.):a.sh([(x,y-34*s),(x+16*s,y+4*s),(x,y+22*s),(x-16*s,y+4*s)],(.78,.88,.93),6,True)
def fist(a,x,y,r,col,k=1.,flip=1,kind='fist'):
    """hand centred on x,y; r = direction of the forearm"""
    a.push(x,y,k,r);c=a.c
    if kind=='open':
        for i,(dx,dy) in enumerate(((58,-46),(74,-18),(74,12),(60,38))):limb(a,[(14,dy*.6*flip),(dx+10,dy*flip)],21,col,7,bend=False)
        limb(a,[(4,-26*flip),(26,-70*flip)],21,col,7,bend=False);a.sh([(-14,-34),(26,-36),(40,0),(26,36),(-14,34)],col,0,True)
    elif kind=='point':
        limb(a,[(20,-18*flip),(96,-24*flip)],22,col,7,bend=False);a.sh([(-18,-34),(34,-38),(50,-8),(48,30),(10,42),(-18,34)],col,8,True);a.ln([(20,4*flip),(46,6*flip)],6);a.ln([(16,22*flip),(42,24*flip)],6)
    elif kind=='pen':
        limb(a,[(60,-70*flip),(22,60*flip)],13,(.20,.30,.62),6,bend=False);a.sh([(-18,-36),(38,-38),(56,-6),(46,32),(8,42),(-18,34)],col,8,True);a.ln([(24,-14*flip),(52,-10*flip)],6);a.ln([(22,8*flip),(50,10*flip)],6)
    else:
        a.sh([(-18,-36),(34,-42),(58,-14),(56,24),(24,46),(-18,34)],col,8,True);
        for d in(-18,4,24):a.ln([(26,d*flip),(54,(d+3)*flip)],6)
    a.pop()
def arm(a,S,E,H,w,col,sk,cuff=None,hand='fist',flip=1,hk=1.,sh=None):
    limb(a,[S,E,H],w,col,11,sh or shd(col,.78));d_=-1 if S[0]>0 else 1;(cuff!=sk) and stroke(a,[(S[0]+d_*34,S[1]+6),(S[0]+d_*4,S[1])],w-2,col,1);an=math.atan2(H[1]-E[1],H[0]-E[0]);L=math.hypot(H[0]-E[0],H[1]-E[1]);u=(math.cos(an),math.sin(an))
    fist(a,H[0]+u[0]*44,H[1]+u[1]*44,an,sk,hk,flip,hand)
    p=(H[0]-u[0]*30,H[1]-u[1]*30);q=(H[0]+u[0]*34,H[1]+u[1]*34);stroke(a,[(p[0]-u[0]*11,p[1]-u[1]*11),(q[0]+u[0]*11,q[1]+u[1]*11)],w+34,OUT,0);stroke(a,[p,q],w+12,cuff or shd(col,.82),0)
def legs(a,hip,feet,w,col,stripe=None,shoe=None,slip=None,knee=26):
    for i,(h,f) in enumerate(zip(hip,feet)):
        kn=((h[0]+f[0])/2+(knee if i else -knee),(h[1]+f[1])/2);limb(a,[h,kn,(f[0],f[1]-34)],w,col,11,shd(col,.78))
        if stripe:
            d=(-w*.22 if not i else w*.22);stroke(a,[(h[0]+d,h[1]),(kn[0]+d,kn[1]),(f[0]+d,f[1]-40)],7,stripe,1,True)
        s=1 if i else -1
        if slip:
            a.sh([(f[0]-52,f[1]-12),(f[0]+70*s+(-52 if s<0 else 52)*0,f[1]-12),(f[0]+86*s,f[1]+8),(f[0]+60*s,f[1]+16),(f[0]-54*s,f[1]+16),(f[0]-60*s,f[1])],(.92,.90,.86),8,True)
            a.sh([(f[0]-34*s,f[1]+2),(f[0]-24*s,f[1]-36),(f[0]+24*s,f[1]-44),(f[0]+66*s,f[1]-22),(f[0]+72*s,f[1]+3)],slip[i],9,True)
        else:a.sh([(f[0]-46*s,f[1]+14),(f[0]-48*s,f[1]-34),(f[0]+10*s,f[1]-46),(f[0]+78*s,f[1]-22),(f[0]+96*s,f[1]+14)],shoe or (.13,.11,.15),9,True);a.ln([(f[0]+20*s,f[1]-22),(f[0]+58*s,f[1]-14)],7,(.45,.45,.55))
SK=(.94,.68,.48);HAIR=(.33,.17,.11);MUST=(.83,.55,.13);TEE=(.50,.56,.58)
def E0(**k):
    d=dict(op=1.,gx=0.,gy=0.,m=0.,mc=.5,br=0.,ang=0.,sw=0,pr=1.);d.update(k);return d
def head_l(a,x,y,k,r=0,skin=SK,hair=HAIR,glasses=True,stub=True,kid=False,tear=0,grey=0,**E):
    """Лёха / папа / Лёша"""
    E=E0(**E);a.push(x,y,k,r);s2=shd(skin,.80);c=a.c
    for s in(-1,1):
        a.sh([(s*140,-62),(s*176,-84),(s*192,-40),(s*176,24),(s*146,36)],skin if s<0 else s2,10,True);a.ln([(s*164,-44),(s*170,-14),(s*156,8)],6,shd(skin,.6),True)
    F=[(-148,-120),(-150,40),(-122,96),(-66,176),(66,176),(122,96),(150,40),(148,-120),(0,-190)] if not kid else [(-150,-120),(-158,30),(-130,110),(-60,150),(60,150),(130,110),(158,30),(150,-120),(0,-190)]
    a.sh(F,skin,11,kid,shade=[(s2,[(70,-200),(100,40),(40,190),(170,190),(170,-200)],False)]+([(mix(skin,(.42,.30,.28),.42),[(-160,70),(-60,66),(0,96),(60,66),(160,70),(160,200),(-160,200)],False)] if stub else []))
    for s in(-1,1):a.c.save();a.path(F,True,kid,False);c.clip();a.col((.90,.36,.28),.32);c.arc(s*104,46,34,0,7);c.fill();c.restore()
    mouth(a,-2,102,58+E['m']*6,E['m'],E['mc'])
    for s in(-1,1):
        X=s*68-3;eye(a,X,-28,50,60,E['op'],E['gx'],E['gy'],skin=skin,pr=E['pr'],gl=11 if glasses else 8)
        if glasses:a.ln([(X-34,46),(X,54),(X+34,46)],5,(.78,.30,.26),True)
        yb=-112-E['br']*20;a.ln([(X-40,yb+s*E['ang']*18*-1+6),(X,yb-8),(X+40,yb+s*E['ang']*18+6)],15,shd(hair,.8),True)
    a.ln([(8,-34),(-22,28),(10,34)],10,OUT)
    if tear:
        for s in(-1,1):a.sh([(s*74-10,30),(s*74+10,30),(s*76+14,30+tear*90),(s*76-10,30+tear*90)],(.75,.88,.95),5,True)
    H=[(-160,-40),(-176,-150),(-150,-236),(-92,-262),(-96,-292),(-52,-268),(-14,-318),(14,-270),(76,-304),(84,-258),(150,-228),(178,-150),(162,-36),(140,-66),(128,-108),(98,-136),(76,-88),(34,-146),(0,-96),(-30,-140),(-62,-92),(-96,-130),(-132,-96),(-142,-60)]
    a.sh(H,hair,11,False,shade=[(shd(hair,.72),[(60,-330),(110,-150),(100,-20),(200,-20),(200,-330)],False)])
    c.save();a.path(H,True,False,False);c.clip();a.ln([(-140,-190),(-70,-236),(0,-240)],24,mix(hair,(1,.7,.5),.28),True);
    if grey:
        for s in(-1,1):a.sh([(s*190,-170),(s*150,-160),(s*128,-30),(s*190,-20)],(.62,.60,.60),0,False)
    c.restore()
    for q in((-20,-250,-30,-160),(60,-250,74,-150)):a.ln([(q[0],q[1]),(q[2],q[3])],6,shd(hair,.6))
    if E['sw']:sweat(a,-118,-70);sweat(a,122,-46,1.1)
    a.pop()
def body_l(a,la,ra,lh='fist',rh='fist',skin=SK,card=MUST,tee=TEE,legc=(.20,.22,.36),feet=((-120,1190),(110,1190)),slip=((.80,.20,.18),(.18,.46,.70)),shirt='ОТПУСК|1998',back=0,jacket=True,kneel=0,knee=26,front_r=True,front_l=True):
    """units: head face half-width 145, head centre at 0,0"""
    if legc is not None:legs(a,((-62,680),(62,680)),feet,104,legc,(.72,.74,.84),slip=slip,knee=knee)
    if not front_l:arm(a,(-158,262),*la,92,card if jacket else tee,skin,hand=lh,flip=-1)
    if not front_r:arm(a,(158,262),*ra,92,card if jacket else tee,skin,hand=rh)
    if jacket:a.sh([(-92,150),(-176,210),(-190,420),(-170,690),(170,690),(190,420),(176,210),(92,150),(0,120)],shd(card,.66),11,False)
    a.sh([(-96,176),(-120,250),(-112,660),(0,692),(112,660),(120,250),(96,176),(44,170),(0,206),(-44,170)],tee,10,False,shade=[(shd(tee,.8),[(40,150),(60,700),(150,700),(150,150)],False)])
    a.sh([(-46,150),(-48,178),(0,214),(48,178),(46,150)],shd(skin,.78),9,True)
    for i,q in enumerate(shirt.split('|')):text(a,q,0,372+i*60,50,mix(tee,(1,1,1),.35),'PRubik',.5,False)
    a.ln([(-60,560),(0,574),(60,556)],5,shd(tee,.7),True);a.ln([(-70,610),(0,626),(74,604)],5,shd(tee,.7),True)
    if jacket:
        for s in(-1,1):
            P=[(s*74,160),(s*150,176),(s*196,240),(s*198,470),(s*196,690),(s*150,742),(s*104,700),(s*96,440),(s*108,240)]
            a.sh(P,card,11,False,shade=[(shd(card,.76),[(s*196,200),(s*160,240),(s*160,760),(s*220,760),(s*220,200)],False)] );a.ln([(s*140,590),(s*160,600),(s*182,588)],6,shd(card,.5),True);a.ln([(s*78,190),(s*88,300)],6,(.95,.90,.82));a.el(s*90,308,9,14,(.95,.90,.82),5)
    if front_l:arm(a,(-158,262),*la,92,card if jacket else tee,skin,hand=lh,flip=-1)
    if front_r:arm(a,(158,262),*ra,92,card if jacket else tee,skin,hand=rh)
LA0=((-300,470),(-190,640));RA0=((300,480),(190,700))
def leha(a,x,y,k,r=0,la=LA0,ra=RA0,lh='fist',rh='fist',hx=0,hy=0,hr=0,t=0,hold=None,**kw):
    B={q:kw.pop(q) for q in list(kw) if q in('feet','slip','legc','card','tee','jacket','shirt','skin','knee','front_l','front_r')};a.push(x,y,k,r);b=math.sin(t*2.3)*4
    a.push(0,b);body_l(a,la,ra,lh,rh,**B)
    if hold:hold(a)
    a.pop();head_l(a,hx,hy+b*1.4,1,hr,**({'skin':B['skin']} if 'skin' in B else {}),**kw);a.pop()
COAT=(.21,.24,.38);UB=(.17,.18,.27)
def clipb(a,x,y,k=1.,r=0,lines=True,col=(.52,.30,.17)):
    a.push(x,y,k,r);a.sh([(-140,-190),(140,-190),(140,190),(-140,190)],col,11,False);a.sh([(-114,-150),(114,-150),(114,168),(-114,168)],(.95,.92,.86),8,False)
    if lines:
        for i in range(9):a.ln([(-88,-104+i*30),(88-(i%3)*34,-104+i*30)],6,(.55,.52,.56))
    a.sh([(-56,-214),(56,-214),(56,-164),(-56,-164)],(.66,.66,.68),9,False);a.pop()
def cap(a,x=0,y=0,k=1.,r=0,col=(.27,.30,.42),big=1.):
    a.push(x,y,k,r);B=big;a.sh([(-262*B,-262),(-214*B,-318),(-90*B,-372*B),(0,-384*B),(90*B,-372*B),(214*B,-318),(262*B,-262),(238*B,-212),(168,-170),(-168,-170),(-238*B,-212)],col,12,False,shade=[(shd(col,.76),[(60,-400*B),(90,-160),(290*B,-160),(290*B,-400*B)],False)])
    a.sh([(-172,-196),(-90,-168),(0,-160),(90,-168),(172,-196),(176,-128),(90,-98),(0,-90),(-90,-98),(-176,-128)],(.76,.17,.17),10,False);a.sh([(-168,-128),(-90,-100),(0,-92),(90,-100),(168,-128),(150,-70),(70,-48),(0,-44),(-70,-48),(-150,-70)],(.09,.08,.11),9,True);a.ln([(-70,-84),(-10,-76)],9,(.42,.42,.5))
    a.el(0,-224,30,38,(.92,.72,.20),8);a.el(0,-224,13,18,(.76,.17,.17),6);a.pop()
def head_u(a,x,y,k,r=0,skin=(.80,.79,.74),m=0.,mc=0.,op=1.,glow=1.,capr=0,capx=0,capy=0,hat=True,girl=False,big=1.,eyec=(.86,.90,.95),mous=False,wide=1.):
    a.push(x,y,k,r);c=a.c;s2=shd(skin,.80)
    a.push(0,0,1,0,wide)
    for s in(-1,1):a.sh([(s*138,-64),(s*178,-76),(s*188,-20),(s*162,40),(s*140,36)],skin,10,True)
    F=[(-146,-120),(-146,60),(-128,150),(-74,252),(74,252),(128,150),(146,60),(146,-120)]
    a.sh(F,skin,11,False,shade=[(s2,[(66,-130),(80,80),(50,260),(160,260),(160,-130)],False)])
    c.save();a.path(F,True,False,False);c.clip()
    g=cairo.LinearGradient(0,-130,0,70);g.add_color_stop_rgba(0,.06,.05,.08,1);g.add_color_stop_rgba(.55,.08,.07,.10,.93);g.add_color_stop_rgba(1,.1,.09,.12,0)
    if hat:c.set_source(g);c.paint()
    c.restore()
    if not mous:
        for s in(-1,1):a.ln([(s*126,96),(s*104,120),(s*96,176)],6,shd(skin,.68),True)
    for s in(-1,1):
        if op>.15:
            a.el(s*66,-8,38,42*op,(.10,.09,.13),9,OUT);a.el(s*66,-8,25,28*op,(.55,.58,.64),0);a.el(s*66,-8,16,19*op,eyec,0);X,Y=s*66,-8
            if glow:a.glow(X,Y,120*glow,eyec,.55*glow)
        else:a.ln([(s*66-36,-4),(s*66,8),(s*66+36,-4)],9,OUT,True)
    if girl:
        for q in(-1,1):
            for j in range(3):a.ln([(q*(88+j*8),-34+j*14),(q*(112+j*8),-52+j*18)],8,OUT)
            for j in range(4):a.el(q*170,70+j*62,34-j*3,38,(.50,.32,.20),9)
            a.el(q*170,312,16,14,(.76,.17,.17),7)
    a.ln([(6,-6),(32,78),(-8,84)],10,OUT)
    if mous:a.sh([(0,96),(-60,88),(-140,130),(-170,190),(-90,158),(0,140),(90,158),(170,190),(140,130),(60,88)],(.42,.42,.46),10,True);mouth(a,0,196,46,m,mc)
    else:mouth(a,0,150,66,m,mc)
    a.pop()
    if hat:cap(a,capx,capy,1,capr,big=big)
    a.pop()
def body_u(a,la,ra,lh='fist',rh='fist',clip_=True,coat=COAT,skin=(.80,.79,.74),wide=1.,legs_=True,front=True,cb=(120,470,.10)):
    W_=wide
    if legs_:legs(a,((-88*W_,1080),(88*W_,1080)),((-130*W_,1520),(130*W_,1520)),112,UB,shoe=(.10,.09,.12),knee=14)
    c2=shd(coat,.74)
    P=[(-96,222),(-196*W_,262),(-214*W_,420),(-176*W_,720),(-240*W_,1140),(240*W_,1140),(176*W_,720),(214*W_,420),(196*W_,262),(96,222)]
    a.sh(P,coat,12,False,shade=[(c2,[(70*W_,200),(60*W_,720),(100*W_,1160),(270*W_,1160),(250*W_,200)],False)])
    a.ln([(0,760),(0,1140)],8);a.ln([(-110*W_,830),(-126*W_,1080)],7,c2);a.ln([(118*W_,830),(134*W_,1080)],7,shd(coat,.5))
    a.sh([(-180*W_,690),(180*W_,690),(182*W_,752),(-182*W_,752)],UB,10,False);a.sh([(-44,682),(44,682),(44,760),(-44,760)],(.88,.66,.22),9,False)
    for i in range(3):a.el(0,470+i*70,11,11,(.90,.70,.26),6)
    a.sh([(-40,226),(0,300),(40,226),(26,400),(0,440),(-26,400)],(.12,.12,.19),8,False)
    for s in(-1,1):a.sh([(s*42,222),(s*128,236),(s*150,320),(s*110,350),(s*124,376),(s*2,470)],mix(coat,(0,0,0),.12),10,False);a.sh([(s*120*W_,232),(s*190*W_,250),(s*226*W_,296),(s*140*W_,272)],(.74,.17,.18),9,False);a.el(s*180*W_,264,8,8,(.92,.74,.26),4)
    if front:
        arm(a,(-190*W_,322),*la,104,coat,skin,hand=lh,flip=-1)
        if clip_:clipb(a,cb[0],cb[1],1.12,cb[2])
        arm(a,(190*W_,322),*ra,104,coat,skin,hand=rh)
UL0=((-410,560),(-120,640));UR0=((400,520),(170,560))
def officer(a,x,y,k,r=0,la=UL0,ra=UR0,lh='fist',rh='pen',hx=0,hy=0,hr=0,t=0,clip_=True,wide=1.,al=1.,cb=(110,520,.10),legs_=True,**E):
    if al<1:a.c.push_group()
    a.push(x,y,k,r);b=math.sin(t*1.4)*3;a.push(0,b);sk=E.get('skin',(.80,.79,.74));body_u(a,la,ra,lh,rh,clip_,wide=wide,skin=sk,legs_=legs_,cb=cb);a.pop();head_u(a,hx,hy+b,1,hr,**E);a.pop()
    if al<1:a.c.pop_group_to_source();a.c.paint_with_alpha(al)
GSK=(.93,.58,.44);ROBE=(.56,.12,.19)
def head_g(a,x,y,k,r=0,skin=GSK,soot=0,**E):
    E=E0(**E);a.push(x,y,k,r);s2=shd(skin,.82);c=a.c
    for s in(-1,1):a.sh([(s*140,-50),(s*176,-62),(s*188,-10),(s*164,46),(s*142,40)],skin,10,True);a.sh([(s*140,-70),(s*166,-96),(s*172,-40),(s*150,-30)],(.76,.73,.70),8,True)
    F=[(-112,-150),(-146,-90),(-150,60),(-132,150),(-90,180),(90,180),(132,150),(150,60),(146,-90),(112,-150),(0,-180)]
    a.sh(F,skin,11,True,shade=[(s2,[(70,-190),(96,30),(60,190),(170,190),(170,-190)],False)]);a.ln([(-90,-118),(-40,-140),(10,-142)],16,mix(skin,(1,1,1),.4),True)
    for i in(0,1):a.ln([(-60,-104+i*20),(0,-110+i*20),(60,-104+i*20)],5,shd(skin,.75),True)
    for q in((-20,-176,-50,-216,10,-222),(10,-178,30,-226,70,-206)):a.ln([(q[0],q[1]),(q[2],q[3]),(q[4],q[5])],6,(.75,.72,.68),True)
    for s in(-1,1):
        X=s*58;eye(a,X,-14,46,54,E['op'],E['gx'],E['gy'],(.35,.50,.62),skin,pr=E['pr'],gl=10);yb=-92-E['br']*22;a.sh([(X-48,yb+10+s*E['ang']*-16),(X-10,yb-16),(X+48,yb+4+s*E['ang']*16),(X+40,yb+18+s*E['ang']*16),(X,yb+8),(X-40,yb+22+s*E['ang']*-16)],(.50,.44,.42),8,True)
    mouth(a,0,122,42+E['m']*10,E['m'],E['mc']-.3 if E['m']<.08 else -1)
    a.sh([(0,64),(-50,58),(-92,88),(-100,112),(-50,98),(0,96),(50,98),(100,112),(92,88),(50,58)],(.56,.51,.47),9,True);a.el(0,34,40,36,(.90,.36,.30),10);a.el(-12,22,10,7,(1,.75,.68),0)
    if soot:
        c.save();a.path(F,True,True,False);c.clip()
        for q in((-90,40,46),(80,-90,52),(20,150,50),(-40,-120,40),(110,90,34)):a.col((.12,.09,.10),.62);c.arc(*q,0,7);c.fill()
        c.restore()
    if E['sw']:sweat(a,-118,-60);sweat(a,120,-40,1.1)
    a.pop()
GL0=((-330,420),(-190,560));GR0=((330,420),(200,580))
def gena(a,x,y,k,r=0,la=GL0,ra=GR0,lh='fist',rh='fist',hx=0,hy=0,hr=0,t=0,hold=None,robe=ROBE,stripe=(.80,.48,.26),al=1.,**E):
    if al<1:a.c.push_group()
    a.push(x,y,k,r);b=math.sin(t*2.1)*4;a.push(0,b)
    for i,s in enumerate((-1,1)):
        limb(a,[(s*76,760),(s*84,860),(s*92,952)],54,(.90,.89,.93),10,(.72,.70,.80));f=(s*96,990);a.sh([(f[0]-50*s,f[1]+10),(f[0]+84*s,f[1]+10),(f[0]+72*s,f[1]-10),(f[0]-48*s,f[1]-12)],(.92,.90,.86),8,True);a.sh([(f[0]-34*s,f[1]),(f[0]-26*s,f[1]-36),(f[0]+24*s,f[1]-44),(f[0]+68*s,f[1])],(.18,.46,.70),9,True)
    P=[(-90,166),(-190,210),(-216,420),(-206,560),(-250,800),(-120,824),(120,824),(250,800),(206,560),(216,420),(190,210),(90,166)]
    a.sh(P,robe,12,False);c=a.c;c.save();a.path(P,True,False,False);c.clip()
    for i in range(-5,6):a.ln([(i*44,170),(i*44+(i*3),520),(i*54,840)],9,mix(robe,stripe,.62),True)
    a.sh([(120,150),(140,560),(170,850),(300,850),(300,150)],shd(robe,.6),0,False,a=.45);c.restore();a.path(P,True,False);a.lw(12);a.col(OUT);c.stroke()
    a.sh([(-74,160),(0,520),(74,160)],(.95,.90,.86),10,False);a.sh([(-50,160),(-34,230),(0,276),(34,230),(50,160)],E.get('skin',GSK),0,False)
    for i in range(6):a.ln([(-22+(i%3)*20,196+(i//3)*24),(-12+(i%3)*20,206+(i//3)*24),(-2+(i%3)*20,196+(i//3)*24)],4,shd(GSK,.6))
    for s in(-1,1):a.sh([(s*66,150),(s*110,168),(s*70,360),(s*4,560),(s*-8,520),(s*40,340)],shd(robe,.86),10,False)
    a.sh([(-212,530),(212,530),(210,586),(-210,586)],shd(robe,.78),10,False);a.el(0,558,34,30,shd(robe,.9),10)
    for s in(-1,1):a.sh([(s*4,580),(s*50,660),(s*38,720),(s*6,640)],shd(robe,.82),9,True)
    arm(a,(-176,262),*la,92,robe,E.get('skin',GSK),hand=lh,flip=-1);arm(a,(176,262),*ra,92,robe,E.get('skin',GSK),hand=rh)
    if hold:hold(a)
    a.pop();head_g(a,hx,hy+b*1.4,1,hr,**E);a.pop()
    if al<1:a.c.pop_group_to_source();a.c.paint_with_alpha(al)
def neigh(a,x,y,k,r=0,kind='zina',la=GL0,ra=GR0,lh='fist',rh='fist',hx=0,hy=0,hr=0,t=0,hold=None,pale=0,**E):
    """соседи: zina, guy, aunt"""
    E=E0(**E);a.push(x,y,k,r);b=math.sin(t*1.9+x)*4;a.push(0,b);c=a.c
    robe,skin,hair={'zina':((.48,.36,.60),(.92,.74,.62),(.80,.79,.80)),'guy':((.24,.42,.36),(.84,.62,.48),(.14,.11,.13)),'aunt':((.78,.44,.36),(.95,.74,.60),(.62,.24,.14)),'old':((.36,.40,.46),(.88,.68,.56),(.70,.68,.66))}[kind];skin=mix(skin,(.78,.80,.80),pale)
    for i,s in enumerate((-1,1)):limb(a,[(s*70,740),(s*76,860),(s*80,960)],50,(.86,.80,.76) if kind!='guy' else (.20,.22,.30),10);a.sh([(s*50,1000),(s*56,962),(s*110,956),(s*150,1000)],(.68,.30,.36) if kind!='guy' else (.8,.8,.8),9,True)
    P=[(-84,170),(-168,214),(-186,420),(-190,600),(-226,850),(226,850),(190,600),(186,420),(168,214),(84,170)];a.sh(P,robe,12,False,shade=[(shd(robe,.74),[(90,150),(100,870),(260,870),(260,150)],False)])
    if kind in('zina','aunt'):
        c.save();a.path(P,True,False,False);c.clip();q=random.Random(4)
        for i in range(26):
            u,v=q.uniform(-210,210),q.uniform(220,840)
            for j in range(5):a.el(u+math.cos(j*1.257)*11,v+math.sin(j*1.257)*11,8,8,mix(robe,(1,.95,.8),.55),0)
            a.el(u,v,6,6,(.95,.75,.3),0)
        c.restore()
    if kind=='guy':text(a,'НЕ БЕСПОКОИТЬ',0,420,40,(.85,.9,.85),'PRubik',.5,False)
    a.ln([(0,230),(0,840)],8)
    arm(a,(-156,262),*la,84,robe,skin,hand=lh,flip=-1);arm(a,(156,262),*ra,84,robe,skin,hand=rh)
    if hold:hold(a)
    a.pop();a.push(hx,hy+b*1.4,1,hr);s2=shd(skin,.82)
    if kind!='guy':a.sh([(-168,-40),(-186,-150),(-110,-240),(0,-258),(110,-240),(186,-150),(168,-40),(150,70),(-150,70)],hair,11,True)
    if kind=='zina':a.el(0,-262,74,56,hair,11);a.ln([(-40,-280),(0,-250),(44,-276)],6,shd(hair,.7),True)
    F=[(-132,-140),(-146,30),(-120,130),(-60,176),(60,176),(120,130),(146,30),(132,-140),(0,-176)];a.sh(F,skin,11,True,shade=[(s2,[(70,-190),(96,30),(60,190),(170,190),(170,-190)],False)])
    for s in(-1,1):
        X=s*60;eye(a,X,-16,48 if kind=='zina' else 40,50 if kind=='zina' else 46,E['op'],E['gx'],E['gy'],(.40,.34,.30),skin,pr=E['pr'],gl=13 if kind=='zina' else 9);yb=-88-E['br']*24;a.ln([(X-36,yb+8+s*E['ang']*-16),(X,yb-6),(X+36,yb+8+s*E['ang']*16)],12,shd(hair,.6),True)
        c.save();a.path(F,True,True,False);c.clip();a.col((.90,.36,.34),.30*(1-pale));c.arc(s*94,60,34,0,7);c.fill();c.restore()
    if kind=='zina':a.ln([(-14,-20),(14,-20)],9)
    a.ln([(4,0),(-20,46),(10,52)],9);mouth(a,0,110,44,E['m'],E['mc'])
    if kind in('zina','old'):
        for s in(-1,1):a.ln([(s*78,58),(s*70,96)],5,shd(skin,.7))
    if kind=='zina':
        a.sh([(-140,-90),(-120,-168),(0,-200),(120,-168),(140,-90),(60,-140),(0,-128),(-60,-140)],hair,9,True)
        for q in(-104,-36,36,104):a.el(q,-190+abs(q)*.32,34,24,(.90,.50,.58),8);a.ln([(q-20,-190+abs(q)*.32),(q+20,-190+abs(q)*.32)],4)
    if kind=='aunt':a.sh([(-150,-60),(-130,-180),(0,-206),(130,-180),(150,-60),(90,-120),(20,-150),(-70,-110)],hair,9,True)
    if kind=='old':a.sh([(-140,-70),(-120,-120),(0,-150),(120,-120),(140,-70),(130,-190),(0,-210),(-130,-190)],hair,9,True)
    if kind=='guy':a.sh([(-146,-50),(-150,-180),(-60,-240),(60,-236),(150,-180),(146,-50),(120,-120),(30,-110),(-60,-130),(-120,-110)],hair,10,False);a.ln([(-160,-10),(-176,-150),(0,-262),(176,-150),(160,-10)],20,(.80,.24,.22),True);[a.el(s*160,0,30,48,(.80,.24,.22),10) for s in(-1,1)]
    if E['sw']:sweat(a,-116,-70)
    a.pop();a.pop()
def kid(a,x,y,k,r=0,la=((-190,330),(-130,440)),ra=((190,330),(130,440)),lh='fist',rh='fist',hx=0,hy=0,hr=0,t=0,big=False,hold=None,**E):
    """Лёша, 6 лет"""
    a.push(x,y,k,r);b=math.sin(t*2.5)*3;a.push(0,b);pj=(.42,.58,.78)
    for i,s in enumerate((-1,1)):limb(a,[(s*46,470),(s*52,560),(s*54,640)],66,pj,10,shd(pj,.8));a.sh([(s*20,690),(s*24,648),(s*76,640),(s*116,690)],SK,9,True)
    if big:
        P=[(-80,140),(-196,186),(-226,330),(-150,350),(-140,560),(140,560),(150,350),(226,330),(196,186),(80,140)];
        for s,q,h in((-1,la,lh),(1,ra,rh)):arm(a,(s*150,250),*q,54,SK,SK,cuff=SK,hand=h,flip=s,hk=.72)
        a.sh(P,TEE,11,False);text(a,'ОТПУСК',0,330,54,mix(TEE,(1,1,1),.4),'PRubik',.5,False);text(a,'1998',0,396,54,mix(TEE,(1,1,1),.4),'PRubik',.5,False)
    else:
        a.sh([(-70,130),(-116,180),(-124,500),(124,500),(116,180),(70,130)],pj,11,False,shade=[(shd(pj,.8),[(50,120),(60,510),(140,510),(140,120)],False)])
        for u,v in((-70,260),(20,230),(70,330),(-30,350),(-80,430),(50,440)):text(a,'★',u,v,34,(.97,.86,.45),'DejaVu Sans',.5,False)
        for s,q,h in((-1,la,lh),(1,ra,rh)):arm(a,(s*100,220),*q,66,pj,SK,hand=h,flip=s,hk=.72)
    if hold:hold(a)
    a.pop();head_l(a,hx,hy+b,.96,hr,glasses=False,stub=False,kid=True,**E);a.pop()
def rim(a,fn,col=(.98,.85,.58),off=((-6,-5),(6,1)),al=.75):
    c=a.c;c.push_group();fn();p=c.pop_group()
    for dx,dy in off:
        q=c.get_matrix();c.save();c.set_matrix(cairo.Matrix(q[0],q[1],q[2],q[3],q[4]+dx,q[5]+dy));c.set_source_rgba(*col,al);c.mask(p);c.restore()
    c.set_source(p);c.paint()
