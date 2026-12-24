/*
 * Keyword station: ./checker '<keyword>' prints the flag for the right keyword.
 * Built with -DEXPECTED_HASH, -DFLAG_XOR_HEX (flag XOR sha256(keyword)), -DFLAG_LEN.
 * Installed root:hpflag 2111: runnable, not readable; setgid reads the lab salt.
 */
#include <stdio.h>
#include <string.h>
#include "common.h"

int main(int argc, char **argv) {
  if (argc < 2) {
    fprintf(stderr, "Foydalanish: ./checker '<kalit soʻz>'\n");
    return 1;
  }
  char got[65];
  sha256_hex(argv[1], got);
  if (strcmp(got, EXPECTED_HASH) != 0) {
    puts("Notoʻgʻri kalit soʻz. Qidirishda davom eting.");
    return 1;
  }
  puts("Toʻgʻri! Flagingiz:");
  return reveal_flag(FLAG_XOR_HEX, FLAG_LEN, argv[1]) == 0 ? 0 : 1;
}
