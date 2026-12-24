from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from unittest import TestCase, main
from unittest.mock import MagicMock, patch

from scripts import build_data


class TestBuildData(TestCase):
    def _run(self, names, modules):
        """Run the command with fake scripts."""
        output, errors = StringIO(), StringIO()

        with (
            patch.object(build_data, "list_scripts", return_value=[*modules]),
            patch.object(
                build_data,
                "import_module",
                side_effect=lambda name: modules[name.split(".")[1]],
            ),
            patch.object(build_data, "write_data") as write_data,
            redirect_stdout(output),
            redirect_stderr(errors),
        ):
            status = build_data.main(names)

        written = [call.args for call in write_data.call_args_list]

        return status, written, output.getvalue(), errors.getvalue()

    def test_every_script_has_a_build_function(self):
        scripts = build_data.list_scripts()

        self.assertTrue(scripts)
        self.assertNotIn("build_data", scripts)

        for name in scripts:
            module = build_data.import_module(f"scripts.{name}")
            self.assertTrue(callable(module.build), name)

    def test_failure_does_not_stop_the_others(self):
        good, bad = MagicMock(), MagicMock()
        good.build.return_value = {"good": ["1", "2"]}
        bad.build.side_effect = ValueError("changed")

        status, written, output, errors = self._run(
            [], {"bad": bad, "good": good}
        )

        self.assertEqual(status, 1)
        self.assertEqual(written, [("good", ["1", "2"])])
        self.assertIn("good.json: 2 entries", output)
        self.assertIn("bad: ValueError('changed')", errors)

    def test_only_some_scripts(self):
        first, second = MagicMock(), MagicMock()
        first.build.return_value = {"first": ["1"]}

        status, written, _, _ = self._run(
            ["first"], {"first": first, "second": second}
        )

        self.assertEqual((status, written), (0, [("first", ["1"])]))
        second.build.assert_not_called()

    def test_unknown_script(self):
        status, written, _, errors = self._run(["xyz"], {"first": MagicMock()})

        self.assertEqual((status, written), (1, []))
        self.assertIn("Unknown: xyz. Known: first.", errors)


if __name__ == "__main__":
    main()
