def s0(f,t):
    bg(f,'bg_gold',t);k=out(t+.12,.45)
    mac(f,t,365,1290+(1-k)*300,1.12,-2)
    y=1010+(1-pop(t-.1,.4))*900;r=5+math.sin(t*3)*1.5
    put(f,'placard',765,y,.86,r);put(f,'handup',775,y+500,1.0,r)
    q=t-(e(0)-.62)
    if q>0:put(f,'sold',735,y-150,slam(q)*.98,-13)
def s1(f,t):
    bg(f,'bg_teal',t);z=1+.02*t;put(f,'map',540,800,1.08*z,-2)
    put(f,'hole',530,790,1.0*z,-2)
    q=t-.75
    if q<0:put(f,'land',530,790,1.0*z,-2+math.sin(t*50)*(1.2 if q>-.35 else 0))
    else:put(f,'land',530+q*160,790+2600*q*q-300*q,1.0*z,-2+q*75)
def s2(f,t):
    bg(f,'bg_london',t,.05,0,-20*t)
    q=t-(m(3)-m(2))
    if q>-.1:mac(f,t,560,1330+(1-pop(q+.1,.45))*1100,1.02,0,0)
    put(f,'lon_box',360,190,pop(t-.12),-3)
    if q>.3:put(f,'name_box',660,340,pop(q-.3),2)
def s3(f,t):
    bg(f,'bg_red',t);q=t-.75
    c=1 if q>0 else 0
    cy=-(1-cl(q/.28)**2)*1100 if q<.28 else -abs(math.sin((q-.28)*9))*60*math.exp(-(q-.28)*6)
    mac(f,t,540,1290,1.3,0,1 if q>0 else 0,cy,'mac_wide' if .2<q<1.1 else 'mac')
    if t>1.35:put(f,'prince',540,215,pop(t-1.35),-2)
def s4(f,t):
    put(f,'bg_page',540,960);a=0;b=m(6)-m(5);c=m(7)-m(5)
    for n,t0,y,d in (('p1',0,280,-1),('p2',b,700,1),('p3',c,1140,-1)):
        k=out(t-t0+.05,.28)
        if t>=t0-.05:put(f,n,540+(1-k)*1100*d,y)
    z=1+.008*t
    if t>.12:put(f,'map',560,290,.47*pop(t-.12)*z,-7);put(f,'land',560,288,.45*pop(t-.12)*z,-7)
    if t>b+.12:put(f,'book',400,690,.56*pop(t-b-.12)*z,-6)
    if t>b+1.35:put(f,'pages',735,705,.95*pop(t-b-1.35),8+math.sin(t*4)*2)
    if t>c+.12:put(f,'framed',540,1140,.6*pop(t-c-.12)*z,2)
RN=random.Random(5);NT=[(RN.uniform(60,1020),RN.uniform(0,2.6),RN.uniform(-40,40),RN.uniform(.42,.75),RN.uniform(500,800),RN.uniform(1,3)) for _ in range(26)]
def s5(f,t):
    bg(f,'bg_teal',t);q=t-.9
    for i,(x,d,r,s,v,w) in enumerate(NT[:13]):
        k=q-d*.7
        if k>0:put(f,'note',x+math.sin(k*w*2)*70,-120+v*k,s*.8,r+math.sin(k*w*2.4)*28)
    b=abs(math.sin(t*6.3))**6*16;put(f,'press',560,900+b,1.0,0)
    k=(t*1.6)%1 if t>.5 else 0
    put(f,'note',530,1000+300*k*k+ (0 if t>.5 else 0),.8,-8*k) if t>.5 else None
    for i,(x,d,r,s,v,w) in enumerate(NT[13:]):
        k=q-d*.7
        if k>0:put(f,'note',x+math.sin(k*w*2)*90,-160+v*1.35*k,s*1.15,r+math.sin(k*w*2)*30)
def s6(f,t):
    bg(f,'bg_gold',t);mac(f,t,540,800,.72,0);put(f,'balcony',540,1185,.9)
    q=t-(m(11)-m(10))
    for i,(x,d) in enumerate(((130,.25),(420,.55),(690,.4),(950,.7))):
        if q>d-.2:put(f,('arm1','arm2')[i%2],x,1560+(1-pop(q-d+.2,.4))*900+math.sin(t*7+i)*14,.72,math.sin(t*5+i)*4+(-6 if x<540 else 6))
    for i,(n,x) in enumerate((('c_top',60),('c_bon',330),('c_cap',600),('c_top2',860),('c_bon',1080))):
        put(f,n,x,1650+(i%2)*50+math.sin(t*4+i*1.7)*13,.98)
def s7(f,t):
    bg(f,'bg_red',t);d=e(12)-m(12);a=out(t,.4);b=out(t-d*.45,.4)
    put(f,'hand_coin',310-(1-a)*900+math.sin(t*3)*8,560,1.12,-3)
    if t>.35:put(f,'real',800,390,pop(t-.35)*1.05,6)
    put(f,'hand_note',735+(1-b)*1000+math.sin(t*3+1)*8,1090,1.12,-3)
    if t>d*.45+.45:put(f,'fake',250,890,slam(t-d*.45-.45)*1.05,-8)
def s8(f,t):
    bg(f,'bg_sky',t);x=300+t*80;w=lambda n,y,v,p:put(f,n,540+((t*v+p)%170)-85,y+math.sin(t*2.2+p)*9)
    w('w2',1290,-60,30);put(f,'ship',x,930+math.sin(t*2)*16,.98,math.sin(t*1.6)*3);w('w1',1420,90,80);w('w3',1685,-130,10)
    if t>.35:put(f,'seventy',755,330,pop(t-.35)*1.05,6)
def s9(f,t):
    z=1+.02*t;put(f,'bg_beach',540,960,z);put(f,'shadow',610,1325,1.0);put(f,'crown',600,1262,.72,-14)
    put(f,'fg_jungle',540,960+20*t,1.0+.055*t)
    q=t-(e(14)-m(14))-.35
    if q>0:
        k=1-.55*cl(q/.25);cv2.convertScaleAbs(f,dst=f,alpha=k)
        put(f,'tbc',540,640,pop(q),-2)
        if q>.45:put(f,'part2',540,880,slam(q-.45)*1.35,-5)
SC=[(0,s0),(m(1)-.15,s1),(m(2)-.12,s2),(m(4)-.15,s3),(m(5)-.15,s4),(m(8)-.15,s5),(m(10)-.15,s6),(m(12)-.15,s7),(m(13)-.15,s8),(m(14)-.15,s9)]
IMP=[e(0)-.62+.03,m(12)-.15+(e(12)-m(12))*.45+.48,e(14)+.15+.35+.45-.15+.03, m(4)-.15+.75+.28]

S_=[a for a,_ in SC]
POPS=[S_[2]+.12,m(3)+.2,S_[4]+.12,m(6),m(6)+1.2,m(7),S_[3]+1.35,S_[7]+.35,S_[8]+.35,e(14)+.35];COINS=[m(11)+.1+i*.15 for i in range(4)]+[S_[7]+.15]
SEA=[(S_[8],END)];STOP=S_[9]
