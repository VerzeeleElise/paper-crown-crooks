B=.15
def car(f,t,x,y,s,r=0,n='car',cr=0):
    if n in('car','car_wide') and (t+.4)%2.7<.12:n='car_blink'
    put(f,n,x,y+math.sin(t*2.6)*5,s,r+math.sin(t*1.7)*.8)
def bub(f,t,n,x,y,s,r,k):put(f,n,x,y,pop(t-k)*s,r)
