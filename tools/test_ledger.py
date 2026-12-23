"""Checks for tools/ledger.py: the readings, the privacy guard and the state of a fresh kit.

Nothing here depends on the ids of anybody's tests. The readings use a small
fixture; the template and the real data/tests.json are read too when they exist.
"""

import contextlib
import io
import json
import os
import shutil
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import ledger  # noqa: E402

TEMPLATE = os.path.join(ROOT, "templates", "tests.template.json")
REAL_TESTS = os.path.join(ROOT, "data", "tests.json")
REAL_LEDGER = os.path.join(ROOT, "data", "ledger.csv")
HEADER = "date,test,arm,shown,acted,note\n"

FIXTURE = {"tests": [
    {"order": 1, "name": "Strangers", "lines": [
        {"id": "alpha", "action": "pays a deposit", "n_planned": 300, "go": 12, "stop": 0}]},
    {"order": 2, "name": "Delivery", "lines": [
        {"id": "beta", "action": "accepts it", "n_planned": 5, "go": 4, "stop": None},
        {"id": 7, "action": "not written yet", "n_planned": None, "go": None, "stop": None}]},
]}


class Case(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.dir)
        self.tests = self.write("tests.json", json.dumps(FIXTURE))
        self.ledger = self.write("ledger.csv", HEADER)

    def write(self, name, text):
        path = os.path.join(self.dir, name)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
        return path

    def read(self, path):
        with open(path, encoding="utf-8") as fh:
            return fh.read()

    def run_tool(self, *args, tests=None):
        """Returns (exit code or message, printed text, error text)."""
        out, err, code = io.StringIO(), io.StringIO(), 0
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                ledger.main(["--ledger", self.ledger, "--tests", tests or self.tests] + list(args))
            except SystemExit as exc:
                code = exc.code
        return code, out.getvalue(), err.getvalue()


class Privacy(Case):
    def test_refuses_phone_and_at(self):
        for note in ("call +20 100 123 4567", "01001234567", "(555) 010-9999", "name@example.com", "@someone"):
            with self.subTest(note=note):
                self.assertIsNotNone(ledger.note_problem(note))

    def test_allows_counts(self):
        self.assertIsNone(ledger.note_problem("batch 2 of 300, week 5"))
        self.assertIsNone(ledger.note_problem("partner newsletter route"))

    def test_add_refuses_and_writes_nothing(self):
        for arm, note in (("main", "ring 0100 123 4567"), ("main", "a@b.com"), ("@someone", "fine"),
                          ("main", "two\nlines")):
            with self.subTest(arm=arm, note=note):
                code, _, _ = self.run_tool("add", "2027-01-04", "alpha", arm, "10", "1", note)
                self.assertIn("refused", str(code))
        self.assertEqual(self.read(self.ledger), HEADER)


class Readings(Case):
    def test_go_stop_neither_progress(self):
        _, index = ledger.load_tests(self.tests)
        line = index["alpha"]
        for shown, acted, want in ((300, 12, "GO"), (300, 0, "STOP"), (300, 6, "NEITHER"),
                                   (120, 2, "IN PROGRESS"), (150, 12, "GO")):
            with self.subTest(shown=shown, acted=acted):
                self.assertEqual(ledger.reading_for(line, shown, acted)[0], want)

    def test_no_stop_line_never_reads_stop(self):
        _, index = ledger.load_tests(self.tests)
        self.assertEqual(ledger.reading_for(index["beta"], 5, 0)[0], "NEITHER")

    def test_add_then_print_and_json(self):
        self.assertEqual(self.run_tool("add", "2027-01-04", "alpha", "main", "100", "2", "first")[0], 0)
        self.assertEqual(self.run_tool("add", "2027-01-05", "alpha", "main", "200", "10", "second")[0], 0)
        code, out, _ = self.run_tool()
        self.assertEqual(code, 0)
        self.assertIn("12 of 300", out)
        self.assertIn("GO:", out)
        self.assertIn("not written yet", out)
        first = json.loads(self.run_tool("--json")[1])["lines"][0]
        self.assertEqual((first["arms"][0]["shown"], first["arms"][0]["reading"]), (300, "GO"))

    def test_add_to_a_file_with_no_last_newline(self):
        self.ledger = self.write("ledger.csv", HEADER + "2027-01-04,alpha,main,5,1,one")
        self.assertEqual(self.run_tool("add", "2027-01-05", "alpha", "main", "5", "1", "two")[0], 0)
        self.assertIn("2 rows", self.run_tool("--check")[1])

    def test_line_must_be_written_before_a_count(self):
        code, _, _ = self.run_tool("add", "2027-01-04", "7", "main", "5", "1", "early")
        self.assertIn("no written line", str(code))

    def test_check_flags_bad_rows(self):
        self.ledger = self.write("ledger.csv", HEADER +
                                 "2027-01-04,alpha,main,25,3,fine\n"
                                 "2027-13-04,alpha,main,25,3,bad date\n"
                                 "2027-01-04,alpha,main,5,9,acted over shown\n"
                                 "2027-01-04,nosuch,main,5,1,unknown test\n"
                                 "2027-01-04,alpha,main,5,1,ring 0100 123 4567\n")
        _, _, good, errors = ledger.collect(self.ledger, self.tests)
        self.assertEqual((len(good), len(errors)), (1, 4))
        self.assertEqual(self.run_tool("--check")[0], 1)

    def test_same_id_twice_is_an_error(self):
        path = self.write("twice.json", json.dumps({"tests": [
            {"name": "a", "lines": [{"id": "1"}]}, {"name": "b", "lines": [{"id": 1}]}]}))
        self.assertIn("twice", str(self.run_tool(tests=path)[0]))


class FreshKit(Case):
    def test_no_tests_file_yet(self):
        missing = os.path.join(self.dir, "none.json")
        for args in ([], ["--check"], ["--json"]):
            with self.subTest(args=args):
                self.assertEqual(self.run_tool(*args, tests=missing)[0], 0)
        self.ledger = self.write("ledger.csv", HEADER + "2027-01-04,alpha,main,5,1,early\n")
        self.assertEqual(self.run_tool("--check", tests=missing)[0], 1)

    @unittest.skipUnless(os.path.exists(REAL_LEDGER), "data/ledger.csv is not made yet")
    def test_shipped_ledger_is_clean(self):
        _, _, _, errors = ledger.collect(REAL_LEDGER, REAL_TESTS)
        self.assertEqual(errors, [])


class TestsFiles(Case):
    def check_file(self, source):
        path = os.path.join(self.dir, "copy.json")
        shutil.copy(source, path)
        _, index = ledger.load_tests(path)
        self.assertTrue(index, "no lines in %s" % source)
        self.assertEqual(self.run_tool(tests=path)[0], 0)
        for lid, line in index.items():
            if ledger.line_written(line):
                with self.subTest(line=lid):
                    self.assertEqual(ledger.reading_for(line, line["n_planned"], line["go"])[0], "GO")
                    if line.get("stop") is not None:
                        self.assertLess(line["stop"], line["go"])

    @unittest.skipUnless(os.path.exists(TEMPLATE), "templates/tests.template.json is not there")
    def test_template(self):
        self.check_file(TEMPLATE)

    @unittest.skipUnless(os.path.exists(REAL_TESTS), "data/tests.json is not written yet")
    def test_real_tests(self):
        self.check_file(REAL_TESTS)


if __name__ == "__main__":
    unittest.main()
