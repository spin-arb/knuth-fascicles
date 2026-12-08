/* Harness around the pinned TestU01 copy of Knuth's integer code (included verbatim). */
#include <stdio.h>
#include "int.inc"
int main(void) {
  long seeds[] = {0, 1, 2, 310952, 314159, 123456789, 1073741821};
  long a[2009]; int s, i, m;
  for (s = 0; s < 7; s++) {
    ran_start(seeds[s]);
    printf("state %ld", seeds[s]); for (i = 0; i < 100; i++) printf(" %ld", ran_x[i]); printf("\n");
    printf("next %ld", seeds[s]); for (i = 0; i < 1000; i++) printf(" %ld", ran_arr_next()); printf("\n");
  }
  ran_start(310952); for (m = 0; m < 2009; m++) ran_array(a, 1009); printf("check1 %ld\n", ran_x[0]);
  ran_start(310952); for (m = 0; m < 1009; m++) ran_array(a, 2009); printf("check2 %ld\n", ran_x[0]);
  /* reinitialisation resets the scalar buffer */
  ran_start(5); for (i = 0; i < 37; i++) ran_arr_next(); ran_start(5); printf("reinit %ld", 5L);
  for (i = 0; i < 5; i++) printf(" %ld", ran_arr_next()); printf("\n");
  return 0;
}
