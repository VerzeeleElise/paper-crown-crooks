B=.15
def seaship(f,t,x=300,v=80):
    w=lambda n,y,vv,p:put(f,n,540+((t*vv+p)%170)-85,y+math.sin(t*2.2+p)*9)
    w('w2',1290,-60,30);put(f,'ship',x+t*v,930+math.sin(t*2)*16,.98,math.sin(t*1.6)*3);w('w1',1420,90,80);w('w3',1685,-130,10)
def backs(f,t,y=1690,s=.98,up=1):
    for i,(n,x) in enumerate((('c_top',60),('c_bon',330),('c_cap',600),('c_top2',860),('c_bon',1080))):put(f,n,x,y+(1-up)*900+(i%2)*50+math.sin(t*2.4+i*1.7)*7,s)
def a0(f,t):
    bg(f,'bg_sky',t);seaship(f,t);put(f,'seventy',755,330,pop(t-.25)*1.05,6)
    if t>1.9:put(f,'hole',330,330,.42*slam(t-1.9),-8)
def a1(f,t):bg(f,'bg_day',t,.06);backs(f,t,1690,.98,out(t,.5))
def a2(f,t):
    bg(f,'bg_gold',t);put(f,'framed',540,800+math.sin(t*2)*8,1.0*pop(t-.05,.4),-3)
    if t>.9:put(f,'pop',900,350,.0)
def a3(f,t):bg(f,'bg_deep',t,.14);backs(f,t,1740,.9)
def a4(f,t):
    put(f,'bg_page',540,960);b=m(5)-m(4);c=m(6)-m(4)
    for n,t0,y,d,o in (('p1',0,280,-1,'road'),('p2',b,700,1,'house'),('p3',c,1140,-1,'bank')):
        if t>=t0-.05:
            put(f,n,540+(1-out(t-t0+.05,.25))*1100*d,y);put(f,o,370,y,.6*pop(t-t0-.05,.25));put(f,'x',735,y,.68*slam(t-t0-.42) if t>t0+.42 else 0,6*d)
def a5(f,t):
    bg(f,'bg_camp',t);g=1+.06*math.sin(t*13);put(f,'fire',800,1240-20*(g-1)*8,.8*g,math.sin(t*9)*3);backs(f,t,1800,.86)
def a6(f,t):
    bg(f,'bg_sea',t);k=t/max(.1,m(9)-m(8));put(f,'ship',420+k*150,830+math.sin(t*2)*6,.42+.12*k,math.sin(t*1.6)*2)
    put(f,'w2',540+((t*50)%170)-85,1185,1);put(f,'scope',540+math.sin(t*1.3)*14,960+math.cos(t*1.7)*12,1.0);put(f,'march',360,190,pop(t-.15),-3)
def a7(f,t):
    q=t-(m(10)-m(9));bg(f,'bg_sky',t);seaship(f,t,240,70)
    if q>.3:put(f,'p200',720,300,pop(q-.3)*1.1,6)
    k=e(10)-m(9)-1.5
    if t>k:put(f,'book',540,900+(1-pop(t-k,.4))*1300,1.05,-6+math.sin(t*3)*2)
def a8(f,t):
    bg(f,'bg_sick',t);put(f,'mosq',560+(1-out(t,.6))*900+math.sin(t*3)*40,780+math.sin(t*5)*50,1.35,math.sin(t*4)*6);backs(f,t,1780,.86)
def a9(f,t):bg(f,'bg_sky',t);seaship(f,t,440,-60);put(f,'belize',370,190,pop(t-.7),-3)
def a10(f,t):
    bg(f,'bg_teal',t,.0);d=e(13)-m(13);put(f,'key',540,190,pop(t-.2),-1)
    for i in range(50):
        r,c=divmod(i,8);n=i+0;x=540+(c-3.5)*122;y=370+r*158
        if i>=48:x=540+(c-.5)*122
        s=pop(t-.1-i*.012,.2);gone=i>=9 and t>d*.52+(i-9)*.022
        put(f,'m_dark' if gone else f'm{i%3}',x,y+(10 if gone else math.sin(t*5+i)*4),s*.93)
def a11(f,t):
    bg(f,'bg_london',t,.04)
    for n,x,k in (('f_m',290,.1),('f_w',790,.35)):put(f,n,x,1365+(1-pop(t-k,.45))*900+math.sin(t*2+x)*5,1.12)
    q=t-(e(14)-m(14))-.35
    if q>0:
        cv2.convertScaleAbs(f,dst=f,alpha=1-.55*cl(q/.25));put(f,'tbc',540,640,pop(q),-2)
        if q>.45:put(f,'part3',540,880,slam(q-.45)*1.35,-5)
SC=[(0,a0)]+[(m(i)-B,fn) for i,fn in ((1,a1),(2,a2),(3,a3),(4,a4),(7,a5),(8,a6),(9,a7),(11,a8),(12,a9),(13,a10),(14,a11))]
IMP=[1.93]+[m(i)-B+.45 for i in(4,5,6)]+[e(14)+.68]
POPS=[.25,m(2),m(8),m(10)+.3,e(10)-1.4,m(12)+.55,m(14)-.05,m(14)+.2,e(14)+.2];COINS=[];STOP=m(11)-B
SEA=[(0,m(2)-B),(m(8)-B,m(11)-B),(m(12)-B,m(13)-B)];BUZZ=[(m(11)-B,m(12)-.3)]
