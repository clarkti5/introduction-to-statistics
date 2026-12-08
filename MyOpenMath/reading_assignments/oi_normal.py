# Shaded standard-normal pictures for Detailed Solutions (showasciisvg), precomputed so the
# MyOpenMath code is just one string. shades: list of (a, b) in Z units (None = tail to the edge).
import math
def _pdf(z): return math.exp(-z*z/2)/math.sqrt(2*math.pi)
def curve(var, shades, ticks, alt, w=420, h=170):
    L, Rr = -3.5, 3.5
    s = "initPicture(-3.7,3.7,-0.12,0.52);"
    for a, b in shades:
        a = L if a is None else max(a, L); b = Rr if b is None else min(b, Rr)
        pts = [(a, 0)] + [(a + (b-a)*i/40, _pdf(a + (b-a)*i/40)) for i in range(41)] + [(b, 0)]
        s += 'stroke="none";fill="lightblue";path([' + ",".join(f"[{x:.3f},{y:.4f}]" for x, y in pts) + "]);"
    s += 'stroke="black";fill="none";strokewidth="1.5";path([' + ",".join(f"[{x/10:.1f},{_pdf(x/10):.4f}]" for x in range(-35, 36)) + "]);"
    s += 'strokewidth="1";line([-3.6,0],[3.6,0]);'
    for z, lab in ticks:
        s += f'line([{z:.3f},0],[{z:.3f},-0.015]);text([{z:.3f},-0.015],"{lab}","below");'
    return f"${var} = showasciisvg('{s}',{w},{h},\"{alt}\")\n"
