#!/usr/bin/env python3
"""Genera index.html y docs/provenance.md a partir de data/, assets/ y src/.
Uso: python3 scripts/build.py   (solo necesita Python 3.8 o superior)
"""
import base64, json
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
# clave que usa la web -> archivo de data/
ARCHIVOS = {
    'src': 'sources', 'res': 'materials', 'tra': 'traders', 'mk': 'locations', 'ships': 'ships',
    'old': 'legacy_ship_names', 'fam': 'weapon_families', 'wep': 'weapons', 'arm': 'armor',
    'comp': 'engines', 'eq': 'equipment', 'rec': 'crafting', 'gui': 'guides', 'crew': 'crew',
    'skp': 'skills', 'crr': 'crew_by_ship', 'xp': 'experience', 'mis': 'missions',
    'tips': 'tips', 'up': 'updates', 'ct': 'conflicts', 'pe': 'pending',
    'foot': 'foot_zones', 'drops': 'loot'}
NIVEL = {'O': 'Oficial', 'C': 'Comunidad', 'A': 'Antigua', 'X': 'Aproximado', 'P': 'Pendiente'}
FUENTES = [('Barlow', 400, 'barlow-latin-400-normal'), ('Barlow', 600, 'barlow-latin-600-normal'),
           ('Saira Condensed', 600, 'saira-condensed-latin-600-normal')]


def leer(nombre):
    return json.loads((RAIZ / 'data' / f'{nombre}.json').read_text('utf-8'))


def b64(ruta):
    return base64.b64encode(ruta.read_bytes()).decode()


def comprobar(d):
    """Detiene la generación si un dato cita una fuente, material o punto que no existe."""
    fallos = []

    def rec(o, donde):
        if isinstance(o, list):
            if len(o) == 3 and isinstance(o[0], str) and isinstance(o[1], str) and o[1] in NIVEL and isinstance(o[2], str) and o[2] not in d['src']:
                fallos.append(f'{donde}: fuente desconocida «{o[2]}» en «{o[0][:60]}»')
            elif len(o) == 3 and o[1:2] == ['O'] and isinstance(o[2], str) and d['src'].get(o[2], 'xxP')[2] != 'O':
                fallos.append(f'{donde}: «{o[0][:60]}» se marca como oficial pero su fuente no lo es')
            for x in o:
                rec(x, donde)
        elif isinstance(o, dict):
            for x in o.values():
                rec(x, donde)
    for k in ARCHIVOS:
        rec(d[k], ARCHIVOS[k])
    puntos, barcos = {m['id'] for m in d['mk']}, {s['id'] for s in d['ships']}
    for r in d['rec']:
        fallos += [f'crafting: material desconocido «{m}»' for m, _ in r['m'] if m[0] != '@' and m not in d['res']]
    for t in d['tra']:
        fallos += [f'traders: material desconocido «{p[0]}»' for p in t['pr'] if p[0] not in d['res']]
        if t['mk'] and t['mk'] not in puntos:
            fallos.append(f"traders: punto desconocido «{t['mk']}»")
    for m in d['mk']:
        fallos += [f"locations {m['id']}: barco desconocido «{s}»" for s in m['ships'] if s not in barcos]
    if fallos:
        raise SystemExit('Datos incorrectos:\n- ' + '\n- '.join(fallos))


def procedencia(d):
    src = lambda k: f"[{d['src'][k][0]}]({d['src'][k][3]}) ({d['src'][k][1]})"
    dato = lambda x: f'- **{NIVEL[x[1]]}.** {x[0]} {src(x[2])}'
    o = ['# Procedencia de los datos', '',
         'Archivo generado por `scripts/build.py`. No lo edites a mano: cambia los archivos de `data/`.', '']
    o += ['## Materiales', '']
    for r in d['res'].values():
        o += [f"### {r['es']} ({r['en']})", ''] + [dato(x) for x in r['how'] + r['notes']] + ['']
    o += ['## Comerciantes', '', f"Precios en corchos: {src('wT')}.", '']
    for t in d['tra']:
        o += [f"### {t['es']}", ''] + ([dato(x) for x in t['n']] or ['- Solo ubicación. ' + src('map')]) + ['']
    o += ['## Barcos', '', 'Cada estadística indica de qué fuente sale.', '',
          '| Barco | Velocidad | Resistencia | Desplazamiento | Masa | Potencia | Energía |', '|---|---|---|---|---|---|---|']
    cel = lambda v: 'pendiente' if v[0] is None else f"{v[0]:g} ({NIVEL[v[1]]}, [{d['src'][v[2]][1]}]({d['src'][v[2]][3]}))".replace('e+06', '000000')
    for s in d['ships']:
        o.append(f"| {s['en']} | " + ' | '.join(cel(s['st'][k]) for k in ('vel', 'hp', 'desp', 'masa', 'pot', 'ene')) + ' |')
    o += ['', '### Notas de barcos', '']
    for s in d['ships']:
        o += [dato([f"{s['en']}: {n[1]}", n[2], n[3]]) for n in s['n']]
    et = {'dmg': 'impacto', 'spl': 'explosión', 'rad': 'radio', 'rate': 'cadencia', 'rel': 'recarga', 'amo': 'cargador', 'rng': 'alcance',
          'eps': 'energía por disparo', 'con': 'consumo', 'dur': 'durabilidad', 'mass': 'masa', 'rot': 'giro', 'disp': 'dispersión'}
    o += ['', '## Armas', '']
    for w in d['wep']:
        o += [f"### {w['n']}", '']
        por = {}
        for k, v in w['st'].items():
            por.setdefault((v[1], v[2]), []).append(f'{et[k]} {v[0]}')
        o += [f"- **{NIVEL[f]}.** {', '.join(x)}. {src(s)}" for (f, s), x in por.items()]
        o += [dato(x) for x in w['how'] + w['note']] + ['']
    o += ['## Energía y módulos', '']
    for c in d['comp'] + d['eq'] + d['arm']:
        f = [f"- **{NIVEL[d['src'][x[2]][2]]}.** {c['es']}: {x[0].lower()}, {x[1]}. {src(x[2])}" for x in c.get('x', [])]
        if c.get('e') is not None:
            f.insert(0, f"- **Oficial.** {c['es']}: energía {c['e']:+g}. {src(c['src'])}")
        o += f + [dato([f"{c['es']}: {x[0]}", x[1], x[2]]) for x in c['notes']]
    o += ['', '## Recetas', ''] + [f"- **{NIVEL[r['f']]}.** {r['n']}. {src(r['s'])}" for r in d['rec']]
    o += ['', '## Mapa', '', f"Posiciones: {src('map')}. Recompensas de las zonas a pie: {src('gF')}.", '']
    (RAIZ / 'docs' / 'provenance.md').write_text('\n'.join(o), 'utf-8')


def main():
    d = {k: leer(v) for k, v in ARCHIVOS.items()}
    d.update(leer('general'))
    comprobar(d)
    img = {'atlas': RAIZ / 'assets/images/items.webp', 'map': RAIZ / 'assets/images/map.webp'}
    img.update({'s_' + p.stem: p for p in sorted((RAIZ / 'assets/images/ships').glob('*.webp'))})
    txt = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    letras = ''.join(f"@font-face{{font-family:'{n}';font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,"
                     f"{b64(RAIZ / 'assets/fonts' / (f + '.woff2'))}) format('woff2')}}\n" for n, w, f in FUENTES)
    datos = '{\n' + ',\n'.join(f'"{k}":{txt(v)}' for k, v in d.items()) + '\n}'
    html = (RAIZ / 'src/app.html').read_text('utf-8').replace('/*FONTS*/', letras).replace('__DATA__', datos)
    html = html.replace('__IMG__', txt({k: 'data:image/webp;base64,' + b64(p) for k, p in img.items()}))
    (RAIZ / 'index.html').write_text(html, 'utf-8')
    procedencia(d)
    print(f'index.html generado: {len(html) / 1e6:.1f} MB, {len(d["mk"])} puntos, {len(d["ships"])} barcos.')


if __name__ == '__main__':
    main()
