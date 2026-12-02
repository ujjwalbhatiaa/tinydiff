import unittest

from tinydiff import diff


class DiffTests(unittest.TestCase):
    def test_identical(self):
        self.assertEqual(list(diff(["a", "b"], ["a", "b"])), [(" ", "a"), (" ", "b")])

    def test_insert(self):
        self.assertEqual(list(diff(["a", "c"], ["a", "b", "c"])),
                         [(" ", "a"), ("+", "b"), (" ", "c")])

    def test_delete(self):
        self.assertEqual(list(diff(["a", "b", "c"], ["a", "c"])),
                         [(" ", "a"), ("-", "b"), (" ", "c")])

    def test_replace(self):
        out = list(diff(["a", "x", "c"], ["a", "y", "c"]))
        self.assertEqual(out, [(" ", "a"), ("-", "x"), ("+", "y"), (" ", "c")])

    def test_empty_inputs(self):
        self.assertEqual(list(diff([], [])), [])
        self.assertEqual(list(diff([], ["a"])), [("+", "a")])
        self.assertEqual(list(diff(["a"], [])), [("-", "a")])

    def test_roundtrip(self):
        a = list("kitten sitting")
        b = list("sitting kitten")
        out = list(diff(a, b))
        self.assertEqual([l for t, l in out if t != "+"], a)
        self.assertEqual([l for t, l in out if t != "-"], b)


if __name__ == "__main__":
    unittest.main()
