# Upstream TensorTrade verification

## Selected upstream source

- Repository: https://github.com/tensortrade-org/tensortrade
- Ref type: immutable Git commit
- Commit: `d58afba23deb1fded39793203b7997c3990bb032`
- Upstream version declared by `tensortrade/version.py`: `1.0.5-dev`
- License declared in upstream `setup.py`: Apache 2.0

The verification workflow checks out this exact commit. It does not follow a moving
branch or install an unpinned upstream revision.

## Python compatibility evidence at the selected commit

The selected commit contains conflicting statements:

| Source | Statement |
|---|---|
| `setup.py` | `python_requires='>=3.12'` |
| `setup.py` | Python 3.12 classifier |
| `README.md` Quick Start | Requires Python 3.12+ |
| `README.md` Installation | Says Python 3.11 or 3.12 |

For this project, Python 3.12 is the verification target because it satisfies the
package metadata and the Quick Start guidance. The README's Python 3.11 statement
is treated as inconsistent documentation, not evidence of supported installation.

## Dependency input and lock policy

The selected upstream commit's `requirements.txt` contains version ranges for
NumPy, pandas, Gymnasium, PyYAML, stochastic, TensorFlow, IPython, Matplotlib,
Plotly, ipywidgets, deprecated, ta, and pytest.

The upstream `setup.py` dependency metadata is not identical to
`requirements.txt`. This verification job deliberately uses the pinned checkout's
`requirements.txt` as its test-environment input, including its additional
`ipywidgets` requirement. It does not claim that this file is the complete package
metadata contract.

The M1.1 workflow compiles a Python 3.12 lock with exact resolved versions and
hashes using pinned `uv==0.9.5`, then installs only binary distributions with
pip's `--require-hashes` enforcement. The generated lock is uploaded as a short-lived
workflow artifact for review. It is not considered committed or authoritative until
the artifact is inspected, committed to this repository, and the workflow is changed
to install from that committed lock without resolving dependencies during CI.

Lock refreshes must be explicit and reviewed. The Python target, upstream commit,
input requirements file, lock-generator version, and resulting lock changes should
be reviewed together.

## Source execution boundary

The workflow exposes the pinned checkout through `PYTHONPATH` instead of installing
the source package. This avoids invoking upstream setup/build scripts during
dependency installation.

The upstream source is still trusted executable code: importing the package and
running its tests execute Python code from the selected commit. The immutable
commit pin makes the tested source revision reviewable; it does not make that code
inherently safe.

## Verification status

No successful installation, import, test-suite, or example execution is claimed
until the corresponding GitHub Actions run is inspected.

| Check | Status |
|---|---|
| Select immutable upstream commit | Selected |
| Inspect Python/dependency metadata | Inspected; README inconsistency documented |
| Generate hash-verified Python 3.12 dependency lock | Pending CI artifact |
| Commit reviewed dependency lock | Pending artifact inspection |
| Clean Python 3.12 installation | Pending CI |
| Import and version check | Pending CI |
| Upstream unit tests | Pending CI |
| Official training example | Pending; optional example dependencies and execution need separate verification |

## Scope and safety

This is framework compatibility verification only. It does not add NSE/BSE data,
market scanning, trading signals, broker connectivity, live orders, or capital
deployment.
