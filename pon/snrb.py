import lines3,render,lines,snd as audio,sys,numpy as np
from scipy.io import wavfile
import importlib
if int(sys.argv[1])<9:importlib.reload(lines)
for n in map(int,sys.argv[1:]):
    ls,V,D=audio.lines(n);r,x=wavfile.read(f'out/mix{n}.wav');x=x.astype(float).mean(1)/32768;N=len(x);v=np.zeros(N)
    for t,y in V:i=int(t*r);y=y[:N-i];v[i:i+len(y)]+=y
    v=np.tanh(v*1.5)/1.2;out=[]
    for (l,_),(t,y) in zip(audio.EP[n],V):
        i=int(t*r);j=min(N,i+len(y));a,b=v[i:j],x[i:j];g=(a@b)/(a@a);out.append((l,round(10*np.log10(((g*a)**2).sum()/((b-g*a)**2).sum()),1)))
    print(n,out)
