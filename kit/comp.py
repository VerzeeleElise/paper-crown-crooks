import os,sys
KIT=os.path.dirname(os.path.abspath(__file__))
import cv2,numpy as np,json,math,random,subprocess,sys,os
EP=os.environ.get('EP','1')
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1)
M=json.load(open(f'v{EP}.json'));W,H,FPS=1080,1920,30
m=lambda i:M[i]['start'];e=lambda i:M[i]['end']
END=M[-1]['end']+2.6;N=int(END*FPS)
C={}
def lay(n):
    if n not in C:
        a=cv2.imread(f'lay/{n}.png',cv2.IMREAD_UNCHANGED);a=cv2.cvtColor(a,cv2.COLOR_BGRA2RGBA)
        al=a[...,3:].astype(np.uint16);a[...,:3]=(a[...,:3].astype(np.uint16)*al//255).astype(np.uint8);C[n]=a
    return C[n]
def put(f,n,x,y,s=1,r=0,al=1):
    if s<=.01 or al<=0:return
    a=lay(n) if isinstance(n,str) else n;h,w=a.shape[:2];c,q=math.cos(math.radians(r))*s,math.sin(math.radians(r))*s
    bw=(abs(c)*w+abs(q)*h)/2;bh=(abs(q)*w+abs(c)*h)/2
    x0,x1,y0,y1=max(0,int(x-bw)-1),min(f.shape[1],int(x+bw)+2),max(0,int(y-bh)-1),min(f.shape[0],int(y+bh)+2)
    if x1<=x0 or y1<=y0:return
    A=np.float32([[c,-q,x-x0-c*w/2+q*h/2],[q,c,y-y0-q*w/2-c*h/2]])
    t=cv2.warpAffine(a,A,(x1-x0,y1-y0),flags=cv2.INTER_AREA if s<.5 else cv2.INTER_LINEAR)
    if al<1:t=cv2.convertScaleAbs(t,alpha=al)
    inv=cv2.cvtColor(255-t[...,3],cv2.COLOR_GRAY2RGB);R=f[y0:y1,x0:x1]
    cv2.add(t[...,:3],cv2.multiply(R,inv,scale=1/255),dst=R)
cl=lambda v:max(0,min(1,v))
def out(t,d=.35):k=1-cl(t/d);return 1-k**3
def pop(t,d=.32):
    if t<=0:return 0
    k=cl(t/d)-1;return 1+2.4*k**3+1.4*k**2
def slam(t,d=.14):return 0 if t<0 else 1+(1-cl(t/d))**2*1.8
def bg(f,n,t,z=.03,x=0,y=0):put(f,n,540+x,960+y,1+z*t/3)
def mac(f,t,x,y,s,r=0,cr=1,cy=0,mood='mac'):
    if (t+.4)%2.7<.12:mood='mac_blink'
    b=math.sin(t*2.6)*5;y+=b;r+=math.sin(t*1.7)*.8
    put(f,mood,x,y,s,r)
    if cr:
        dx,dy=6*s,-(660-215)*s;a=math.radians(r);put(f,'crown',x+dx*math.cos(a)-dy*math.sin(a),y+dx*math.sin(a)+dy*math.cos(a)+cy,s*.84,r-3+cr-1)
# ---- shared scene pieces for every story
def ocean(f,t,x=300,v=80,ship='ship'):
    w=lambda n,y,vv,p:put(f,n,540+((t*vv+p)%170)-85,y+math.sin(t*2.2+p)*9)
    w('w2',1290,-60,30);put(f,ship,x+t*v,930+math.sin(t*2)*16,.98,math.sin(t*1.6)*3);w('w1',1420,90,80);w('w3',1685,-130,10)
def crowd(f,t,y=1690,s=.98,up=1):
    for i,(n,x) in enumerate((('c_top',60),('c_bon',330),('c_cap',600),('c_top2',860),('c_bon',1080))):put(f,n,x,y+(1-up)*900+(i%2)*50+math.sin(t*2.4+i*1.7)*7,s)
def person(f,t,n,x,y,s=1.12,k=0,r=0):put(f,n,x,y+(1-pop(t-k,.45))*1100+math.sin(t*2.4+x)*6,s,r+math.sin(t*1.7+x)*.8)
def rowpanel(f,t,i,t0,items):
    # i=0..2: one of three comic panels sliding in at t0; items=[(layer,x,scale,rot,delay)]
    n,y,d=(('p1',280,-1),('p2',700,1),('p3',1140,-1))[i]
    if t>=t0-.05:
        put(f,n,540+(1-out(t-t0+.05,.25))*1100*d,y)
        for o,x,s,r,dl in items:put(f,o,x,y,s*pop(t-t0-dl,.28),r)
def cont(f,q,badge):
    # 'to be continued' card; q = seconds since the last word + .35
    if q>0:
        cv2.convertScaleAbs(f,dst=f,alpha=1-.55*cl(q/.25));put(f,'tbc',540,640,pop(q),-2)
        if q>.45:put(f,badge,540,880,slam(q-.45)*1.35,-5)
def fin(f,q):
    if q>0:
        cv2.convertScaleAbs(f,dst=f,alpha=1-.6*cl(q/.25));put(f,'end',540,680,slam(q)*1.35,-5)
        if q>.5:put(f,'next',540,960,pop(q-.5)*1.1,2)
POPS=[];COINS=[];SEA=[];BUZZ=[];IMP=[];STOP=None
exec(open(f'ep{EP}.py').read())
FN=ImageFont.truetype(KIT+'/Bangers.ttf',104);CP=[]
for s in M:
    ws=s['text'].split();g=[];gs=[]
    for w in ws:
        g.append(w)
        if len(g)>=3 or w[-1] in ',.:' or len(' '.join(g))>14:gs.append(g);g=[]
    if g:gs.append(g)
    tot=sum(len(w)+2 for w in ws);p=s['start'];d=s['end']-s['start']
    for g in gs:
        L=[]
        for w in g:
            q=(len(w)+2)/tot*d;L.append((w.upper(),p));p+=q
        CP.append((L[0][1],p,[a for a,_ in L],[b for _,b in L]))
CP=[(a,min(b+.25,CP[i+1][0]) if i+1<len(CP) else b+.3,w,x) for i,(a,b,w,x) in enumerate(CP)]
CC={}
def cap(i,k):
    if (i,k) not in CC:
        ws=CP[i][2];im=Image.new('RGBA',(1080,190));d=ImageDraw.Draw(im);sp=26;wd=[d.textlength(w,font=FN) for w in ws];x=540-(sum(wd)+sp*(len(ws)-1))/2
        for off in (6,0):
            X=x
            for j,w in enumerate(ws):
                d.text((X,35+off),w,font=FN,fill=((255,205,50) if j==k else (255,250,235))if off==0 else (28,19,38),stroke_width=13,stroke_fill=(28,19,38));X+=wd[j]+sp
        a=np.array(im);al=a[...,3:].astype(np.uint16);a[...,:3]=(a[...,:3]*al//255).astype(np.uint8);CC[i,k]=a
    return CC[i,k]
g=np.random.RandomState(1).normal(0,1,(H//2,W//2)).astype(np.float32);g=cv2.resize(cv2.GaussianBlur(g,(0,0),.8),(W,H));GR=np.clip(247+g*9,225,255).astype(np.uint8);GR=cv2.merge([GR,GR,GR])
def frame(n):
    t=n/FPS;i=max(j for j,(a,_) in enumerate(SC) if a<=t+1e-6);a,fn=SC[i]
    f=np.zeros((H,W,3),np.uint8);fn(f,t-a);k=(t-a)/.27
    if i and k<1:
        p=np.zeros((H,W,3),np.uint8);SC[i-1][1](p,t-SC[i-1][0]);o=int((1-(1-(1-k)**3))*(W+50));d=1 if i%2 else -1
        q=np.full((H,W,3),(214,231,246)[::-1],np.uint8);ox=o*d
        def sl(src,x):
            u,v=max(0,x),min(W,x+W)
            if v>u:q[:,u:v]=src[:,u-x:v-x]
        sl(f,ox);sl(p,ox-d*(W+50));
        for b in (ox if d>0 else ox+W, ox-50 if d>0 else ox+W+50):cv2.rectangle(q,(b-6,0),(b+6,H),(28,19,38),-1)
        f=q
    for b in IMP:
        if 0<=t-b<.25:
            s=16*(1-(t-b)/.25);f=cv2.warpAffine(f,np.float32([[1,0,s*math.sin(n*2.9)],[0,1,s*math.cos(n*3.7)]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    for j,(x,y,ws,ts) in enumerate(CP):
        if x<=t<y:put(f,cap(j,max(z for z,b in enumerate(ts) if b<=t+1e-6)),530,1500,.88+.12*pop(t-x+.03,.16));break
    return cv2.multiply(f,GR,scale=1/255)
if __name__=='__main__':
    if sys.argv[1]=='st':
        ts=[float(x) for x in sys.argv[2:]];S=[cv2.resize(frame(int(t*FPS)),(360,640),interpolation=cv2.INTER_AREA) for t in ts];r=6
        while len(S)%r:S.append(np.zeros_like(S[0]))
        Image.fromarray(np.vstack([np.hstack(S[i:i+r]) for i in range(0,len(S),r)])).save(f'st{EP}.png')
    else:
        a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
        p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -vf scale=out_color_matrix=bt709 -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -threads 1 tmp_{o}'.split(),stdin=subprocess.PIPE)
        for n in range(a,b):p.stdin.write(frame(n).tobytes())
        p.stdin.close();assert p.wait()==0;import os;os.rename('tmp_'+o,o)
