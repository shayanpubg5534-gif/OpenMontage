/* Minimal stand-in for libEGL.so.1 so that skia-python can be imported for CPU rasterization
   on a machine with no EGL library. The three functions are never called on the raster path. */
void *eglGetCurrentDisplay(void) { return 0; }
void *eglGetProcAddress(const char *name) { (void)name; return 0; }
const char *eglQueryString(void *dpy, int name) { (void)dpy; (void)name; return ""; }
