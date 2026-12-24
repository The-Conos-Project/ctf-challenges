/*
 * Per-lab flags for Hackploy (manifest "dynamic_flags": true).
 *
 * The entrypoint writes HACKPLOY_FLAG_SALT to SALT_PATH (root:hpflag 0440).
 * checker/ask are installed setgid hpflag (mode 2111) so they can read it,
 * while the student cannot. With a salt, CN{inner} is printed as
 *   CN{inner_<first 8 hex of HMAC-SHA256(salt, "CN{inner}")>}
 * which must match DynamicFlag() in hackploy-platform internal/api/flagsec.go.
 * Without a salt (older platform), the base flag is printed unchanged.
 *
 * Test vector: salt "0123456789abcdef", base "CN{test_flag}"
 *   -> "CN{test_flag_047b3a7c}"
 */
#ifndef HPFLAG_H
#define HPFLAG_H

#include <stdio.h>
#include <string.h>
#include <openssl/evp.h>
#include <openssl/hmac.h>

#ifndef HPFLAG_SALT_PATH
#define HPFLAG_SALT_PATH "/etc/hackploy-lab/salt"
#endif

static int hpflag_read_salt(char *out, size_t out_sz) {
  FILE *f = fopen(HPFLAG_SALT_PATH, "r");
  if (!f) return 0;
  size_t n = fread(out, 1, out_sz - 1, f);
  fclose(f);
  while (n > 0 && (out[n - 1] == '\n' || out[n - 1] == '\r' || out[n - 1] == ' '))
    n--;
  out[n] = '\0';
  return n > 0;
}

/* Print base (len bytes, not NUL-terminated) as the per-lab flag + newline. */
static void hpflag_print(const unsigned char *base, int len) {
  char salt[256];
  if (len < 1 || base[len - 1] != '}' || !hpflag_read_salt(salt, sizeof salt)) {
    fwrite(base, 1, (size_t)len, stdout);
    putchar('\n');
    return;
  }
  unsigned char mac[EVP_MAX_MD_SIZE];
  unsigned int mac_len = 0;
  HMAC(EVP_sha256(), salt, (int)strlen(salt), base, (size_t)len, mac, &mac_len);
  fwrite(base, 1, (size_t)(len - 1), stdout);
  printf("_%02x%02x%02x%02x}\n", mac[0], mac[1], mac[2], mac[3]);
}

#endif
