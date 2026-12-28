import math,random,asyncio,os,sys
KIT=os.path.dirname(os.path.abspath(__file__))
INK='#1c1326';CREAM='#f6e7c6';RED='#d9382c';DRED='#a3231f';TEAL='#1f8a86';DTEAL='#12494f';GOLD='#f4b52e';SKIN='#f3b98e';BLUE='#2b4a7e';BROWN='#8a4f2b';PAPER='#fbf1d8'
R=random.Random(4)
def P(d,f,w=9,o=(4,6),x=''):
    s=f'<path d="{d}" transform="translate({o[0]},{o[1]})" fill="{INK}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round"/>' if o else ''
    return s+f'<path d="{d}" fill="{f}" stroke="{INK}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {x}/>'
def L(d,w=7,c=INK,x=''): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'
def F(d,c,x=''): return f'<path d="{d}" fill="{c}" {x}/>'
_c=[0]
def clip(shape,inner):
    _c[0]+=1;i=f'k{_c[0]}'
    return f'<clipPath id="{i}"><path d="{shape}"/></clipPath><g clip-path="url(#{i})">{inner}</g>'
def T(x,y,s,sz,c=INK,st=None,sw=0,a='middle',r=0,x2='',ls=1):
    q=f'stroke="{st}" stroke-width="{sw}" paint-order="stroke" stroke-linejoin="round"' if st else ''
    return f'<text x="{x}" y="{y}" font-family="Bangers" font-size="{sz}" fill="{c}" text-anchor="{a}" letter-spacing="{ls}" transform="rotate({r} {x} {y})" {q} {x2}>{s}</text>'
def rect(x,y,w,h): return f'M{x} {y}H{x+w}V{y+h}H{x}Z'
def ell(cx,cy,rx,ry): return f'M{cx-rx} {cy}A{rx} {ry} 0 1 0 {cx+rx} {cy}A{rx} {ry} 0 1 0 {cx-rx} {cy}Z'
def burst(cx,cy,r1,r2,n,sq=1,seed=1):
    q=random.Random(seed);p=[]
    for i in range(2*n):
        a=math.pi*i/n;r=(r1 if i%2==0 else r2)*q.uniform(.92,1.08);p.append(f'{cx+r*math.cos(a):.0f} {cy+r*sq*math.sin(a):.0f}')
    return 'M'+'L'.join(p)+'Z'
def dots(x0,y0,x1,y1,c,g=26,up=True,mx=.62,fn=None):
    o=[];j=0;y=y0
    while y<=y1:
        x=x0+(g/2 if j%2 else 0)
        while x<=x1:
            k=fn(x,y) if fn else ((y-y0)/(y1-y0) if up else 1-(y-y0)/(y1-y0))
            r=g*mx*max(0,k)
            if r>1.2:o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}"/>')
            x+=g
        y+=g/2;j+=1
    return f'<g fill="{c}">'+''.join(o)+'</g>'
def rays(w,h,cx,cy,c1,c2,n=18):
    o=F(rect(0,0,w,h),c1)
    for i in range(n):
        a=2*math.pi*i/n;b=a+math.pi/n;q=3000
        o+=F(f'M{cx} {cy}L{cx+q*math.cos(a):.0f} {cy+q*math.sin(a):.0f}L{cx+q*math.cos(b):.0f} {cy+q*math.sin(b):.0f}Z',c2)
    return o
W,H=1240,2200
def crown(x=0,y=0,s=1):
    d='M20 230L8 70L95 135L140 22L205 120L262 8L320 120L386 22L430 135L515 70L502 230C400 262 130 262 20 230Z'
    i=''.join(L(f'M30 {k}C150 {k+22} 380 {k+22} 495 {k}',3,'#b9a27b') for k in (165,190,212))
    i+=F('M262 8L320 120L386 22L430 135L515 70L502 230C460 246 400 252 340 254Z','#e3cfa0')+L('M140 22L150 250M262 8V256M386 22L375 250',4,'#b9a27b')
    i+=T(200,212,'£',74,'#9c8a63',r=-8)+T(330,214,'IOU',58,'#9c8a63',r=6)
    return f'<g transform="translate({x},{y}) scale({s})">'+P(d,PAPER,10)+clip(d,i)+L(d,10)+P('M225 215L300 205L306 238L231 248Z','#cfe0dc',5,None)+'</g>'
def mac(mood='sly'):
    lid={'sly':38,'blink':66,'wide':22}[mood];o='';coat='M40 1300C40 1010 130 900 330 850L570 850C770 900 860 1010 860 1300Z'
    o+=P(coat,RED,11)
    i=F('M600 850C780 900 870 1010 870 1300H640Z',DRED)+dots(520,860,700,1300,DRED,24,fn=lambda x,y:(x-520)/170*.9)
    o+=clip(coat,i)+L(coat,11)
    o+=P('M330 852L450 1010L570 852L640 900L560 1300H340L260 900Z',DTEAL,9,None)
    o+=L('M322 905L382 1300M578 905L518 1300',10,GOLD)
    for y in (1050,1140,1230): o+=''.join(P(ell(x,y,19,19),GOLD,6,None) for x in (408,492))
    # neck + cravat
    o+=P('M365 700H535V870H365Z',SKIN,9,None)+clip('M365 700H535V870H365Z',F('M330 690C400 800 520 800 560 690V790C500 830 400 830 330 790Z',INK))
    o+=P('M335 800C380 770 520 770 565 800C590 850 560 880 520 890C540 950 520 1010 450 1030C380 1010 360 950 380 890C340 880 310 850 335 800Z',PAPER,9)
    o+=L('M400 850C430 900 425 950 440 990M500 850C470 900 478 950 462 990M350 825C420 850 480 850 550 825',6)
    # epaulettes
    for sx in (1,-1):
        e='M85 960C80 890 170 850 285 880C300 930 250 960 190 965C140 970 100 975 85 960Z'
        g=''.join(P(f'M{x} {y}L{x-12} {y+72}L{x+16} {y+74}L{x+22} {y}Z',GOLD,5,None) for x,y in ((88,952),(116,958),(144,960),(172,960),(200,956),(228,948)))
        o+=f'<g transform="translate({0 if sx==1 else 900},0) scale({sx},1)">{g}{P(e,GOLD,9,None)}{L("M120 930C160 895 220 890 262 900",6,"#fff0b8")}</g>'
    o+=P('M640 1010L700 1000L690 1070L650 1075Z',BLUE,6,None)+P(burst(672,1115,42,20,8),GOLD,6)+P('M735 1030L790 1022L782 1080L745 1085Z',PAPER,6,None)+P(ell(764,1120,32,32),GOLD,6)
    # hair back, ears
    hb='M262 560C215 520 225 430 250 400C225 340 270 280 320 285C340 230 420 215 460 235C520 205 600 240 600 290C660 290 690 360 655 410C685 460 670 530 636 560C640 620 600 660 580 650L320 650C290 660 260 620 262 560Z'
    o+=P(hb,'#6b2f1c',10)
    o+=P('M285 505C245 480 235 530 252 570C262 600 290 605 300 590Z',SKIN,8,None)+P('M615 505C655 480 665 530 648 570C638 600 610 605 600 590Z',SKIN,8,None)
    hd='M292 420C300 330 380 310 450 310C520 310 600 330 608 420C615 520 605 610 575 670C545 725 500 760 450 762C400 760 355 725 325 670C295 610 285 520 292 420Z'
    o+=P(hd,SKIN,10,None)
    i=F('M560 330C540 470 590 560 540 660C520 710 480 745 440 770H640V330Z','#d98b62')+dots(470,360,600,740,'#d98b62',20,fn=lambda x,y:(x-480)/110*.85)
    # sideburns
    sb='M280 400C330 420 330 520 338 580C350 640 372 660 392 668C370 700 330 690 312 660C285 600 280 500 280 400Z'
    i+=F(sb,'#6b2f1c')+F('M620 400C570 420 570 520 562 580C550 640 528 660 508 668C530 700 570 690 588 660C615 600 620 500 620 400Z','#51200f')
    i+=L('M338 580C350 640 372 660 392 668M562 580C550 640 528 660 508 668M334 470C332 520 334 550 338 580M566 470C568 520 566 550 562 580',7)
    o+=clip(hd,i)+L(hd,10)
    hf='M280 470C270 380 300 300 380 285C440 250 560 265 600 330C625 370 625 430 618 470C600 440 590 410 560 395C520 420 460 410 430 385C400 410 350 410 330 400C310 420 300 440 280 470Z'
    o+=P(hf,'#8c4023',9,None)+L('M340 330C370 310 400 310 420 330M450 310C490 295 530 305 550 330M320 370C340 350 360 350 375 365M480 355C510 345 540 350 560 372',6)
    # eyes
    for cx in (385,515):
        e=ell(cx,520,41,29);o+=P(e,'#fff',6,None)+clip(e,F(ell(cx+10,522,18,20),INK)+F(ell(cx+16,514,6,6),'#fff')+F(rect(cx-50,470,100,lid),'#e0a078')+L(f'M{cx-50} {470+lid}H{cx+50}',8))+L(e,6)
        o+=L(f'M{cx-30} 560Q{cx} 572 {cx+30} 560',4)
    o+=F('M328 478C350 440 400 440 432 474C400 462 360 466 332 494Z',INK)+F('M572 462C550 424 500 428 468 470C500 456 540 454 570 480Z',INK)
    o+=P('M448 510C436 560 415 590 420 612C440 634 478 632 492 610C492 596 480 590 474 580','#f3b98e',7,None)+F('M424 612C440 630 474 630 490 610C470 618 445 618 424 612Z',INK)
    o+=F('M385 676C430 696 500 690 545 652C552 664 540 684 524 692C480 716 420 712 385 676Z',INK)+F('M408 684C450 698 500 692 530 670C520 688 440 704 408 684Z','#fff')+L('M538 640C552 644 558 656 554 668M425 730Q450 740 478 728',6)
    return o
def fist(sl,cuff,item='',skin=SKIN):
    o=P('M250 60H760V270H250Z',sl,10)+F('M255 200H755V266H255Z',INK,'opacity=".35"')+L('M250 60H760V270H250Z',10)
    o+=P('M215 45H305V285H215Z',cuff,10)+L('M240 60V270',5)
    o+=P('M70 60C120 30 200 45 220 70V260C180 285 110 285 70 262Z',skin,9)+item
    for k,y in enumerate((70,118,166,212)): o+=P(f'M42 {y}C20 {y} 20 {y+48} 42 {y+48}H132C152 {y+46} 152 {y+2} 132 {y}Z',skin,8,None)
    o+=P('M205 66C170 20 90 10 40 26C16 36 24 66 50 66C90 62 120 74 150 100C180 110 205 100 205 66Z',skin,9,None)
    return o
def note(s=1):
    d='M0 0H520V250H0Z'
    o=P(d,'#d7e6c3',9)+L('M18 18H502V232H18Z',5,'#2c6b4a')+L('M30 30H490V220H30Z',2,'#2c6b4a')
    o+=T(260,72,'BANK OF POYAIS',46,'#1d4d38')+P(ell(120,145,58,58),'#eef4dc',5,None,)+f'<g transform="translate(74,108) scale(.175)">{crown()}</g>'
    o+=T(325,160,'ONE DOLLAR',66,DRED)+L('M220 190C250 170 262 206 290 186S330 200 350 184S400 196 430 184',4,'#1d4d38')+T(462,62,'1',38,'#1d4d38')+T(58,218,'1',38,'#1d4d38')
    return o
COAST='M150 180C230 120 330 170 400 130C500 90 560 170 640 160C700 200 660 280 720 340C770 400 700 460 720 540C700 640 610 620 560 690C480 720 440 650 360 670C280 690 230 610 240 540C200 470 130 460 150 380C170 310 110 250 150 180Z'
def mapbg(w=880,h=880):
    d=f'M20 30L{w*.3} 14L{w*.62} 34L{w-16} 18L{w-28} {h*.4}L{w-10} {h*.75}L{w-30} {h-16}L{w*.55} {h-32}L{w*.2} {h-12}L16 {h-30}L30 {h*.55}L10 {h*.3}Z'
    o=P(d,'#efd9a4',11,(8,12));i=''
    for y in range(80,h,84):
        for x in range(40+(y//84%2)*60,w,150): i+=L(f'M{x} {y}q14 -16 28 0t28 0',4,'#6aa7a0')
    i+=dots(0,h-260,w,h,'#d9b871',26)
    return o+clip(d,i)+L(d,11)
def land():
    o=P(COAST,'#8fbf5a',10)+clip(COAST,dots(420,150,760,720,'#4f8a3c',24,fn=lambda x,y:(x-420)/330*.8))+L(COAST,10)
    for x,y in ((250,300),(320,260),(560,250),(620,320)): o+=P(f'M{x-50} {y+40}L{x} {y-45}L{x+50} {y+40}Z','#c98f4c',6,None)+F(f'M{x} {y-45}L{x+50} {y+40}H{x+10}Z',INK,'opacity=".55"')
    for x,y in ((300,560),(380,590),(520,590),(600,540)): o+=P(f'M{x-6} {y+30}h12v-40h-12Z',BROWN,4,None)+P(ell(x,y-24,26,24),'#4f8a3c',6,None)
    o+=T(430,460,'POYAIS',150,RED,PAPER,20,r=-5)+T(440,460,'',1)
    o+=P(burst(470,520,26,11,5),GOLD,5)+T(500,532,'ST. JOSEPH',36,INK,PAPER,8,a='start')
    return o
def city():
    o=F(rect(0,0,900,560),'#efe0b4')+dots(0,0,900,300,'#dcc58c',22,False)
    B=[(40,300,120,'f'),(170,240,110,'g'),(560,250,120,'g'),(690,300,150,'f')]
    for x,y,w,k in B:
        o+=P(rect(x,y,w,500-y),PAPER,6,None)+F(rect(x+w*.7,y,w*.3,500-y),INK,'opacity=".3"')
        o+=P(f'M{x-12} {y}L{x+w/2} {y-60}L{x+w+12} {y}Z','#cda55e',6,None)
        for a in range(3):
            for b in range(int((470-y)//62)): o+=F(rect(x+14+a*(w-28)/3,y+24+b*62,(w-28)/3-10,34),INK)
    o+=P(rect(300,270,240,230),PAPER,7,None)+P('M300 270C300 130 540 130 540 270Z','#cda55e',7,None)+L('M360 190V270M420 166V270M480 190V270',5)+P(rect(402,96,36,60),PAPER,6,None)+L('M420 96V40',7)+P('M420 42L480 58L420 76Z',RED,5,None)
    for x in (318,364,440,488): o+=P(rect(x,330,26,170),'#fff8e2',5,None)
    o+=P('M286 330L420 278L554 330Z',PAPER,6,None)+F(rect(0,500,900,60),'#cda55e')+L('M0 500H900',7)
    for x in (90,250,610,800): o+=L(f'M{x} 505V440',7)+P(ell(x,425,30,34),'#a9b66a',5,None)
    return o
def framed():
    o=P(rect(0,0,980,700),GOLD,12,(8,12))+P(rect(34,34,912,632),'#b9791f',7,None)+f'<g transform="translate(56,56) scale(.965)">{clip(rect(0,0,900,560),city())}</g>'+L(rect(56,56,868,540),8)
    return o+P(rect(210,594,560,74),PAPER,7)+T(490,650,'ST. JOSEPH, THE CAPITAL',50)
def book():
    c='M60 90L560 30L560 640L60 730Z'
    o=P('M560 30L700 90L700 700L560 640Z',PAPER,9,(8,12))
    for k in range(9): o+=L(f'M{574+k*14} {40+k*6}V{648+k*6}',3,'#a58f63')
    o+=P('M60 90L200 142L700 90L560 30Z',PAPER,8,None)+P(c,DRED,11)+clip(c,dots(60,380,560,730,'#6e1414',26))+L(c,11)
    o+=L('M95 122L528 70V610L95 688Z',7,GOLD)
    g=T(0,0,'SKETCH OF THE',58,GOLD)+T(0,96,'MOSQUITO',104,PAPER)+T(0,196,'SHORE',104,PAPER)+T(0,408,'CAPT. T. STRANGEWAYS',42,GOLD)
    return o+f'<g transform="matrix(1 -.12 0 1 310 210)">{g}</g>'+f'<g transform="translate(232,400) skewY(-7) scale(.3)">{crown()}</g>'
def press():
    wd='#a5642f'
    o=P(rect(60,820,780,90),BROWN,11)+P(rect(110,120,90,720),wd,11)+P(rect(700,120,90,720),wd,11)+P(rect(80,60,740,110),BROWN,11)
    for x in (110,700): o+=F(rect(x+58,176,28,640),INK,'opacity=".4"')+L(f'M{x+22} 200V800',4,'#6e3d18')
    o+=P(rect(410,170,80,230),'#9aa0a8',9)
    for y in range(190,390,30): o+=L(f'M412 {y+16}L488 {y}',7)
    o+=P('M250 400H650V480H250Z','#5c6470',11)+P('M480 280L900 230L906 268L484 326Z','#5c6470',9)+P(ell(915,247,38,38),RED,9)
    o+=P(rect(200,640,500,70),wd,10)+P(rect(230,590,440,50),'#d7e6c3',8)+P(rect(200,710,60,110),BROWN,9)+P(rect(640,710,60,110),BROWN,9)+T(450,138,'ROYAL MINT',74,GOLD,INK,10)
    return o
def back(kind,c,skin=SKIN,hair='#4a2a1a'):
    # person seen from behind 420x900
    o=P('M20 900C10 640 70 540 170 510H250C350 540 410 640 400 900Z',c,11)+clip('M20 900C10 640 70 540 170 510H250C350 540 410 640 400 900Z',dots(230,520,410,900,INK,24,fn=lambda x,y:(x-240)/160*.7))+L('M210 560V900',6)
    o+=P('M165 440H255V540H165Z',skin,9,None)+P(ell(210,370,100,116),hair,10)
    if kind=='top': o+=P('M105 330L120 90C170 70 250 70 300 90L315 330Z',INK,10)+F('M110 270C170 290 250 290 311 270L315 326C250 344 170 344 106 326Z',RED)+P('M40 330C120 372 300 372 380 330C392 356 300 396 210 396C120 396 28 356 40 330Z',INK,8)+L('M145 110L138 250',7,'#6d5f86')
    if kind=='bonnet': o+=P('M90 400C60 230 130 170 210 170C290 170 360 230 330 400C300 470 250 490 210 490C170 490 120 470 90 400Z',PAPER,10)+L('M130 380C120 280 160 220 210 200M290 380C300 280 260 220 210 200M210 200V470',6)+P('M110 440C170 480 250 480 310 440L318 470C250 512 170 512 102 470Z',GOLD,8,None)
    if kind=='cap': o+=P('M95 340C80 240 150 210 210 210C280 210 345 240 325 340C250 366 170 366 95 340Z',TEAL,10)+L('M210 212V350M150 225C130 260 130 300 140 346M270 225C290 260 290 300 280 346',5)
    return o
def raised(sl):
    return P('M60 900C50 600 70 380 90 270H210C230 400 240 620 240 900Z',sl,11)+P(rect(78,230,146,56),PAPER,9,None)+P('M80 236C60 160 70 110 110 100H200C236 112 236 180 220 236Z',SKIN,9)+P('M20 100C-10 10 60 -40 90 -60L70 -100H230L212 -60C250 -40 312 10 280 100C240 130 60 130 20 100Z','#c79a5a',10)+T(150,72,'£',120,INK)+L('M80 -58C120 -46 180 -46 220 -58',9)+''.join(P(f'M{x} 96C{x-16} 96 {x-16} 150 {x} 152H{x+18}C{x+34} 150 {x+34} 96 {x+18} 96Z',SKIN,7,None) for x in (84,120,156,190))
def ship():
    o=''
    for mx,t in ((330,60),(620,110)): o+=P(rect(mx-10,t,20,640),BROWN,8,None)
    def sail(x,y,w,h): 
        d=f'M{x-w} {y}H{x+w}C{x+w+50} {y+h*.5} {x+w+40} {y+h*.8} {x+w+14} {y+h}C{x+w*.4} {y+h-34} {x-w*.4} {y+h-34} {x-w+14} {y+h}C{x-w+50} {y+h*.7} {x-w+44} {y+h*.3} {x-w} {y}Z'
        return P(d,PAPER,9)+clip(d,dots(x,y,x+w+60,y+h,'#d3b883',22,fn=lambda a,b:(a-x)/(w+60)*.85))+L(d,9)
    o+=L('M330 60L60 560M330 60L620 110L960 560M620 110L330 400',5)
    for a in ((330,110,110,130),(330,250,140,160),(330,420,160,160),(620,160,100,120),(620,290,130,150),(620,450,150,140)): o+=sail(*a)
    o+=P('M790 560L1010 480L1016 500L800 610Z',BROWN,8,None)+P('M330 60V0L450 20L430 40L450 62Z','#fff',6,None)+L('M334 32H436M384 8V56',11,'#2c8a4a')
    h='M90 600C120 640 160 610 200 640H780C830 630 850 590 880 570C870 680 820 790 740 830H210C130 790 90 700 90 600Z'
    o+=P(h,BROWN,12)+clip(h,F('M80 690H900V730H80Z',GOLD)+dots(80,700,900,840,INK,26)+L('M80 660H900M80 770H900',5))+L(h,12)
    for x in range(230,760,90): o+=P(rect(x,694,34,32),INK,5,None)
    for x,c in ((210,RED),(270,TEAL),(440,BLUE),(500,GOLD),(700,TEAL)): o+=P(f'M{x-20} 640V606C{x-20} 590 {x+20} 590 {x+20} 606V640Z',c,6,None)+P(ell(x,574,18,20),SKIN,6,None)
    return o
def wave(c,c2,seed,h=420):
    q=random.Random(seed);d='M0 60';x=0
    while x<1700: d+=f'C{x+30} 60 {x+70} 6 {x+85} 0C{x+82} 34 {x+110} 62 {x+170} 60';x+=170
    d+=f'V{h}H0Z';o=P(d,c,10,None)
    return o+clip(d,''.join(L(f'M{q.randint(0,1650)} {q.randint(110,h-20)}q34 -26 68 0t68 0',7,c2) for _ in range(34)))+L(d,10)
def palm(x,y,s,c,fl=1):
    o=F('M0 0C-20 -200 20 -400 90 -560L130 -545C70 -400 40 -200 60 0Z',c)
    for a in (-160,-125,-60,-25,10,170,45): o+=f'<g transform="translate(110,-555) rotate({a})">'+F('M0 0C80 -80 230 -90 330 10L290 0L286 34L240 -4L228 36L182 -8L168 34L122 -6L106 28L64 0Z',c)+'</g>'
    return f'<g transform="translate({x},{y}) scale({s*fl},{s})">{o}</g>'
def london():
    o=rays(W,H,840,560,'#f7c653','#f9d679',16)+P(ell(840,560,150,150),RED,10,None)
    b='#d98b3f'
    o+=F(f'M0 1000L80 990V900L110 840L140 900V960H240V860H330V960H420V900Q420 800 520 780V720H500L540 610L580 720H560V780Q660 800 660 900V960H760V880L790 780L820 880V960H930V900H1010V970H1090V870L1115 800L1140 870V990H1240V1600H0Z',b)
    o+=dots(0,900,W,1300,'#b5622a',28)
    q=random.Random(7);x=-20
    while x<W:
        w=q.randint(130,190);y=q.randint(1080,1190);c=q.choice([BLUE,DTEAL,'#5a3558'])
        o+=P(rect(x,y,w,900),c,9,None)+P(f'M{x-8} {y}L{x+w/2} {y-90}L{x+w+8} {y}Z',INK,8,None)+P(rect(x+w*.68,y-130,34,90),DRED,8,None)
        for a in range(2):
            for bb in range(3): o+=P(rect(x+26+a*(w-70)/1.15,y+40+bb*110,36,56),GOLD if q.random()<.65 else INK,5,None)
        x+=w
    o+=dots(0,1300,W,H,INK,30)
    for sx,sy in ((180,930),(620,900),(1050,960)): o+=P(f'M{sx} {sy}c-50 -10 -50 -70 0 -76c0 -60 80 -60 90 -14c60 -10 70 60 30 80c-20 22 -90 24 -120 10Z','#efe0c4',7,None)
    return o
def flat(c1,c2,dc,cy=900): return rays(W,H,620,cy,c1,c2,20)+dots(0,1250,W,H,dc,34)+dots(0,0,W,420,dc,34,False,.45)
def beach():
    o=F(rect(0,0,W,H),'#17324f')+dots(0,300,W,1100,'#245a72',34)+P(ell(860,470,150,150),'#f3e6b5',9,None)+dots(860,330,1010,620,'#cdb878',22,fn=lambda x,y:(.8*(x-850)/150 if (x-860)**2+(y-470)**2<138**2 else 0))
    o+=F(rect(0,960,W,420),'#1b6a78')+L(f'M0 960H{W}',8)+''.join(L(f'M{R.randint(620,1020)} {990+k*22}h{R.randint(50,170)}',8,'#f3e6b5') for k in range(14))
    o+=f'<g transform="translate(130,760) scale(.27)">{ship()}</g>'
    o+=P(f'M-20 1330C240 1240 500 1300 760 1250C960 1220 1100 1260 1260 1230V{H}H-20Z','#e0b56a',10,None)+dots(0,1400,W,H,'#a8702f',34)+L('M40 1352C260 1270 500 1330 780 1280C980 1250 1100 1290 1230 1262',9,'#fff4d6')
    return o
def jungle():
    c='#0f1c26';o=palm(40,1500,1.7,c)+palm(1250,1440,1.6,c,-1)+palm(-60,1700,1.25,'#0a1219')+palm(1300,1720,1.2,'#0a1219',-1)
    for x,s in ((-40,1.5),(90,1.1),(1130,1.1),(1270,1.5)):
        for a in range(-170,-5,20): o+=f'<g transform="translate({x},1760) rotate({a}) scale({s})">'+F('M0 0C80 -46 230 -40 330 0C230 34 80 36 0 0Z','#0a1219')+'</g>'
    return o+F(f'M-10 1740H200V{H}H-10ZM1050 1740H1250V{H}H1050Z','#0a1219')
def stamp(t,c=RED,w=560): return f'<g opacity=".96"><path d="{rect(14,14,w-28,212)}" fill="{PAPER}" stroke="{INK}" stroke-width="28" stroke-linejoin="round"/><path d="{rect(14,14,w-28,212)}" fill="{PAPER}" stroke="{c}" stroke-width="14"/>'+T(w/2,190,t,190,c,ls=6)+'</g>'
def box(t,w,c=GOLD,sz=84): return P(rect(8,8,w,sz*1.42),c,9,(8,10))+T(8+w/2,8+sz*1.05,t,sz)
def placard():
    o=P(rect(330,560,44,420),'#a5642f',9)+P(rect(10,10,690,580),PAPER,12,(8,12))+L(rect(34,34,642,532),6,RED)+T(355,140,'FOR SALE',124,RED)
    return o+f'<g transform="translate(165,150) scale(.47)">{P(COAST,"#8fbf5a",16)}</g>'+T(355,548,'ONE COUNTRY',84)
def panel(c1,c2,w,h): return clip(rect(0,0,w,h),rays(w,h,w/2,h/2,c1,c2,14)+dots(0,h*.55,w,h,INK,24,mx=.28))+L(rect(6,6,w-12,h-12),13)
def hole():
    return f'<path d="{COAST}" fill="{INK}" stroke="{PAPER}" stroke-width="9" stroke-dasharray="30 22"/>'+T(440,560,'?',430,GOLD)
hatd=lambda k,c,**q:(440,920,f'<g transform="translate(10,8)">{back(k,c,**q)}</g>')
G=lambda x,y,s,i:f'<g transform="translate({x},{y}) scale({s})">{i}</g>'
LAY={
 'bg_gold':(W,H,flat(GOLD,'#f8c95e','#e08a1e')),'bg_teal':(W,H,flat(TEAL,'#2ea19a',DTEAL)),'bg_red':(W,H,flat(RED,'#e65342',DRED)),
 'bg_page':(1080,1920,F(rect(-60,-60,1200,2040),CREAM)+dots(0,1300,1080,1920,'#e6cf9c',30)),
 'bg_london':(W,H,london()),'bg_sky':(W,H,rays(W,H,300,700,'#f6a24a','#f9bb68',20)+P(ell(300,700,170,170),PAPER,10,None)+dots(0,0,W,700,RED,34,False,.5)),
 'bg_beach':(W,H,beach()),'fg_jungle':(W,H,jungle()),
 'mac':(920,1320,G(10,8,1,mac())),'mac_blink':(920,1320,G(10,8,1,mac('blink'))),'mac_wide':(920,1320,G(10,8,1,mac('wide'))),'crown':(550,280,G(10,8,1,crown())),
 'placard':(740,1000,G(10,8,1,placard())),
 'handup':(330,520,f'<g transform="translate(290,10) rotate(90) scale(.66)">{fist(RED,GOLD)}</g>'),
 'sold':(600,260,G(10,10,1,stamp('SOLD!'))),'map':(910,910,G(10,8,1,mapbg())),'land':(760,740,G(-60,-40,1,land())),'hole':(760,740,G(-60,-40,1,hole())),
 'lon_box':(660,150,box('LONDON, 1821',600)),'name_box':(760,130,box('GREGOR MACGREGOR',690,PAPER,72)),'prince':(900,190,P('M20 40L120 20H770L870 40L820 95L870 160H20L70 95Z',RED,10)+T(445,132,'PRINCE OF POYAIS',104,PAPER,INK,10)),
 'p1':(940,390,panel(TEAL,'#2ea19a',940,390)),'p2':(940,390,panel(RED,'#e65342',940,390)),'p3':(940,430,panel(GOLD,'#f8c95e',940,430)),
 'book':(730,760,G(-40,-10,1,book())),'pages':(420,320,P(burst(205,155,195,128,14,.76),GOLD,10)+T(205,150,'350+',112,RED,PAPER,10)+T(205,212,'PAGES!',66)),
 'framed':(1010,730,G(10,8,1,framed())),'press':(980,950,G(10,8,1,press())),'note':(550,280,G(12,10,1,note())),'lever':(10,10,''),
 'c_top':hatd('top','#4b3a63'),'c_bon':hatd('bonnet',BLUE),'c_cap':hatd('cap','#7a4a2c'),'c_top2':hatd('top',DTEAL),
 'arm1':(330,1060,G(20,130,1,raised(BLUE))),'arm2':(330,1060,G(20,130,1,raised('#7a4a2c'))),
 'balcony':(1240,420,P(rect(0,20,1240,70),PAPER,11)+''.join(P(f'M{x} 90C{x-26} 170 {x-26} 230 {x} 300H{x+44}C{x+70} 230 {x+70} 170 {x+44} 90Z',PAPER,8) for x in range(30,1240,110))+P(rect(0,300,1240,100),PAPER,11)),
 'hand_r':(800,330,G(20,15,1,fist(RED,GOLD))),'hand_note':(1000,420,G(210,60,1,fist(RED,GOLD,G(-190,-40,.74,note())))),
 'hand_coin':(1000,460,'<g transform="translate(1000,0) scale(-1,1)">'+G(190,90,1,fist('#6a4a7a',PAPER,G(-75,-15,.72,'<g transform="translate(250,0) scale(-1,1)">'+P('M20 260C-30 110 60 60 90 30L70 -10H230L212 30C250 60 332 110 280 260C240 320 60 320 20 260Z','#c79a5a',12)+L('M80 32C120 44 180 44 220 32',10)+T(200,215,'£',150)+'</g>')))+'</g>'),
 'real':(330,150,box('REAL',290)),'fake':(330,150,box('FAKE',290,RED)),'shadow':(420,90,F(ell(210,45,190,34),INK,'opacity=".45"')),
 'ship':(1050,860,G(10,10,1,ship())),'w1':(1700,420,wave(TEAL,'#7cc9bd',1)),'w2':(1700,420,wave('#176f77','#4fb0a8',2)),'w3':(1700,520,wave(DTEAL,'#2e8a8c',3,520)),
 'seventy':(560,320,P(burst(280,155,265,190,16,.55),PAPER,10)+T(280,165,'70',112,RED,PAPER,8)+T(280,222,'SETTLERS',58)),
 'part2':(660,260,G(10,10,1,stamp('PART 2',RED,620))),'tbc':(840,140,box('TO BE CONTINUED...',770,PAPER,76)),'pop':(420,420,P(burst(210,210,200,95,13),PAPER,10)),
}
async def main(names):
    from playwright.async_api import async_playwright
    os.makedirs('lay',exist_ok=True)
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page()
        import base64;f=base64.b64encode(open(KIT+'/Bangers.ttf','rb').read()).decode()
        for n in names:
            w,h,s=LAY[n];await pg.set_viewport_size({'width':w,'height':h})
            await pg.set_content(f'<style>@font-face{{font-family:Bangers;src:url(data:font/ttf;base64,{f})}}*{{margin:0}}svg{{display:block}}</style><svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><defs><filter id="r" filterUnits="userSpaceOnUse" x="-40" y="-40" width="{w+80}" height="{h+80}"><feTurbulence type="fractalNoise" baseFrequency=".014" numOctaves="2" seed="3"/><feDisplacementMap in="SourceGraphic" scale="6"/></filter></defs><g filter="url(#r)">{s}</g></svg>')
            await pg.evaluate('document.fonts.load("20px Bangers").then(()=>document.fonts.ready)')
            await pg.screenshot(path=f'lay/{n}.png',omit_background=True)
        await b.close()
if __name__=='__main__': asyncio.run(main(sys.argv[1:] or list(LAY)))
