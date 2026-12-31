from art2 import *
GREY='#7f8a99';DGREY='#5a6474';NAVY='#27355c';BRICK='#b5452f';DBRICK='#8c3022';WALL='#e6d3a8';HAIRG='#b9b4ae';DHG='#8b8680';BRASS=GOLD;SH='#d98b62'
def pcap(x=0,y=0,s=1):  # Prussian officer's cap, 560 wide
    d='M20 130C-10 40 120 0 280 0C440 0 570 40 540 130C500 170 60 170 20 130Z';b='M50 140C150 175 410 175 510 140L500 232C400 262 160 262 60 232Z'
    o=P(d,NAVY,11)+clip(d,dots(330,0,560,170,INK,22,fn=lambda a,c:(a-330)/220*.8))+L('M60 70C160 30 380 30 480 60',7,'#5a6da0')+P(b,RED,10)+clip(b,dots(330,130,520,260,DRED,20,fn=lambda a,c:(a-330)/180*.8))
    o+=P('M62 228C160 256 400 256 498 228C520 290 440 330 280 330C120 330 40 290 62 228Z',INK,10)+L('M110 272C200 300 340 302 430 280',9,'#6d5f86')
    for cy,c in((80,PAPER),(196,GOLD)): o+=P(ell(280,cy,27,27),c,7,None)+P(ell(280,cy,11,11),INK,4,None)
    return G(x,y,s,o)
def voigt(mood='sly',cap=1,c=None):  # 900x1310 bust: gaunt old shoemaker with a big moustache
    c=c or GREY;lid={'sly':36,'blink':66,'wide':14}[mood];o=''
    b='M50 1310C50 1060 130 960 325 885H575C770 960 850 1060 850 1310Z'
    o+=P(b,c if cap else '#8a5a35',11)+clip(b,dots(520,880,850,1310,INK,24,fn=lambda x,y:(x-540)/300*.65))+L(b,11)
    o+=P('M372 740H528V900C490 950 410 950 372 900Z',SKIN,9,None)+clip('M372 740H528V900C490 950 410 950 372 900Z',F('M360 760C420 850 500 850 540 760V850C480 890 420 890 360 850Z',SH))
    if cap:
        o+=P('M330 880C380 930 520 930 570 880L600 960C520 1010 380 1010 300 960Z',RED,10)+P('M318 900L440 1000L330 1130L215 940Z',DGREY,10)+P('M582 900L460 1000L570 1130L685 940Z',DGREY,10)
        for sx in(1,-1): o+=f'<g transform="translate({0 if sx==1 else 900},0) scale({sx},1)">'+P('M98 985C130 930 220 900 300 893L310 940C230 950 160 985 122 1030Z','#dfe3e8',9)+L('M130 990C180 950 240 930 298 918',5,INK)+P(ell(200,955,14,14),GOLD,5,None)+'</g>'
        o+=L('M450 1010V1310',8)
        for y in(1090,1190,1280): o+=''.join(P(ell(x,y,23,23),BRASS,7) for x in(360,540))
    else:
        o+=P('M340 890L450 1010L560 890L610 940L520 1090L450 1030L380 1090L290 940Z',PAPER,9)+P('M300 1130H600L640 1310H260Z','#c79a5a',10)+L('M300 1130L250 960M600 1130L650 960',16,'#c79a5a')+L('M340 1190H560V1290H340Z',6)
        o+=P('M480 1160L500 1160L520 1300H490Z','#9aa0a8',6,None)+P('M395 1130L412 1130L420 1300H390Z',RED,6,None)
    for s in(-1,1): o+=P(f'M{450+s*152} 520C{450+s*205} 480 {450+s*212} 560 {450+s*190} 610C{450+s*180} 640 {450+s*150} 635 {450+s*146} 610Z',SKIN,9,None)+L(f'M{450+s*168} 535C{450+s*185} 545 {450+s*180} 580 {450+s*165} 595',5)
    hd='M300 440C300 340 370 290 450 290C530 290 600 340 600 440C606 540 590 600 572 660C558 740 510 800 450 802C390 800 342 740 328 660C310 600 294 540 300 440Z'
    o+=P(hd,SKIN,10,None)+clip(hd,dots(480,340,610,800,SH,20,fn=lambda x,y:(x-490)/110*.9)+F('M300 600C360 610 385 660 372 730L300 760ZM600 600C540 610 515 660 528 730L600 760Z',SH,'opacity=".75"'))+L(hd,10)
    # hair
    for s in(-1,1): o+=P(f'M{450+s*148} 400C{450+s*178} 440 {450+s*172} 500 {450+s*150} 560L{450+s*132} 520C{450+s*138} 470 {450+s*130} 440 {450+s*120} 410Z',HAIRG,8,None)
    if not cap: o+=L('M390 330C420 312 480 312 510 330M400 366Q450 350 500 366',5)+P('M330 372C340 300 400 270 440 276C410 300 380 330 362 372Z',HAIRG,8,None)
    for cx in(385,515):
        e=ell(cx,530,40,30);o+=P(e,'#fff',6,None)+clip(e,F(ell(cx+8,534,18,20),INK)+F(ell(cx+14,526,6,6),'#fff')+F(rect(cx-50,476,100,lid),'#e0a078')+L(f'M{cx-50} {476+lid}H{cx+50}',9))+L(e,6)
        o+=L(f'M{cx-34} 574Q{cx} 594 {cx+34} 574',5)+L(f'M{cx-24} 592Q{cx} 604 {cx+24} 592',4)
    o+=P('M322 492C336 446 400 444 436 482C400 474 366 476 340 506Z',HAIRG,7,None)+P('M578 492C564 446 500 444 464 482C500 474 534 476 560 506Z',HAIRG,7,None)
    o+=P('M440 520C430 580 406 616 416 638C432 662 470 662 486 638C492 616 474 580 466 540',SKIN,8,None)
    # moustache
    mu='M450 664C400 640 340 660 312 722C300 752 316 782 340 776C350 740 400 734 450 706C500 734 550 740 560 776C584 782 600 752 588 722C560 660 500 640 450 664Z'
    o+=P(mu,HAIRG,10)+L('M430 680C390 680 350 700 334 744M470 680C510 680 550 700 566 744M400 676C370 690 350 706 344 730M500 676C530 690 550 706 556 730',5,DHG)+L('M420 744Q450 752 484 740' if mood!='wide' else 'M432 738Q450 772 470 738Z',8)
    return o+(pcap(170,150,1.0) if cap else '')
def guy(c,extra='',hair='',brow=INK,skin=SKIN,eye=1,mouth='M222 350Q262 366 300 346'):  # 520x1010 supporting bust
    h='M130 230C125 120 190 80 260 80C330 80 395 120 390 230C392 350 340 425 260 425C180 425 128 350 130 230Z'
    b='M20 1010C20 590 90 510 200 470H320C430 510 500 590 500 1010Z'
    o=P(b,c,11)+clip(b,dots(300,480,500,1010,INK,24,fn=lambda x,y:(x-300)/200*.6))+P('M200 390H320V485C280 520 240 520 200 485Z',skin,9,None)+hair+P(h,skin,10,None)+clip(h,dots(270,100,400,425,SH,18,fn=lambda x,y:(x-285)/100*.85))+L(h,10)
    for x in(210,315): o+=P(ell(x,228,28,24*eye),'#fff',6,None)+F(ell(x+2,230,11,12*min(1,eye)),INK)
    return o+L('M178 186Q208 170 238 192M288 192Q318 170 348 186',11,brow)+P('M258 236C246 280 236 292 246 304Q264 316 280 300',skin,7,None)+L(mouth,9)+extra
def pickel(c=INK,sp=GOLD): return P('M250 -10L262 -120L274 -10Z',sp,8)+P(ell(262,-6,34,18),sp,7,None)+P('M110 130C110 20 180 -10 262 -10C344 -10 414 20 414 130Z',c,11)+L('M150 100C160 50 190 30 220 24',7,'#6d5f86')+P(burst(262,72,46,24,8),sp,7)+P('M96 126C200 156 324 156 428 126L436 156C330 190 194 190 88 156Z',c,9)
def tuni(c2=RED,btn=GOLD,n=6): return P('M196 468C230 500 292 500 324 468L330 520C290 545 232 545 190 520Z',c2,8,None)+L('M260 540V1010',6)+''.join(P(ell(260,580+i*75,15,15),btn,6,None) for i in range(n))+P('M60 566C90 520 140 500 186 492L190 530C140 540 100 566 78 600Z',c2,8,None)+P('M460 566C430 520 380 500 334 492L330 530C380 540 420 566 442 600Z',c2,8,None)
stache=lambda c,up=0: P('M262 312C230 296 180 306 160 '+('270C150 330 200 352 262 334C324 352 374 330 364 270C344 306 294 296 262 312Z' if up else '350C200 356 230 346 262 334C294 346 324 356 364 350C344 306 294 296 262 312Z'),c,8,None)
def soldier(st='#a5642f'): return guy(NAVY,stache(st)+G(66,-14,.7,P('M20 130C-10 40 120 0 280 0C440 0 570 40 540 130C500 170 60 170 20 130Z',NAVY,13)+P('M50 140C150 175 410 175 510 140L504 215C400 245 160 245 56 215Z',RED,12)+P(ell(280,84,25,25),PAPER,8,None)+P(ell(280,190,22,22),GOLD,7,None))+tuni())
def police(): return guy('#1f4a45',P('M262 306C210 290 140 310 120 380C170 370 220 366 262 340C304 366 354 370 404 380C384 310 314 290 262 306Z',BROWN,8,None)+pickel()+tuni(GOLD),brow=BROWN)
def mayor():
    be='M130 260C140 320 190 316 262 316C334 316 380 320 392 260C410 400 350 520 262 530C170 520 112 400 130 260Z'
    return guy(INK,P(be,'#6b3a22',9,None)+L('M200 420C210 460 230 490 250 505M320 420C312 460 296 490 280 505',5,'#a5642f')+F('M220 356Q262 336 304 356Q262 400 220 356Z',INK)+L(ell(210,230,42,38),7,GOLD)+L(ell(315,230,42,38),7,GOLD)+L('M252 230H273M357 236C380 260 390 330 384 420',6,GOLD)+P('M150 520L262 700L370 520L410 545L330 1010H190L110 545Z',PAPER,9,None)+P('M205 545L262 575L320 545V615L262 585L205 615Z',RED,8,None)+L('M130 760C200 830 320 830 390 760',9,GOLD)+P(ell(262,815,40,40),GOLD,8),hair=P('M120 240C90 110 170 60 262 60C354 60 430 110 402 240C380 150 330 130 262 130C190 130 145 150 120 240Z','#6b3a22',9,None),brow='#6b3a22')
def treas(): return guy('#6a4a7a',P('M112 170C120 120 400 120 412 170L430 196C330 160 190 160 94 196Z','#2c8a4a',9)+L(ell(210,230,38,34),7)+L(ell(315,230,38,34),7)+L('M248 230H277',7)+P('M190 490L262 600L334 490L300 1010H226Z',PAPER,8,None)+P('M240 560H284L300 760L262 800L224 760Z',INK,8,None),mouth='M224 362Q262 334 300 362',hair=P('M130 250C100 240 100 170 130 150ZM392 250C420 240 420 170 392 150Z',HAIRG,8,None))
def kaiser(): return guy(PAPER,P('M262 310C230 290 190 306 160 296C140 280 136 240 122 216C110 270 124 330 170 340C210 346 240 340 262 330C284 340 314 346 354 340C400 330 414 270 402 216C388 240 384 280 364 296C334 306 294 290 262 310Z',BROWN,8,None)+F('M206 356Q262 350 318 356Q300 408 262 408Q224 408 206 356Z',INK)+F('M218 360Q262 356 306 360L300 374H224Z','#fff')+pickel('#e8e2d0')+tuni(RED)+P('M70 640L420 960L450 900L120 590Z',GOLD,9,None)+P(burst(160,760,62,30,8),'#dfe3e8',8)+P(ell(160,760,20,20),RED,6,None),brow=BROWN,eye=.55)
def cellm(): 
    s='M20 1010C20 590 90 510 200 470H320C430 510 500 590 500 1010Z'
    return guy(PAPER,clip(s,''.join(P(rect(0,560+i*110,520,50),DGREY,6,None) for i in range(5)))+L(s,11)+P('M120 150C120 40 400 40 404 150C340 120 180 120 120 150Z',DGREY,9)+''.join(L(f'M{x} {y}l10 18',5) for x,y in((180,370),(200,390),(230,402),(262,406),(294,400),(322,388),(344,366))),mouth='M214 350Q262 344 318 326')
def full(c,trous,leg=0,cap='cap',rifle=0,skin=SKIN,stc='#a5642f',hold=''):  # 400x860 walking figure, facing right
    a,b=((60,-70) if leg==0 else (-14,14)) if leg<2 else (28,-28)
    def lg(dx,cc): 
        hx=200;fx=200+dx;return P(f'M{hx-38} 520L{fx-34} 740H{fx+30}L{hx+42} 520Z',cc,9)+P(f'M{fx-38} 690H{fx+34}V770L{fx+84} 792V822H{fx-40}Z',INK,9)
    o=lg(b*1.1,DGREY if trous!=NAVY else '#1a2440')+lg(a*1.1,trous)
    if rifle: o+=f'<g transform="rotate(-14 150 300)">'+P(rect(138,60,20,420),BROWN,8)+P('M142 -30H154V70H142Z','#dfe3e8',7)+'</g>'
    bd='M120 270C120 220 160 200 200 200C250 200 284 230 284 280L300 580H104Z' if c==GREY else 'M126 270C126 220 160 200 200 200C250 200 280 230 280 280L286 540H118Z'
    o+=P(bd,c,10)+clip(bd,dots(200,200,300,600,INK,20,fn=lambda x,y:(x-205)/90*.6))+P('M112 440H292V476H112Z',INK if c!='#7b5b3a' else BROWN,7,None)+''.join(P(ell(256,y,10,10),GOLD,5,None) for y in(270,320,370,420))
    o+=P('M172 170H236V210H172Z',RED,7,None)
    ar='M170 250C130 330 150 420 210 450L236 410C200 390 196 330 214 270Z';o+=P(ar,c,9)+P(ell(232,436,28,26),skin,8,None)+hold
    o+=P('M140 110C140 50 170 30 210 30C256 30 278 60 276 104L300 134L274 144C272 176 240 190 205 188C160 186 140 160 140 110Z',skin,9,None)+F(ell(248,100,7,9),INK)+P('M286 146C262 134 240 140 226 160C244 168 270 166 290 164Z',stc,6,None)+L(ell(178,118,13,18),6)
    o+=G(116,-14,.33,pcap()) if cap=='off' else P('M126 84C116 30 160 6 214 10C264 14 288 40 284 84Z',NAVY if c!='#7b5b3a' else '#7b5b3a',9)+P('M124 66H286V92H124Z',RED if c!='#7b5b3a' else BROWN,7,None)
    return o
def rathaus():
    o=rays(W,H,300,420,'#f6a24a','#f9bb68',18)+P(ell(300,420,120,120),PAPER,10,None)+dots(0,0,W,600,RED,34,False,.4)
    def win(x,y,w,h): return P(f'M{x} {y+h}V{y+w*.5}C{x} {y-w*.2} {x+w} {y-w*.2} {x+w} {y+w*.5}V{y+h}Z',INK,8,None)+P(f'M{x+w*.18} {y+h-8}V{y+w*.6}C{x+w*.18} {y+w*.1} {x+w*.82} {y+w*.1} {x+w*.82} {y+w*.6}V{y+h-8}Z',GOLD,5,None)+L(f'M{x+w/2} {y+w*.2}V{y+h}',5)
    # tower
    o+=P('M850 1500V460H1050V1500Z',BRICK,12)+P('M830 460L880 300H1020L1070 460Z','#3f7a6a',11)+P('M890 300L950 130L1010 300Z','#3f7a6a',10)+L('M950 130V70',9)+P('M950 74L1010 92L950 112Z',RED,6,None)+P(ell(950,560,66,66),PAPER,10,None)+L('M950 560V514M950 560L984 578',8)+win(915,680,70,170)+win(915,920,70,170)
    # body with stepped gable
    o+=P('M170 1500V800H850V1500Z',BRICK,12)+P('M290 800V720H350V640H410V560H470V500H560V560H620V640H680V720H740V800Z',DBRICK,11)+win(475,590,80,150)
    o+=dots(520,820,850,1240,DBRICK,24,fn=lambda x,y:(x-520)/330*.7)+''.join(win(x,870,86,180) for x in(230,370,570,710))+P(rect(150,1080,720,34),WALL,9)
    o+=P('M400 1500V1240C400 1130 630 1130 630 1240V1500Z',WALL,11)+P('M440 1500V1260C440 1170 590 1170 590 1260V1500Z',BROWN,10,None)+L('M515 1195V1500',7)+''.join(win(x,1200,86,170) for x in(230,710))
    return o+P(rect(395,1000,240,74),PAPER,9)+T(515,1062,'RATHAUS',66)+P(f'M-20 1490H1260V{H}H-20Z','#c9b48c',11,None)+dots(0,1540,W,H,BROWN,34)+''.join(L(f'M{Q.randint(80,1100)} {Q.randint(1530,2100)}q30 -20 60 0',7,BROWN) for _ in range(30))
def berlin():
    o=rays(W,H,620,520,'#8fd0d8','#a5dbe0',18)+dots(0,0,W,500,'#5fb0bd',34,False,.4);q=random.Random(11)
    for x,w,y,c in((-40,300,560,'#e6c79a'),(260,250,440,'#d98b62'),(510,270,620,'#f0dcb8'),(780,230,480,'#c9b48c'),(1010,280,580,'#d9a37a')):
        o+=P(rect(x,y,w,1100),c,11)+P(f'M{x-12} {y}L{x+30} {y-110}H{x+w-30}L{x+w+12} {y}Z',DTEAL,10)+P(rect(x+w*.4,y-90,50,64),GOLD,7,None)
        for r in range(5):
            for k in range(3): o+=P(rect(x+26+k*(w-40)/3,y+50+r*140,48,86),q.choice([INK,GOLD,TEAL]),6,None)
        o+=L(f'M{x} {y+165}H{x+w}M{x} {y+445}H{x+w}',6)
    for x,c,t in((60,RED,'BIER'),(520,DTEAL,'SCHUHE'),(850,RED,'HÜTE')): o+=P(rect(x,1190,300,80),c,10)+T(x+150,1255,t,68,PAPER)+P(f'M{x-10} 1270H{x+310}L{x+330} 1340H{x-30}Z',PAPER,9)+''.join(F(f'M{x+i*75} 1272H{x+i*75+38}L{x+i*76+30} 1338H{x+i*76-10}Z',c) for i in range(4))
    o+=P(f'M-20 1480H1260V{H}H-20Z','#b7a88f',11,None)+dots(0,1540,W,H,INK,34,mx=.4)
    for x in(130,1090): o+=P(rect(x,900,20,620),INK,6)+P(f'M{x-34} 900L{x-20} 800H{x+40}L{x+54} 900Z',GOLD,9)+P(f'M{x-30} 800L{x+10} 760L{x+50} 800Z',INK,7)
    return o
def cell():
    o=F(rect(0,0,W,H),'#4a5568')+dots(0,0,W,1300,'#333d4f',34,False)
    for r in range(16):
        o+=L(f'M0 {r*140}H{W}',5,'#333d4f')+''.join(L(f'M{x+(r%2)*110} {r*140}v140',5,'#333d4f') for x in range(0,W,220))
    o+=P(rect(420,250,400,330),'#f6c65a',14)+''.join(P(rect(x,240,26,350),INK,5,None) for x in(500,600,700))+F('M420 580L200 2000H1040L820 580Z','#f6c65a','opacity=".22"')
    for gx,gy in((120,700),(120,830),(330,700),(330,830),(880,700),(880,830),(1010,960),(120,960)): o+=''.join(L(f'M{gx+i*26} {gy}v80',9,PAPER) for i in range(4))+L(f'M{gx-16} {gy+70}L{gx+96} {gy+10}',9,PAPER)
    return o
def shop():
    o=F(rect(0,0,W,H),'#7a4a68')+dots(0,0,W,900,'#5a3558',34,False)+P(rect(90,470,1060,26),BROWN,10)
    for x,c in((190,TEAL),(350,'#c98f4c'),(920,BLUE),(1070,RED)): o+=L(f'M{x} 490V540M{x-60} 590L{x} 540L{x+60} 590',9)+P(f'M{x-50} 585H{x+50}L{x+90} 660L{x+66} 960H{x-66}L{x-90} 660Z',c,10)+L(f'M{x} 600V950',6)
    o+=L('M640 490V540M560 600L640 540L720 600',9)+P('M570 590H710L770 680L750 1120H530L510 680Z',GREY,11)+L('M640 610V1110',7)+''.join(P(ell(x,y,13,13),GOLD,5,None) for x in(606,674) for y in(700,790,880,970))+P('M590 590L640 640L690 590Z',RED,8,None)
    o+=P(rect(60,250,1120,24),BROWN,10)
    for x in(230,1000): o+=P(f'M{x-60} 250V150C{x-60} 120 {x+60} 120 {x+60} 150V250Z',INK,9)+P(f'M{x-100} 250H{x+100}V232H{x-100}Z',INK,7)
    o+=G(520,165,.42,pcap())+P(rect(440,330,370,92),GOLD,10)+T(625,402,'SECOND HAND',72)
    return o+P(f'M-20 1420H1260V{H}H-20Z',BROWN,11,None)+dots(0,1480,W,H,INK,34)
def office():
    o=F(rect(0,0,W,H),'#2f6b5a')+''.join(F(rect(x,0,50,H),'#357a66') for x in range(0,W,110))+dots(0,900,W,1500,DTEAL,34,mx=.4)
    for x in(130,880): o+=P(rect(x,330,230,560),INK,12)+P(rect(x+18,348,194,524),'#a5dbe0',7,None)+L(f'M{x+115} 340V880M{x+10} 600H{x+220}',10)+P(f'M{x-50} 300H{x+280}V360H{x-50}Z',GOLD,9)+P(f'M{x-40} 350C{x+30} 560 {x+10} 760 {x-50} 930V350ZM{x+270} 350C{x+200} 560 {x+220} 760 {x+280} 930V350Z',DRED,9)
    o+=P(rect(455,290,330,420),GOLD,12)+P(rect(488,322,264,356),'#8a5a35',7,None)+clip(rect(488,322,264,356),G(497,400,.47,kaiser()))+L(rect(488,322,264,356),7)
    return o+P(f'M-20 1330H1260V{H}H-20Z',BROWN,12,None)+L('M0 1400H1240',7)+dots(0,1430,W,H,INK,34)
def rail():
    o=rays(W,H,880,420,'#8fd0d8','#a5dbe0',18)+P(ell(880,420,120,120),GOLD,10,None)+dots(0,0,W,500,'#5fb0bd',34,False,.4)+P('M-20 900C260 780 500 860 700 900C900 820 1100 830 1260 880V2200H-20Z','#8fbf5a',10,None)
    for x in(90,260,1010,1150): o+=P(f'M{x-70} 960L{x} 660L{x+70} 960Z','#2f6d2a',10)+P(rect(x-10,960,20,50),BROWN,6,None)
    o+=P(f'M-20 1300H1260V{H}H-20Z','#6fa648',10,None)+P('M-20 1330H1260V1450H-20Z','#b7a88f',10,None)+''.join(P(rect(x,1350,34,90),BROWN,6,None) for x in range(-10,1240,90))+L('M0 1366H1240M0 1420H1240',12,INK)
    return o+dots(0,1500,W,H,'#3f7a34',34)
def wheel(x,y,r,c=RED): return P(ell(x,y,r,r),c,11)+L(''.join(f'M{x} {y}L{x+r*.8*math.cos(a*math.pi/4):.0f} {y+r*.8*math.sin(a*math.pi/4):.0f}' for a in range(8)),7)+P(ell(x,y,r*.22,r*.22),GOLD,6,None)
def train():  # 1700x620 heading right
    o=P(rect(30,150,860,300),DTEAL,12)+P('M10 150C60 90 860 90 910 150Z',INK,11)
    for i,x in enumerate((70,235,400,565,730)): o+=P(rect(x,190,130,140),'#f7d98a',9,None)+P(f'M{x+20} 330C{x+20} 280 {x+110} 280 {x+110} 330Z',NAVY if i!=4 else GREY,7,None)+P(ell(x+65,262,30,32),SKIN,7,None)+P(f'M{x+28} 246C{x+24} 212 {x+106} 212 {x+102} 246Z',NAVY,7,None)+L(f'M{x+32} 246H{x+98}',8,RED)+L(f'M{x+45} 276Q{x+65} 268 {x+85} 276',8,HAIRG if i==4 else BROWN)
    o+=L('M40 380H880',9,GOLD)+''.join(wheel(x,470,62) for x in(150,320,600,770))+P(rect(890,400,70,26),INK,6)
    o+=P(rect(950,130,230,330),RED,12)+P(rect(990,180,130,120),'#f7d98a',9,None)+P('M930 130H1200V100H930Z',INK,9)+P('M1180 220H1540C1580 220 1580 440 1540 440H1180Z',INK,12)+L('M1260 224V438M1360 224V438M1460 224V438',9,GOLD)+P('M1450 220V120H1430V84H1530V120H1510V220Z',INK,10)+P('M1290 220C1290 160 1370 160 1370 220Z',GOLD,9)+P(ell(1566,270,30,30),GOLD,8)+P('M1540 440L1660 540H1500Z',DRED,10)
    return o+P(rect(940,430,620,34),DRED,9)+wheel(1040,490,82)+wheel(1230,490,82)+wheel(1410,510,58)+L('M1040 510H1230',16,'#dfe3e8')
def beer(): return P('M330 150C450 140 450 380 330 370L330 330C400 330 400 190 330 190Z','#dfe3e8',10)+P('M60 110H330L316 480H74Z','#f4b52e',12)+F('M90 160H130L134 440H96Z','#fff','opacity=".55"')+L('M190 180V440M250 180V440',7,'#c98f1c')+P('M40 130C10 70 80 20 120 50C140 -10 230 -10 250 40C310 10 380 60 350 130C330 170 280 130 260 160C230 200 200 140 160 160C130 180 70 180 40 130Z','#fff',11)
def coat(): return L('M260 0C300 0 300 50 260 60V90M120 170L260 90L400 170',12)+P('M180 150H340L450 250L500 640L430 660L400 420L420 900H100L120 420L90 660L20 640L70 250Z',GREY,12)+L('M260 210V895',7)+''.join(P(ell(x,y,17,17),GOLD,6,None) for x in(210,310) for y in(300,410,520,630,740))+P('M180 150L260 250L340 150L380 190L280 330L260 260L240 330L140 190Z',RED,9,None)
def cashbox(): 
    o=P('M60 260L120 30H680L740 260Z',DGREY,12)+P('M96 250L144 60H656L704 250Z',INK,8,None)
    for i,(x,y) in enumerate(((110,170),(290,130),(470,170),(200,210),(400,215))): o+=G(x,y,.42,P('M0 0H520V250H0Z','#d7e6c3',14)+T(260,170,'MARK',150,'#2c6b4a'))
    for x in(150,250,360,470,580,640): o+=P(ell(x,268,46,22),GOLD,8)+P(ell(x,250,46,22),GOLD,8)
    return o+P('M40 270H760V560H40Z',GREY,13)+clip(rect(40,270,720,290),dots(40,330,760,560,DGREY,26))+L('M40 340H760',8)+P(rect(340,340,120,120),GOLD,10)+P(ell(400,385,16,16),INK,4,None)+P('M392 390H408L414 432H386Z',INK,3,None)+P(ell(110,480,20,20),GOLD,7,None)+P(ell(690,480,20,20),GOLD,7,None)
def receipt(): return P('M0 0H680V860L640 830L600 860L560 830L520 860L480 830L440 860L400 830L360 860L320 830L280 860L240 830L200 860L160 830L120 860L80 830L40 860L0 830Z',PAPER,12,(10,14))+T(340,140,'RECEIPT',140,RED,INK,8)+L('M50 175H630',7)+T(60,280,'CASH FROM',74,a='start')+T(60,360,'THE TOWN',74,a='start')+T(60,460,'TAKEN BY',74,a='start')+T(60,540,'A CAPTAIN',74,a='start')+L('M60 740H620',7)+T(70,800,'SIGNED',52,'#8a7a5c',a='start')+P(ell(540,470,74,74),RED,9,None)+P(burst(540,470,50,26,9),DRED,6,None)
def sign(): return L('M10 90C40 10 60 10 60 60S20 130 70 90S110 30 130 70S110 120 160 90S210 40 220 80S250 100 290 70S340 60 350 86S400 90 470 40',12,BLUE)+L('M60 130C200 110 360 120 440 104',8,BLUE)
def carriage():  # 1300x700 heading right
    o=P('M60 180H480C520 180 540 420 480 500H120C60 480 40 260 60 180Z',DTEAL,12)+P('M40 180C120 120 440 120 520 180Z',INK,10)+P(rect(200,220,190,180),'#f7d98a',10,None)+clip(rect(200,220,190,180),G(178,216,.44,mayor()))+L(rect(200,220,190,180),10)+L('M110 440H470',8,GOLD)
    o+=P('M500 330H660V380H500Z',BROWN,10)+P('M540 330C530 220 560 190 600 190C650 190 660 240 650 330Z',NAVY,10)+P(ell(602,150,40,42),SKIN,8,None)+P('M556 136C550 86 654 86 648 136Z',NAVY,8,None)+L('M560 134H646',9,RED)+L('M640 260C760 240 860 260 960 270',7)
    o+=wheel(170,530,100,BROWN)+wheel(470,550,80,BROWN)+L('M560 470H980',14,BROWN)
    c='#6b3a22';hb='M760 330C800 280 960 300 1030 290C1060 220 1080 150 1120 110L1130 80L1150 100C1200 120 1240 170 1256 210C1250 240 1220 240 1200 226C1170 220 1150 240 1140 290C1130 360 1100 410 1060 430C980 460 840 460 780 440C740 410 740 360 760 330Z'
    for d in('M790 420L740 520L760 640H800L790 530L850 440Z','M1040 420L1110 500L1070 610L1106 624L1160 500L1090 390Z'): o+=P(d,'#4a2616',9)
    for d in('M830 430L860 530L820 640H862L910 530L890 430Z','M1000 430L990 540L1010 650H1050L1040 540L1070 420Z'): o+=P(d,c,9)
    return o+P(hb,c,12)+P('M770 340C710 340 690 430 710 500C740 470 760 430 780 400Z',INK,8,None)+P('M1110 110C1060 150 1030 230 1010 300L1050 290C1070 230 1100 170 1130 130Z',INK,8,None)+F(ell(1180,158,8,9),INK)+L('M960 296V446M1150 220L1210 150M1150 220L960 330',8,RED)
def wanted(x='cap'):
    return P('M0 0H680V920H0Z',PAPER,13,(10,14))+T(340,150,'WANTED',170,RED,INK,10)+P(rect(80,185,520,540),'#e6c79a',10,None)+clip(rect(80,185,520,540),G(66,140,.6,voigt('sly',1)) if x=='cap' else G(66,140,.6,voigt('sly',0)))+L(rect(80,185,520,540),10)+T(340,850,'THE CAPTAIN' if x=='cap' else 'A SHOEMAKER!',112 if x=='cap' else 100)
def bag(): return P('M130 110C20 200 -10 400 60 460C130 500 330 500 400 460C470 400 440 200 330 110Z','#c79a5a',12)+P('M130 110C100 40 90 20 110 0H350C370 20 360 40 330 110Z','#c79a5a',11)+L('M120 112C190 130 270 130 340 112',14,RED)+T(230,360,'MARK',130)
def zeitung():
    o=P('M0 0H780V1000H0Z',PAPER,12,(10,14))+T(390,105,'BERLINER BLATT',100)+L('M40 130H740M40 146H740',6)+T(390,262,'WHAT A CAPTAIN!',118,RED,INK,9)+P(rect(50,310,370,450),'#8fd0d8',8,None)+clip(rect(50,310,370,450),G(30,300,.46,voigt('sly',1)))+L(rect(50,310,370,450),8)
    return o+''.join(L(f'M460 {334+r*36}H{735-(r%4)*22}',8,'#8a7a5c') for r in range(12))+''.join(L(f'M50 {810+r*34}H{735-(r%3)*40}',8,'#8a7a5c') for r in range(5))
def tour():
    o=F(rect(0,0,W,H),DRED)
    for i in range(-7,8): o+=F(f'M620 -200L{620+i*190-48} 1120H{620+i*190+48}Z',PAPER)
    o+=P('M-20 1000C80 1090 180 1090 280 1000C380 1090 480 1090 580 1000C680 1090 780 1090 880 1000C980 1090 1080 1090 1260 1000V1150H-20Z',GOLD,11)+dots(0,0,W,700,INK,34,False,.5)
    for i in range(12): o+=P(ell(60+i*102,930+40*math.sin(i*1.1),22,26),GOLD,7)
    return o+P(f'M-20 1140H1260V{H}H-20Z','#4b3a63',10,None)+P(ell(620,1560,600,200),'#e6c79a',14)+P('M20 1560A600 200 0 0 0 1220 1560V1640A600 200 0 0 1 20 1640Z',RED,11)+dots(0,1780,W,H,INK,34)
def museum():
    o=F(rect(0,0,W,H),'#6b2f4a')+''.join(F(rect(x,0,60,H),'#7a3a56') for x in range(0,W,130))+F('M500 -20H740L1000 1500H240Z','#f7d98a','opacity=".45"')
    o+=P(f'M-20 1380H1260V{H}H-20Z',BROWN,11,None)+dots(0,1440,W,H,INK,34)
    for x in(150,1090): o+=P(rect(x-14,1080,28,420),GOLD,9)+P(ell(x,1066,30,30),GOLD,9)+P(rect(x-56,1490,112,30),GOLD,9)
    return o
def rope(): return L('M10 20C200 260 720 260 930 20',40)+L('M10 20C200 260 720 260 930 20',24,RED)
def lux():
    o=rays(W,H,300,420,'#f7c653','#f9d679',18)+P(ell(300,420,110,110),PAPER,10,None)+P('M-20 900L200 780L520 820L800 700L1260 820V2200H-20Z','#8fbf5a',10,None)
    for i in range(5): o+=P(f'M{i*260-60} 1300V960C{i*260-60} 860 {i*260+140} 860 {i*260+140} 960V1300H{i*260+200}V820H{i*260-60}Z','#c9b48c',10)
    o+=P(rect(-20,790,1300,50),WALL,10)
    for x in(620,900): o+=P(rect(x,560,120,240),WALL,10)+P(f'M{x-14} 560L{x+60} 380L{x+134} 560Z',BLUE,10)+P(rect(x+40,620,40,80),INK,6,None)
    return o+P(f'M-20 1290H1260V{H}H-20Z','#6fa648',10,None)+P('M-20 1400H1260V1760H-20Z','#b7a88f',11,None)+L('M40 1580H240M400 1580H600M760 1580H960M1120 1580H1240',14,PAPER)+dots(0,1780,W,H,'#3f7a34',34)
def auto():  # 1000x760 old open car heading right
    o=G(270,-20,.36,voigt('sly',0).replace('#c79a5a',BLUE).replace('#8a5a35',BLUE))+P('M690 330L740 130H760L716 330Z','#a5dbe0',8)
    o+=P('M90 330C60 300 80 240 130 240C190 240 220 300 240 360H620L640 320H880C930 330 940 480 920 520H120C70 480 80 380 90 330Z',RED,13)+L('M640 330V515M700 350V500M760 350V500M820 350V500',8)+P(rect(260,390,150,120),DRED,8,None)+L('M600 340L560 250M520 262L600 238',12)+P(ell(945,370,34,38),GOLD,10)+P('M40 540C60 420 280 420 300 540M690 540C710 420 930 420 950 540','none',10,None)+P(rect(60,510,880,30),INK,8)
    return o+wheel(180,570,106,PAPER)+wheel(820,570,106,PAPER)
def statue():
    m={GREY:'#5f8f7a',DGREY:'#47705f',NAVY:'#5f8f7a',RED:'#4f7d6b',SKIN:'#7fb09a',SH:'#4f7d6b',HAIRG:'#9cc7b2',GOLD:'#a9d1bd','#fff':'#a9d1bd','#dfe3e8':'#a9d1bd','#e0a078':'#5f8f7a',DHG:'#47705f','#5a6da0':'#a9d1bd','#6d5f86':'#47705f',PAPER:'#a9d1bd',DRED:'#47705f'}
    s=voigt('sly',1)
    for a,b in m.items(): s=s.replace(f'"{a}"',f'"@{b}"')
    s=s.replace('"@#','"#')
    return s+P(rect(-20,1300,940,70),'#c9b48c',12)+P(rect(40,1370,820,330),WALL,12)+P(rect(140,1420,620,150),GOLD,9)+T(450,1530,'THE CAPTAIN',128)
def orders(): return P('M0 0H460V560H0Z',PAPER,12,(8,12))+T(230,110,'ORDERS',110,RED)+''.join(L(f'M50 {170+i*50}H{410-(i%3)*50}',9,'#8a7a5c') for i in range(5))+P(ell(330,460,60,60),RED,9,None)+T(330,484,'?',74,PAPER)
def calendar(): return P(rect(0,40,560,560),PAPER,13,(10,14))+P(rect(0,40,560,150),RED,12,None)+T(280,168,'DAYS FREE',84,PAPER,INK,8)+''.join(P(rect(x,0,26,74),INK,6,None) for x in(120,410))
g=lambda w,h,i:(w,h,G(10,10,1,i))
fg=lambda i:(460,900,G(30,40,1,i))
sp=lambda t1,t2,w=520,fl=1:(w+40,350,G(12,8,1,bubble(t1,t2,w,fl)))
NEW={**{n:g(920,1330,voigt(m,1)) for n,m in(('cap','sly'),('cap_blink','blink'),('cap_wide','wide'))},**{n:g(920,1330,voigt(m,0)) for n,m in(('shoe','sly'),('shoe_blink','blink'),('shoe_wide','wide'))},
**{n:(540,1160,G(10,140,1,f)) for n,f in(('s_a',soldier()),('s_b',soldier(INK)),('s_c',soldier('#d9b35a')),('f_pol',police()),('f_mayor',mayor()),('f_treas',treas()),('f_kai',kaiser()),('f_cell',cellm()))},
**{f'w_s{i}':fg(full(NAVY,DGREY,i,rifle=1)) for i in(0,1,2)},**{f'w_c{i}':fg(full(GREY,DGREY,i,'off',stc=HAIRG)) for i in(0,1,2)},**{f'w_b{i}':fg(full(GREY,DGREY,i,'off',stc=HAIRG,hold=G(200,430,.36,bag()))) for i in(0,1)},
'bg_rat':(W,H,rathaus()),'bg_ber':(W,H,berlin()),'bg_cell':(W,H,cell()),'bg_shop':(W,H,shop()),'bg_off':(W,H,office()),'bg_rail':(W,H,rail()),'bg_tour':(W,H,tour()),'bg_mus':(W,H,museum()),'bg_lux':(W,H,lux()),
'pcap':g(590,360,pcap()),'coat':g(530,930,coat()),'train':(1700,620,train()),'puff':(300,260,P('M60 200C-10 190 0 100 70 100C70 20 190 10 210 80C290 80 300 190 220 200C180 230 100 230 60 200Z','#fff',9)),'beer':g(450,520,beer()),'cash':g(800,600,cashbox()),'receipt':g(710,900,receipt()),'sign':g(490,160,sign()),'carr':g(1300,700,carriage()),
'want':g(710,950,wanted()),'want2':g(710,950,wanted('shoe')),'bag':g(460,510,bag()),'zeit':g(820,1040,zeitung()),'rope':(940,240,rope()),'auto':(1000,720,G(10,20,1,auto())),'statue':(980,1740,G(40,10,1,statue())),'orders':g(490,600,orders()),'cal':g(600,630,calendar()),
'y1906':(720,150,box('GERMANY, 1906',650)),'oct':(720,150,box('OCTOBER 1906',610)),'name':(720,140,box('WILHELM VOIGT',650,PAPER,80)),'kop':(620,150,box('KÖPENICK',500)),'lon':(560,150,box('LONDON',420)),'luxb':(660,150,box('LUXEMBOURG',560)),'tagm':(460,150,box('MAYOR',390)),'tags':(560,150,box('SHOEMAKER',500,PAPER)),
'broke':(420,320,P(burst(205,155,195,128,14,.76),GOLD,10)+T(205,150,'57',112,RED,PAPER,10)+T(205,212,'AND BROKE',56)),'half':(620,320,P(burst(310,155,295,205,16,.5),PAPER,10)+T(310,165,'HALF HIS LIFE',84,RED,PAPER,8)+T(310,226,'IN PRISON',60)),'four':(620,320,P(burst(310,155,295,205,16,.5),PAPER,10)+T(310,200,'4 YEARS',130,RED,PAPER,8)),
'b_out':sp('GET','OUT!'),'b_fol':sp('FOLLOW','ME!'),'b_sir':sp('YES,','CAPTAIN!'),'b_mon':sp('SHOW ME','THE MONEY!',600),'b_sho':sp("IT'S",'WILHELM!'),'b_ha':sp('HA HA','HA HA!'),'b_what':sp('ME?!','WHY?!',520,-1),'arr':(860,260,G(10,10,1,stamp('ARRESTED!',RED,820))),'free':(760,260,G(10,10,1,stamp('SET FREE!','#2c8a4a',720).replace('font-size="190"','font-size="170"'))),'caught':(760,260,G(10,10,1,stamp('CAUGHT!',RED,700))),
'ontour':(900,190,P('M20 40L120 20H770L870 40L820 95L870 160H20L70 95Z',RED,10)+T(445,132,'LIVE: THE CAPTAIN!',104,PAPER,INK,10)),**{f'n{i}':(400,360,T(200,300,str(i),330,INK)) for i in range(1,11)}}
draw(NEW)
