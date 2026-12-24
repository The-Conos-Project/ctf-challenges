/* Shared helpers for checker / ask / verify. */
#ifndef LAB_COMMON_H
#define LAB_COMMON_H
#include <stdio.h>
#include <string.h>
#include <openssl/sha.h>
#include "hpflag.h"

static void sha256_hex(const char *s, char out[65]) {
  unsigned char dig[SHA256_DIGEST_LENGTH];
  SHA256((const unsigned char *)s, strlen(s), dig);
  for (int i = 0; i < SHA256_DIGEST_LENGTH; i++) sprintf(out + i * 2, "%02x", dig[i]);
  out[64] = '\0';
}

static int hex_nibble(char c) {
  if (c >= '0' && c <= '9') return c - '0';
  if (c >= 'a' && c <= 'f') return c - 'a' + 10;
  if (c >= 'A' && c <= 'F') return c - 'A' + 10;
  return -1;
}

/* Decode FLAG_XOR_HEX with sha256(key_text) and print the per-lab flag. */
static int reveal_flag(const char *xor_hex, int flag_len, const char *key_text) {
  unsigned char key[SHA256_DIGEST_LENGTH];
  SHA256((const unsigned char *)key_text, strlen(key_text), key);
  if ((int)strlen(xor_hex) != flag_len * 2 || flag_len > 256) return -1;
  unsigned char flag[256];
  for (int i = 0; i < flag_len; i++) {
    int hi = hex_nibble(xor_hex[i * 2]), lo = hex_nibble(xor_hex[i * 2 + 1]);
    if (hi < 0 || lo < 0) return -1;
    flag[i] = (unsigned char)(((hi << 4) | lo) ^ key[i % SHA256_DIGEST_LENGTH]);
  }
  hpflag_print(flag, flag_len);
  return 0;
}
#endif
