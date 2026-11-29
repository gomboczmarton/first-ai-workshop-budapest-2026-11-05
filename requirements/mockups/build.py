#!/usr/bin/env python3
"""Generate the wireframe SVG mockups for requirements/car-sharing.md.

python3 requirements/mockups/build.py   → requirements/mockups/*.svg
Layout only, not the final design. Cars, plates and prices are made up.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
INK, MUTED, LINE, FILL, PAPER, BG = '#1b1c1f', '#6b6e75', '#d6d6d2', '#ecece9', '#ffffff', '#f3f3f1'
FONT = 'font-family="-apple-system, Segoe UI, Roboto, Helvetica, Arial, sans-serif"'


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def t(x, y, s, size=15, color=INK, weight=400, anchor='start'):
    return f'<text x="{x}" y="{y}" {FONT} font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{esc(s)}</text>'


def box(x, y, w, h, fill=PAPER, stroke=LINE, rx=10, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"{d}/>'


def button(x, y, w, label, primary=True):
    return (box(x, y, w, 44, INK if primary else PAPER, INK if primary else LINE)
            + t(x + w / 2, y + 28, label, 15, PAPER if primary else INK, 600, 'middle'))


def row(x, y, w, left, sub, right, bold=False):
    out = box(x, y, w, 56 if sub else 44)
    out += t(x + 12, y + (24 if sub else 28), left, 15, INK, 600 if bold else 400)
    if sub:
        out += t(x + 12, y + 44, sub, 12, MUTED)
    out += t(x + w - 12, y + (24 if sub else 28), right, 15, INK, 600 if bold else 400, 'end')
    return out


def phone(name, title, tag, body):
    w, h = 360, 720
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)} mockup">',
           f'<rect width="{w}" height="{h}" fill="{BG}"/>', box(8, 8, w - 16, h - 16, PAPER, LINE, 28),
           t(28, 50, title, 18, INK, 700),
           box(w - 28 - 7 * len(tag) - 16, 32, 7 * len(tag) + 16, 26, PAPER, LINE, 13),
           t(w - 28 - (7 * len(tag) + 16) / 2, 50, tag, 12, MUTED, 600, 'middle'), body, '</svg>']
    open(os.path.join(HERE, name), 'w', encoding='utf-8').write(''.join(svg))


def wide(name, title, tag, body, h):
    w = 900
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)} mockup">',
           f'<rect width="{w}" height="{h}" fill="{BG}"/>', box(8, 8, w - 16, h - 16, PAPER, LINE, 14),
           t(28, 46, title, 18, INK, 700), t(w - 28, 46, tag, 12, MUTED, 600, 'end'), body, '</svg>']
    open(os.path.join(HERE, name), 'w', encoding='utf-8').write(''.join(svg))


X, W = 28, 304

phone('01-sign-in.svg', 'Sign in', 'R1',
      t(X, 250, 'Car sharing', 30, INK, 700) + box(X, 280, W, 44) + t(X + 12, 308, 'Email address', 15, MUTED)
      + box(X, 336, W, 44) + t(X + 12, 364, 'Password', 15, MUTED)
      + button(X, 396, W, 'Sign in') + button(X, 452, W, 'Create an account', False))

grid = ''.join(f'<line x1="{X}" y1="{80 + i * 20}" x2="{X + W}" y2="{80 + i * 20}" stroke="{LINE}"/>' for i in range(10)) + \
       ''.join(f'<line x1="{X + i * 20}" y1="76" x2="{X + i * 20}" y2="256" stroke="{LINE}"/>' for i in range(16))
pins = ''.join(f'<circle cx="{cx}" cy="{cy}" r="12" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>' + t(cx, cy + 4, k, 10, INK, 700, 'middle')
               for cx, cy, k in ((95, 130, 'E'), (230, 110, 'F'), (255, 200, 'E')))
phone('02-available-cars.svg', 'Available cars', 'R2 · first feature',
      box(X, 76, W, 180, FILL, LINE, 12) + grid + box(X + 26, 96, W - 64, 140, 'none', MUTED, 26, '6 5') + pins
      + f'<circle cx="175" cy="170" r="7" fill="{INK}"/>'
      + row(X, 270, W, 'Nova EV', 'ABC-101 · battery 82 %', '120 m') + row(X, 334, W, 'City Petrol', 'BUD-202 · fuel 64 %', '340 m')
      + row(X, 398, W, 'Nova EV', 'LAN-404 · battery 47 %', '510 m') + t(X, 480, 'Dashed line: service area. Dot: you.', 12, MUTED)
      + t(X, 500, 'Cars below 15 % are not listed.', 12, MUTED))

phone('03-car-details.svg', 'Nova EV · ABC-101', 'R3 · R4 · R5',
      row(X, 80, W, 'Battery', 'about 160 km', '82 %') + row(X, 144, W, 'Distance', None, '120 m')
      + button(X, 200, W, 'Reserve for free') + t(X, 270, 'Reserved: 14:32 left ·', 13, MUTED) + t(X + 150, 270, 'Cancel', 13, INK, 600)
      + button(X, 560, W, 'Report damage', False) + button(X, 614, W, 'Unlock') + t(X, 684, 'Unlock works only within 50 m of the car.', 12, MUTED))

phone('04-report-damage.svg', 'Report damage', 'R4',
      box(X, 80, W, 44) + t(X + 12, 108, 'Where? Front left, rear bumper…', 15, MUTED)
      + box(X, 136, W, 140) + t(X + 12, 164, 'Short note', 15, MUTED) + button(X, 292, W, 'Send report')
      + t(X, 362, 'Sent before unlocking, so it isn\'t blamed on you.', 12, MUTED))

phone('05-trip.svg', 'Trip · ABC-101', 'R5 – R8',
      t(X, 120, '00:18:40', 40, INK, 700) + row(X, 150, W, 'Driving', '15 min × 90 Ft', '1 350 Ft') + row(X, 214, W, 'Parked', '4 min × 30 Ft', '120 Ft')
      + row(X, 278, W, 'So far', None, '1 470 Ft', True) + button(X, 500, W, 'Park', False) + button(X, 554, W, 'End trip')
      + box(X, 612, W, 56, PAPER, MUTED, 10, '5 4') + t(X + 12, 636, 'Outside the service area: drive back', 13, INK)
      + t(X + 12, 656, 'inside to end the trip.', 13, INK))

phone('06-receipt.svg', 'Receipt', 'R8 · R9',
      row(X, 80, W, 'Driving 15 min', None, '1 350 Ft') + row(X, 132, W, 'Parked 4 min', None, '120 Ft')
      + row(X, 184, W, 'Plus plan −10 %', None, '−147 Ft') + row(X, 236, W, 'Total', None, '1 323 Ft', True)
      + t(X, 316, 'Past trips', 13, MUTED) + row(X, 328, W, '12 Nov · ABC-101', '19 min', '1 323 Ft') + row(X, 392, W, '9 Nov · BUD-202', '32 min', '2 610 Ft'))

cols = (28, 330, 560, 720)
head = ''.join(t(x + 12, 90, h, 12, MUTED, 600) for x, h in zip(cols, ('CAR', 'STATUS', 'FUEL / BATTERY', '')))
rows = ''
for i, (car, status, level, action) in enumerate((('ABC-101 · Nova EV', 'In a trip', '82 %', ''), ('BUD-202 · City Petrol', 'Available', '64 %', 'Take out of service'),
                                                  ('DNB-303 · Nova EV', 'In maintenance', '9 %', 'Put back'), ('LAN-404 · Nova EV', 'Reserved', '47 %', ''))):
    y = 104 + i * 44
    rows += f'<line x1="28" y1="{y}" x2="872" y2="{y}" stroke="{LINE}"/>'
    rows += t(40, y + 28, car) + t(342, y + 28, status) + t(572, y + 28, level) + t(732, y + 28, action, 15, INK, 600)
wide('07-fleet.svg', 'Fleet', 'R10 · R11', head + rows, 300)

wide('08-damage-reports.svg', 'Damage reports, newest first', 'R12',
     box(28, 70, 844, 56) + t(40, 94, 'ABC-101 · rear bumper') + t(40, 114, '14 Nov 09:12 · "Scratch, about 5 cm"', 12, MUTED) + t(860, 94, 'new', 15, INK, 600, 'end')
     + box(28, 138, 844, 56) + t(40, 162, 'BUD-202 · front left') + t(40, 182, '11 Nov 17:40 · "Small dent"', 12, MUTED) + t(860, 162, 'seen', 15, MUTED, 600, 'end'), 220)

print('wrote', sorted(f for f in os.listdir(HERE) if f.endswith('.svg')))
