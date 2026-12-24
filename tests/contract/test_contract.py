"""
Run the cases of the Brazilian Utils contract, shared by all the languages.

Each file of the data folder has the cases of a domain, copied from
https://github.com/brazilian-utils/docs/tree/main/contract, with the names of
the functions and of the parameters in this library.
"""

import json
from datetime import date
from pathlib import Path
from unittest import TestCase, main

import brutils

DATA_DIR = Path(__file__).parent / "data"


def _from_json(value):
    """Convert an argument of the JSON files: {"$date": "2024-01-02"} is a date."""
    if isinstance(value, dict):
        if set(value) == {"$date"}:
            return date.fromisoformat(value["$date"])

        return {key: _from_json(item) for key, item in value.items()}

    return value


def _to_json(value):
    """Convert a result to what it looks like in the JSON files."""
    if isinstance(value, date):
        return value.isoformat()

    if isinstance(value, dict):
        return {key: _to_json(item) for key, item in value.items()}

    if isinstance(value, list):
        return [_to_json(item) for item in value]

    return value


class TestContract(TestCase):
    def test_cases(self):
        for path in sorted(DATA_DIR.glob("*.json")):
            functions = json.loads(path.read_text(encoding="utf-8"))

            for name, cases in functions.items():
                for case in cases:
                    args = [_from_json(arg) for arg in case["args"]]
                    kwargs = _from_json(case.get("kwargs", {}))

                    for _ in range(case.get("repeat", 1)):
                        with self.subTest(name, args=args, kwargs=kwargs):
                            self._check(
                                case, getattr(brutils, name)(*args, **kwargs)
                            )

    def _check(self, case, result):
        """
        Compare a result with what the case expects: the value it "returns",
        the regular expression it "matches" or the function it "satisfies".
        """
        if "matches" in case:
            self.assertRegex(result, case["matches"])
        elif "satisfies" in case:
            self.assertIs(getattr(brutils, case["satisfies"])(result), True)
        else:
            self.assertEqual(_to_json(result), case["returns"])


if __name__ == "__main__":
    main()
