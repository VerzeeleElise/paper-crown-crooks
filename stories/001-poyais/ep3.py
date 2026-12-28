B=.15
def faces(f,t,y=1470,s=1.12):
    for n,x,k in (('f_m',290,0),('f_w',790,.15)):put(f,n,x,y+(1-pop(t-k,.4))*900+math.sin(t*2.4+x)*6,s)
def b0(f,t):
    bg(f,'bg_gold',t);mac(f,t,540,1290,1.2,-2)
    q=t-1.75
    if q>0:
        bg(f,'bg_sick',t)
        for i,(x,y,s) in enumerate(((200,560,.8),(540,500,.8),(880,560,.8),(330,860,1.05),(750,860,1.05),(540,1200,1.3))):put(f,'grave',x,y+(1-pop(q-i*.05,.3))*700,s,(i%3-1)*4)
def b1(f,t):
    bg(f,'bg_teal',t);faces(f,t,1365);put(f,'pop',540,430,pop(t-.4)*1.25,math.sin(t*3)*4);put(f,QM,540,440,pop(t-.4)*1.0,6)
QM=None
def _q():
    im=Image.new('RGBA',(300,400));ImageDraw.Draw(im).text((70,0),'?',font=ImageFont.truetype(KIT+'/Bangers.ttf',330),fill=(217,56,44,255),stroke_width=12,stroke_fill=(28,19,38,255));a=np.array(im);a[...,:3]=(a[...,:3].astype(np.uint16)*a[...,3:]//255).astype(np.uint8);return a
QM=_q()
def b2(f,t):
    bg(f,'bg_red',t);k=cl(t/.6);put(f,'paper',540,790,.15+.98*out(t,.6)+.01*t,-6-720*(1-out(t,.6)))
def b3(f,t):
    bg(f,'bg_teal',t);faces(f,t,1365);q=t-(m(4)-m(3))
    if t>.8:put(f,'b_inn',320,640,pop(t-.8)*1.1,-4)
    if q>.5:put(f,'b_his',750,330,pop(q-.5)*1.1,4)
def b4(f,t):
    bg(f,'bg_gold',t);q=t-.75;put(f,'crown',540,1020-max(0,1)*0,.0)
    if q<0:mac(f,t,540,800+0,.72,0)
    elif q<.35:mac(f,t,540,800+q*q*9000,.72,0)
    put(f,'balcony',540,1185,.9)
    if q>.25:put(f,'empty',540,700,pop(q-.25)*1.15,-6)
    for i,(n,x) in enumerate((('c_top',60),('c_bon',330),('c_cap',600),('c_top2',860),('c_bon',1080))):put(f,n,x,1650+(i%2)*50+math.sin(t*4+i*1.7)*13,.98)
def b5(f,t):
    bg(f,'bg_paris',t,.05);k=out(t,.45);mac(f,t,365,1290+(1-k)*900,1.12,-2);r=5+math.sin(t*3)*1.5
    y=1010+(1-pop(t-.45,.4))*1100;put(f,'avendre',765,y,.86,r);put(f,'handup',775,y+500,1,r);put(f,'par_box',365,190,pop(t-.12),-3)
def b6(f,t):
    bg(f,'bg_sick',t);mac(f,t,540,1290,1.2,0,1,0,'mac_wide' if .7<t<1.6 else 'mac');q=t-.55
    if q>-.3:put(f,'bars',540,960-(1-cl((q+.3)/.3)**2)*1950)
def b7(f,t):
    q=t-(m(9)-m(8));bg(f,'bg_red',t);put(f,'block',540,1165,1.3)
    a=-28 if q<0 else 0
    hit=[.35,.62];r=-34
    for h in hit:
        if abs(t-h)<.12:r=-34+34*(1-abs(t-h)/.12)
    put(f,'gavel',560,850+r*4+136,1.05,-r*.0+(-r)*.9)
    if q>0:put(f,'notg',540,480,slam(q)*1.0,-6)
YR=[1827,1829,1831,1833,1835,1837]
def b8(f,t):
    bg(f,'bg_teal',t)
    for i in (0,1,3,4,5,7,8,9,2,6):
        if i==2:mac(f,t,540,1330,1.05,0)
        k=t-i*.2
        if k>0:put(f,'deed',150+(i*347)%800,-150+k*820,.7,(-1)**i*12+math.sin(k*4)*14)
    put(f,f'y{YR[min(5,int(t/.4))]}',540,230,1.25*pop((t%.4 if t<2.0 else t-2.0)+.12,.2),-2)
def b9(f,t):
    bg(f,'bg_day',t,.05);k=out(t-.9,.5);mac(f,t,540,1300+(1-k)*1100,1.1,0,0)
    if t>1.7:put(f,'bicorne',545,1300-430*1.1+4-18+math.sin((t+0)*2.6)*5-(1-cl((t-1.7)/.25)**2)*900,.98,math.sin(t*1.7)*.8)
    put(f,'ven_box',415,190,pop(t-.5),-3)
def b10(f,t):
    bg(f,'bg_gold',t);mac(f,t,540,1300,1.1,0,0);put(f,'bicorne',545,1300-444+math.sin(t*2.6)*5,.98,math.sin(t*1.7)*.8)
    put(f,'pension',540,230,pop(t-.25)*1.35,-2);put(f,'hand_coin',-20+(1-pop(t-.5,.4))*-900,1330,.85,-6)
def b11(f,t):
    bg(f,'bg_cath',t,.04);put(f,'coffin',540,1270+(1-out(t-.7,.6))*900,.78)
    for x,fl in ((130,1),(960,1)):put(f,'cannon',x,1700,.8,0)
    d=e(13)-m(13)
    for i,h in enumerate((d*.6,d*.85)):
        k=t-h
        if 0<k<1.4:put(f,'smoke',(330,1000)[i]+k*90,1580-k*140,.6+k*.9,k*20,1-k/1.4);k<.12 and put(f,'pop',(330,1000)[i],1610,.8,k*300)
def b12(f,t):
    put(f,'bg_page',540,960);b=m(15)-m(14);c=m(16)-m(14)
    for n,t0,y,d,o,s,tag in (('p1',0,280,-1,'land',.45,'fakeb'),('p2',b,700,1,'crown',.72,'paperb'),('p3',c,1140,-1,'coffin',.62,'realb')):
        if t>=t0-.05:
            put(f,n,540+(1-out(t-t0+.05,.25))*1100*d,y);put(f,o,400,y,s*pop(t-t0-.08,.3),-4)
            if t>t0+.7:put(f,tag,790,y+60,slam(t-t0-.7)*1.05,7)
    q=t-(e(16)-m(14))-.5
    if q>0:
        cv2.convertScaleAbs(f,dst=f,alpha=1-.6*cl(q/.25));put(f,'end',540,680,slam(q)*1.35,-5)
        if q>.5:put(f,'next',540,960,pop(q-.5)*1.1,2)
END=e(16)+3.0;N=int(END*FPS)
SC=[(0,b0)]+[(m(i)-B,fn) for i,fn in ((1,b1),(2,b2),(3,b3),(5,b4),(6,b5),(7,b6),(8,b7),(10,b8),(11,b9),(12,b10),(13,b11),(14,b12))]
IMP=[m(7)+.43,m(8)-B+.35,m(8)-B+.62,m(9)-B+.03,m(13)-B+(e(13)-m(13))*.6,m(13)-B+(e(13)-m(13))*.85,m(14)+.58,m(15)+.58,m(16)+.58,e(16)+.38]
POPS=[m(1)+.25,m(3)+.65,m(4)+.35,m(5)+.85,m(6)+.3,m(11)+.35,m(12)+.1,e(16)+.85]+[m(10)-B+.4*i for i in range(6)];COINS=[m(12)+.4,m(12)+.55,m(12)+.7];STOP=m(13)-B;SEA=[];BUZZ=[]
