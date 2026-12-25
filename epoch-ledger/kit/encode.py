"""ffmpeg arguments for raw RGB frames, with the color matrix named. The one place a renderer should take them from.

ffmpeg converts RGB with BT.601 unless a matrix is named, even when the file is tagged BT.709. The colors then drift with
every generation (Episode 006's first masters: a mean of 2 levels, saturated reds 12). Name the matrix both ways:

    cmd = ['ffmpeg', '-v', 'error', '-y', *raw(2560, 1440), '-c:v', 'libx264', '-crf', '12', '-preset', 'medium', *to709(), out]
    cmd = ['ffmpeg', '-v', 'error', '-i', src, *from709(), '-']

scripts/check_color.py compares an encoded frame with the frame that was drawn.
"""
_FL = '+accurate_rnd+full_chroma_int+full_chroma_inp'


def raw(w, h, fps=30):
    return ['-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (w, h), '-r', str(fps), '-i', '-']


def to709(size=None):
    """RGB to 4:2:0 BT.709, video range, tagged; size=(w, h) scales on the way."""
    s = '%d:%d:' % size if size else ''
    return ['-vf', 'scale=%sin_range=pc:out_color_matrix=bt709:out_range=tv:flags=%s,format=yuv420p' % (s, ('lanczos' if size else 'bicubic') + _FL),
            '-pix_fmt', 'yuv420p', '-color_range', 'tv', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709']


def from709():
    return ['-vf', 'scale=in_color_matrix=bt709:in_range=tv:out_range=pc:flags=bicubic' + _FL + ',format=rgb24', '-f', 'rawvideo', '-pix_fmt', 'rgb24']
