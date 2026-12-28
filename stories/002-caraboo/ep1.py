exec(open('common.py').read())
def a0(f,t):bg(f,'bg_gold',t);car(f,t,540,790,.8);put(f,'balcony',540,1185,.9);crowd(f,t,1650)
def a1(f,t):
    bg(f,'bg_red',t);person(f,t,'f_mag',290,1365);person(f,t,'f_wife',790,1365,k=.1);bub(f,t,'pop',290,560,1.0,0,.5);bub(f,t,'pop',790,560,1.0,20,.8)
    bub(f,t,'qm',290,570,.75,-6,.5);bub(f,t,'qm',790,570,.75,8,.8)
def a2(f,t):
    bg(f,'bg_village',t,.04);put(f,'eng_box',385,190,pop(t-.12),-3);q=t-(m(3)-m(2))
    if q>-.1:k=out(q+.1,1.6);car(f,t,1300-740*k,1300-abs(math.sin(q*8))*24*(1-k)-0,1.0)
def a4(f,t):bg(f,'bg_teal',t);car(f,t,540,1330,1.1,0,'car_wide' if t>1 else 'car');bub(f,t,'b_what',560,430,1.25,-4,.35)
def a5(f,t):bg(f,'bg_gold',t);person(f,t,'f_mag',540,1340,1.25);bub(f,t,'b_beg',600,410,1.35,-4,.5)
def a6(f,t):bg(f,'bg_teal',t);person(f,t,'f_wife',270,1365,1.12);k=out(t-.7,.4);car(f,t,800+(1-k)*800,1330,.98)
def a7(f,t):bg(f,'bg_red',t,.5);car(f,t,540,1300,1.25,0,'car_wide');put(f,'b_car',610,330,slam(t-.05)*1.35,-4)
def a8(f,t):bg(f,'bg_sky',t);person(f,t,'f_sail',540,1340,1.25);bub(f,t,'b_und',610,400,1.3,-4,1.6)
def a9(f,t):bg(f,'bg_gold',t);car(f,t,540,1330,1.15);put(f,'javasu',540,230,pop(t-1.0)*1.12,-2);put(f,'crown',540,540-(1-cl((t-1.9)/.28)**2)*1000,.62,-3) if t>1.9 else None
def a10(f,t):
    bg(f,'bg_sick',t);ocean(f,t,300,40,'pirate');q=t-(m(10)-m(10)+2.0)
    if q>0:put(f,'splash',840,1330,pop(q)*1.0,0)
    if 0<q-.0:put(f,'car',840,1330+(1-pop(q-.35,.4))*300,.34) if q>.35 else None
    if q>0:put(f,'w3',540+((t*-130+10)%170)-85,1685+math.sin(t*2.2+10)*9)
def a11(f,t):bg(f,'bg_manor',t,.05);car(f,t,540,1230,.72);crowd(f,t,1720,.98,out(t,.5))
def a12(f,t):
    bg(f,'bg_teal',t);z=1+.02*t;put(f,'map',540,800,1.08*z,-2);put(f,'blankmap',530,790,z,-2);q=t-(m(12)-m(12)+3.0)
    if q>0:put(f,'nomap',540,800,slam(q)*1.15,-8)
    cont(f,t-(e(12)-m(12))-.35,'part2')
SC=[(0,a0)]+[(m(i)-B,x) for i,x in((1,a1),(2,a2),(4,a4),(5,a5),(6,a6),(7,a7),(8,a8),(9,a9),(10,a10),(11,a11),(12,a12))]
IMP=[m(7)-B+.08,m(9)-B+2.2,m(12)-B+3.03,e(12)+.68]
POPS=[m(1)+.35,m(1)+.65,m(2),m(4)+.2,m(5)+.35,m(6)+.55,m(8)+1.45,m(9)+.85,m(10)+1.85,e(12)+.2];COINS=[];SEA=[(m(10)-B,m(11)-B)]
STOP=m(12)-B
