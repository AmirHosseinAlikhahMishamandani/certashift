from check_pr_ticket import validate
import unittest

class TicketTest(unittest.TestCase):
    def lookup(self, number):
        return {2: {"state": "open"}, 21: {"state": "open"},
                3: {"state": "closed"}, 1: {"state": "open", "pull_request": {}}}.get(number, {})
    def test_valid(self):
        self.assertEqual(validate("Summary\nCloses #2\nRefs #21\n", self.lookup), [2, 21])
    def test_invalid(self):
        for body in ("No work item", "Closes #1", "Refs #3", "Refs #999", "Closes #2\nRefs #3"):
            with self.subTest(body=body), self.assertRaises(ValueError):
                validate(body, self.lookup)
    def test_repeated(self):
        self.assertEqual(validate("CLOSES #2\nRefs #2", self.lookup), [2])

if __name__ == "__main__":
    unittest.main()
