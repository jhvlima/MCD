"""Confere o saque fantasma do notebook ``saque_craig_interativo(6).ipynb`` (prof. Saulo Bortolon, 08/12/2026).

O notebook não é alterado: as células de modelo (2, 4, 5) são executadas a partir do arquivo e o saque 1
do catálogo (célula 40) é simulado com ``retorno=True``. Depois varia só a elevação do contato ``elev``
para mostrar o efeito da correção do professor: com ``elev`` <= 90° (hemisfério oposto à mesa) o saque
não funciona; com o contato passado o polo sul (``elev`` ~ 92° a 96°) a bola volta por cima da rede.
Saída: ``resultados_notebook6/fantasma_notebook6.json``.
"""
from pathlib import Path
from dataclasses import replace
import ast
import hashlib
import json

import numpy as np

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[3] / 'materiais_classroom' / 'saque_craig_interativo(6).ipynb'
OUT = HERE / 'resultados_notebook6'
OUT.mkdir(exist_ok=True)

nb = json.loads(SOURCE.read_text())
ns = {}
for index in (2, 4, 5):
    exec(compile(ast.parse(''.join(nb['cells'][index]['source'])), f'{SOURCE.name}:cell-{index}', 'exec'), ns)
catalogo = json.loads(''.join(nb['cells'][40]['source']).split('r"""')[1].split('""")')[0])
fantasma = catalogo[0]
assert fantasma['chave'] == 'fantasma'
s0 = ns['Saque'](**fantasma['saque'])

linhas = []
for elev in (80., 85., 90., 92., 94.7, 96., 97., 100.):
    sim = ns['simular'](replace(s0, elev=elev), **fantasma['sim_kw'])
    linhas.append({'elev_graus': elev, 'valido': bool(sim['valido']),
                   'folga_volta_cm': float(sim['folga_ret_cm']) if sim.get('ok') and sim.get('valido') else None,
                   'motivos': sim['motivos']})
    print(f"elev {elev:5.1f}°: válido={sim['valido']}  " + ('folga na volta %.1f cm' % sim['folga_ret_cm'] if sim['valido'] else sim['motivos'][0]))

sim = ns['simular'](s0, **fantasma['sim_kw'])
assert sim['valido'] and sim['folga_ret_cm'] > 0
assert not any(l['valido'] for l in linhas if l['elev_graus'] <= 90)
print(ns['resumo'](sim))
dados = {'notebook': SOURCE.name, 'notebook_sha256': hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
         'celulas_base_zero': [2, 4, 5, 40], 'saque': fantasma['saque'],
         'resultado': {'q1_cm': float(sim['q1_cm']), 'folga_rede_cm': float(sim['folga_cm']), 'q2_cm': float(sim['q2_cm']),
                       'folga_volta_cm': float(sim['folga_ret_cm']), 'backspin_rot_s': float(-sim['w_bola'][1]/(2*np.pi)),
                       'bola_m_s': float(np.linalg.norm(sim['v_bola']))},
         'varredura_elev': linhas}
(OUT / 'fantasma_notebook6.json').write_text(json.dumps(dados, ensure_ascii=False, indent=2) + '\n')
