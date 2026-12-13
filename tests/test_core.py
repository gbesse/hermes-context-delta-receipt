import unittest
from hermes_context_delta_receipt import run
fixture = {'saved': [{'section': 'facts', 'revision': 4}, {'section': 'decisions', 'revision': 1}], 'restored': [{'section': 'facts', 'revision': 3}]}
class DomainTests(unittest.TestCase):
    def test_domain_result(self):
        self.assertEqual(run(fixture), {'missing': ['decisions'], 'new': [], 'regressions': [{'section': 'facts', 'saved': 4, 'restored': 3}]})
    
    def test_duplicate_sections_fail_instead_of_overwrite(self):
        row={"section":"x","revision":1}
        with self.assertRaises(ValueError):
            run({"saved":[row,row],"restored":[]})
