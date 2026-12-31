exec(open('common.py').read())
SW=2.1
def c0(f,t):
    bg(f,'bg_sick',t)
    if t<SW:put(f,'want',540,790,.15+.98*out(t,.45),-4-360*(1-out(t,.45)))
    else:put(f,'want2',540,790,1.13+.25*(1-out(t-SW,.25)),3)
def c1(f,t):
    bg(f,'bg_rat',t,.05);bust(f,t,540,1275,1.0,'cap');put(f,'name',540,200,pop(t-.2)*1.15,-3);put(f,'bag',890,1270+(1-pop(t-1.4,.35))*900,.75,6)
def c2(f,t):
    bg(f,'bg_ber',t,.04);q=t-.8;bust(f,t,540,1240,1.1,'cap' if q<0 else 'shoe')
    if 0<=q<.3:put(f,'pop',540,850,1+q*8,q*200,1-q/.3)
    put(f,'bag',890,1270,.75,6)
def c3(f,t):
    bg(f,'bg_gold',t);put(f,'cal',540,760+(1-pop(t,.3))*900,1.25,-2);n=min(10,1+int(max(0,t-.2)*9));put(f,f'n{n}',540,880,1.25,-2)
    if t>1.35:put(f,'caught',540,860,slam(t-1.35)*1.25,-9)
def c4(f,t):bg(f,'bg_cell',t);who(f,t,'f_cell',540,1.2);bub(f,t,'b_sho',610,310,1.35,-4,2.2)
def c5(f,t):
    bg(f,'bg_red',t);k=cl((t-.55)/.14);put(f,'gavel',560,880-60*(1-k),1.1,22*(1-k));put(f,'block',420,1230,1.25);put(f,'four',540,380,slam(t-1.2)*1.45,-4)
def c6(f,t):bg(f,'bg_teal',t);put(f,'zeit',540,640,.95*pop(t-.05,.35)+.01*t,-4);crowd(f,t,1640,.98,out(t,.5))
def c7(f,t):
    bg(f,'bg_off',t,.03);who(f,t,'f_kai',540,1.12);h=2.0
    if t<h:bub(f,t,'b_ha',760,300,1.0,5,.7)
    else:put(f,'free',540,330,slam(t-3.3)*1.3,-6)
def c8(f,t):bg(f,'bg_tour',t,.03);bust(f,t,540,1230,.85,'cap');put(f,'ontour',540,250,pop(t-1.0)*1.1,-2);crowd(f,t,1720,.9,out(t,.5))
def c9(f,t):
    bg(f,'bg_mus',t,.03);put(f,'block',540,1480,1.6);put(f,'cap_wide',540,860,.85);put(f,'rope',540,1050,1.0);put(f,'lon',540,230,pop(t-1.4)*1.3,-3)
def c10(f,t):bg(f,'bg_lux',t,.03);put(f,'auto',-450+out(t,2.8)*1010,1160+math.sin(t*20)*3,.98,math.sin(t*9)*.5);put(f,'luxb',540,240,pop(t-.7)*1.25,-3)
def c11(f,t):bg(f,'bg_rat',t,.04);put(f,'statue',540,800+(1-out(t-.1,.5))*1500,.82)
def c12(f,t):
    put(f,'bg_page',540,960);b=m(13)-m(12);c=m(14)-m(12)
    for i,t0,o,s,tag in((0,0,'pcap',.75,'fakeb'),(1,b,'orders',.52,'fakeb'),(2,c,'statue',.22,'realb')):
        rowpanel(f,t,i,t0,[(o,370,s,-4 if i<2 else 0,.08)]);w=.75
        if t>t0+w:put(f,tag,760,(290,710,1150)[i],slam(t-t0-w)*1.15,7)
    fin(f,t-(e(14)-m(12))-.5)
END=e(14)+3.0;N=int(END*FPS)
SC=[(0,c0)]+[(m(i)-B,x) for i,x in((1,c1),(2,c2),(3,c3),(4,c4),(5,c5),(6,c6),(7,c7),(8,c8),(9,c9),(10,c10),(11,c11),(12,c12))]
IMP=[SW,m(3)-B+1.38,m(5)-B+.68,m(5)-B+1.23,m(7)-B+3.33,m(12)+.63,m(13)+.63,m(14)+.63,e(14)+.38]
POPS=[m(1),m(1)+1.25,m(2)+.65,m(4)+2.05,m(6),m(7)+.55,m(8)+.85,m(9)+1.25,m(10)+.55,e(14)+.85];COINS=[m(1)+1.4];STOP=m(12)-B
