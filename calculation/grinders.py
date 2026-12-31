# -*- coding: utf-8 -*-
"""The 91 verses at the end of the chapter on mathematics (G32.424 to G32.514): for every planet and every measure, from revolutions to fourths, the grinder x and the quotient y with  a·x − 1 = b·y,
where a is the number of revolutions, signs, degrees, ... that the planet completes in a cycle and b the number of civil days of the cycle, both divided by their greatest common divisor.
    python grinders.py        reads commentary.tsv in the folder above, writes grinders.tsv beside this program
Claude Opus 5.6 at effort max, 31 December 2026. CC0 1.0"""
import csv, math, re; from pathlib import Path
H = Path(__file__).resolve().parent; SRC = next(p for p in (H.parent / 'commentary.tsv', H / 'commentary.tsv') if p.exists())
DAYS = 1577917500; MONTHS = 51840000; LUNAR = 1603000080
UNIT = [('revolutions', 1), ('signs', 12), ('degrees', 360), ('minutes', 21600), ('seconds', 1296000), ('thirds', 77760000), ('fourths', 4665600000)]
BODY = [('the Sun', 4320000), ('the Moon', 57753336), ('the Moon’s apogee', 488219), ('the node', 232226), ('Mars', 2296824), ('Mercury’s fast apogee', 17937020), ('Jupiter', 364224), ('Venus’s fast apogee', 7022388), ('Saturn', 146564), ('the Moon’s anomaly', 57753336 - 488219), ('intercalary months in civil days', 1593336)]
CASE = [(b, u, n * k, DAYS) for b, n in BODY for u, k in UNIT] + [('intercalary months in solar months', 'months', 1593336, MONTHS), ('omitted lunar days in lunar days', 'days', 25082580, LUNAR), ('Sine of the greatest declination, 1,397, and Radius', 'minutes', 1397, 3438)]
rows = {r[0]: r for r in csv.reader(open(SRC, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}; out = []; left = []; seen = []
for n in range(426, 515):
    if n in (479, 503): continue      # verses about the divisors
    e = rows['G32.%d' % n][-1]; N = [int(x.replace(',', '')) for x in re.findall(r'\d{1,3}(?:,\d{3})+|\d+', e)]; pairs = [(N[k], N[k + 1]) for k in range(0, len(N) - 1, 2)] if len(N) in (2, 4) else []
    for x, y in pairs:
        hit = [(b, u, a // g, d // g) for b, u, a, d in CASE for g in [math.gcd(a, d)] if (a // g) * x - 1 == (d // g) * y]
        if hit: b, u, a, d = hit[0]; seen.append((b, u)); out.append(['G32.%d' % n, b, u, x, y, a, d, 'the smallest number that works' if x == pow(a, -1, d) else 'works; the smallest is {:,}'.format(pow(a, -1, d))])
        else: left.append((n, x, y, e))
(H / 'grinders.tsv').write_text('\n'.join('\t'.join(str(c) for c in r) for r in [['verse', 'for', 'measure', 'grinder', 'quotient', 'revolutions and so on in a cycle, reduced', 'days in a cycle, reduced', 'check']] + out) + '\n', encoding='utf-8', newline='\n')
print(len(out), 'pairs right;', 'not the smallest:', [r[0] for r in out if r[-1].startswith('works')]); print('without a match:', [(n, x, y) for n, x, y, _ in left]); print('missing:', [(b, u) for b, u, _, _ in CASE if (b, u) not in seen])
