exec(open('common.py').read())
def c0(f,t):bg(f,'bg_red',t);k=out(t,.5);person(f,t,'f_neale',290,1365,1.12);car(f,t,800+(1-k)*800,1330,.98,0,'car_wide' if t>1.5 else 'car')
def c1(f,t):
    bg(f,'bg_sick',t);q=t-.75;car(f,t,540,1330,1.15,0,'car' if q<0 else 'mary')
    if 0<=q<.3:put(f,'pop',540,850,1+q*8,q*200,1-q/.3)
    if q>.15:put(f,'mary_box',540,260,slam(q-.15)*1.3,-3)
def c2(f,t):
    bg(f,'bg_village',t,.04);q=t-2.2
    if q>0:put(f,'shoe',540,1010+(1-pop(q,.35))*900,1.25,-3)
    else:put(f,'blankmap',540,900,.8*pop(t-.2),-4);put(f,'x',540,900,slam(t-1.2)*1.2,4) if t>1.2 else None
    if t>3.2:put(f,'devon',400,190,pop(t-3.2)*1.1,-3)
def c3(f,t):bg(f,'bg_teal',t);car(f,t,540,1330,1.15,0,'mary');bub(f,t,'b_joke',600,400,1.3,-4,2.0)
def c4(f,t):bg(f,'bg_gold',t);person(f,t,'f_wife',540,1340,1.25);bub(f,t,'pop',540,400,1.2,0,.5);bub(f,t,'qm',540,410,1.0,6,.5)
def c5(f,t):bg(f,'bg_sky',t);ocean(f,t,260,60);put(f,'usa',620,300,pop(t-1.1)*1.15,4)
def c6(f,t):bg(f,'bg_teal',t);car(f,t,540,1330,1.15,0,'mary');put(f,'hero',540,300,pop(t-1.9)*1.4,-5+math.sin(t*4)*2);put(f,'crown',540,560-(1-cl((t-3.3)/.28)**2)*1000,.62,-3) if t>3.3 else None
def c7(f,t):bg(f,'bg_stage',t,.03);car(f,t,540,1320,.95,0,'car_wide' if t<2.3 else 'car');crowd(f,t,1780+(cl((t-2.4)/.8)*700),.9)
def c8(f,t):bg(f,'bg_london',t,.04);put(f,'bris_box',330,190,pop(t-.3),-3);car(f,t,540,1330+(1-pop(t-.4,.45))*1000,1.1,0,'mary')
def c9(f,t):bg(f,'bg_gold',t);put(f,'jar',540,820+(1-pop(t,.35))*900,1.45,math.sin(t*5)*2)
def c10(f,t):
    put(f,'bg_page',540,960);b=m(11)-m(10);c=m(12)-m(10)
    for i,t0,o,s,tag in((0,0,'blankmap',.44,'fakeb'),(1,b,'script',.4,'fakeb'),(2,c,'crown',.72,'hers')):
        rowpanel(f,t,i,t0,[(o,390,s,-4,.08)]);w=.7 if i<2 else 1.25
        if t>t0+w:put(f,tag,790,(340,760,1200)[i],slam(t-t0-w)*1.05,7)
    fin(f,t-(e(12)-m(10))-.5)
END=e(12)+3.0;N=int(END*FPS)
SC=[(0,c0)]+[(m(i)-B,x) for i,x in((1,c1),(2,c2),(3,c3),(4,c4),(5,c5),(6,c6),(7,c7),(8,c8),(9,c9),(10,c10))]
IMP=[m(1)-B+.93,m(2)-B+1.23,m(6)-B+3.58,m(10)+.58,m(11)+.58,m(12)+1.13,e(12)+.38]
POPS=[m(1)+.6,m(2)+2.05,m(2)+3.05,m(3)+1.85,m(4)+.35,m(5)+.95,m(6)+1.75,m(8)+.15,m(8)+.3,m(9),e(12)+.85];SEA=[(m(5)-B,m(6)-B)];STOP=m(10)-B
