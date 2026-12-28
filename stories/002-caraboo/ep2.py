exec(open('common.py').read())
def b0(f,t):bg(f,'bg_manor',t,.05);car(f,t,540,1330+(1-pop(t-.05,.45))*900,1.0);put(f,'weeks',540,260,pop(t-.6)*1.2,-4)
def b1(f,t):
    put(f,'bg_page',540,960);y2=m(2)-m(1);y3=m(3)-m(1)
    rowpanel(f,t,0,0,[('bed',300,.55,0,.1),('floor',760,.6,-2,.45)])
    if t>.7:put(f,'x',300,280,slam(t-.7)*.55,5)
    rowpanel(f,t,1,y2,[('tree',360,.3,0,.1)])
    if t>y2+.45:put(f,'car',360,640+(1-pop(t-y2-.45,.3))*60,.13);put(f,'foliage',360,692,.42)
    if t>y2+.6:put(f,'moon',770,690,pop(t-y2-.6)*1.0)
    rowpanel(f,t,2,y3,[('car_wide',300,.27,0,.1),('bow',740,.5,-4+math.sin(t*3)*3,.4)])
def b4(f,t):bg(f,'bg_red',t);car(f,t,540,790,.8);put(f,'balcony',540,1185,.9);crowd(f,t,1650,.98,out(t,.5))
def b5(f,t):
    bg(f,'bg_teal',t);put(f,'script',540,(850 if t<9 else 0)+(1-pop(t-.05,.4))*-1300,1.0+.01*t,-4+math.sin(t*1.5));q=t-(m(6)-m(5));h=t-(m(7)-m(5))
    put(f,'oxford',540,230,pop(t-1.5)*1.2,-2)
    if q>0 and h<0:put(f,'pop',540,860,pop(q)*1.4,t*20);put(f,'qm',540,870,pop(q)*1.1,6)
    if h>0:put(f,'humbug',540,850,slam(h)*1.15,-10)
def b8(f,t):bg(f,'bg_gold',t);car(f,t,540,1330,1.15);put(f,'crown',540,540-(1-cl((t-.4)/.28)**2)*1000,.62,-3) if t>.4 else None
def b9(f,t):bg(f,'bg_red',t);put(f,'news',540,790,.15+.98*out(t,.6)+.01*t,-6-720*(1-out(t,.6)))
def b10(f,t):bg(f,'bg_london',t,.04);put(f,'bris_box',330,190,pop(t-.3),-3);person(f,t,'f_neale',540,1340,1.25,.9)
def b11(f,t):
    bg(f,'bg_sick',t);person(f,t,'f_neale',290,1365,1.12);k=out(t-.6,.4);car(f,t,800+(1-k)*800,1330,.98,0,'car_wide');bub(f,t,'b_joke',760,400,1.1,4,1.1)
    cont(f,t-(e(11)-m(11))-.35,'part3')
SC=[(0,b0)]+[(m(i)-B,x) for i,x in((1,b1),(4,b4),(5,b5),(8,b8),(9,b9),(10,b10),(11,b11))]
IMP=[m(1)-B+.73,m(7)-B+.05,m(8)-B+.68,e(11)+.68]
POPS=[.6,m(1),m(1)+.35,m(2)+.1,m(2)+.4,m(3)+.1,m(3)+.35,m(5)+1.35,m(6),m(10)+.15,m(10)+.75,m(11)+.95,e(11)+.2];STOP=m(11)-B
