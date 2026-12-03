# Arma las dos versiones de práctica a partir de public/index.html (la app 2027) y content/diciembre_2026.json:
#   A · public/diciembre-2026-y-2027.html  → diciembre 2026 (semanas 49–53) y, sin cortes, la serie 2027 desde la semana 2
#   B · public/practica-diciembre-2026.html → solo diciembre 2026 (semanas 49–53), para practicar
# La semana 53 de 2026 (27 dic – 2 ene) ocupa las mismas fechas que la semana 1 de 2027 y trae su viernes y sábado,
# así que en A reemplaza a la semana 1 (no puede haber dos semanas con el mismo inicio).
# Las marcas de diciembre se guardan como 2026/w49…, así que los datos pasan de B a A sin pérdida.
# Uso: python3 tools/diciembre_2026.py && python3 tools/build_practica.py
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
html = (ROOT / 'public' / 'index.html').read_text(encoding='utf-8')
pat = re.compile(r'/\*DATA\*/(.*?)/\*/DATA\*/', re.S)
base = json.loads(pat.search(html).group(1))
dic = json.loads((ROOT / 'content' / 'diciembre_2026.json').read_text(encoding='utf-8'))['semanas']

def armar(nombre, data, titulo_pag):
    out = pat.sub(lambda m: '/*DATA*/' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + '/*/DATA*/', html, count=1)
    out = re.sub(r'<title>.*?</title>', f'<title>{titulo_pag}</title>', out, count=1)
    (ROOT / 'public' / nombre).write_text(out, encoding='utf-8')
    print(f'{nombre}: {len(data["semanas"])} semanas')

comun = {k: v for k, v in base.items() if k not in ('anio', 'semanas')}
armar('practica-diciembre-2026.html',
      {'anio': 2026, 'titulo': 'Práctica · diciembre 2026', 'arranca': 'La práctica arranca', 'hasta': '2027-01-02', 'semanas': dic, **comun},
      'Edificando una Cultura · Práctica diciembre 2026')
armar('diciembre-2026-y-2027.html',
      {'anio': 2027, 'titulo': 'Diciembre 2026 y la serie 2027', 'semanas': dic + [w for w in base['semanas'] if w['inicio'] != dic[-1]['inicio']], **comun},
      'Edificando una Cultura · Diciembre 2026 y 2027')
