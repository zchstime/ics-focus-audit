import contextlib
import io
from pathlib import Path
import tempfile
import unittest

from ics_focus_audit.__main__ import main


class OutputTests(unittest.TestCase):
    def test_input_is_preserved(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "input.ics"
            data = b"BEGIN:VCALENDAR\r\nEND:VCALENDAR\r\n"
            source.write_bytes(data)
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as exc:
                main([str(source), "--output", str(source)])
            self.assertEqual(exc.exception.code, 2)
            self.assertEqual(source.read_bytes(), data)

            report = Path(tmp) / "report.md"
            main([str(source), "--output", str(report)])
            self.assertIn("Calendar Focus Audit", report.read_text(encoding="utf-8"))
