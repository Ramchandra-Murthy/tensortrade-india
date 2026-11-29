# Upstream TensorTrade verification

## Selected upstream source

- Repository: https://github.com/tensortrade-org/tensortrade
- Ref type: immutable Git commit
- Commit: `d58afba23deb1fded39793203b7997c3990bb032`
- Upstream version declared by `tensortrade/version.py`: `1.0.5-dev`
- License declared in upstream `setup.py`: Apache 2.0

The verification workflow checks out this exact commit. It does not follow a moving branch or install an unpinned upstream revision.

## Python compatibility evidence at the selected commit

The selected commit contains conflicting statements:

| Source | Statement |
|---|---|
| `setup.py` | `python_requires='>=3.12'` |
| `setup.py` | Python 3.12 classifier |
| `README.md` Quick Start | Requires Python 3.12+ |
| `README.md` Installation | Says Python 3.11 or 3.12 |

For this project, Python 3.12 is the verification target because it satisfies the package metadata and the Quick Start guidance. The README's Python 3.11 statement is treated as inconsistent documentation, not evidence of supported installation.

## Dependency input and lock policy

The selected upstream commit's `requirements.txt` contains version ranges for NumPy, pandas, Gymnasium, PyYAML, stochastic, TensorFlow, IPython, Matplotlib, Plotly, ipywidgets, deprecated, ta, and pytest.

The upstream `setup.py` dependency metadata is not identical to `requirements.txt`. This verification job deliberately uses the pinned checkout's `requirements.txt` as its test-environment input, including its additional `ipywidgets` requirement. It does not claim that this file is the complete package metadata contract.

The M1 workflow compiles a Python 3.12 lock with exact resolved versions and hashes using pinned `uv==0.9.5`. The reviewed lock is committed at `artifacts/requirements-upstream-py312.lock`. CI installs from that committed lock using pip's `--require-hashes` enforcement and runs `pip check`; it does not resolve dependencies during the verification job.

Lock refreshes must be explicit and reviewed. The Python target, upstream commit, input requirements file, lock-generator version, and resulting lock changes should be reviewed together.

## Source execution boundary

The workflow exposes the pinned checkout through `PYTHONPATH` instead of installing the source package. This avoids invoking upstream setup/build scripts during dependency installation.

The upstream source is still trusted executable code: importing the package and running its tests execute Python code from the selected commit. The immutable commit pin makes the tested source revision reviewable; it does not make that code inherently safe.

## Final verification status (2026-11-29)

The post-merge verification run is [GitHub Actions run 46261043818](https://github.com/Ramchandra-Murthy/tensortrade-india/actions/runs/46261043818), on main commit `ee72ba74999d812688d6d100facdbd515571e93b`).

| Check | Result |
|---|---|
| Select immutable upstream commit | PASS |
| Inspect Python/dependency metadata | PASS; README inconsistency documented |
| Commit reviewed dependency lock | PASS |
| Clean Python 3.12 installation with hash verification | PASS |
| Import and version check (`1.0.5-dev`) | PASS |
| Upstream unit tests | PASS — 232 passed, 2 skipped, 32 warnings |
| Official upstream GBM example | PASS — 10 hourly OHLCV bars |

The four post-merge workflows on the audited main commit all completed successfully: upstream verification (46261043818), CI (46261043814), Actions runner smoke test (46261043789), and upstream workflow diagnostic (46261043805).

The test warnings are recorded, not treated as failures. The workflow log also contains Node.js 20 and `punycode` deprecation notices; all workflow steps nevertheless completed successfully.

## Scope and safety

This is framework compatibility verification only. It does not add NSE/BSE data, market scanning, trading signals, broker connectivity, live orders, or capital deployment. The GBM example uses synthetic stochastic data.
