/* The paper theater's compositor (opening/theater.py, lightbox.py) in C: the same arithmetic, many times faster. */
#include <math.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
/* Lay a premultiplied RGBA sheet over linear light. L: H x W x 3 float, stride in floats. light: 3 floats, or per pixel. */
void over(float *restrict L, long Ls, const uint8_t *restrict a, long as, int w, int h, const float *lut,
          const float *light, long lis, int lic, float *Tc, long Ts, float gain) {
  for (int y = 0; y < h; y++) {
    float *l = L + y * Ls; const uint8_t *p = a + y * as; const float *g = light + (lic ? y * lis : 0); float *t = Tc ? Tc + y * Ts : 0;
    for (int x = 0; x < w; x++, l += 3, p += 4) {
      uint32_t A = p[3]; if (!A) continue;
      float g0, g1, g2;
      if (!lic) { g0 = light[0]; g1 = light[1]; g2 = light[2]; } else if (lic == 1) { g0 = g1 = g2 = g[x]; } else { g0 = g[3*x]; g1 = g[3*x+1]; g2 = g[3*x+2]; }
      g0 *= gain; g1 *= gain; g2 *= gain;
      if (A == 255) { l[0] = lut[p[0]] * g0; l[1] = lut[p[1]] * g1; l[2] = lut[p[2]] * g2; if (t) t[x] = 0; continue; }
      float al = A / 255.0f, k = 1.0f - al; uint32_t r = p[0] * 255u / A, gg = p[1] * 255u / A, b = p[2] * 255u / A;
      if (r > 255) r = 255; if (gg > 255) gg = 255; if (b > 255) b = 255;
      l[0] = l[0] * k + lut[r] * al * g0; l[1] = l[1] * k + lut[gg] * al * g1; l[2] = l[2] * k + lut[b] * al * g2; if (t) t[x] *= k;
    }
  }
}
void shade(float *restrict L, long Ls, const uint8_t *restrict a, long as, int w, int h, float s, float *Tc, long Ts) {
  s /= 255.0f;
  for (int y = 0; y < h; y++) { float *l = L + y * Ls; const uint8_t *p = a + y * as + 3; float *t = Tc ? Tc + y * Ts : 0;
    for (int x = 0; x < w; x++, l += 3, p += 4) { if (!*p) continue; float m = 1.0f - s * *p; l[0] *= m; l[1] *= m; l[2] *= m; if (t) t[x] *= m; } }
}
void addl(float *restrict L, long Ls, const uint8_t *restrict a, long as, int w, int h, const float *lut, float g0, float g1, float g2, int mono) {
  for (int y = 0; y < h; y++) { float *l = L + y * Ls; const uint8_t *p = a + y * as;
    for (int x = 0; x < w; x++, l += 3, p += 4) { if (mono) { if (!p[0]) continue; float v = lut[p[0]]; l[0] += v * g0; l[1] += v * g1; l[2] += v * g2; }
      else { if (!(p[0] | p[1] | p[2])) continue; l[0] += lut[p[0]] * g0; l[1] += lut[p[1]] * g1; l[2] += lut[p[2]] * g2; } } }
}
/* warm or cool pools of light: elliptical gaussians added to a light field (H x W x 3) */
void pool(float *restrict F, int W, int H, float cx, float cy, float rx, float ry, float r, float g, float b) {
  float *ex = malloc(W * sizeof(float));
  for (int x = 0; x < W; x++) { float d = (x - cx) / rx; ex[x] = expf(-d * d); }
  for (int y = 0; y < H; y++) { float d = (y - cy) / ry; d = d * d; if (d > 12) continue; float e = expf(-d); float *f = F + (long)y * W * 3;
    for (int x = 0; x < W; x++) { float v = e * ex[x]; f[3*x] += v * r; f[3*x+1] += v * g; f[3*x+2] += v * b; } }
  free(ex);
}
static void boxh(const float *a, float *o, int w, int h, int r) { float n = 1.0f / (2 * r + 1);
  for (int y = 0; y < h; y++) for (int c = 0; c < 3; c++) { const float *p = a + (long)y * w * 3 + c; float *q = o + (long)y * w * 3 + c; double s = 0;
    for (int i = -r; i <= r; i++) { int j = i < 0 ? 0 : i >= w ? w - 1 : i; s += p[3*j]; }
    for (int x = 0; x < w; x++) { q[3*x] = s * n; int u = x - r, v = x + r + 1; u = u < 0 ? 0 : u; v = v >= w ? w - 1 : v; s += p[3*v] - p[3*u]; } } }
static void boxv(const float *a, float *o, int w, int h, int r) { float n = 1.0f / (2 * r + 1); int W3 = w * 3; double *s = calloc(W3, sizeof(double));
  for (int i = -r; i <= r; i++) { int j = i < 0 ? 0 : i >= h ? h - 1 : i; const float *p = a + (long)j * W3; for (int x = 0; x < W3; x++) s[x] += p[x]; }
  for (int y = 0; y < h; y++) { float *q = o + (long)y * W3; int u = y - r, v = y + r + 1; u = u < 0 ? 0 : u; v = v >= h ? h - 1 : v; const float *pu = a + (long)u * W3, *pv = a + (long)v * W3;
    for (int x = 0; x < W3; x++) { q[x] = s[x] * n; s[x] += pv[x] - pu[x]; } } free(s); }
static void box2(float *a, float *t, int w, int h, int r) { if (r < 1) return; boxv(a, t, w, h, r); boxh(t, a, w, h, r); }
void bloom(float *restrict L, int W, int H, float amount, float thresh, float px) {
  int k = 4, w = W / k, h = H / k; long n = (long)w * h * 3; float *S = malloc(n * 4), *hot = malloc(n * 4), *T = malloc(n * 4), *ti = malloc(n * 4);
  for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) { float s0 = 0, s1 = 0, s2 = 0;
    for (int j = 0; j < k; j++) { const float *p = L + ((long)(y * k + j) * W + x * k) * 3; for (int i = 0; i < k; i++, p += 3) { s0 += p[0]; s1 += p[1]; s2 += p[2]; } }
    float *q = S + ((long)y * w + x) * 3; q[0] = s0 / 16; q[1] = s1 / 16; q[2] = s2 / 16; float pk = fmaxf(q[0], fmaxf(q[1], q[2])), m = fmaxf(pk - thresh, 0) / (pk + 1e-6f); float *z = hot + ((long)y * w + x) * 3;
    z[0] = q[0] * m; z[1] = q[1] * m; z[2] = q[2] * m; }
  int r = (int)lroundf(3 * px); if (r < 1) r = 1; memcpy(ti, hot, n * 4); box2(ti, T, w, h, r); box2(ti, T, w, h, r);
  box2(hot, T, w, h, r * 5); box2(hot, T, w, h, r * 5); box2(hot, T, w, h, r * 4); box2(S, T, w, h, r * 14); box2(S, T, w, h, r * 12);
  for (long i = 0; i < n; i++) S[i] = amount * (ti[i] * 0.55f + hot[i] * 0.65f + S[i] * 0.045f);
  float *row = malloc(w * 3 * sizeof(float));
  for (int y = 0; y < H; y++) { float v = (y + 0.5f) / k - 0.5f; int j = (int)floorf(v); float f = v - j; int j0 = j < 0 ? 0 : j >= h ? h - 1 : j, j1 = j + 1 < 0 ? 0 : j + 1 >= h ? h - 1 : j + 1;
    const float *a = S + (long)j0 * w * 3, *b = S + (long)j1 * w * 3; for (int x = 0; x < w * 3; x++) row[x] = a[x] + (b[x] - a[x]) * f; float *l = L + (long)y * W * 3;
    for (int x = 0; x < W; x++, l += 3) { float u = (x + 0.5f) / k - 0.5f; int i = (int)floorf(u); float g = u - i; int i0 = i < 0 ? 0 : i >= w ? w - 1 : i, i1 = i + 1 < 0 ? 0 : i + 1 >= w ? w - 1 : i + 1;
      for (int c = 0; c < 3; c++) l[c] += row[3*i0+c] + (row[3*i1+c] - row[3*i0+c]) * g; } }
  free(S); free(hot); free(T); free(ti); free(row);
}
void develop(const float *restrict L, uint8_t *restrict o, int W, int H, const float *vig, float ex, const float *g, int gy, int gx, float grain) {
  float *t = malloc(W * 3 * sizeof(float));
  for (int y = 0; y < H; y++) { const float *l = L + (long)y * W * 3; const float *v = vig + (long)y * W; const float *gr = g + (long)((y - gy + 2 * H) % H) * W; uint8_t *q = o + (long)y * W * 3;
    for (int x = 0; x < W; x++) { float m = v[x] * ex; for (int c = 0; c < 3; c++) t[3*x+c] = l[3*x+c] * m; }
    for (int x = 0; x < W * 3; x++) { float a = t[x] > 0 ? t[x] : 0; float b = (a * (2.51f * a + 0.03f)) / (a * (2.43f * a + 0.59f) + 0.14f); b = b < 0 ? 0 : b > 1 ? 1 : b; t[x] = powf(b, 1 / 2.2f); }
    for (int x = 0; x < W; x++) { float *u = t + 3 * x; float n = gr[(x - gx + 2 * W) % W] * grain * (0.35f + 0.65f * (1 - (u[0] + u[1] + u[2]) / 3));
      for (int c = 0; c < 3; c++) { float z = u[c] + n; z = z < 0 ? 0 : z > 1 ? 1 : z; q[3*x+c] = (uint8_t)(z * 255 + 0.5f); } } }
  free(t);
}
void muladd(float *restrict L, const float *restrict T, const float *restrict C, long n) { for (long i = 0; i < n; i++) { L[3*i] = L[3*i] * T[i] + C[3*i]; L[3*i+1] = L[3*i+1] * T[i] + C[3*i+1]; L[3*i+2] = L[3*i+2] * T[i] + C[3*i+2]; } }

/* the same two, from a picture q times smaller (soft things only): bilinear on the way up */
static void upmap(int w, int q, int sw, int *i0, int *i1, float *f) {
  for (int x = 0; x < w; x++) { float u = (x + 0.5f) / q - 0.5f; int i = (int)floorf(u); f[x] = u - i; i0[x] = i < 0 ? 0 : i >= sw ? sw - 1 : i; i1[x] = i + 1 < 0 ? 0 : i + 1 >= sw ? sw - 1 : i + 1; } }
void shade_up(float *restrict L, long Ls, const uint8_t *restrict a, long as, int sw, int sh, int q, int w, int h, float s, float *Tc, long Ts) {
  int *i0 = malloc(w * sizeof(int)), *i1 = malloc(w * sizeof(int)); float *fx = malloc(w * sizeof(float)), *r = malloc(sw * sizeof(float)); upmap(w, q, sw, i0, i1, fx); s /= 255.0f;
  for (int y = 0; y < h; y++) { float v = (y + 0.5f) / q - 0.5f; int j = (int)floorf(v); float fv = v - j; int j0 = j < 0 ? 0 : j >= sh ? sh - 1 : j, j1 = j + 1 >= sh ? sh - 1 : j + 1;
    const uint8_t *p0 = a + j0 * as + 3, *p1 = a + j1 * as + 3; int any = 0;
    for (int i = 0; i < sw; i++) { any |= p0[4*i] | p1[4*i]; r[i] = p0[4*i] * (1 - fv) + p1[4*i] * fv; }
    if (!any) continue;
    float *l = L + y * Ls, *t = Tc ? Tc + y * Ts : 0;
    for (int x = 0; x < w; x++, l += 3) { float m = 1.0f - s * (r[i0[x]] * (1 - fx[x]) + r[i1[x]] * fx[x]); l[0] *= m; l[1] *= m; l[2] *= m; if (t) t[x] *= m; } }
  free(i0); free(i1); free(fx); free(r); }
void addl_up(float *restrict L, long Ls, const uint8_t *restrict a, long as, int sw, int sh, int q, int w, int h, const float *lut, float g0, float g1, float g2, int mono) {
  int *i0 = malloc(w * sizeof(int)), *i1 = malloc(w * sizeof(int)); float *fx = malloc(w * sizeof(float)), *r = malloc(sw * 3 * sizeof(float)); upmap(w, q, sw, i0, i1, fx); int nc = mono ? 1 : 3;
  for (int y = 0; y < h; y++) { float v = (y + 0.5f) / q - 0.5f; int j = (int)floorf(v); float fv = v - j; int j0 = j < 0 ? 0 : j >= sh ? sh - 1 : j, j1 = j + 1 >= sh ? sh - 1 : j + 1;
    const uint8_t *p0 = a + j0 * as, *p1 = a + j1 * as; int any = 0;
    for (int i = 0; i < sw; i++) for (int c = 0; c < nc; c++) { any |= p0[4*i+c] | p1[4*i+c]; r[3*i+c] = p0[4*i+c] * (1 - fv) + p1[4*i+c] * fv; }
    if (!any) continue;
    float *l = L + y * Ls;
    for (int x = 0; x < w; x++, l += 3) { const float *A = r + 3 * i0[x], *B = r + 3 * i1[x]; float f = fx[x], e = 1 - f;
      #define DEC(c) ({ float z = A[c] * e + B[c] * f; int k = (int)z; float d = z - k; lut[k] * (1 - d) + lut[k < 255 ? k + 1 : 255] * d; })
      if (mono) { float z = DEC(0); l[0] += z * g0; l[1] += z * g1; l[2] += z * g2; }
      else { l[0] += DEC(0) * g0; l[1] += DEC(1) * g1; l[2] += DEC(2) * g2; } } }
  free(i0); free(i1); free(fx); free(r); }
