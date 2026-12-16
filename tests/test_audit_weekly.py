"""A failed weekly run keeps the reason and tells Jay (audit 12-15, A9-16). No network, no Claude."""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import audit_weekly as w  # noqa: E402


class Failed(unittest.TestCase):
    def test_the_reason_on_stdout_is_kept(self):
        # As the real command writes it: the words come after a long run of counters and ids.
        out = json.dumps({"type": "result", "is_error": True, "usage": {"tokens": "0" * 900}, "session_id": "x" * 40,
                          "result": "usage limit reached"})
        done = mock.Mock(returncode=1, stdout=out, stderr="")
        with mock.patch.object(w.subprocess, "run", return_value=done), mock.patch.dict(w.os.environ, {}, clear=True):
            with self.assertRaises(RuntimeError) as err:
                w.ask_claude("p", lambda *a, **k: None)
        self.assertIn("usage limit reached", str(err.exception))

    def run_main(self, argv):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(w, "LOGDIR", Path(d)), \
             mock.patch.object(w, "run", side_effect=RuntimeError("claude exited 1: boom")), \
             mock.patch.object(w, "alert") as alert, mock.patch.object(w.sys, "argv", ["audit_weekly.py"] + argv):
            self.assertEqual(w.main(), 1)
            return alert

    def test_a_failed_run_alerts(self):
        alert = self.run_main([])
        self.assertIn("boom", alert.call_args[0][0])

    def test_a_dry_run_does_not(self):
        self.assertFalse(self.run_main(["--dry-run"]).called)

    def test_a_failed_push_alerts_too(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.object(w, "LOGDIR", Path(d)), \
             mock.patch.object(w, "run", return_value="x audit: 1 new gripes PUSH FAILED"), \
             mock.patch.object(w, "alert") as alert, mock.patch.object(w.sys, "argv", ["audit_weekly.py"]):
            w.main()
        self.assertTrue(alert.called)

    def test_the_alert_never_raises(self):
        with mock.patch.object(w, "TELL_JAY", Path(__file__)), mock.patch.object(w.subprocess, "run", side_effect=OSError("x")):
            w.alert("s", lambda *a, **k: None)


if __name__ == "__main__":
    unittest.main()
