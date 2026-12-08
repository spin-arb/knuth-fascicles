# Small printed values in v1f1 checked by arithmetic
print('28126/14 =', 28126 / 14)                                  # p.2 eq. (1)
print('ASCII MMIX =', ''.join('%02x' % ord(c) for c in 'MMIX'))  # p.3
print('signed octa range', -2**63, 2**63 - 1)                     # p.4
rc = 0x00003228000bb091                                           # p.76
print('rC #0000 3228 000b b091 -> mems', rc >> 32, 'oops', rc & 0xffffffff)
print('P1-P8 + P9-P11 oops less final TRAP 5:', 641543 + 124559 - 5)
print('space saved (m-1)(k-1)-2 for k=2, m=3,4:', [(m - 1) * (2 - 1) - 2 for m in (3, 4)])  # p.53
