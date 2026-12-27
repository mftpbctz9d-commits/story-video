import lines3,render,sys
import snd as audio
from snd import *
def rush(d=1.2):t=tt(d);return lp(nz(d),700)*np.sin(np.pi*t/d)**2*.9+boom(d,38)*.35
def train(d):
    t=tt(d);x=lp(nz(d),260)*1.6+bp(nz(d),500,1800)*.25;k=np.zeros(len(t));q=lp(hit(.3),500)
    for m in np.arange(0,d-.4,.62):
        for o in(0,.13):i=int((m+o)*SR);z=k[i:i+len(q)];z+=q[:len(z)]*.8
    return (x+k)*np.minimum(1,np.minimum(t/.5,(d-t)/.6))
def wind(d):t=tt(d);x=bp(nz(d),180,900)*(.55+.45*np.sin(2*np.pi*.19*t+1))+bp(nz(d),900,1700)*.25*(.5+.5*np.sin(2*np.pi*.31*t));return x*np.minimum(1,np.minimum(t/.6,(d-t)/.6))*1.1
def jet(d,up=0):t=tt(d);f=(90+170*(t/d if up else 1-t/d*.6));p=2*np.pi*np.cumsum(f)/SR;return (lp(nz(d),900)*1.3+S.sawtooth(p*4)*.05+lp(nz(d),140)*2)*np.minimum(1,np.minimum(t/.6,(d-t)/.7))
def radio(d=.18):t=tt(d);return bp(nz(d),900,3500)*np.exp(-t*9)*.8+np.sin(2*np.pi*1200*t)*.08
def lamp():return np.concatenate([thud()*.8,buzz(.35)*.5])
def hum(notes=(392,440,349.2,329.6),d=.55):
    x=[]
    for f in notes:t=tt(d);x.append((np.sin(2*np.pi*(f+3*np.sin(2*np.pi*5*t))*t)*.4+np.sin(4*np.pi*f*t)*.1)*np.sin(np.pi*t/d)**.6)
    return lp(np.concatenate(x),1500)*.5
def piano(f,d=2.6):t=tt(d);return sum(np.sin(2*np.pi*f*r*t*(1+.0004*r*r))*np.exp(-t*(1.1+r*.7))*a for r,a in((1,.5),(2,.24),(3,.12),(4,.06),(5,.03)))*np.minimum(1,t/.004)
def phrase(ns=(440,523.3,493.9,392),g=.52):
    x=np.zeros(int((len(ns)*g+3)*SR))
    for i,f in enumerate(ns):y=piano(f);o=int(i*g*SR);x[o:o+len(y)]+=y
    return x*.6
FX.update(rush=rush,train=train,wind=wind,jet=jet,radio=radio,lamp=lamp,humm=hum,piano=piano,phrase=phrase)
def go(n):
    C,b,D,caps,w,z,_=render.setup(n);_,V,_=audio.lines(n);d=lambda i:b[i+1]-b[i];T=();W=()
    if n==5:
        k=w('f58',0)-.5
        c=[(0,'boom',1.4),(0,'whoosh',.7,dict(d=2.4,lo=120,hi=700)),(b[1],'hit',.9),(b[2],'steps',.9,dict(d=.5,p=.2)),(b[3]+.5,'paper',1.2),(b[3]+.65,'paper',1.),(b[3]+.5,'boom',.8),(b[5],'phrase',.8,dict(ns=(392,466.2,440,293.7))),(b[5],'whoosh',.4,dict(d=1.6)),(b[7],'paper',1.3),(b[8],'paper',.6),(b[9],'servo',.2,dict(d=1.2,a=300,b=420)),(b[10],'boom',1.1),(b[11],'pop',.9),(b[12],'bell',.6,dict(f=130.8)),(b[14],'riser',.8,dict(d=d(14))),(b[14],'heart',1.3,dict(d=d(14)+d(15)+d(16),bpm=92)),(b[15],'hit',.8),(b[16],'boom',1.),(b[17],'paper',1.6),(b[17]+.3,'whoosh',.9),(w('a55',5)-.05,'thud',2.),(w('a55',5)-.05,'boom',1.4),(b[18],'phrase',.6,dict(ns=(293.7,349.2,329.6))),(b[20],'hum',.3,dict(d=d(20))),(b[21]+.1,'paper',1.6),(b[22],'whoosh',1.4,dict(d=.35,lo=500,hi=4000)),(b[22]+.1,'hit',1.3),(b[23],'scrib',1.,dict(d=.7)),(b[24]+.5,'phrase',.7,dict(ns=(392,493.9,587.3))),(b[24]+d(24)-.6,'whoosh',.9,dict(d=.8)),(b[25],'whoosh',1.2,dict(d=.6,lo=200,hi=1500)),(b[25]+.55,'thud',2.8),(b[25]+.55,'boom',1.8),(b[25]+.6,'riser',.7,dict(d=.45))]+[(w('f58',i)-.05,'boom',1.5) for i in range(3)]+[(w('f58',i)-.05,'thud',2.2) for i in range(3)]+[(b[27]+.08,'thud',2.6),(b[27]+.08,'boom',1.6)]
        s=[(0,b[2],41.2,.45),(b[2],b[4],38.9,.3),(b[7],b[11],41.2,.35),(b[12],b[15],43.65,.55),(b[15],b[17],36.7,.25),(b[17],b[18],41.2,.65),(b[20],b[23],38.9,.5),(b[25]+.55,D-2.3,46.25,.95)];W=((b[11],b[12],.9,.2),(b[23],b[24],.8,.26));T=((b[4],b[6],.6),(b[24]+.3,b[25],.6))
    if n==6:
        h=w('h64',0);c=[(0,'boom',1.4),(0,'steps',1.3,dict(d=1.6,p=.24)),(b[1],'rattle',.4,dict(d=1.2)),(b[2],'boom',1.),(b[4],'phrase',.6,dict(ns=(293.7,349.2,329.6,261.6))),(b[5],'ding',.8,dict(f=1318)),(b[6]+.15,'scrib',1.2,dict(d=.4)),(b[6],'hit',.8),(b[8]+.1,'thud',2.4),(b[9],'pop',.8),(b[10],'scrib',1.6,dict(d=d(10)))]+[(b[10]+i*.42,'paper',.8) for i in range(int(d(10)/.42))]+[(b[11],'hit',1.),(b[12],'boom',1.6),(b[13],'tick',.8,dict(d=d(13)+d(14),p=.5)),(b[14]+.1,'ding',1.1,dict(f=1046)),(b[14]+.22,'ding',1.,dict(f=1568)),(b[15],'riser',1.2,dict(d=d(15))),(b[15],'buzz',.8,dict(d=.7)),(b[16],'crash',1.3),(b[16],'boom',1.6),(b[16]+.05,'clang',.5,dict(f=300)),(b[17],'scrib',1.8,dict(d=d(17))),(b[18],'riser',.8,dict(d=d(18))),(b[18]+.7,'scrib',1.6,dict(d=.35)),(b[19],'thud',2.4),(b[19],'hit',1.2),(b[21],'paper',1.),(b[22],'heart',1.4,dict(d=d(22)+d(23),bpm=64)),(w('c64',4),'boom',1.4),(b[23],'bell',.7,dict(f=130.8)),(w('c66',2)-.1,'scrib',2.4,dict(d=.55)),(b[26],'scrib',1.2,dict(d=.3)),(h,'thud',3.4),(h,'boom',2.),(h+.05,'clang',.5,dict(f=160)),(b[27]+.2,'whoosh',1.4,dict(d=1.4,lo=300,hi=3500)),(b[27]+.35,'pop',.8),(b[27]+.5,'pop',.7),(b[27]+.6,'pop',.7),(b[32],'pop',.8),(b[32],'steps',1.2,dict(d=.5,p=.14)),(b[33],'servo',.2,dict(d=d(33),a=300,b=700)),(b[35],'boom',1.3),(b[35],'buzz',.6,dict(d=.4)),(b[36],'heart',1.4,dict(d=d(36)+1.,bpm=84)),(w('c69',0)-.4,'riser',1.3,dict(d=2.4)),(w('c69',0),'boom',1.6),(b[38]+.08,'thud',2.8),(b[38]+.08,'boom',1.6)]
        s=[(0,b[3],46.25,.7),(b[3],b[5],38.9,.3),(b[8],b[9],41.2,.4),(b[10],b[13],49,.8),(b[15],b[16],55,.9),(b[17],b[19],49,1.),(b[21],b[24],36.7,.3),(b[35],b[36],38.9,.5),(b[36],D-2.2,41.2,.6)];W=((b[5],b[8],.9,.22),(b[13],b[15],.9,.24),(b[19],b[21],.8,.26),(b[32],b[35],1.,.21));T=((b[24],b[25],.5),(b[27],b[32],1.2))
    if n>30:
        import importlib;c,s,T,W=importlib.import_module(f'sh{n}').snd(b,d,w,z,D)
    audio.build(n,c,s,D,V,T,W);print(n,round(D,1),'макс. план',round(max(y-x for x,y in zip(b,b[1:])),1))
if __name__=='__main__':
    for n in map(int,sys.argv[1:]):go(n)
