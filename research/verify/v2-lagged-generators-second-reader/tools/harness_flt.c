/* Harness around the pinned TestU01 copy of Knuth's fractional code (included verbatim). */
#include <stdio.h>
#include "flt.inc"
int main(void) {
  long seeds[] = {0, 1, 2, 310952, 314159, 123456789, 1073741821};
  double a[2009]; int s, i, m;
  for (s = 0; s < 7; s++) {
    ranf_start(seeds[s]);
    printf("state %ld", seeds[s]); for (i = 0; i < 100; i++) printf(" %a", ran_u[i]); printf("\n");
    printf("next %ld", seeds[s]); for (i = 0; i < 1000; i++) printf(" %a", ranf_arr_next()); printf("\n");
  }
  ranf_start(310952); for (m = 0; m < 2009; m++) ranf_array(a, 1009); printf("check1 %.20f %a\n", ran_u[0], ran_u[0]);
  ranf_start(310952); for (m = 0; m < 1009; m++) ranf_array(a, 2009); printf("check2 %.20f %a\n", ran_u[0], ran_u[0]);
  return 0;
}
