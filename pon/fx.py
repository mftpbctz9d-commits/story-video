"""свет, глубина резкости, пыль, туман — общий слой для новых серий"""
from sh4 import *
import cv2
_bl={}
def Bb(a,n,s=7,al=1.):
    """фон не в фокусе"""
    if (n,s) not in _bl:
        q=bg(n);q.flush();h,w=q.get_height(),q.get_width();m=np.frombuffer(q.get_data(),np.uint8).reshape(h,w,4);o=surf(w,h);np.frombuffer(o.get_data(),np.uint8).reshape(h,w,4)[...]=cv2.GaussianBlur(m,(0,0),s);o.mark_dirty();_bl[n,s]=o
    blit(a,_bl[n,s],-OX,-OY,1,al)
def lit(a,fn,cx=540,w=230,lc=(1,.80,.50),sc=(.07,.05,.22),side=-1,al=.55,rw=7,ra=.85,y=None):
    """объём: тень с одной стороны, свет с другой, контровой контур. side=-1 свет слева"""
    c=a.c;c.push_group();fn();m=c.get_matrix();c.save();c.set_operator(cairo.OPERATOR_ATOP)
    g=cairo.LinearGradient(cx+side*w,0,cx-side*w,0);g.add_color_stop_rgba(0,*lc,al*.42);g.add_color_stop_rgba(.38,*lc,0);g.add_color_stop_rgba(.55,*sc,0);g.add_color_stop_rgba(1,*sc,al);c.set_source(g);c.paint()
    if y:g=cairo.LinearGradient(0,y,0,y+520);g.add_color_stop_rgba(0,*sc,0);g.add_color_stop_rgba(1,*sc,al*.8);c.set_source(g);c.paint()
    c.restore();p=c.pop_group()
    for dx,dy,k in((side*rw,-rw*.7,ra),(side*rw*.4,-rw*.9,ra*.6)):c.save();c.set_matrix(cairo.Matrix(m[0],m[1],m[2],m[3],m[4]+dx,m[5]+dy));c.set_source_rgba(*lc,k);c.mask(p);c.restore()
    c.set_source(p);c.paint()
def shad(a,x,y,rx,ry=None,al=.5):
    c=a.c;c.save();c.translate(x,y);c.scale(rx,ry or rx*.18);g=cairo.RadialGradient(0,0,0,0,0,1);g.add_color_stop_rgba(0,.02,.01,.05,al);g.add_color_stop_rgba(.6,.02,.01,.05,al*.5);g.add_color_stop_rgba(1,.02,.01,.05,0);c.set_source(g);c.arc(0,0,1,0,7);c.fill();c.restore()
def dust(a,t,n=46,col=(1,.92,.72),al=.5,seed=5,up=14):
    r=R(seed);c=a.c;c.save();c.identity_matrix()
    for i in range(n):
        x,y,s,q=r.uniform(-40,1120),r.uniform(0,1920),r.uniform(1.4,5.5),r.uniform(0,6.28);X=(x+40*math.sin(t*.35+q)+t*9*s*.4)%1160-40;Y=(y-t*up*s*.4)%1960-20;f=.35+.65*(.5+.5*math.sin(t*1.3+q));c.new_path();c.arc(X,Y,s,0,7);a.col(col,al*f*(.35 if s>4 else 1));c.fill()
    c.restore()
def shaft(a,x,y,w0,w1,h,col=(1,.9,.65),al=.22,sk=0):
    c=a.c;g=cairo.LinearGradient(0,y,0,y+h);g.add_color_stop_rgba(0,*col,al);g.add_color_stop_rgba(1,*col,0);c.set_source(g);c.new_path();c.move_to(x-w0,y);c.line_to(x+w0,y);c.line_to(x+sk+w1,y+h);c.line_to(x+sk-w1,y+h);c.close_path();c.fill()
_fog=None
def fog(a,t,y=0,al=.5,col=(.7,.78,.9),sp=26,k=1.):
    """слоистый туман, бесшовная текстура 2160 px"""
    global _fog
    if _fog is None:
        r=np.random.RandomState(8);W2,H2=540,240;z=np.zeros((H2,W2),np.float32)
        for s,g in((60,1.),(26,.6),(11,.3)):n=np.tile(r.randn(H2,W2).astype(np.float32),(1,3));n=cv2.GaussianBlur(n,(0,0),s,sigmaY=s*.38)[:,W2:2*W2];z+=n/n.std()*g
        z=np.clip((z+.5)/3.2,0,1);z*=np.sin(np.linspace(0,np.pi,H2))[:,None]**.9;_fog=cv2.resize((z*255).astype(np.uint8),(2160,960),interpolation=cv2.INTER_CUBIC);s=cairo.ImageSurface(cairo.FORMAT_A8,2160,960);st=s.get_stride();np.frombuffer(s.get_data(),np.uint8).reshape(960,st)[:,:2160]=_fog;s.mark_dirty();_fog=s
    c=a.c;x=-(t*sp)%2160-2160
    a.col(col,al)
    for i in range(3):c.save();c.translate(x+i*2160-400,y);c.scale(1,k);c.mask_surface(_fog,0,0);c.restore()
def slam(t,z0,z1,d=.16):return z0+(z1-z0)*eout(t/d)
