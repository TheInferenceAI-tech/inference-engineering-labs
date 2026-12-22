import json
from pathlib import Path
import unittest
import check
import reference

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((ROOT / 'curriculum.json').read_text())

class PublicContracts(unittest.TestCase):
    pass

def make_case(lesson, case):
    def test(self):
        failures = check.evaluate(getattr(reference, lesson['function']), [case])
        self.assertEqual(failures, [], '\n'.join(failures))
    return test

for lesson in MANIFEST['lessons']:
    for item in json.loads((ROOT / lesson['cases']).read_text()):
        setattr(PublicContracts, 'test_' + lesson['id'] + '_' + item['name'], make_case(lesson, item))

class CheckerIntegrity(unittest.TestCase):
    def test_wrong_implementation_is_rejected(self):
        first = MANIFEST['lessons'][0]
        cases = json.loads((ROOT / first['cases']).read_text())
        self.assertTrue(check.evaluate(lambda *args: None, [cases[0]]))

    def test_starter_is_a_visible_todo(self):
        for lesson in MANIFEST['lessons']:
            starter = check.load(ROOT / lesson['exercise'])
            first = json.loads((ROOT / lesson['cases']).read_text())[0]
            failures = check.evaluate(getattr(starter, lesson['function']), [first])
            self.assertTrue(failures)
            self.assertIn('TODO', failures[0])

    def test_unexpected_error_is_a_failure(self):
        def broken(*args):
            raise RuntimeError('synthetic implementation failure')
        self.assertTrue(check.evaluate(broken,[{'name':'unexpected','args':[],'expected':0}]))

    def test_error_contract_is_required(self):
        self.assertTrue(check.evaluate(lambda *args:0,[{'name':'must_reject','args':[],'raises':'ValueError'}]))

    def test_recursive_comparison_rejects_bad_shapes(self):
        self.assertFalse(check.same({'x':[1]}, {'x':[1,2]}))
        self.assertFalse(check.same(True, 1))
        self.assertFalse(check.same(float('nan'), 0))
        self.assertFalse(check.same({'extra':1}, {}))

class SystemsProperties(unittest.TestCase):
    def test_quantization_error_bound(self):
        values = [-3.1,-.01,0,.4,1.8,2.7]
        result = reference.symmetric_int8(values)
        self.assertTrue(all(-127 <= value <= 127 for value in result['quantized']))
        self.assertTrue(all(abs(a-b) <= result['scale']/2 + 1e-12 for a,b in zip(values,result['dequantized'])))

    def test_batch_coverage_and_budgets(self):
        lengths = [2,3,1,6,2,1]
        result = reference.pack_batches(lengths,7,3)
        self.assertEqual([i for group in result for i in group],list(range(len(lengths))))
        for group in result:
            self.assertLessEqual(len(group),3)
            self.assertLessEqual(sum(lengths[i] for i in group),7)

    def test_cache_accounting(self):
        for capacity in range(5):
            events = list('abacabadaba')
            result = reference.cache_hit_rate(events,capacity)
            self.assertEqual(result['hits']+result['misses'],len(events))

    def test_nonfinite_quantization_rejected(self):
        with self.assertRaises(ValueError):
            reference.symmetric_int8([1,float('nan')])
