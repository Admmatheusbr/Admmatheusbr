"""Demonstração MDu: validação local, sem rede e sem envio de mensagens."""
import argparse
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

FIELDS = ['nome', 'email', 'oferta', 'status']
OFFERS = {'zouk', 'rota'}
STATES = {'interesse', 'contatado', 'confirmado', 'desistiu'}

def load(paths):
    if not 1 <= len(paths) <= 3:
        raise ValueError('Forneça de um a três arquivos.')
    rows, sources = [], []
    for path in paths:
        data = path.read_bytes()
        sources.append({'arquivo': path.name, 'sha256': hashlib.sha256(data).hexdigest()})
        with path.open(encoding='utf-8-sig', newline='') as stream:
            reader = csv.DictReader(stream)
            if reader.fieldnames != FIELDS:
                raise ValueError(f'{path.name}: cabeçalho deve ser {FIELDS}')
            for number, row in enumerate(reader, 2):
                if None in row or any(v is None for v in row.values()):
                    raise ValueError(f'{path.name}:{number}: quantidade de colunas incorreta')
                rows.append({**{k: v.strip() for k, v in row.items()},
                             'origem': path.name, 'linha': number})
                if len(rows) > 5000:
                    raise ValueError('Limite de 5000 registros excedido.')
    return rows, sources

def classify(rows):
    keys = [(r['email'].casefold(), r['oferta'].casefold()) for r in rows]
    counts = Counter(keys)
    result = {'prontos': [], 'revisar': [], 'duplicados': []}
    for row, key in zip(rows, keys):
        item = dict(row)
        item['email'], item['oferta'] = key
        item['status'] = row['status'].casefold()
        reasons = []
        if not item['nome']:
            reasons.append('nome ausente')
        if not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]+', item['email']):
            reasons.append('formato de email inválido')
        if item['oferta'] not in OFFERS:
            reasons.append('oferta fora das opções')
        if item['status'] not in STATES:
            reasons.append('status fora das opções')
        duplicate = bool(key[0]) and counts[key] > 1
        if duplicate:
            reasons.append('mesmo email e oferta; revisar sem apagar')
        item['motivo'] = '; '.join(reasons)
        bucket = 'duplicados' if duplicate else 'revisar' if reasons else 'prontos'
        result[bucket].append(item)
    assert sum(map(len, result.values())) == len(rows)
    return result

def safe_cell(value):
    text = str(value)
    return "'" + text if text.lstrip().startswith(('=', '+', '-', '@')) else text

def run(paths, output):
    rows, sources = load(paths)
    result = classify(rows)
    # Recusa reutilizar diretório para não substituir resultados anteriores.
    output.mkdir(parents=True, exist_ok=False)
    for kind, items in result.items():
        with (output / f'{kind}.csv').open('w', encoding='utf-8-sig', newline='') as stream:
            writer = csv.DictWriter(stream, fieldnames=FIELDS + ['origem', 'linha', 'motivo'])
            writer.writeheader()
            writer.writerows({k: safe_cell(v) for k, v in row.items()} for row in items)
    report = {'entrada': len(rows), 'saidas': {k: len(v) for k, v in result.items()},
              'reconciliado': sum(map(len, result.values())) == len(rows), 'fontes': sources,
              'limites': ['Email validado apenas por formato, sem verificar existência.',
                         'Confirmado é um rótulo informado, não prova de pagamento.',
                         'Duplicatas preservadas para decisão humana.',
                         'Nenhuma mensagem enviada e nenhum dado transmitido.']}
    (output / 'relatorio.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    return report

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('arquivos', type=Path, nargs='+')
    parser.add_argument('--saida', type=Path, required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(run(args.arquivos, args.saida), ensure_ascii=False, indent=2))
    except (ValueError, OSError, UnicodeError) as exc:
        parser.exit(1, f'Não concluído: {exc}\n')

