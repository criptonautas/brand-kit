"""Diagram template: flat boxes, hard Ink offset shadow, square corners, one focus box.
Colours come in from kit.py (BRAND, NEUTRAL, UI); tints are the accent at 15 % over Paper."""
import math

SW, SH = 2.5, 6          # stroke, hard-shadow offset


def mix(fg, bg, a):
    return '#' + ''.join(f'{round(int(fg[i:i + 2], 16) * a + int(bg[i:i + 2], 16) * (1 - a)):02X}' for i in (1, 3, 5))


def ejemplo(paper, ink, violeta, caja):
    tinte = mix(violeta, paper, 0.15)

    def box(x, y, w, h, fill=caja):
        return (f'<rect x="{x + SH}" y="{y + SH}" width="{w}" height="{h}" fill="{ink}"/>'
                f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{ink}" stroke-width="{SW}"/>')

    def label(cx, cy, s, fill=ink, size=20, weight=800):
        sp = ' letter-spacing="0.8"' if weight == 800 else ''
        return (f'<text x="{cx}" y="{cy}" text-anchor="middle" dominant-baseline="central" font-family="Inter Tight" '
                f'font-weight="{weight}" font-size="{size}"{sp} fill="{fill}">{s}</text>')

    def arrow(d):
        return f'<path d="{d}" fill="none" stroke="{ink}" stroke-width="{SW}" marker-end="url(#p)"/>'

    b = [box(120, 30, 360, 52, tinte), label(300, 56, '“¿Por qué cayó el volumen?”', size=18, weight=400)]
    cx, cy, r = 300, 350, 180
    b.append(arrow(f'M300,{82 + SH} V{cy - r - 30}'))
    b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{caja}" stroke="{ink}" stroke-width="{SW}"/>')

    def on(a):
        return round(cx + r * math.cos(math.radians(a)), 1), round(cy + r * math.sin(math.radians(a)), 1)
    for a1, a2 in ((-58, -14), (14, 58), (122, 166), (194, 238)):   # arcs stop short of the boxes
        (x1, y1), (x2, y2) = on(a1), on(a2)
        b.append(arrow(f'M{x1},{y1} A{r},{r} 0 0 1 {x2},{y2}'))
    for (bx, by), s in (((cx, cy - r), 'PREGUNTA'), ((cx + r, cy), 'DATOS'),
                        ((cx, cy + r), 'RESPUESTA'), ((cx - r, cy), 'CRITERIO')):
        b += [box(bx - 85, by - 28, 170, 56), label(bx, by, s)]
    b += [label(cx, cy - 12, 'QUIEN', size=16), label(cx, cy + 12, 'PREGUNTA', size=16)]
    steps = [('RESPUESTAS MÁS RÁPIDAS', tinte, ink), ('MÁS PREGUNTAS', caja, ink),
             ('MEJORES RESPUESTAS', caja, ink), ('MEJOR CRITERIO', violeta, paper)]   # one focus box only
    for i, (s, f, tc) in enumerate(steps):
        y = 60 + i * 130
        b += [box(700, y, 440, 70, f), label(920, y + 35, s, tc)]
        if i < len(steps) - 1:
            b.append(arrow(f'M920,{y + 70 + SH} V{y + 128}'))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 600" width="1200" height="600">'
            f'<defs><marker id="p" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="14" markerHeight="14" '
            f'markerUnits="userSpaceOnUse" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="{ink}"/></marker></defs>'
            f'<rect width="1200" height="600" fill="{paper}"/>' + ''.join(b) + '</svg>\n')
