import csv
import tempfile
import unittest
from pathlib import Path
from organizar import run, classify, load, FIELDS, safe_cell

class OrganizerTests(unittest.TestCase):
    def test_demo_reconciles_and_preserves_source(self):
        source = Path(__file__).with_name('exemplo-ficticio.csv')
        before = source.read_bytes()
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp) / 'resultado'
            report = run([source], out)
            self.assertEqual(report['saidas'], {'prontos': 2, 'revisar': 4, 'duplicados': 2})
            self.assertTrue(report['reconciliado'])
            with (out / 'duplicados.csv').open(encoding='utf-8-sig', newline='') as f:
                self.assertEqual(len(list(csv.DictReader(f))), 2)
            with self.assertRaises(FileExistsError):
                run([source], out)
        self.assertEqual(source.read_bytes(), before)

    def test_same_email_different_offer_is_not_duplicate(self):
        rows = [dict(zip(FIELDS, ['Pessoa', 'a@example.com', offer, 'interesse']))
                for offer in ['zouk', 'rota']]
        self.assertEqual(len(classify(rows)['prontos']), 2)

    def test_empty_and_invalid_schema(self):
        with tempfile.TemporaryDirectory() as temp:
            p = Path(temp) / 'dados.csv'
            p.write_text(','.join(FIELDS) + '\n', encoding='utf-8')
            self.assertEqual(load([p])[0], [])
            p.write_text('nome,email\n', encoding='utf-8')
            with self.assertRaises(ValueError):
                load([p])

    def test_spreadsheet_formula_escaped(self):
        self.assertEqual(safe_cell('=1+1'), "'=1+1")
        self.assertEqual(safe_cell('Pessoa'), 'Pessoa')

    def test_limit_5000_and_three_files(self):
        with tempfile.TemporaryDirectory() as temp:
            paths = []
            for part, count in enumerate([2000, 2000, 1000]):
                p = Path(temp) / f'parte-{part}.csv'
                with p.open('w', encoding='utf-8', newline='') as f:
                    writer = csv.writer(f)
                    writer.writerow(FIELDS)
                    for n in range(count):
                        writer.writerow(['Pessoa fictícia', f'p{part}-{n}@example.com', 'zouk', 'interesse'])
                paths.append(p)
            report = run(paths, Path(temp) / 'saida')
            self.assertEqual(report['saidas']['prontos'], 5000)
            with paths[-1].open('a', encoding='utf-8', newline='') as f:
                csv.writer(f).writerow(['Extra', 'extra@example.com', 'zouk', 'interesse'])
            with self.assertRaises(ValueError):
                load(paths)

if __name__ == '__main__':
    unittest.main()

