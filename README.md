<p align="center"><img src="https://raw.githubusercontent.com/open-orbit/orbit/main/docs/brand/orbit-logo.png" width="420" alt="Open ORBIT logo"></p>

# ORBIT Validator

Installable offline reference validator for
[Staging Exchange 0.1.0](https://github.com/open-orbit/orbit/blob/staging-exchange-v0.1.0/specification/profiles/staging-exchange/README.md).
It validates structural rules and resolves declared staging links without
fetching source documents. It does not measure field accuracy or recalculate schedules.

Download the wheel from the [GitHub release](https://github.com/open-orbit/orbit-validator/releases/tag/v0.1.0).
Use Python 3.10 or later:

```sh
python -m pip install open_orbit_validator-0.1.0-py3-none-any.whl
orbit-validator validate staging-area.json
orbit-validator inspect staging-area.json
```

Both commands emit JSON. Exit status 0 means validation passed. Status 1 means
an input or validation error. Inspection also emits resolved source revisions,
native activity IDs, coordinates and predecessor relationships. Use `-` for
standard input.

See [validator.json](validator.json) for declared compatibility and schema
provenance. The canonical [ORBIT repository](https://github.com/open-orbit/orbit)
owns the normative rules. Run the local tests with:

```sh
python -m pip install .
python -m unittest discover -s tests -v
```
