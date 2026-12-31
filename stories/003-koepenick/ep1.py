exec(open('common.py').read())
def a0(f,t):bg(f,'bg_rat',t,.05);bust(f,t,540,1275+(1-out(t,.35))*700,1.0,'cap')
def a1(f,t):bg(f,'bg_ber',t,.04);put(f,'y1906',400,200,pop(t-.12),-3)
def a2(f,t):
    bg(f,'bg_ber',t+2,.04);bust(f,t,540,1240+(1-pop(t-.05,.45))*1000,1.1,'shoe');put(f,'name',540,210,pop(t-.35)*1.15,-3);bub(f,t,'broke',820,470,1.1,8,2.4)
def a3(f,t):bg(f,'bg_cell',t);bust(f,t,540,1240,1.1,'shoe');put(f,'bars',540,960-(1-out(t-.3,.3))*1900);put(f,'half',540,430,slam(t-1.3)*1.35,-4)
def a4(f,t):
    bg(f,'bg_teal',t);who(f,t,'f_pol',290);k=t-2.0;bust(f,t,790+max(0,k-.9)*900,1300+(1-pop(t-.2,.4))*900,.95,'shoe_wide' if k>0 else 'shoe');bub(f,t,'b_out',600,350,1.35,-4,2.0)
def a5(f,t):bg(f,'bg_shop',t,.05);bust(f,t,540,1275+(1-pop(t-.3,.45))*900,1.0,'shoe' if t<2.6 else 'shoe_wide')
def a6(f,t):
    put(f,'bg_page',540,960);rowpanel(f,t,0,0,[('pcap',540,.85,-5,.12)]);rowpanel(f,t,1,1.1,[('coat',540,.39,4,.12)]);rowpanel(f,t,2,2.2,[('cap',540,.3,0,.15)])
def a7(f,t):
    bg(f,'bg_red',t);who(f,t,'s_b',930,1.0,.25);who(f,t,'s_a',700,1.12,.1);bust(f,t,280,1275,1.0,'cap');bub(f,t,'b_fol',400,330,1.3,-4,2.2)
def a8(f,t):
    bg(f,'bg_gold',t);squad(f,t,420+t*80,960,1.05,k=5)
def a10(f,t):
    bg(f,'bg_rail',t,.03);x=-500+out(t,2.6)*950
    put(f,'train',x,1040+math.sin(t*22)*3,.95)
    for i in range(4):
        q=(t*1.3+i/4)%1;put(f,'puff',x+640-q*260,700-q*330,.35+q*.9,q*40,1-q)
    put(f,'kop',540,250,pop(t-2.1)*1.35,-3)
def a11(f,t):
    bg(f,'bg_teal',t);who(f,t,'s_c',200,1.0);who(f,t,'s_a',880,1.0,.05);bust(f,t,540,1275,1.0,'cap')
    for i,x in enumerate((200,540,880)):put(f,'beer',x,560+(1-pop(t-.35-i*.12))*1500-abs(math.sin(t*4+i))*22,.68,(-6,3,6)[i])
def a12(f,t):
    bg(f,'bg_rat',t,.05);squad(f,t,180+t*190,1130,.8)
    cont(f,t-(e(12)-m(12))-.35,'part2')
SC=[(0,a0)]+[(m(i)-B,x) for i,x in((1,a1),(2,a2),(3,a3),(4,a4),(5,a5),(6,a6),(7,a7),(8,a8),(10,a10),(11,a11),(12,a12))]
IMP=[m(3)+.2,m(3)-B+1.33,m(4)-B+2.0,e(12)+.68]
POPS=[m(1),m(2)+.25,m(2)+2.3,m(4)+1.85,m(6),m(6)+1.1,m(6)+2.2,m(7)+2.1,m(10)+2,m(11)+.2,m(11)+.35,m(11)+.45,e(12)+.2];COINS=[m(11)+.6]
STOP=m(12)-B
