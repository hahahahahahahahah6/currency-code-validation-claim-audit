import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from currency_code_validation_claim_audit.audit import audit, claims, evidence, prose
from currency_code_validation_claim_audit.phrases import YES, NO, GENERIC


class AuditTests(unittest.TestCase):
    def test_vocab_and_negation(self):
        self.assertEqual((len(YES), len(NO), len(GENERIC)), (50, 24, 24))
        for text in YES:
            self.assertEqual(claims(text), (True, False), text)
        for text in NO:
            self.assertEqual(claims(text), (False, True), text)
        self.assertEqual(claims("doesn't validate currency-code"), (False, True))
        self.assertEqual(claims('documented-currency-code-validation-claim-false'), (True, False))
        self.assertEqual(claims('documented-no-currency-code-validation-claim-false'), (False, True))

    def test_library_routes(self):
        routes = [
            'from validators import currency\ncurrency("USD")',
            'from validators import currency as c\nc("usd", ignore_case=True)',
            'import validators\nvalidators.currency("usd")',
            'import validators as v\nv.currency("XXX")',
            'from pycountry import currencies\ncurrencies.lookup("usd")',
            'from pycountry import currencies as c\nc.lookup("XXX")',
            'import pycountry\npycountry.currencies.lookup("USD")',
            'import pycountry as pc\npc.currencies.lookup("XAU")',
            'from pycountry import currencies\ncurrencies.get(alpha_3="usd")',
            'from pycountry import currencies as c\nc.get(alpha_3="840")',
            'import pycountry\npycountry.currencies.get(alpha_3="XXX")',
            'import pycountry as pc\npc.currencies.get(alpha_3="USD")',
            'from iso4217 import Currency\nCurrency("XXX")',
            'from iso4217 import Currency as C\nC("usd")',
            'import iso4217\niso4217.Currency("USD")',
            'import iso4217 as i4\ni4.Currency("840")',
        ]
        for source in routes:
            with self.subTest(source=source):
                self.assertTrue(evidence(source))

    def test_generic_routes(self):
        for name in GENERIC:
            for source in ('obj = object()\nobj.' + name + '(value)', 'from custom import ' + name + ' as check\ncheck(value)'):
                with self.subTest(source=source):
                    self.assertTrue(evidence(source))

    def test_not_evidence(self):
        examples = ['import validators', 'currency("USD")', 'Currency("USD")', 'lookup("USD")', 'get(alpha_3="USD")',
                    'thing.currency("USD")', 'thing.Currency("USD")', 'thing.lookup("USD")', 'thing.get(alpha_3="USD")',
                    'from babel.numbers import get_currency_name\nget_currency_name("ZZZ")',
                    'from moneyed import Currency\nCurrency("ZZZ")', 'import validators\nvalidators.country_code("US")',
                    'import validators\nvalidators.calling_code("1")', 'import stdnum\nstdnum.validate("USD")',
                    'import idutils\nidutils.is_doi("x")', 'import re\nre.fullmatch("[A-Z]{3}", "USD")',
                    'len(value) == 3', 'value.isupper()', 'value in {"USD", "EUR"}',
                    'from pycountry import currencies\ncurrencies.lookup("840")',
                    'from pycountry import currencies\ncurrencies.get("USD")',
                    'from pycountry.currencies import lookup\nlookup("USD")',
                    'import pycountry.currencies\npycountry.currencies.lookup("USD")',
                    'import validators.currency\nvalidators.currency("USD")',
                    'import iso4217.Currency\niso4217.Currency("USD")',
                    'import iso4217\niso4217.Currency._validate("USD")',
                    'validate_currency_code(value)', '"validate currency code"', 'def broken(:']
        for source in examples:
            with self.subTest(source=source):
                self.assertFalse(evidence(source))

    def test_shadowing(self):
        examples = ['from validators import currency\ncurrency = other\ncurrency("USD")',
                    'import validators as v\nwith ctx() as v:\n v.currency("USD")',
                    'import pycountry as pc\npc: object = other\npc.currencies.lookup("USD")',
                    'import iso4217\nasync def f():\n async with ctx() as iso4217:\n  iso4217.Currency("USD")',
                    'def validate_currency_code(x): pass\nobj.validate_currency_code("USD")',
                    'from custom import validate_currency_code\ndef validate_currency_code(x): pass\nvalidate_currency_code("USD")']
        for source in examples:
            with self.subTest(source=source):
                self.assertFalse(evidence(source))
        self.assertTrue(evidence('obj = factory()\nobj.validate_currency_code(value)'))

    def test_findings(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            readme = root / 'README.md'
            readme.write_text('validate currency code')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'HIGH')
            (root / 'tests').mkdir()
            (root / 'tests/test_x.py').write_text('import validators\nvalidators.currency("USD")')
            self.assertEqual(audit(root)['findings'][0]['severity'], 'MEDIUM')
            (root / 'app.py').write_text('import validators\nvalidators.currency("USD")')
            self.assertEqual(audit(root)['findings'], [])
            readme.write_text('no currency code validation')
            self.assertEqual(audit(root)['findings'][0]['id'], 'documented-no-currency-code-validation-claim-false')
            (root / 'app.py').unlink()
            self.assertEqual(audit(root)['findings'], [])

    def test_fences_and_exclusions(self):
        self.assertFalse(claims(prose('```\nvalidate currency code\n```'))[0])
        self.assertTrue(claims(prose('`validate currency code`'))[0])
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / 'README.md').write_text('validate currency code')
            (root / 'docs').mkdir()
            (root / 'docs/a.py').write_text('import validators\nvalidators.currency("USD")')
            (root / 'examples').mkdir()
            (root / 'examples/a.py').write_text('import validators\nvalidators.currency("USD")')
            (root / 'fixtures').mkdir()
            (root / 'fixtures/a.py').write_text('import validators\nvalidators.currency("USD")')
            self.assertFalse(audit(root)['production_evidence'])
            (root / 'app.py').write_text('import validators\nvalidators.currency("USD")')
            self.assertFalse(audit(root, ['app.py'])['production_evidence'])

    def test_cli(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / 'README.md').write_text('validate currency code')
            (root / 'test_example.py').write_text('import validators\nvalidators.currency("USD")')
            cmd = [sys.executable, '-m', 'currency_code_validation_claim_audit']
            result = subprocess.run(cmd + ['audit', d, '--json'], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0)
            self.assertEqual(json.loads(result.stdout)['findings'][0]['severity'], 'MEDIUM')
            self.assertEqual(subprocess.run(cmd + ['audit', d, '--fail-on', 'medium'], capture_output=True).returncode, 2)
            self.assertEqual(subprocess.run(cmd + ['audit', d + '/absent'], capture_output=True).returncode, 1)
            self.assertEqual(subprocess.run(cmd + ['--wrong'], capture_output=True).returncode, 1)
            self.assertEqual(subprocess.run(cmd + ['--version'], capture_output=True, text=True).stdout.strip(), '0.1.0')

    def test_readme_self_audit(self):
        root = Path(__file__).resolve().parents[1]
        self.assertEqual(audit(root)['findings'], [])
        text = prose((root / 'README.md').read_text()).lower()
        self.assertNotIn('the phrase', text)
        self.assertNotIn('a tool that', text)
        self.assertEqual(claims(text), (False, False))


if __name__ == '__main__':
    unittest.main()
