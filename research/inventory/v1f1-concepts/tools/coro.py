# The coroutine example of v1f1 1.4.2' p.67: input code (1) and expected output (2)
def translate(s):
    chars=[c for c in s if ord(c)>0x20]; out=[]; i=0
    while True:
        c=chars[i]; i+=1
        if c.isdigit():
            n=int(c); d=chars[i]; i+=1; out.extend([d]*(n+1))
        else: out.append(c)
        if out and '.' in out: break
    s=''.join(out); s=s[:s.index('.')+1]
    return ' '.join(s[k:k+3] for k in range(0,len(s),3))
r=translate('a2b5e3426fg0zyw3210pq89r.')
print(r); print(r=='abb bee eee e44 446 66f gzy w22 220 0pq 999 999 999 r.')
print(repr(translate('1.')))
