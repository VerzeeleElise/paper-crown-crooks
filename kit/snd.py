import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
import comp
sr=48000;n=int(comp.N/30*sr);R=np.random.RandomState(2)
v,_=sf.read(f'v{comp.EP}.wav');v=resample_poly(v,2,1);V=np.zeros(n);V[:min(n,len(v))]=v[:n]
V=sosfilt(butter(2,75,'hp',fs=sr,output='sos'),V);V/=np.abs(V).max();V=V*.82+0*V
mu=np.zeros(n);fx=np.zeros(n)
def add(b,s,t,g=1):
    i=int(t*sr)
    if i<0:s=s[-i:];i=0
    k=min(len(s),n-i)
    if k>0:b[i:i+k]+=s[:k]*g
def pluck(f,d=.55,b=5):
    t=np.arange(int(d*sr))/sr;return sum(np.sin(2*np.pi*f*h*t)*np.exp(-t*(b+h*3))/h**1.3 for h in range(1,7))*np.minimum(1,t/.003)
def bp(x,a,b):return sosfilt(butter(2,[a,b],'bp',fs=sr,output='sos'),x)
nt=lambda m:440*2**((m-69)/12)
bpm=112;q=60/bpm;prog=[(45,57,60,64),(45,57,60,64),(41,57,60,65),(40,56,59,64)]
stop=comp.STOP or comp.SC[-1][0];t=0;k=0
while t<stop:
    r,a,b,c=prog[(k//8)%4];s=k%8
    if s%4==0:add(mu,pluck(nt(r),.8,3),t,.5)
    if s%4==2:add(mu,pluck(nt(r+7),.6,4),t,.32)
    if s%2==1:
        for x in (a,b,c):add(mu,pluck(nt(x),.3,12),t,.13)
        add(mu,bp(R.randn(int(.05*sr)),5000,11000)*np.exp(-np.arange(int(.05*sr))/sr*90),t,.12)
    mel={0:76,3:75,4:76,6:72} if (k//8)%2==0 else {1:71,2:72,5:69}
    if s in mel and k>=16:add(mu,pluck(nt(mel[s]),.5,7),t,.16)
    t+=q/2;k+=1
tt=np.arange(int((n/sr-stop)*sr))/sr
add(mu,(np.sin(2*np.pi*55*tt)+.6*np.sin(2*np.pi*58.27*tt)+.4*np.sin(2*np.pi*110.5*tt))*np.minimum(1,tt/.8),stop,.16)
def wh(d=.35):
    x=bp(R.randn(int(d*sr)),500,3500);return x*np.sin(np.linspace(0,np.pi,len(x)))**2
def thump(d=.4):
    t=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*(48*t+9*(1-np.exp(-t*28))))*np.exp(-t*11)+bp(R.randn(len(t)),300,2500)*np.exp(-t*55)*.8
def popp():
    t=np.arange(int(.12*sr))/sr;return np.sin(2*np.pi*(420*t+1800*t*t))*np.exp(-t*30)
def coin():
    t=np.arange(int(.5*sr))/sr;return (np.sin(2*np.pi*2093*t)+.7*np.sin(2*np.pi*3136*t)+.4*np.sin(2*np.pi*5274*t))*np.exp(-t*11)
S=[a for a,_ in comp.SC];m=comp.m
for a in S[1:]:add(fx,wh(),a-.02,.5)
for a in comp.IMP:add(fx,thump(),a,.85)
for a in comp.POPS:add(fx,popp(),a,.35)
for a in comp.COINS:add(fx,coin(),a,.1)
if comp.SEA:
    sea=bp(R.randn(n),200,1100);ts=np.arange(n)/sr
    for a,b in comp.SEA:fx+=sea*np.clip((ts-a)/.4,0,1)*np.clip((b-ts)/.4,0,1)*(.6+.4*np.sin(ts*1.5))*.12
for a,b in comp.BUZZ:
    k=np.arange(int((b-a)*sr))/sr;add(fx,np.sin(2*np.pi*(520*k+6*np.sin(k*9)))*np.sign(np.sin(2*np.pi*260*k))*np.sin(np.pi*k/(b-a)),a,.05)
e=np.abs(V);e=sosfilt(butter(1,5,'lp',fs=sr,output='sos'),e);duck=1-.5*np.clip(e*5,0,1)
x=V+mu*duck*.38+fx*.5;fd=int(.5*sr);x[-fd:]*=np.linspace(1,0,fd);x=np.tanh(x/np.abs(x).max()*1.1)*.9
sf.write(f'mix{comp.EP}.wav',np.stack([x,x],1),sr)
