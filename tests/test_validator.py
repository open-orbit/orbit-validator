"""Exercise accepted and rejected inputs through the installed reference validator."""

import hashlib
import json
import subprocess
import sys
import unittest
from pathlib import Path

from orbit_validator import validate
from orbit_validator.conformance import SCHEMA_BYTES

HERE = Path(__file__).resolve().parent


class ConformanceTests(unittest.TestCase):
    def test_canonical_fixture_expectations(self):
        expectations = json.loads((HERE / "expectations.json").read_text())
        self.assertEqual(set(expectations), {file.name for file in (HERE / "fixtures").glob("*.json")})
        for name, expected in expectations.items():
            with self.subTest(fixture=name):
                _, diagnostics = validate((HERE / "fixtures" / name).read_bytes())
                self.assertEqual(sorted(issue["code"] for issue in diagnostics), sorted(expected))

    def test_schema_has_the_declared_canonical_digest(self):
        manifest = json.loads((HERE.parent / "validator.json").read_text())
        self.assertEqual(hashlib.sha256(SCHEMA_BYTES).hexdigest(), manifest["supportedProfiles"][0]["sha256"])

    def test_duplicate_members_return_a_structured_error(self):
        _, diagnostics = validate(br'{"version": "0.1.0", "versi\u006fn": "0.1.0"}')
        self.assertEqual([issue["code"] for issue in diagnostics], ["json.invalid"])

    def test_cli_inspects_stdin(self):
        run = subprocess.run(
            [sys.executable, "-m", "orbit_validator.cli", "inspect", "-"],
            input=(HERE / "fixtures/staging-area.json").read_bytes(),
            capture_output=True, check=True,
        )
        exchange = json.loads(run.stdout)["exchange"]
        self.assertEqual(exchange["links"][0]["activity"]["nativeId"], "20")
        self.assertEqual(exchange["links"][0]["position"]["eastNorthMetres"], [499996, 4500003])
        self.assertEqual(exchange["precedence"][0]["predecessor"]["nativeId"], "10")
        self.assertEqual(exchange["precedence"][0]["elapsedLagMinutes"], 60)

    def test_cli_rejects_cycles(self):
        run = subprocess.run(
            [sys.executable, "-m", "orbit_validator.cli", "validate", str(HERE / "fixtures/cyclic-precedence.json")],
            capture_output=True, check=False,
        )
        self.assertEqual(run.returncode, 1)
        self.assertEqual(json.loads(run.stdout)["errors"][0]["code"], "dependency.cycle")
