"""Check historical author code without modifying the cached source.
Usage: python3 check.py PATH/TO/uknuth.c
"""
from pathlib import Path
import hashlib, subprocess, sys, tempfile
source = Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(source).hexdigest() == 'f0d76a4b605674da145c66329b2335762bccc12cb2c4051fd0532bce203a8df2'
s = source.decode()
blocks = s.split('/***************************** Knuth\'s code ********************************/')
assert len(blocks) == 4
for name, block in zip(('integer', 'fractional'), blocks[2:]):
    author = block.split('/* ========================= end of Knuth\'s code')[0]
    fp = name == 'fractional'
    typ, start, array, state, nextfn = ('double','ranf_start','ranf_array','ran_u','ranf_arr_next') if fp else ('long','ran_start','ran_array','ran_x','ran_arr_next')
    expected = '0.36410514377569680455' if fp else '995235265L'
    op = 'double z = ref[j-100]+ref[j-37]; ref[j] = z-(int)z;' if fp else 'ref[j] = (ref[j-100]-ref[j-37]) & ((1L<<30)-1);'
    harness = f'''
#include <assert.h>
#include <stdio.h>
int main(void) {{
  {typ} a[2009], ref[5000], output[300];
  {start}(310952L);
  for(int j=0;j<2009;j++) {array}(a,1009);
  assert({state}[0] == {expected});
  {start}(310952L);
  for(int j=0;j<1009;j++) {array}(a,2009);
  assert({state}[0] == {expected});
  long seeds[]={{0,1,310952,1073741821L}};
  int lengths[]={{100,101,137,199,1009}};
  for(int z=0;z<4;z++) {{
    {start}(seeds[z]);
    for(int j=0;j<100;j++) ref[j]={state}[j];
    for(int j=100;j<5000;j++) {{ {op} }}
    int offset=0;
    for(int k=0;k<5;k++) {{
      int n=lengths[k]; {array}(a,n);
      for(int j=0;j<n;j++) assert(a[j]==ref[offset+j]);
      offset+=n;
      for(int j=0;j<100;j++) assert({state}[j]==ref[offset+j]);
    }}
    {start}(seeds[z]);
    for(int j=0;j<300;j++) output[j]={nextfn}();
    for(int j=0;j<300;j++) assert(output[j]==ref[(j/100)*1009+j%100]);
  }}
  puts("{name}: published value, chunk/state invariant and 100-of-1009 sampling PASS");
}}
'''
    with tempfile.TemporaryDirectory() as td:
        p = Path(td)/'check.c'
        p.write_text(author + harness)
        subprocess.run(['cc','-std=c99','-O2',str(p),'-o',td+'/check'],check=True)
        subprocess.run([td+'/check'],check=True)
