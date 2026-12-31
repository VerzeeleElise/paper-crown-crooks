exec(open('common.py').read())
def b0(f,t):bg(f,'bg_rat',t,.05);bust(f,t,540,1275+(1-out(t,.35))*700,1.0,'cap');who(f,t,'s_a',110,.85,.5);who(f,t,'s_b',970,.85,.6)
def b1(f,t):bg(f,'bg_rat',t+2,.04);squad(f,t,250+t*170,1130,.8);put(f,'oct',400,210,pop(t-.2),-3)
def b2(f,t):
    bg(f,'bg_teal',t);q=t-1.9
    if q<.0:put(f,'coat',540,820+(1-pop(t-.05,.35))*900,1.15,math.sin(t*3)*3);put(f,'fake',760,360,slam(t-1.0)*1.4,8)
    else:who(f,q,'s_c',180,1.0);who(f,q,'s_b',900,1.0,.05);who(f,q,'s_a',540,1.12,.1);put(f,'real',540,330,slam(q-.7)*1.6,-5)
def b3(f,t):
    bg(f,'bg_rat',.5,.01);z=1.15;put(f,'w_s2',245,1080+(1-pop(t-.05))*900,z);put(f,'w_s2',835,1080+(1-pop(t-.2))*900,z)
def b4(f,t):bg(f,'bg_gold',t);who(f,t,'f_pol',280,1.12);bust(f,t,790,1300,.95,'cap');bub(f,t,'b_sir',420,330,1.3,-4,.9)
def b5(f,t):
    bg(f,'bg_off',t,.05);who(f,t,'f_mayor',290);k=out(t-.4,.4);bust(f,t,800+(1-k)*800,1285,.98,'cap');put(f,'arr',540,520,slam(t-1.25)*1.12,-7)
def b6(f,t):
    bg(f,'bg_red',t);who(f,t,'f_mayor',290);bust(f,t,790,1300,.95,'shoe');put(f,'tagm',290,780,slam(t-.25)*1.05,-4);put(f,'tags',790,790,slam(t-1.2)*1.0,4)
def b7(f,t):bg(f,'bg_off',t,.05);bust(f,t,540,1240,1.1,'cap');bub(f,t,'b_mon',560,340,1.35,-3,.9)
def b8(f,t):
    bg(f,'bg_teal',t);who(f,t,'f_treas',540,1.5);put(f,'cash',540,1245+(1-pop(t-.7,.4))*900,.78,math.sin(t*3)*1.2)
def b9(f,t):
    bg(f,'bg_gold',t);put(f,'receipt',540,800+(1-pop(t,.4))*1200,1.1,-3);w=out(t-.7,.7)
    if w>0:
        a=lay('sign');c=a.copy();c[:,int(a.shape[1]*w):]=0;put(f,c,590,1050,1.0,-3)
def b10(f,t):
    bg(f,'bg_ber',t,.03);put(f,'carr',-300+t*460,1130+abs(math.sin(t*9))*-10,.92,math.sin(t*9)*.6);bub(f,t,'b_what',max(290,-300+t*460-390),760,.95,-4,1.5)
def b11(f,t):
    bg(f,'bg_rat',.5,.01);put(f,'w_s2',245,1080,1.15);put(f,'w_s2',835,1080,1.15);put(f,'orders',540,470+(1-pop(t-.7,.35))*-1100,.9,-4)
def b12(f,t):bg(f,'bg_ber',t,.03);walk(f,t,'w_b',160+t*330,1010,1.3)
def b13(f,t):
    bg(f,'bg_sick',t);put(f,'want',540,790,.15+.98*out(t,.45)+.01*t,-4-360*(1-out(t,.45)))
    if t>2.5:put(f,'fake',800,970,slam(t-2.5)*1.4,10)
    cont(f,t-(e(13)-m(13))-.35,'part3')
SC=[(0,b0)]+[(m(i)-B,x) for i,x in((1,b1),(2,b2),(3,b3),(4,b4),(5,b5),(6,b6),(7,b7),(8,b8),(9,b9),(10,b10),(11,b11),(12,b12),(13,b13))]
IMP=[m(2)-B+1.03,m(2)-B+2.63,m(5)-B+1.28,m(6)-B+.28,m(6)-B+1.23,m(13)-B+2.53,e(13)+.68]
POPS=[.5,.6,m(1)+.1,m(3),m(3)+.1,m(4)+.75,m(7)+.75,m(8)+.6,m(9),m(10)+1.35,m(11)+.6,e(13)+.2];COINS=[m(8)+.7,m(8)+1,m(8)+1.3,m(12)+.4];STOP=m(13)-B
