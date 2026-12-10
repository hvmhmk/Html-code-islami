import zlib, struct, math

BG_A = (0x13, 0x63, 0x47)
BG_B = (0xC9, 0xA8, 0x4C)

def lerp(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))

def rounded_alpha(x, y, size, radius):
    r = radius
    cx = min(max(x, r), size - r)
    cy = min(max(y, r), size - r)
    d = math.hypot(x - cx, y - cy)
    return max(0.0, min(1.0, r - d + 0.5))

def crescent_alpha(x, y, size, scale):
    cx, cy = size * 0.5, size * 0.5
    R = size * 0.30 * scale
    ox = size * 0.115 * scale
    oy = -size * 0.055 * scale
    r2 = size * 0.255 * scale
    d1 = math.hypot(x - cx, y - cy)
    d2 = math.hypot(x - (cx + ox), y - (cy + oy))
    a = max(0.0, min(1.0, R - d1 + 0.5))
    b = max(0.0, min(1.0, r2 - d2 + 0.5))
    return max(0.0, a - b)

def star_alpha(x, y, size, scale):
    cx, cy = size * 0.735, size * 0.315
    R = size * 0.085 * scale
    r = R * 0.42
    ang = math.atan2(y - cy, x - cx)
    dist = math.hypot(x - cx, y - cy)
    k = 5
    seg = (ang + math.pi / 2) % (2 * math.pi / k)
    t = abs(seg - math.pi / k) / (math.pi / k)
    limit = r + (R - r) * (1 - t)
    return max(0.0, min(1.0, limit - dist + 0.5))

def make(path, size, scale=1.0, radius_ratio=0.235, background=True):
    ss = 3
    rows = bytearray()
    for y in range(size):
        rows.append(0)
        for x in range(size):
            ar = ag = ab = aa = 0.0
            for sy in range(ss):
                for sx in range(ss):
                    px = x + (sx + 0.5) / ss
                    py = y + (sy + 0.5) / ss
                    base_a = rounded_alpha(px, py, size, size * radius_ratio) if background else 1.0
                    r, g, b, a = 0, 0, 0, 0.0
                    if base_a > 0:
                        t = (px / size) * 0.5 + (py / size) * 0.5
                        r, g, b = lerp(BG_A, BG_B, t)
                        a = base_a
                    ca = crescent_alpha(px, py, size, scale)
                    sa = star_alpha(px, py, size, scale)
                    fa = max(ca, sa)
                    if fa > 0:
                        r = int(round(r * (1 - fa) + 255 * fa))
                        g = int(round(g * (1 - fa) + 255 * fa))
                        b = int(round(b * (1 - fa) + 255 * fa))
                        a = max(a, fa * base_a)
                    ar += r; ag += g; ab += b; aa += a
            n = ss * ss
            rows += bytes((int(ar / n), int(ag / n), int(ab / n), int(aa / n * 255)))
    def chunk(tag, data):
        return struct.pack('>I', len(data)) + tag + data + struct.pack('>I', zlib.crc32(tag + data) & 0xffffffff)
    png = (b'\x89PNG\r\n\x1a\n'
           + chunk(b'IHDR', struct.pack('>IIBBBBB', size, size, 8, 6, 0, 0, 0))
           + chunk(b'IDAT', zlib.compress(bytes(rows), 9))
           + chunk(b'IEND', b''))
    with open(path, 'wb') as fh:
        fh.write(png)
    print(path, size, len(png), 'bytes')

make('icon-192.png', 192)
make('icon-512.png', 512)
make('icon-maskable-512.png', 512, scale=0.74, radius_ratio=0.5)
make('apple-touch-icon.png', 180, radius_ratio=0.5)
make('favicon.png', 64)
