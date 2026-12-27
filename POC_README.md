# PA2 proof of concept
Run from the repository root with Python 3.11+.

```powershell
py -m pip install -r requirements.txt
py -m pytest -q
```
Terminal 1: `py -m demo.app` (local compliant API).
Terminal 2: `py -m src.cli --output compliant_report.json`.
Stop terminal 1 with Ctrl+C, then run `py -m demo.app --buggy`.
Terminal 2: `py -m src.cli --output buggy_report.json`.
Exit code 1 in buggy mode is expected because contract violations were detected.

Scope: one inline POST /users operation, required integer age, minimum and maximum, deterministic cases, HTTP execution, status and simple response schema checks, CLI and JSON reports. No general endpoint discovery, $ref resolution, nested generation, HTML, or full OpenAPI validation yet. The demo is local and contains no real user data. The evidence folder contains actual runs in the assistant's environment, not student machine runs. Two deliberately seeded defects are illustrative, not the final 20-defect benchmark.

Dependencies: PyYAML (MIT), HTTPX (BSD-3-Clause), jsonschema (MIT), pytest (MIT). Demo uses Python standard library.
