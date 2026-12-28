import art,asyncio,random
from art import *
LAY=art.LAY;Q=random.Random(9)
def leafs(c,n,y0,y1,seed,big=1):
    q=random.Random(seed);o=''
    for i in range(n):
        x=q.randint(-60,W+60);y=y0+(y1-y0)*i/n;s=q.uniform(.7,1.3)*big
        for a in range(-165,0,33): o+=f'<g transform="translate({x},{y:.0f}) rotate({a}) scale({s:.2f})">'+P('M0 0C70 -60 210 -60 290 0C210 40 70 40 0 0Z',c,6,None)+L('M10 0H270',4)+'</g>'
    return o
def daybeach():
    o=rays(W,H,620,500,'#7cc9bd','#94d6cb',18)+leafs('#2f7d46',11,760,1060,1,1.3)+leafs('#4f9a3c',9,980,1230,2,1.1)
    for x,s,f in ((160,1.25,1),(1080,1.35,-1),(640,1.0,1)): o+=palm(x,1200,s,'#1d5a3a',f)
    return o+P(f'M-20 1230C300 1170 800 1270 1260 1200V{H}H-20Z','#e9c178',10,None)+dots(0,1300,W,H,'#b87f3a',34)
def deep():
    o=F(rect(0,0,W,H),'#143d33')+dots(0,0,W,1200,'#1d5a45',36,False)
    o+=leafs('#1d5a3a',13,250,1000,5,1.5)+leafs('#2f7d46',12,800,1500,6,1.5)+leafs('#4f9a3c',11,1300,2150,7,1.6)
    for x in (150,980): o+=P(f'M{x} -20C{x+40} 500 {x-30} 900 {x+20} 1500H{x+130}C{x+90} 900 {x+140} 500 {x+110} -20Z','#5a3a26',10)
    for x in (400,720): o+=L(f'M{x} -20C{x-60} 300 {x+90} 420 {x+10} 760',16,'#0f2a22')
    return o
def camp():
    o=F(rect(0,0,W,H),'#1a2440')+dots(0,200,W,1100,'#2b3f6b',34)+''.join(F(burst(Q.randint(60,1180),Q.randint(60,620),9,3,4),PAPER) for _ in range(40))
    o+=palm(120,1200,1.3,'#0f1c26')+palm(1130,1220,1.4,'#0f1c26',-1)+P(f'M-20 1180C300 1130 800 1210 1260 1150V{H}H-20Z','#8a6a4a',10,None)+dots(0,1250,W,H,INK,34)
    o+=P('M180 1290L470 860L760 1290Z','#d9c39a',11,(8,10))+F('M470 860L760 1290H560Z',INK,'opacity=".3"')+P('M390 1290L470 960L550 1290Z',INK,8,None)
    return o
def fire(): return P('M150 300C20 300 0 190 70 110C80 160 110 160 110 120C100 60 140 30 170 0C170 70 240 100 250 190C260 260 220 300 150 300Z',RED,9)+P('M150 300C80 300 80 230 120 180C130 210 150 200 150 170C190 200 210 300 150 300Z',GOLD,7,None)+P('M10 330L290 280L300 310L20 360Z',BROWN,8)+P('M10 285L290 330L280 360L0 312Z','#a5642f',8)
def scope():
    return f'<path d="M-50 -50H1290V2250H-50ZM620 390A470 470 0 1 0 620 1330A470 470 0 1 0 620 390Z" fill="{INK}" fill-rule="evenodd"/>'+L(ell(620,860,470,470),26,GOLD)+L(ell(620,860,488,488),8)
def mosquito():
    o=''
    for a in (-38,-14): o+=f'<g transform="translate(330,250) rotate({a})">'+P('M0 0C60 -90 330 -120 380 -40C330 40 80 50 0 0Z','#cfe0dc',9,None,'fill-opacity=".9"')+L('M20 -6C120 -50 260 -60 350 -40M60 6C160 0 240 -10 320 -10',4)+'</g>'
    for d in ('M260 330L180 480L120 500','M310 350L290 520L230 580','M360 350L390 530L350 600','M410 340L500 470L520 560','M230 300L110 380L60 360'): o+=L(d,13)
    o+=P('M300 300C400 270 560 330 640 430C540 440 370 400 300 350Z',RED,10)+L('M400 296C392 340 398 372 410 384M480 322C470 360 480 392 492 408M555 362C548 390 556 410 566 422',8)
    o+=P(ell(290,310,72,60),'#5a3558',10)+P(ell(205,300,52,46),'#5a3558',10)+P(ell(186,286,19,19),'#fff',6,None)+F(ell(180,288,8,9),INK)+L('M160 320L20 440',11)+L('M190 258C170 210 130 200 100 210M215 256C220 200 190 170 160 168',7)
    return o
def man(c,h,dark=0):
    b='#3a3350' if dark else c;s='#4a4366' if dark else SKIN;hh='#2a2440' if dark else h
    return P('M6 150C4 90 20 70 50 70C80 70 96 90 94 150Z',b,7,None)+P(ell(50,38,26,29),s,7,None)+P('M22 32C22 -4 78 -4 78 32C60 22 40 22 22 32Z',hh,6,None)
def face(c,hair,kind,skin=SKIN):
    o=P('M30 1010C30 560 110 470 200 455H320C410 470 490 560 490 1010Z',c,11)+P('M205 380H315V480C280 510 240 510 205 480Z',skin,9,None)
    if kind=='w': o+=P('M90 220C70 90 160 40 260 40C360 40 450 90 430 220C430 340 410 420 380 440H140C110 420 90 340 90 220Z',hair,10)
    o+=P('M135 220C130 120 190 90 260 90C330 90 390 120 385 220C385 340 330 410 260 410C190 410 135 340 135 220Z',skin,10,None)+clip('M135 220C130 120 190 90 260 90C330 90 390 120 385 220C385 340 330 410 260 410C190 410 135 340 135 220Z',dots(270,120,390,410,'#d98b62',18,fn=lambda x,y:(x-280)/100*.85))
    for x in (210,315): o+=P(ell(x,232,27,23),'#fff',6,None)+F(ell(x,234,11,12),INK)+L(f'M{x-22} 268Q{x} 278 {x+22} 268',4)
    o+=L('M180 192Q208 178 236 196M290 196Q318 178 346 192',10)+L('M258 236C246 280 244 296 268 298',7)
    if kind=='w': o+=P('M130 210C140 110 200 80 260 84C330 80 384 110 392 210C350 170 320 140 262 140C200 140 170 170 130 210Z',hair,8,None)+L('M222 346Q262 330 300 346',9)
    else: o+=P('M124 210C100 90 180 50 262 54C350 50 420 90 396 210C376 160 340 140 262 142C190 140 150 160 124 210Z',hair,9,None)+P('M140 270C150 330 190 322 260 322C330 322 370 330 380 270C392 390 330 440 260 440C190 440 128 390 140 270Z',hair,9,None)+F('M220 352Q262 338 302 352Q262 374 220 352Z',INK)
    return o
def bubble(t1,t2,w=520,fl=1): 
    b=f'M60 20H{w-60}C{w} 20 {w} 230 {w-60} 230H{w*.55:.0f}L{w*.5-90*fl:.0f} 320L{w*.36:.0f} 230H60C0 230 0 20 60 20Z'
    return P(b,'#fff',10)+T(w/2,115,t1,88)+T(w/2,202,t2,88,RED)
def paper():
    o=P('M0 0H780V1000H0Z',PAPER,12,(10,14))+T(390,105,'THE MORNING NEWS',92)+L('M40 130H740M40 146H740',6)+T(390,310,'FRAUD!',210,RED,INK,12)+T(390,390,'THE LAND THAT NEVER WAS',62)
    o+=G(50,430,.38,mapbg())+f'<g transform="translate(66,440) scale(.36)">{hole()}</g>'
    for r in range(9): o+=L(f'M430 {450+r*36}H{735-(r%4)*22}',8,'#8a7a5c')
    for r in range(5): o+=L(f'M45 {810+r*36}H{370-(r%3)*20}M430 {810+r*36}H{735-(r%3)*24}',8,'#8a7a5c')
    return o
def paris():
    o=rays(W,H,340,560,'#e98a72','#f0a08a',18)+P(ell(340,560,140,140),PAPER,10,None)+dots(0,0,W,600,RED,34,False,.45)
    o+=P('M360 1300V640H560V830H680V640H880V1300Z','#7a4a68',10)+F('M820 640H880V1300H820ZM510 640H560V1300H510Z',INK,'opacity=".35"')
    for x in (400,480,720,800): o+=P(f'M{x-20} 800V700C{x-20} 670 {x+20} 670 {x+20} 700V800Z',INK,6,None)
    o+=P(ell(620,930,72,72),GOLD,9,None)+''.join(L(f'M620 930L{620+70*math.cos(a*math.pi/4):.0f} {930+70*math.sin(a*math.pi/4):.0f}',6) for a in range(8))+P('M600 830L620 480L640 830Z','#7a4a68',8,None)
    q=random.Random(3);x=-30
    while x<W:
        w=q.randint(170,230);y=q.randint(1090,1170);o+=P(rect(x,y,w,1200),q.choice(['#f0dcb8','#e6c79a','#d9b38a']),9,None)+P(f'M{x-10} {y}L{x+24} {y-110}H{x+w-24}L{x+w+10} {y}Z',BLUE,9,None)
        for a in range(3):
            for b in range(3): o+=P(rect(x+20+a*(w-40)/3,y+36+b*130,34,70),INK if q.random()<.5 else GOLD,5,None)
        x+=w
    return o+dots(0,1350,W,H,INK,30)
def bars(): return ''.join(P(rect(x,-20,46,1960),'#6d7580',10,(8,0)) for x in range(60,1080,190))+P(rect(-20,330,1120,56),'#5c6470',10)+P(rect(-20,1690,1120,56),'#5c6470',10)
def gavel(): return f'<g transform="rotate(-28 400 300)">{P("M330 270H800V330H330Z","#a5642f",11)}{P("M210 130H390V470H210Z",BROWN,12)}{P("M190 100H410V160H190ZM190 440H410V500H190Z",GOLD,10)}</g>'
def cath():
    o=F(rect(0,0,W,H),'#2a2448')+dots(0,0,W,1100,'#4b3a73',34)+P(ell(300,400,120,120),PAPER,9,None)
    c='#c9b48c';o+=P('M260 1500V800L620 560L980 800V1500Z',c,12)+P('M170 1500V620H350V1500ZM890 1500V620H1070V1500Z','#d9c7a0',12)+P('M150 620L260 420L370 620ZM870 620L980 420L1090 620Z',DRED,11)
    for x in (260,980): o+=L(f'M{x} 420V320M{x-34} 356H{x+34}',14)+P(f'M{x-36} 860V750C{x-36} 700 {x+36} 700 {x+36} 750V860Z',INK,8,None)
    o+=L('M620 560V440M578 490H662',16)+P(ell(620,840,80,80),TEAL,10,None)+L('M540 840H700M620 760V920',8)+P('M510 1500V1160C510 1020 730 1020 730 1160V1500Z',INK,11,None)+P('M550 1500V1180C550 1080 690 1080 690 1180V1500Z',GOLD,8,None)
    return o+P(rect(-20,1500,1300,760),'#5a4a6a',11)+dots(0,1540,W,H,INK,32)+L('M100 1560H1140M40 1640H1200',9)
def cannon(): return P('M60 150L420 60L440 150L90 250Z','#5c6470',11)+P(ell(170,250,88,88),BROWN,11)+L('M170 165V335M85 250H255M110 190L230 310M230 190L110 310',10)+P(ell(170,250,22,22),GOLD,7,None)
def coffin(): return P('M40 200L160 90H760L860 200L800 380H100Z',BROWN,12)+P('M300 90H620L650 380H270Z',RED,10,None)+P('M420 90H500L506 380H414Z',GOLD,8,None)+G(300,-120,.62,crown())+L('M100 300H800',7)
def road(): return P('M130 560L300 60H380L550 560Z','#8d8a94',10)+L('M290 110H390M262 180H418M236 260H444M206 350H474M176 450H504M340 60V110M310 110V180M370 110V180M340 180V260M290 260V350M390 260V350M340 350V450M260 450V556M420 450V556',7)+P(rect(560,140,22,420),INK,5)+P('M530 80H612L596 150H546Z',GOLD,8)
def house(): return P(rect(130,260,420,300),PAPER,11)+P('M90 270L340 60L590 270Z',RED,11)+P(rect(290,390,100,170),BROWN,9)+P(rect(170,310,80,80),TEAL,8)+P(rect(430,310,80,80),TEAL,8)
def bank(): return P('M60 220L340 60L620 220Z',GOLD,11)+T(340,196,'BANK',84)+P(rect(80,520,520,50),PAPER,10)+''.join(P(rect(x,230,56,290),PAPER,9) for x in (110,230,380,500))
def cross(): return P('M60 0L200 140L340 0L400 60L260 200L400 340L340 400L200 260L60 400L0 340L140 200L0 60Z',RED,13)
def bicorne(): return P('M10 190C60 60 170 10 300 10C430 10 540 60 590 190C480 150 400 140 300 140C200 140 120 150 10 190Z',INK,11)+L('M50 165C140 60 460 60 550 165',9,GOLD)+P(ell(300,84,38,38),RED,8,None)+P(ell(300,84,16,16),GOLD,6,None)
def grave(): return P('M20 380V120C20 -10 260 -10 260 120V380Z','#8d8a94',11)+T(140,190,'R.I.P.',76)+L('M60 240H220M60 280H190',8)
NEW={'bg_day':(W,H,daybeach()),'bg_deep':(W,H,deep()),'bg_camp':(W,H,camp()),'fire':(320,380,G(6,8,1,fire())),
'bg_sea':(W,H,F(rect(0,0,W,H),'#7cc9bd')+dots(0,0,W,900,'#9adacf',34,False)+P(f'M-20 960H1260V{H}H-20Z',TEAL,10,None)+''.join(L(f'M{Q.randint(0,1150)} {Q.randint(990,1500)}q34 -26 68 0t68 0',7,'#7cc9bd') for _ in range(50))),'scope':(W,H,scope()),
'bg_sick':(W,H,rays(W,H,620,860,'#4b3a63','#5a4676',20)+dots(0,1100,W,H,INK,34)+dots(0,0,W,500,INK,34,False,.5)),'mosq':(720,640,G(20,20,1,mosquito())),
'm_dark':(104,160,G(2,4,1,man('','',1))),'m0':(104,160,G(2,4,1,man(RED,BROWN))),'m1':(104,160,G(2,4,1,man(TEAL,INK))),'m2':(104,160,G(2,4,1,man(GOLD,'#6b2f1c'))),
'key':(620,110,box('1 FIGURE = 5 PEOPLE',590,PAPER,58)),'p200':(620,320,P(burst(310,155,295,205,16,.5),PAPER,10)+T(310,165,'ALMOST 200',74,RED,PAPER,8)+T(310,226,'MORE!',60)),
'march':(660,150,box('MARCH, 1823',600)),'belize':(620,150,box('TO BELIZE',500,PAPER)),'x':(420,430,G(10,10,1,cross())),'road':(700,620,road()),'house':(700,620,house()),'bank':(700,620,bank()),
'part3':(660,260,G(10,10,1,stamp('PART 3',RED,620))),'f_m':(540,1020,G(10,8,1,face('#7a4a2c','#5a3322','m'))),'f_w':(540,1020,G(10,8,1,face(BLUE,'#a5642f','w'))),
'b_inn':(560,350,G(12,8,1,bubble("HE'S",'INNOCENT!'))),'b_his':(560,350,G(12,8,1,bubble('BLAME','HIS STAFF!',520,-1))),'paper':(820,1040,G(10,10,1,paper())),
'bg_paris':(W,H,paris()),'par_box':(660,150,box('PARIS',440)),'avendre':(740,1000,G(10,8,1,P(rect(330,560,44,420),'#a5642f',9)+P(rect(10,10,690,580),PAPER,12,(8,12))+L(rect(34,34,642,532),6,RED)+T(355,165,'&#192; VENDRE',112,RED)+f'<g transform="translate(165,160) scale(.45)">{P(COAST,"#8fbf5a",16)}</g>'+T(355,545,'POYAIS',92))),
'bars':(1080,1920,bars()),'gavel':(860,640,G(10,20,1,gavel())),'block':(560,130,P(rect(20,20,510,90),BROWN,11)),'notg':(980,260,G(10,10,1,stamp('NOT GUILTY','#2c8a4a',930))),
'deed':(560,400,G(12,10,1,P('M0 0H520V360H0Z',PAPER,10,(6,10))+L('M20 20H500V340H20Z',5,TEAL)+T(260,110,'LAND FOR SALE',80,DTEAL)+T(260,220,'POYAIS',110,RED)+L('M70 280H450M70 310H380',6,'#8a7a5c'))),
**{f'y{y}':(420,170,box(str(y),340,GOLD,96)) for y in (1827,1829,1831,1833,1835,1837)},
'ven_box':(760,150,box('VENEZUELA',600)),'bicorne':(620,220,G(10,10,1,bicorne())),'pension':(700,150,P('M20 40L90 20H600L680 40L640 80L680 130H20L60 80Z',RED,9)+T(345,112,"GENERAL'S PENSION",80,PAPER,INK,8)),
'bg_cath':(W,H,cath()),'cannon':(480,360,G(10,10,1,cannon())),'coffin':(900,560,G(10,140,1,coffin())),'smoke':(300,260,P('M60 200C-10 190 0 100 70 100C70 20 190 10 210 80C290 80 300 190 220 200C180 230 100 230 60 200Z','#efe0c4',9)),
'grave':(290,400,G(6,8,1,grave())),'end':(660,260,G(10,10,1,stamp('THE END',RED,620))),'next':(860,140,box('FOLLOW FOR THE NEXT CROOK',820,PAPER,72)),'rip':(10,10,''),
'fakeb':(360,150,box('FAKE',310,RED)),'realb':(360,150,box('REAL',310)),'paperb':(360,150,box('PAPER',310,PAPER)),'empty':(620,300,P(burst(310,150,290,190,14,.5),PAPER,10)+T(310,190,'GONE!',120,RED,PAPER,8))}
NEW.update({'qm':(300,400,T(150,330,'?',360,RED,INK,24)),'hers':(360,150,box('HERS',310)),'moon':(300,300,P(ell(150,150,110,110),PAPER,10)+dots(150,40,250,260,'#cdb878',20,fn=lambda x,y:(x-140)/110*.8 if (x-150)**2+(y-150)**2<100**2 else 0)),'yes':(360,150,box('TRUE',310))})
LAY.update(NEW)

def draw(new):
    LAY.update(new);names=sys.argv[1:] or [n for n in LAY if not os.path.exists(f'lay/{n}.png') or n in new]
    asyncio.run(main(names))
