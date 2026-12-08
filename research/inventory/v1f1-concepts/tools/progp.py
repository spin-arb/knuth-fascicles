# Algorithm P (v1f1 p.32) as printed: count P6 divisions and line executions of Program P (p.33)
def run(L=500):
    prime=[None,2]; n=3; j=1
    c=dict(div=0,p2=0,p4=0,p7_to_p2=0,p8=0,p6_to_p4=0)
    while True:
        j+=1; prime.append(n); c['p2']+=1      # P2
        if j==L: break                         # P3
        while True:
            n+=2; c['p4']+=1                   # P4
            k=2                                 # P5
            while True:
                c['div']+=1; q,r=divmod(n,prime[k])  # P6
                if r==0: c['p6_to_p4']+=1; break
                if q<=prime[k]: c['p7_to_p2']+=1; break
                k+=1; c['p8']+=1
            if r!=0: break
    return prime,c
prime,c=run()
