from unittest import TestCase, main

from brutils import (
    get_class_trib,
    is_valid_class_trib,
    is_valid_cst_ibs_cbs,
)
from brutils._internals import _load_data


class TestClassTrib(TestCase):
    def test_every_code_belongs_to_a_cst(self):
        codes = _load_data("class_trib")

        self.assertEqual(len(codes), 161)

        for code in codes:
            info = get_class_trib(code)
            self.assertIs(is_valid_cst_ibs_cbs(info["cst"]), True)
            self.assertIs(is_valid_class_trib(code, info["cst"]), True)


if __name__ == "__main__":
    main()
