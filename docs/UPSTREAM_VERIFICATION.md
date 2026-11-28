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

## Runtime dependencies declared by upstream

The selected commit's `setup.py` declares:

- `numpy>=1.26.4`
- `pandas>=2.2.3,<3.0`
- `gymnasium>=0.28.1`
- `pyyaml>=5.1.2`
- `stochastic>=0.6.0`
- `tensorflow>=2.15.1`
- `ipython>=7.12.0`
- `matplotlib>=3.1.1`
- `plotly>=4.5.0`
- `deprecated>=1.2.13`
- `ta>=0.4.7`
- `pytest>=7.0.0`

The upstream `requirements.txt` additionally includes `ipywidgets>=7.0.0`.
The installation metadata and requirements file are not identical; the verification
job installs the package from its own metadata rather than assuming the requirements
file is the authoritative runtime contract.

## Verification status

The verification workflow installs upstream runtime/test dependencies from the
pinned checkout's requirements file using wheel-only pip installation. It exposes
the pinned checkout through PYTHONPATH instead of installing the source package.
This avoids invoking upstream setup/build scripts during dependency installation.

The upstream source is still trusted executable code: importing the package and
running its tests execute Python code from the selected commit. The immutable
commit pin makes the tested source revision reviewable; it does not make that code
inherently safe.

Dependency versions are not yet fully locked. The upstream requirements file uses
version ranges, and pip therefore still resolves versions at workflow runtime.
A committed, hash-verified Python 3.12 lock is a remaining security/reproducibility
task. No successful installation, import, test-suite, or example execution is
claimed until the corresponding GitHub Actions run is inspected.

| Check | Status |
|---|---|
| Select immutable upstream commit | Selected |
| Inspect Python/dependency metadata | Inspected; README inconsistency documented |
| Clean Python 3.12 installation | Pending CI |
| Import and version check | Pending CI |
| Upstream unit tests | Pending CI |
| Official training example | Pending; optional example dependencies and execution need separate verification |

## Scope and safety

This is framework compatibility verification only. It does not add NSE/BSE data,
market scanning, trading signals, broker connectivity, live orders, or capital
deployment.
