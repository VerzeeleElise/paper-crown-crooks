B=.15
def bust(f,t,x,y,s,n='cap',r=0):
    if '_' not in n and (t+.4)%2.7<.12:n+='_blink'
    put(f,n,x,y+math.sin(t*2.6)*5,s,r+math.sin(t*1.7)*.8)
def bub(f,t,n,x,y,s,r,k):put(f,n,x,y,pop(t-k)*s,r)
def who(f,t,n,x,s=1.12,k=0):person(f,t,n,x,1286 if s==1.12 else 1936-580*s,s,k)
def walk(f,t,n,x,y,s,p=0):q=t*3.4+p;put(f,f'{n}{int(q)%2}',x,y-abs(math.sin(q*math.pi))*14*s,s)
def squad(f,t,x,y,s,lead=1,gap=230,k=4,c='w_c'):
    # soldiers walking right behind the captain; x = captain
    for i in range(k,0,-1):walk(f,t,'w_s',x-i*gap*s,y+(i%2)*26*s,s,i*.5)
    if lead:walk(f,t,c,x,y+20*s,s*1.08)
